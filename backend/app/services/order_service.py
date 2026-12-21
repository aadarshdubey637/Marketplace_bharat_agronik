"""
Order calculation business logic.
"""
from decimal import Decimal
from typing import List, Dict
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

from app.models import Product, Order, OrderItem
from app.schemas import (
    OrderRequest, OrderResponse, SellerGroup, OrderItemDetail,
    PlaceOrderRequest, PlaceOrderResponse
)
from app.config import settings


class OrderService:
    """Service for order calculation and validation."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def calculate_order(self, order_request: OrderRequest) -> OrderResponse:
        """
        Calculate order totals with seller grouping and GST.
        
        Steps:
        1. Validate products exist
        2. Validate stock availability
        3. Calculate product totals
        4. Group by seller
        5. Calculate subtotal, GST, and grand total
        
        Args:
            order_request: Order request with items
            
        Returns:
            OrderResponse with complete calculation
            
        Raises:
            HTTPException: For validation errors
        """
        # Validate cart is not empty (already validated by Pydantic)
        if not order_request.items:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cart cannot be empty"
            )
        
        # Fetch all products at once for efficiency
        product_ids = [item.product_id for item in order_request.items]
        products = self.db.query(Product).filter(Product.id.in_(product_ids)).all()
        
        # Create product lookup dictionary
        product_dict = {product.id: product for product in products}
        
        # Validate all products exist and calculate totals
        seller_items: Dict[str, List[OrderItemDetail]] = {}
        
        for item in order_request.items:
            # Check if product exists
            if item.product_id not in product_dict:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Product with ID {item.product_id} not found"
                )
            
            product = product_dict[item.product_id]
            
            # Validate stock availability
            if product.stock == 0:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Product '{product.name}' is out of stock"
                )
            
            if item.quantity > product.stock:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Insufficient stock for product '{product.name}'. Available: {product.stock}, Requested: {item.quantity}"
                )
            
            # Calculate item total using Decimal for precision
            unit_price = Decimal(str(product.price))
            quantity = Decimal(str(item.quantity))
            item_total = unit_price * quantity
            
            # Create order item detail
            order_item_detail = OrderItemDetail(
                product_id=product.id,
                product_name=product.name,
                quantity=item.quantity,
                unit_price=unit_price,
                total=item_total
            )
            
            # Group by seller
            if product.seller not in seller_items:
                seller_items[product.seller] = []
            seller_items[product.seller].append(order_item_detail)
        
        # Calculate seller subtotals and overall totals
        seller_groups: List[SellerGroup] = []
        overall_subtotal = Decimal("0")
        
        for seller, items in seller_items.items():
            seller_subtotal = sum(item.total for item in items)
            overall_subtotal += seller_subtotal
            
            seller_groups.append(SellerGroup(
                seller=seller,
                items=items,
                seller_subtotal=seller_subtotal
            ))
        
        # Calculate GST and grand total
        gst_percentage = settings.GST_PERCENTAGE
        gst_amount = (overall_subtotal * Decimal(str(gst_percentage))) / Decimal("100")
        grand_total = overall_subtotal + gst_amount
        
        return OrderResponse(
            seller_groups=seller_groups,
            subtotal=overall_subtotal,
            gst_percentage=gst_percentage,
            gst_amount=gst_amount,
            grand_total=grand_total
        )
    
    def place_order(self, order_request: PlaceOrderRequest) -> PlaceOrderResponse:
        """
        Place an order: validate, deduct stock, save order.
        
        This is an atomic transaction - either everything succeeds or nothing changes.
        Stock is checked and decremented in one transaction to prevent race conditions.
        
        Args:
            order_request: Order request with minimal items (product_id, quantity)
            
        Returns:
            PlaceOrderResponse with order_id and total
            
        Raises:
            HTTPException: For validation errors or insufficient stock
        """
        try:
            # Validate cart is not empty
            if not order_request.items:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Cart cannot be empty"
                )
            
            # Fetch all products with FOR UPDATE lock to prevent concurrent modifications
            product_ids = [item.product_id for item in order_request.items]
            products = self.db.query(Product).filter(
                Product.id.in_(product_ids)
            ).with_for_update().all()
            
            # Create product lookup dictionary
            product_dict = {product.id: product for product in products}
            
            # Validate all products exist
            for item in order_request.items:
                if item.product_id not in product_dict:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail=f"Product with ID {item.product_id} not found"
                    )
            
            # Calculate totals and validate stock
            order_items_data = []
            overall_subtotal = Decimal("0")
            
            for item in order_request.items:
                product = product_dict[item.product_id]
                
                # Validate stock availability
                if product.stock == 0:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=f"Product '{product.name}' is out of stock"
                    )
                
                if item.quantity > product.stock:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=f"Insufficient stock for '{product.name}'. Available: {product.stock}, Requested: {item.quantity}"
                    )
                
                # Calculate item total
                unit_price = Decimal(str(product.price))
                quantity = Decimal(str(item.quantity))
                item_total = unit_price * quantity
                overall_subtotal += item_total
                
                # Prepare order item data
                order_items_data.append({
                    'product': product,
                    'quantity': item.quantity,
                    'unit_price': unit_price,
                    'total': item_total
                })
                
                # Deduct stock (this happens within the transaction)
                product.stock -= item.quantity
            
            # Calculate GST and grand total
            gst_percentage = settings.GST_PERCENTAGE
            gst_amount = (overall_subtotal * Decimal(str(gst_percentage))) / Decimal("100")
            grand_total = overall_subtotal + gst_amount
            
            # Create order
            order = Order(
                subtotal=overall_subtotal,
                gst_percentage=gst_percentage,
                gst_amount=gst_amount,
                grand_total=grand_total
            )
            self.db.add(order)
            self.db.flush()  # Get order ID
            
            # Create order items
            for item_data in order_items_data:
                product = item_data['product']
                order_item = OrderItem(
                    order_id=order.id,
                    product_id=product.id,
                    product_name=product.name,
                    seller=product.seller,
                    category=product.category,
                    unit_price=item_data['unit_price'],
                    quantity=item_data['quantity'],
                    total=item_data['total']
                )
                self.db.add(order_item)
            
            # Commit transaction
            self.db.commit()
            
            return PlaceOrderResponse(
                order_id=order.id,
                message="Order placed successfully",
                grand_total=grand_total
            )
            
        except HTTPException:
            self.db.rollback()
            raise
        except SQLAlchemyError as e:
            self.db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Database error: {str(e)}"
            )

"""
Order API routes.
"""
from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Order, OrderItem
from app.schemas import (
    OrderRequest, OrderResponse, ErrorResponse,
    PlaceOrderRequest, PlaceOrderResponse, OrderHistoryItem
)
from app.services.order_service import OrderService

router = APIRouter(prefix="/api/orders", tags=["Orders"])


@router.post(
    "/calculate",
    response_model=OrderResponse,
    status_code=status.HTTP_200_OK,
    summary="Calculate order total",
    description="Calculate order total with seller grouping, subtotal, GST (18%), and grand total",
    responses={
        200: {"description": "Order calculation successful"},
        400: {"model": ErrorResponse, "description": "Bad request (stock issues, empty cart)"},
        404: {"model": ErrorResponse, "description": "Product not found"},
        422: {"description": "Validation error (invalid quantity)"}
    }
)
def calculate_order(
    order_request: OrderRequest,
    db: Session = Depends(get_db)
) -> OrderResponse:
    """
    Calculate order total with complete breakdown.
    
    **Business Logic:**
    1. Validates all products exist
    2. Checks stock availability
    3. Calculates product totals (price × quantity)
    4. Groups products by seller
    5. Calculates subtotal
    6. Applies 18% GST
    7. Calculates grand total
    
    **Example Request:**
    ```json
    {
      "items": [
        {"product_id": 1, "quantity": 2},
        {"product_id": 2, "quantity": 1}
      ]
    }
    ```
    
    **Example Response:**
    ```json
    {
      "seller_groups": [
        {
          "seller": "Seller A",
          "items": [
            {
              "product_id": 1,
              "product_name": "Wheat Seeds",
              "quantity": 2,
              "unit_price": 500,
              "total": 1000
            }
          ],
          "seller_subtotal": 1000
        }
      ],
      "subtotal": 1300,
      "gst_percentage": 18,
      "gst_amount": 234,
      "grand_total": 1534
    }
    ```
    
    **Validation:**
    - Product must exist (404)
    - Stock must be available (400)
    - Quantity must be positive (422)
    - Cart cannot be empty (400)
    """
    order_service = OrderService(db)
    return order_service.calculate_order(order_request)


@router.post(
    "",
    response_model=PlaceOrderResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Place an order",
    description="Place an order: validates stock, deducts inventory, saves order atomically",
    responses={
        201: {"description": "Order placed successfully"},
        400: {"model": ErrorResponse, "description": "Bad request (stock issues, empty cart)"},
        404: {"model": ErrorResponse, "description": "Product not found"},
        422: {"description": "Validation error"}
    }
)
def place_order(
    order_request: PlaceOrderRequest,
    db: Session = Depends(get_db)
) -> PlaceOrderResponse:
    """
    Place an order with automatic stock deduction.
    
    **Business Logic:**
    1. Validates all products exist
    2. Checks stock availability
    3. Calculates totals (price from server, not client)
    4. Deducts stock in an atomic transaction
    5. Saves order with all item details
    6. Returns order ID and total
    
    **Concurrency Safety:**
    - Uses database row locking to prevent overselling
    - Stock can never go negative
    - Transaction is atomic (all or nothing)
    
    **Example Request:**
    ```json
    {
      "items": [
        {"product_id": 1, "quantity": 2},
        {"product_id": 2, "quantity": 1}
      ]
    }
    ```
    
    **Example Response:**
    ```json
    {
      "order_id": 123,
      "message": "Order placed successfully",
      "grand_total": "1534"
    }
    ```
    """
    order_service = OrderService(db)
    return order_service.place_order(order_request)


@router.get(
    "",
    response_model=List[OrderHistoryItem],
    summary="Get order history",
    description="Retrieve all orders with items, sorted by newest first",
    responses={
        200: {"description": "List of orders"}
    }
)
def get_order_history(
    db: Session = Depends(get_db)
) -> List[OrderHistoryItem]:
    """
    Get complete order history with all items.
    
    Returns orders sorted by creation date (newest first).
    Each order includes all items with preserved names, sellers, and prices.
    """
    orders = db.query(Order).order_by(Order.created_at.desc()).all()
    
    # Format response
    result = []
    for order in orders:
        result.append(OrderHistoryItem(
            id=order.id,
            created_at=order.created_at.isoformat(),
            subtotal=order.subtotal,
            gst_percentage=order.gst_percentage,
            gst_amount=order.gst_amount,
            grand_total=order.grand_total,
            items=[item for item in order.items]
        ))
    
    return result

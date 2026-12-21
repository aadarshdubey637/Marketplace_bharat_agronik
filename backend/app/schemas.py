"""
Pydantic schemas for request and response validation.
"""
from decimal import Decimal
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator, field_serializer, ConfigDict


class ProductBase(BaseModel):
    """Base product schema."""
    name: str
    seller: str
    category: str
    price: Decimal = Field(..., ge=0, description="Product price")
    stock: int = Field(..., ge=0, description="Available stock")
    image: Optional[str] = None
    description: Optional[str] = None
    seed_rate_per_acre: Optional[Decimal] = Field(None, description="Seed rate per acre in kg (SAMPLE)")
    pack_size_kg: Optional[Decimal] = Field(None, description="Pack size in kg (SAMPLE)")


class ProductCreate(ProductBase):
    """Schema for creating a new product."""
    pass


class ProductResponse(ProductBase):
    """Schema for product response."""
    id: int
    
    model_config = ConfigDict(from_attributes=True)
    
    @field_serializer('price')
    def serialize_price(self, value: Decimal) -> str:
        """Remove trailing zeros from price."""
        return str(value).rstrip('0').rstrip('.')
    
    @field_serializer('seed_rate_per_acre', 'pack_size_kg')
    def serialize_decimal_optional(self, value: Optional[Decimal]) -> Optional[str]:
        """Remove trailing zeros from decimal values."""
        if value is None:
            return None
        return str(value).rstrip('0').rstrip('.')


class CategoryResponse(BaseModel):
    """Schema for category response."""
    categories: List[str]


class OrderItem(BaseModel):
    """Schema for order item in request."""
    product_id: int = Field(..., gt=0, description="Product ID")
    quantity: int = Field(..., gt=0, description="Quantity must be positive")

    @field_validator('quantity')
    @classmethod
    def validate_quantity(cls, v):
        """Ensure quantity is positive."""
        if v <= 0:
            raise ValueError('Quantity must be greater than 0')
        return v


class OrderRequest(BaseModel):
    """Schema for order calculation request."""
    items: List[OrderItem] = Field(..., min_length=1, description="Cart items")

    @field_validator('items')
    @classmethod
    def validate_items(cls, v):
        """Ensure cart is not empty."""
        if not v:
            raise ValueError('Cart cannot be empty')
        return v


class OrderItemDetail(BaseModel):
    """Schema for detailed order item in response."""
    product_id: int
    product_name: str
    quantity: int
    unit_price: Decimal
    total: Decimal
    
    @field_serializer('unit_price', 'total')
    def serialize_decimal(self, value: Decimal) -> str:
        """Remove trailing zeros from decimal values."""
        return str(value).rstrip('0').rstrip('.')


class SellerGroup(BaseModel):
    """Schema for seller-wise grouping in order response."""
    seller: str
    items: List[OrderItemDetail]
    seller_subtotal: Decimal
    
    @field_serializer('seller_subtotal')
    def serialize_subtotal(self, value: Decimal) -> str:
        """Remove trailing zeros from subtotal."""
        return str(value).rstrip('0').rstrip('.')


class OrderResponse(BaseModel):
    """Schema for order calculation response."""
    seller_groups: List[SellerGroup]
    subtotal: Decimal
    gst_percentage: int
    gst_amount: Decimal
    grand_total: Decimal
    
    @field_serializer('subtotal', 'gst_amount', 'grand_total')
    def serialize_decimal(self, value: Decimal) -> str:
        """Remove trailing zeros from decimal values."""
        return str(value).rstrip('0').rstrip('.')


class ErrorResponse(BaseModel):
    """Schema for error responses."""
    detail: str


class PlaceOrderItem(BaseModel):
    """Schema for placing an order item (minimal input)."""
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)


class PlaceOrderRequest(BaseModel):
    """Schema for placing an order."""
    items: List[PlaceOrderItem] = Field(..., min_length=1)


class PlaceOrderResponse(BaseModel):
    """Schema for order placement response."""
    order_id: int
    message: str
    grand_total: Decimal
    
    @field_serializer('grand_total')
    def serialize_total(self, value: Decimal) -> str:
        return str(value).rstrip('0').rstrip('.')


class OrderItemResponse(BaseModel):
    """Schema for order item in history."""
    id: int
    product_id: int
    product_name: str
    seller: str
    category: str
    unit_price: Decimal
    quantity: int
    total: Decimal
    
    model_config = ConfigDict(from_attributes=True)
    
    @field_serializer('unit_price', 'total')
    def serialize_decimal(self, value: Decimal) -> str:
        return str(value).rstrip('0').rstrip('.')


class OrderHistoryItem(BaseModel):
    """Schema for order history item."""
    id: int
    created_at: str
    subtotal: Decimal
    gst_percentage: int
    gst_amount: Decimal
    grand_total: Decimal
    items: List[OrderItemResponse]
    
    model_config = ConfigDict(from_attributes=True)
    
    @field_serializer('subtotal', 'gst_amount', 'grand_total')
    def serialize_decimal(self, value: Decimal) -> str:
        return str(value).rstrip('0').rstrip('.')


class FarmCalculatorRequest(BaseModel):
    """Schema for farm calculator request."""
    product_id: int = Field(..., gt=0)
    land_area_acres: Decimal = Field(..., gt=0, description="Land area in acres")


class FarmCalculatorResponse(BaseModel):
    """Schema for farm calculator response."""
    product_id: int
    product_name: str
    land_area_acres: Decimal
    seed_rate_per_acre: Decimal
    pack_size_kg: Decimal
    required_quantity_kg: Decimal
    number_of_packs: int
    price_per_pack: Decimal
    subtotal: Decimal
    gst_amount: Decimal
    total_cost: Decimal
    available_stock: int
    stock_sufficient: bool
    max_packs_available: int
    
    @field_serializer('land_area_acres', 'seed_rate_per_acre', 'pack_size_kg', 
                      'required_quantity_kg', 'price_per_pack', 'subtotal', 
                      'gst_amount', 'total_cost')
    def serialize_decimal(self, value: Decimal) -> str:
        return str(value).rstrip('0').rstrip('.')

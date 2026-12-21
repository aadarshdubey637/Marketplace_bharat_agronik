"""
SQLAlchemy database models.
"""
from sqlalchemy import Column, Integer, String, Numeric, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Product(Base):
    """
    Product model representing agricultural products in the marketplace.
    """
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    seller = Column(String(255), nullable=False, index=True)
    category = Column(String(100), nullable=False, index=True)
    price = Column(Numeric(10, 2), nullable=False)
    stock = Column(Integer, nullable=False, default=0)
    image = Column(String(500), nullable=True)
    description = Column(Text, nullable=True)
    
    # Farm Calculator fields (only for Seeds category)
    seed_rate_per_acre = Column(Numeric(10, 2), nullable=True)  # kg per acre (SAMPLE VALUES)
    pack_size_kg = Column(Numeric(10, 2), nullable=True)  # kg per pack (SAMPLE VALUES)

    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', seller='{self.seller}')>"


class Order(Base):
    """
    Order model representing placed orders.
    """
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    subtotal = Column(Numeric(10, 2), nullable=False)
    gst_percentage = Column(Integer, nullable=False)
    gst_amount = Column(Numeric(10, 2), nullable=False)
    grand_total = Column(Numeric(10, 2), nullable=False)
    
    # Relationship
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Order(id={self.id}, total={self.grand_total})>"


class OrderItem(Base):
    """
    OrderItem model representing individual items in an order.
    """
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    product_id = Column(Integer, nullable=False)  # Not FK to preserve history even if product deleted
    product_name = Column(String(255), nullable=False)
    seller = Column(String(255), nullable=False)
    category = Column(String(100), nullable=False)
    unit_price = Column(Numeric(10, 2), nullable=False)
    quantity = Column(Integer, nullable=False)
    total = Column(Numeric(10, 2), nullable=False)
    
    # Relationship
    order = relationship("Order", back_populates="items")

    def __repr__(self):
        return f"<OrderItem(id={self.id}, product='{self.product_name}', qty={self.quantity})>"

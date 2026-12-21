"""
Tests for order placement and order history endpoints.
"""
import pytest
from decimal import Decimal


def test_place_order_success(client):
    """Test successful order placement."""
    response = client.post("/api/orders", json={
        "items": [
            {"product_id": 1, "quantity": 2},
            {"product_id": 2, "quantity": 1}
        ]
    })
    
    assert response.status_code == 201
    data = response.json()
    
    assert "order_id" in data
    assert data["message"] == "Order placed successfully"
    assert "grand_total" in data
    
    # Verify stock was deducted
    product_response = client.get("/api/products/1")
    product = product_response.json()
    assert product["stock"] == 8  # 10 - 2


def test_place_order_calculates_correctly(client):
    """Test order total calculation matches expected values."""
    # Wheat Seeds (500) × 2 + Urea Fertilizer (300) × 1 = 1300
    # GST 18%: 234, Total: 1534
    response = client.post("/api/orders", json={
        "items": [
            {"product_id": 1, "quantity": 2},  # Wheat Seeds: 500 × 2 = 1000
            {"product_id": 2, "quantity": 1}   # Urea Fertilizer: 300 × 1 = 300
        ]
    })
    
    assert response.status_code == 201
    data = response.json()
    
    # Subtotal: 1300, GST 18%: 234, Total: 1534
    assert float(data["grand_total"]) == 1534.00


def test_place_order_empty_cart(client):
    """Test placing order with empty cart."""
    response = client.post("/api/orders", json={"items": []})
    
    assert response.status_code == 422  # Validation error


def test_place_order_product_not_found(client):
    """Test placing order with non-existent product."""
    response = client.post("/api/orders", json={
        "items": [{"product_id": 999, "quantity": 1}]
    })
    
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_place_order_insufficient_stock(client):
    """Test placing order with insufficient stock."""
    response = client.post("/api/orders", json={
        "items": [{"product_id": 1, "quantity": 100}]  # Only 10 available
    })
    
    assert response.status_code == 400
    assert "insufficient stock" in response.json()["detail"].lower()


def test_place_order_out_of_stock(client):
    """Test placing order for out-of-stock product."""
    response = client.post("/api/orders", json={
        "items": [{"product_id": 3, "quantity": 1}]  # Mustard Seeds - stock 0
    })
    
    assert response.status_code == 400
    assert "out of stock" in response.json()["detail"].lower()


def test_place_order_stock_deduction(client):
    """Test that stock is properly deducted after order."""
    # Check initial stock
    product = client.get("/api/products/1").json()
    initial_stock = product["stock"]
    
    # Place order
    response = client.post("/api/orders", json={
        "items": [{"product_id": 1, "quantity": 5}]
    })
    
    assert response.status_code == 201
    
    # Verify stock was deducted
    product = client.get("/api/products/1").json()
    assert product["stock"] == initial_stock - 5


def test_get_order_history_empty(client):
    """Test getting order history when no orders exist."""
    response = client.get("/api/orders")
    
    assert response.status_code == 200
    assert response.json() == []


def test_get_order_history_with_orders(client):
    """Test getting order history after placing orders."""
    # Place first order
    client.post("/api/orders", json={
        "items": [{"product_id": 1, "quantity": 1}]
    })
    
    # Place second order
    client.post("/api/orders", json={
        "items": [{"product_id": 2, "quantity": 2}]
    })
    
    # Get order history
    response = client.get("/api/orders")
    
    assert response.status_code == 200
    orders = response.json()
    
    assert len(orders) == 2
    
    # Check order structure
    order = orders[0]  # Most recent first
    assert "id" in order
    assert "created_at" in order
    assert "subtotal" in order
    assert "gst_percentage" in order
    assert "gst_amount" in order
    assert "grand_total" in order
    assert "items" in order
    assert len(order["items"]) > 0
    
    # Check item structure
    item = order["items"][0]
    assert "product_id" in item
    assert "product_name" in item
    assert "seller" in item
    assert "category" in item
    assert "unit_price" in item
    assert "quantity" in item
    assert "total" in item


def test_order_preserves_product_details(client):
    """Test that order items preserve product name, seller, and price."""
    # Place order
    response = client.post("/api/orders", json={
        "items": [{"product_id": 1, "quantity": 1}]
    })
    
    assert response.status_code == 201
    order_id = response.json()["order_id"]
    
    # Get order history
    orders = client.get("/api/orders").json()
    order = next(o for o in orders if o["id"] == order_id)
    
    item = order["items"][0]
    assert item["product_name"] == "Wheat Seeds"
    assert item["seller"] == "Seller A"
    assert item["category"] == "Seeds"


def test_place_multiple_orders(client):
    """Test placing multiple orders reduces stock correctly."""
    # Place first order
    client.post("/api/orders", json={
        "items": [{"product_id": 1, "quantity": 3}]
    })
    
    # Place second order
    client.post("/api/orders", json={
        "items": [{"product_id": 1, "quantity": 2}]
    })
    
    # Verify stock
    product = client.get("/api/products/1").json()
    assert product["stock"] == 5  # 10 - 3 - 2


def test_order_total_calculation_precision(client):
    """Test that order total calculations use proper decimal precision."""
    response = client.post("/api/orders", json={
        "items": [{"product_id": 1, "quantity": 1}]
    })
    
    assert response.status_code == 201
    
    # Get order
    orders = client.get("/api/orders").json()
    order = orders[0]
    
    # Verify decimal precision (no floating point errors)
    subtotal = Decimal(order["subtotal"])
    gst_amount = Decimal(order["gst_amount"])
    grand_total = Decimal(order["grand_total"])
    
    expected_gst = (subtotal * Decimal("18")) / Decimal("100")
    assert gst_amount == expected_gst
    assert grand_total == subtotal + gst_amount

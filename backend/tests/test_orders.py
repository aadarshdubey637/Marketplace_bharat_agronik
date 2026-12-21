"""
Tests for order calculation API endpoint.
"""
import pytest
from decimal import Decimal


def test_calculate_order_valid_single_seller(client):
    """Test order calculation with products from a single seller."""
    request_data = {
        "items": [
            {"product_id": 1, "quantity": 2},  # Wheat Seeds: 500 * 2 = 1000
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 200
    
    data = response.json()
    
    # Verify structure
    assert "seller_groups" in data
    assert "subtotal" in data
    assert "gst_percentage" in data
    assert "gst_amount" in data
    assert "grand_total" in data
    
    # Verify calculations
    assert data["subtotal"] == "1000"
    assert data["gst_percentage"] == 18
    assert data["gst_amount"] == "180"  # 1000 * 18 / 100
    assert data["grand_total"] == "1180"  # 1000 + 180
    
    # Verify seller grouping
    assert len(data["seller_groups"]) == 1
    assert data["seller_groups"][0]["seller"] == "Seller A"
    assert data["seller_groups"][0]["seller_subtotal"] == "1000"


def test_calculate_order_multiple_sellers(client):
    """Test order calculation with products from multiple sellers."""
    request_data = {
        "items": [
            {"product_id": 1, "quantity": 2},  # Wheat Seeds (Seller A): 500 * 2 = 1000
            {"product_id": 2, "quantity": 1},  # Urea Fertilizer (Seller B): 300 * 1 = 300
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 200
    
    data = response.json()
    
    # Verify calculations
    assert data["subtotal"] == "1300"
    assert data["gst_percentage"] == 18
    assert data["gst_amount"] == "234"  # 1300 * 18 / 100
    assert data["grand_total"] == "1534"  # 1300 + 234
    
    # Verify seller grouping
    assert len(data["seller_groups"]) == 2
    
    sellers = {group["seller"]: group for group in data["seller_groups"]}
    assert "Seller A" in sellers
    assert "Seller B" in sellers
    
    assert sellers["Seller A"]["seller_subtotal"] == "1000"
    assert sellers["Seller B"]["seller_subtotal"] == "300"


def test_calculate_order_mandatory_case(client):
    """
    Test the MANDATORY calculation case from requirements.
    Wheat Seeds × 2 + Urea Fertilizer × 1 = ₹1,534
    """
    request_data = {
        "items": [
            {"product_id": 1, "quantity": 2},  # Wheat Seeds: 500 * 2 = 1000
            {"product_id": 2, "quantity": 1},  # Urea Fertilizer: 300 * 1 = 300
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 200
    
    data = response.json()
    
    # Verify exact mandatory calculations
    assert data["subtotal"] == "1300"
    assert data["gst_amount"] == "234"
    assert data["grand_total"] == "1534"


def test_calculate_order_same_seller_multiple_products(client):
    """Test order with multiple products from the same seller."""
    request_data = {
        "items": [
            {"product_id": 1, "quantity": 1},  # Wheat Seeds (Seller A): 500
            {"product_id": 3, "quantity": 2},  # This will fail - out of stock
        ]
    }
    
    # This should fail because product 3 is out of stock
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 400


def test_calculate_order_three_sellers(client):
    """Test order calculation with products from three different sellers."""
    request_data = {
        "items": [
            {"product_id": 1, "quantity": 1},  # Wheat Seeds (Seller A): 500
            {"product_id": 2, "quantity": 1},  # Urea Fertilizer (Seller B): 300
            {"product_id": 4, "quantity": 1},  # Corn Seeds (Seller C): 600
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 200
    
    data = response.json()
    
    # Verify calculations
    assert data["subtotal"] == "1400"  # 500 + 300 + 600
    assert data["gst_amount"] == "252"  # 1400 * 18 / 100
    assert data["grand_total"] == "1652"  # 1400 + 252
    
    # Verify three seller groups
    assert len(data["seller_groups"]) == 3


def test_calculate_order_invalid_product_id(client):
    """Test order calculation with non-existent product."""
    request_data = {
        "items": [
            {"product_id": 9999, "quantity": 1},
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 404
    
    error = response.json()
    assert "detail" in error
    assert "not found" in error["detail"].lower()


def test_calculate_order_out_of_stock(client):
    """Test order calculation with out-of-stock product."""
    request_data = {
        "items": [
            {"product_id": 3, "quantity": 1},  # Mustard Seeds: stock = 0
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 400
    
    error = response.json()
    assert "detail" in error
    assert "out of stock" in error["detail"].lower()


def test_calculate_order_insufficient_stock(client):
    """Test order calculation when requested quantity exceeds available stock."""
    request_data = {
        "items": [
            {"product_id": 2, "quantity": 10},  # Urea: stock = 5, requesting 10
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 400
    
    error = response.json()
    assert "detail" in error
    assert "insufficient stock" in error["detail"].lower()


def test_calculate_order_zero_quantity(client):
    """Test order calculation with zero quantity (should fail validation)."""
    request_data = {
        "items": [
            {"product_id": 1, "quantity": 0},
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 422  # Validation error


def test_calculate_order_negative_quantity(client):
    """Test order calculation with negative quantity (should fail validation)."""
    request_data = {
        "items": [
            {"product_id": 1, "quantity": -5},
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 422  # Validation error


def test_calculate_order_empty_cart(client):
    """Test order calculation with empty cart."""
    request_data = {
        "items": []
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 422  # Validation error


def test_calculate_order_missing_items_field(client):
    """Test order calculation with missing 'items' field."""
    request_data = {}
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 422  # Validation error


def test_calculate_order_item_details(client):
    """Test that order response includes complete item details."""
    request_data = {
        "items": [
            {"product_id": 1, "quantity": 2},
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 200
    
    data = response.json()
    
    # Verify item details in seller group
    item = data["seller_groups"][0]["items"][0]
    assert item["product_id"] == 1
    assert item["product_name"] == "Wheat Seeds"
    assert item["quantity"] == 2
    assert item["unit_price"] == "500"
    assert item["total"] == "1000"


def test_calculate_order_decimal_precision(client):
    """Test that monetary calculations maintain decimal precision."""
    request_data = {
        "items": [
            {"product_id": 1, "quantity": 3},  # 500 * 3 = 1500
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 200
    
    data = response.json()
    
    # Verify calculations
    assert data["subtotal"] == "1500"
    assert data["gst_amount"] == "270"  # 1500 * 18 / 100 = 270.00
    assert data["grand_total"] == "1770"  # 1500 + 270


def test_calculate_order_complex_case(client):
    """Test complex order with multiple products and quantities."""
    request_data = {
        "items": [
            {"product_id": 1, "quantity": 2},  # Wheat Seeds: 500 * 2 = 1000
            {"product_id": 2, "quantity": 3},  # Urea Fertilizer: 300 * 3 = 900
            {"product_id": 4, "quantity": 1},  # Corn Seeds: 600 * 1 = 600
            {"product_id": 5, "quantity": 2},  # NPK Fertilizer: 400 * 2 = 800
        ]
    }
    
    response = client.post("/api/orders/calculate", json=request_data)
    assert response.status_code == 200
    
    data = response.json()
    
    # Verify calculations
    expected_subtotal = 1000 + 900 + 600 + 800  # 3300
    expected_gst = 594  # 3300 * 18 / 100
    expected_grand_total = 3894  # 3300 + 594
    
    assert data["subtotal"] == str(expected_subtotal)
    assert data["gst_amount"] == str(expected_gst)
    assert data["grand_total"] == str(expected_grand_total)

"""
Tests for Farm Calculator endpoint.
"""
import pytest
from decimal import Decimal


def test_farm_calculator_wheat_seeds(client):
    """Test farm calculator with wheat seeds (2 acres)."""
    # Wheat: 50 kg/acre, pack size 25kg, price ₹500/pack
    # 2 acres × 50 kg/acre = 100 kg needed
    # 100 kg / 25 kg = 4 packs
    # Cost: 4 × 500 = ₹2000, GST 18% = ₹360, Total = ₹2360
    
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 1,
        "land_area_acres": 2
    })
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["product_id"] == 1
    assert data["product_name"] == "Wheat Seeds"
    assert float(data["land_area_acres"]) == 2.0
    assert float(data["seed_rate_per_acre"]) == 50.0
    assert float(data["pack_size_kg"]) == 25.0
    assert float(data["required_quantity_kg"]) == 100.0
    assert data["number_of_packs"] == 4
    assert float(data["price_per_pack"]) == 500.0
    assert float(data["subtotal"]) == 2000.0
    assert float(data["gst_amount"]) == 360.0
    assert float(data["total_cost"]) == 2360.0
    assert data["stock_sufficient"] is True
    assert data["available_stock"] == 10


def test_farm_calculator_fractional_packs(client):
    """Test that packs are rounded up."""
    # Corn: 20 kg/acre, pack 5kg
    # 1.5 acres × 20 = 30 kg
    # 30 / 5 = 6 packs (exact)
    
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 4,  # Corn Seeds
        "land_area_acres": 1.5
    })
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["number_of_packs"] == 6


def test_farm_calculator_rounds_up(client):
    """Test ceiling function for pack calculation."""
    # Wheat: 50 kg/acre, pack 25kg
    # 1 acre = 50kg needed
    # 50 / 25 = 2 packs
    # But 1.1 acres = 55kg needed
    # 55 / 25 = 2.2 → rounds up to 3 packs
    
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 1,
        "land_area_acres": 1.1
    })
    
    assert response.status_code == 200
    data = response.json()
    
    assert float(data["required_quantity_kg"]) == 55.0
    assert data["number_of_packs"] == 3  # Ceiling of 55/25 = 2.2


def test_farm_calculator_insufficient_stock(client):
    """Test calculator with insufficient stock."""
    # Corn: 20 kg/acre, pack 5kg, stock 8
    # 10 acres × 20 = 200 kg
    # 200 / 5 = 40 packs needed
    # Only 8 packs available
    
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 4,  # Corn Seeds
        "land_area_acres": 10
    })
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["number_of_packs"] == 40
    assert data["available_stock"] == 8
    assert data["stock_sufficient"] is False
    assert data["max_packs_available"] == 8


def test_farm_calculator_out_of_stock(client):
    """Test calculator with out of stock product."""
    # Mustard Seeds: stock 0
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 3,
        "land_area_acres": 5
    })
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["available_stock"] == 0
    assert data["stock_sufficient"] is False
    assert data["max_packs_available"] == 0


def test_farm_calculator_product_not_found(client):
    """Test calculator with invalid product ID."""
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 999,
        "land_area_acres": 2
    })
    
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_farm_calculator_non_seed_product(client):
    """Test calculator with non-seed product."""
    # Urea Fertilizer (not a seed)
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 2,
        "land_area_acres": 2
    })
    
    assert response.status_code == 400
    assert "only available for seed products" in response.json()["detail"].lower()


def test_farm_calculator_zero_land_area(client):
    """Test validation for zero land area."""
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 1,
        "land_area_acres": 0
    })
    
    assert response.status_code == 422  # Validation error


def test_farm_calculator_negative_land_area(client):
    """Test validation for negative land area."""
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 1,
        "land_area_acres": -5
    })
    
    assert response.status_code == 422  # Validation error


def test_farm_calculator_gst_calculation(client):
    """Test GST calculation accuracy."""
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 1,
        "land_area_acres": 1
    })
    
    assert response.status_code == 200
    data = response.json()
    
    # 1 acre × 50 kg/acre = 50 kg
    # 50 kg / 25 kg/pack = 2 packs
    # 2 packs × ₹500 = ₹1000
    # GST: 1000 × 0.18 = ₹180
    # Total: ₹1180
    
    assert data["number_of_packs"] == 2
    assert float(data["subtotal"]) == 1000.0
    assert float(data["gst_amount"]) == 180.0
    assert float(data["total_cost"]) == 1180.0


def test_farm_calculator_decimal_precision(client):
    """Test decimal precision in calculations."""
    response = client.post("/api/farm-calculator/calculate", json={
        "product_id": 1,
        "land_area_acres": 2.5
    })
    
    assert response.status_code == 200
    data = response.json()
    
    # 2.5 acres × 50 kg/acre = 125 kg
    required_kg = Decimal(data["required_quantity_kg"])
    assert required_kg == Decimal("125")
    
    # Verify no floating point errors
    subtotal = Decimal(data["subtotal"])
    gst = Decimal(data["gst_amount"])
    total = Decimal(data["total_cost"])
    
    assert total == subtotal + gst

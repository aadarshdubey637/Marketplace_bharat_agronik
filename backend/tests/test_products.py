"""
Tests for product API endpoints.
"""
import pytest


def test_get_all_products(client):
    """Test fetching all products."""
    response = client.get("/api/products")
    assert response.status_code == 200
    
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 5  # We seeded 5 products in conftest
    
    # Verify first product structure
    first_product = data[0]
    assert "id" in first_product
    assert "name" in first_product
    assert "seller" in first_product
    assert "category" in first_product
    assert "price" in first_product
    assert "stock" in first_product


def test_get_product_by_id(client):
    """Test fetching a single product by ID."""
    response = client.get("/api/products/1")
    assert response.status_code == 200
    
    product = response.json()
    assert product["id"] == 1
    assert product["name"] == "Wheat Seeds"
    assert product["seller"] == "Seller A"
    assert product["category"] == "Seeds"
    assert product["price"] == "500"
    assert product["stock"] == 10


def test_get_product_by_invalid_id(client):
    """Test fetching a product with invalid ID returns 404."""
    response = client.get("/api/products/9999")
    assert response.status_code == 404
    
    error = response.json()
    assert "detail" in error
    assert "not found" in error["detail"].lower()


def test_filter_products_by_category(client):
    """Test filtering products by category."""
    response = client.get("/api/products?category=Seeds")
    assert response.status_code == 200
    
    products = response.json()
    assert len(products) == 3  # Wheat, Mustard, Corn seeds
    
    for product in products:
        assert product["category"] == "Seeds"


def test_filter_products_by_category_case_insensitive(client):
    """Test category filter is case-insensitive."""
    response = client.get("/api/products?category=seeds")
    assert response.status_code == 200
    
    products = response.json()
    assert len(products) == 3


def test_search_products_by_name(client):
    """Test searching products by name."""
    response = client.get("/api/products?search=wheat")
    assert response.status_code == 200
    
    products = response.json()
    assert len(products) == 1
    assert products[0]["name"] == "Wheat Seeds"


def test_search_products_case_insensitive(client):
    """Test product search is case-insensitive."""
    response = client.get("/api/products?search=WHEAT")
    assert response.status_code == 200
    
    products = response.json()
    assert len(products) == 1
    assert products[0]["name"] == "Wheat Seeds"


def test_search_products_partial_match(client):
    """Test product search with partial match."""
    response = client.get("/api/products?search=Seed")
    assert response.status_code == 200
    
    products = response.json()
    assert len(products) == 3  # All seed products contain "Seed" in name


def test_filter_by_category_and_search(client):
    """Test combining category filter and search."""
    response = client.get("/api/products?category=Seeds&search=mustard")
    assert response.status_code == 200
    
    products = response.json()
    assert len(products) == 1
    assert products[0]["name"] == "Mustard Seeds"
    assert products[0]["category"] == "Seeds"


def test_get_categories(client):
    """Test fetching all unique categories."""
    response = client.get("/api/categories")
    assert response.status_code == 200
    
    data = response.json()
    assert "categories" in data
    
    categories = data["categories"]
    assert isinstance(categories, list)
    assert "Seeds" in categories
    assert "Fertilizers" in categories
    assert len(categories) == 2  # Seeds and Fertilizers in our test data


def test_search_no_results(client):
    """Test search with no matching products."""
    response = client.get("/api/products?search=nonexistent")
    assert response.status_code == 200
    
    products = response.json()
    assert len(products) == 0
    assert products == []


def test_filter_no_results(client):
    """Test filter with no matching products."""
    response = client.get("/api/products?category=NonExistentCategory")
    assert response.status_code == 200
    
    products = response.json()
    assert len(products) == 0

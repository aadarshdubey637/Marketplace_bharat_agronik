# AgriMarket - Mini Agriculture Marketplace Backend

## Overview

Complete backend system for a multi-seller agricultural marketplace with product listing, search, filtering, and order calculation with GST.

## Features

- ✅ Product listing with search and category filtering
- ✅ Stock management and validation
- ✅ Multi-seller order calculation
- ✅ 18% GST calculation
- ✅ Seller-wise product grouping
- ✅ Decimal precision for monetary calculations
- ✅ Comprehensive error handling
- ✅ Automated testing with pytest

## Technology Stack

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # Database configuration
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── config.py            # Application settings
│   ├── seed.py              # Database seeding
│   ├── routes/
│   │   ├── products.py      # Product endpoints
│   │   ├── categories.py    # Category endpoints
│   │   └── orders.py        # Order calculation endpoint
│   └── services/
│       └── order_service.py # Order business logic
├── tests/
│   ├── conftest.py          # Test configuration
│   ├── test_products.py     # Product tests
│   └── test_orders.py       # Order tests
└── requirements.txt
```

## Database Schema

**Products Table:**
- id (Integer, Primary Key)
- name (String)
- seller (String)
- category (String)
- price (Numeric)
- stock (Integer)
- image (String)
- description (Text)

## API Endpoints

### Products
- `GET /api/products` - Get all products (supports ?category=Seeds&search=wheat)
- `GET /api/products/{id}` - Get product by ID

### Categories
- `GET /api/categories` - Get all unique categories

### Orders
- `POST /api/orders/calculate` - Calculate order with GST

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
  "seller_groups": [...],
  "subtotal": "1300",
  "gst_percentage": 18,
  "gst_amount": "234",
  "grand_total": "1534"
}
```

## Installation (Windows)

### 1. Create Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Run the Application
```powershell
cd backend
python -m uvicorn app.main:app --reload
```

Server runs at: http://localhost:8000

### 4. Access Documentation
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 5. Run Tests
```powershell
pytest -v
```

## Business Logic

**Order Calculation:**
1. Validate products exist
2. Check stock availability
3. Calculate product totals (price × quantity)
4. Group by seller
5. Calculate subtotal
6. Apply 18% GST
7. Calculate grand total

**Validation Rules:**
- Quantity must be positive
- Product must exist (404)
- Stock must be available (400)
- Cart cannot be empty (400)

## For Frontend Integration

CORS is configured for:
- http://localhost:5173
- http://localhost:3000

All endpoints are documented in Swagger UI with examples.

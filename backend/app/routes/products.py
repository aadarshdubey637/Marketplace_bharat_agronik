"""
Product API routes.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product
from app.schemas import ProductResponse, ErrorResponse

router = APIRouter(prefix="/api/products", tags=["Products"])


@router.get(
    "",
    response_model=List[ProductResponse],
    summary="Get all products",
    description="Retrieve all products with optional filtering by category and search term",
    responses={
        200: {"description": "List of products"},
    }
)
def get_products(
    category: Optional[str] = Query(None, description="Filter by category"),
    search: Optional[str] = Query(None, description="Search in product name"),
    db: Session = Depends(get_db)
) -> List[ProductResponse]:
    """
    Get all products with optional filtering.
    
    - **category**: Filter products by category (case-insensitive)
    - **search**: Search products by name (case-insensitive, partial match)
    """
    query = db.query(Product)
    
    # Apply category filter
    if category:
        query = query.filter(Product.category.ilike(f"%{category}%"))
    
    # Apply search filter
    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))
    
    products = query.all()
    return products


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Get product by ID",
    description="Retrieve a single product by its ID",
    responses={
        200: {"description": "Product details"},
        404: {"model": ErrorResponse, "description": "Product not found"}
    }
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
) -> ProductResponse:
    """
    Get a specific product by ID.
    
    - **product_id**: The ID of the product to retrieve
    """
    product = db.query(Product).filter(Product.id == product_id).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {product_id} not found"
        )
    
    return product

"""
Category API routes.
"""
from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import distinct

from app.database import get_db
from app.models import Product
from app.schemas import CategoryResponse

router = APIRouter(prefix="/api/categories", tags=["Categories"])


@router.get(
    "",
    response_model=CategoryResponse,
    summary="Get all categories",
    description="Retrieve all unique product categories",
    responses={
        200: {"description": "List of unique categories"},
    }
)
def get_categories(db: Session = Depends(get_db)) -> CategoryResponse:
    """
    Get all unique product categories.
    
    Returns a list of all distinct categories from available products.
    """
    categories = db.query(distinct(Product.category)).order_by(Product.category).all()
    category_list = [category[0] for category in categories]
    
    return CategoryResponse(categories=category_list)

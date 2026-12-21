"""
Farm Calculator API routes.
"""
from decimal import Decimal
import math
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product
from app.schemas import FarmCalculatorRequest, FarmCalculatorResponse, ErrorResponse
from app.config import settings

router = APIRouter(prefix="/api/farm-calculator", tags=["Farm Calculator"])


@router.post(
    "/calculate",
    response_model=FarmCalculatorResponse,
    status_code=status.HTTP_200_OK,
    summary="Calculate seed requirements for land",
    description="Calculate required seed quantity, number of packs, and cost with GST for given land area",
    responses={
        200: {"description": "Calculation successful"},
        400: {"model": ErrorResponse, "description": "Product not suitable for farm calculator"},
        404: {"model": ErrorResponse, "description": "Product not found"},
    }
)
def calculate_seed_requirement(
    request: FarmCalculatorRequest,
    db: Session = Depends(get_db)
) -> FarmCalculatorResponse:
    """
    Calculate seed requirements for farm land.
    
    **Logic:**
    1. Fetch product and validate it's a seed with calculator data
    2. Calculate required seed quantity: land_area × seed_rate_per_acre
    3. Calculate number of packs needed: ceil(required_quantity / pack_size)
    4. Calculate costs with 18% GST
    5. Check if stock is sufficient
    6. Return complete calculation with disclaimer
    
    **Formula:**
    - Required Quantity (kg) = Land Area (acres) × Seed Rate (kg/acre)
    - Number of Packs = CEILING(Required Quantity / Pack Size)
    - Subtotal = Number of Packs × Price per Pack
    - GST Amount = Subtotal × 0.18
    - Total Cost = Subtotal + GST Amount
    
    **Example:**
    - Land: 2 acres, Wheat Seeds (50 kg/acre, ₹500/pack of 25kg)
    - Required: 2 × 50 = 100 kg
    - Packs: ceil(100/25) = 4 packs
    - Subtotal: 4 × 500 = ₹2,000
    - GST: 2000 × 0.18 = ₹360
    - Total: ₹2,360
    
    **Note:** All seed rates and pack sizes are SAMPLE values.
    Users should confirm with local agriculture experts.
    """
    # Fetch product
    product = db.query(Product).filter(Product.id == request.product_id).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {request.product_id} not found"
        )
    
    # Validate product is a seed with calculator data
    if product.category != "Seeds":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Farm calculator is only available for seed products"
        )
    
    if not product.seed_rate_per_acre or not product.pack_size_kg:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This seed product does not have calculator data configured"
        )
    
    # Calculate required quantity
    seed_rate = Decimal(str(product.seed_rate_per_acre))
    pack_size = Decimal(str(product.pack_size_kg))
    land_area = request.land_area_acres
    
    required_quantity_kg = land_area * seed_rate
    
    # Calculate number of packs (round up)
    number_of_packs = int(math.ceil(float(required_quantity_kg / pack_size)))
    
    # Calculate costs
    price_per_pack = Decimal(str(product.price))
    subtotal = Decimal(str(number_of_packs)) * price_per_pack
    
    gst_amount = (subtotal * Decimal(str(settings.GST_PERCENTAGE))) / Decimal("100")
    total_cost = subtotal + gst_amount
    
    # Check stock sufficiency
    available_stock = product.stock
    stock_sufficient = number_of_packs <= available_stock
    max_packs_available = available_stock
    
    return FarmCalculatorResponse(
        product_id=product.id,
        product_name=product.name,
        land_area_acres=land_area,
        seed_rate_per_acre=seed_rate,
        pack_size_kg=pack_size,
        required_quantity_kg=required_quantity_kg,
        number_of_packs=number_of_packs,
        price_per_pack=price_per_pack,
        subtotal=subtotal,
        gst_amount=gst_amount,
        total_cost=total_cost,
        available_stock=available_stock,
        stock_sufficient=stock_sufficient,
        max_packs_available=max_packs_available,
    )

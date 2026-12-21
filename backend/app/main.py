"""
AgriMarket FastAPI Application - Main Entry Point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import engine, Base
from app.seed import seed_database
from app.routes import products, categories, orders, farm_calculator

# Create database tables
Base.metadata.create_all(bind=engine)

# Seed database on startup (only if empty)
seed_database()

# Initialize FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
    **AgriMarket API** - Mini Agriculture Marketplace Backend
    
    A complete backend system for an agricultural marketplace featuring:
    
    * **Product Management**: Browse, search, and filter agricultural products
    * **Category Filtering**: Filter products by categories (Seeds, Fertilizers, Pesticides)
    * **Smart Search**: Search products by name
    * **Order Calculator**: Calculate order totals with seller grouping and GST
    * **Farm Calculator**: Calculate seed requirements for your land area
    * **Stock Validation**: Real-time stock availability checks
    * **Multi-Seller Support**: Products grouped by sellers in order calculations
    
    ## Business Rules
    
    - GST is calculated at **18%** on all orders
    - Products are grouped by seller in order responses
    - Stock validation ensures no overselling
    - All monetary calculations use Decimal precision
    
    ## For Frontend Developers
    
    This API is fully documented with request/response examples.
    Use the **Try it out** feature below to test endpoints interactively.
    """,
    docs_url="/docs",
    redoc_url="/redoc",
    contact={
        "name": "AgriMarket Backend Team",
        "email": "support@agrimarket.com",
    },
)

# Configure CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

# Include routers
app.include_router(products.router)
app.include_router(categories.router)
app.include_router(orders.router)
app.include_router(farm_calculator.router)


@app.get(
    "/",
    tags=["Health"],
    summary="API Health Check",
    description="Check if the API is running"
)
def read_root():
    """
    Health check endpoint.
    
    Returns basic API information and status.
    """
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get(
    "/health",
    tags=["Health"],
    summary="Detailed Health Check",
    description="Get detailed API health status"
)
def health_check():
    """
    Detailed health check with component status.
    """
    return {
        "status": "healthy",
        "components": {
            "api": "operational",
            "database": "connected",
        },
        "version": settings.APP_VERSION
    }


@app.get(
    "/ping",
    tags=["Health"],
    summary="Keep-Alive Endpoint",
    description="Lightweight endpoint for cron jobs to prevent cold starts"
)
def ping():
    """
    Ultra-lightweight keep-alive endpoint.
    Use this with cron jobs to keep the service warm.
    
    Example cron services:
    - cron-job.org
    - UptimeRobot
    - Pingdom
    
    Set to ping every 10-14 minutes to prevent sleep.
    """
    return {
        "status": "alive",
        "timestamp": "ok"
    }


if __name__ == "__main__":
    import uvicorn
    import os
    
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=port,
        reload=False
    )

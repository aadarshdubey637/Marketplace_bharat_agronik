"""
Pytest configuration and fixtures.
"""
import pytest
from decimal import Decimal
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app.models import Product

# Create in-memory SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Override database dependency for testing."""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


@pytest.fixture(scope="function")
def db_session():
    """Create a fresh database session for each test."""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    
    # Seed test data
    test_products = [
        Product(
            id=1,
            name="Wheat Seeds",
            seller="Seller A",
            category="Seeds",
            price=Decimal("500"),
            stock=10,
            seed_rate_per_acre=Decimal("50"),
            pack_size_kg=Decimal("25"),
            description="Test wheat seeds"
        ),
        Product(
            id=2,
            name="Urea Fertilizer",
            seller="Seller B",
            category="Fertilizers",
            price=Decimal("300"),
            stock=5,
            description="Test urea fertilizer"
        ),
        Product(
            id=3,
            name="Mustard Seeds",
            seller="Seller A",
            category="Seeds",
            price=Decimal("700"),
            stock=0,
            seed_rate_per_acre=Decimal("4"),
            pack_size_kg=Decimal("2"),
            description="Test mustard seeds (out of stock)"
        ),
        Product(
            id=4,
            name="Corn Seeds",
            seller="Seller C",
            category="Seeds",
            price=Decimal("600"),
            stock=8,
            seed_rate_per_acre=Decimal("20"),
            pack_size_kg=Decimal("5"),
            description="Test corn seeds"
        ),
        Product(
            id=5,
            name="NPK Fertilizer",
            seller="Seller B",
            category="Fertilizers",
            price=Decimal("400"),
            stock=15,
            description="Test NPK fertilizer"
        ),
    ]
    
    for product in test_products:
        db.add(product)
    
    db.commit()
    
    yield db
    
    db.close()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    """Create a test client with overridden database."""
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()

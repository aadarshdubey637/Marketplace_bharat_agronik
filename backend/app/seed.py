"""
Database seeding functionality.
"""
from decimal import Decimal
from sqlalchemy.orm import Session

from app.models import Product
from app.database import SessionLocal, engine, Base


def seed_database():
    """
    Seed the database with initial agricultural products.
    Only inserts products if they don't already exist (prevents duplicates).
    """
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    db: Session = SessionLocal()
    
    try:
        # Check if products already exist
        existing_count = db.query(Product).count()
        
        if existing_count > 0:
            print(f"Database already contains {existing_count} products. Skipping seed.")
            return
        
        # Required sample products (must remain unchanged)
        required_products = [
            Product(
                id=1,
                name="Wheat Seeds",
                seller="Seller A",
                category="Seeds",
                price=Decimal("500"),
                stock=10,
                seed_rate_per_acre=Decimal("50"),  # SAMPLE: 50 kg/acre
                pack_size_kg=Decimal("25"),  # SAMPLE: 25 kg per pack
                image="https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=800&q=80",
                description="High-quality wheat seeds suitable for all soil types. Premium variety with excellent yield potential. (SAMPLE seed rates)"
            ),
            Product(
                id=2,
                name="Urea Fertilizer",
                seller="Seller B",
                category="Fertilizers",
                price=Decimal("300"),
                stock=5,
                image="https://images.unsplash.com/photo-1464226184884-fa280b87c399?w=800&q=80",
                description="Nitrogen-rich urea fertilizer for enhanced crop growth. Suitable for all major crops."
            ),
            Product(
                id=3,
                name="Mustard Seeds",
                seller="Seller A",
                category="Seeds",
                price=Decimal("700"),
                stock=0,
                seed_rate_per_acre=Decimal("4"),  # SAMPLE: 4 kg/acre
                pack_size_kg=Decimal("2"),  # SAMPLE: 2 kg per pack
                image="https://images.unsplash.com/photo-1587735243615-c03f25aaff15?w=800&q=80",
                description="Premium mustard seeds with high oil content. Currently out of stock. (SAMPLE seed rates)"
            ),
        ]
        
        # Additional products for demonstration
        additional_products = [
            Product(
                name="Organic Compost",
                seller="Seller C",
                category="Fertilizers",
                price=Decimal("250"),
                stock=20,
                image="https://images.unsplash.com/photo-1628352081506-83c43123ed6d?w=800&q=80",
                description="100% organic compost made from natural materials. Enriches soil health."
            ),
            Product(
                name="Rice Seeds - Basmati",
                seller="Seller B",
                category="Seeds",
                price=Decimal("850"),
                stock=15,
                seed_rate_per_acre=Decimal("30"),  # SAMPLE: 30 kg/acre
                pack_size_kg=Decimal("10"),  # SAMPLE: 10 kg per pack
                image="https://images.unsplash.com/photo-1586201375761-83865001e31c?w=800&q=80",
                description="Premium Basmati rice seeds. Aromatic variety with long grains. (SAMPLE seed rates)"
            ),
            Product(
                name="Pesticide Spray",
                seller="Seller C",
                category="Pesticides",
                price=Decimal("450"),
                stock=12,
                image="https://images.unsplash.com/photo-1615811361523-6bd03d7748e7?w=800&q=80",
                description="Effective pesticide spray for crop protection. Safe for organic farming."
            ),
            Product(
                name="Corn Seeds",
                seller="Seller A",
                category="Seeds",
                price=Decimal("600"),
                stock=8,
                seed_rate_per_acre=Decimal("20"),  # SAMPLE: 20 kg/acre
                pack_size_kg=Decimal("5"),  # SAMPLE: 5 kg per pack
                image="https://images.unsplash.com/photo-1551754655-cd27e38d2076?w=800&q=80",
                description="Hybrid corn seeds with high yield. Resistant to common diseases. (SAMPLE seed rates)"
            ),
            Product(
                name="NPK Fertilizer",
                seller="Seller B",
                category="Fertilizers",
                price=Decimal("400"),
                stock=18,
                image="https://images.unsplash.com/photo-1625246333195-78d9c38ad449?w=800&q=80",
                description="Balanced NPK fertilizer (10-26-26) for all crops. Complete nutrition solution."
            ),
            Product(
                name="Tomato Seeds",
                seller="Seller C",
                category="Seeds",
                price=Decimal("350"),
                stock=25,
                seed_rate_per_acre=Decimal("0.2"),  # SAMPLE: 0.2 kg/acre (200g)
                pack_size_kg=Decimal("0.1"),  # SAMPLE: 0.1 kg per pack (100g)
                image="https://images.unsplash.com/photo-1592841200221-a6898f307baa?w=800&q=80",
                description="Hybrid tomato seeds. High yield variety suitable for greenhouse and open field. (SAMPLE seed rates)"
            ),
            Product(
                name="Fungicide Powder",
                seller="Seller A",
                category="Pesticides",
                price=Decimal("380"),
                stock=10,
                image="https://images.unsplash.com/photo-1584308972272-9e4e7685e80f?w=400",
                description="Broad-spectrum fungicide for disease control in crops."
            ),
            Product(
                name="Soybean Seeds",
                seller="Seller B",
                category="Seeds",
                price=Decimal("550"),
                stock=0,
                seed_rate_per_acre=Decimal("35"),  # SAMPLE: 35 kg/acre
                pack_size_kg=Decimal("15"),  # SAMPLE: 15 kg per pack
                image="https://images.unsplash.com/photo-1612528443702-f6741f70a049?w=800&q=80",
                description="High-protein soybean seeds. Currently out of stock, restocking soon. (SAMPLE seed rates)"
            ),
            Product(
                name="Liquid Fertilizer",
                seller="Seller C",
                category="Fertilizers",
                price=Decimal("320"),
                stock=14,
                image="https://images.unsplash.com/photo-1492496913980-501348b61469?w=400",
                description="Fast-acting liquid fertilizer. Easy to apply through drip irrigation."
            ),
        ]
        
        # Insert required products with specific IDs
        for product in required_products:
            db.add(product)
        
        # Insert additional products (IDs will be auto-generated)
        for product in additional_products:
            db.add(product)
        
        db.commit()
        
        total_products = db.query(Product).count()
        print(f"Database seeded successfully with {total_products} products!")
        print("✓ Required products (IDs 1, 2, 3) added")
        print(f"✓ {len(additional_products)} additional products added")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()

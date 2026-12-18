"""
Seed script to populate the database with sample data.
Run with: python seed.py
"""
from datetime import date, timedelta
from app.database import SessionLocal, engine, Base
from app.models import Transaction, TransactionType, Category

# Create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Create sample categories
categories = [
    Category(name="Lebensmittel", color="#e74c3c"),
    Category(name="Miete", color="#9b59b6"),
    Category(name="Transport", color="#3498db"),
    Category(name="Freizeit", color="#2ecc71"),
    Category(name="Gehalt", color="#27ae60"),
    Category(name="Sonstiges", color="#95a5a6"),
]

for cat in categories:
    if not db.query(Category).filter(Category.name == cat.name).first():
        db.add(cat)

db.commit()

# Create sample transactions
today = date.today()
sample_transactions = [
    Transaction(
        date=today - timedelta(days=5),
        description="Supermarkt Einkauf",
        amount=85.50,
        type=TransactionType.EXPENSE,
        category_id=db.query(Category).filter(Category.name == "Lebensmittel").first().id,
    ),
    Transaction(
        date=today - timedelta(days=3),
        description="Gehalt November",
        amount=2500.00,
        type=TransactionType.INCOME,
        category_id=db.query(Category).filter(Category.name == "Gehalt").first().id,
    ),
    Transaction(
        date=today - timedelta(days=2),
        description="ÖPNV Ticket",
        amount=45.00,
        type=TransactionType.EXPENSE,
        category_id=db.query(Category).filter(Category.name == "Transport").first().id,
    ),
    Transaction(
        date=today - timedelta(days=1),
        description="Kino Abend",
        amount=24.00,
        type=TransactionType.EXPENSE,
        category_id=db.query(Category).filter(Category.name == "Freizeit").first().id,
    ),
    Transaction(
        date=today,
        description="Miete November",
        amount=850.00,
        type=TransactionType.EXPENSE,
        category_id=db.query(Category).filter(Category.name == "Miete").first().id,
    ),
]

for transaction in sample_transactions:
    if not db.query(Transaction).filter(
        Transaction.date == transaction.date,
        Transaction.description == transaction.description,
    ).first():
        db.add(transaction)

db.commit()
db.close()

print("✓ Seed data created successfully!")
print(f"  - {len(categories)} categories")
print(f"  - {len(sample_transactions)} sample transactions")
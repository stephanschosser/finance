from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import date

from app.database import get_db
from app.models import Transaction, TransactionType
from app.schemas import TransactionCreate, TransactionUpdate, TransactionResponse

router = APIRouter()


@router.get("/", response_model=List[TransactionResponse])
def list_transactions(
    db: Session = Depends(get_db),
    category_id: Optional[int] = None,
    transaction_type: Optional[str] = None,
    date_from: Optional[date] = None,
    date_to: Optional[date] = None,
    limit: int = Query(default=50, le=200),
    offset: int = 0,
):
    query = db.query(Transaction)

    if category_id is not None:
        query = query.filter(Transaction.category_id == category_id)

    if transaction_type:
        t_type = TransactionType(transaction_type)
        query = query.filter(Transaction.type == t_type)

    if date_from:
        query = query.filter(Transaction.date >= date_from)

    if date_to:
        query = query.filter(Transaction.date <= date_to)

    transactions = query.order_by(Transaction.date.desc()).offset(offset).limit(limit).all()
    return transactions


@router.post("/", response_model=TransactionResponse, status_code=201)
def create_transaction(data: TransactionCreate, db: Session = Depends(get_db)):
    t_type = TransactionType.INCOME if data.amount > 0 else TransactionType.EXPENSE
    transaction = Transaction(
        date=data.date,
        description=data.description,
        amount=abs(data.amount),
        type=t_type,
        category_id=data.category_id,
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


@router.put("/{transaction_id}", response_model=TransactionResponse)
def update_transaction(
    transaction_id: int, data: TransactionUpdate, db: Session = Depends(get_db)
):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    if data.date is not None:
        transaction.date = data.date
    if data.description is not None:
        transaction.description = data.description
    if data.amount is not None:
        transaction.amount = abs(data.amount)
        transaction.type = TransactionType.INCOME if data.amount > 0 else TransactionType.EXPENSE
    if data.category_id is not None:
        transaction.category_id = data.category_id

    db.commit()
    db.refresh(transaction)
    return transaction


@router.delete("/{transaction_id}", status_code=204)
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    db.delete(transaction)
    db.commit()
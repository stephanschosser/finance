from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import Transaction, TransactionType, Category
from app.schemas import BalanceSummary

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/")
async def dashboard(request: Request, db: Session = Depends(get_db)):
    total_income = db.query(func.sum(Transaction.amount)).filter(
        Transaction.type == TransactionType.INCOME
    ).scalar() or 0.0

    total_expense = db.query(func.sum(Transaction.amount)).filter(
        Transaction.type == TransactionType.EXPENSE
    ).scalar() or 0.0

    transaction_count = db.query(func.count(Transaction.id)).scalar() or 0

    categories = db.query(Category).all()

    recent_transactions = (
        db.query(Transaction)
        .order_by(Transaction.date.desc())
        .limit(20)
        .all()
    )

    balance = BalanceSummary(
        total_income=total_income,
        total_expense=total_expense,
        balance=total_income - abs(total_expense),
        transaction_count=transaction_count,
    )

    context = {
        "request": request,
        "balance": balance,
        "categories": categories,
        "transactions": recent_transactions,
    }
    return templates.TemplateResponse(request=request, name="dashboard.html", context=context)
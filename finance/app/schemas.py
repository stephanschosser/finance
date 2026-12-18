from pydantic import BaseModel, ConfigDict
from datetime import date
from typing import Optional


class CategoryCreate(BaseModel):
    name: str
    color: Optional[str] = "#6c757d"


class CategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    color: str


class TransactionCreate(BaseModel):
    date: date
    description: str
    amount: float  # positive = income, negative = expense
    category_id: Optional[int] = None


class TransactionUpdate(BaseModel):
    date: Optional[date] = None
    description: Optional[str] = None
    amount: Optional[float] = None
    category_id: Optional[int] = None


class TransactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    date: date
    description: str
    amount: float
    type: str
    category_id: Optional[int] = None
    category: Optional[CategoryResponse] = None


class BalanceSummary(BaseModel):
    total_income: float
    total_expense: float
    balance: float
    transaction_count: int
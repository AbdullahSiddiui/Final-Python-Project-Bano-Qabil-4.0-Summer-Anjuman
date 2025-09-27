from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import date
from utils.file_ops import export_to_csv

router = APIRouter()

class Expense(BaseModel):
    id: int
    amount: float
    category: str
    date: date
    note: Optional[str] = None

expenses_db: List[Expense] = []

@router.get("/", response_model=List[Expense])
def list_expenses(category: Optional[str] = None):
    """List all expenses, optional filter by category."""
    if category:
        return [e for e in expenses_db if e.category.lower() == category.lower()]
    return expenses_db

@router.post("/", response_model=Expense)
def create_expense(expense: Expense):
    if any(e.id == expense.id for e in expenses_db):
        raise HTTPException(status_code=400, detail="ID already exists")
    expenses_db.append(expense)
    return expense

@router.get("/summary")
def summary():
    """Return total spent per category."""
    totals = {}
    for e in expenses_db:
        totals[e.category] = totals.get(e.category, 0) + e.amount
    return totals

@router.get("/export")
def export():
    """Export current expenses to expenses_export.csv in project root."""
    export_to_csv("expenses_export.csv", [e.dict() for e in expenses_db])
    return {"message": "Exported to expenses_export.csv"}

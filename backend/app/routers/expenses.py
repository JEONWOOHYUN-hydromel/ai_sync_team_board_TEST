from datetime import datetime

from fastapi import APIRouter, HTTPException

from app.database import expenses, next_expense_id
from app.models.expense import Expense
from app.schemas.expense import ExpenseCreate, ExpenseResponse

router = APIRouter(prefix="/expenses", tags=["expenses"])


@router.get("", response_model=list[ExpenseResponse])
def list_expenses(user_id: int | None = None):
    if user_id is None:
        return expenses
    return [expense for expense in expenses if expense.user_id == user_id]


@router.post("", response_model=ExpenseResponse, status_code=201)
def create_expense(payload: ExpenseCreate):
    expense = Expense(
        id=next_expense_id(),
        user_id=payload.user_id,
        menu_name=payload.menu_name,
        amount=payload.amount,
        category=payload.category,
        memo=payload.memo,
        spent_at=datetime.now(),
    )
    expenses.append(expense)
    return expense


@router.get("/statistics")
def expense_statistics():
    # TODO: Implement monthly totals, category totals, and user filters.
    # The response contract is intentionally undecided for the next sprint.
    raise HTTPException(status_code=501, detail="Expense statistics API is not implemented yet")

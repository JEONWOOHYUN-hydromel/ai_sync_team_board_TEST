from datetime import datetime

from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    user_id: int = 1
    menu_name: str
    amount: int = Field(gt=0)
    category: str = "lunch"
    memo: str | None = None


class ExpenseResponse(BaseModel):
    id: int
    user_id: int
    menu_name: str
    amount: int
    category: str
    memo: str | None
    spent_at: datetime

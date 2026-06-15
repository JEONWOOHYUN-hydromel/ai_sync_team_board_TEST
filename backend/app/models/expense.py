from dataclasses import dataclass
from datetime import datetime


@dataclass
class Expense:
    id: int
    user_id: int
    menu_name: str
    amount: int
    category: str
    memo: str | None
    spent_at: datetime

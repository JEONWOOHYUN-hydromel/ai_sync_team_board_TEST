from datetime import datetime, timedelta

from app.models.expense import Expense
from app.models.group_order import GroupOrder
from app.models.menu import Menu
from app.models.user import User

users = [
    User(id=1, name="Mina", email="mina@example.com"),
    User(id=2, name="Jun", email="jun@example.com"),
]

menus = [
    Menu(
        id=1,
        name="Kimchi Fried Rice",
        category="korean",
        price=7500,
        tags=["rice", "spicy", "warm"],
        vendor="Campus Bunsik",
        available=True,
    ),
    Menu(
        id=2,
        name="Chicken Mayo Bowl",
        category="korean",
        price=8500,
        tags=["rice", "protein", "popular"],
        vendor="Jungle Kitchen",
        available=True,
    ),
    Menu(
        id=3,
        name="Cold Soba",
        category="japanese",
        price=9000,
        tags=["noodle", "cold", "light"],
        vendor="Noodle Lab",
        available=True,
    ),
    Menu(
        id=4,
        name="Vegan Bibimbap",
        category="vegan",
        price=9500,
        tags=["rice", "vegan", "healthy"],
        vendor="Green Plate",
        available=True,
    ),
    Menu(
        id=5,
        name="Toast Set",
        category="snack",
        price=6200,
        tags=["quick", "bread", "cheap"],
        vendor="Morning Cart",
        available=False,
    ),
]

group_orders = [
    GroupOrder(
        id=1,
        menu_id=2,
        title="Chicken Mayo Bowl lunch party",
        organizer_id=1,
        participant_ids=[1],
        max_participants=5,
        deadline=datetime.now() + timedelta(hours=2),
        status="open",
    ),
    GroupOrder(
        id=2,
        menu_id=3,
        title="Cold soba after algorithm study",
        organizer_id=2,
        participant_ids=[2, 1],
        max_participants=4,
        deadline=datetime.now() + timedelta(minutes=40),
        status="open",
    ),
]

expenses = [
    Expense(
        id=1,
        user_id=1,
        menu_name="Kimchi Fried Rice",
        amount=7500,
        category="lunch",
        memo="Quick meal before standup",
        spent_at=datetime.now() - timedelta(days=1),
    )
]


def next_expense_id() -> int:
    return max((expense.id for expense in expenses), default=0) + 1

from datetime import datetime

from pydantic import BaseModel


class GroupOrderResponse(BaseModel):
    id: int
    menu_id: int
    title: str
    organizer_id: int
    participant_ids: list[int]
    max_participants: int
    deadline: datetime
    status: str


class JoinGroupOrderRequest(BaseModel):
    user_id: int
    message: str | None = None


class JoinGroupOrderResponse(BaseModel):
    order_id: int
    user_id: int
    status: str
    note: str

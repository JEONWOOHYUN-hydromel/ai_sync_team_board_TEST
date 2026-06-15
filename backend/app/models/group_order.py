from dataclasses import dataclass
from datetime import datetime


@dataclass
class GroupOrder:
    id: int
    menu_id: int
    title: str
    organizer_id: int
    participant_ids: list[int]
    max_participants: int
    deadline: datetime
    status: str

from dataclasses import dataclass


@dataclass
class Menu:
    id: int
    name: str
    category: str
    price: int
    tags: list[str]
    vendor: str
    available: bool = True

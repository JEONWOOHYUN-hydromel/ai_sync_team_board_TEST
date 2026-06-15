from pydantic import BaseModel, Field


class MenuResponse(BaseModel):
    id: int
    name: str
    category: str
    price: int
    tags: list[str]
    vendor: str
    available: bool


class MenuRecommendRequest(BaseModel):
    mood: str = Field(default="any", examples=["warm", "light", "quick"])
    budget: int = Field(default=9000, ge=0)
    dietary_tags: list[str] = Field(default_factory=list)


class MenuRecommendation(BaseModel):
    menu: MenuResponse
    score: int
    reason: str

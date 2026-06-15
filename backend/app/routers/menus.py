from fastapi import APIRouter, Query

from app.database import menus
from app.schemas.menu import MenuRecommendRequest, MenuRecommendation, MenuResponse
from app.services.recommendation_service import recommend_menus

router = APIRouter(prefix="/menus", tags=["menus"])


@router.get("", response_model=list[MenuResponse])
def list_menus(
    category: str | None = Query(default=None),
    max_price: int | None = Query(default=None, ge=0),
):
    result = menus
    if category:
        result = [menu for menu in result if menu.category == category]
    if max_price is not None:
        result = [menu for menu in result if menu.price <= max_price]
    return result


@router.post("/recommend", response_model=list[MenuRecommendation])
def recommend(request: MenuRecommendRequest):
    return recommend_menus(request, menus)

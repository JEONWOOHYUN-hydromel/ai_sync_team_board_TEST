from app.models.menu import Menu
from app.schemas.menu import MenuRecommendRequest, MenuRecommendation


def recommend_menus(request: MenuRecommendRequest, menu_items: list[Menu]) -> list[MenuRecommendation]:
    recommendations: list[MenuRecommendation] = []

    for menu in menu_items:
        if not menu.available:
            continue

        score = 40
        reasons: list[str] = []

        if menu.price <= request.budget:
            score += 25
            reasons.append("within budget")
        else:
            score -= 20
            reasons.append("over budget")

        if request.mood in menu.tags:
            score += 20
            reasons.append(f"matches mood '{request.mood}'")

        tag_matches = sorted(set(request.dietary_tags).intersection(menu.tags))
        if tag_matches:
            score += 10 * len(tag_matches)
            reasons.append("matches tags: " + ", ".join(tag_matches))

        recommendations.append(
            MenuRecommendation(
                menu=menu.__dict__,
                score=score,
                reason=", ".join(reasons) or "default campus meal option",
            )
        )

    return sorted(recommendations, key=lambda item: item.score, reverse=True)[:3]

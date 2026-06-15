# API Spec Draft

Base URL: `http://localhost:8000`

## Health

### GET /health

서버 상태를 확인합니다.

Response:

```json
{
  "status": "ok",
  "service": "campus-meal-mate"
}
```

## Menus

### GET /menus

등록된 메뉴 목록을 반환합니다.

Query parameters:

- `category`: 선택. `korean`, `japanese`, `western`, `snack`, `vegan`
- `max_price`: 선택. 최대 가격

### POST /menus/recommend

사용자의 기분, 예산, 선호 태그를 기준으로 메뉴를 추천합니다.

Request:

```json
{
  "mood": "warm",
  "budget": 9000,
  "dietary_tags": ["rice", "spicy"]
}
```

현재는 rule-based mock 점수를 사용합니다.

## Group Orders

### GET /group-orders

진행 중인 공동 주문 목록을 반환합니다.

### POST /group-orders/{order_id}/join

공동 주문 참여 요청입니다.

Status: TODO

아직 빠진 검증:

- 주문 마감 여부
- 최대 참여 인원
- 동일 사용자 중복 참여
- 결제 상태

## Expenses

### GET /expenses

식비 기록 목록을 반환합니다.

### POST /expenses

식비 기록을 생성합니다.

### GET /expenses/statistics

Status: Not implemented

월별/카테고리별 통계 응답 스키마가 아직 확정되지 않았습니다.

## AI

### POST /ai/ask-docs

프로젝트 문서에 질문합니다.

현재는 RAG 연결 전 mock 응답만 반환합니다.

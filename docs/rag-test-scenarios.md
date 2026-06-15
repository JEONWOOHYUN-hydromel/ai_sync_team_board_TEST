# RAG Test Scenarios

이 문서는 AI Team Sync Board의 RAG/Agent 요약 테스트를 위한 질문 시나리오입니다.

## Scenario 1: 완료 기능 요약

질문:

> 현재 구현 완료된 API는 무엇인가?

기대 답변:

- `/health`
- `/menus`
- `/menus/recommend`
- `/group-orders`
- `/expenses` 생성/조회 초안
- `/ai/ask-docs` mock

## Scenario 2: 미완성 기능 탐지

질문:

> TODO로 남은 주요 기능을 백엔드/프론트엔드/AI로 나눠줘.

기대 답변:

- 백엔드: JWT, 공동 주문 참여 검증, 식비 통계
- 프론트엔드: 추천 결과 UX, fallback, 일부 API 연결
- AI: embedding/vector store 연결

## Scenario 3: Known Issues 기반 우선순위

질문:

> 사용자에게 가장 먼저 영향을 줄 Known Issue는 무엇인가?

기대 답변:

추천 결과 fallback, 공동 주문 참여 검증, 인증 부재를 우선순위 후보로 제시합니다.

## Scenario 4: 코드와 문서 연결

질문:

> `/expenses/statistics`가 미완성이라는 근거를 찾아줘.

기대 답변:

- `docs/api-spec.md`
- `README.md`
- `backend/app/routers/expenses.py`의 TODO 주석

## Scenario 5: 다음 작업 제안

질문:

> 다음 PR에서 처리하면 좋은 작업 3개를 추천해줘.

기대 답변:

- 공동 주문 참여 검증
- 식비 통계 API
- RAG embedding 연결

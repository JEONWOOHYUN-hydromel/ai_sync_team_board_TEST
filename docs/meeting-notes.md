# Meeting Notes

## 2026-06-15 Kickoff

참석자: backend, frontend, ai integration 담당

논의 내용:

- Campus Meal Mate는 완성 서비스가 아니라 GitHub 진행 상황 요약 테스트용 프로젝트로 구성한다.
- 코드와 문서에 명확한 TODO를 남겨 AI Team Sync Board가 미완성 항목을 탐지할 수 있게 한다.
- FastAPI는 실행 가능한 수준으로 만들되 DB는 인메모리로 유지한다.
- React는 실제 제품 UI보다 기능 흐름 확인용 화면에 집중한다.

결정 사항:

- 메뉴 추천은 점수 기반 mock으로 먼저 구현한다.
- 공동 주문 참여 API는 라우트만 만들고 검증 TODO를 남긴다.
- 식비 통계는 다음 스프린트 범위로 분리한다.
- RAG는 `/ai/ask-docs` mock 응답과 문서 시나리오를 먼저 준비한다.

## Open Questions

- 공동 주문 참여자의 결제 상태를 어디에 저장할 것인가?
- 식비 통계 기준은 결제일인가, 식사일인가?
- 메뉴 추천에 날씨/시간대 데이터를 연결할 것인가?
- RAG 문서 범위는 `docs/`만 볼 것인가, 코드 TODO까지 포함할 것인가?

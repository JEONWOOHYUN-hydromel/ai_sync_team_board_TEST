# Campus Meal Mate

Campus Meal Mate는 대학생과 부트캠프 교육생이 오늘 먹을 메뉴를 추천받고, 함께 주문할 사람을 모으고, 식비를 기록할 수 있는 캠퍼스 식사 관리 서비스입니다.

이 저장소는 완성된 제품이 아니라 **AI Team Sync Board의 GitHub 진행 상황 요약/RAG/Agent 테스트**를 위한 개발 중간 상태 스냅샷입니다. 현재 구현률은 약 50~60% 수준을 목표로 구성되어 있으며, 일부 기능은 동작하고 일부 기능은 TODO와 mock으로 남겨두었습니다.

## 현재 완료된 기능

- FastAPI 기본 서버 구조
- `GET /health` 상태 확인
- `GET /menus` 메뉴 목록 조회
- `POST /menus/recommend` 단순 점수 기반 메뉴 추천 mock
- `GET /group-orders` 공동 주문 목록 조회
- `POST /expenses` 식비 기록 생성 초안
- `GET /expenses` 식비 기록 조회 초안
- `POST /ai/ask-docs` RAG 연결 예정 mock 응답
- React 기본 라우팅과 화면 목업
- 메뉴 추천, 공동 주문, 식비 기록, 문서 질문 화면의 초기 UI

## 진행 중인 기능

- JWT 로그인/사용자 인증
- 공동 주문 참여 API 검증 로직
- 식비 통계 API
- 추천 결과 UX 개선
- API 에러/빈 결과 fallback 처리
- 실제 문서 embedding 기반 RAG 연결

## 미완성 기능

- 알림 기능
- 관리자 기능
- 실제 DB 마이그레이션
- 공동 주문 마감/정산 정책
- 식비 카테고리별 월간 통계
- 추천 모델 고도화
- 프론트엔드 상태 관리 정리

## Known Issues

- 추천 결과가 비어 있을 때 fallback 메시지가 부족합니다.
- 공동 주문 참여 API는 TODO 상태이며 중복 참여, 마감 여부, 인원 제한을 아직 검증하지 않습니다.
- `/expenses/statistics`는 엔드포인트만 남겨져 있고 아직 구현되지 않았습니다.
- RAG 문서 검색은 실제 embedding/vector DB 없이 mock 응답을 반환합니다.
- 프론트엔드 일부 API 호출은 mock 또는 TODO 주석으로 남아 있습니다.
- 인증이 없어서 모든 API가 임시 사용자 기준으로 동작합니다.

## 실행 방법

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

기본 주소: `http://localhost:8000`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

기본 주소: `http://localhost:5173`

## API 예시

```bash
curl http://localhost:8000/health
curl http://localhost:8000/menus
curl -X POST http://localhost:8000/menus/recommend ^
  -H "Content-Type: application/json" ^
  -d "{\"mood\":\"warm\",\"budget\":9000,\"dietary_tags\":[\"rice\"]}"
```

## AI Team Sync Board에서 테스트할 질문 예시

- 이 저장소에서 완료된 백엔드 기능은 무엇인가?
- 아직 TODO로 남은 기능을 우선순위별로 요약해줘.
- Campus Meal Mate의 RAG 테스트 시나리오는 어디에 정리되어 있는가?
- 공동 주문 기능은 어느 정도 구현되어 있고 어떤 검증이 빠져 있는가?
- 식비 통계 API가 왜 아직 완료되지 않았는가?
- 프론트엔드에서 실제 API와 연결된 화면과 mock/TODO 상태인 화면을 구분해줘.
- Known Issues 중 사용자 경험에 가장 큰 영향을 줄 이슈는 무엇인가?
- 다음 스프린트에서 처리할 만한 GitHub Issue 3개를 추천해줘.

# Troubleshooting

## Backend server does not start

확인할 것:

- `backend` 디렉터리에서 실행했는지 확인
- `pip install -r requirements.txt` 실행 여부 확인
- `uvicorn app.main:app --reload` 명령 사용 여부 확인

## CORS error from frontend

현재 개발 환경에서는 `http://localhost:5173`을 허용합니다.

TODO:

- 환경변수 기반 CORS origin 분리
- 운영 환경 origin 설정

## Empty recommendation result

현재 추천 로직은 mock 점수 기반입니다. 예산이 너무 낮거나 필터가 과도하면 결과가 비어 보일 수 있습니다.

TODO:

- fallback 메뉴 메시지 추가
- 최소 1개 추천 보장 정책 검토

## Expenses statistics returns 501

`/expenses/statistics`는 아직 미완성입니다. 월별 합계, 카테고리별 합계, 사용자별 필터 기준이 확정된 뒤 구현할 예정입니다.

## Ask Docs returns generic answer

`/ai/ask-docs`는 실제 RAG가 아니라 mock 응답입니다. embedding 연결 전까지는 질문 키워드와 TODO 힌트만 반환합니다.

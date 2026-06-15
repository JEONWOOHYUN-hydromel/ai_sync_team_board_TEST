# Campus Meal Mate Project Plan

## 목표

Campus Meal Mate는 교육생들이 점심/저녁 메뉴를 빠르게 고르고, 같이 주문할 사람을 모으며, 개인 식비를 기록하도록 돕는 서비스입니다.

이번 스냅샷의 목적은 완성된 기능 제공이 아니라 AI Team Sync Board가 GitHub 변경 사항과 문서를 읽고 "개발 중간 상태"를 요약할 수 있는지 테스트하는 것입니다.

## 현재 단계

현재는 MVP 중간 단계입니다.

- 메뉴 데이터와 추천 mock은 동작합니다.
- 공동 주문 목록 조회는 동작합니다.
- 공동 주문 참여 로직은 TODO입니다.
- 식비 생성/조회 초안은 동작합니다.
- 통계와 RAG는 mock 또는 미완성입니다.

## Milestone 1: Skeleton and Mock APIs

- FastAPI 앱 구조 생성
- 메뉴 목록 조회
- 메뉴 추천 mock
- 공동 주문 목록 조회
- 식비 생성/조회 초안
- React 화면 목업

상태: 진행 중, 약 70%

## Milestone 2: Auth and Validation

- JWT 로그인
- 사용자별 데이터 분리
- 공동 주문 참여 검증
- API 에러 처리 정리

상태: 미시작

## Milestone 3: AI/RAG

- 프로젝트 문서 chunking
- embedding 생성
- vector store 연결
- `/ai/ask-docs` 실제 검색 응답

상태: 설계만 완료

## Milestone 4: Expense Insights

- 일별/월별 통계
- 카테고리별 합계
- 예산 초과 알림
- 프론트엔드 차트

상태: 미완성

## 위험 요소

- 인증이 늦어지면 사용자별 데이터 분리가 어려워질 수 있습니다.
- 추천 점수 로직은 mock 수준이라 실제 만족도 검증이 필요합니다.
- 식비 통계는 데이터 모델 확정 전까지 변경 가능성이 큽니다.

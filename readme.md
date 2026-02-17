# 코드베이스 한눈에

초심자가 어떤 코드베이스라도 빠르게 파악할 수 있도록 **1페이지 지도 / 핵심 흐름 / 용어집**을 생성하는 웹 애플리케이션입니다.

## 핵심 가치
- **1페이지 규격**: 구조를 요약해서 진입장벽 감소
- **커리큘럼형 온보딩**: 무엇부터 읽어야 하는지 단계 제시
- **근거 기반 설명**: 파일/폴더 단위 분석 결과를 기반으로 산출물 제공

## 실행 방법
### 1) 로컬 실행
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
- 브라우저: `http://localhost:8000`

### 2) 도커 실행
```bash
docker compose up --build
```
- 브라우저: `http://localhost:8000`

## 사용 흐름
1. 분석할 코드베이스 경로 입력
2. 분석 버튼 클릭
3. 1페이지 지도 / 핵심 흐름 / 용어집 확인

## 프로젝트 구조
```text
app/
  main.py          # FastAPI 엔트리포인트
  analyzer.py      # 코드베이스 요약 로직
  templates/
    index.html     # UI
  static/
    style.css      # 스타일
spec.md            # 제품/아키텍처 명세
Dockerfile
```

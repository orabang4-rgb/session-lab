# Session Lab

FastAPI 기반 세션 인증 실습 프로젝트

## 프로젝트 목적

웹 서비스에서 세션을 활용하여 사용자의 로그인 상태를 유지하는 원리를 이해한다.

## 주요 기능

- 사용자 로그인 및 로그아웃
- 무작위 세션 ID 생성
- 브라우저 쿠키 관리
- 서버 측 세션 저장 및 조회
- 로그인 상태 유지 및 확인

## 기술 스택

Python · FastAPI · Uvicorn · HTML · CSS

## 실행 방법

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8001
```

## 로컬 서버 접속 주소

http://127.0.0.1:8001

위 주소는 로컬 개발 환경에서 FastAPI 서버를 실행한 후 접속할 수 있습니다. 현재 프로젝트는 외부 서버에 배포되지 않은 교육용 실습 프로젝트입니다.

## 학습 기록

- goorm AX 풀스택 개발 교육
- 2026.11.27 팀 미션
- 담당 주제: Session

## 참고 사항

본 프로젝트는 세션의 작동 원리를 설명하기 위한 교육용 프로젝트입니다. 실제 비밀번호 검증 및 영구 세션 저장소, 세션 만료 처리는 구현하지 않았습니다.

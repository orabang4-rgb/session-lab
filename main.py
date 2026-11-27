
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from html import escape
import secrets

app = FastAPI(title="Session Lab")

# 서버에 사용자 정보를 저장할 세션 저장소
sessions = {}


# 1. 메인 페이지
@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    # 브라우저 쿠키에서 세션 ID 가져오기
    session_id = request.cookies.get("session_id")

    # 서버에 해당 세션이 존재하는지 확인
    user = sessions.get(session_id)

    if user:
        status = "로그인 상태"
        username = escape(user["username"])
        session_display = escape(session_id[:12]) + "..."

        content = f"""
        <h2>{username}님, 환영합니다!</h2>
        <p>세션을 통해 로그인 상태가 유지됩니다.</p>

        <form action="/logout" method="post">
            <button>로그아웃</button>
        </form>
        """
    else:
        status = "로그아웃 상태"
        username = "없음"
        session_display = "없음"

        content = """
        <h2>세션 로그인 실습</h2>

        <form action="/login" method="post">
            <input name="username"
                   placeholder="사용자 이름"
                   required>
            <button>로그인</button>
        </form>
        """

    return f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1">
        <title>Session Lab</title>

        <style>
            * {{
                box-sizing: border-box;
            }}

            body {{
                font-family: sans-serif;
                background: #0e2237;
                color: white;
                padding: 40px 20px;
            }}

            .container {{
                max-width: 750px;
                margin: auto;
            }}

            .card {{
                background: #19364c;
                padding: 25px;
                border-radius: 15px;
                margin-top: 20px;
            }}

            h1 {{
                color: #67e8f9;
                font-size: 38px;
            }}

            input, button {{
                padding: 14px;
                border: none;
                border-radius: 8px;
                font-size: 16px;
                width: 100%;
                margin-top: 12px;
            }}

            button {{
                background: #22d3ee;
                color: #0e2237;
                font-weight: bold;
                cursor: pointer;
            }}

            button:hover {{
                background: #67e8f9;
            }}

            a {{
                color: #67e8f9;
            }}

            .info {{
                color: #86efac;
                overflow-wrap: anywhere;
            }}
        </style>
    </head>

    <body>
        <div class="container">
            <h1>SESSION LAB</h1>
            <p>FastAPI · Session Authentication</p>

            <div class="card">
                <p>현재 상태: {status}</p>
                {content}
            </div>

            <div class="card">
                <h3>브라우저 쿠키</h3>
                <p>Session ID</p>
                <p class="info">{session_display}</p>
            </div>

            <div class="card">
                <h3>서버 세션 저장소</h3>
                <p>현재 사용자</p>
                <p class="info">{username}</p>
                <p>전체 세션 수: {len(sessions)}</p>
            </div>

            <div class="card">
                <a href="/session">세션 정보 확인</a>
                |
                <a href="/docs">API 문서</a>
            </div>

            <p>goorm AX 풀스택 | Session 실습</p>
        </div>
    </body>
    </html>
    """


# 2. 로그인
@app.post("/login")
def login(request: Request, username: str = Form(...)):

    # 기존 세션 제거
    old_session = request.cookies.get("session_id")
    sessions.pop(old_session, None)

    # 새로운 세션 ID 생성
    session_id = secrets.token_urlsafe(32)

    # 서버에 사용자 정보 저장
    sessions[session_id] = {
        "username": username
    }

    # 메인 페이지로 이동
    response = RedirectResponse(
        url="/",
        status_code=303
    )

    # 브라우저에 세션 ID 저장
    response.set_cookie(
        key="session_id",
        value=session_id,
        httponly=True,
        samesite="lax"
    )

    return response


# 3. 세션 정보 조회
@app.get("/session")
def get_session(request: Request):

    session_id = request.cookies.get("session_id")
    user = sessions.get(session_id)

    if user:
        return {
            "logged_in": True,
            "user": user
        }

    return {
        "logged_in": False,
        "message": "로그인이 필요합니다."
    }


# 4. 로그아웃
@app.post("/logout")
def logout(request: Request):

    session_id = request.cookies.get("session_id")

    # 서버에서 세션 삭제
    sessions.pop(session_id, None)

    response = RedirectResponse(
        url="/",
        status_code=303
    )

    # 브라우저 쿠키 삭제
    response.delete_cookie("session_id")

    return response

---
name: setup-chatbot-env
description: 토요일 챗봇 실습 환경을 설정할 때 씁니다. "챗봇 실습 환경 설정해줘", "venv 만들어줘", "설치가 안 돼요", "pip install이 실패해요", "py를 인식 못 해요"처럼 말하면 실행하세요.
---

# 챗봇 실습 환경 설정

모든 명령은 `app.py`와 `requirements.txt`가 있는 `demos/week-01-saturday-chatbot` 폴더에서 실행합니다. 저장소 맨 위 폴더(`ai15-student-demos`)에서 시작했다면 먼저 그 폴더로 이동한 뒤 아래 순서대로 한 단계씩 진행합니다. 명령은 README와 같습니다. 각 단계의 결과를 수강생에게 한 줄로 알려 주고, 막히면 맨 아래 표를 보세요.

## 지켜야 할 것

- API 키를 묻지 않고 화면에 출력하지 않습니다. `.env`는 열어서 내용을 보여 주지 않습니다.
- 이미 있는 `.env`와 `.venv`는 덮어쓰거나 지우지 않습니다.
- 실제 API 호출은 하지 않습니다. 확인은 샘플 모드와 `unittest`로 합니다.

## 순서

1. **Python 버전 확인**: 최소 3.11 이상이 필요하고 실습 기준은 3.11입니다.
   - Windows: `py -3.11 --version`
   - Mac: `python3.11 --version`
   - 3.12 이상만 있으면 명령의 `3.11`을 그 버전으로 바꿔 씁니다. 3.10 이하만 있으면 3.11 이상을 먼저 설치하게 안내합니다.
2. **가상환경 만들기**: `.venv`가 이미 있으면 새로 만들지 않고 3단계로 갑니다.
   - Windows: `py -3.11 -m venv .venv`
   - Mac: `python3.11 -m venv .venv`
3. **패키지 설치**: 가상환경의 Python으로 설치합니다.
   - Windows: `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`
   - Mac: `./.venv/bin/python -m pip install -r requirements.txt`
4. **설치 점검**: 같은 Python으로 `-m pip check`를 실행합니다. `No broken requirements found.`가 나와야 합니다.
5. **`.env` 만들기**: `.env`가 없을 때만 `.env.example`을 복사해 `.env`로 저장합니다. 이미 있으면 그대로 둡니다.
6. **키 안내**: 수강생이 `.env`를 직접 열어 `OPENAI_API_KEY=`와 `ANTHROPIC_API_KEY=` 뒤에 키를 붙여넣고 저장하게 합니다. 키가 없어도 샘플 모드는 바로 쓸 수 있다고 알려 줍니다.
7. **테스트**: 가상환경 Python으로 `-m unittest test_poc`를 실행합니다. 모두 `OK`여야 합니다.
8. **앱 실행 안내**: 아래 명령을 수강생에게 알려 주고 직접 실행하게 합니다. 브라우저에서 [127.0.0.1:8515](http://127.0.0.1:8515/)를 열고 왼쪽 **실행 방식**이 **샘플**인지 확인합니다. 멈출 때는 터미널에서 `Ctrl+C`를 누릅니다.
   - Windows: `.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8515`
   - Mac: `./.venv/bin/python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8515`

## 자주 막히는 곳

| 증상 | 대처 |
|---|---|
| `py`를 인식하지 못합니다 | `python --version`으로 3.11 이상이 나오는지 확인하세요. 맞으면 명령의 `py -3.11`을 `python`으로 바꿉니다. 안 나오면 [python.org](https://www.python.org/downloads/)에서 설치하고 터미널을 새로 엽니다. |
| PowerShell에서 스크립트 실행 정책 오류가 납니다 | 이 절차는 `activate`를 쓰지 않고 `.venv`의 `python.exe`를 직접 부르므로 정책을 바꿀 필요가 없습니다. 명령을 위와 같이 쓰고 있는지 확인하세요. |
| 3.11이 아닌 버전이 잡힙니다 | 명령의 `3.11`을 설치된 버전으로 바꾸거나 3.11 이상을 설치합니다. 3.10 이하에서는 `langchain-core`가 설치되지 않습니다. |
| `pip install`이 실패하거나 예전 환경 같습니다 | `.venv`의 Python 버전이 3.11 이상인지 `.\.venv\Scripts\python.exe --version`으로 확인합니다. 낮으면 수강생에게 확인받고 `.venv` 폴더를 지운 뒤 2단계부터 다시 합니다. |
| 포트 8515가 이미 사용 중입니다 | 먼저 켠 터미널에서 `Ctrl+C`로 멈추고 다시 실행합니다. 그래도 같으면 명령 끝의 `8515`를 `8516`으로 바꾸고 브라우저 주소의 포트도 맞춥니다. |
| 앱에서 "키 설정 필요"가 보입니다 | **실행 방식**을 **샘플**로 바꾸거나 `.env`에 키를 넣고 앱을 `Ctrl+C`로 멈춘 뒤 다시 켭니다. |

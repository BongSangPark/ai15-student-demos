# 수요일 실습 · 가상환경 챗봇

콘솔에서 모델 응답 한 건을 JSON 원문과 Python `dict`로 비교합니다. 이어서 같은 응답 함수를 Streamlit 채팅에 연결합니다. 학생 실습은 API 키 없이 진행합니다.

## 가상환경 만들기

Python 3.11을 준비하고 VS Code에서 `demos/week-01-wednesday-chatbot` 폴더를 여세요. 아래 명령은 이 폴더의 터미널에서 실행합니다.

**Windows PowerShell**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

PowerShell에서 활성화 스크립트 실행을 막으면 아래 명령의 `python`을 `.\.venv\Scripts\python.exe`로 바꿔 실행하세요.

**Mac**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**공통**

```text
python -c "import sys; print(sys.executable)"
python -m pip --version
python -m pip install -r requirements.txt
```

앞의 두 명령에 표시되는 경로에 `.venv`가 들어 있는지 확인하세요. 패키지를 설치한 뒤에는 샘플을 로컬에서 실행합니다.

## 콘솔과 웹 채팅 실행하기

```text
python console.py
python -m streamlit run app.py
```

콘솔은 “가상환경은 왜 만드나요?”에 대한 JSON 원문과 `JsonOutputParser`가 만든 `dict`를 차례로 보여 줍니다. `answer`는 설명이고 `example`은 명령이나 예시입니다.

Streamlit을 열고 같은 브라우저 탭에서 아래 두 질문을 차례로 입력하세요. 질문과 답변 말풍선이 네 개 보이면 성공입니다. 터미널에서 `Ctrl+C`를 누르면 앱이 종료됩니다.

1. 가상환경은 왜 만드나요?
2. 이 환경에 패키지는 어떻게 설치하나요?

## 코드 읽는 순서

1. `console.py`에서 `answer(model, question)` 호출을 찾으세요. 반환값은 `(JSON 원문, 파싱한 dict)`입니다.
2. `chat_chain.py`에서 `prompt | model`이 한 번 실행되는 줄을 보세요. 같은 응답의 문법을 확인한 뒤 `JsonOutputParser`에 넘깁니다. `answer`와 `example`이 빠졌거나 빈 문자열이면 필드 이름을 알려 줍니다. 모델을 바꾸려면 `answer`의 첫 인자에 다른 LangChain 채팅 모델을 넣으면 됩니다.
3. `app.py`에서 본문과 `st.sidebar`를 찾으세요. `st.chat_input`으로 받은 질문을 같은 함수에 넘긴 뒤 `dict`의 `answer`를 `st.chat_message`로 보여 줍니다.

Streamlit은 입력할 때마다 `app.py`를 위에서부터 다시 실행합니다. 같은 탭의 `st.session_state`에 성공한 질문과 답을 담아 두고 말풍선을 다시 그립니다. 답변 함수는 이전 문답과 지금 질문을 모델에 함께 넘깁니다. 샘플 모델은 현재 질문에 해당하는 예시를 골라 답합니다. 탭을 새로고침하면 새 세션에서 시작합니다.

## 강사용 실제 API 시연

이 폴더의 `.env.example`을 `.env`로 복사해 `OPENAI_API_KEY=` 뒤에 본인 키를 넣으세요. 터미널에 설정한 `OPENAI_API_KEY`가 있으면 그 값을 먼저 씁니다.

콘솔에서 `python console.py --live`를 실행하면 OpenAI에 한 번 요청합니다. Streamlit에서는 사이드바의 **답변 모드**에서 **OpenAI API**를 선택하고 질문을 보낼 때 요청합니다. 이전 문답도 함께 전송되며 비용이 들 수 있습니다. 기본 **샘플** 모드는 `.env`가 있어도 로컬 예시를 씁니다.

## VS Code에서 내 GitHub에 올리기

1. GitHub에서 학생용 저장소를 **Fork**한 뒤 VS Code의 **Git: Clone**으로 내 포크를 받으세요. 실습 파일을 수정한 뒤에는 포크 저장소의 루트를 VS Code로 열어 **소스 제어**를 확인하세요.
2. 올릴 실습 파일만 파일 옆 `+` 버튼으로 스테이징하세요. `.env`와 `.venv/`는 Git에서 제외됩니다. `.env.example`을 올릴 때는 키 값이 비어 있는지 확인하세요.
3. 변경 내용을 적고 **커밋**한 뒤 **푸시**하세요. GitHub에서 내 포크를 열어 새 커밋과 실습 폴더가 보이는지 확인하세요.

# 수요일 실습 · 가상환경 챗봇

콘솔에서 모델 응답 한 건을 JSON 원문과 Python `dict`로 비교합니다. 이어서 같은 응답 함수를 Streamlit 채팅에 연결합니다. 학생 실습은 API 키 없이 진행합니다.

## Claude에게 환경 설정 맡기기

VS Code나 Claude Code에서 `app.py`가 들어 있는 `demos/week-01-wednesday-chatbot` 폴더를 프로젝트로 여세요. Claude Code 채팅에 `/setup-wednesday-chatbot-env`를 입력하거나 “이 수요일 챗봇 폴더에 Python 3.11 가상환경을 만들고 샘플 앱까지 실행해 줘”라고 요청하세요. Claude가 내 PC에서 [환경 설정 스킬](.claude/skills/setup-wednesday-chatbot-env/SKILL.md)을 따라 설치와 확인을 진행합니다.

## 직접 설치하고 실행하기

VS Code에서 **터미널 → 새 터미널**을 열고 `app.py`와 `requirements.txt`가 있는 폴더인지 확인하세요. 아래에서 내 터미널에 맞는 명령을 한 줄씩 실행하세요. 첫 줄에 Python 3.11이 표시되어야 합니다. Windows에서 `py`가 없으면 `python --version`을 확인해 3.11일 때 첫 두 줄의 `py -3.11`을 `python`으로 바꿔 쓰세요. 3.11이 없다면 설치한 뒤 터미널을 다시 여세요.

이 폴더에 이미 `.venv`가 있으면 아래에 적힌 가상환경 Python 경로에 `--version`을 붙여 확인하세요. 3.11이 표시되고 `.venv/pyvenv.cfg`에 `include-system-site-packages = false`가 있으면 `-m venv .venv` 줄을 건너뛰세요. 다른 버전이거나 실행이 안 되거나 컴퓨터 기본 Python의 패키지를 함께 읽는 가상환경은 그대로 두고 강사에게 알려 주세요.

이 실습 앱을 예전에 실행해 둔 터미널이 있다면 그 터미널을 클릭하고 `Ctrl+C`를 눌러 입력 줄이 돌아오는지 확인하세요. 아래 목록의 마지막 명령으로 다시 켠 뒤 터미널에 새로 표시된 **Local URL**을 여세요.

**Windows PowerShell**

```powershell
py -3.11 --version
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -c "import sys, streamlit, langchain_core, langchain_openai, langsmith, openai, dotenv; print(sys.executable)"
.\.venv\Scripts\python.exe console.py
.\.venv\Scripts\python.exe -m streamlit run app.py
```

**Windows Git Bash**

```bash
py -3.11 --version
py -3.11 -m venv .venv
./.venv/Scripts/python.exe -m pip install -r requirements.txt
./.venv/Scripts/python.exe -m pip check
./.venv/Scripts/python.exe -X utf8 -c "import sys, streamlit, langchain_core, langchain_openai, langsmith, openai, dotenv; print(sys.executable)"
./.venv/Scripts/python.exe -X utf8 console.py
./.venv/Scripts/python.exe -m streamlit run app.py
```

**Mac**

```bash
python3.11 --version
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python -c "import sys, streamlit, langchain_core, langchain_openai, langsmith, openai, dotenv; print(sys.executable)"
.venv/bin/python console.py
.venv/bin/python -m streamlit run app.py
```

`pip check`에서 `No broken requirements found.`가 나오고 `import` 확인 줄이 이 폴더의 `.venv` 안에 있는 Python 경로를 표시하면 설치를 마친 것입니다. `.venv`는 Git에 올리지 않고 각자 PC에서 만듭니다.

### VS Code에서 사용할 Python 고르기

명령 팔레트(Windows `Ctrl+Shift+P`, Mac `Cmd+Shift+P`)에서 **Python: Select Interpreter**를 검색하세요. 이 폴더의 `.venv`를 고르세요. 목록에 없으면 **Enter interpreter path**에서 Windows는 `.venv\Scripts\python.exe`, Mac은 `.venv/bin/python`을 지정하세요. 이 설정은 VS Code의 Python 실행과 디버깅에 적용됩니다.

`streamlit run app.py`만 입력하면 터미널이 컴퓨터에 따로 설치된 전역 Streamlit을 찾아 실행할 수 있습니다. 가상환경에 패키지가 있어도 전역 Python에서는 `No module named 'langchain_openai'`가 나올 수 있어요. 위 명령은 설치와 실행에 같은 `.venv` Python을 사용합니다.

## 콘솔과 웹 채팅 확인하기

콘솔은 “가상환경은 왜 만드나요?”에 대한 JSON 원문과 `JsonOutputParser`가 만든 `dict`를 차례로 보여 줍니다. `answer`는 설명이고 `example`은 명령이나 예시입니다.

Streamlit 사이드바에서 **답변 모드**가 **샘플**인지 확인하고 같은 브라우저 탭에 아래 두 질문을 차례로 입력하세요. 질문과 답변 말풍선이 네 개 보이면 성공입니다. 여기까지 API 키 없이 진행할 수 있습니다. 터미널에서 `Ctrl+C`를 누르면 앱이 종료됩니다.

1. 가상환경은 왜 만드나요?
2. 이 환경에 패키지는 어떻게 설치하나요?

## 코드 읽는 순서

1. `console.py`에서 `answer(model, question)` 호출을 찾으세요. 반환값은 `(JSON 원문, 파싱한 dict)`입니다.
2. `chat_chain.py`에서 `prompt | model`이 한 번 실행되는 줄을 보세요. 같은 응답의 문법을 확인한 뒤 `JsonOutputParser`에 넘깁니다. `answer`와 `example`이 빠졌거나 빈 문자열이면 필드 이름을 알려 줍니다. 모델을 바꾸려면 `answer`의 첫 인자에 다른 LangChain 채팅 모델을 넣으면 됩니다.
3. `app.py`에서 본문과 `st.sidebar`를 찾으세요. `st.chat_input`으로 받은 질문을 같은 함수에 넘긴 뒤 `dict`의 `answer`를 `st.chat_message`로 보여 줍니다.

Streamlit은 입력할 때마다 `app.py`를 위에서부터 다시 실행합니다. 같은 탭의 `st.session_state`에 성공한 질문과 답을 담아 두고 말풍선을 다시 그립니다. 답변 함수는 이전 문답과 지금 질문을 모델에 함께 넘깁니다. 샘플 모델은 현재 질문에 해당하는 예시를 골라 답합니다. 탭을 새로고침하면 새 세션에서 시작합니다.

## 강사용 실제 API 시연

이 폴더의 `.env.example`을 `.env`로 복사해 `OPENAI_API_KEY=` 뒤에 본인 키를 넣으세요. 터미널에 설정한 `OPENAI_API_KEY`가 있으면 그 값을 먼저 씁니다.

위 운영체제별 콘솔 명령 끝에 `--live`를 붙이면 OpenAI에 한 번 요청합니다. Streamlit에서는 사이드바의 **답변 모드**에서 **OpenAI API**를 선택하고 질문을 보낼 때 요청합니다. 이전 문답도 함께 전송되며 비용이 들 수 있습니다. 기본 **샘플** 모드는 `.env`가 있어도 로컬 예시를 씁니다.

## VS Code에서 내 GitHub에 올리기

1. GitHub에서 학생용 저장소를 **Fork**한 뒤 VS Code의 **Git: Clone**으로 내 포크를 받으세요. 실습 파일을 수정한 뒤에는 포크 저장소의 루트를 VS Code로 열어 **소스 제어**를 확인하세요.
2. 올릴 실습 파일만 파일 옆 `+` 버튼으로 스테이징하세요. `.env`와 `.venv/`는 Git에서 제외됩니다. `.env.example`을 올릴 때는 키 값이 비어 있는지 확인하세요.
3. 변경 내용을 적고 **커밋**한 뒤 **푸시**하세요. GitHub에서 내 포크를 열어 새 커밋과 실습 폴더가 보이는지 확인하세요.

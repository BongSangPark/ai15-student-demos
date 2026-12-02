# 수요일 실습 · 가상환경 챗봇

Claude SDK 호출부터 Streamlit 채팅까지 번호 순서로 코드를 읽습니다. 수업에서는 **05번에서 JSON 응답 한 건을 읽고 07번에서 채팅 기록을 만든 뒤**, 루트의 `app.py`에서 두 흐름이 어떻게 만나는지 확인합니다. 콘솔 01–05번은 기본 실행 시 Claude에 요청합니다. API 키 없이 실습할 때는 03–05번에 `--sample`을 붙이고, Streamlit은 기본 화면에서 시작하세요.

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
.\.venv\Scripts\python.exe -c "import sys, streamlit, langchain_core, langchain_anthropic, langsmith, anthropic, dotenv; print(sys.executable)"
.\.venv\Scripts\python.exe examples/02_langchain/05_langchain_output_parser.py --sample
.\.venv\Scripts\python.exe -m streamlit run app.py
```

**Windows Git Bash**

```bash
py -3.11 --version
py -3.11 -m venv .venv
./.venv/Scripts/python.exe -m pip install -r requirements.txt
./.venv/Scripts/python.exe -m pip check
./.venv/Scripts/python.exe -X utf8 -c "import sys, streamlit, langchain_core, langchain_anthropic, langsmith, anthropic, dotenv; print(sys.executable)"
./.venv/Scripts/python.exe -X utf8 examples/02_langchain/05_langchain_output_parser.py --sample
./.venv/Scripts/python.exe -m streamlit run app.py
```

**Mac**

```bash
python3.11 --version
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python -c "import sys, streamlit, langchain_core, langchain_anthropic, langsmith, anthropic, dotenv; print(sys.executable)"
.venv/bin/python examples/02_langchain/05_langchain_output_parser.py --sample
.venv/bin/python -m streamlit run app.py
```

`pip check`에서 `No broken requirements found.`가 나오고 `import` 확인 줄이 이 폴더의 `.venv` 안에 있는 Python 경로를 표시하면 설치를 마친 것입니다. `.venv`는 Git에 올리지 않고 각자 PC에서 만듭니다.

### VS Code에서 사용할 Python 고르기

명령 팔레트(Windows `Ctrl+Shift+P`, Mac `Cmd+Shift+P`)에서 **Python: Select Interpreter**를 검색하세요. 이 폴더의 `.venv`를 고르세요. 목록에 없으면 **Enter interpreter path**에서 Windows는 `.venv\Scripts\python.exe`, Mac은 `.venv/bin/python`을 지정하세요. 이 설정은 VS Code의 Python 실행과 디버깅에 적용됩니다.

`streamlit run app.py`만 입력하면 터미널이 컴퓨터에 따로 설치된 전역 Streamlit을 찾아 실행할 수 있습니다. 가상환경에 패키지가 있어도 전역 Python에서는 `No module named 'langchain_anthropic'`가 나올 수 있어요. 위 명령은 설치와 실행에 같은 `.venv` Python을 사용합니다.

## 콘솔과 웹 채팅 확인하기

05번 콘솔은 “가상환경은 왜 만드나요?”라는 질문의 JSON 원문과 `JsonOutputParser`가 읽은 `dict`를 차례로 보여 줍니다. 마지막에는 `answer`의 설명과 `example`의 명령을 따로 출력합니다. JSON 형식은 모델에 요청할 때 정하고, 파서는 그 응답을 Python 값으로 읽습니다. 어떤 값을 어디에 보여 줄지는 Python 코드에서 고릅니다.

`app.py`를 실행한 뒤 사이드바에서 **답변 모드**가 **샘플**인지 확인하세요. 같은 브라우저 탭에 아래 두 질문을 차례로 입력하세요. 질문과 답변 말풍선이 네 개 보이면 성공입니다. 터미널에서 `Ctrl+C`를 누르면 앱이 종료됩니다.

1. 가상환경은 왜 만드나요?
2. 이 환경에 패키지는 어떻게 설치하나요?

## 코드 읽는 순서

아래 명령은 실습 폴더에서 실행합니다. `python` 대신 위에 나온 내 터미널의 `.venv` Python 경로를 쓰면 됩니다. 01–05번은 파일 위쪽의 `question`을 바꿔 실행해 보세요. 키가 없으면 01·02번은 코드만 읽고 03–05번의 샘플 명령을 쓰세요.

| 순서 | 실행 명령 | 읽을 부분 |
|---|---|---|
| 01 | `python examples/01_claude_sdk/01_sdk_basic.py` | 터미널의 `ANTHROPIC_API_KEY`로 모델명, 지시, 질문을 Claude에 보내기 |
| 02 | `python examples/01_claude_sdk/02_sdk_dotenv.py` | 실습 폴더 루트의 `.env`에서 키를 읽고 Claude에 보내기 |
| 03 | `python examples/01_claude_sdk/03_sdk_functions.py --sample` | `examples/sdk_chat.py`에서 키를 읽고 답을 만드는 함수 |
| 04 | `python examples/02_langchain/04_langchain_console.py --sample` | `prompt \| model`로 연결하고 `chain.invoke`에서 실행하는 흐름 |
| **05** | `python examples/02_langchain/05_langchain_output_parser.py --sample` | **같은 응답에서 JSON 원문, `dict`, 설명과 명령을 확인** |
| 06 | `python -m streamlit run examples/03_streamlit/06_streamlit_layout.py` | 본문, 사이드바, `st.columns`로 만든 두 열 |
| **07** | `python -m streamlit run examples/03_streamlit/07_streamlit_chat.py` | **입력, 말풍선, `st.session_state`에 저장하는 문답** |
| 08 | `python -m streamlit run examples/03_streamlit/08_streamlit_dotenv.py` | 화면의 질문을 `.env`와 Claude SDK에 연결 |
| 09 | `python -m streamlit run examples/03_streamlit/09_streamlit_sdk_chat.py` | 콘솔에서 쓴 `get_reply` 함수에 이전 문답을 전달 |
| 완성본 | `python -m streamlit run app.py` | 07번 채팅에 05번의 응답 읽기를 붙이고 `answer`를 말풍선에 표시 |

05번 콘솔과 최종 앱은 `examples/chat_chain.py`를 함께 씁니다. `prompt | model`로 둘을 연결하고 `chain.invoke`에서 모델을 한 번 실행합니다. `JsonOutputParser`에 넘기기 전에 원문의 JSON 문법을 검사합니다. 파서가 읽은 `answer`나 `example`이 비었거나 문자열이 아니면 문제가 있는 필드를 알려 줍니다.

Streamlit은 입력할 때마다 `app.py`를 위에서부터 다시 실행합니다. 성공한 질문과 답은 서버의 `st.session_state`에 담아 두었다가 같은 세션에서 말풍선을 다시 그릴 때 씁니다. 답변 함수는 이전 문답과 지금 질문을 모델에 함께 넘깁니다. 샘플 모드는 현재 질문에 해당하는 예시를 골라 답합니다. 탭을 새로고침하면 새 세션에서 시작하며, 대화를 영구 저장하는 기능은 없습니다.

## 강사용 실제 API 시연

01번은 터미널 환경 변수 `ANTHROPIC_API_KEY`를 읽습니다. 02번을 실행하려면 이 실습 폴더에서 `.env.example`을 `.env`로 복사하고 `ANTHROPIC_API_KEY=` 뒤에 본인 키를 넣으세요. 01·02번은 실행하면 Claude에 한 번 요청합니다. 03번 이후 API 연동 예제는 터미널 환경 변수를 먼저 확인하고, 비어 있으면 같은 `.env`를 읽습니다.

03–05번은 위 표에서 `--sample`을 빼면 Claude API에 한 번 요청합니다. 05번은 예전 명령의 `--live`를 붙여도 같은 방식으로 실행합니다. 03–05번은 답변과 함께 첫 줄에 **Claude API** 또는 **샘플**을 표시합니다.

08–09번은 사이드바의 **Claude API로 답변 받기**를 선택합니다. 최종 앱은 **답변 모드**에서 **Claude API**를 선택한 뒤 질문을 보낼 때 요청합니다. 09번과 최종 앱은 이전 문답도 함께 보내며 비용이 들 수 있습니다. 샘플 모드에서는 `.env`에 키가 있어도 저장된 예시를 씁니다.

05번과 최종 앱은 Claude API에 `answer`와 `example`을 문자열로 달라고 요청합니다. [Claude API 구조화 출력 문서](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)

API 호출 없이 테스트하려면 `python -m unittest discover -s tests`를 실행하세요.

## VS Code에서 내 GitHub에 올리기

1. GitHub에서 학생용 저장소를 **Fork**한 뒤 VS Code의 **Git: Clone**으로 내 포크를 받으세요. 실습 파일을 수정한 뒤에는 포크 저장소의 루트를 VS Code로 열어 **소스 제어**를 확인하세요.
2. 올릴 실습 파일만 파일 옆 `+` 버튼으로 스테이징하세요. `.env`와 `.venv/`는 Git에서 제외됩니다. `.env.example`을 올릴 때는 키 값이 비어 있는지 확인하세요.
3. 변경 내용을 적고 **커밋**한 뒤 **푸시**하세요. GitHub에서 내 포크를 열어 새 커밋과 실습 폴더가 보이는지 확인하세요.

## Vercel에서 Streamlit 챗봇 배포하기

1. GitHub에 먼저 푸시한 뒤 Vercel에서 Git 저장소를 가져오세요. 예제의 배포 브랜치는 `main`, **Root Directory**는 `demos/week-01-wednesday-chatbot`입니다.
2. Vercel은 Python 3.12에서 `pyproject.toml`의 패키지를 설치합니다. 이 파일에서 진입점으로 지정한 `vercel_app.py`는 Streamlit의 실험적 ASGI 인터페이스인 `st.App`으로 기존 `app.py`를 실행합니다. 내 PC에서는 `requirements.txt`로 같은 버전의 패키지를 설치하고 실습 폴더의 `.venv`로 `python -m streamlit run app.py`를 실행합니다.
3. 이후 `main`에 푸시하면 Vercel이 해당 커밋을 빌드합니다. **Deployments**에서 **Ready**와 Git 커밋을 확인한 뒤 앱을 열고 **샘플** 모드로 위의 두 질문을 보내세요. 질문과 답변이 네 개 보이면 채팅이 연결된 것입니다.

수업에서 쓰는 앱 주소는 [가상환경 챗봇](https://ai15-week1-wednesday-chatbot.vercel.app/)입니다. 앱 주소 뒤에 `/_stcore/health`를 붙여 열면 서버가 응답하는지 확인할 수 있습니다. `200 OK`가 나오면 앱으로 돌아가 두 질문을 보내 보세요.

브라우저는 Vercel의 Streamlit 서버와 WebSocket으로 연결됩니다. 함수 실행이 끝나면 연결도 끊기며, 다시 연결해도 같은 서버 인스턴스가 이어진다는 보장은 없습니다. 대화는 연결된 세션 동안 서버 메모리에 남습니다.

공개 실습은 API 키 없이 **샘플** 모드로 진행합니다. **Claude API** 모드에서는 Python 서버의 LangChain이 Claude를 호출합니다. 이 모드를 실제 배포에서 쓰려면 서버에 유효한 `ANTHROPIC_API_KEY`가 필요하고 호출 비용이 들 수 있습니다.

[Streamlit `st.App`](https://docs.streamlit.io/1.57.0/develop/api-reference/server/st.app) · [Vercel Python Runtime](https://vercel.com/docs/functions/runtimes/python) · [Vercel WebSockets](https://vercel.com/docs/functions/websockets)

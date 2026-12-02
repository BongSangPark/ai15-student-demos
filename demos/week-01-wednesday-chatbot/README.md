# 수요일 실습 · 가상환경 챗봇

VS Code에서 `demos/week-01-wednesday-chatbot` 폴더를 열고 아래 파일을 순서대로 읽으세요. 콘솔 예제는 기본으로 Claude에 요청합니다. 키가 없다면 코드를 읽고 03-1부터 실행하세요.

| 순서 | 기술과 하는 일 | AI에게 맡길 때 쓸 한 줄 |
|---|---|---|
| 1 | **Claude SDK**로 질문을 직접 보내고 답을 받아요. [01-1](examples/01_claude_sdk/01-1_before_refactor.py) | Claude SDK로 이 질문을 한 번 보내고 답변을 터미널에 출력해 줘. |
| 2 | **LangChain**으로 질문, 모델, 응답 읽기를 연결해요. [02-1](examples/02_langchain/02-1_before_refactor.py) | Claude가 JSON으로 답하게 하고 LangChain에서 `answer`만 꺼내 출력해 줘. |
| 3 | **Streamlit**으로 Python 코드에 입력창과 답변을 붙여요. [03-1](examples/03_streamlit/03-1_before_refactor.py) | Streamlit으로 질문 입력칸 하나와 키 없이 볼 샘플 답변을 만들어 줘. |
| 더 보기 | **RAG**로 질문과 관련된 문장을 먼저 찾아 Claude에 함께 보내요. [02-3](examples/02_langchain/02-3_rag_taste.py) | 파일 안의 문장에서 질문과 같은 단어를 찾아 근거로 보내고, 근거가 없으면 멈춰 줘. |

02-1의 `JsonOutputParser`는 모델 뒤에서 JSON을 읽습니다. 02-3은 모델 앞에서 도서관 같은 키워드로 문장을 찾아요. 찾은 문장을 터미널에 먼저 표시하고 그 문장과 질문을 프롬프트에 넣습니다. 질문을 “주차 요금은 얼마인가요?”로 바꾸면 근거가 없다는 안내가 나오고 모델 호출을 건너뜁니다.

03-1은 어떤 질문을 입력해도 준비된 가상환경 답변을 보여 줍니다. 이어서 **05번에서 JSON 응답 한 건을 읽고 07번에서 채팅 기록을 만든 뒤** `app.py`를 열어 보세요.

## 주제별 실습 안내

- [Claude SDK로 질문 보내기](docs/01-claude-sdk.md)
- [LangChain에서 모델 앞뒤에 단계 붙이기](docs/02-langchain.md)
- [Streamlit으로 입력과 답변 보여 주기](docs/03-streamlit.md)
- [가상환경 챗봇 만들고 배포하기](docs/04-vibe-coding-deploy.md)

## Claude에게 환경 설정 맡기기

저장소 루트나 `app.py`가 있는 `demos/week-01-wednesday-chatbot`을 VS Code에서 여세요. Claude Code 채팅에 `/setup-wednesday-chatbot-env`를 입력하거나 “수요일 챗봇 실습 환경과 VS Code Python 실행 메뉴를 설정하고, 04번을 API 키 없이 샘플로 실행해 줘”라고 요청하세요. Claude가 [환경 설정 스킬](.claude/skills/setup-wednesday-chatbot-env/SKILL.md)을 따라 진행합니다. 확장 설치, 화면에서 누를 메뉴, `.venv` 선택은 [VS Code에서 04번 예제 열기](VSCODE.md)를 보세요.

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

[VS Code에서 실습 폴더를 열고 `.venv` 고르기](VSCODE.md#실습-폴더-열고-가상환경-고르기)를 따라 하세요. 04번 실행 메뉴는 위치만 확인하세요. 키 없이 04번을 실행할 때는 [터미널에서 `--sample`을 붙인 명령](VSCODE.md#api-키-없이-04번-실행하기)을 사용하세요.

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

## 리팩토링 전후 비교

각 폴더의 `before_refactor`에서 처음부터 한 번 읽고 `after_refactor`에서 공용 함수를 찾아보세요. 응용 예제에는 샘플 모드, 응답 필드, 대화 기록 등 새로운 기능도 들어 있습니다.

| 폴더 | 리팩토링 전 | 리팩토링 후 | 비교할 부분 |
|---|---|---|---|
| `01_claude_sdk` | [01-1_before_refactor.py](examples/01_claude_sdk/01-1_before_refactor.py) | [01-2_after_refactor.py](examples/01_claude_sdk/01-2_after_refactor.py) | 직접 SDK를 호출해 답을 출력해요. 응용은 `get_reply()`를 쓰고 `--sample`로도 실행해요. |
| `02_langchain` | [02-1_before_refactor.py](examples/02_langchain/02-1_before_refactor.py) | [02-2_after_refactor.py](examples/02_langchain/02-2_after_refactor.py) | 파서로 읽은 `answer`를 출력해요. 응용은 `answer()` 함수로 응답을 받아 원문, `dict`, 설명과 예시도 보여 줘요. |
| `03_streamlit` | [03-1_before_refactor.py](examples/03_streamlit/03-1_before_refactor.py) | [03-2_after_refactor.py](examples/03_streamlit/03-2_after_refactor.py) | 입력칸 하나에서 샘플 답변을 봐요. 응용은 `answer()`를 연결하고 말풍선과 대화 기록을 추가해요. |

실습 폴더에서 아래 명령을 한 줄씩 실행하세요. Windows Git Bash나 Mac에서는 첫 부분을 [설치 안내](#직접-설치하고-실행하기)의 가상환경 Python 경로로 바꿔 쓰세요.

```powershell
.\.venv\Scripts\python.exe examples/01_claude_sdk/01-1_before_refactor.py
.\.venv\Scripts\python.exe examples/01_claude_sdk/01-2_after_refactor.py --sample
.\.venv\Scripts\python.exe examples/02_langchain/02-1_before_refactor.py
.\.venv\Scripts\python.exe examples/02_langchain/02-2_after_refactor.py --sample
.\.venv\Scripts\python.exe examples/02_langchain/02-3_rag_taste.py
.\.venv\Scripts\python.exe -m streamlit run examples/03_streamlit/03-1_before_refactor.py
.\.venv\Scripts\python.exe -m streamlit run examples/03_streamlit/03-2_after_refactor.py
```

키 없이 실행할 때는 `--sample`이 적힌 두 명령과 Streamlit 명령을 사용하세요. 03-1에서는 가상환경 질문을 입력하고, 03-2에서는 **샘플** 모드로 두 번 질문해 말풍선을 확인하세요. 다음 예제를 실행하기 전에 서버를 켠 터미널에서 `Ctrl+C`를 누르세요.

## 음식 추천 목록에 필터 붙이기

`app2.py`에서 **추천 받기**를 누르면 Claude에 음식 추천을 요청합니다. 실습 폴더의 `.env`에 유효한 `ANTHROPIC_API_KEY`가 필요합니다. **출력 결과 보기**를 누르면 파서가 읽은 목록을 JSON으로 확인할 수 있어요. 한식·중식·일식 필터는 받아 둔 목록에서 음식을 고르며, 모델을 다시 호출하지 않습니다.

> 음식 추천을 JSON 목록으로 받고, 받은 목록을 한식·중식·일식으로 골라 볼 수 있게 해 줘. 필터를 바꿀 때는 받은 답을 그대로 써 줘.

```powershell
.\.venv\Scripts\python.exe -m streamlit run app2.py
```

## 강사용 실제 API 시연

01번은 터미널 환경 변수 `ANTHROPIC_API_KEY`를 읽습니다. 02번과 새 입문 콘솔 예제는 실습 폴더의 `.env`도 읽습니다. 아직 파일이 없다면 `.env.example`을 `.env`로 복사하고 `ANTHROPIC_API_KEY=` 뒤에 본인 키를 넣으세요. 실제 API를 사용하는 콘솔 예제는 Claude에 한 번 요청합니다. 02-3은 검색 결과가 있을 때 요청합니다.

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

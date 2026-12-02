---
name: setup-wednesday-chatbot-env
description: Use when a student asks to set up the Wednesday chatbot lab, configure its VS Code Python run menu, run a sample, or fix a Python, pip, Streamlit, or ModuleNotFoundError langchain_anthropic error in that lab. 수요일 챗봇 VS Code 실행 메뉴, 가상환경 설치, 샘플 실행 요청에 사용합니다.
---

# 수요일 챗봇 실습 환경 설정

수강생의 PC에서 아래 순서대로 실행합니다. `app.py`, `examples/`, `requirements.txt`가 있는 `demos/week-01-wednesday-chatbot` 폴더를 작업 폴더로 사용합니다. [README의 운영체제별 명령](../../../README.md#직접-설치하고-실행하기)을 열어 현재 터미널에 맞는 명령을 골라 실행하세요.

1. **Python 3.11 확인**. Windows PowerShell과 Git Bash에서는 `py -3.11 --version`, Mac에서는 `python3.11 --version`을 실행합니다. Windows에서 `py`가 없으면 `python --version`을 확인하고 3.11일 때만 `python`으로 생성합니다. 3.11이 없으면 학생에게 필요한 버전을 알리고 설치할 때까지 멈춥니다.
2. **가상환경 생성 또는 재사용**. 이 폴더에 `.venv`가 없을 때만 Windows에서 `py -3.11 -m venv .venv`, Mac에서 `python3.11 -m venv .venv`를 실행합니다. 이미 있다면 아래 경로의 Python으로 `--version`을 확인합니다. 3.11이고 `pyvenv.cfg`에 `include-system-site-packages = false`가 있으면 재사용합니다. 깨졌거나 버전이 다르거나 전역 패키지를 읽는 환경이면 현재 상태를 알리고 멈춥니다. 기존 환경을 지우거나 덮어쓰지 않습니다.

   | 터미널 | 가상환경 Python |
   |---|---|
   | Windows PowerShell | `.\.venv\Scripts\python.exe` |
   | Windows Git Bash | `./.venv/Scripts/python.exe` |
   | Mac | `.venv/bin/python` |

3. **같은 Python으로 설치하고 확인**. 위의 실행 경로에 `-m pip install -r requirements.txt`, `-m pip check`를 차례로 붙여 실행합니다. README의 확인 명령으로 `sys.executable`이 이 폴더의 `.venv`에 있는지 보고 `streamlit`, `langchain_core`, `langchain_anthropic`, `langsmith`, `anthropic`, `dotenv`가 모두 import되는지 확인합니다. 오류가 나면 실패한 줄과 원인을 학생에게 알려 주세요. 라이브러리 버전은 `requirements.txt`를 따르고 전역 Python이나 pip 설정은 그대로 둡니다.
4. **VS Code 설정을 요청받으면**. [VS Code 안내](../../../VSCODE.md)를 참고하세요. 먼저 `code --version`과 `code --list-extensions`로 현재 VS Code와 설치 목록을 확인합니다. Microsoft Python이 없으면 `code --install-extension ms-python.python`으로 설치한 뒤 목록을 다시 확인하세요. 학생이 요청한 메뉴나 도구에 필요한 확장만 안내에 나온 ID로 설치합니다. `code`를 쓸 수 없으면 운영체제에 맞는 PATH 안내와 확장 화면에서 직접 설치하는 방법을 알려 주세요. 학생에게 `.venv` 인터프리터 선택과 `.py` 파일의 실행 메뉴를 보여 주세요. 화면을 직접 조작할 수 있는 Claude 환경이고 학생이 허용한 경우에만 UI 조작을 보조합니다. 로그인, 게시자 신뢰, 작업 영역 신뢰와 화면 제어 승인 창은 학생에게 표시된 이름과 클릭할 위치를 알려 주고 학생이 직접 판단하게 하세요.
5. **샘플 실행**. 같은 Python으로 `examples/02_langchain/04_langchain_console.py --sample`을 실행해 `답변 모드  샘플`, 질문, JSON 원문을 확인합니다. 04번의 편집기 실행 버튼은 인자를 넘기지 않으므로 메뉴 위치만 확인합니다. 05번을 요청받으면 `examples/02_langchain/05_langchain_output_parser.py --sample`을 실행해 JSON 원문과 `dict`를 확인하세요. 최종 앱을 요청받으면 `-m streamlit run app.py`로 시작해 터미널의 주소를 알려 주세요. 앱은 **샘플** 모드에서 시작합니다. 기존 서버가 포트를 쓰고 있으면 `--server.port`로 빈 포트를 지정하거나 [README 안내](../../../README.md#직접-설치하고-실행하기)를 따라 학생이 기존 서버를 종료하도록 도와주세요.

검증은 키 없이 진행합니다. 실습 폴더의 `.env`나 환경 변수에서 `ANTHROPIC_API_KEY`를 확인해야 할 때는 키가 있는지만 확인합니다. 콘솔 01–05번은 기본으로 Claude API를 호출합니다. 학생이 직접 요청한 경우에만 실제 호출을 실행하거나 키를 만들고 저장합니다.

마치면 Python 경로와 버전, `pip check`와 import 결과, 04번 샘플 출력 여부를 알려 주세요. VS Code를 설정했다면 설치한 확장과 `.venv` 선택 상태를, 앱을 실행했다면 접속 주소를 함께 알려 주세요.

---
name: setup-wednesday-chatbot-env
description: Use when a student asks to set up or run the Wednesday chatbot lab, or hits a Python, pip, Streamlit, or ModuleNotFoundError langchain_anthropic error in that project. 수요일 챗봇 실습 환경 설정, 가상환경 설치, 샘플 실행 요청에 사용합니다.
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
4. **샘플 실행**. 같은 Python으로 `examples/02_langchain/05_langchain_output_parser.py --sample`을 실행해 JSON 원문, `dict`, 설명과 명령을 확인합니다. `-m streamlit run app.py`로 최종 앱을 시작하고 터미널에 표시되는 주소를 알려 주세요. **답변 모드**의 기본값은 **샘플**입니다. 예제의 실행 명령은 [README의 코드 읽는 순서](../../../README.md#코드-읽는-순서)에 있습니다. 기존 서버가 포트를 쓰고 있으면 명령에 `--server.port`와 비어 있는 포트를 붙이세요. 학생이 기존 실습 서버를 교체할 때는 [README의 실행 안내](../../../README.md#직접-설치하고-실행하기)를 따라 해당 터미널에서 `Ctrl+C`를 누르고 다시 실행하게 안내합니다.

검증은 키 없이 진행합니다. 실습 폴더의 `.env`나 환경 변수에서 `ANTHROPIC_API_KEY`를 확인해야 할 때는 키가 있는지만 확인합니다. 콘솔 01–05번은 기본으로 Claude API를 호출합니다. 학생이 직접 요청한 경우에만 실제 호출을 실행하거나 키를 만들고 저장합니다.

마치면 사용한 Python 경로와 버전, `pip check`와 import 결과, 콘솔 출력 확인 여부, 샘플 앱 주소를 학생에게 알려 주세요.

# VS Code에서 04번 예제 열기

## 필요한 확장 확인하기

VS Code가 없다면 [Microsoft 공식 설치 페이지](https://code.visualstudio.com/download)에서 설치하세요. 이미 설치했다면 Windows PowerShell이나 Mac 터미널에서 아래 명령을 차례로 실행하세요.

```text
code --version
code --list-extensions
```

목록을 보고 아래 표에서 필요한 확장만 고르세요. 먼저 `code --install-extension ms-python.python`처럼 실행한 뒤 다시 목록을 확인하세요. Python 확장이 Python Debugger를 함께 설치할 수 있습니다. 표의 ID가 여전히 없고 해당 기능이 필요할 때만 `code --install-extension` 뒤에 그 ID를 붙여 설치하세요. 이미 설치된 확장은 다시 설치하지 않아도 됩니다.

| 확장 ID | 게시자 | 설치할 때 |
|---|---|---|
| `ms-python.python` | Microsoft | VS Code에서 Python 파일을 실행하고 가상환경을 고를 때 |
| `ms-python.debugpy` | Microsoft | Python 파일 디버깅 메뉴가 필요하고 목록에 없을 때 |
| `ms-toolsai.jupyter` | Microsoft | 대화형 창에서 Python을 실행할 때 |
| `formulahendry.code-runner` | Jun Han | 별도의 **Run Code** 항목이 필요할 때 |
| `anthropic.claude-code` | Anthropic | VS Code에서 Claude Code 채팅을 열 때 |
| `ms-ceintl.vscode-language-pack-ko` | Microsoft | VS Code 표시 언어를 한국어로 바꿀 때 |

PowerShell에서 `code`를 찾지 못하면 VS Code를 설치한 뒤 터미널을 새로 열고 다시 확인하세요. 계속 찾지 못하면 Windows 설치 프로그램의 **Add to PATH**를 확인하거나 아래 확장 화면을 이용하세요. Mac에서는 VS Code 명령 팔레트에서 `Shell Command: Install 'code'`를 검색해 PATH에 추가하는 명령을 실행하고 터미널을 다시 여세요. [VS Code 명령줄](https://code.visualstudio.com/docs/configure/command-line) · [Windows 설치](https://code.visualstudio.com/docs/setup/windows) · [Mac 설치](https://code.visualstudio.com/docs/setup/mac)

`code`를 쓸 수 없어도 VS Code의 왼쪽 **확장**을 열고(Windows `Ctrl+Shift+X`, Mac `Cmd+Shift+X`) 검색창에 `@id:ms-python.python`처럼 정확한 ID를 입력하면 됩니다. 게시자를 확인한 뒤 **설치**를 누르세요. 게시자 신뢰 창이 나오면 이름과 ID가 표와 맞는지 보고 직접 결정하세요. 화면이 갱신되지 않으면 VS Code 창을 다시 여세요. [확장 Marketplace](https://code.visualstudio.com/docs/configure/extensions/extension-marketplace)

## 실습 폴더 열고 가상환경 고르기

1. VS Code의 **파일 → 폴더 열기**에서 `demos/week-01-wednesday-chatbot`을 여세요. 탐색기에 `app.py`와 `requirements.txt`가 보이면 맞는 폴더입니다. 작성자 신뢰 창이 나오면 내려받은 저장소가 수업 자료인지 확인한 뒤 신뢰 여부를 직접 선택하세요. **제한 모드**에서는 실행이나 디버깅이 제한될 수 있습니다. [작업 영역 신뢰](https://code.visualstudio.com/docs/editing/workspaces/workspace-trust)
2. [실습 설치 명령](README.md#직접-설치하고-실행하기)으로 실습 폴더 안에 Python 3.11 `.venv`를 만들고 패키지를 설치하세요.
3. 명령 팔레트(Windows `Ctrl+Shift+P`, Mac `Cmd+Shift+P`)에서 **Python: 인터프리터 선택**(**Python: Select Interpreter**)을 검색하고 실습 폴더의 `.venv`를 고르세요. 목록에 없으면 **인터프리터 경로 입력**(**Enter interpreter path**)에서 Windows는 `.venv\Scripts\python.exe`, Mac은 `.venv/bin/python`을 선택하세요. 저장소 루트를 열었다면 `demos/week-01-wednesday-chatbot` 아래에 있는 `.venv`를 지정하세요. [Python 환경 선택](https://code.visualstudio.com/docs/python/environments)
4. 탐색기에서 `examples/02_langchain/04_langchain_console.py`를 열고 편집기 오른쪽 위 실행 삼각형 옆의 화살표를 여세요. 창이 좁으면 편집기의 **…** 메뉴도 확인하세요. 오른쪽 아래 언어 모드가 **Python**인지 확인하세요. 화살표가 없다면 명령 팔레트에서 필요한 명령을 검색하세요.

## 실행 메뉴 읽기

| 메뉴에서 보이는 이름 | 기능 |
|---|---|
| **Python 파일 실행** / **터미널에서 Python 파일 실행** (**Run Python File** / **Run Python File in Terminal**) | Microsoft Python 확장이 선택한 인터프리터로 현재 파일을 터미널에서 실행합니다. |
| **Python 파일 디버그** (**Python Debugger: Debug Python File**) | Python Debugger가 현재 파일을 실행하고 중단점에서 멈춥니다. **Debug using launch.json**은 별도 구성을 쓰는 명령입니다. 이 실습은 아래 터미널 명령으로 진행합니다. |
| **대화형 창에서 현재 파일 실행** (**Run Current File in Interactive Window**) | Jupyter 확장의 기능입니다. 사용할 Python 커널을 따로 고르며 필요하면 해당 환경에 `ipykernel` 설치를 안내합니다. |
| **Run Code** | Code Runner가 제공하는 실행입니다. 기본 Python 명령은 `python -u`라서 PATH의 다른 Python을 사용할 수 있습니다. 이 확장의 실행 명령은 별도 설정이며 `$pythonPath`로 선택한 인터프리터를 지정할 수 있습니다. 이번 실습은 아래 터미널 명령을 쓰세요. |

표시 언어를 바꾸려면 한국어 언어 팩을 설치하고 명령 팔레트에서 **Configure Display Language**를 검색해 `ko`를 선택한 뒤 VS Code를 다시 여세요. 메뉴 글자와 순서는 VS Code·확장 버전, 번역 여부, 열린 파일과 설정에 따라 달라집니다. `.py` 파일이 아닌 README나 변경 내용 비교 화면에서는 같은 항목이 보이지 않을 수 있습니다. Claude Code 채팅은 명령 팔레트나 편집기 위쪽의 Claude 아이콘에서 따로 엽니다. [표시 언어 설정](https://code.visualstudio.com/docs/configure/locales) · [Python 실행과 디버깅](https://code.visualstudio.com/docs/python/python-tutorial) · [Python 디버그 구성](https://code.visualstudio.com/docs/python/debugging) · [Jupyter 대화형 창](https://code.visualstudio.com/docs/python/jupyter-support-py) · [Code Runner](https://marketplace.visualstudio.com/items?itemName=formulahendry.code-runner)

## API 키 없이 04번 실행하기

04번 파일을 인자 없이 실행하면 Claude API 모드로 시작합니다. 샘플 실습에서는 메뉴 위치만 확인하고 **터미널 → 새 터미널**을 여세요. 터미널의 현재 폴더에 `app.py`가 있는지 확인한 뒤 내 운영체제의 명령을 실행하세요. 저장소 루트에서 시작했다면 먼저 `cd demos/week-01-wednesday-chatbot`을 입력하세요.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe examples/02_langchain/04_langchain_console.py --sample
```

**Mac**

```bash
.venv/bin/python examples/02_langchain/04_langchain_console.py --sample
```

Windows Git Bash라면 `./.venv/Scripts/python.exe -X utf8 examples/02_langchain/04_langchain_console.py --sample`을 쓰세요. **답변 모드  샘플**, 질문, JSON 원문이 차례로 나오면 성공입니다.

## Claude Code로 도움 받기

Claude Code 확장을 설치했으면 명령 팔레트에서 **Claude Code: Open in New Tab**을 선택하고 처음 열 때 본인 계정으로 로그인하세요. 채팅에 “수요일 챗봇 실습 환경을 설정해 줘. VS Code의 Python 실행 메뉴를 어디서 찾는지 알려 주고, 04번은 API 키 없이 샘플로 실행해 줘.”라고 적거나 `/setup-wednesday-chatbot-env`를 실행하세요. 터미널 명령 승인 창이 나오면 작업 경로와 명령을 읽고 실습에 필요한 명령만 승인하세요. Claude Code 로그인과 04번 예제의 Claude API 키는 별개입니다. [Claude Code VS Code 안내](https://code.claude.com/docs/en/vs-code)

화면을 대신 살펴보는 **computer use**는 지원되는 Claude 환경에서 학생이 원할 때만 사용하세요. Claude Code CLI의 경우 macOS의 지원 요금제(Pro, Max, Ultra)에서 대화형 세션을 열고 `/mcp`의 `computer-use`를 켠 뒤, 안내에 따라 **손쉬운 사용**과 **화면 기록** 권한을 직접 결정하세요. 앱 승인 창에서는 VS Code와 요청된 권한을 확인하세요. Windows에서는 지원되는 Claude Desktop의 안내를 확인하세요. 확장만 설치했거나 화면 제어 권한이 없으면 Claude에게 클릭할 위치를 설명해 달라고 하고 위 단계를 직접 따라 하세요. [Claude Code CLI의 computer use](https://code.claude.com/docs/en/computer-use) · [Claude Desktop의 computer use](https://code.claude.com/docs/en/desktop#let-claude-use-your-computer)

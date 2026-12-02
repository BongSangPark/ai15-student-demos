# 수요일 챗봇 실습

이 폴더의 `app.py`가 수요일 최종 실습 앱입니다. `examples/`의 Claude SDK, LangChain, Streamlit 폴더에 01–09번 예제가 있습니다. 공용 모듈은 `examples/` 바로 아래에 있습니다. 수업에서는 05번에서 JSON 응답을 읽고 07번에서 채팅 기록을 만든 뒤 최종 앱을 읽습니다.

실습 환경이나 VS Code 실행 메뉴를 설정해 달라는 요청, 샘플 실행 요청, `No module named 'langchain_anthropic'` 오류가 들어오면 [setup-wednesday-chatbot-env 스킬](.claude/skills/setup-wednesday-chatbot-env/SKILL.md)을 읽고 진행합니다. 학생이 따라 할 명령은 [README](README.md)와 [VS Code 안내](VSCODE.md)에 있습니다.

패키지 설치와 앱 실행은 이 폴더의 Python 3.11 `.venv`로 합니다. 기본 검증은 `python examples/02_langchain/04_langchain_console.py --sample`로 진행합니다. 05번이나 앱을 요청받으면 `python examples/02_langchain/05_langchain_output_parser.py --sample` 또는 `python -m streamlit run app.py`의 샘플 모드를 사용합니다. 콘솔 01–05번은 기본으로 Claude API를 호출합니다. 키 생성·저장과 실제 호출에는 별도 요청이 필요합니다. 기존 `ANTHROPIC_API_KEY` 값은 출력하지 않습니다.

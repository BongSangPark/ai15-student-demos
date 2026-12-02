# Claude SDK로 질문 보내기

Claude SDK는 Python에서 Claude API에 요청을 보내는 라이브러리예요.
`Anthropic`으로 클라이언트를 만들고 `client.messages.create()`에 모델 이름과 질문을 넘겨요.

01-1번은 `.env`에서 키를 읽고 Claude에 질문을 한 번 보냅니다. 마지막 줄에서 돌아온 답변을 출력해요. [01-1번 입문 예제](../examples/01_claude_sdk/01-1_before_refactor.py)

01번은 환경 변수에서 키를 읽고 02번은 실습 폴더의 `.env`에서 키를 읽어요. [01번 기본 호출](../examples/01_claude_sdk/01_sdk_basic.py) · [02번 .env 사용](../examples/01_claude_sdk/02_sdk_dotenv.py)

03번은 공용 `get_reply()`를 호출해요. `--sample`을 붙이면 API 키 없이 준비된 답을 볼 수 있어요. [03번 함수 호출](../examples/01_claude_sdk/03_sdk_functions.py) · [공용 함수](../examples/sdk_chat.py)

실습 폴더에서 `.venv`의 Python으로 실행하세요.

```sh
python examples/01_claude_sdk/03_sdk_functions.py --sample
```

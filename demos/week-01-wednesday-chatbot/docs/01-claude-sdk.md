# Claude SDK로 질문 보내기

[README의 API 키 설정](../README.md#claude-api-키-연결하기)을 먼저 마치세요. Claude SDK는 Python에서 Claude API에 질문을 보내는 도구예요. `client.messages.create()`의 `model`에 모델 이름, `system`에 답변 지시, `messages`에 사용자 질문을 넘깁니다. `max_tokens`는 모델이 생성할 출력의 상한이에요. [Claude Messages API](https://platform.claude.com/docs/en/api/messages/create)

01번은 터미널 환경 변수에서 키를 읽고, 02번은 실습 폴더의 `.env`에서 읽어요. 02번을 실행해 질문과 Claude 답변을 확인하세요. 질문을 바꿔 한 번 더 보내 보세요. [01번 기본 호출](../examples/01_claude_sdk/01_sdk_basic.py) · [02번 .env 사용](../examples/01_claude_sdk/02_sdk_dotenv.py)

03번은 질문을 공용 `get_reply()`에 넘겨요. 나중에 화면에서 같은 함수를 쓰면 키를 읽고 요청하는 코드를 한 곳에서 관리할 수 있습니다. [03번 함수 호출](../examples/01_claude_sdk/03_sdk_functions.py) · [공용 함수](../examples/sdk_chat.py)

## 대표 LLM API 세 가지

| API | 질문을 보내는 곳 | 출력 길이 설정 |
|---|---|---|
| Anthropic Claude | Messages API의 `messages` | `max_tokens` |
| OpenAI | Responses API의 `input` | `max_output_tokens` |
| Google Gemini | Generate Content API의 `contents` | REST의 `generationConfig.maxOutputTokens` |

이 실습에서는 Claude로 코드를 실행해요. 다른 API로 연결할 때는 사용할 모델 이름, 시스템 지시를 넘기는 곳, 요청 매개변수를 공식 문서에서 확인하세요. [Claude Messages](https://platform.claude.com/docs/en/api/messages/create) · [OpenAI Responses](https://developers.openai.com/api/reference/resources/responses/methods/create/) · [Gemini Generate Content](https://ai.google.dev/api/generate-content)

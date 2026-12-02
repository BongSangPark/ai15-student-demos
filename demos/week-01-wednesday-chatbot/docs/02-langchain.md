# LangChain에서 모델 앞뒤에 단계 붙이기

## 모델 뒤에 JSON 파서 붙이기

`질문 → 프롬프트 → 모델 → JsonOutputParser → dict`

모델에 JSON으로 답해 달라고 요청하고, 받은 응답을 `JsonOutputParser`로 읽어요.
02-1번에서는 `prompt | model | JsonOutputParser()`를 연결하고 `answer`만 출력해요. [02-1번 입문 예제](../examples/02_langchain/02-1_before_refactor.py)

05번에서는 모델 응답 한 건을 JSON 원문과 Python `dict`로 비교해요.
`answer`는 설명, `example`은 따라 칠 명령이나 예시로 꺼내 씁니다. [05번 JSON 파서](../examples/02_langchain/05_langchain_output_parser.py) · [공용 체인](../examples/chat_chain.py)

실습 폴더에서 `.venv`의 Python으로 실행하세요.

```sh
python examples/02_langchain/05_langchain_output_parser.py --sample
```

## 모델 앞에 검색 붙이기

`질문 → 근거 검색 → 프롬프트 → 모델 → StrOutputParser → 텍스트`

RAG는 질문에 답하기 전에 관련 자료를 찾아 모델에 함께 보내는 방식이에요.
02-3번에서는 질문에 ‘도서관’이 있으면 운영 시간 문장을 골라 프롬프트에 넣어요.
일치하는 문장이 없으면 API를 호출하기 전에 멈춥니다. [02-3번 RAG 실습](../examples/02_langchain/02-3_rag_taste.py)

`.env`에 `ANTHROPIC_API_KEY`를 넣은 뒤 실행하세요. 다른 근거를 찾으려면 예제의 `question`을 바꿔 보세요.

```sh
python examples/02_langchain/02-3_rag_taste.py
```

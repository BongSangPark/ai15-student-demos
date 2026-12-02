# LangChain에서 모델 앞뒤에 단계 붙이기

## 질문을 모델에 보내고 응답 읽기

04번은 `prompt | model`로 질문 형식과 모델을 연결하고 `chain.invoke()`에서 Claude에 요청해요. 02-1번에서는 모델 뒤에 `JsonOutputParser()`를 붙여 JSON에서 `answer`를 꺼냅니다. [04번 콘솔](../examples/02_langchain/04_langchain_console.py) · [02-1번 입문 예제](../examples/02_langchain/02-1_before_refactor.py)

`.env` 설정을 마치고 05번을 실행하세요. Claude 응답 한 건이 JSON 원문과 Python `dict`로 어떻게 보이는지 비교해요. 모델에는 `answer`와 `example`이 들어 있는 JSON을 요청합니다. 파서가 읽은 값 중 `answer`는 설명, `example`은 명령이나 예시로 씁니다. [05번 JSON 파서](../examples/02_langchain/05_langchain_output_parser.py) · [공용 체인](../examples/chat_chain.py)

## 내 LLM 모듈 만들기

앱의 목적에 맞춰 시스템 프롬프트에 대상과 답변 방식을 적어 보세요. 모델 이름과 `max_tokens` 같은 요청 값을 설정하고, 질문을 받아 답변을 돌려주는 함수를 만듭니다. 화면에 답변 한 줄만 보인다면 텍스트를 꺼내 쓰세요. 답변과 예시를 다른 위치에 보여 줄 때는 JSON 필드를 정하고 파서를 붙입니다. 콘솔에서 질문 하나를 보내 결과를 확인한 다음, Streamlit에서 그 함수를 호출하세요.

## 모델 앞에 검색 붙이기

RAG는 먼저 관련 자료를 찾아 질문과 함께 모델에 보내는 방식이에요. 02-3번에서는 질문에 ‘도서관’이 있으면 운영 시간 문장을 프롬프트에 넣어요. 일치하는 문장이 없으면 호출 전에 멈춥니다. `.env`를 설정하고 예제의 `question`을 바꿔 보세요. [02-3번 RAG 실습](../examples/02_langchain/02-3_rag_taste.py)

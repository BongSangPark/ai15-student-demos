"""LangChain에 질문을 보내고 JSON 원문을 dict로 읽는 순서를 살펴봐요."""

import sys
from pathlib import Path
from pprint import pprint

from anthropic import AnthropicError
from langchain_core.output_parsers import JsonOutputParser
from langsmith import tracing_context

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.chat_chain import live_model, parse_answer, prompt, sample_model
from examples.sdk_chat import FIRST_QUESTION, ChatError


if sys.argv[1:] not in ([], ["--sample"]):
    sys.exit("사용법  python examples/02_langchain/02-1_before_refactor.py [--sample]")

question = FIRST_QUESTION
question = question.strip()
if not question:
    sys.exit("질문을 입력하세요.")

live = sys.argv[1:] != ["--sample"]
try:
    model = live_model() if live else sample_model
    chain = prompt | model
    # invoke 한 번으로 JSON 원문을 받아요.
    with tracing_context(enabled=False):
        message = chain.invoke({"question": question, "history": []})
    raw_json = message.text
    # 받은 원문을 다시 요청하지 않고 파서로 읽어요.
    result = parse_answer(raw_json, JsonOutputParser())
except AnthropicError:
    sys.exit("Claude 응답을 받지 못했어요. API 키와 연결 상태를 확인하세요.")
except ChatError as error:
    sys.exit(str(error))

print("답변 모드  Claude API" if live else "답변 모드  샘플")
print(question)
print("\n모델이 보낸 JSON 원문")
print(raw_json)
print("\nJsonOutputParser가 만든 dict")
pprint(result, sort_dicts=False)
print("\n설명", result["answer"])
print("따라 칠 명령", result["example"])

"""프롬프트와 모델을 연결하고 응답 원문을 출력해요."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.chat_chain import live_model, model_response, prompt
from examples.sdk_chat import FIRST_QUESTION, ChatError


if sys.argv[1:]:
    sys.exit("사용법  python examples/02_langchain/04_langchain_console.py")

question = FIRST_QUESTION
try:
    # live_model()은 키를 읽고 Claude 모델을 준비해요.
    model = live_model()
    # | 연산자는 프롬프트와 모델을 연결해요.
    chain = prompt | model
    # model_response가 체인을 실행해 Claude의 응답 원문을 받아요.
    raw_json = model_response(chain, question)
except ChatError as error:
    raise SystemExit(str(error)) from None

print(question)
print(raw_json)

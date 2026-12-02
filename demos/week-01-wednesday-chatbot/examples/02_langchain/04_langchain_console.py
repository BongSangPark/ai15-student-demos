"""프롬프트와 모델을 연결하고 응답 원문을 출력해요."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.chat_chain import ChatError, live_model, model_response, prompt, sample_model


question = "가상환경은 왜 만드나요?"
if sys.argv[1:] not in ([], ["--sample"]):
    sys.exit("사용법  python examples/02_langchain/04_langchain_console.py [--sample]")
live = sys.argv[1:] != ["--sample"]

try:
    # live_model()은 키를 읽고 Claude 모델을 준비해요.
    model = live_model() if live else sample_model
    # | 연산자는 프롬프트와 모델을 연결해요.
    chain = prompt | model
    # model_response의 chain.invoke가 요청해요. 샘플이면 이 PC에서 답을 꺼내요.
    raw_json = model_response(chain, question)
except ChatError as error:
    raise SystemExit(str(error)) from None

print("답변 모드  Claude API" if live else "답변 모드  샘플")
print(question)
print(raw_json)

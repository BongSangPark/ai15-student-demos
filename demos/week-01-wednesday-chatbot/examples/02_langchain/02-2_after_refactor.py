"""공용 응답 함수에서 JSON 원문과 dict를 함께 받아 표시해요."""

import sys
from pathlib import Path
from pprint import pprint

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.chat_chain import answer, live_model, sample_model
from examples.sdk_chat import FIRST_QUESTION, ChatError


if sys.argv[1:] not in ([], ["--sample"]):
    sys.exit("사용법  python examples/02_langchain/02-2_after_refactor.py [--sample]")

question = FIRST_QUESTION
live = sys.argv[1:] != ["--sample"]
try:
    model = live_model() if live else sample_model
    # answer는 요청과 파싱을 맡고, 콘솔은 받은 값 가운데 무엇을 보여 줄지 골라요.
    raw_json, result = answer(model, question)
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

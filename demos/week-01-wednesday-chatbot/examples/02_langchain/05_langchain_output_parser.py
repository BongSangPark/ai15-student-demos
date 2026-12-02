"""한 번 받은 모델 응답을 JSON 원문과 Python dict로 비교해요."""

import sys
from pathlib import Path
from pprint import pprint

from langchain_core.output_parsers import JsonOutputParser

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.chat_chain import live_model, model_response, parse_answer, prompt
from examples.sdk_chat import FIRST_QUESTION, ChatError


def main():
    if sys.argv[1:] not in ([], ["--live"]):
        sys.exit("사용법  python examples/02_langchain/05_langchain_output_parser.py")

    question = FIRST_QUESTION
    try:
        model = live_model()
        raw_json = model_response(prompt | model, question)
        # 이미 받은 JSON 원문을 파서로 읽어 dict로 만들어요.
        result = parse_answer(raw_json, JsonOutputParser())
    except ChatError as error:
        sys.exit(str(error))

    print(question)
    print("\n모델이 보낸 JSON 원문")
    print(raw_json)
    print("\nJsonOutputParser가 만든 dict")
    pprint(result, sort_dicts=False)
    print("\n서비스에서 따로 보여 줄 값")
    # 화면에 따로 보여 줄 값은 dict의 키로 꺼내요.
    print("설명", result["answer"])
    print("따라 칠 명령", result["example"])


if __name__ == "__main__":
    main()

"""한 번 받은 모델 응답을 JSON 원문과 Python dict로 비교해요."""

import argparse
from pprint import pprint

from chat_chain import ChatError, FIRST_QUESTION, answer, live_model, sample_model


def main():
    parser = argparse.ArgumentParser(description="가상환경 질문으로 JSON 응답을 확인해요.")
    parser.add_argument("--live", action="store_true", help="OpenAI API에 실제로 한 번 요청해요.")
    args = parser.parse_args()

    try:
        model = live_model() if args.live else sample_model
        raw_json, result = answer(model, FIRST_QUESTION)
    except ChatError as error:
        parser.exit(1, f"{error}\n")

    print(FIRST_QUESTION)
    print("\n모델이 보낸 JSON 원문")
    print(raw_json)
    print("\nJsonOutputParser가 만든 dict")
    pprint(result, sort_dicts=False)


if __name__ == "__main__":
    main()

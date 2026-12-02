"""콘솔에서 질문을 정하고 공용 함수가 돌려준 답을 표시해요."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.sdk_chat import FIRST_QUESTION, ChatError, get_reply


if sys.argv[1:] not in ([], ["--sample"]):
    sys.exit("사용법  python examples/01_claude_sdk/01-2_after_refactor.py [--sample]")

question = FIRST_QUESTION
live = sys.argv[1:] != ["--sample"]
try:
    # 키 읽기와 요청, 응답 글자 꺼내기는 get_reply에 맡겨요.
    reply = get_reply(question, live=live)
except ChatError as error:
    sys.exit(str(error))

print("답변 모드  Claude API" if live else "답변 모드  샘플")
print(question)
print(reply)

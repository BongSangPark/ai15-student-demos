"""키 읽기와 모델 호출을 sdk_chat.py의 함수로 옮겨요."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.sdk_chat import FIRST_QUESTION, ChatError, get_reply


if sys.argv[1:]:
    sys.exit("사용법  python examples/01_claude_sdk/03_sdk_functions.py")

question = FIRST_QUESTION
try:
    # 키 읽기와 요청은 sdk_chat.py의 get_reply에 맡겨요.
    reply = get_reply(question)
except ChatError as error:
    raise SystemExit(str(error)) from None

print(question)
print(reply)

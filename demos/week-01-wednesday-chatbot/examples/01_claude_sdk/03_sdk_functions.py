"""키 읽기와 모델 호출을 sdk_chat.py의 함수로 옮겨요."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.sdk_chat import ChatError, get_reply


question = "가상환경은 왜 만드나요?"
if sys.argv[1:] not in ([], ["--sample"]):
    sys.exit("사용법  python examples/01_claude_sdk/03_sdk_functions.py [--sample]")
live = sys.argv[1:] != ["--sample"]

try:
    # 키 읽기와 요청은 sdk_chat.py의 get_reply에 맡겨요.
    reply = get_reply(question, live=live)
except ChatError as error:
    raise SystemExit(str(error)) from None

print("답변 모드  Claude API" if live else "답변 모드  샘플")
print(question)
print(reply)

"""키 읽기와 모델 호출을 sdk_chat.py의 함수로 옮겨요."""

from sdk_chat import ChatError, get_reply


question = "가상환경은 왜 만드나요?"
live = False

try:
    reply = get_reply(question, live=live)
except ChatError as error:
    raise SystemExit(str(error)) from None

print(question)
print(reply)

"""프롬프트와 모델을 연결하고 응답 원문을 출력해요."""

from chat_chain import ChatError, live_model, model_response, prompt, sample_model


question = "가상환경은 왜 만드나요?"
live = False

try:
    model = live_model() if live else sample_model
    chain = prompt | model
    raw_json = model_response(chain, question)
except ChatError as error:
    raise SystemExit(str(error)) from None

print(question)
print(raw_json)

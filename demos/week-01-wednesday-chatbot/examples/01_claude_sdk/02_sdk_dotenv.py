"""프로젝트의 .env에서 Claude API 키를 읽어요."""

from pathlib import Path

from anthropic import Anthropic, AnthropicError
from dotenv import dotenv_values


model = "claude-haiku-4-5"
system_prompt = "처음 배우는 사람도 이해할 수 있게 쉬운 한국어로 짧게 답해 주세요."
question = "가상환경은 왜 만드나요?"

# 실행한 터미널 위치와 관계없이 실습 폴더 루트의 .env를 읽어요.
env_file = Path(__file__).resolve().parents[2] / ".env"
api_key = (dotenv_values(env_file).get("ANTHROPIC_API_KEY") or "").strip()
if not api_key:
    raise SystemExit("프로젝트의 .env에 ANTHROPIC_API_KEY를 설정하세요.")
try:
    with Anthropic(api_key=api_key, base_url="https://api.anthropic.com", timeout=30, max_retries=0) as client:
        # 이 줄에서 고정 질문을 Claude API로 보내요.
        response = client.messages.create(
            model=model, system=system_prompt, max_tokens=500,
            messages=[{"role": "user", "content": question}],
        )
except AnthropicError:
    raise SystemExit("Claude 응답을 받지 못했어요. API 키와 연결 상태를 확인하세요.") from None
reply = "\n".join(block.text for block in response.content if block.type == "text")
if not reply.strip():
    raise SystemExit("Claude 응답에 답변 글자가 없어요.")

print(question)
print(reply)

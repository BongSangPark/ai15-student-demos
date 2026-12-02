"""키를 읽고 Claude에 질문을 보내는 과정을 한 파일에서 살펴봐요."""

import os
import sys
from pathlib import Path

from anthropic import Anthropic, AnthropicError
from dotenv import dotenv_values

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.sdk_chat import API_URL, ENV_FILE, FIRST_QUESTION, MODEL, SYSTEM_PROMPT, sample_answer


if sys.argv[1:] not in ([], ["--sample"]):
    sys.exit("사용법  python examples/01_claude_sdk/01-1_before_refactor.py [--sample]")

question = FIRST_QUESTION
live = sys.argv[1:] != ["--sample"]
if live:
    # 터미널에 키가 없을 때 실습 폴더의 .env를 읽어요.
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        key = (dotenv_values(ENV_FILE).get("ANTHROPIC_API_KEY") or "").strip()
    if not key:
        sys.exit("API 키가 없어요. .env에 ANTHROPIC_API_KEY를 넣거나 샘플 모드를 선택하세요.")

    try:
        with Anthropic(api_key=key, base_url=API_URL, timeout=30, max_retries=0) as client:
            response = client.messages.create(
                model=MODEL, system=SYSTEM_PROMPT, max_tokens=500,
                messages=[{"role": "user", "content": question}],
            )
    except AnthropicError:
        sys.exit("Claude 응답을 받지 못했어요. API 키와 연결 상태를 확인하세요.")

    # 여러 응답 블록 가운데 글자만 골라 한 답변으로 모아요.
    reply = "\n".join(block.text for block in response.content if block.type == "text").strip()
    if not reply:
        sys.exit("Claude 응답에 답변 글자가 없어요.")
else:
    reply = sample_answer(question)["answer"]

print("답변 모드  Claude API" if live else "답변 모드  샘플")
print(question)
print(reply)

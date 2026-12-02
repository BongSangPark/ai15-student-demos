"""콘솔과 Streamlit에서 함께 쓰는 Claude SDK 함수예요."""

import os
from pathlib import Path

from anthropic import Anthropic, AnthropicError
from dotenv import dotenv_values


MODEL = "claude-haiku-4-5"
API_URL = "https://api.anthropic.com"
ENV_FILE = Path(__file__).resolve().parents[1] / ".env"
SYSTEM_PROMPT = "처음 배우는 사람도 이해할 수 있게 쉬운 한국어로 짧게 답해 주세요."
FIRST_QUESTION = "가상환경은 왜 만드나요?"
SAMPLE_ANSWERS = {
    FIRST_QUESTION: {
        "answer": "프로젝트마다 패키지를 따로 설치하려고 만들어요. 같은 패키지의 버전이 달라도 서로 영향을 주지 않아요.",
        "example": "python -m venv .venv",
    },
    "이 환경에 패키지는 어떻게 설치하나요?": {
        "answer": "가상환경을 켜고 python -m pip로 설치하세요. 그러면 지금 쓰는 Python 환경에 패키지가 들어가요.",
        "example": "python -m pip install -r requirements.txt",
    },
}


class ChatError(Exception):
    """콘솔과 채팅 화면에 바로 보여 줄 오류예요."""


def read_api_key():
    # 터미널에 키가 없을 때 실습 폴더의 .env를 읽어요.
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        key = (dotenv_values(ENV_FILE).get("ANTHROPIC_API_KEY") or "").strip()
    if not key:
        raise ChatError("API 키가 없어요. .env에 ANTHROPIC_API_KEY를 넣거나 샘플 모드를 선택하세요.")
    return key


def sample_answer(question):
    return SAMPLE_ANSWERS.get(question, {
        "answer": "샘플 모드에서는 가상환경을 만드는 이유나 패키지 설치 방법을 물어보세요.",
        "example": FIRST_QUESTION,
    })


def get_reply(question, history=(), *, live=False):
    if not live:
        return sample_answer(question)["answer"]

    messages = [{"role": role, "content": text} for role, text in history]
    messages.append({"role": "user", "content": question})
    try:
        with Anthropic(api_key=read_api_key(), base_url=API_URL, timeout=30, max_retries=0) as client:
            # 이전 문답과 새 질문을 Claude API로 보내는 줄이에요.
            response = client.messages.create(
                model=MODEL, system=SYSTEM_PROMPT, max_tokens=500, messages=messages,
            )
    except AnthropicError:
        raise ChatError("Claude 응답을 받지 못했어요. API 키와 연결 상태를 확인하세요.") from None

    reply = "\n".join(block.text for block in response.content if block.type == "text").strip()
    if not reply:
        raise ChatError("Claude 응답에 답변 글자가 없어요.")
    return reply

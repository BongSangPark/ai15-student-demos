"""콘솔과 Streamlit이 함께 쓰는 응답 함수입니다."""

import json
import os
from pathlib import Path

from langchain_core.exceptions import OutputParserException
from langchain_core.messages import AIMessage
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableLambda
from langsmith import tracing_context
from openai import OpenAIError


class ChatError(Exception):
    """콘솔과 채팅 화면에 바로 보여 줄 오류입니다."""


prompt = ChatPromptTemplate.from_messages([
    ("system", '쉬운 한국어로 답하세요. JSON 객체 하나만 보내세요. '
               '"answer"에는 짧은 설명을, "example"에는 명령이나 예시를 문자열로 넣으세요.'),
    MessagesPlaceholder("history"),
    ("human", "{question}"),
])


def reject_json_constant(value):
    # 표준 JSON에는 NaN과 Infinity가 없어요.
    raise ValueError(value)


def answer(model, question, history=None):
    """같은 모델 응답에서 JSON 원문과 파싱한 dict를 돌려줘요."""
    question = question.strip()
    if not question:
        raise ChatError("질문을 입력하세요.")

    # 모델은 한 번만 부르고, 실습 중 LangSmith 추적은 끕니다.
    chain = prompt | model
    with tracing_context(enabled=False):
        try:
            message = chain.invoke({"question": question, "history": history or []})
        except OpenAIError:
            raise ChatError("OpenAI 응답을 받지 못했어요. API 키와 연결 상태를 확인하세요.") from None

        raw_json = message.text
        try:
            # JsonOutputParser가 미완성 JSON을 보정하기 전에 원문의 문법을 검사해요.
            json.loads(raw_json, parse_constant=reject_json_constant)
            result = JsonOutputParser().invoke(raw_json)
        except (ValueError, OutputParserException):
            raise ChatError("모델 응답에 JSON 문법 오류가 있어요.") from None

    if not isinstance(result, dict):
        raise ChatError("모델 응답이 JSON 객체여야 해요.")
    for field in ("answer", "example"):
        value = result.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ChatError(f"모델 응답의 {field}에 빈칸이 아닌 문자열을 넣어야 해요.")
    return raw_json, result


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


def sample_reply(prompt_value):
    question = prompt_value.to_messages()[-1].text
    result = SAMPLE_ANSWERS.get(question, {
        "answer": "샘플 모드에서는 사이드바에 있는 두 질문을 써 보세요.",
        "example": FIRST_QUESTION,
    })
    return AIMessage(content=json.dumps(result, ensure_ascii=False, indent=2))


sample_model = RunnableLambda(sample_reply)


def live_model():
    # 실제 API 모드를 고른 뒤에만 키를 읽어요.
    from dotenv import dotenv_values
    from langchain_openai import ChatOpenAI

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        settings = dotenv_values(Path(__file__).with_name(".env"))
        api_key = (settings.get("OPENAI_API_KEY") or "").strip()
    if not api_key:
        raise ChatError("API 키가 없어요. .env에 OPENAI_API_KEY를 넣거나 샘플 모드를 선택하세요.")
    return ChatOpenAI(model="gpt-4.1-mini", api_key=api_key, max_retries=0, timeout=20).bind(
        response_format={"type": "json_object"}
    )

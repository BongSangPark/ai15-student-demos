"""LangChain으로 Claude 답변을 원하는 데이터 형식(Pydantic 모델)에 맞춰 받는 데모예요.

흐름: 프롬프트 템플릿 | ChatAnthropic.with_structured_output(형식) → 파이썬 객체
형식을 바꾸고 싶으면 아래 ProductComparison 클래스의 필드만 고치면 됩니다.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from examples.sdk_chat import API_URL, MODEL, ChatError, read_api_key


class ProductComparison(BaseModel):
    """원하는 출력 형식입니다. 필드 이름과 설명을 바꾸면 답변 형식도 바뀝니다."""

    title: str = Field(description="비교 주제를 나타내는 짧은 제목")
    summary: str = Field(description="두 도구의 차이를 한두 문장으로 요약")
    key_points: list[str] = Field(description="핵심 차이점 3개 이내의 짧은 문장 목록")
    best_for: str = Field(description="어떤 사람이나 상황에 무엇이 맞는지 한 문장")


prompt = ChatPromptTemplate.from_messages([
    ("system", "쉬운 한국어로 답하세요. title, summary, key_points, best_for를 모두 빠짐없이 채우세요. "
               "key_points는 빈 목록으로 두지 마세요."),
    ("human", "{question}"),
])

model = ChatAnthropic(
    model=MODEL,
    api_key=read_api_key(),
    base_url=API_URL,
    max_tokens=1500,
    max_retries=0,
    timeout=30,
)

# 형식이 맞지 않는 응답이 가끔 나오므로 한 번 더 요청합니다.
chain = (prompt | model.with_structured_output(ProductComparison)).with_retry(stop_after_attempt=3)


def main():
    if sys.argv[1:]:
        sys.exit("사용법  python examples/demo/structured_demo.py")

    question = "LangChain과 Langflow를 비교해서 설명해 주세요."
    print("질문:", question)
    try:
        result = chain.invoke({"question": question})
    except ChatError as error:
        sys.exit(str(error))
    except Exception as error:
        sys.exit(f"Claude 호출에 실패했어요: {type(error).__name__}")

    # 응답을 파이썬 객체(dict)로 바꿔 원하는 형식대로 출력합니다.
    print("\n응답 (dict)")
    print(json.dumps(result.model_dump(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

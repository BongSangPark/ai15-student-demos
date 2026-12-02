"""LangChain으로 Claude를 한 번 호출하는 데모예요.

흐름: 프롬프트 템플릿 | ChatAnthropic | 문자열 파서
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from langchain_anthropic import ChatAnthropic
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from examples.sdk_chat import API_URL, MODEL, ChatError, read_api_key


prompt = ChatPromptTemplate.from_messages([
    # ("system", "쉬운 한국어로 짧게 답하세요."),
    ("system", '쉬운 한국어로 답하세요. '
                       '"answer"에는 짧은 설명을, "langflow와 비교해서 설명하세요'),
    ("human", "{question}"),
])

model = ChatAnthropic(
    model=MODEL,
    api_key=read_api_key(),
    base_url=API_URL,
    max_tokens=300,
    max_retries=0,
    timeout=30,
)

chain = prompt | model | StrOutputParser()


def main():
    if sys.argv[1:]:
        sys.exit("사용법  python examples/demo/langchain_demo.py")

    question = "LangChain은 무엇인가요? 한 문장으로 알려 주세요."
    print("질문:", question)
    try:
        answer = chain.invoke({"question": question})
    except ChatError as error:
        sys.exit(str(error))
    except Exception as error:
        sys.exit(f"Claude 호출에 실패했어요: {type(error).__name__}")

    print("\n응답:", answer)


if __name__ == "__main__":
    main()

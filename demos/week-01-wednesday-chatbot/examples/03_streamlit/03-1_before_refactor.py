"""한 파일에서 질문을 받고, 모델을 호출하고, 답을 말풍선에 그려요."""

import sys
from pathlib import Path

import streamlit as st
from anthropic import AnthropicError
from langchain_core.output_parsers import JsonOutputParser
from langsmith import tracing_context

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.chat_chain import live_model, parse_answer, prompt, sample_model
from examples.sdk_chat import SAMPLE_ANSWERS, ChatError


st.set_page_config(page_title="가상환경 챗봇")
st.title("가상환경 챗봇")

with st.sidebar:
    mode = st.radio("답변 모드", ["샘플", "Claude API"])
    st.markdown("**실습 질문**")
    for sample_question in SAMPLE_ANSWERS:
        st.write(sample_question)
    if mode == "Claude API":
        st.warning("질문을 보내면 이전 문답도 Claude API에 전송해요. API 비용이 들 수 있어요.")

messages = st.session_state.setdefault("messages", [])
for role, content in messages:
    st.chat_message(role).text(content)

question = st.chat_input("질문을 입력하세요")
if question is not None:
    question = question.strip()
    if not question:
        st.info("질문을 입력하세요.")
    else:
        st.chat_message("user").text(question)
        try:
            model = live_model() if mode == "Claude API" else sample_model
            chain = prompt | model
            # 이전 문답과 새 질문을 함께 보내고, 받은 원문을 파서로 읽어요.
            with tracing_context(enabled=False):
                message = chain.invoke({"question": question, "history": messages})
            result = parse_answer(message.text, JsonOutputParser())
        except AnthropicError:
            st.error("Claude 응답을 받지 못했어요. API 키와 연결 상태를 확인하세요.")
        except ChatError as error:
            st.error(str(error))
        else:
            reply = result["answer"]
            st.chat_message("assistant").text(reply)
            messages.extend([("user", question), ("assistant", reply)])

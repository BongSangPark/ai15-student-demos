"""LangChain 응답을 읽고 이전 문답을 이어 가는 최종 챗봇이에요."""

import streamlit as st

from examples.chat_chain import answer, live_model, sample_model
from examples.sdk_chat import SAMPLE_ANSWERS, ChatError


st.set_page_config(page_title="가상환경 챗봇")
st.title("가상환경 챗봇")

with st.sidebar:
    mode = st.radio("답변 모드", ["샘플", "Claude API"])
    st.markdown("**실습 질문**")
    for question in SAMPLE_ANSWERS:
        st.write(question)
    st.caption("채팅 기록은 이 탭에 저장해요. 이전 문답과 새 질문을 답변 함수에 함께 넘겨요.")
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
            _, result = answer(model, question, messages)
        except ChatError as error:
            st.error(str(error))
        else:
            reply = result["answer"]
            st.chat_message("assistant").text(reply)
            messages.extend([("user", question), ("assistant", reply)])

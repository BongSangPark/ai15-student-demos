"""콘솔에서 쓴 SDK 함수에 Streamlit 채팅을 연결해요."""

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.sdk_chat import ChatError, get_reply


st.title("Claude SDK 채팅")
live = st.sidebar.checkbox("Claude API로 답변 받기")
if live:
    st.sidebar.caption("이전 문답과 새 질문을 Claude API에 보내며 비용이 들 수 있어요.")
messages = st.session_state.setdefault("messages", [])

for role, text in messages:
    st.chat_message(role).text(text)

question = st.chat_input("질문을 입력하세요")
if question and question.strip():
    question = question.strip()
    st.chat_message("user").text(question)
    try:
        # 콘솔에서 쓴 함수에 현재 질문과 이전 문답을 함께 넘겨요.
        reply = get_reply(question, messages, live=live)
    except ChatError as error:
        st.error(str(error))
    else:
        st.chat_message("assistant").text(reply)
        messages.extend([("user", question), ("assistant", reply)])

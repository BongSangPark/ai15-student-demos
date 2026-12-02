"""질문과 샘플 답을 채팅 기록에 저장해요."""

import streamlit as st


st.title("샘플 채팅")
# 입력으로 코드가 다시 실행돼도 같은 탭의 문답을 꺼내요.
messages = st.session_state.setdefault("messages", [])

for role, text in messages:
    st.chat_message(role).text(text)

question = st.chat_input("질문을 입력하세요")
if question and question.strip():
    question = question.strip()
    reply = "프로젝트마다 쓸 패키지를 따로 설치하려고 가상환경을 만들어요."
    st.chat_message("user").text(question)
    st.chat_message("assistant").text(reply)
    messages.extend([("user", question), ("assistant", reply)])

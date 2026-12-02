"""입력한 메시지를 채팅 기록에 남겨요."""

import streamlit as st


st.title("채팅 기록 연습")
st.caption("보낸 메시지를 이 탭에 차례로 남겨요.")
# 코드를 다시 실행해도 이 탭에서 보낸 메시지를 꺼내요.
messages = st.session_state.setdefault("messages", [])

for role, text in messages:
    if role == "user":
        st.chat_message("user").text(text)

message = st.chat_input("메시지를 입력하세요")
if message and message.strip():
    message = message.strip()
    st.chat_message("user").text(message)
    messages.append(("user", message))

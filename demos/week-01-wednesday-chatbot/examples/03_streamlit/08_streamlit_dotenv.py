"""Streamlit에서 .env와 Claude SDK를 연결해요."""

import os
from pathlib import Path

import streamlit as st
from anthropic import Anthropic, AnthropicError
from dotenv import dotenv_values


st.title("Claude SDK 첫 연결")
st.sidebar.caption("질문을 Claude API에 보내요. API 비용이 들 수 있어요.")

question = st.chat_input("질문을 입력하세요")
if question and question.strip():
    question = question.strip()
    st.chat_message("user").text(question)
    # 실행 환경에 키가 없으면 실습 폴더의 .env를 읽어요.
    env_file = Path(__file__).resolve().parents[2] / ".env"
    api_key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        api_key = (dotenv_values(env_file).get("ANTHROPIC_API_KEY") or "").strip()
    if not api_key:
        st.error("실습 폴더의 .env에 ANTHROPIC_API_KEY를 설정해 주세요.")
        st.stop()
    try:
        with Anthropic(api_key=api_key, base_url="https://api.anthropic.com", timeout=30, max_retries=0) as client:
            response = client.messages.create(
                model="claude-haiku-4-5", max_tokens=500,
                system="처음 배우는 사람도 이해할 수 있게 쉬운 한국어로 짧게 답해 주세요.",
                messages=[{"role": "user", "content": question}],
            )
    except AnthropicError:
        st.error("Claude 응답을 받지 못했어요. API 키와 연결 상태를 확인하세요.")
        st.stop()
    reply = "\n".join(block.text for block in response.content if block.type == "text").strip()
    if not reply:
        st.error("Claude 응답에 답변 글자가 없어요.")
        st.stop()
    st.chat_message("assistant").text(reply)

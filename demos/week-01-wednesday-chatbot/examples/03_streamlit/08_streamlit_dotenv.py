"""Streamlit에서 .env와 Claude SDK를 연결해요."""

import os
from pathlib import Path

import streamlit as st
from anthropic import Anthropic, AnthropicError
from dotenv import dotenv_values


st.title("Claude SDK 첫 연결")
live = st.sidebar.checkbox("Claude API로 답변 받기")
if live:
    st.sidebar.caption("질문을 Claude API에 보내며 비용이 들 수 있어요.")

question = st.chat_input("질문을 입력하세요")
if question and question.strip():
    question = question.strip()
    st.chat_message("user").text(question)
    reply = "샘플 모드에서는 가상환경을 만드는 이유를 짧게 설명해요."
    if live:
        # .env는 Python이 실행되는 곳에서 읽고 키는 화면에 표시하지 않아요.
        env_file = Path(__file__).resolve().parents[2] / ".env"
        api_key = os.getenv("ANTHROPIC_API_KEY", "").strip()
        if not api_key:
            api_key = (dotenv_values(env_file).get("ANTHROPIC_API_KEY") or "").strip()
        if not api_key:
            st.error("프로젝트의 .env에 ANTHROPIC_API_KEY를 설정하세요.")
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
        reply = "\n".join(block.text for block in response.content if block.type == "text")
    st.chat_message("assistant").text(reply)

"""Vercel에서 기존 Streamlit 앱을 여는 ASGI 진입점."""

from pathlib import Path

import streamlit as st

# Vercel이 요청을 받으면 같은 app.py를 Streamlit으로 실행해요.
app = st.App(Path(__file__).with_name("app.py"))

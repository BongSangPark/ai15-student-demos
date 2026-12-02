"""Vercel에서 기존 Streamlit 앱을 여는 ASGI 진입점."""

from pathlib import Path

import streamlit as st

app = st.App(Path(__file__).with_name("app.py"))

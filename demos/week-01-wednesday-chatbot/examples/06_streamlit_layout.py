"""본문, 사이드바, 두 열의 위치를 확인해요."""

import streamlit as st


st.title("가상환경 실습")
with st.sidebar:
    st.header("실습 순서")
    st.write("가상환경 만들기 → 패키지 설치하기")

left, right = st.columns(2)
left.subheader("가상환경 만들기")
left.code("python -m venv .venv", language="bash")
right.subheader("패키지 설치하기")
right.code("python -m pip install -r requirements.txt", language="bash")

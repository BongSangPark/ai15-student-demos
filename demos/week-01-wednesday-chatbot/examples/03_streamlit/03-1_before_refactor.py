import streamlit as st

st.title("가상환경 챗봇")
st.caption("질문을 입력하면 준비된 샘플 답변을 보여 줘요.")

question = st.text_input("질문", placeholder="가상환경은 왜 만드나요?")
if question.strip():
    st.write("가상환경을 만들면 프로젝트마다 필요한 패키지를 따로 설치할 수 있어요.")

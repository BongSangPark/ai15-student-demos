"""JSON 응답의 설명과 예시를 화면에 따로 보여 주는 실습이에요."""

import streamlit as st

from examples.chat_chain import answer, live_model, sample_model
from examples.sdk_chat import SAMPLE_ANSWERS, ChatError


st.set_page_config(page_title="가상환경 학습 도우미")
st.title("가상환경 학습 도우미")

mode = st.radio("답변 모드", ["샘플", "Claude API"], horizontal=True)
if mode == "Claude API":
    st.warning("답변 받기를 누르면 질문을 Claude API로 보내요. API 비용이 들 수 있어요.")
else:
    st.caption("샘플은 제공된 실습 질문에 미리 준비한 답을 보여 줘요.")

with st.form("question_form"):
    sample_question = st.selectbox("실습 질문", list(SAMPLE_ANSWERS))
    custom_question = st.text_input(
        "직접 질문하기 (선택)", help="비워 두면 위에서 고른 질문을 써요."
    )
    submitted = st.form_submit_button("답변 받기", type="primary")

if submitted:
    question = custom_question.strip() or sample_question
    try:
        with st.spinner("답변을 불러오는 중이에요."):
            model = live_model() if mode == "Claude API" else sample_model
            # answer()는 모델을 한 번만 호출해 JSON 원문과 항목별로 꺼내 읽을 수 있는 딕셔너리를 돌려줘요.
            raw_json, result = answer(model, question)
    except ChatError as error:
        st.error(str(error))
    else:
        # answer는 읽을 설명이라 글로, example은 터미널에서 써 볼 수 있게 복사하는 칸에 보여 줘요.
        st.subheader("설명")
        st.text(result["answer"])
        st.subheader("명령 또는 예시")
        st.code(result["example"], language=None)

        with st.expander("JSON 원문 보기"):
            st.code(raw_json, language="json")

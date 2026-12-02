"""structured_demo.py의 체인을 Streamlit 화면에 연결한 데모예요.

실행: python -m streamlit run examples/demo/structured_app.py
"""

import json
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples.demo.structured_demo import chain
from examples.sdk_chat import ChatError


st.set_page_config(page_title="형식 맞춤 답변 데모")
st.title("형식 맞춤 답변 데모")
st.caption("Claude 답변을 ProductComparison 형식에 맞춰 받아 보여 줘요.")

question = st.text_area(
    "질문",
    value="AI(LLM) 구축 시 개발방법론 설명해줘. 머메이드로도 설명해줘",
    height=100,
)

if st.button("답변 받기", type="primary"):
    if not question.strip():
        st.info("질문을 입력하세요.")
    else:
        try:
            with st.spinner("Claude가 답변을 만드는 중이에요..."):
                result = chain.invoke({"question": question.strip()})
        except ChatError as error:
            st.error(str(error))
        except Exception as error:
            st.error(f"Claude 호출에 실패했어요: {type(error).__name__}")
        else:
            data = result.model_dump()

            st.subheader(data["title"])
            st.write(data["summary"])

            st.markdown("**핵심 차이점**")
            for point in data["key_points"]:
                st.markdown(f"- {point}")

            st.info(f"**추천 대상:** {data['best_for']}")

            with st.expander("원본 dict 보기"):
                st.code(json.dumps(data, ensure_ascii=False, indent=2), language="json")

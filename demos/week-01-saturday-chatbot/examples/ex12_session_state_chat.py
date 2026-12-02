"""키 없이 두 번 질문하고, 샘플 모델이 받은 메시지를 확인합니다."""

import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.runnables import RunnableLambda
from examples.ex06_langchain_pipeline import answer


def to_history(items):
    # 화면용 기록을 LangChain이 읽는 메시지로 바꿔요.
    classes = {"user": HumanMessage, "assistant": AIMessage}
    return [classes[item["role"]](content=item["content"]) for item in items]


def sample_reply(value):
    # 현재 질문 앞에 있는 사용자 메시지만 찾아요.
    received = value.to_messages()
    st.session_state["last_input"] = [f"{m.type} · {m.content}" for m in received]
    earlier = [m.content for m in received[:-1] if isinstance(m, HumanMessage)]
    previous = earlier[-1] if earlier else "아직 없어요."
    return AIMessage(content=f"앞에서 받은 질문 · {previous}")


st.title("대화 기록 연습")
st.caption("샘플 모드 · API 키 없이 실행해요.")
messages = st.session_state.setdefault("messages", [])
if st.button("대화 지우기"):
    messages.clear()
    st.session_state.pop("last_input", None)
for message in messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = (st.chat_input("질문을 입력하세요") or "").strip()
if question:
    messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    # 마지막에 추가한 질문은 answer()의 question 인자로 따로 보내요.
    history = to_history(messages[:-1])
    model = RunnableLambda(sample_reply)
    reply = answer(model, "쉬운 한국어로 답해요.", question, history)
    messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)

if "last_input" in st.session_state:
    with st.expander("이번에 샘플 모델이 받은 메시지"):
        st.code("\n".join(st.session_state["last_input"]), language=None)

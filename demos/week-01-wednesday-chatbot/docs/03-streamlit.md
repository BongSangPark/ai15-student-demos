# Streamlit으로 입력과 답변 보여 주기

입문 예제는 `st.text_input()`으로 질문 하나를 받고 준비된 답을 `st.write()`로 보여 줘요. [03-1번 입력 예제](../examples/03_streamlit/03-1_before_refactor.py)

최종 챗봇은 `st.chat_input()`으로 질문을 받아 JSON의 `answer`를 말풍선에 표시하고 문답을 `st.session_state`에 저장해요. **샘플** 모드는 키 없이 실행할 수 있어요. [가상환경 챗봇](../app.py)

음식 추천 앱에서 **추천 받기**를 누르면 실제 Claude API에 요청해요. 실행하기 전에 `.env`에 `ANTHROPIC_API_KEY`를 넣으세요. [오늘 뭐 먹지?](../app2.py)

추천을 받은 뒤 **음식 종류**에서 **전체**, **한식**, **중식**, **일식**을 골라 보세요. 필터는 저장된 목록에만 적용돼요.
**출력 결과 보기**를 누르면 필터를 적용하기 전 전체 추천 목록을 JSON으로 볼 수 있어요.

실습 폴더에서 `.venv`의 Python으로 실행하세요. 다음 앱을 열기 전에 터미널에서 `Ctrl+C`로 서버를 멈추세요.

```sh
python -m streamlit run examples/03_streamlit/03-1_before_refactor.py
python -m streamlit run app.py
python -m streamlit run app2.py
```

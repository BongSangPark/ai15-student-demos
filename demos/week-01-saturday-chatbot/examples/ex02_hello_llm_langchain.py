from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

API_KEY = "여기에-내-OpenAI-키를-붙여넣으세요"
# 실습용입니다. 키를 넣은 파일은 GitHub에 올리지 마세요. 실제 앱은 .env 를 씁니다(ex03_llm_call.py 참고)
if API_KEY == "여기에-내-OpenAI-키를-붙여넣으세요":
    print("ex02_hello_llm_langchain.py를 열고 API_KEY에 내 OpenAI 키를 붙여넣은 뒤 다시 실행하세요.")
    raise SystemExit

model = ChatOpenAI(model="gpt-4.1-mini", api_key=API_KEY, base_url="https://api.openai.com/v1",
                   timeout=20, max_retries=0, max_tokens=100, use_responses_api=True, store=False)
response = model.invoke([SystemMessage(content="초보자도 이해할 수 있도록 한국어로 한 문장만 답해 줘."),
                         HumanMessage(content="Python 가상환경이 뭐예요?")])
# 이 글자가 웹 화면(프론트)에서는 채팅 말풍선으로 보일 뿐입니다.
print(response.text)

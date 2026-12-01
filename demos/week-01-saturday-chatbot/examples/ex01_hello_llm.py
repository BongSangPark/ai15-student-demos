from openai import OpenAI

API_KEY = "여기에-내-OpenAI-키를-붙여넣으세요"
# 실습용입니다. 키를 넣은 파일은 GitHub에 올리지 마세요. 실제 앱은 .env 를 씁니다(ex03_llm_call.py 참고)
if API_KEY == "여기에-내-OpenAI-키를-붙여넣으세요":
    print("ex01_hello_llm.py를 열고 API_KEY에 내 OpenAI 키를 붙여넣은 뒤 다시 실행하세요.")
    raise SystemExit

client = OpenAI(api_key=API_KEY, base_url="https://api.openai.com/v1", timeout=20, max_retries=0)
response = client.responses.create(
    model="gpt-4.1-mini", instructions="초보자도 이해할 수 있도록 한국어로 한 문장만 답해 줘.",
    input="Python 가상환경이 뭐예요?", max_output_tokens=100, store=False,
)
# 이 글자가 웹 화면(프론트)에서는 채팅 말풍선으로 보일 뿐입니다.
print(response.output_text)

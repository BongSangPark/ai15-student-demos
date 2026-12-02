# 가상환경 챗봇 만들고 배포하기

학생용 저장소를 **Fork**한 뒤 내 포크를 복제하고, 바이브코딩 도구에서 `demos/week-01-wednesday-chatbot`을 여세요. [학생용 저장소](https://github.com/DevYeop/ai15-student-demos)

## 복사할 프롬프트

```text
이 폴더의 app.py를 바탕으로 가상환경 질문 한 줄을 받는 앱을 만들어 주세요.
LangChain의 ChatAnthropic으로 Claude API에 보내고, 한국어 답변 한 줄을 Streamlit에 표시해 주세요.
기본은 키 없는 샘플 모드로 두세요. Claude API 키는 서버 환경 변수나 로컬 .env의 ANTHROPIC_API_KEY에서만 읽으세요.
.gitignore에 .env와 .venv를 유지하고 기존 Vercel용 pyproject.toml과 vercel_app.py를 재사용해 주세요.
작업 뒤 실제 파일 경로·줄 범위·역할을 3~4행 Markdown 표로, 입력→LangChain→LLM API→화면은 Mermaid로 보여 주세요.
확인은 샘플로 하고, Git 업로드와 배포는 제가 할게요.
```

## 코드에서 확인할 곳

아래 줄 번호는 수업용 원본 기준이에요. 도구가 파일을 바꿨다면 같은 역할을 하는 줄을 찾아보세요.

| 파일 | 줄 | 역할 |
| --- | --- | --- |
| [app.py](../app.py#L26-L36) | 26–36 | 질문을 받고 선택한 모드의 모델로 `answer()`를 호출해요. |
| [examples/chat_chain.py](../examples/chat_chain.py#L29-L41) | 29–41 | `chain.invoke()`로 모델을 실행해요. Claude API 모드에서는 이때 요청을 보내요. |
| [app.py](../app.py#L40-L43) | 40–43 | 답변을 말풍선에 표시하고 문답을 기록해요. |

```mermaid
flowchart LR
    A[Streamlit 질문 입력] --> B[LangChain 프롬프트] --> C[Claude API] --> D[JSON 파서] --> E[Streamlit 답변 표시]
```

## 실행부터 배포까지

1. **내 PC에서 확인** · `.venv`의 Python으로 `python -m streamlit run app.py`를 실행하세요. **샘플** 모드에서 “가상환경은 왜 만드나요?”를 보내 답변을 확인하세요. [설치와 실행](../README.md#직접-설치하고-실행하기)
2. **GitHub에 먼저 push** · `git remote -v`와 `git branch --show-current`로 `origin`이 내 포크이고 브랜치가 `main`인지 확인하세요. 수정한 실습 파일만 `git add`로 골라 담고 `git diff --cached`에서 `.env`와 API 키가 빠졌는지 확인하세요. `git commit -m "Update virtual environment chatbot"`으로 커밋한 뒤 `git push origin main`을 실행하세요.
3. **Vercel에 배포** · GitHub 포크를 프로젝트로 가져오고 **Root Directory**를 `demos/week-01-wednesday-chatbot`으로 지정하세요. 샘플 앱은 키 없이 배포하세요. 실제 Claude API를 쓸 때는 Vercel의 **Environment Variables**에 `ANTHROPIC_API_KEY`를 등록하세요. [Vercel 배포 설정](../README.md#vercel에서-streamlit-챗봇-배포하기)
4. **배포 주소에서 확인** · 최신 배포가 **Ready**이고 방금 올린 커밋과 일치하면 배포 주소를 열어 같은 질문을 **샘플** 모드로 보내세요.

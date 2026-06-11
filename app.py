import streamlit as st
from google import genai
from google.genai import types

# -----------------------------
# 페이지 설정
# -----------------------------
st.set_page_config(
    page_title="수면시간 챗봇",
    page_icon="😴",
    layout="centered"
)

st.title("😴 수면시간 도우미 챗봇")
st.caption("Gemini 2.5 Flash Lite 기반")

# -----------------------------
# API 키 확인
# -----------------------------
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    st.error("GEMINI_API_KEY가 설정되지 않았습니다.")
    st.stop()

# -----------------------------
# Gemini 클라이언트 생성
# -----------------------------
client = genai.Client(api_key=api_key)

# -----------------------------
# 채팅 기록 저장
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "안녕하세요! 😴\n\n"
                "수면 시간 계산, 권장 수면 시간, "
                "수면 습관 개선 등에 대해 질문해 주세요."
            )
        }
    ]

# 기존 메시지 출력
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------------
# 사용자 입력
# -----------------------------
prompt = st.chat_input("질문을 입력하세요")

if prompt:

    # 사용자 메시지 저장
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        with st.chat_message("assistant"):
            with st.spinner("생각 중..."):

                # 대화 이력 구성
                conversation = []

                system_prompt = """
                너는 수면 전문 AI 도우미다.

                역할:
                - 수면 시간 계산
                - 권장 수면 시간 안내
                - 수면 습관 개선 팁 제공
                - 건강 관련 질문에 일반적인 정보 제공

                주의:
                - 의학적 진단은 하지 않는다.
                - 응급상황은 병원 방문을 권장한다.
                """

                conversation.append(
                    types.Content(
                        role="user",
                        parts=[types.Part(text=system_prompt)]
                    )
                )

                for m in st.session_state.messages:
                    role = "model" if m["role"] == "assistant" else "user"

                    conversation.append(
                        types.Content(
                            role=role,
                            parts=[types.Part(text=m["content"])]
                        )
                    )

                response = client.models.generate_content(
                    model="gemini-2.5-flash-lite",
                    contents=conversation
                )

                answer = response.text

                st.markdown(answer)

        # 응답 저장
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

    except Exception as e:
        error_msg = f"오류가 발생했습니다.\n\n{str(e)}"

        with st.chat_message("assistant"):
            st.error(error_msg)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": error_msg
            }
        )

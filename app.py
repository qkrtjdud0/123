import streamlit as st

# 페이지 설정
st.set_page_config(
    page_title="나의 스트림릿 사이트",
    page_icon="✨",
    layout="centered"
)

# 사이드바 메뉴
page = st.sidebar.radio(
    "페이지 선택",
    ["박서영 바보", "집가고 싶다"]
)

# -------------------------------
# 1페이지
# -------------------------------
if page == "박서영 바보":
    st.title("😆 박서영 바보 페이지")
    
    st.header("오늘의 메시지")
    st.write("박서영은 바보다!!! 🤪")

    st.image(
        "https://media.giphy.com/media/ICOgUNjpvO0PC/giphy.gif",
        caption="장난치는 중",
        use_container_width=True
    )

    st.success("이 페이지는 유쾌함으로 가득 차 있습니다.")

    if st.button("버튼 눌러보기"):
        st.balloons()
        st.write("🎉 박서영 바보 인정!")

# -------------------------------
# 2페이지
# -------------------------------
elif page == "집가고 싶다":
    st.title("🏠 집가고 싶다 페이지")

    st.header("현재 상태")
    st.write("집 가고 싶다... 너무 피곤하다 😭")

    mood = st.slider("현재 피곤한 정도", 0, 100, 80)

    st.write(f"현재 피곤도: {mood}%")

    if mood >= 70:
        st.warning("당장 집에 가야 할 것 같습니다.")
    else:
        st.info("조금만 더 버텨보자!")

    st.image(
        "https://media.giphy.com/media/l0MYt5jPR6QX5pnqM/giphy.gif",
        caption="퇴근 희망",
        use_container_width=True
    )

    if st.button("집 보내줘"):
        st.snow()
        st.write("🚪 퇴근 성공!")

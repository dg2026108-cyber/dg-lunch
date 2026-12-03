import streamlit as st
st.title('채율이의 첫 웹앱')
st.write('안녕하세용')

import streamlit as st

# ---------------------------------
# 1. 페이지 기본 설정
# ---------------------------------
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# ---------------------------------
# 2. 급식 메뉴 데이터
# ---------------------------------
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# ---------------------------------
# 3. 하트와 싫어요 개수 초기화
# ---------------------------------
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {
        menu: 0 for menu in menus
    }

# ---------------------------------
# 4. 화면 제목
# ---------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍽️")

st.write("좋아하는 메뉴에는 ❤️ 싫어하는 메뉴에는 💔를 눌러 주세요!")

st.divider()

# ---------------------------------
# 5. 메뉴와 좋아요 / 싫어요 버튼 출력
# ---------------------------------
for i, menu in enumerate(menus):

    # 메뉴 이름과 버튼을 배치합니다.
    col1, col2, col3 = st.columns([3, 1, 1])

    with col1:
        st.write(f"🍴 {menu}")

    with col2:
        # 좋아요 버튼
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.hearts[menu] += 1
            st.rerun()

    with col3:
        # 싫어요 버튼
        if st.button(
            f"💔 {st.session_state.dislikes[menu]}",
            key=f"dislike_{i}",
            use_container_width=True
        ):
            st.session_state.dislikes[menu] += 1
            st.rerun()

# ---------------------------------
# 6. 마무리 안내
# ---------------------------------
st.divider()

st.caption("💗 좋아하는 메뉴와 싫어하는 메뉴를 자유롭게 표현해 보세요!")


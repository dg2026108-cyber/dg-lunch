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
# 3. 하트 개수 초기화
# ---------------------------------
# 처음 실행할 때 메뉴별 하트 개수를 0으로 설정합니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# ---------------------------------
# 4. 화면 제목
# ---------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍽️")

st.write("오늘 가장 좋아하는 급식 메뉴에 하트를 눌러 주세요!")

st.divider()

# ---------------------------------
# 5. 메뉴와 하트 버튼 출력
# ---------------------------------
for i, menu in enumerate(menus):

    # 메뉴와 버튼을 나란히 배치합니다.
    col1, col2 = st.columns([4, 1])

    with col1:
        # 메뉴 이름을 한 줄씩 보여 줍니다.
        st.write(f"🍴 {menu}")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트가 1 증가합니다.
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.hearts[menu] += 1
            st.rerun()

# ---------------------------------
# 6. 마무리 안내
# ---------------------------------
st.divider()
st.caption("💗 여러분의 하트로 오늘의 인기 메뉴를 만들어 주세요!")

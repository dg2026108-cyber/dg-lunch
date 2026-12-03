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
# 2. 급식 메뉴와 그림 주소
# ---------------------------------
menus = [
    {
        "name": "친환경잡곡밥",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"
    },
    {
        "name": "꿀호떡",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp"
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"
    },
    {
        "name": "배추김치",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
    }
]

# ---------------------------------
# 3. 좋아요와 싫어요 개수 초기화
# ---------------------------------
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu["name"]: 0 for menu in menus
    }

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {
        menu["name"]: 0 for menu in menus
    }

# ---------------------------------
# 4. 화면 제목
# ---------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍽️")

st.write("오늘의 급식 메뉴를 확인하고 마음을 표현해 보세요!")
st.write("❤️ 좋아하는 메뉴 / 💔 싫어하는 메뉴")

st.divider()

# ---------------------------------
# 5. 메뉴 사진과 이름, 버튼 표시
# ---------------------------------
for i, menu in enumerate(menus):

    # 메뉴 사진, 이름, 좋아요, 싫어요 영역
    col1, col2, col3, col4 = st.columns([1, 3, 1, 1])

    with col1:
        # 메뉴 사진 표시
        st.image(
            menu["image"],
            width=65
        )

    with col2:
        # 메뉴 이름 표시
        st.write("")
        st.write(f"🍴 {menu['name']}")

    with col3:
        # 좋아요 버튼
        if st.button(
            f"❤️ {st.session_state.hearts[menu['name']]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.hearts[menu["name"]] += 1
            st.rerun()

    with col4:
        # 싫어요 버튼
        if st.button(
            f"💔 {st.session_state.dislikes[menu['name']]}",
            key=f"dislike_{i}",
            use_container_width=True
        ):
            st.session_state.dislikes[menu["name"]] += 1
            st.rerun()

# ---------------------------------
# 6. 마무리 안내
# ---------------------------------
st.divider()

st.caption("💗 여러분의 하트로 오늘의 인기 메뉴를 만들어 주세요!")
st.caption("🍽️ 두근두근 급식실에서 즐거운 점심시간 보내세요!")


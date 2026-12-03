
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
# 5. 오늘의 급식 순위 (맨 위에 표시)
# ---------------------------------
st.title("🏆 오늘의 급식 순위")

# 가장 높은 좋아요와 싫어요 개수 계산
max_likes = max(st.session_state.hearts.values())
max_dislikes = max(st.session_state.dislikes.values())

# 좋아요 1위 메뉴 찾기
best_menus = [
    name for name, count in st.session_state.hearts.items()
    if count == max_likes
]

# 싫어요 1위 메뉴 찾기
worst_menus = [
    name for name, count in st.session_state.dislikes.items()
    if count == max_dislikes
]

# 좋아요 1위 출력
st.subheader("❤️ 가장 좋아하는 메뉴 1위")

if max_likes == 0:
    st.info("아직 좋아요 투표가 없어요!")
else:
    for name in best_menus:
        st.success(f"🥇 {name} ({max_likes}표)")

# 싫어요 1위 출력
st.subheader("💔 가장 싫어하는 메뉴 1위")

if max_dislikes == 0:
    st.info("아직 싫어요 투표가 없어요!")
else:
    for name in worst_menus:
        st.error(f"🥇 {name} ({max_dislikes}표)")

st.divider()

# ---------------------------------
# 6. 급식 메뉴 목록
# ---------------------------------
st.subheader("🍽️ 오늘의 점심 메뉴")

for i, menu in enumerate(menus):

    menu_name = menu["name"]

    # 사진, 메뉴 이름, 좋아요, 싫어요 영역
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
        st.write(f"🍴 {menu_name}")

    with col3:
        # 좋아요 버튼
        if st.button(
            f"❤️ {st.session_state.hearts[menu_name]}",
            key=f"like_button_{i}_{menu_name}",
            use_container_width=True
        ):
            st.session_state.hearts[menu_name] += 1
            st.rerun()

    with col4:
        # 싫어요 버튼
        if st.button(
            f"💔 {st.session_state.dislikes[menu_name]}",
            key=f"dislike_button_{i}_{menu_name}",
            use_container_width=True
        ):
            st.session_state.dislikes[menu_name] += 1
            st.rerun()

# ---------------------------------
# 7. 마무리 안내
# ---------------------------------
st.divider()

st.caption("💗 여러분의 투표로 만들어지는 오늘의 급식 순위!")
st.caption("🍽️ 두근두근 급식실에서 즐거운 점심시간 보내세요!")

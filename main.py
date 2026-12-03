
# ---------------------------------
# 4. 화면 제목
# ---------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍽️")

st.write("오늘의 급식 메뉴를 확인하고 마음을 표현해 보세요!")
st.divider()

# ---------------------------------
# 5. 오늘의 인기 메뉴 순위 (맨 위!)
# ---------------------------------
st.title("🏆 오늘의 급식 순위")

max_likes = max(st.session_state.hearts.values())
max_dislikes = max(st.session_state.dislikes.values())

best_menus = [
    name for name, count in st.session_state.hearts.items()
    if count == max_likes
]

worst_menus = [
    name for name, count in st.session_state.dislikes.items()
    if count == max_dislikes
]

st.subheader("❤️ 가장 좋아하는 메뉴 1위")

if max_likes == 0:
    st.info("아직 좋아요 투표가 없어요!")
else:
    for name in best_menus:
        st.success(f"🥇 {name} ({max_likes}표)")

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
st.subheader("🍽️ 오늘의 메뉴")

for i, menu in enumerate(menus):

    menu_name = menu["name"]

    col1, col2, col3, col4 = st.columns([1, 3, 1, 1])

    with col1:
        st.image(menu["image"], width=65)

    with col2:
        st.write("")
        st.write(f"🍴 {menu_name}")

    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[menu_name]}",
            key=f"like_button_{i}_{menu_name}",
            use_container_width=True
        ):
            st.session_state.hearts[menu_name] += 1
            st.rerun()

    with col4:
        if st.button(
            f"💔 {st.session_state.dislikes[menu_name]}",
            key=f"dislike_button_{i}_{menu_name}",
            use_container_width=True
        ):
            st.session_state.dislikes[menu_name] += 1
            st.rerun()

# ---------------------------------
# 7. 마무리
# ---------------------------------
st.divider()
st.caption("💗 여러분의 투표로 만들어지는 오늘의 급식 순위!")

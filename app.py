import streamlit as st
import pandas as pd


st.set_page_config(
    page_title="나의 탄생색",
    page_icon="🎨"
)


# 한국어 번역 데이터 읽기
colors = pd.read_csv("birthday_colors_korean.csv")


st.title("🎨 나의 탄생색")
st.write("태어난 월과 일을 선택하세요.")


# 월 선택
month = st.selectbox(
    "태어난 월",
    range(1, 13),
    format_func=lambda x: f"{x}월"
)


# 월별 날짜 수
days_in_month = {
    1: 31,
    2: 29,
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31
}


# 일 선택
day = st.selectbox(
    "태어난 일",
    range(1, days_in_month[month] + 1),
    format_func=lambda x: f"{x}일"
)


# 결과 버튼
if st.button("내 탄생색 보기"):

    date_key = f"{month:02d}-{day:02d}"

    result = colors[
        colors["date"] == date_key
    ]

    if not result.empty:

        result = result.iloc[0]

        hex_color = result["hex"]
        name_ko = result["name_ko"]
        feature_ko = result["feature_ko"]
        keywords_ko = result["keywords_ko"]

        # 비어 있는 값 처리
        if pd.isna(name_ko):
            name_ko = "색상명 정보 없음"

        if pd.isna(feature_ko):
            feature_ko = "이 색의 특징 정보가 아직 없습니다."

        if pd.isna(keywords_ko):
            keywords_ko = "이 색의 색말 정보가 아직 없습니다."

        st.markdown("---")

        st.write(
            f"### {month}월 {day}일의 탄생색"
        )

        # 실제 색상 표시
        st.markdown(
            f"""
            <div style="
                background-color: {hex_color};
                height: 280px;
                border-radius: 25px;
                margin-top: 20px;
                margin-bottom: 30px;
            ">
            </div>
            """,
            unsafe_allow_html=True
        )

        # 결과
        st.title(name_ko)

        st.code(hex_color)

        st.write("### 🎨 색말")
        st.write(keywords_ko)

        # st.write("### ✨ 이 색의 특징")
        # st.write(feature_ko)

    else:
        st.write("해당 날짜의 탄생색 데이터가 없습니다.")
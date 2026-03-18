import streamlit as st

st.title("자기소개!")

st.subheader("이름")
st.markdown("<span style='color: black; font-weight: bold;'>이헤성</span>", unsafe_allow_html=True)

st.subheader("정보")
st.write("나이: 23살")
st.write("성별: 남자")
st.write("사는 곳: 김포")
st.markdown("<u><span style='color: black;'>학생</span></u>", unsafe_allow_html=True)

st.subheader("취미")
st.markdown("- <span style='color: black;'>**대학교 공부**</span>", unsafe_allow_html=True)
st.markdown("- <span style='color: black;'>**운동**</span>", unsafe_allow_html=True)
st.markdown("- <span style='color: black;'>**친구들 모임**</span>", unsafe_allow_html=True)

import streamlit as st

st.title("🎈 Streamlit 기본 요소")

st.header("텍스트 요소")
st.subheader("Subheader 예제")
st.text("일반 텍스트입니다")
st.markdown("**마크다운** 텍스트 - *이탤릭*, `코드`")
st.write("st.write는 다양한 형식을 지원합니다")

st.divider()

st.header("입력 요소")
name = st.text_input("이름을 입력하세요")
age = st.slider("나이를 선택하세요", 0, 100, 25)
option = st.selectbox("선택지를 고르세요", ["옵션1", "옵션2", "옵션3"])
agree = st.checkbox("동의하십니까?")

st.divider()

st.header("버튼 & 상호작용")
if st.button("클릭하세요!"):
    st.success("버튼이 클릭되었습니다!")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("메트릭1", "100")
with col2:
    st.metric("메트릭2", "200")
with col3:
    st.metric("메트릭3", "300")

st.divider()

st.footer("© 2026 My Streamlit App")

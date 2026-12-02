from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import streamlit as st

load_dotenv()
chat_model = ChatOpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    model="gemini-2.5-flash"
)

st.title("인공지능 시인")
st.caption("학번: 2671200 | 이름: 황준하")

subject = st.text_input("시의 주제를 입력해 주세요.")
st.write("시의 주제 : " + subject)

if st.button("시 작성"):
    with st.spinner("시 작성 중..."):
        result = chat_model.invoke(subject + "에 대한 시를 써줘")
        st.write(result.content)

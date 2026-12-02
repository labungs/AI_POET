import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from openai import OpenAI
import streamlit as st

load_dotenv()

BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
API_KEY = os.getenv("OPENAI_API_KEY")

@st.cache_resource
def get_model_name(api_key: str) -> str:
    client = OpenAI(api_key=api_key, base_url=BASE_URL)
    excluded = ("image", "tts", "audio", "embedding", "computer-use", "robotics")
    candidates = [
        m.id for m in client.models.list().data
        if "flash" in m.id.lower() and not any(word in m.id.lower() for word in excluded)
    ]
    return candidates[0] if candidates else "gemini-flash-latest"

chat_model = ChatOpenAI(
    base_url=BASE_URL,
    model=get_model_name(API_KEY),
    api_key=API_KEY,
)

st.title("인공지능 시인")
st.caption("학번: 2671200 | 이름: 황준하")

subject = st.text_input("시의 주제를 입력해 주세요.")
st.write("시의 주제 : " + subject)

if st.button("시 작성"):
    with st.spinner("시 작성 중..."):
        result = chat_model.invoke(subject + "에 대한 시를 써줘")
        st.write(result.content)

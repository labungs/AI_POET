import os
from dotenv import load_dotenv
from google import genai
import streamlit as st

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
client = genai.Client(api_key=API_KEY)

st.title("인공지능 시인")
st.caption("학번: 2671200 | 이름: 황준하")

subject = st.text_input("시의 주제를 입력해 주세요.")
st.write("시의 주제 : " + subject)

if st.button("시 작성"):
    with st.spinner("시 작성 중..."):
        last_error = None
        for model_name in ["gemini-3.8-flash", "gemini-flash-latest"]:
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=subject + "에 대한 시를 써줘",
                )
                st.write(response.text)
                last_error = None
                break
            except Exception as e:
                last_error = e
        if last_error is not None:
            st.error(f"오류 상세: {last_error}")

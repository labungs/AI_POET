import os
from dotenv import load_dotenv
from google import genai
import streamlit as st

load_dotenv()

API_KEY = (os.getenv("OPENAI_API_KEY") or "").strip()
client = genai.Client(api_key=API_KEY)


@st.cache_resource
def get_available_models() -> list[str]:
    found = []
    try:
        for m in client.models.list():
            name = getattr(m, "name", "") or ""
            actions = getattr(m, "supported_actions", None) or []
            if actions and "generateContent" not in actions:
                continue
            lower = name.lower()
            excluded = (
                "image",
                "tts",
                "audio",
                "embedding",
                "imagen",
                "veo",
                "robotics",
                "computer-use",
            )
            if "gemini" in lower and not any(w in lower for w in excluded):
                found.append(name)
    except Exception:
        pass

    flash_models = [m for m in found if "flash" in m.lower()]
    other_models = [m for m in found if "flash" not in m.lower()]
    fallbacks = [
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite",
        "gemini-2.0-flash-001",
        "gemini-2.5-pro",
    ]
    ordered = []
    for m in flash_models + other_models + fallbacks:
        if m not in ordered:
            ordered.append(m)
    return ordered


st.title("인공지능 시인")
st.caption("학번: 2671200 | 이름: 황준하")

subject = st.text_input("시의 주제를 입력해 주세요.")
st.write("시의 주제 : " + subject)

if st.button("시 작성"):
    with st.spinner("시 작성 중..."):
        models = get_available_models()
        errors = []
        success = False
        for model_name in models:
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=subject + "에 대한 시를 써줘",
                )
                st.write(response.text)
                success = True
                break
            except Exception as e:
                errors.append(f"{model_name}: {e}")
        if not success:
            st.error("시도한 모델 목록: " + ", ".join(models))
            st.error("오류 상세:\n" + "\n".join(errors[:3]))

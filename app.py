import os
import streamlit as st
from google import genai

st.set_page_config(page_title="Notebook Studio", layout="wide")
st.title("Notebook Studio")

api_key = os.getenv("GEMINI_API_KEY") or st.text_input(
    "Enter Gemini API Key", type="password"
)

uploaded_files = st.file_uploader(
    "Upload source files (PDF, TXT, DOCX, MD)",
    accept_multiple_files=True,
)

if api_key and uploaded_files:
    client = genai.Client(api_key=api_key)
    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        ["Chat", "Mind Map", "Flashcards", "Quiz", "Audio"]
    )
    with tab1:
        st.info("Chat module ready to wire up.")
    with tab2:
        st.info("Mind map module ready to wire up.")
    with tab3:
        st.info("Flashcards module ready to wire up.")
    with tab4:
        st.info("Quiz module ready to wire up.")
    with tab5:
        st.info("Audio overview module ready to wire up.")

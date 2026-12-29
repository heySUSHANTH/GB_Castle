import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="GB Castle | Yelagiri",
    page_icon="🏰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

html_file = Path(__file__).parent / "index.html"
html_content = html_file.read_text(encoding="utf-8")

# Render the original index.html unchanged inside Streamlit.
components.html(html_content, height=1000, scrolling=True)

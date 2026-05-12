import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Space Invaders",
    page_icon="👾",
    layout="centered",
)

# Remove Streamlit chrome so the game fills the viewport cleanly
st.markdown("""
<style>
  #MainMenu, header, footer { visibility: hidden; }
  .block-container { padding: 0 !important; max-width: 100% !important; }
  [data-testid="stAppViewContainer"] { background: #000; }
</style>
""", unsafe_allow_html=True)

game_html = Path("index.html").read_text()
st.components.v1.html(game_html, height=680, scrolling=False)

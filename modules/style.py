import plotly.express as px
import streamlit as st

COLORS = ["#BA2A53", "#F39F99", "#FEBE83", "#8B7A27", "#CFACBD"]

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@500;700&display=swap');
h1, h2, h3, p, label, button {font-family: 'Quicksand', sans-serif !important;}
.hero {background: linear-gradient(120deg, #FEBE83, #F39F99); border-radius: 28px;
       padding: 26px 32px; margin-bottom: 20px;}
.hero h2 {margin: 0; color: #7A1836;}
[data-testid="stMetric"] {background: white; border: 2px solid #CFACBD;
       border-radius: 22px; padding: 16px; box-shadow: 0 6px 16px #ba2a5318;}
.stButton button, .stDownloadButton button {border-radius: 999px; border: 2px solid #BA2A53;}
</style>"""

def apply():
    px.defaults.color_discrete_sequence = COLORS
    st.markdown(CSS, unsafe_allow_html=True)

def hero(title, text):
    st.markdown(f'<div class="hero"><h2>{title}</h2><p>{text}</p></div>', unsafe_allow_html=True)

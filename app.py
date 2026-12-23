# AI-assisted code
import pandas as pd
import plotly.express as px
import streamlit as st
from modules import style
from modules import loader
from views import explore, clean, charts, export

st.set_page_config(page_title="Data Analysis Platform", layout="wide")
style.apply()
state = st.session_state
PAGES = ["Dashboard", "Data Explorer", "Data Cleaning", "Exploratory Data Analysis",
         "Visualization", "Data Preprocessing", "Export & Download"]

file = st.sidebar.file_uploader("Upload a dataset", type=["csv", "xlsx", "xls"])
page = st.sidebar.radio("Section", PAGES)
if not file:
    style.hero("Data Analysis Platform", "Your data, but make it pretty.")
    st.info("Upload a CSV or Excel file from the sidebar to start.")
    st.stop()
try:
    raw = loader.load(file)
    raw.columns = raw.columns.astype(str)
    key = (file.file_id, tuple(raw.columns), len(raw))
    if state.get("key") != key:
        state.key, state.df = key, loader.detect_types(raw)
except Exception as e:
    st.error(f"Could not read this file: {e}")
    st.stop()
if st.sidebar.button("Reset to original data"):
    state.df = loader.detect_types(raw)

df = state.df
with st.sidebar.expander("Filter rows"):
    col = st.selectbox("Column", [None] + list(df.columns))
    view = df
    if col and col in loader.numeric(df) and df[col].nunique() > 1:
        lo, hi = float(df[col].min()), float(df[col].max())
        a, b = st.slider("Range", lo, hi, (lo, hi))
        view = df[df[col].between(a, b)]
    elif col:
        picked = st.multiselect("Values", df[col].dropna().unique().tolist())
        if picked:
            view = df[df[col].isin(picked)]

if page == "Dashboard":
    style.hero("Dashboard", "A quick look at your data.")
else:
    st.title(page)
VIEWS = [explore, explore, clean, charts, charts, clean, export]
try:
    VIEWS[PAGES.index(page)].show(page, df, view)
except Exception as e:
    st.error(f"That choice didn't work with these columns: {e}")

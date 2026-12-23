# AI-assisted code
import pandas as pd
import plotly.express as px
import streamlit as st
from modules import loader, report


def show(page, df, view):
    nums, cats = loader.numeric(df), loader.categorical(df)

    def save(new):
        st.session_state.df = new
        st.rerun()

    if page == "Export & Download":
        st.write("Downloads use the current cleaned data (without sidebar filters).")
        st.download_button("Cleaned data (CSV)", df.to_csv(index=False), "cleaned.csv")
        if st.button("Prepare Excel and reports"):
            txt = report.text(df)
            st.download_button("Cleaned data (Excel)", report.excel(df), "cleaned.xlsx")
            st.download_button("Analysis report (TXT)", txt, "report.txt")
            st.download_button("Analysis report (PDF)", report.pdf(txt), "report.pdf")

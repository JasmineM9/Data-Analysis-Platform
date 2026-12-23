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

    if page == "Dashboard":
        a, b, c, d = st.columns(4)
        a.metric("Rows", len(view))
        b.metric("Columns", view.shape[1])
        c.metric("Missing values", int(view.isna().sum().sum()))
        d.metric("Duplicate rows", int(view.duplicated().sum()))
        left, right = st.columns(2)
        with left:
            st.subheader("Column types")
            st.plotly_chart(px.pie(names=["Numerical", "Categorical", "Date"],
                values=[len(nums), len(cats), view.shape[1] - len(nums) - len(cats)], hole=0.6))
        with right:
            st.subheader("Most missing values (%)")
            missing = (view.isna().mean() * 100).nlargest(8).sort_values()
            st.plotly_chart(px.bar(x=missing.values, y=missing.index, orientation="h",
                labels={"x": "% missing", "y": ""}))
        st.subheader("Data quality report")
        st.dataframe(report.quality(view))

    elif page == "Data Explorer":
        st.write("Dimensions:", view.shape)
        st.dataframe(view.dtypes.astype(str).rename("data type"))
        st.write("**Numerical columns:**", ", ".join(nums) or "none")
        st.write("**Categorical columns:**", ", ".join(cats) or "none")
        st.subheader("First rows")
        st.dataframe(view.head(10))
        st.subheader("Last rows")
        st.dataframe(view.tail(10))
        st.subheader("Descriptive statistics")
        st.dataframe(view.describe(include="all").astype(str))


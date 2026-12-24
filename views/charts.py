# AI-assisted code
import pandas as pd
import plotly.express as px
import streamlit as st
from modules import loader, viz


def show(page, df, view):
    nums, cats = loader.numeric(df), loader.categorical(df)

    def save(new):
        st.session_state.df = new
        st.rerun()

    if page == "Exploratory Data Analysis":
        if nums:
            st.subheader("Statistics")
            stats = view[nums].agg(["mean", "median", "std", "min", "max"]).T
            modes = view[nums].mode()
            if not modes.empty:
                stats["mode"] = modes.iloc[0]
            st.dataframe(stats)
        st.subheader("Frequency distribution")
        c = st.selectbox("Column", view.columns)
        s = view[c].dropna()
        if st.checkbox("Split multiple answers separated by ;"):
            s = s.astype(str).str.split(";").explode().str.strip()
        freq = s.value_counts().rename("count").to_frame()
        freq["percent"] = (freq["count"] / len(view) * 100).round(1)
        st.dataframe(freq)
        st.subheader("Group by and aggregate")
        g = st.multiselect("Group by", view.columns)
        if g and nums:
            v = st.selectbox("Value", [n for n in nums if n not in g])
            f = st.multiselect("Functions", ["count", "mean", "median", "sum", "min", "max"], ["mean"])
            if v and f:
                st.dataframe(view.groupby(g)[v].agg(f))
        if len(nums) > 1:
            st.subheader("Correlation")
            st.dataframe(view[nums].corr())
        st.subheader("Relationship between two columns")
        a = st.selectbox("First", view.columns, key="ra")
        b = st.selectbox("Second", view.columns, index=min(1, view.shape[1] - 1), key="rb")
        if a != b:
            if a in nums and b in nums:
                st.write("Correlation:", round(view[a].corr(view[b]), 3))
                st.plotly_chart(viz.make(view, "Scatter Plot", a, b))
            elif a in nums or b in nums:
                n, k = (a, b) if a in nums else (b, a)
                st.dataframe(view.groupby(k)[n].agg(["count", "mean", "median"]))
            else:
                st.dataframe(pd.crosstab(view[a], view[b]))

    elif page == "Visualization":
        kind = st.selectbox("Chart type", viz.TYPES)
        x = y = color = None
        cols = list(view.columns)
        if kind != "Correlation Heatmap":
            if kind == "Box Plot":
                y = st.selectbox("Numeric column", nums)
                x = st.selectbox("Group by (optional)", [None] + cats)
            else:
                x = st.selectbox("X column", cols)
            if kind in ("Scatter Plot", "Line Chart"):
                y = st.selectbox("Y column", nums)
            if kind in ("Bar Chart", "Pie Chart"):
                y = st.selectbox("Average of (empty = count)", [None] + [n for n in nums if n != x])
            if kind not in ("Bar Chart", "Pie Chart"):
                color = st.selectbox("Color by (optional)", [None] + cats)
        fig = viz.make(view, kind, x, y, color)
        st.plotly_chart(fig)
        st.caption("For a PNG image, use the camera icon on the chart.")
        st.download_button("Download chart (HTML)", fig.to_html(), "chart.html")


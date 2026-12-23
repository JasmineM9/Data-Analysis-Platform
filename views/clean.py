import pandas as pd
import plotly.express as px
import streamlit as st
from modules import loader, cleaning, preprocessing


def show(page, df, view):
    nums, cats = loader.numeric(df), loader.categorical(df)

    def save(new):
        st.session_state.df = new
        st.rerun()

    if page == "Data Cleaning":
        st.dataframe(df.isna().sum().rename("missing values"))
        st.subheader("Missing values")
        cols = st.multiselect("Columns", df.columns)
        how = st.selectbox("Strategy", ["Drop rows", "Drop columns", "Mean", "Median",
                                        "Mode", "Forward fill", "Custom value"])
        value = st.text_input("Custom value")
        if st.button("Handle missing values") and cols:
            save(cleaning.handle_missing(df, cols, how, value))
        st.subheader("Duplicates")
        st.write(int(df.duplicated().sum()), "duplicate rows")
        if st.button("Remove duplicates"):
            save(df.drop_duplicates())
        st.subheader("Messy text and near-duplicates")
        if st.button("Standardize text (spaces, case, Unknown)"):
            save(cleaning.standardize_text(df))
        id_col = st.selectbox("ID column to ignore", df.columns)
        near = cleaning.near_duplicates(df, id_col)
        st.write(int(near.sum()), "rows match another row apart from the ID")
        if st.button("Remove near-duplicates"):
            save(df[~near])
        if nums:
            st.subheader("Invalid values")
            n = st.selectbox("Column to check", nums)
            low = st.number_input("Lowest allowed", value=0.0)
            high = st.number_input("Highest allowed", value=100.0)
            if st.button("Set invalid values to missing"):
                save(cleaning.set_invalid(df, n, low, high))
        st.subheader("Convert data type")
        c = st.selectbox("Column to convert", df.columns)
        kind = st.selectbox("New type", ["number", "text", "date", "category"])
        if st.button("Convert"):
            save(cleaning.convert(df, c, kind))
        if nums:
            st.subheader("Outliers (IQR)")
            c = st.selectbox("Numeric column", nums)
            mask, low, high = cleaning.outliers(df[c])
            st.write(f"{mask.sum()} outliers outside {low:.2f} to {high:.2f}")
            st.dataframe(df[mask].head(100))
            if st.button("Remove outliers"):
                save(df[~mask])
            if st.button("Cap outliers to the limits"):
                save(df.assign(**{c: df[c].clip(low, high)}))

    elif page == "Data Preprocessing":
        st.caption("Handle missing values first (same tools as Data Cleaning).")
        method = st.selectbox("Method", ["Missing data handling", "Label Encoding",
                              "One-Hot Encoding", "StandardScaler", "MinMaxScaler"])
        options = nums if "Scaler" in method else (list(df.columns) if method.startswith("Missing") else cats)
        cols = st.multiselect("Columns", options)
        how = st.selectbox("Fill strategy", ["Median", "Mean", "Mode", "Drop rows"]) if method.startswith("Missing") else None
        if st.button("Apply") and cols:
            if how:
                save(cleaning.handle_missing(df, cols, how))
            elif method == "One-Hot Encoding" and df[cols].nunique().sum() > 200:
                st.warning("Too many unique values for One-Hot. Choose other columns.")
            else:
                save(preprocessing.apply(df, method, cols))
        st.dataframe(df.head(20))


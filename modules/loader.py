import pandas as pd
import streamlit as st

def detect_types(df):
    """Turn text columns that really hold numbers or dates into proper types."""
    df = df.copy()
    for c in df.select_dtypes(exclude=["number", "datetime", "bool"]):
        filled = df[c].notna().sum()
        if not filled:
            continue
        num = pd.to_numeric(df[c], errors="coerce")
        if num.notna().sum() >= 0.95 * filled:
            df[c] = num
        elif "date" in str(c).lower():
            dates = pd.to_datetime(df[c], errors="coerce", format="mixed")
            if dates.notna().sum() >= 0.95 * filled:
                df[c] = dates
    return df

def load(file):
    if file.name.lower().endswith(".csv"):
        try:
            return pd.read_csv(file, low_memory=False)
        except UnicodeDecodeError:
            file.seek(0)
            return pd.read_csv(file, encoding="latin-1", low_memory=False)
    book = pd.ExcelFile(file)
    sheet = st.sidebar.selectbox("Excel sheet", book.sheet_names)
    return book.parse(sheet)

def numeric(df):
    return df.select_dtypes(include="number").columns.tolist()

def categorical(df):
    return df.select_dtypes(exclude=["number", "datetime"]).columns.tolist()

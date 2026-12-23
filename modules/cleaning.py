import pandas as pd

def handle_missing(df, cols, how, value=""):
    df = df.copy()
    if how == "Drop rows":
        return df.dropna(subset=cols)
    if how == "Drop columns":
        return df.drop(columns=cols)
    for c in cols:
        s = df[c]
        if how in ("Mean", "Median"):
            if pd.api.types.is_numeric_dtype(s):
                df[c] = s.fillna(s.mean() if how == "Mean" else s.median())
        elif how == "Mode":
            if s.notna().any():
                df[c] = s.fillna(s.mode().iloc[0])
        elif how == "Forward fill":
            df[c] = s.ffill()
        else:
            v = pd.to_numeric(value) if pd.api.types.is_numeric_dtype(s) else value
            df[c] = s.fillna(v)
    return df

def convert(df, col, kind):
    df = df.copy()
    if kind == "number":
        df[col] = pd.to_numeric(df[col], errors="coerce")
    elif kind == "date":
        df[col] = pd.to_datetime(df[col], errors="coerce", format="mixed")
    elif kind == "text":
        df[col] = df[col].astype("string").astype(object).where(df[col].notna())
    else:
        df[col] = df[col].astype("category")
    return df

def outliers(s):
    """IQR method: anything far outside the middle 50% of values."""
    q1, q3 = s.quantile([0.25, 0.75])
    low, high = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
    return (s < low) | (s > high), low, high

def standardize_text(df):
    """Trim spaces, unify letter case, turn Unknown/N/A into missing values."""
    df = df.copy()
    for c in df.select_dtypes(exclude=["number", "datetime", "bool", "category"]):
        s = df[c].map(lambda v: v.strip() if isinstance(v, str) else v)
        s = s.mask(s.astype(str).str.lower().isin(["", "unknown", "n/a", "not specified"]))
        low = s.dropna().astype(str).str.lower()
        common = s.dropna().groupby(low).agg(lambda g: g.value_counts().index[0])
        df[c] = low.map(common).reindex(df.index)
    return df

def near_duplicates(df, id_col):
    """Rows that match in every column except the ID."""
    cols = [c for c in df.columns if c != id_col]
    filled = df[cols].notna().sum(axis=1) >= len(cols) / 2  # skip nearly empty rows
    return df.duplicated(subset=cols) & filled

def set_invalid(df, col, low, high):
    """Values outside the allowed range become missing."""
    df = df.copy()
    s = pd.to_numeric(df[col], errors="coerce")
    df[col] = s.where(s.between(low, high))
    return df

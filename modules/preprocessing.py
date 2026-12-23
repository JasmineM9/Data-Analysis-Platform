import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler, MinMaxScaler

def apply(df, method, cols):
    df = df.copy()
    if method == "Label Encoding":
        for c in cols:
            mask = df[c].notna()
            codes = LabelEncoder().fit_transform(df.loc[mask, c].astype(str))
            df[c] = pd.Series(codes, index=df.index[mask])
    elif method == "One-Hot Encoding":
        df = pd.get_dummies(df, columns=cols, dtype=int)
    else:
        scaler = StandardScaler() if method == "StandardScaler" else MinMaxScaler()
        df[cols] = scaler.fit_transform(df[cols])
    return df

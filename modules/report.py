import io
import pandas as pd
from fpdf import FPDF

def quality(df):
    return pd.DataFrame({
        "type": df.dtypes.astype(str),
        "missing": df.isna().sum(),
        "missing %": (df.isna().mean() * 100).round(1),
        "unique": df.nunique(),
    })

def text(df):
    parts = [f"Rows: {len(df)}  Columns: {df.shape[1]}",
             f"Duplicate rows: {df.duplicated().sum()}",
             "\nDATA QUALITY\n" + quality(df).to_string()]
    if not df.empty:
        parts.append("\nSTATISTICS\n" + df.describe(include="all").T.to_string())
    corr = df.corr(numeric_only=True)
    if not corr.empty:
        parts.append("\nCORRELATION\n" + corr.round(2).to_string())
    return "\n".join(parts)

def pdf(report):
    doc = FPDF()
    doc.add_page()
    doc.set_font("Courier", size=7)
    for line in report.split("\n"):
        safe = line.encode("latin-1", "replace").decode("latin-1")
        doc.multi_cell(0, 4, safe or " ", new_x="LMARGIN", new_y="NEXT")
    return bytes(doc.output())

def excel(df):
    buf = io.BytesIO()
    df.to_excel(buf, index=False)
    return buf.getvalue()

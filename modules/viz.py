import plotly.express as px

TYPES = ["Histogram", "Bar Chart", "Pie Chart", "Box Plot", "Scatter Plot",
         "Line Chart", "Correlation Heatmap"]

def make(df, kind, x=None, y=None, color=None):
    if kind == "Correlation Heatmap":
        return px.imshow(df.corr(numeric_only=True), text_auto=".2f",
                         color_continuous_scale=["#8B7A27", "#FFFBF7", "#BA2A53"], zmin=-1, zmax=1)
    if kind == "Histogram":
        return px.histogram(df, x=x, color=color)
    if kind in ("Bar Chart", "Pie Chart"):
        if y:
            data = df.groupby(x)[y].mean().nlargest(15).reset_index()
            value = y
        else:
            data = df[x].value_counts().head(15).reset_index()
            value = "count"
        if kind == "Pie Chart":
            return px.pie(data, names=x, values=value)
        return px.bar(data, x=x, y=value)
    if kind == "Box Plot":
        return px.box(df, y=y, x=x, color=color)
    if kind == "Scatter Plot":
        return px.scatter(df, x=x, y=y, color=color)
    return px.line(df.sort_values(x), x=x, y=y, color=color)

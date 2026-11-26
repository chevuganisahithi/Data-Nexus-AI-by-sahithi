from __future__ import annotations
import pandas as pd

def build_charts(df: pd.DataFrame, profile: list[dict]) -> list[dict]:
    charts = []
    for item in profile:
        col = item["name"]
        if item["type"] == "numeric":
            counts = df[col].dropna()
            charts.append({"title": f"Distribution: {col}", "data": [
                {"name": "Min", "value": float(counts.min())},
                {"name": "Average", "value": float(counts.mean())},
                {"name": "Max", "value": float(counts.max())}
            ]})
            break
    categorical = [p["name"] for p in profile if p["type"] == "category"]
    if categorical:
        col = categorical[0]
        values = df[col].dropna().astype(str).value_counts().head(8)
        charts.append({"title": f"Top values: {col}", "data": [
            {"name": str(k), "value": int(v)} for k, v in values.items()
        ]})
    return charts

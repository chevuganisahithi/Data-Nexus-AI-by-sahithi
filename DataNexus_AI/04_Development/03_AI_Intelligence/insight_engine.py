from __future__ import annotations
import pandas as pd

def generate_insights(df: pd.DataFrame, quality: dict, domain: str) -> list[str]:
    insights = []
    if quality["missing_cells"]:
        worst = max(quality["missing_by_column"], key=quality["missing_by_column"].get)
        insights.append(f"{quality['missing_cells']} cells are missing. '{worst}' has the most missing values ({quality['missing_by_column'][worst]}).")
    else:
        insights.append("No missing cells were detected in the uploaded dataset.")
    if quality["duplicate_rows"]:
        insights.append(f"{quality['duplicate_rows']} duplicate rows were found; a de-duplicated copy is available for export.")
    numeric = df.select_dtypes(include="number")
    if not numeric.empty:
        col = numeric.mean(numeric_only=True).idxmax()
        insights.append(f"'{col}' has the highest average among the numeric columns.")
    if domain != "General":
        insights.append(f"The column names suggest a {domain} dataset. Review the detected domain before relying on business conclusions.")
    return insights[:5]

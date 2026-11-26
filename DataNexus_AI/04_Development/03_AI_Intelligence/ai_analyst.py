from __future__ import annotations
import re
import pandas as pd

def answer_question(df: pd.DataFrame, question: str) -> str:
    q = question.lower().strip()
    if not q:
        return "Please enter a question."
    if any(word in q for word in ["how many rows", "number of rows", "row count", "records"]):
        return f"The dataset contains {len(df):,} rows."
    if any(word in q for word in ["how many columns", "number of columns", "column count"]):
        return f"The dataset contains {len(df.columns)} columns: {', '.join(map(str, df.columns))}."
    if "missing" in q or "null" in q:
        total = int(df.isna().sum().sum())
        return f"There are {total:,} missing cells in the dataset."
    if "duplicate" in q:
        return f"There are {int(df.duplicated().sum()):,} duplicate rows."
    for col in df.columns:
        if str(col).lower() in q:
            series = df[col]
            if pd.api.types.is_numeric_dtype(series):
                if "average" in q or "mean" in q:
                    return f"The average of {col} is {series.mean():,.2f}."
                if "maximum" in q or "highest" in q or "max" in q:
                    return f"The maximum of {col} is {series.max():,.2f}."
                if "minimum" in q or "lowest" in q or "min" in q:
                    return f"The minimum of {col} is {series.min():,.2f}."
                if "total" in q or "sum" in q:
                    return f"The total of {col} is {series.sum():,.2f}."
                return f"'{col}' is numeric. Average: {series.mean():,.2f}; minimum: {series.min():,.2f}; maximum: {series.max():,.2f}."
            top = series.dropna().astype(str).value_counts().head(1)
            return f"'{col}' contains {series.nunique(dropna=True)} unique values." + (f" Most common: {top.index[0]} ({top.iloc[0]} rows)." if not top.empty else "")
    return "I can answer questions about row count, column count, missing values, duplicates, and a named column's average, total, minimum, maximum or most common value."

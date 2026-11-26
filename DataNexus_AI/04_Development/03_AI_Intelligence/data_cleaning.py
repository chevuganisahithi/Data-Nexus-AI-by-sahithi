from __future__ import annotations
import pandas as pd
import numpy as np

def clean_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    cleaned = df.copy()
    duplicate_rows = int(cleaned.duplicated().sum())
    completeness = 100.0 if cleaned.size == 0 else round(100 * (1 - cleaned.isna().sum().sum() / cleaned.size), 2)
    missing = {str(c): int(n) for c, n in cleaned.isna().sum().items() if n > 0}
    outliers = {}
    for col in cleaned.select_dtypes(include=[np.number]).columns:
        values = cleaned[col].dropna()
        if len(values) < 4:
            continue
        q1, q3 = values.quantile(.25), values.quantile(.75)
        iqr = q3 - q1
        count = int(((values < q1 - 1.5 * iqr) | (values > q3 + 1.5 * iqr)).sum())
        if count:
            outliers[str(col)] = count
    cleaned = cleaned.drop_duplicates()
    quality = {"missing_by_column": missing, "missing_cells": int(sum(missing.values())),
               "duplicate_rows": duplicate_rows, "completeness": completeness,
               "outliers_by_column": outliers}
    return cleaned, quality

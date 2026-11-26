from __future__ import annotations
import re
import pandas as pd

DOMAIN_KEYWORDS = {
    "Retail": ["invoice", "stockcode", "quantity", "unitprice", "customerid", "country", "product", "order", "sku"],
    "HR": ["employee", "attrition", "department", "jobrole", "income", "satisf", "salary", "yearsat", "overtime"],
    "Finance": ["transaction", "amount", "balance", "account", "debit", "credit", "txn"],
}

def _normal(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", str(name).lower())

def detect_domain(columns: list[str]) -> tuple[str, str]:
    scores = {domain: sum(any(word in _normal(c) for word in words) for c in columns)
              for domain, words in DOMAIN_KEYWORDS.items()}
    ordered = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    if ordered[0][1] < 2:
        return "General", "No strong domain signals in column names; general analysis was applied."
    if ordered[0][1] == ordered[1][1]:
        return "General", f"Column names fit both {ordered[0][0]} and {ordered[1][0]}; general analysis was applied."
    return ordered[0][0], f"{ordered[0][1]} column-name signals matched {ordered[0][0]} terminology."

def profile_dataset(df: pd.DataFrame) -> list[dict]:
    result = []
    for name in df.columns:
        s = df[name]
        non_null = s.dropna()
        if non_null.empty:
            kind = "empty"
        elif pd.api.types.is_bool_dtype(s):
            kind = "boolean"
        elif pd.api.types.is_datetime64_any_dtype(s):
            kind = "date"
        elif pd.api.types.is_numeric_dtype(s):
            kind = "numeric"
        elif non_null.astype(str).str.lower().isin(["yes","no","y","n","true","false"]).all() and non_null.nunique() <= 2:
            kind = "boolean"
        elif non_null.nunique() <= min(25, max(2, int(len(df) * .05))):
            kind = "category"
        else:
            kind = "text"
        result.append({"name": str(name), "type": kind, "missing": int(s.isna().sum()),
                       "unique_values": int(s.nunique(dropna=True))})
    return result

def analyze_intelligence(df: pd.DataFrame) -> dict:
    domain, note = detect_domain([str(c) for c in df.columns])
    return {"domain": domain, "domain_note": note, "profile": profile_dataset(df)}

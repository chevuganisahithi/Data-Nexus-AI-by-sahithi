from __future__ import annotations
import io, uuid
from pathlib import Path
import pandas as pd
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dataset_intelligence import analyze_intelligence
from data_cleaning import clean_dataset
from chart_engine import build_charts
from insight_engine import generate_insights
from ai_analyst import answer_question
from report_generator import build_html_report

app = FastAPI(title="DataNexus AI API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
DATASETS: dict[str, pd.DataFrame] = {}
MAX_BYTES = 25 * 1024 * 1024

def read_table(filename: str, content: bytes) -> pd.DataFrame:
    suffix = Path(filename).suffix.lower()
    try:
        if suffix == ".csv":
            return pd.read_csv(io.BytesIO(content))
        if suffix in {".xlsx", ".xls"}:
            return pd.read_excel(io.BytesIO(content))
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Could not read spreadsheet: {exc}") from exc
    raise HTTPException(status_code=400, detail="Unsupported file type. Upload CSV, XLSX or XLS.")

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "DataNexus AI"}

@app.post("/api/analyze")
async def analyze(file: UploadFile = File(...)):
    content = await file.read()
    if len(content) > MAX_BYTES:
        raise HTTPException(status_code=413, detail="File is larger than 25 MB.")
    df = read_table(file.filename or "dataset.csv", content)
    if df.empty or len(df.columns) == 0:
        raise HTTPException(status_code=400, detail="The uploaded file contains no data.")
    if len(df) > 100_000:
        raise HTTPException(status_code=400, detail="This starter version supports up to 100,000 rows.")
    df.columns = [str(c) for c in df.columns]
    dataset_id = str(uuid.uuid4())
    DATASETS[dataset_id] = df
    cleaned, quality = clean_dataset(df)
    intelligence = analyze_intelligence(df)
    insights = generate_insights(df, quality, intelligence["domain"])
    summary = {
        "dataset_id": dataset_id, "file_name": file.filename or "dataset",
        "rows": int(len(df)), "columns": int(len(df.columns)),
        "domain": intelligence["domain"], "domain_note": intelligence["domain_note"],
        "profile": intelligence["profile"], "quality": quality,
        "insights": insights, "charts": build_charts(df, intelligence["profile"]),
        "cleaned_rows": int(len(cleaned))
    }
    return summary

class AskRequest(BaseModel):
    question: str
    dataset_id: str

@app.post("/api/ask")
def ask(request: AskRequest):
    df = DATASETS.get(request.dataset_id)
    if df is None:
        raise HTTPException(status_code=404, detail="Dataset session not found. Please upload the file again.")
    return {"answer": answer_question(df, request.question)}

@app.get("/api/report/{dataset_id}")
def report(dataset_id: str):
    df = DATASETS.get(dataset_id)
    if df is None:
        raise HTTPException(status_code=404, detail="Dataset session not found.")
    cleaned, quality = clean_dataset(df)
    intelligence = analyze_intelligence(df)
    summary = {"file_name":"Dataset","rows":len(df),"columns":len(df.columns),
               **intelligence,"quality":quality,
               "insights":generate_insights(df,quality,intelligence["domain"])}
    return {"html": build_html_report(summary), "cleaned_csv": cleaned.to_csv(index=False)}

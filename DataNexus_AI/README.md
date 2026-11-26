# DataNexus AI

A full-stack version of the uploaded DataNexus AI prototype.

## Features
- Upload CSV, XLSX and XLS files (up to 25 MB)
- Dataset profile, missing values, duplicate rows and numeric outlier checks
- Automatic domain hints (Retail, HR, Finance or General)
- KPI cards, chart-ready summaries and automatic insights
- Ask simple natural-language questions about the uploaded dataset
- Download cleaned CSV, summary JSON and HTML report

## Project structure
- `frontend/` — React + TypeScript + Vite interface
- `04_Development/03_AI_Intelligence/` — FastAPI + pandas analysis backend
- `04_Development/tests/` — backend tests
- `01_Project_Documentation/` — project notes
- `02_Research/` — design and methodology notes
- `03_Datasets/` — data folders (put your own datasets here)
- `05_Reports/` — generated reports and exports

## Requirements
- Python 3.10+
- Node.js 18+

## Run the backend
```bash
cd 04_Development/03_AI_Intelligence
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn api:app --reload --host 127.0.0.1 --port 8000
```

## Run the frontend (new terminal)
```bash
cd frontend
npm install
npm run dev
```
Open the local URL printed by Vite (usually http://localhost:5173).

The frontend expects the API at `http://127.0.0.1:8000`. You can change it with
`VITE_API_URL` in a `frontend/.env` file.

## Important
This is an educational starter implementation. The analyst uses deterministic
column/statistical matching, not a hosted large language model. Do not upload
sensitive or confidential business data to an unsecured development server.

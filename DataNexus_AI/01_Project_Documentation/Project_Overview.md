# DataNexus AI — Project Overview

## Problem
Many users can collect data in spreadsheets but find it difficult to inspect data
quality, understand columns, identify patterns and create a first analysis.

## Proposed solution
DataNexus AI accepts a spreadsheet and creates a dataset profile, quality report,
summary metrics, chart suggestions and plain-language observations.

## Main workflow
1. User uploads a CSV or Excel file.
2. The API reads the first worksheet and validates that it contains tabular data.
3. The intelligence modules profile columns and calculate quality metrics.
4. The frontend displays KPIs, insights and chart-ready summaries.
5. The user can download cleaned data and a report.

## Technology
- Frontend: React, TypeScript, Vite, Recharts
- Backend: Python, FastAPI, pandas, NumPy
- Tests: pytest

## Scope and limitations
The current implementation is a local development prototype. It does not include
authentication, cloud storage, database persistence, or a production LLM connection.
The analyst answers common descriptive questions using the uploaded dataset.

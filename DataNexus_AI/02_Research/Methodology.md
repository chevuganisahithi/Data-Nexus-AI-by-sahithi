# Research and Analysis Methodology

## Data profiling
Each column is classified as numeric, date, boolean, category, text or empty.
The classification is heuristic and should be reviewed for unusual datasets.

## Data quality
- Missing values: null or empty cells
- Duplicate rows: repeated complete records
- Numeric outliers: values outside Q1 - 1.5×IQR and Q3 + 1.5×IQR

## Domain detection
Column names are compared with keyword groups for Retail, HR and Finance.
If the evidence is weak or tied, the dataset is labelled General.

## Insight generation
Insights are descriptive observations based on the values in the uploaded file.
They are not causal conclusions or professional financial/business advice.

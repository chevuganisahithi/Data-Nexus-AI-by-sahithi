import pandas as pd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03_AI_Intelligence"))
from data_cleaning import clean_dataset
from dataset_intelligence import detect_domain, profile_dataset
from ai_analyst import answer_question

def test_cleaning_counts_duplicates_and_missing():
    df = pd.DataFrame({"age":[20, None, 20], "team":["A","B","A"]})
    cleaned, quality = clean_dataset(df)
    assert quality["duplicate_rows"] == 1
    assert quality["missing_cells"] == 1
    assert len(cleaned) == 2

def test_domain_detection():
    domain, _ = detect_domain(["EmployeeID", "Department", "MonthlyIncome"])
    assert domain == "HR"

def test_profile_columns():
    result = profile_dataset(pd.DataFrame({"amount":[10,20,30], "team":["A","B","A"]}))
    assert result[0]["type"] == "numeric"
    assert result[1]["unique_values"] == 2

def test_analyst_average():
    df = pd.DataFrame({"Sales":[10,20,30]})
    assert "20.00" in answer_question(df, "What is the average Sales?")

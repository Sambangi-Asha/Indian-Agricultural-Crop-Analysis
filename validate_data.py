import pandas as pd
import numpy as np
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "dataset" / "skillwallet_crop_cleaned.xlsx"
df = pd.read_excel(DATA_PATH)

print("========== DATA QUALITY REPORT ==========")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Duplicate rows:", int(df.duplicated().sum()))
print("\nMissing values by column:")
print(df.isna().sum().to_string())

if "Production" in df.columns:
    suspicious = np.isclose(
        pd.to_numeric(df["Production"], errors="coerce"),
        958283.529897, rtol=0, atol=0.00001
    )
    print("\nFlagged repeated-value records:", int(suspicious.sum()))

if {"Production", "Area", "Yield"}.issubset(df.columns):
    production = pd.to_numeric(df["Production"], errors="coerce")
    area = pd.to_numeric(df["Area"], errors="coerce").replace(0, np.nan)
    yield_value = pd.to_numeric(df["Yield"], errors="coerce")
    calculated = (production / area).round(2)
    matches = np.isclose(calculated, yield_value, equal_nan=True)
    print("Yield formula matches:", int(matches.sum()), "/", len(df))
    print("Yield formula match percentage:", round(matches.mean() * 100, 2), "%")

if "Production_Units" in df.columns:
    print("\nRecords by production unit:")
    print(df["Production_Units"].value_counts(dropna=False).to_string())

print("\nNote: repeated-value rows are flagged for review, not proven errors.")

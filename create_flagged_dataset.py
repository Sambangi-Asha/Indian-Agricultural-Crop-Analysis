import pandas as pd
import numpy as np
from pathlib import Path

root = Path(__file__).resolve().parent
source = root / "dataset" / "skillwallet_crop_cleaned.xlsx"
output = root / "outputs" / "skillwallet_crop_flagged.xlsx"

df = pd.read_excel(source)
df["Suspicious_Record"] = np.isclose(
    pd.to_numeric(df["Production"], errors="coerce"),
    958283.529897, rtol=0, atol=0.00001
)
output.parent.mkdir(parents=True, exist_ok=True)
df.to_excel(output, index=False)

print("Flagged dataset created:", output)
print("Total records:", len(df))
print("Flagged records:", int(df["Suspicious_Record"].sum()))
print("All source rows preserved.")

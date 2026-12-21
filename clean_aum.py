
import pandas as pd
from pathlib import Path

input_file = "data/raw/03_aum_by_fund_house.csv"
output_file = "data/processed/clean_aum.csv"

# Load dataset
df = pd.read_csv(input_file)

original_rows = len(df)

# Convert data types
df["date"] = pd.to_datetime(df["date"], errors="coerce")

numeric_columns = [
    "aum_lakh_crore",
    "aum_crore",
    "num_schemes"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove records with missing essential values
df = df.dropna(
    subset=["date", "fund_house", "aum_lakh_crore",
            "aum_crore", "num_schemes"]
)

# Validate AUM and scheme counts
df = df[
    (df["aum_lakh_crore"] >= 0) &
    (df["aum_crore"] >= 0) &
    (df["num_schemes"] >= 0)
]

# Remove duplicate fund house records for the same date
df = df.drop_duplicates(
    subset=["date", "fund_house"],
    keep="first"
)

# Sort records
df = df.sort_values(["date", "fund_house"])

# Save cleaned dataset
Path("data/processed").mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("AUM CLEANING COMPLETED")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Rows removed:", original_rows - len(df))
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate date-fund house records:",
      df.duplicated(subset=["date", "fund_house"]).sum())
print("\nDate type:", df["date"].dtype)
print("\nSaved:", output_file)

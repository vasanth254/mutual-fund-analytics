
import pandas as pd
from pathlib import Path

# File paths
input_file = "data/raw/01_fund_master.csv"
output_file = "data/processed/clean_fund_master.csv"

# Load dataset
df = pd.read_csv(input_file)

original_rows = len(df)

# Convert data types
df["amfi_code"] = pd.to_numeric(df["amfi_code"], errors="coerce")
df["launch_date"] = pd.to_datetime(df["launch_date"], errors="coerce")

numeric_columns = [
    "expense_ratio_pct",
    "exit_load_pct",
    "min_sip_amount",
    "min_lumpsum_amount"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove records missing essential fields
essential_columns = [
    "amfi_code",
    "scheme_name",
    "fund_house",
    "launch_date"
]

df = df.dropna(subset=essential_columns)

# Remove duplicate scheme codes
df = df.drop_duplicates(subset=["amfi_code"], keep="first")

# Validate numeric fields
df = df[
    (df["expense_ratio_pct"] >= 0) &
    (df["exit_load_pct"] >= 0) &
    (df["min_sip_amount"] >= 0) &
    (df["min_lumpsum_amount"] >= 0)
]

# Sort records
df = df.sort_values("amfi_code")

# Save cleaned dataset
Path("data/processed").mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("FUND MASTER CLEANING COMPLETED")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Rows removed:", original_rows - len(df))
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate AMFI codes:", df["amfi_code"].duplicated().sum())
print("\nLaunch date type:", df["launch_date"].dtype)
print("\nSaved:", output_file)

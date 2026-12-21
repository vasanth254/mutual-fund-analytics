
import pandas as pd
from pathlib import Path

input_file = "data/raw/06_industry_folio_count.csv"
output_file = "data/processed/clean_folio_count.csv"

df = pd.read_csv(input_file)
original_rows = len(df)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Convert folio columns to numeric
folio_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

for column in folio_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove records with missing values
df = df.dropna(subset=["month"] + folio_columns)

# Folio counts cannot be negative
for column in folio_columns:
    df = df[df[column] >= 0]

# Remove duplicate months
df = df.drop_duplicates(subset=["month"], keep="first")

# Sort chronologically
df = df.sort_values("month")

# Save cleaned data
Path("data/processed").mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("INDUSTRY FOLIO CLEANING COMPLETED")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Rows removed:", original_rows - len(df))
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate months:", df["month"].duplicated().sum())
print("\nMonth data type:", df["month"].dtype)
print("\nSaved:", output_file)

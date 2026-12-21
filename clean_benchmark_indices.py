
import pandas as pd
from pathlib import Path

input_file = "data/raw/10_benchmark_indices.csv"
output_file = "data/processed/clean_benchmark_indices.csv"

# Load dataset
df = pd.read_csv(input_file)
original_rows = len(df)

# Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Convert closing value
df["close_value"] = pd.to_numeric(
    df["close_value"], errors="coerce"
)

# Standardise index names
df["index_name"] = df["index_name"].astype("string").str.strip()

# Remove invalid records
df = df.dropna(
    subset=["date", "index_name", "close_value"]
)

# Closing values must be positive
df = df[df["close_value"] > 0]

# Remove duplicate date-index combinations
df = df.drop_duplicates(
    subset=["date", "index_name"],
    keep="first"
)

# Sort records
df = df.sort_values(["index_name", "date"])

# Save cleaned dataset
Path("data/processed").mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("BENCHMARK INDICES CLEANING COMPLETED")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Rows removed:", original_rows - len(df))
print("\nMissing values:\n", df.isnull().sum())
print(
    "\nDuplicate date-index records:",
    df.duplicated(subset=["date", "index_name"]).sum()
)
print("\nDate data type:", df["date"].dtype)
print("\nUnique indices:", df["index_name"].nunique())
print("\nSaved:", output_file)

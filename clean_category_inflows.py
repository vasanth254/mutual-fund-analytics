
import pandas as pd
from pathlib import Path

input_file = "data/raw/05_category_inflows.csv"
output_file = "data/processed/clean_category_inflows.csv"

# Load dataset
df = pd.read_csv(input_file)

original_rows = len(df)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Convert net inflow to numeric
df["net_inflow_crore"] = pd.to_numeric(
    df["net_inflow_crore"], errors="coerce"
)

# Standardise category names
df["category"] = df["category"].str.strip()

# Remove records with missing essential fields
df = df.dropna(
    subset=["month", "category", "net_inflow_crore"]
)

# Remove empty category names
df = df[df["category"] != ""]

# Remove duplicate month-category combinations
df = df.drop_duplicates(
    subset=["month", "category"],
    keep="first"
)

# Sort records
df = df.sort_values(["month", "category"])

# Save cleaned dataset
Path("data/processed").mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("CATEGORY INFLOW CLEANING COMPLETED")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Rows removed:", original_rows - len(df))
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate month-category records:",
      df.duplicated(subset=["month", "category"]).sum())
print("\nMonth data type:", df["month"].dtype)
print("\nCategories:", df["category"].nunique())
print("\nSaved:", output_file)

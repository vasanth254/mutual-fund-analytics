
import pandas as pd
from pathlib import Path

input_file = "data/raw/04_monthly_sip_inflows.csv"
output_file = "data/processed/clean_sip_inflows.csv"

# Load dataset
df = pd.read_csv(input_file)

original_rows = len(df)

# Convert month into datetime format
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Convert numeric columns
numeric_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove rows with invalid essential fields
df = df.dropna(subset=["month", "sip_inflow_crore"])

# Validate non-negative SIP metrics
validation_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore"
]

for column in validation_columns:
    df = df[df[column] >= 0]

# Remove duplicate months
df = df.drop_duplicates(subset=["month"], keep="first")

# Sort by month
df = df.sort_values("month")

# Save cleaned dataset
Path("data/processed").mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("SIP INFLOW CLEANING COMPLETED")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Rows removed:", original_rows - len(df))
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate months:", df["month"].duplicated().sum())
print("\nMonth data type:", df["month"].dtype)
print("\nSaved:", output_file)

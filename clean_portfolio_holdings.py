
import pandas as pd
from pathlib import Path

input_file = "data/raw/09_portfolio_holdings.csv"
output_file = "data/processed/clean_portfolio_holdings.csv"

df = pd.read_csv(input_file)
original_rows = len(df)

# Convert data types
df["amfi_code"] = pd.to_numeric(df["amfi_code"], errors="coerce")
df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"], errors="coerce"
)

numeric_columns = [
    "weight_pct",
    "market_value_cr",
    "current_price_inr"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Clean text fields
for column in ["stock_symbol", "stock_name", "sector"]:
    df[column] = df[column].astype("string").str.strip()

# Remove missing essential values
df = df.dropna(subset=[
    "amfi_code", "stock_symbol", "stock_name",
    "sector", "portfolio_date", "weight_pct",
    "market_value_cr", "current_price_inr"
])

# Validate numeric values
df = df[
    (df["weight_pct"] >= 0) &
    (df["weight_pct"] <= 100) &
    (df["market_value_cr"] >= 0) &
    (df["current_price_inr"] > 0)
]

# Remove duplicate holdings
df = df.drop_duplicates(
    subset=["amfi_code", "stock_symbol", "portfolio_date"],
    keep="first"
)

# Sort records
df = df.sort_values(
    ["amfi_code", "portfolio_date", "stock_symbol"]
)

# Save cleaned data
Path("data/processed").mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("PORTFOLIO HOLDINGS CLEANING COMPLETED")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Rows removed:", original_rows - len(df))
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate holdings:", df.duplicated(
    subset=["amfi_code", "stock_symbol", "portfolio_date"]
).sum())
print("\nPortfolio date type:", df["portfolio_date"].dtype)
print("\nSaved:", output_file)

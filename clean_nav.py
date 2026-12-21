
import pandas as pd
from pathlib import Path

# 1. Define file paths
input_file = Path("data/raw/02_nav_history.csv")
output_file = Path("data/processed/clean_nav.csv")

# 2. Load the original NAV dataset
df = pd.read_csv(input_file)

print("Original row count:", len(df))

# 3. Convert date column into datetime
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 4. Convert NAV to numeric
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# 5. Remove rows with invalid essential values
df = df.dropna(subset=["amfi_code", "date", "nav"])

# 6. Sort by scheme code and date
df = df.sort_values(
    by=["amfi_code", "date"]
).reset_index(drop=True)

# 7. Remove duplicate scheme-date records
df = df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# 8. Forward-fill missing NAV within each scheme
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# 9. Validate NAV must be greater than zero
invalid_nav = df[df["nav"] <= 0]

print("Invalid NAV records:", len(invalid_nav))

df = df[df["nav"] > 0].copy()

# 10. Save cleaned dataset
output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

# 11. Display cleaning summary
print("\nNAV CLEANING COMPLETED")
print("Final row count:", len(df))
print("Missing values:\n", df.isnull().sum())
print("Duplicate scheme-date records:",
      df.duplicated(subset=["amfi_code", "date"]).sum())
print("Date data type:", df["date"].dtype)
print("Saved file:", output_file)

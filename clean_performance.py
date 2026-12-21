
import pandas as pd
from pathlib import Path

# 1. Define file paths
input_file = Path("data/raw/07_scheme_performance.csv")
output_file = Path("data/processed/clean_performance.csv")

# 2. Load dataset
df = pd.read_csv(input_file)

original_count = len(df)

print("Original rows:", original_count)

# 3. Identify numeric columns
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating"
]

# 4. Convert numeric columns
for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

# 5. Check invalid return values
return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct"
]

invalid_returns = df[return_columns].isnull().any(axis=1)

print("Rows with invalid return values:", invalid_returns.sum())

# 6. Check negative Sharpe ratios
df["negative_sharpe_flag"] = df["sharpe_ratio"] < 0

print(
    "Negative Sharpe ratio records:",
    df["negative_sharpe_flag"].sum()
)

# 7. Check expense ratio range
df["expense_ratio_out_of_range_flag"] = (
    (df["expense_ratio_pct"] < 0.1)
    | (df["expense_ratio_pct"] > 2.5)
)

print(
    "Expense ratio outside 0.1%-2.5%:",
    df["expense_ratio_out_of_range_flag"].sum()
)

# 8. Remove records with invalid return values
df = df.loc[~invalid_returns].copy()

# 9. Remove exact duplicate rows
df = df.drop_duplicates()

# 10. Sort by AMFI code
df = df.sort_values(
    by="amfi_code"
).reset_index(drop=True)

# 11. Save cleaned dataset
output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

# 12. Display cleaning summary
print("\nPERFORMANCE CLEANING COMPLETED")
print("Original rows:", original_count)
print("Final rows:", len(df))
print("Rows removed:", original_count - len(df))

print("\nMissing values:")
print(df.isnull().sum())

print("\nSaved file:", output_file)

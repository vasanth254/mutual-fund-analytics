
import pandas as pd
from pathlib import Path

# 1. Define input and output paths
input_file = Path("data/raw/08_investor_transactions.csv")
output_file = Path("data/processed/clean_transactions.csv")

# 2. Load original dataset
df = pd.read_csv(input_file)

original_count = len(df)

print("Original transaction count:", original_count)

# 3. Clean transaction type text
df["transaction_type"] = (
    df["transaction_type"].astype("string").str.strip().str.lower()
)

# Standardise transaction type values
transaction_mapping = {
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "lump sum": "Lumpsum",
    "redemption": "Redemption"
}

df["transaction_type"] = df["transaction_type"].map(
    transaction_mapping
)

# 4. Convert transaction date to datetime
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

# 5. Convert amount to numeric
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"], errors="coerce"
)

# 6. Standardise KYC status
df["kyc_status"] = (
    df["kyc_status"].astype("string").str.strip().str.title()
)

# 7. Check valid transaction types and KYC statuses
valid_transactions = ["SIP", "Lumpsum", "Redemption"]
valid_kyc = ["Verified", "Pending"]

# 8. Identify invalid records
invalid_date = df["transaction_date"].isna()
invalid_amount = (
    df["amount_inr"].isna() | (df["amount_inr"] <= 0)
)
invalid_transaction = ~df["transaction_type"].isin(
    valid_transactions
)
invalid_kyc = ~df["kyc_status"].isin(valid_kyc)

print("\nInvalid dates:", invalid_date.sum())
print("Invalid amounts:", invalid_amount.sum())
print("Invalid transaction types:", invalid_transaction.sum())
print("Invalid KYC statuses:", invalid_kyc.sum())

# 9. Remove invalid records
invalid_records = (
    invalid_date
    | invalid_amount
    | invalid_transaction
    | invalid_kyc
)

df = df.loc[~invalid_records].copy()

# 10. Remove exact duplicate transactions
df = df.drop_duplicates()

# 11. Sort transactions by date
df = df.sort_values(
    by=["transaction_date", "investor_id"]
).reset_index(drop=True)

# 12. Save cleaned dataset
output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

# 13. Display final report
print("\nTRANSACTION CLEANING COMPLETED")
print("Original rows:", original_count)
print("Final rows:", len(df))
print("Rows removed:", original_count - len(df))

print("\nTransaction types:")
print(df["transaction_type"].value_counts())

print("\nKYC statuses:")
print(df["kyc_status"].value_counts())

print("\nMissing values:")
print(df.isnull().sum())

print("\nSaved file:", output_file)

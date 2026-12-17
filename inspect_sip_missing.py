
import pandas as pd

df = pd.read_csv("data/raw/04_monthly_sip_inflows.csv")

missing = df[df["yoy_growth_pct"].isna()]

print("Months with missing YoY growth:")
print(missing[["month", "sip_inflow_crore", "yoy_growth_pct"]])

print("\nTotal missing values:", df["yoy_growth_pct"].isna().sum())

print("\nMonth range:")
print(df["month"].min(), "to", df["month"].max())


import pandas as pd
from sqlalchemy import create_engine, text
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"
SCHEMA_FILE = BASE_DIR / "sql" / "schema.sql"
DB_FILE = BASE_DIR / "bluestock_mf.db"

# SQLite connection
engine = create_engine(f"sqlite:///{DB_FILE}")

# CSV-to-table mapping
datasets = {
    "clean_fund_master.csv": "dim_fund",
    "clean_nav.csv": "fact_nav",
    "clean_transactions.csv": "fact_transactions",
    "clean_performance.csv": "fact_performance",
    "clean_aum.csv": "fact_aum",
    "clean_sip_inflows.csv": "fact_sip_inflows",
    "clean_category_inflows.csv": "fact_category_inflows",
    "clean_folio_count.csv": "fact_folio_count",
    "clean_portfolio_holdings.csv": "fact_portfolio_holdings",
    "clean_benchmark_indices.csv": "fact_benchmark_indices"
}

def main():
    print("Starting Mutual Fund Analytics database creation...")

    # Enable foreign keys and execute schema
    with engine.begin() as connection:
        connection.execute(text("PRAGMA foreign_keys = ON"))

        schema_sql = SCHEMA_FILE.read_text()
        for statement in schema_sql.split(";"):
            if statement.strip():
                connection.execute(text(statement))

    print("Database schema created successfully.")

    # Load datasets in dependency order
    for filename, table_name in datasets.items():
        file_path = DATA_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(f"Missing file: {file_path}")

        df = pd.read_csv(file_path)

        # Convert date columns to ISO date strings
        for column in df.columns:
            if column in ["date", "month", "launch_date",
                          "transaction_date", "portfolio_date"]:
                df[column] = pd.to_datetime(
                    df[column], errors="coerce"
                ).dt.strftime("%Y-%m-%d")

        # Convert boolean flags to SQLite integers
        for column in ["negative_sharpe_flag",
                       "expense_ratio_out_of_range_flag"]:
            if column in df.columns:
                df[column] = df[column].astype(int)

        df.to_sql(
            table_name,
            engine,
            if_exists="append",
            index=False
        )

        print(f"Loaded {len(df):,} rows into {table_name}")

    print("\nDatabase loading completed successfully!")

    # Verify table row counts
    with engine.connect() as connection:
        tables = list(datasets.values())

        print("\nDATABASE VERIFICATION")
        print("-" * 40)

        for table in tables:
            count = connection.execute(
                text(f"SELECT COUNT(*) FROM {table}")
            ).scalar()

            print(f"{table}: {count:,} rows")

if __name__ == "__main__":
    main()

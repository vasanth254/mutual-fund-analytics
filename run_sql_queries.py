
from sqlalchemy import create_engine, text
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "bluestock_mf.db"
QUERY_FILE = BASE_DIR / "sql" / "queries.sql"

engine = create_engine(f"sqlite:///{DB_FILE}")

def main():
    sql_content = QUERY_FILE.read_text()

    # Split SQL file into individual queries
    queries = [
        query.strip()
        for query in sql_content.split(";")
        if query.strip()
    ]

    print(f"Total SQL queries found: {len(queries)}")

    with engine.connect() as connection:
        for number, query in enumerate(queries, start=1):
            print("\n" + "=" * 60)
            print(f"QUERY {number}")
            print("=" * 60)

            result = connection.execute(text(query))
            rows = result.fetchall()
            columns = result.keys()

            print(" | ".join(columns))
            print("-" * 60)

            for row in rows[:10]:
                print(" | ".join(str(value) for value in row))

            print(f"\nRows returned: {len(rows)}")

    print("\nAll SQL queries executed successfully!")

if __name__ == "__main__":
    main()

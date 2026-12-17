"""
Day 1: Load and profile the provided mutual-fund CSV datasets.
Run from the project root:
    python data_ingestion.py
Optional:
    python data_ingestion.py --raw-dir data/raw --processed-dir data/processed
"""
from pathlib import Path
import argparse
import json
import re
import pandas as pd

def normalise(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", str(name).lower())

def find_column(columns, candidates):
    lookup = {normalise(c): c for c in columns}
    for candidate in candidates:
        if normalise(candidate) in lookup:
            return lookup[normalise(candidate)]
    # allow common variants containing the candidate token
    for c in columns:
        nc = normalise(c)
        if any(normalise(x) in nc for x in candidates):
            return c
    return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", default="data/raw")
    parser.add_argument("--processed-dir", default="data/processed")
    args = parser.parse_args()

    raw_dir = Path(args.raw_dir)
    processed_dir = Path(args.processed_dir)
    processed_dir.mkdir(parents=True, exist_ok=True)

    csv_files = sorted(p for p in raw_dir.glob("*.csv")
                       if not p.name.startswith("live_nav_")
                       and p.name != "live_nav_all_schemes.csv")
    if not csv_files:
        raise SystemExit(
            f"No source CSV files found in {raw_dir.resolve()}. "
            "Copy the 10 provided CSV datasets into data/raw/ and rerun."
        )

    if len(csv_files) != 10:
        print(f"NOTE: Found {len(csv_files)} source CSV files; task expects 10.")

    report = []
    loaded = {}
    for path in csv_files:
        print("\n" + "=" * 80)
        print(f"DATASET: {path.name}")
        try:
            df = pd.read_csv(path)
        except UnicodeDecodeError:
            df = pd.read_csv(path, encoding="latin-1")
        loaded[path.stem.lower()] = df

        print("Shape:", df.shape)
        print("\nDtypes:\n", df.dtypes.to_string())
        print("\nHead:\n", df.head().to_string(index=False))
        missing = int(df.isna().sum().sum())
        duplicate_rows = int(df.duplicated().sum())
        report.append({
            "file": path.name,
            "rows": int(df.shape[0]),
            "columns": int(df.shape[1]),
            "missing_cells": missing,
            "duplicate_rows": duplicate_rows,
            "column_names": [str(c) for c in df.columns],
        })

    (processed_dir / "csv_profile_summary.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8"
    )
    pd.DataFrame(report).drop(columns=["column_names"]).to_csv(
        processed_dir / "csv_profile_summary.csv", index=False
    )

    # Explore fund master if a likely matching filename is present.
    fund_master = next(
        (df for name, df in loaded.items()
         if "fundmaster" in normalise(name) or "fund_master" in name),
        None
    )
    if fund_master is not None:
        print("\n" + "=" * 80 + "\nFUND MASTER EXPLORATION")
        field_candidates = {
            "fund_house": ["fund_house", "fund house", "amc", "amc_name"],
            "category": ["category", "fund_category"],
            "sub_category": ["sub_category", "subcategory", "sub category"],
            "risk_grade": ["risk_grade", "risk grade", "risk", "riskometer"],
        }
        for label, candidates in field_candidates.items():
            col = find_column(fund_master.columns, candidates)
            if col:
                values = sorted(fund_master[col].dropna().astype(str).unique().tolist())
                print(f"\nUnique {label} ({col}) [{len(values)}]:")
                print(values)
            else:
                print(f"\nCould not identify {label} column. Available columns: "
                      f"{list(fund_master.columns)}")

    # Validate codes when both tables can be identified by filename.
    fm = next((df for name, df in loaded.items()
               if "fundmaster" in normalise(name)), None)
    nh = next((df for name, df in loaded.items()
               if "navhistory" in normalise(name)), None)
    if fm is not None and nh is not None:
        fm_code = find_column(fm.columns, ["scheme_code", "amfi_code", "scheme code", "code"])
        nh_code = find_column(nh.columns, ["scheme_code", "amfi_code", "scheme code", "code"])
        if fm_code and nh_code:
            master_codes = set(fm[fm_code].dropna().astype(str).str.strip())
            history_codes = set(nh[nh_code].dropna().astype(str).str.strip())
            missing_codes = sorted(master_codes - history_codes)
            quality = {
                "fund_master_rows": len(fm),
                "nav_history_rows": len(nh),
                "fund_master_unique_codes": len(master_codes),
                "nav_history_unique_codes": len(history_codes),
                "codes_in_master_missing_from_nav_history": missing_codes,
                "validation_passed": len(missing_codes) == 0,
            }
            (processed_dir / "amfi_code_validation.json").write_text(
                json.dumps(quality, indent=2), encoding="utf-8"
            )
            print("\nAMFI CODE VALIDATION:\n", json.dumps(quality, indent=2))
        else:
            print("\nCode validation skipped: could not identify scheme-code columns.")
    else:
        print("\nCode validation skipped: expected fund_master and nav_history CSVs "
              "were not both identified by filename.")

    print(f"\nSaved profiling reports in: {processed_dir.resolve()}")

if __name__ == "__main__":
    main()

"""
Fetch NAV history from MFAPI for the six schemes specified in the Day 1 task.
Run from project root:
    python live_nav_fetch.py
"""
from pathlib import Path
import time
import requests
import pandas as pd

SCHEMES = {
    "HDFC_Top_100_Direct": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841",
}
API = "https://api.mfapi.in/mf/{}"

def main():
    out_dir = Path("data/raw")
    out_dir.mkdir(parents=True, exist_ok=True)
    all_frames = []

    for fund_name, scheme_code in SCHEMES.items():
        url = API.format(scheme_code)
        print(f"Fetching {fund_name} ({scheme_code})...")
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        payload = response.json()

        meta = payload.get("meta", {})
        records = payload.get("data", [])
        if not isinstance(records, list) or not records:
            print(f"WARNING: No NAV records returned for {scheme_code}.")
            continue

        df = pd.DataFrame(records)
        if "date" not in df.columns or "nav" not in df.columns:
            raise ValueError(f"Unexpected API data format for scheme {scheme_code}: "
                             f"{list(df.columns)}")

        df["scheme_code"] = scheme_code
        df["fund_name"] = fund_name
        df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y", errors="coerce")
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
        df["scheme_name"] = meta.get("scheme_name")
        df["fund_house"] = meta.get("fund_house")
        df["scheme_type"] = meta.get("scheme_type")
        df["scheme_category"] = meta.get("scheme_category")

        invalid_dates = int(df["date"].isna().sum())
        invalid_navs = int(df["nav"].isna().sum())
        print(f"  Records: {len(df)}, invalid dates: {invalid_dates}, "
              f"invalid NAV values: {invalid_navs}")
        print("  API scheme name:", meta.get("scheme_name", "Not supplied"))

        safe_name = fund_name.lower()
        df.to_csv(out_dir / f"live_nav_{safe_name}_{scheme_code}.csv", index=False)
        all_frames.append(df)
        time.sleep(0.2)  # be polite to the public API

    if all_frames:
        combined = pd.concat(all_frames, ignore_index=True)
        combined.to_csv(out_dir / "live_nav_all_schemes.csv", index=False)
        print(f"\nSaved {len(combined)} NAV observations to "
              f"{out_dir / 'live_nav_all_schemes.csv'}")
    else:
        raise SystemExit("No NAV data was saved. Check network/API availability.")

if __name__ == "__main__":
    main()

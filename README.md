# Mutual Fund Analytics — Day 1 Starter

## Setup (macOS)
```bash
cd mutual_fund_analytics_day1
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Add provided data
Copy the 10 supplied CSV datasets into `data/raw/`. Keep the original filenames.

## Fetch live NAV
```bash
python live_nav_fetch.py
```
This fetches the six scheme codes specified in the task and saves individual CSVs plus a combined CSV in `data/raw/`.

## Profile supplied CSVs
```bash
python data_ingestion.py
```
This prints shape, dtypes and head for each source CSV, and writes profiling summaries to `data/processed/`.

## Git
```bash
git init
git add .
git commit -m "Day 1: Data ingestion complete"
```
Create an empty GitHub repository, then connect it using the repository URL shown by GitHub:
```bash
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Do not commit private credentials, access tokens, or confidential datasets unless your internship instructions explicitly permit it.

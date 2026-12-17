#!/bin/bash
set -euo pipefail

# Run this script from your mutual_fund_analytics_day1 project folder.
mkdir -p data/raw docs

BASE="https://assets.validstep.com/workspace/shared-datasets/3430cd3b-bd90-492f-8c47-7d03c166b37c"

curl -fL "$BASE/1788499983024-b042c300-01_fund_master.csv" -o "data/raw/01_fund_master.csv"
curl -fL "$BASE/1788499983331-4389156d-02_nav_history.csv" -o "data/raw/02_nav_history.csv"
curl -fL "$BASE/1788499984134-b0cbf625-03_aum_by_fund_house.csv" -o "data/raw/03_aum_by_fund_house.csv"
curl -fL "$BASE/1788499984405-d702a6c6-04_monthly_sip_inflows.csv" -o "data/raw/04_monthly_sip_inflows.csv"
curl -fL "$BASE/1788499984721-4b860901-05_category_inflows.csv" -o "data/raw/05_category_inflows.csv"
curl -fL "$BASE/1788499985036-da4a0c4a-06_industry_folio_count.csv" -o "data/raw/06_industry_folio_count.csv"
curl -fL "$BASE/1788499985420-bb134abf-07_scheme_performance.csv" -o "data/raw/07_scheme_performance.csv"
curl -fL "$BASE/1788499980509-304c1255-08_investor_transactions.csv" -o "data/raw/08_investor_transactions.csv"
curl -fL "$BASE/1788499982117-e3d6ab98-09_portfolio_holdings.csv" -o "data/raw/09_portfolio_holdings.csv"
curl -fL "$BASE/1788499982615-f9647ab2-10_benchmark_indices.csv" -o "data/raw/10_benchmark_indices.csv"

curl -fL "$BASE/1788499980090-36444421-Bluestock_MF_Capstone_Project.pdf" -o "docs/Bluestock_MF_Capstone_Project.pdf"
curl -fL "$BASE/1788501177869-735e8224-Preboarding_-_BF.pdf" -o "docs/Preboarding_-_BF.pdf"

echo
echo "Downloaded files:"
ls -lh data/raw/*.csv docs/*.pdf
echo
echo "CSV count:"
find data/raw -maxdepth 1 -type f -name '*.csv' ! -name 'live_nav_*' | wc -l

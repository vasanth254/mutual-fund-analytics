# Bluestock Fintech – Mutual Fund Analytics

## Day 1: Data Ingestion and Data Quality Summary

### 1. Project Overview
The objective of this project is to analyze mutual fund datasets, evaluate fund performance, understand investor transactions, and develop an interactive analytics dashboard.

### 2. Data Ingestion
Successfully loaded all 10 CSV datasets using Python and Pandas.

Additional live NAV data was fetched from the MFAPI API for six mutual fund schemes.

### 3. Dataset Summary

| Dataset | Rows | Columns |
|---|---:|---:|
| Fund Master | 40 | 15 |
| NAV History | 46,000 | 3 |
| AUM by Fund House | 90 | 5 |
| Monthly SIP Inflows | 48 | 6 |
| Category Inflows | 144 | 3 |
| Industry Folio Count | 21 | 6 |
| Scheme Performance | 40 | 19 |
| Investor Transactions | 32,778 | 13 |
| Portfolio Holdings | 322 | 8 |
| Benchmark Indices | 8,050 | 3 |

### 4. Data Quality Findings
- All 10 datasets loaded successfully.
- No duplicate rows were detected.
- No missing values were found in nine datasets.
- The Monthly SIP Inflows dataset contains 12 missing values in `yoy_growth_pct`.

### 5. Missing Value Analysis
The 12 missing values correspond to January–December 2022. These are expected because the dataset does not contain 2021 records needed to calculate year-on-year growth.

Decision: Retain these values as NULL/NaN rather than replacing them with zero.

### 6. AMFI Code Validation
- Unique fund codes in Fund Master: 40.
- Unique fund codes in NAV History: 40.
- Fund Master codes missing from NAV History: 0.
- Validation result: Passed.

### 7. Live NAV Data
Successfully fetched 20,613 NAV observations across six mutual fund schemes using the MFAPI API.

### 8. Conclusion
The initial data ingestion and profiling activities were completed successfully. The datasets are ready for further validation, cleaning, SQL database design, and mutual fund performance analysis.
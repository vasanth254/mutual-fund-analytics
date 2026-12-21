
# Bluestock Mutual Fund Analytics
# Data Dictionary

## 1. Project Overview

This document describes the cleaned datasets and database tables used in the Bluestock Mutual Fund Analytics project.

The project uses Python, Pandas, SQLAlchemy and SQLite to clean, transform, store and analyse mutual fund data.

Database: bluestock_mf.db

Total cleaned datasets: 10

## 2. Database Tables

| Table Name | Description |
|---|---|
| dim_fund | Mutual fund scheme master information |
| dim_date | Date dimension for time-based analysis |
| fact_nav | Historical Net Asset Value |
| fact_transactions | Investor transactions |
| fact_performance | Scheme performance and risk metrics |
| fact_aum | Assets Under Management by fund house |
| fact_sip_inflows | Monthly SIP investment statistics |
| fact_category_inflows | Monthly category-wise net inflows |
| fact_folio_count | Mutual fund industry folio statistics |
| fact_portfolio_holdings | Stocks held by mutual fund schemes |
| fact_benchmark_indices | Historical benchmark index values |

## 3. Dataset Descriptions

### 3.1 Fund Master

Source: clean_fund_master.csv
Database table: dim_fund

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique AMFI scheme code |
| fund_house | TEXT | Mutual fund company |
| scheme_name | TEXT | Scheme name |
| category | TEXT | Main fund category |
| sub_category | TEXT | Fund subcategory |
| plan | TEXT | Direct or Regular plan |
| launch_date | DATE | Scheme launch date |
| benchmark | TEXT | Benchmark index |
| expense_ratio_pct | REAL | Annual expense ratio (%) |
| exit_load_pct | REAL | Exit load percentage |
| min_sip_amount | REAL | Minimum SIP investment |
| min_lumpsum_amount | REAL | Minimum lumpsum investment |
| fund_manager | TEXT | Fund manager name |
| risk_category | TEXT | Scheme risk classification |
| sebi_category_code | TEXT | SEBI category code |

### 3.2 NAV History

Source: clean_nav.csv
Database table: fact_nav

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | AMFI scheme code |
| date | DATE | NAV observation date |
| nav | REAL | Net Asset Value |

### 3.3 Investor Transactions

Source: clean_transactions.csv
Database table: fact_transactions

| Column | Data Type | Description |
|---|---|---|
| investor_id | TEXT | Unique investor identifier |
| transaction_date | DATE | Transaction date |
| amfi_code | INTEGER | Mutual fund scheme code |
| transaction_type | TEXT | SIP, Lumpsum or Redemption |
| amount_inr | REAL | Transaction amount in INR |
| state | TEXT | Investor state |
| city | TEXT | Investor city |
| city_tier | TEXT | City classification |
| age_group | TEXT | Investor age group |
| gender | TEXT | Investor gender |
| annual_income_lakh | REAL | Annual income in lakhs |
| payment_mode | TEXT | Payment method |
| kyc_status | TEXT | KYC verification status |

### 3.4 Scheme Performance

Source: clean_performance.csv
Database table: fact_performance

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | AMFI scheme code |
| scheme_name | TEXT | Scheme name |
| fund_house | TEXT | Fund company |
| category | TEXT | Fund category |
| plan | TEXT | Direct or Regular |
| return_1yr_pct | REAL | One-year return (%) |
| return_3yr_pct | REAL | Three-year return (%) |
| return_5yr_pct | REAL | Five-year return (%) |
| benchmark_3yr_pct | REAL | Three-year benchmark return (%) |
| alpha | REAL | Excess return measure |
| beta | REAL | Market sensitivity |
| sharpe_ratio | REAL | Risk-adjusted return measure |
| sortino_ratio | REAL | Downside risk-adjusted return |
| std_dev_ann_pct | REAL | Annualised standard deviation (%) |
| max_drawdown_pct | REAL | Maximum observed drawdown (%) |
| aum_crore | REAL | Assets under management |
| expense_ratio_pct | REAL | Expense ratio (%) |
| morningstar_rating | REAL | Morningstar rating |
| risk_grade | TEXT | Risk classification |
| negative_sharpe_flag | BOOLEAN | Indicates negative Sharpe ratio |
| expense_ratio_out_of_range_flag | BOOLEAN | Indicates expense ratio outside validation range |

### 3.5 AUM by Fund House

Source: clean_aum.csv
Database table: fact_aum

| Column | Data Type | Description |
|---|---|---|
| date | DATE | Reporting date |
| fund_house | TEXT | Mutual fund company |
| aum_lakh_crore | REAL | AUM in lakh crore |
| aum_crore | REAL | AUM in crore |
| num_schemes | INTEGER | Number of schemes |

### 3.6 Monthly SIP Inflows

Source: clean_sip_inflows.csv
Database table: fact_sip_inflows

| Column | Data Type | Description |
|---|---|---|
| month | DATE | Reporting month |
| sip_inflow_crore | REAL | Monthly SIP inflow in crore |
| active_sip_accounts_crore | REAL | Active SIP accounts in crore |
| new_sip_accounts_lakh | REAL | New SIP accounts in lakh |
| sip_aum_lakh_crore | REAL | SIP AUM in lakh crore |
| yoy_growth_pct | REAL | Year-over-year growth (%) |

### 3.7 Category Inflows

Source: clean_category_inflows.csv
Database table: fact_category_inflows

| Column | Data Type | Description |
|---|---|---|
| month | DATE | Reporting month |
| category | TEXT | Mutual fund category |
| net_inflow_crore | REAL | Net inflow in crore; negative values indicate net outflows |

### 3.8 Industry Folio Count

Source: clean_folio_count.csv
Database table: fact_folio_count

| Column | Data Type | Description |
|---|---|---|
| month | DATE | Reporting month |
| total_folios_crore | REAL | Total folios in crore |
| equity_folios_crore | REAL | Equity folios in crore |
| debt_folios_crore | REAL | Debt folios in crore |
| hybrid_folios_crore | REAL | Hybrid folios in crore |
| others_folios_crore | REAL | Other folios in crore |

### 3.9 Portfolio Holdings

Source: clean_portfolio_holdings.csv
Database table: fact_portfolio_holdings

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Mutual fund scheme code |
| stock_symbol | TEXT | Stock ticker symbol |
| stock_name | TEXT | Company name |
| sector | TEXT | Industry sector |
| weight_pct | REAL | Stock portfolio weight (%) |
| market_value_cr | REAL | Market value in crore |
| current_price_inr | REAL | Current stock price in INR |
| portfolio_date | DATE | Portfolio reporting date |

### 3.10 Benchmark Indices

Source: clean_benchmark_indices.csv
Database table: fact_benchmark_indices

| Column | Data Type | Description |
|---|---|---|
| date | DATE | Index observation date |
| index_name | TEXT | Benchmark index name |
| close_value | REAL | Index closing value |

## 4. Data Cleaning Summary

- Converted date columns into standard date formats.
- Converted numeric columns into appropriate numeric types.
- Removed duplicate records where applicable.
- Validated positive NAV and transaction amounts.
- Standardised transaction types and KYC statuses.
- Flagged negative Sharpe ratios and unusual expense ratios.
- Preserved valid negative category net inflows.
- Preserved unavailable SIP YoY growth values as NULL.

## 5. Database Information

Database: bluestock_mf.db

Database engine: SQLite

Data processing: Python and Pandas

Database integration: SQLAlchemy

SQL analysis: 10 analytical queries

## 6. Important Notes

- Original raw datasets are preserved in data/raw/.
- Cleaned datasets are stored in data/processed/.
- The database contains all 10 cleaned datasets.
- dim_date is created as a supporting dimension table; it is not loaded from a separate CSV.
- The database uses foreign-key relationships between fund information and related scheme-level facts.

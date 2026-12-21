
-- 1. Top 5 fund houses by AUM
SELECT fund_house, SUM(aum_crore) AS total_aum_crore
FROM fact_aum
GROUP BY fund_house
ORDER BY total_aum_crore DESC
LIMIT 5;

-- 2. Average NAV per month
SELECT
    strftime('%Y-%m', date) AS month,
    ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY month
ORDER BY month;

-- 3. SIP inflow year-over-year growth
SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM fact_sip_inflows
ORDER BY month;

-- 4. Investor transactions by state
SELECT
    state,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;

-- 5. Funds with expense ratio below 1%
SELECT
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;

-- 6. Top 10 funds by one-year returns
SELECT
    scheme_name,
    return_1yr_pct,
    risk_grade
FROM fact_performance
ORDER BY return_1yr_pct DESC
LIMIT 10;

-- 7. Transaction distribution by type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type;

-- 8. Top 10 stocks held across mutual fund schemes
SELECT
    stock_name,
    sector,
    COUNT(DISTINCT amfi_code) AS number_of_funds,
    ROUND(SUM(weight_pct), 2) AS combined_weight_pct
FROM fact_portfolio_holdings
GROUP BY stock_name, sector
ORDER BY number_of_funds DESC
LIMIT 10;

-- 9. Benchmark index performance
SELECT
    index_name,
    MIN(close_value) AS minimum_value,
    MAX(close_value) AS maximum_value,
    ROUND(
        (MAX(close_value) - MIN(close_value))
        * 100.0 / MIN(close_value), 2
    ) AS percentage_change
FROM fact_benchmark_indices
GROUP BY index_name;

-- 10. Average expense ratio by fund category
SELECT
    category,
    ROUND(AVG(expense_ratio_pct), 2) AS average_expense_ratio
FROM dim_fund
GROUP BY category
ORDER BY average_expense_ratio ASC;

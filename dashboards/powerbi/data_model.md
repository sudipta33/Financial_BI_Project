# Power BI Star Schema

## Tables

### dim_company
- Key: `ticker`
- Attributes: company name, display name, sector, industry, exchange
- Relationship: one-to-many with `fact_financials[ticker]`

### dim_date
- Key: `date_key`
- Attributes: fiscal year, fiscal year end, year label, period type
- Relationship: one-to-many with `fact_financials[date_key]`

### fact_financials
- Grain: one company per fiscal year
- Measures base columns: revenue, gross profit, net income, operating income, EBITDA, R&D expense, EPS, free cash flow, market cap, stock price, assets, liabilities, equity

### financial_kpis
- Grain: one company per fiscal year
- Use as an analytical table for margin, growth, CAGR, return, ranking, and drill-down pages

## Relationship Design
- `dim_company[ticker]` -> `fact_financials[ticker]`
- `dim_date[date_key]` -> `fact_financials[date_key]`
- Optional: `dim_company[ticker]` -> `financial_kpis[ticker]`
- Optional: `dim_date[fiscal_year]` -> `financial_kpis[fiscal_year]`

Use single-direction filtering from dimensions to facts. Mark `dim_date` as the date table using `fiscal_year_end`.

## Dashboard Pages
- Executive Summary: KPI cards, revenue trend, market-cap trend, top performer rank
- Company Comparison: slicers by company, sector, year, and metric
- Profitability: margin comparison, net income, EBITDA margin, FCF margin
- Innovation and R&D: R&D intensity, R&D efficiency, gross margin relationship
- Stock and Valuation: stock price trend, market-cap growth, stock return
- Forecasting: historical revenue with 2025-2027 forecast

# Tableau Dashboard Guide

## Data Sources
- `data/processed/fact_financials.csv`
- `data/processed/dim_company.csv`
- `data/processed/dim_date.csv`
- `data/processed/financial_kpis.csv`
- `data/processed/revenue_forecast.csv`
- `data/processed/correlation_matrix.csv`

## Relationships
- Relate `dim_company.ticker` to `fact_financials.ticker`
- Relate `dim_date.date_key` to `fact_financials.date_key`
- Relate `financial_kpis.ticker` to `dim_company.ticker`
- Relate `financial_kpis.fiscal_year` to `dim_date.fiscal_year`

## Calculated Fields

```text
Profit Margin = SUM([net_income]) / SUM([revenue])
EBITDA Margin = SUM([ebitda]) / SUM([revenue])
Free Cash Flow Margin = SUM([free_cash_flow]) / SUM([revenue])
R&D Intensity = SUM([rd_expense]) / SUM([revenue])
Debt to Equity Ratio = SUM([total_liabilities]) / SUM([equity])
Revenue YoY Growth = (SUM([revenue]) - LOOKUP(SUM([revenue]), -1)) / LOOKUP(SUM([revenue]), -1)
```

## Executive Dashboard
- KPI tiles for revenue, market cap, profit margin, FCF margin
- Time-series revenue trend by company
- Top performer rank table
- Company filter, fiscal year filter, sector filter

## Company Comparison Dashboard
- Side-by-side bars for revenue, net income, EBITDA, FCF
- Margin heatmap by company and year
- Scatter plot: market cap vs revenue CAGR
- Highlight action from ticker table to charts

## Financial Trend Dashboard
- Small multiples for revenue, net income, FCF, stock price
- Forecast line using `revenue_forecast.csv`
- Dual axis: stock price and market cap

## Heatmaps
- KPI heatmap: company on rows, year on columns, color by selected KPI
- Correlation heatmap: use `correlation_matrix.csv` after pivoting matrix format in Tableau Prep or Tableau Desktop

## Portfolio Story Points
- Revenue concentration across mega-cap technology leaders
- Margin and cash flow resilience
- R&D reinvestment patterns
- Valuation expansion versus operating results

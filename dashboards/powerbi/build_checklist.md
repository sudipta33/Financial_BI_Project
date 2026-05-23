# Power BI Build Checklist

## Data Import

- Import `fact_financials.csv`
- Import `dim_company.csv`
- Import `dim_date.csv`
- Import `financial_kpis.csv` only if you want precomputed KPI columns
- Import `revenue_forecast.csv` for forecast visuals
- Import `top_performer_ranking.csv` for a static ranking table, or use DAX ranking measures dynamically

## Model Setup

- Set `dim_company[ticker]` as one side of relationship to `fact_financials[ticker]`
- Set `dim_date[date_key]` as one side of relationship to `fact_financials[date_key]`
- Set filter direction from dimensions to fact
- Hide technical fields: `date_key`, `source`, `data_quality_flag` unless used in data quality page
- Format statement values as decimal numbers with one decimal place

## Measure Setup

- Create `_Measures` table
- Add helper tables from `dax_measures.md`
- Add base measures first
- Add growth, CAGR, ranking, conditional formatting, and narrative measures
- Sort `KPI Selector[KPI]` by `KPI Selector[Sort Order]`

## Report Setup

- Import `powerbi_theme.json`
- Create navigation buttons and bookmarks
- Sync slicers across report pages
- Use drill-through on `dim_company[display_name]`
- Add tooltip page for company-level metric hover

## Quality Review

- Validate total row count: 48 company-year records
- Validate company count: 8
- Validate fiscal years: 2019 through 2024
- Confirm first-year growth measures show blank rather than zero
- Confirm currency values are labeled as USD billions
- Check mobile layout for Executive Summary and Company Profile

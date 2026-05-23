# Power BI Dashboard Plan

This folder contains a complete Power BI build package for the S&P 500 technology sector financial analytics project.

## Files

- `data_model.md`: star schema, relationships, and modeling guidance
- `dax_measures.md`: full professional DAX measure library
- `dashboard_layouts.md`: page-by-page visual layout specifications
- `powerbi_theme.json`: executive report theme
- `build_checklist.md`: implementation and quality review checklist

## Report Pages

1. Executive Summary
2. Financial Statement Trends
3. Profitability and Cash Flow
4. Innovation and R&D
5. Market Performance and Valuation
6. Forecast and Scenario View
7. Company Drill-Through Profile

## Design Direction

- Canvas: 16:9, 1280 x 720
- Style: clean executive BI with restrained neutral backgrounds and strong data colors
- Values: USD billions for financial statements and market cap
- Navigation: left-side bookmark navigation
- Filters: synced fiscal year, company, sector, industry, and KPI selector slicers
- Interactions: cross-filter charts, drill-through company profile, tooltip page for metric details

## Recommended Build Order

1. Import processed CSV files from `data/processed`
2. Create model relationships from `data_model.md`
3. Import `powerbi_theme.json`
4. Create helper tables and measures from `dax_measures.md`
5. Build pages using `dashboard_layouts.md`
6. Validate the report with `build_checklist.md`

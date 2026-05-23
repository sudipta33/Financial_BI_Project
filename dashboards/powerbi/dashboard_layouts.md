# Professional Power BI Dashboard Layouts

Report canvas: `16:9`, `1280 x 720`. Use a left navigation rail and a consistent top filter strip across all pages.

## Global Layout System

### Header
- Height: 56 px
- Left: report title
- Center: selected fiscal year and selected KPI
- Right: refresh date, data source note

### Left Navigation
- Width: 88 px
- Buttons: Executive, Financials, Profitability, R&D, Market, Forecast, Company
- Use bookmark buttons with icons and short labels

### Filter Strip
- Position: below header
- Controls: fiscal year, company, sector, industry, KPI selector
- Style: compact dropdown slicers, horizontal layout
- Sync slicers across all pages except drill-through company profile

### Standard Visual Styling
- KPI cards: 4 or 5 per row, no heavy borders, subtle background
- Axis labels: short ticker labels for charts, company names in tooltips
- Currency: USD billions with one decimal place
- Percentages: one decimal place
- Tables: conditional formatting on growth, margin, FCF margin, and leverage

## Page 1: Executive Summary

Purpose: give a CFO or executive reviewer the portfolio story in under one minute.

### Layout

```text
┌────────────────────────────────────────────────────────────────────────────┐
│ Header                                                                     │
├─────────┬──────────────────────────────────────────────────────────────────┤
│ Nav     │ Filter Strip                                                     │
│         ├────────────┬────────────┬────────────┬────────────┬──────────────┤
│         │ Revenue    │ YoY Growth │ Profit %   │ FCF %      │ Market Cap   │
│         ├─────────────────────────┬────────────────────────────────────────┤
│         │ Revenue Trend           │ Latest-Year Revenue by Company         │
│         ├─────────────────────────┼────────────────────────────────────────┤
│         │ Growth vs Margin        │ Top Performer Ranking                  │
└─────────┴─────────────────────────┴────────────────────────────────────────┘
```

### Visuals
- Card: `Total Revenue`
- Card: `Revenue YoY Growth %`
- Card: `Profit Margin %`
- Card: `Free Cash Flow Margin %`
- Card: `Market Capitalization`
- Line chart: `Total Revenue` by `fiscal_year`, legend `display_name`
- Bar chart: `Total Revenue` by `display_name`, sorted descending
- Scatter chart: `Revenue CAGR %` vs `Profit Margin %`, size `Market Capitalization`
- Table: `Composite Performance Rank`, company, revenue, CAGR, margin, FCF margin
- Text box: `Executive Summary Text`

### Interactions
- Bar chart filters all visuals.
- Scatter chart cross-highlights ranking table.
- KPI selector changes dynamic card and trend title.

## Page 2: Financial Statement Trends

Purpose: compare revenue, gross profit, operating income, net income, and cash flow over time.

### Layout

```text
┌─────────┬──────────────────────────────────────────────────────────────────┐
│ Nav     │ Filter Strip                                                     │
│         ├──────────────────────────────────────────────────────────────────┤
│         │ Dynamic KPI Trend                                                │
│         ├──────────────────────────────┬───────────────────────────────────┤
│         │ Revenue to Income Waterfall   │ Financial Statement Matrix        │
│         ├──────────────────────────────┴───────────────────────────────────┤
│         │ Company Small Multiples                                           │
└─────────┴──────────────────────────────────────────────────────────────────┘
```

### Visuals
- Line chart: `Selected KPI Value` by `fiscal_year`, legend `display_name`
- Waterfall: revenue, gross profit, operating income, net income
- Matrix: rows `display_name`, columns `fiscal_year`, values revenue, gross profit, operating income, net income, FCF
- Small multiples line chart: revenue by year, small multiple by company

### Recommended DAX
- `Selected KPI Value`
- `Selected KPI YoY Growth %`
- `Total Revenue`
- `Total Gross Profit`
- `Total Operating Income`
- `Total Net Income`
- `Total Free Cash Flow`

## Page 3: Profitability and Cash Flow

Purpose: evaluate business quality through margins and free cash flow conversion.

### Layout

```text
┌─────────┬──────────────────────────────────────────────────────────────────┐
│ Nav     │ Filter Strip                                                     │
│         ├────────────┬────────────┬────────────┬────────────┬──────────────┤
│         │ Gross %    │ Operating %│ Profit %   │ EBITDA %   │ FCF %        │
│         ├─────────────────────────┬────────────────────────────────────────┤
│         │ Margin Trend            │ FCF Margin by Company                  │
│         ├─────────────────────────┴────────────────────────────────────────┤
│         │ Profitability Heatmap                                            │
└─────────┴──────────────────────────────────────────────────────────────────┘
```

### Visuals
- Cards: gross margin, operating margin, profit margin, EBITDA margin, FCF margin
- Line chart: margin measures by fiscal year
- Bar chart: latest-year FCF margin by company
- Matrix heatmap: company x year, value `Profit Margin %`
- Combo chart: `Total Net Income` columns and `EBITDA Margin %` line

### Conditional Formatting
- Profit margin: green above 25%, amber 10-25%, red below 10%
- FCF margin: green above 20%, amber 5-20%, red below 5%

## Page 4: Innovation and R&D

Purpose: show how reinvestment connects to scale, margin, and growth.

### Layout

```text
┌─────────┬──────────────────────────────────────────────────────────────────┐
│ Nav     │ Filter Strip                                                     │
│         ├────────────┬────────────┬────────────┬───────────────────────────┤
│         │ R&D Spend  │ R&D % Rev  │ R&D Eff.   │ Gross Margin              │
│         ├─────────────────────────┬────────────────────────────────────────┤
│         │ R&D Expense Trend       │ R&D Intensity vs Gross Margin          │
│         ├─────────────────────────┴────────────────────────────────────────┤
│         │ R&D Efficiency Heatmap                                           │
└─────────┴──────────────────────────────────────────────────────────────────┘
```

### Visuals
- Card: `Total R&D Expense`
- Card: `R&D Intensity %`
- Card: `R&D Efficiency Ratio`
- Card: `Gross Margin %`
- Line chart: `Total R&D Expense` by fiscal year
- Scatter chart: `R&D Intensity %` vs `Gross Margin %`, size `Total Revenue`
- Matrix heatmap: company x year, value `R&D Efficiency Ratio`
- Tooltip page: revenue, R&D expense, gross profit, gross margin, revenue CAGR

## Page 5: Market Performance and Valuation

Purpose: compare operating fundamentals with market outcomes.

### Layout

```text
┌─────────┬──────────────────────────────────────────────────────────────────┐
│ Nav     │ Filter Strip                                                     │
│         ├────────────┬────────────┬────────────┬───────────────────────────┤
│         │ Mkt Cap    │ Mkt Cap %  │ Stock Px   │ Stock Return              │
│         ├─────────────────────────┬────────────────────────────────────────┤
│         │ Market Cap Trend        │ Stock Price Trend                      │
│         ├─────────────────────────┴────────────────────────────────────────┤
│         │ Revenue CAGR vs Market Cap CAGR                                  │
└─────────┴──────────────────────────────────────────────────────────────────┘
```

### Visuals
- Card: `Market Capitalization`
- Card: `Market Cap Growth %`
- Card: `Average Stock Price`
- Card: `Stock Return %`
- Area chart: market cap by fiscal year
- Line chart: stock price by fiscal year
- Scatter chart: revenue CAGR vs market cap CAGR, size by latest market cap
- Table: company, revenue CAGR, market cap CAGR, stock return, profit margin

## Page 6: Forecast and Scenario View

Purpose: display historical revenue and forward-looking revenue estimates.

### Layout

```text
┌─────────┬──────────────────────────────────────────────────────────────────┐
│ Nav     │ Filter Strip                                                     │
│         ├────────────┬────────────┬────────────┬───────────────────────────┤
│         │ Forecast   │ Growth vs  │ MAPE       │ Trend Slope               │
│         │ Revenue    │ Actual     │            │                           │
│         ├──────────────────────────────────────────────────────────────────┤
│         │ Historical + Forecast Revenue Trend                              │
│         ├──────────────────────────────┬───────────────────────────────────┤
│         │ Forecast Table                │ Scenario Notes                   │
└─────────┴──────────────────────────────┴───────────────────────────────────┘
```

### Visuals
- Card: `Forecast Revenue Latest`
- Card: `Forecast Revenue Growth vs Actual`
- Card: `Forecast MAPE`
- Line chart: actual revenue and forecast revenue
- Table: company, forecast year, forecast revenue, trend slope, MAPE
- What-if parameter: scenario growth adjustment

### Optional What-If Measure

```DAX
Scenario Forecast Revenue =
[Forecast Revenue] * (1 + SELECTEDVALUE('Revenue Growth Scenario'[Revenue Growth Scenario], 0))
```

## Page 7: Company Drill-Through Profile

Purpose: provide a one-company executive fact sheet.

### Drill-Through Field
- `dim_company[display_name]`

### Visuals
- Company header: company name, ticker, industry, exchange
- KPI cards: revenue, YoY growth, profit margin, FCF margin, market cap
- Line chart: revenue, net income, FCF by year
- Line chart: stock price and market cap
- Table: all annual KPIs
- Narrative: selected company summary

### Company Summary Measure

```DAX
Company Summary Text =
SELECTEDVALUE(dim_company[display_name], "Selected company")
    & " generated $"
    & FORMAT([Total Revenue], "#,0.0")
    & "B of revenue in FY "
    & FORMAT([Selected Fiscal Year], "0")
    & " with a profit margin of "
    & FORMAT([Profit Margin %], "0.0%")
    & "."
```

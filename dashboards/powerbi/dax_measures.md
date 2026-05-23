# Professional Power BI DAX Measure Library

Create a dedicated measure table named `_Measures` in Power BI and place all measures there. Format currency statement measures as USD billions, percentage measures with one decimal place, and ratio measures with two decimals.

## Helper Tables

Create these calculated tables first.

```DAX
KPI Selector =
DATATABLE(
    "KPI", STRING,
    "Sort Order", INTEGER,
    {
        {"Revenue", 1},
        {"Gross Profit", 2},
        {"Operating Income", 3},
        {"Net Income", 4},
        {"EBITDA", 5},
        {"Free Cash Flow", 6},
        {"Market Cap", 7},
        {"Stock Price", 8}
    }
)

Metric Format =
DATATABLE(
    "Metric", STRING,
    "Format Type", STRING,
    {
        {"Revenue", "Currency"},
        {"Gross Profit", "Currency"},
        {"Operating Income", "Currency"},
        {"Net Income", "Currency"},
        {"EBITDA", "Currency"},
        {"Free Cash Flow", "Currency"},
        {"Market Cap", "Currency"},
        {"Stock Price", "Currency"}
    }
)
```

## Base Financial Measures

```DAX
Total Revenue = SUM(fact_financials[revenue])

Total Gross Profit = SUM(fact_financials[gross_profit])

Total Operating Income = SUM(fact_financials[operating_income])

Total Net Income = SUM(fact_financials[net_income])

Total EBITDA = SUM(fact_financials[ebitda])

Total R&D Expense = SUM(fact_financials[rd_expense])

Total Free Cash Flow = SUM(fact_financials[free_cash_flow])

Total Assets = SUM(fact_financials[total_assets])

Total Liabilities = SUM(fact_financials[total_liabilities])

Total Equity = SUM(fact_financials[equity])

Market Capitalization = SUM(fact_financials[market_cap])

Average Stock Price = AVERAGE(fact_financials[stock_price])

Company Count = DISTINCTCOUNT(dim_company[ticker])

Selected Fiscal Year = MAX(dim_date[fiscal_year])
```

## Margin and Efficiency Measures

```DAX
Gross Margin % =
DIVIDE([Total Gross Profit], [Total Revenue])

Operating Margin % =
DIVIDE([Total Operating Income], [Total Revenue])

Profit Margin % =
DIVIDE([Total Net Income], [Total Revenue])

EBITDA Margin % =
DIVIDE([Total EBITDA], [Total Revenue])

Free Cash Flow Margin % =
DIVIDE([Total Free Cash Flow], [Total Revenue])

R&D Intensity % =
DIVIDE([Total R&D Expense], [Total Revenue])

R&D Efficiency Ratio =
DIVIDE([Total Gross Profit], [Total R&D Expense])

Debt to Equity Ratio =
DIVIDE([Total Liabilities], [Total Equity])

Asset Turnover =
DIVIDE([Total Revenue], [Total Assets])
```

## Prior-Year and Growth Measures

These annual measures use the yearly `dim_date` table and work even though the model is annual rather than daily.

```DAX
Revenue PY =
VAR CurrentYear = [Selected Fiscal Year]
RETURN
    CALCULATE(
        [Total Revenue],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = CurrentYear - 1
    )

Revenue YoY Growth % =
DIVIDE([Total Revenue] - [Revenue PY], [Revenue PY])

Net Income PY =
VAR CurrentYear = [Selected Fiscal Year]
RETURN
    CALCULATE(
        [Total Net Income],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = CurrentYear - 1
    )

Net Income YoY Growth % =
DIVIDE([Total Net Income] - [Net Income PY], [Net Income PY])

EBITDA PY =
VAR CurrentYear = [Selected Fiscal Year]
RETURN
    CALCULATE(
        [Total EBITDA],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = CurrentYear - 1
    )

EBITDA YoY Growth % =
DIVIDE([Total EBITDA] - [EBITDA PY], [EBITDA PY])

Free Cash Flow PY =
VAR CurrentYear = [Selected Fiscal Year]
RETURN
    CALCULATE(
        [Total Free Cash Flow],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = CurrentYear - 1
    )

Free Cash Flow YoY Growth % =
DIVIDE([Total Free Cash Flow] - [Free Cash Flow PY], [Free Cash Flow PY])

Market Cap PY =
VAR CurrentYear = [Selected Fiscal Year]
RETURN
    CALCULATE(
        [Market Capitalization],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = CurrentYear - 1
    )

Market Cap Growth % =
DIVIDE([Market Capitalization] - [Market Cap PY], [Market Cap PY])

Average Stock Price PY =
VAR CurrentYear = [Selected Fiscal Year]
RETURN
    CALCULATE(
        [Average Stock Price],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = CurrentYear - 1
    )

Stock Return % =
DIVIDE([Average Stock Price] - [Average Stock Price PY], [Average Stock Price PY])
```

## CAGR and Multi-Year Measures

```DAX
Revenue First Year =
VAR FirstYear =
    MINX(ALLSELECTED(dim_date), dim_date[fiscal_year])
RETURN
    CALCULATE(
        [Total Revenue],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = FirstYear
    )

Revenue Last Year =
VAR LastYear =
    MAXX(ALLSELECTED(dim_date), dim_date[fiscal_year])
RETURN
    CALCULATE(
        [Total Revenue],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = LastYear
    )

Revenue CAGR % =
VAR FirstYear = MINX(ALLSELECTED(dim_date), dim_date[fiscal_year])
VAR LastYear = MAXX(ALLSELECTED(dim_date), dim_date[fiscal_year])
VAR YearsElapsed = LastYear - FirstYear
RETURN
    IF(
        YearsElapsed > 0,
        POWER(DIVIDE([Revenue Last Year], [Revenue First Year]), DIVIDE(1, YearsElapsed)) - 1
    )

Market Cap First Year =
VAR FirstYear =
    MINX(ALLSELECTED(dim_date), dim_date[fiscal_year])
RETURN
    CALCULATE(
        [Market Capitalization],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = FirstYear
    )

Market Cap Last Year =
VAR LastYear =
    MAXX(ALLSELECTED(dim_date), dim_date[fiscal_year])
RETURN
    CALCULATE(
        [Market Capitalization],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = LastYear
    )

Market Cap CAGR % =
VAR FirstYear = MINX(ALLSELECTED(dim_date), dim_date[fiscal_year])
VAR LastYear = MAXX(ALLSELECTED(dim_date), dim_date[fiscal_year])
VAR YearsElapsed = LastYear - FirstYear
RETURN
    IF(
        YearsElapsed > 0,
        POWER(DIVIDE([Market Cap Last Year], [Market Cap First Year]), DIVIDE(1, YearsElapsed)) - 1
    )
```

## Dynamic KPI Measures

Use these for slicer-driven cards and trend charts.

```DAX
Selected KPI Value =
SWITCH(
    SELECTEDVALUE('KPI Selector'[KPI], "Revenue"),
    "Revenue", [Total Revenue],
    "Gross Profit", [Total Gross Profit],
    "Operating Income", [Total Operating Income],
    "Net Income", [Total Net Income],
    "EBITDA", [Total EBITDA],
    "Free Cash Flow", [Total Free Cash Flow],
    "Market Cap", [Market Capitalization],
    "Stock Price", [Average Stock Price],
    [Total Revenue]
)

Selected KPI PY =
VAR CurrentYear = [Selected Fiscal Year]
RETURN
    CALCULATE(
        [Selected KPI Value],
        REMOVEFILTERS(dim_date),
        dim_date[fiscal_year] = CurrentYear - 1
    )

Selected KPI YoY Growth % =
DIVIDE([Selected KPI Value] - [Selected KPI PY], [Selected KPI PY])

Selected KPI Title =
"Selected KPI: " & SELECTEDVALUE('KPI Selector'[KPI], "Revenue")

Selected KPI Subtitle =
"Fiscal Year " & FORMAT([Selected Fiscal Year], "0")
```

## Ranking Measures

```DAX
Revenue Rank =
RANKX(
    ALLSELECTED(dim_company[display_name]),
    [Total Revenue],
    ,
    DESC,
    Dense
)

Profit Margin Rank =
RANKX(
    ALLSELECTED(dim_company[display_name]),
    [Profit Margin %],
    ,
    DESC,
    Dense
)

Free Cash Flow Margin Rank =
RANKX(
    ALLSELECTED(dim_company[display_name]),
    [Free Cash Flow Margin %],
    ,
    DESC,
    Dense
)

Market Cap Rank =
RANKX(
    ALLSELECTED(dim_company[display_name]),
    [Market Capitalization],
    ,
    DESC,
    Dense
)

Composite Performance Score =
VAR GrowthScore =
    RANKX(ALLSELECTED(dim_company[display_name]), [Revenue CAGR %], , ASC, Dense)
VAR MarginScore =
    RANKX(ALLSELECTED(dim_company[display_name]), [Profit Margin %], , ASC, Dense)
VAR CashScore =
    RANKX(ALLSELECTED(dim_company[display_name]), [Free Cash Flow Margin %], , ASC, Dense)
VAR MarketScore =
    RANKX(ALLSELECTED(dim_company[display_name]), [Market Cap CAGR %], , ASC, Dense)
VAR CompanyTotal =
    COUNTROWS(ALLSELECTED(dim_company[display_name]))
RETURN
    DIVIDE(GrowthScore + MarginScore + CashScore + MarketScore, CompanyTotal * 4)

Composite Performance Rank =
RANKX(
    ALLSELECTED(dim_company[display_name]),
    [Composite Performance Score],
    ,
    DESC,
    Dense
)
```

## Executive Narrative Measures

Use these in card subtitles or text boxes with conditional formatting.

```DAX
Revenue Leader =
VAR TopCompany =
    TOPN(
        1,
        ALLSELECTED(dim_company[display_name]),
        [Total Revenue],
        DESC
    )
RETURN
    CONCATENATEX(TopCompany, dim_company[display_name], ", ")

Profitability Leader =
VAR TopCompany =
    TOPN(
        1,
        ALLSELECTED(dim_company[display_name]),
        [Profit Margin %],
        DESC
    )
RETURN
    CONCATENATEX(TopCompany, dim_company[display_name], ", ")

Cash Flow Leader =
VAR TopCompany =
    TOPN(
        1,
        ALLSELECTED(dim_company[display_name]),
        [Free Cash Flow Margin %],
        DESC
    )
RETURN
    CONCATENATEX(TopCompany, dim_company[display_name], ", ")

Executive Summary Text =
"In FY "
    & FORMAT([Selected Fiscal Year], "0")
    & ", selected companies generated $"
    & FORMAT([Total Revenue], "#,0.0")
    & "B in revenue. "
    & [Revenue Leader]
    & " led revenue, while "
    & [Profitability Leader]
    & " led profit margin."
```

## Conditional Formatting Measures

```DAX
Growth Color =
SWITCH(
    TRUE(),
    [Revenue YoY Growth %] >= 0.15, "#1A7F37",
    [Revenue YoY Growth %] >= 0, "#B7791F",
    "#C62828"
)

Margin Color =
SWITCH(
    TRUE(),
    [Profit Margin %] >= 0.25, "#1A7F37",
    [Profit Margin %] >= 0.10, "#B7791F",
    "#C62828"
)

FCF Color =
SWITCH(
    TRUE(),
    [Free Cash Flow Margin %] >= 0.20, "#1A7F37",
    [Free Cash Flow Margin %] >= 0.05, "#B7791F",
    "#C62828"
)
```

## Forecast Measures

If you load `revenue_forecast.csv` as a table named `revenue_forecast`, relate it to `dim_company` by ticker. Keep it disconnected from `dim_date` if you want future years to appear independently.

```DAX
Forecast Revenue = SUM(revenue_forecast[forecast_revenue])

Forecast MAPE = AVERAGE(revenue_forecast[historical_mape])

Forecast Revenue Latest =
VAR LastForecastYear =
    MAX(revenue_forecast[fiscal_year])
RETURN
    CALCULATE(
        [Forecast Revenue],
        revenue_forecast[fiscal_year] = LastForecastYear
    )

Forecast Revenue Growth vs Actual =
DIVIDE([Forecast Revenue Latest] - [Total Revenue], [Total Revenue])
```

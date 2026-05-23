# Financial Data Visualization and BI - S&P 500 Tech Sector

![Python](https://img.shields.io/badge/Python-Data%20Pipeline-2563EB)
![Power BI](https://img.shields.io/badge/Power%20BI-DAX%20%7C%20Star%20Schema-F2C811)
![Tableau](https://img.shields.io/badge/Tableau-Dashboard%20Design-E97627)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Analytics-3F4F75)
![Status](https://img.shields.io/badge/Status-Portfolio%20Ready-16A34A)

End-to-end financial analytics and business intelligence project analyzing leading S&P 500 technology and technology-adjacent companies from 2019-2024.

The project collects annual financial and market data, cleans and models it into a BI-ready star schema, engineers executive KPIs, generates forecasts and rankings, and provides dashboard-ready assets for Power BI, Tableau, Excel, and Plotly.

## Companies Analyzed

| Ticker | Company | Business Theme |
|---|---|---|
| AAPL | Apple | Consumer technology and services |
| MSFT | Microsoft | Cloud, software, and AI infrastructure |
| NVDA | NVIDIA | Accelerated computing and semiconductors |
| AMZN | Amazon | E-commerce, cloud, and digital platforms |
| GOOGL | Alphabet | Search, ads, cloud, and AI |
| META | Meta Platforms | Social platforms, ads, and AI |
| ADBE | Adobe | Creative and digital experience software |
| CRM | Salesforce | Enterprise SaaS and CRM |

## Project Objectives

- Build a reusable Python financial data pipeline
- Collect yearly company financials and market data for 2019-2024
- Clean, normalize, and validate raw financial datasets
- Create KPI-ready fact and dimension tables for BI tools
- Engineer financial metrics for growth, profitability, leverage, cash flow, and R&D efficiency
- Produce executive dashboard specifications for Power BI and Tableau
- Generate advanced Plotly visualizations for revenue growth and profitability analysis
- Create a GitHub-ready portfolio project for Data Analyst, Business Analyst, BI Developer, and Financial Data Engineer roles

## Tech Stack

| Layer | Tools |
|---|---|
| Data Collection | Python, yfinance |
| Data Engineering | pandas, NumPy |
| Analytics | KPI modeling, forecasting, correlation analysis, ranking logic |
| Visualization | Plotly, Matplotlib |
| BI Design | Power BI, DAX, Tableau |
| Reporting | Excel, Markdown |
| Project Packaging | Modular scripts, requirements.txt, GitHub README |

## Architecture

```mermaid
flowchart TD
    A[Financial Data Sources] --> B[yfinance API]
    A --> C[Offline Fallback Snapshot]
    B --> D[Raw Annual Financial Data]
    C --> D

    D --> E[Python ETL Pipeline]
    E --> E1[Data Cleaning]
    E --> E2[Missing Value Handling]
    E --> E3[Company and Date Normalization]
    E --> E4[Financial KPI Engineering]

    E4 --> F[Processed Analytics Layer]
    F --> F1[fact_financials]
    F --> F2[dim_company]
    F --> F3[dim_date]
    F --> F4[financial_kpis]

    F --> G[Advanced Analytics]
    G --> G1[Revenue Forecast]
    G --> G2[Correlation Matrix]
    G --> G3[Top Performer Ranking]
    G --> G4[Business Insights]

    F --> H[BI and Visualization Layer]
    G --> H
    H --> H1[Power BI Model and DAX]
    H --> H2[Tableau Dashboard Guide]
    H --> H3[Excel BI Workbook]
    H --> H4[Plotly Interactive Dashboards]
```

## Data Model

The project prepares a star-schema model for Power BI and Tableau.

```mermaid
erDiagram
    DIM_COMPANY ||--o{ FACT_FINANCIALS : filters
    DIM_DATE ||--o{ FACT_FINANCIALS : filters

    DIM_COMPANY {
        string ticker PK
        string company_name
        string display_name
        string sector
        string industry
        string exchange
    }

    DIM_DATE {
        int date_key PK
        int fiscal_year
        date fiscal_year_end
        string year_label
        string period_type
    }

    FACT_FINANCIALS {
        string ticker FK
        int date_key FK
        int fiscal_year
        decimal revenue
        decimal gross_profit
        decimal net_income
        decimal operating_income
        decimal ebitda
        decimal rd_expense
        decimal eps
        decimal free_cash_flow
        decimal market_cap
        decimal stock_price
        decimal total_assets
        decimal total_liabilities
        decimal equity
    }
```

## Key Metrics

| KPI | Formula | Purpose |
|---|---|---|
| Revenue Growth % | `(Revenue - Prior Year Revenue) / Prior Year Revenue` | Measures annual expansion |
| CAGR | `(Ending Revenue / Beginning Revenue) ^ (1 / Years) - 1` | Measures multi-year growth quality |
| Gross Margin | `Gross Profit / Revenue` | Shows production and service delivery efficiency |
| Profit Margin | `Net Income / Revenue` | Measures bottom-line profitability |
| EBITDA Margin | `EBITDA / Revenue` | Tracks operating earnings quality |
| R&D Intensity | `R&D Expense / Revenue` | Measures reinvestment profile |
| R&D Efficiency Ratio | `Gross Profit / R&D Expense` | Compares innovation spend to gross profit |
| Free Cash Flow Margin | `Free Cash Flow / Revenue` | Measures cash conversion |
| Debt-to-Equity Ratio | `Total Liabilities / Equity` | Tracks leverage risk |
| Stock Return % | `(Stock Price - Prior Year Stock Price) / Prior Year Stock Price` | Measures market performance |

## Dashboard Screenshots

### Revenue Growth Analysis

![Revenue Trends](images/revenue_trends.png)

### Profitability Comparison

![Profit Margin Comparison](images/profit_margin_comparison.png)

### Market Capitalization Comparison

![Market Cap Comparison](images/market_cap_comparison.png)

### R&D Efficiency Heatmap

![R&D Efficiency Heatmap](images/rd_efficiency_heatmap.png)

## Interactive Dashboard Assets

Open these HTML files locally in a browser:

| Dashboard | File |
|---|---|
| Advanced Revenue Growth Dashboard | `images/plotly_advanced/advanced_revenue_growth_dashboard.html` |
| Advanced Profitability Dashboard | `images/plotly_advanced/advanced_profitability_dashboard.html` |
| Growth and Profitability Quadrant Matrix | `images/plotly_advanced/growth_profitability_quadrant_matrix.html` |
| Margin Decomposition Dashboard | `images/plotly_advanced/margin_decomposition_dashboard.html` |
| Stock Price Trends | `images/stock_price_trends.html` |
| Growth vs Profitability Scatter | `images/growth_profitability_scatter.html` |

## Power BI Dashboard Preview Section

Add exported Power BI screenshots here after building the `.pbix` report:

| Page | Screenshot Placeholder |
|---|---|
| Executive Summary | `images/powerbi_executive_summary.png` |
| Financial Statement Trends | `images/powerbi_financial_trends.png` |
| Profitability and Cash Flow | `images/powerbi_profitability_cashflow.png` |
| Innovation and R&D | `images/powerbi_rd_analysis.png` |
| Market Performance and Valuation | `images/powerbi_market_performance.png` |
| Forecast and Scenario View | `images/powerbi_forecast.png` |
| Company Drill-Through Profile | `images/powerbi_company_profile.png` |

Power BI build assets are available in:

- `dashboards/powerbi/data_model.md`
- `dashboards/powerbi/dax_measures.md`
- `dashboards/powerbi/dashboard_layouts.md`
- `dashboards/powerbi/powerbi_theme.json`
- `dashboards/powerbi/build_checklist.md`

## Tableau Dashboard Preview Section

Add exported Tableau screenshots here after building the workbook:

| Dashboard | Screenshot Placeholder |
|---|---|
| Executive Dashboard | `images/tableau_executive_dashboard.png` |
| Company Comparison | `images/tableau_company_comparison.png` |
| Financial Trend Dashboard | `images/tableau_financial_trends.png` |
| KPI Heatmap | `images/tableau_kpi_heatmap.png` |
| Correlation Heatmap | `images/tableau_correlation_heatmap.png` |

Tableau guidance is available in `dashboards/tableau/dashboard_guide.md`.

## Repository Structure

```text
Financial_BI_Project/
|
|-- data/
|   |-- raw/
|   |   |-- annual_financials_raw.csv
|   |
|   |-- processed/
|       |-- annual_financials_clean.csv
|       |-- fact_financials.csv
|       |-- dim_company.csv
|       |-- dim_date.csv
|       |-- financial_kpis.csv
|       |-- revenue_forecast.csv
|       |-- correlation_matrix.csv
|       |-- top_performer_ranking.csv
|       |-- sp500_tech_financial_bi_model.xlsx
|
|-- scripts/
|   |-- config.py
|   |-- fetch_financial_data.py
|   |-- clean_transform.py
|   |-- kpi_engineering.py
|   |-- advanced_analytics.py
|   |-- create_visualizations.py
|   |-- advanced_plotly_visualizations.py
|   |-- run_pipeline.py
|
|-- dashboards/
|   |-- powerbi/
|   |-- tableau/
|
|-- reports/
|   |-- business_insights.md
|   |-- dashboard_layout_suggestions.md
|   |-- plotly_visualization_guide.md
|
|-- images/
|   |-- revenue_trends.png
|   |-- profit_margin_comparison.png
|   |-- market_cap_comparison.png
|   |-- rd_efficiency_heatmap.png
|   |-- plotly_advanced/
|
|-- notebooks/
|-- requirements.txt
|-- README.md
```

## Getting Started

### 1. Clone or Open the Project

```bash
cd Financial_BI_Project
```

### 2. Create a Virtual Environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Full Pipeline

```bash
python scripts/run_pipeline.py
```

### 5. Generate Only Advanced Plotly Dashboards

```bash
python scripts/advanced_plotly_visualizations.py
```

## Generated Outputs

| Output | Description |
|---|---|
| `data/raw/annual_financials_raw.csv` | Raw annual financial and market dataset |
| `data/processed/annual_financials_clean.csv` | Cleaned company-year dataset |
| `data/processed/fact_financials.csv` | BI fact table |
| `data/processed/dim_company.csv` | Company dimension |
| `data/processed/dim_date.csv` | Annual date dimension |
| `data/processed/financial_kpis.csv` | KPI-engineered analytical dataset |
| `data/processed/revenue_forecast.csv` | Forward revenue forecast output |
| `data/processed/correlation_matrix.csv` | Correlation matrix for heatmaps |
| `data/processed/top_performer_ranking.csv` | Composite top performer ranking |
| `data/processed/sp500_tech_financial_bi_model.xlsx` | Excel workbook with model tables |
| `reports/business_insights.md` | Executive insight summary |
| `images/` | Static and interactive visualization assets |

## Advanced Analytics

The project includes:

- Revenue forecasting using a linear trend model
- Growth and profitability quadrant analysis
- KPI correlation analysis
- Composite performance ranking
- R&D efficiency analysis
- Executive business insight generation
- Interactive Plotly dashboards for deep-dive analysis

## Sample Business Questions Answered

- Which company generated the highest revenue in the latest fiscal year?
- Which companies produced the strongest revenue CAGR from 2019-2024?
- Which company combined high growth with high profit margin?
- How did R&D intensity compare with free cash flow generation?
- Which companies delivered the strongest profitability and cash conversion?
- Did market capitalization growth align with operating performance?

## Data Notes

Financial statement values are stored in USD billions except EPS and stock price. The pipeline prefers live `yfinance` collection and uses a deterministic fallback snapshot when live statement fields are incomplete or unavailable. Rows enriched by fallback values are explicitly flagged in the data quality field.

## Portfolio Highlights

This project demonstrates:

- Financial data engineering with Python
- Clean, modular ETL design
- Data cleaning and validation
- Star schema modeling for BI
- KPI engineering and financial analysis
- Power BI DAX measure design
- Tableau dashboard planning
- Interactive Plotly visualization
- Executive-level reporting and insight generation

## Future Improvements

- Add Financial Modeling Prep API support for richer statement coverage
- Add quarterly financial analysis and trailing twelve-month metrics
- Add valuation multiples such as P/E, EV/EBITDA, and price-to-sales
- Add Power BI `.pbix` and Tableau packaged workbook files
- Add automated data quality tests with `pytest`
- Add CI workflow for pipeline validation
- Add Streamlit or Dash web app for portfolio presentation

## License

This project is intended for educational, portfolio, and analytics demonstration purposes.

# Advanced Plotly Financial Visualization Guide

The project includes interactive Plotly HTML dashboards for deeper revenue growth and profitability analysis.

## Output Folder

`images/plotly_advanced/`

## Generated Visualizations

### 1. Advanced Revenue Growth Dashboard

File: `advanced_revenue_growth_dashboard.html`

Purpose:
- Compare absolute revenue trends by company
- Normalize growth with a 2019 revenue index
- Review annual YoY growth patterns
- Rank companies by 2019-2024 revenue CAGR

Best used for:
- Executive growth review
- Identifying companies with durable multi-year expansion
- Separating scale leaders from growth leaders

### 2. Advanced Profitability Dashboard

File: `advanced_profitability_dashboard.html`

Purpose:
- Track profit margin trends over time
- Compare gross, EBITDA, and net profit margins
- Evaluate EBITDA margin versus free cash flow margin
- Review profit margin heatmaps by company and fiscal year

Best used for:
- Profitability analysis
- Cash conversion review
- Margin resilience comparison

### 3. Growth and Profitability Quadrant Matrix

File: `growth_profitability_quadrant_matrix.html`

Purpose:
- Segment companies into growth/profitability quadrants
- Compare revenue CAGR against latest-year profit margin
- Size companies by market capitalization
- Include cash flow and R&D intensity in hover details

Best used for:
- Portfolio positioning
- Strategy storytelling
- Analyst presentations

### 4. Margin Decomposition Dashboard

File: `margin_decomposition_dashboard.html`

Purpose:
- Compare revenue, gross profit, operating income, and net income
- Analyze free cash flow margin versus R&D intensity
- Highlight margin quality relative to reinvestment levels

Best used for:
- Financial statement walkthroughs
- Operating leverage analysis
- Innovation spend versus cash generation review

## Regeneration

Run this command from the project root:

```powershell
python scripts\advanced_plotly_visualizations.py
```

Or regenerate all project outputs:

```powershell
python scripts\run_pipeline.py
```

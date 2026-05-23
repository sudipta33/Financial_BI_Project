"""Advanced analytics outputs: forecasting, correlations, rankings, insights."""

from __future__ import annotations

import numpy as np
import pandas as pd

from config import END_YEAR, OUTPUT_FILES
from logger import get_logger

logger = get_logger(__name__)


def forecast_revenue(kpi_data: pd.DataFrame, periods: int = 3) -> pd.DataFrame:
    """Forecast revenue with a simple linear trend model for executive planning."""
    rows = []
    future_years = range(END_YEAR + 1, END_YEAR + periods + 1)

    for ticker, group in kpi_data.groupby("ticker"):
        group = group.sort_values("fiscal_year")
        x = group["fiscal_year"].to_numpy()
        y = group["revenue"].to_numpy()
        slope, intercept = np.polyfit(x, y, deg=1)
        residuals = y - (slope * x + intercept)
        mape = np.mean(np.abs(residuals / np.where(y == 0, np.nan, y)))

        for year in future_years:
            forecast = max(slope * year + intercept, 0)
            rows.append(
                {
                    "ticker": ticker,
                    "fiscal_year": year,
                    "forecast_revenue": round(float(forecast), 2),
                    "trend_slope": round(float(slope), 2),
                    "model": "linear_trend",
                    "historical_mape": round(float(mape), 4),
                }
            )

    forecast = pd.DataFrame(rows)
    forecast.to_csv(OUTPUT_FILES["forecast"], index=False)
    logger.info("Saved revenue forecast to %s", OUTPUT_FILES["forecast"])
    return forecast


def calculate_correlation_matrix(kpi_data: pd.DataFrame) -> pd.DataFrame:
    """Calculate KPI correlations for strategy and dashboard heatmaps."""
    metrics = [
        "revenue",
        "revenue_growth_pct",
        "profit_margin",
        "ebitda_margin",
        "rd_intensity",
        "free_cash_flow_margin",
        "debt_to_equity_ratio",
        "market_cap",
        "stock_return_pct",
    ]
    correlation = kpi_data[metrics].corr(numeric_only=True).round(4)
    correlation.to_csv(OUTPUT_FILES["correlation"])
    logger.info("Saved correlation matrix to %s", OUTPUT_FILES["correlation"])
    return correlation


def rank_top_performers(kpi_data: pd.DataFrame) -> pd.DataFrame:
    """Rank companies using latest-year growth, profitability, FCF, and market value."""
    latest_year = kpi_data["fiscal_year"].max()
    latest = kpi_data[kpi_data["fiscal_year"] == latest_year].copy()

    score_columns = {
        "revenue_cagr": 0.25,
        "profit_margin": 0.25,
        "free_cash_flow_margin": 0.20,
        "market_cap_growth_pct": 0.15,
        "rd_efficiency_ratio": 0.15,
    }

    latest["composite_score"] = 0.0
    for column, weight in score_columns.items():
        latest["composite_score"] += latest[column].rank(pct=True, ascending=True) * weight

    ranking = latest[
        [
            "ticker",
            "display_name",
            "fiscal_year",
            "revenue",
            "revenue_cagr",
            "profit_margin",
            "free_cash_flow_margin",
            "market_cap",
            "composite_score",
        ]
    ].sort_values("composite_score", ascending=False)
    ranking["rank"] = range(1, len(ranking) + 1)
    ranking.to_csv(OUTPUT_FILES["ranking"], index=False)
    logger.info("Saved top performer ranking to %s", OUTPUT_FILES["ranking"])
    return ranking


def generate_business_insights(kpi_data: pd.DataFrame, ranking: pd.DataFrame) -> str:
    """Create rule-based executive insights suitable for a report page."""
    latest_year = int(kpi_data["fiscal_year"].max())
    latest = kpi_data[kpi_data["fiscal_year"] == latest_year]
    previous = kpi_data[kpi_data["fiscal_year"] == latest_year - 1]

    revenue_leader = latest.sort_values("revenue", ascending=False).iloc[0]
    margin_leader = latest.sort_values("profit_margin", ascending=False).iloc[0]
    fcf_leader = latest.sort_values("free_cash_flow_margin", ascending=False).iloc[0]
    rd_leader = latest.sort_values("rd_intensity", ascending=False).iloc[0]
    top_ranked = ranking.iloc[0]
    portfolio_revenue_growth = (
        latest["revenue"].sum() / previous["revenue"].sum() - 1 if not previous.empty else np.nan
    )

    text = f"""# Business Insights

## Executive Summary
- The analyzed portfolio generated ${latest["revenue"].sum():,.2f}B in {latest_year} revenue, with YoY growth of {portfolio_revenue_growth:.1%}.
- {revenue_leader["display_name"]} led absolute revenue at ${revenue_leader["revenue"]:,.2f}B.
- {margin_leader["display_name"]} delivered the strongest net profit margin at {margin_leader["profit_margin"]:.1%}.
- {fcf_leader["display_name"]} produced the highest free cash flow margin at {fcf_leader["free_cash_flow_margin"]:.1%}.
- {rd_leader["display_name"]} had the highest R&D intensity at {rd_leader["rd_intensity"]:.1%}, signaling the strongest reinvestment profile.
- The composite top performer was {top_ranked["display_name"]}, based on growth, margin quality, cash generation, market-cap growth, and R&D efficiency.

## Recommendations
- Prioritize companies combining durable revenue CAGR with expanding cash flow margin.
- Monitor R&D intensity alongside gross margin to identify innovation spend that converts into scalable economics.
- Use the market-cap and stock-return pages to separate operating performance from valuation expansion.
- Treat negative or unusually low free cash flow margin as a drill-down trigger before making portfolio conclusions.
"""
    OUTPUT_FILES["insights"].parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILES["insights"].write_text(text, encoding="utf-8")
    logger.info("Saved executive insights to %s", OUTPUT_FILES["insights"])
    return text

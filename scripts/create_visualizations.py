"""Generate sample portfolio charts for reports and dashboard mockups."""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px

from config import IMAGES_DIR, OUTPUT_FILES
from logger import get_logger

logger = get_logger(__name__)


def _format_axis_billions(axis) -> None:
    axis.set_ylabel("USD billions")
    axis.grid(axis="y", alpha=0.25)


def create_sample_charts() -> None:
    """Create static PNG and interactive HTML charts from processed KPI data."""
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    kpis = pd.read_csv(OUTPUT_FILES["kpi_summary"])
    latest_year = int(kpis["fiscal_year"].max())
    latest = kpis[kpis["fiscal_year"] == latest_year].sort_values("revenue", ascending=False)

    plt.style.use("seaborn-v0_8-whitegrid")

    revenue_pivot = kpis.pivot(index="fiscal_year", columns="ticker", values="revenue")
    fig, ax = plt.subplots(figsize=(12, 7))
    revenue_pivot.plot(ax=ax, linewidth=2.2)
    ax.set_title("Revenue Trends by Company, 2019-2024", fontsize=15, weight="bold")
    ax.set_xlabel("Fiscal Year")
    _format_axis_billions(ax)
    ax.legend(title="Ticker", ncol=4, frameon=False)
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "revenue_trends.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(latest["ticker"], latest["profit_margin"] * 100, color="#2f80ed")
    ax.set_title(f"Profit Margin Comparison, {latest_year}", fontsize=15, weight="bold")
    ax.set_xlabel("Company")
    ax.set_ylabel("Profit margin %")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "profit_margin_comparison.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(latest["ticker"], latest["market_cap"], color="#27ae60")
    ax.set_title(f"Market Capitalization by Company, {latest_year}", fontsize=15, weight="bold")
    ax.set_xlabel("Company")
    _format_axis_billions(ax)
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "market_cap_comparison.png", dpi=160)
    plt.close(fig)

    heatmap = kpis.pivot(index="display_name", columns="fiscal_year", values="rd_efficiency_ratio")
    fig, ax = plt.subplots(figsize=(10, 6))
    image = ax.imshow(heatmap, aspect="auto", cmap="YlGnBu")
    ax.set_title("R&D Efficiency Ratio Heatmap", fontsize=15, weight="bold")
    ax.set_xticks(range(len(heatmap.columns)), labels=heatmap.columns)
    ax.set_yticks(range(len(heatmap.index)), labels=heatmap.index)
    fig.colorbar(image, ax=ax, label="Gross profit / R&D expense")
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "rd_efficiency_heatmap.png", dpi=160)
    plt.close(fig)

    stock_fig = px.line(
        kpis,
        x="fiscal_year",
        y="stock_price",
        color="ticker",
        markers=True,
        title="Stock Price Trends, 2019-2024",
        labels={"fiscal_year": "Fiscal Year", "stock_price": "Stock Price"},
    )
    stock_fig.write_html(IMAGES_DIR / "stock_price_trends.html")

    scatter_fig = px.scatter(
        latest,
        x="revenue_cagr",
        y="profit_margin",
        size="market_cap",
        color="ticker",
        hover_name="display_name",
        title=f"Growth vs Profitability, {latest_year}",
        labels={
            "revenue_cagr": "Revenue CAGR",
            "profit_margin": "Profit Margin",
            "market_cap": "Market Cap",
        },
    )
    scatter_fig.write_html(IMAGES_DIR / "growth_profitability_scatter.html")

    logger.info("Generated sample charts in %s", IMAGES_DIR)


if __name__ == "__main__":
    create_sample_charts()

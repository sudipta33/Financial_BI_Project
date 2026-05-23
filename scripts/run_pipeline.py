"""Run the complete financial data engineering and BI preparation pipeline."""

from __future__ import annotations

import pandas as pd

from advanced_analytics import (
    calculate_correlation_matrix,
    forecast_revenue,
    generate_business_insights,
    rank_top_performers,
)
from advanced_plotly_visualizations import create_advanced_plotly_visualizations
from clean_transform import build_dim_company, build_dim_date, build_fact_financials, clean_financial_data
from config import OUTPUT_FILES, PROCESSED_DIR
from create_visualizations import create_sample_charts
from fetch_financial_data import collect_financial_data
from kpi_engineering import calculate_kpis
from logger import get_logger

logger = get_logger(__name__)


def export_star_schema(
    fact_financials: pd.DataFrame,
    dim_company: pd.DataFrame,
    dim_date: pd.DataFrame,
    kpi_data: pd.DataFrame,
    forecast: pd.DataFrame,
    correlation: pd.DataFrame,
    ranking: pd.DataFrame,
) -> None:
    """Persist CSV and Excel outputs for Power BI, Tableau, and Excel."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    fact_financials.to_csv(OUTPUT_FILES["fact_financials"], index=False)
    dim_company.to_csv(OUTPUT_FILES["dim_company"], index=False)
    dim_date.to_csv(OUTPUT_FILES["dim_date"], index=False)

    try:
        with pd.ExcelWriter(OUTPUT_FILES["excel_model"], engine="openpyxl") as writer:
            fact_financials.to_excel(writer, sheet_name="fact_financials", index=False)
            dim_company.to_excel(writer, sheet_name="dim_company", index=False)
            dim_date.to_excel(writer, sheet_name="dim_date", index=False)
            kpi_data.to_excel(writer, sheet_name="financial_kpis", index=False)
            forecast.to_excel(writer, sheet_name="revenue_forecast", index=False)
            correlation.to_excel(writer, sheet_name="correlation_matrix")
            ranking.to_excel(writer, sheet_name="top_performer_ranking", index=False)
    except ImportError:
        logger.warning("openpyxl is not installed; skipped Excel export")


def run_pipeline() -> None:
    """Execute the end-to-end pipeline."""
    raw_data = collect_financial_data(use_fallback=True)
    clean_data = clean_financial_data(raw_data)
    fact_financials = build_fact_financials(clean_data)
    dim_company = build_dim_company(clean_data)
    dim_date = build_dim_date()
    kpi_data = calculate_kpis(clean_data)
    forecast = forecast_revenue(kpi_data)
    correlation = calculate_correlation_matrix(kpi_data)
    ranking = rank_top_performers(kpi_data)
    generate_business_insights(kpi_data, ranking)
    create_sample_charts()
    create_advanced_plotly_visualizations()

    export_star_schema(
        fact_financials=fact_financials,
        dim_company=dim_company,
        dim_date=dim_date,
        kpi_data=kpi_data,
        forecast=forecast,
        correlation=correlation,
        ranking=ranking,
    )
    logger.info("Pipeline complete. Outputs are in %s", PROCESSED_DIR)


if __name__ == "__main__":
    run_pipeline()

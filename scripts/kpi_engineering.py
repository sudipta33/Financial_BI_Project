"""KPI calculations for financial analysis and BI dashboards."""

from __future__ import annotations

import numpy as np
import pandas as pd

from config import OUTPUT_FILES
from logger import get_logger

logger = get_logger(__name__)


def _safe_divide(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    denominator = denominator.replace({0: np.nan})
    return numerator / denominator


def calculate_kpis(clean_data: pd.DataFrame) -> pd.DataFrame:
    """Create portfolio-grade annual financial KPIs."""
    data = clean_data.sort_values(["ticker", "fiscal_year"]).copy()

    data["revenue_growth_pct"] = data.groupby("ticker")["revenue"].pct_change()
    data["yoy_growth_pct"] = data["revenue_growth_pct"]
    data["gross_margin"] = _safe_divide(data["gross_profit"], data["revenue"])
    data["profit_margin"] = _safe_divide(data["net_income"], data["revenue"])
    data["operating_margin"] = _safe_divide(data["operating_income"], data["revenue"])
    data["ebitda_margin"] = _safe_divide(data["ebitda"], data["revenue"])
    data["rd_efficiency_ratio"] = _safe_divide(data["gross_profit"], data["rd_expense"])
    data["rd_intensity"] = _safe_divide(data["rd_expense"], data["revenue"])
    data["eps_growth_pct"] = data.groupby("ticker")["eps"].pct_change()
    data["debt_to_equity_ratio"] = _safe_divide(data["total_liabilities"], data["equity"])
    data["free_cash_flow_margin"] = _safe_divide(data["free_cash_flow"], data["revenue"])
    data["market_cap_growth_pct"] = data.groupby("ticker")["market_cap"].pct_change()
    data["stock_return_pct"] = data.groupby("ticker")["stock_price"].pct_change()

    first_last = data.groupby("ticker")["revenue"].agg(["first", "last"])
    years_elapsed = data.groupby("ticker")["fiscal_year"].agg(lambda years: years.max() - years.min())
    cagr = (first_last["last"] / first_last["first"]) ** (1 / years_elapsed) - 1
    data["revenue_cagr"] = data["ticker"].map(cagr)

    data["shareholder_value_score"] = (
        data["revenue_growth_pct"].fillna(0).rank(pct=True)
        + data["profit_margin"].fillna(0).rank(pct=True)
        + data["free_cash_flow_margin"].fillna(0).rank(pct=True)
        + data["stock_return_pct"].fillna(0).rank(pct=True)
    ) / 4

    data.to_csv(OUTPUT_FILES["kpi_summary"], index=False)
    logger.info("Saved KPI dataset to %s", OUTPUT_FILES["kpi_summary"])
    return data

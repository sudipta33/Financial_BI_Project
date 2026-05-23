"""Cleaning and dimensional modeling for the financial BI project."""

from __future__ import annotations

import numpy as np
import pandas as pd

from config import COMPANIES, OUTPUT_FILES, PROCESSED_DIR, YEARS
from logger import get_logger
from sample_data import build_sample_financials

logger = get_logger(__name__)

NUMERIC_COLUMNS = [
    "revenue",
    "gross_profit",
    "net_income",
    "operating_income",
    "ebitda",
    "rd_expense",
    "eps",
    "free_cash_flow",
    "market_cap",
    "stock_price",
    "total_assets",
    "total_liabilities",
]


def clean_financial_data(raw_data: pd.DataFrame) -> pd.DataFrame:
    """Standardize, deduplicate, and fill annual financial records."""
    data = raw_data.copy()
    data.columns = [col.strip().lower() for col in data.columns]

    data["ticker"] = data["ticker"].str.upper().str.strip()
    data = data[data["ticker"].isin(COMPANIES.keys())]
    data["fiscal_year"] = pd.to_numeric(data["fiscal_year"], errors="coerce").astype("Int64")
    data = data[data["fiscal_year"].isin(YEARS)]
    data["fiscal_year_end"] = pd.to_datetime(data["fiscal_year_end"], errors="coerce")

    for column in NUMERIC_COLUMNS:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    data = data.sort_values(["ticker", "fiscal_year"]).drop_duplicates(
        subset=["ticker", "fiscal_year"], keep="last"
    )

    fallback = build_sample_financials()
    fallback.columns = [col.strip().lower() for col in fallback.columns]
    fallback["fiscal_year"] = fallback["fiscal_year"].astype("Int64")
    fallback = fallback.set_index(["ticker", "fiscal_year"])
    data = data.set_index(["ticker", "fiscal_year"])
    fallback_fill_count = pd.Series(0, index=data.index, dtype="int64")

    for column in NUMERIC_COLUMNS:
        missing_before = data[column].isna()
        data[column] = data[column].combine_first(fallback[column])
        fallback_fill_count += (missing_before & data[column].notna()).astype("int64")

    data["fallback_fill_count"] = fallback_fill_count
    data = data.reset_index()

    for column in NUMERIC_COLUMNS:
        data[column] = data.groupby("ticker", group_keys=False)[column].apply(
            lambda series: series.interpolate(limit_direction="both")
        )
        data[column] = data[column].fillna(data.groupby("ticker")[column].transform("median"))

    data["equity"] = data["total_assets"] - data["total_liabilities"]
    data["data_quality_flag"] = np.select(
        [
            data[NUMERIC_COLUMNS].isna().any(axis=1),
            data["fallback_fill_count"] > 0,
        ],
        ["review", "fallback_enriched"],
        default="ok",
    )
    data["fiscal_year_end"] = data["fiscal_year_end"].dt.strftime("%Y-%m-%d")

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    data.to_csv(OUTPUT_FILES["clean_financials"], index=False)
    logger.info("Saved cleaned data to %s", OUTPUT_FILES["clean_financials"])
    return data


def build_dim_company(clean_data: pd.DataFrame) -> pd.DataFrame:
    """Create the company dimension table."""
    return (
        clean_data[
            ["ticker", "company_name", "display_name", "sector", "industry", "exchange"]
        ]
        .drop_duplicates()
        .sort_values("ticker")
        .reset_index(drop=True)
    )


def build_dim_date() -> pd.DataFrame:
    """Create a compact yearly date dimension for Power BI and Tableau."""
    rows = []
    for year in YEARS:
        rows.append(
            {
                "date_key": int(f"{year}1231"),
                "fiscal_year": year,
                "fiscal_year_end": f"{year}-12-31",
                "year_label": f"FY {year}",
                "period_type": "Annual",
            }
        )
    return pd.DataFrame(rows)


def build_fact_financials(clean_data: pd.DataFrame) -> pd.DataFrame:
    """Create a star-schema fact table with surrogate date keys."""
    fact = clean_data.copy()
    fact["date_key"] = fact["fiscal_year"].astype(int) * 10000 + 1231
    return fact[
        [
            "ticker",
            "date_key",
            "fiscal_year",
            "revenue",
            "gross_profit",
            "net_income",
            "operating_income",
            "ebitda",
            "rd_expense",
            "eps",
            "free_cash_flow",
            "market_cap",
            "stock_price",
            "total_assets",
            "total_liabilities",
            "equity",
            "source",
            "data_quality_flag",
        ]
    ]

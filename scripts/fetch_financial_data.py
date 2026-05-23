"""Fetch annual financial data from yfinance with an offline fallback."""

from __future__ import annotations

import math
from typing import Iterable

import numpy as np
import pandas as pd

from config import COMPANIES, END_YEAR, FINANCIAL_ALIASES, OUTPUT_FILES, RAW_DIR, START_YEAR
from logger import get_logger
from sample_data import build_sample_financials

logger = get_logger(__name__)


def _to_billions(value: float | int | None) -> float:
    if value is None or pd.isna(value):
        return np.nan
    return float(value) / 1_000_000_000


def _statement_value(statement: pd.DataFrame, aliases: Iterable[str], year: int) -> float:
    """Find a line item value in a yfinance statement for a fiscal year."""
    if statement is None or statement.empty:
        return np.nan

    matching_columns = []
    for column in statement.columns:
        try:
            if pd.Timestamp(column).year == year:
                matching_columns.append(column)
        except (TypeError, ValueError):
            continue

    if not matching_columns:
        return np.nan

    for alias in aliases:
        if alias in statement.index:
            value = statement.loc[alias, matching_columns[0]]
            return float(value) if pd.notna(value) else np.nan
    return np.nan


def _year_end_prices(ticker_obj, ticker: str) -> pd.DataFrame:
    """Return last available closing price for each calendar year."""
    try:
        history = ticker_obj.history(
            start=f"{START_YEAR}-01-01",
            end=f"{END_YEAR + 1}-01-10",
            interval="1d",
            auto_adjust=False,
        )
    except Exception as exc:
        logger.warning("Could not fetch stock history for %s: %s", ticker, exc)
        return pd.DataFrame(columns=["fiscal_year", "stock_price"])

    if history.empty or "Close" not in history:
        return pd.DataFrame(columns=["fiscal_year", "stock_price"])

    prices = history.reset_index()
    prices["fiscal_year"] = pd.to_datetime(prices["Date"]).dt.year
    prices = prices[prices["fiscal_year"].between(START_YEAR, END_YEAR)]
    return (
        prices.sort_values("Date")
        .groupby("fiscal_year", as_index=False)
        .tail(1)[["fiscal_year", "Close"]]
        .rename(columns={"Close": "stock_price"})
    )


def _safe_current_shares(ticker_obj) -> float:
    """Get current shares outstanding as a market-cap fallback."""
    try:
        shares = ticker_obj.fast_info.get("shares", np.nan)
    except Exception:
        shares = np.nan
    if shares is None or (isinstance(shares, float) and math.isnan(shares)):
        try:
            shares = ticker_obj.info.get("sharesOutstanding", np.nan)
        except Exception:
            shares = np.nan
    return float(shares) if pd.notna(shares) else np.nan


def fetch_yfinance_financials() -> pd.DataFrame:
    """Collect annual financial statements and market data from yfinance."""
    try:
        import yfinance as yf
    except ImportError as exc:
        raise RuntimeError("yfinance is not installed") from exc

    rows = []
    for ticker, metadata in COMPANIES.items():
        logger.info("Fetching yfinance data for %s", ticker)
        ticker_obj = yf.Ticker(ticker)

        try:
            income_stmt = ticker_obj.income_stmt
            balance_sheet = ticker_obj.balance_sheet
            cash_flow = ticker_obj.cashflow
        except Exception as exc:
            logger.warning("Financial statement fetch failed for %s: %s", ticker, exc)
            continue

        price_df = _year_end_prices(ticker_obj, ticker)
        shares_outstanding = _safe_current_shares(ticker_obj)

        for year in range(START_YEAR, END_YEAR + 1):
            stock_price = np.nan
            if not price_df.empty:
                values = price_df.loc[price_df["fiscal_year"] == year, "stock_price"]
                stock_price = float(values.iloc[0]) if not values.empty else np.nan

            row = {
                "ticker": ticker,
                "company_name": metadata["company_name"],
                "display_name": metadata["display_name"],
                "sector": metadata["sector"],
                "industry": metadata["industry"],
                "exchange": metadata["exchange"],
                "fiscal_year": year,
                "fiscal_year_end": f"{year}-12-31",
                "source": "yfinance",
                "stock_price": stock_price,
                "market_cap": _to_billions(stock_price * shares_outstanding)
                if pd.notna(stock_price) and pd.notna(shares_outstanding)
                else np.nan,
            }

            for metric, aliases in FINANCIAL_ALIASES.items():
                statement = cash_flow if metric == "free_cash_flow" else income_stmt
                if metric in {"total_assets", "total_liabilities"}:
                    statement = balance_sheet
                value = _statement_value(statement, aliases, year)
                row[metric] = value if metric == "eps" else _to_billions(value)

            rows.append(row)

    data = pd.DataFrame(rows)
    if data.empty:
        raise RuntimeError("No yfinance rows were collected")
    return data


def collect_financial_data(use_fallback: bool = True) -> pd.DataFrame:
    """Collect raw financial data and persist it to data/raw."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    try:
        data = fetch_yfinance_financials()
        completeness = data.drop(columns=["source"], errors="ignore").notna().mean().mean()
        if completeness < 0.65:
            raise RuntimeError(f"yfinance completeness too low: {completeness:.1%}")
    except Exception as exc:
        if not use_fallback:
            raise
        logger.warning("Using offline fallback dataset because live fetch failed: %s", exc)
        data = build_sample_financials()

    data.to_csv(OUTPUT_FILES["raw_financials"], index=False)
    logger.info("Saved raw annual data to %s", OUTPUT_FILES["raw_financials"])
    return data


if __name__ == "__main__":
    collect_financial_data()

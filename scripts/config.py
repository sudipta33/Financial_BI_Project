"""Project configuration for the S&P 500 technology sector BI pipeline."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
REPORTS_DIR = PROJECT_ROOT / "reports"
IMAGES_DIR = PROJECT_ROOT / "images"

START_YEAR = 2019
END_YEAR = 2024
YEARS = list(range(START_YEAR, END_YEAR + 1))

COMPANIES = {
    "AAPL": {
        "company_name": "Apple Inc.",
        "display_name": "Apple",
        "sector": "Information Technology",
        "industry": "Consumer Electronics",
        "exchange": "NASDAQ",
    },
    "MSFT": {
        "company_name": "Microsoft Corporation",
        "display_name": "Microsoft",
        "sector": "Information Technology",
        "industry": "Software - Infrastructure",
        "exchange": "NASDAQ",
    },
    "NVDA": {
        "company_name": "NVIDIA Corporation",
        "display_name": "NVIDIA",
        "sector": "Information Technology",
        "industry": "Semiconductors",
        "exchange": "NASDAQ",
    },
    "AMZN": {
        "company_name": "Amazon.com, Inc.",
        "display_name": "Amazon",
        "sector": "Consumer Discretionary",
        "industry": "Internet Retail",
        "exchange": "NASDAQ",
    },
    "GOOGL": {
        "company_name": "Alphabet Inc.",
        "display_name": "Alphabet",
        "sector": "Communication Services",
        "industry": "Internet Content & Information",
        "exchange": "NASDAQ",
    },
    "META": {
        "company_name": "Meta Platforms, Inc.",
        "display_name": "Meta Platforms",
        "sector": "Communication Services",
        "industry": "Internet Content & Information",
        "exchange": "NASDAQ",
    },
    "ADBE": {
        "company_name": "Adobe Inc.",
        "display_name": "Adobe",
        "sector": "Information Technology",
        "industry": "Software - Application",
        "exchange": "NASDAQ",
    },
    "CRM": {
        "company_name": "Salesforce, Inc.",
        "display_name": "Salesforce",
        "sector": "Information Technology",
        "industry": "Software - Application",
        "exchange": "NYSE",
    },
}

FINANCIAL_ALIASES = {
    "revenue": ["Total Revenue", "Revenue"],
    "gross_profit": ["Gross Profit"],
    "net_income": ["Net Income", "Net Income Common Stockholders"],
    "operating_income": ["Operating Income", "Operating Income or Loss"],
    "ebitda": ["EBITDA", "Normalized EBITDA"],
    "rd_expense": ["Research And Development", "Research Development"],
    "eps": ["Diluted EPS", "Basic EPS"],
    "free_cash_flow": ["Free Cash Flow"],
    "total_assets": ["Total Assets"],
    "total_liabilities": [
        "Total Liabilities Net Minority Interest",
        "Total Liab",
        "Total Liabilities",
    ],
}

OUTPUT_FILES = {
    "raw_financials": RAW_DIR / "annual_financials_raw.csv",
    "clean_financials": PROCESSED_DIR / "annual_financials_clean.csv",
    "fact_financials": PROCESSED_DIR / "fact_financials.csv",
    "dim_company": PROCESSED_DIR / "dim_company.csv",
    "dim_date": PROCESSED_DIR / "dim_date.csv",
    "kpi_summary": PROCESSED_DIR / "financial_kpis.csv",
    "forecast": PROCESSED_DIR / "revenue_forecast.csv",
    "correlation": PROCESSED_DIR / "correlation_matrix.csv",
    "ranking": PROCESSED_DIR / "top_performer_ranking.csv",
    "excel_model": PROCESSED_DIR / "sp500_tech_financial_bi_model.xlsx",
    "insights": REPORTS_DIR / "business_insights.md",
}

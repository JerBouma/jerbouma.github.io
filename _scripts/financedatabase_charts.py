"""Builds the data behind the interactive charts on /projects/financedatabase.

Runs the same Finance Database calls as the examples on that page, then loads
the Dutch semiconductor companies from those examples into the Finance Toolkit,
and writes the results to assets/data/financedatabase-charts.json, which the
page draws with ECharts. Rerun it to refresh the charts:

    pip install "financetoolkit>=2.5.0"
    FINANCIAL_MODELING_PREP_KEY=... python _scripts/financedatabase_charts.py

The Finance Database needs no key. The Finance Toolkit charts (cumulative
returns and profitability ratios) read the Financial Modeling Prep key from
the environment (FINANCIAL_MODELING_PREP_KEY, or FINANCIAL_MODELING_PREP_API_KEY);
without one the Toolkit falls back to Yahoo Finance, which covers the last
five years of financial statements.
"""

import json
import logging
import os
import warnings
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

OUTPUT = Path(__file__).resolve().parent.parent / "assets" / "data" / "financedatabase-charts.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY") or os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")
TICKERS = {"ASM.AS": "ASM International", "ASML.AS": "ASML", "BESI.AS": "BE Semiconductor Industries"}
RATIOS = [
    "Net Profit Margin",
    "Income Before Tax Profit Margin",
    "Effective Tax Rate",
    "Return on Assets",
    "Return on Equity",
    "Return on Invested Capital",
]


def values(series: pd.Series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def day(value) -> pd.Timestamp:
    """A daily index value (a Period or a date) as a timestamp."""
    return pd.Timestamp(value.start_time if isinstance(value, pd.Period) else value)


def counts(series: pd.Series, title: str, name: str) -> dict:
    """A ranking of category counts as a horizontal bar chart, largest on top."""
    ranked = series.dropna().value_counts()
    return {
        "type": "hbar",
        "title": title,
        "x": [str(v) for v in ranked.index],
        "series": [{"name": name, "data": [int(v) for v in ranked]}],
        "format": "amount",
    }


def database_charts() -> dict:
    charts = {}

    discovery = Discovery()
    charts["sectors"] = counts(discovery.get_stock_list()["Sector"], "Actively listed equities per sector", "Equities")

    dutch = discovery.get_stock_list(sector="Financials", country="Netherlands", primary_only=True)
    charts["options"] = counts(
        dutch["Industry"].dropna(), "Financial companies in the Netherlands per industry", "Companies"
    )

    etfs = discovery.get_etf_list()
    charts["etfs"] = counts(etfs["Category Group"], "Actively listed ETFs per category group", "ETFs")
    return charts


def toolkit_charts() -> tuple[dict, str]:
    """The Dutch semiconductor companies from the page's example, loaded into the Finance Toolkit."""
    semiconductors = Discovery().get_stock_list(
        country="Netherlands", industry="Semiconductors & Chip Equipment", exchange="Euronext Amsterdam"
    )
    toolkit = Toolkit(semiconductors.index.to_list(), api_key=API_KEY, progress_bar=False)

    # daily cumulative returns, as in the page's table, up to the last full
    # trading day (today's session may still be running) with a benchmark close
    daily = toolkit.get_historical_data()["Cumulative Return"].dropna(subset=["Benchmark"])
    daily = daily[[day(d).date() < date.today() for d in daily.index]]
    names = {**TICKERS, "Benchmark": "S&P 500"}
    charts = {
        "toolkit": {
            "type": "line",
            "title": "Cumulative return (1 = start)",
            "x": [day(d).strftime("%Y-%m-%d") for d in daily.index],
            "series": [{"name": names[column], "data": values(daily[column])} for column in names if column in daily],
            "format": "multiple",
        }
    }

    ratios = toolkit.ratios.collect_profitability_ratios().loc["ASML.AS"]
    ratios = ratios.loc[RATIOS]
    charts["ratios"] = {
        "type": "kpis",
        "title": "Profitability ratios for ASML, fiscal years",
        "x": RATIOS,
        "series": [{"name": str(year), "data": values(ratios[year])} for year in ratios.columns],
        "format": "percent",
    }
    return charts, charts["toolkit"]["x"][-1]


def main() -> None:
    charts = database_charts()
    toolkit, last_day = toolkit_charts()
    charts.update(toolkit)

    payload = {"generated": date.today().isoformat(), "market_data_until": last_day, "charts": charts}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, separators=(",", ":")))
    print(f"Wrote {len(charts)} charts to {OUTPUT} ({OUTPUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()

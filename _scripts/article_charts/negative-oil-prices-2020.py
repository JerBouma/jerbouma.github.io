"""The charts of /articles/negative-oil-prices-2020.

Writes assets/data/article-charts/negative-oil-prices-2020.json and nothing else.
The daily futures and fund prices need a FinancialModelingPrep key in the environment; the
World Bank's monthly prices come through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/negative-oil-prices-2020.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "negative-oil-prices-2020"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

# the settlement price of the May 2020 contract on 20 April 2020 (CFTC interim staff report)
SETTLEMENT = -37.63

FUTURES_SOURCE = "NYMEX and ICE front-month futures, daily prices via FinancialModelingPrep"
FUND_SOURCE = "NYSE Arca, daily closes of the United States Oil Fund via FinancialModelingPrep"
WORLD_BANK_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def charts() -> dict:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}

    toolkit = Toolkit(["CLUSD", "BZUSD", "USO"], api_key=API_KEY, start_date="2000-08-23", end_date="2020-12-31", benchmark_ticker=None, progress_bar=False)
    history = toolkit.get_historical_data()
    close = history["Close"].astype(float)
    low = history["Low"].astype(float)
    close.index = close.index.astype(str)
    low.index = low.index.astype(str)

    # the vendor's close of 20 April 2020 repeats the opening price: use the settlement price
    close.loc["2020-04-20", "CLUSD"] = SETTLEMENT

    # 1. the front-month WTI contract, March to May 2020
    daily = pd.DataFrame({"close": close["CLUSD"], "low": low["CLUSD"]}).loc["2020-03-02":"2020-05-29"]
    out["nop-daily"] = chart(
        "line", "WTI crude oil, front-month futures contract", daily, {"close": "Close", "low": "Low of the day"}, "price", 2,
        subtitle="Daily close and lowest trade of the day of the nearest NYMEX contract, US dollars per barrel, 2 March to 29 May 2020",
        note=[
            "The series follows the contract nearest to delivery: the May 2020 contract until its last trading day, 21 April, and the June contract from 22 April.",
            "For 20 April the data vendor repeats the opening price of $17.73 as the close. I replaced it with the exchange's settlement price of -$37.63. The low of -$40.32 is the vendor's and matches the figure of the US Energy Information Administration.",
        ],
        source=FUTURES_SOURCE)

    # 2. the monthly averages of three benchmarks, in 2019 and 2020 and up to December 2025
    economics = Economics(start_date="2010-01-01", end_date="2025-12-31")
    monthly = economics.get_commodity_prices(commodity=["Crude oil WTI", "Crude oil Brent", "Crude oil Dubai"], rounding=2).astype(float)
    monthly.index = monthly.index.astype(str)
    benchmarks = {"Crude oil Brent": "Brent", "Crude oil Dubai": "Dubai", "Crude oil WTI": "WTI"}
    out["nop-monthly"] = {
        "type": "tabs",
        "title": "Crude oil benchmarks",
        "subtitle": "Monthly average spot price of Brent, Dubai and West Texas Intermediate, US dollars per barrel, January 2019 to December 2020 and January 2019 to December 2025",
        "note": [
            "A monthly average takes every trading day of the month together, so the negative price of 20 April 2020 is one of about 21 days in the April figure for WTI.",
        ],
        "source": WORLD_BANK_SOURCE,
        "tabs": [
            tab("2019 to 2020", chart("line", "Crude oil benchmarks", monthly.loc["2019-01":"2020-12"], benchmarks, "price", 2)),
            tab("2019 to 2025", chart("line", "Crude oil benchmarks", monthly.loc["2019-01":"2025-12"], benchmarks, "price", 2)),
        ],
    }

    # 3. WTI next to Brent, daily
    both = pd.DataFrame({"wti": close["CLUSD"], "brent": close["BZUSD"]}).dropna().loc["2020-01-02":"2020-06-30"]
    both["gap"] = both["wti"] - both["brent"]
    out["nop-brent"] = {
        "type": "tabs",
        "title": "WTI and Brent crude oil futures",
        "subtitle": "Daily close of the front-month contracts and the difference between them, US dollars per barrel, 2 January to 30 June 2020",
        "note": [
            "Both series follow the contract nearest to delivery. The two don't expire on the same day: on 20 and 21 April 2020 the WTI series is the May contract and the Brent series the June contract.",
            "The WTI close of 20 April 2020 is the exchange's settlement price of -$37.63.",
        ],
        "source": FUTURES_SOURCE,
        "tabs": [
            tab("Prices", chart("line", "WTI and Brent, daily close", both, {"brent": "Brent", "wti": "WTI"}, "price", 2)),
            tab("WTI minus Brent", chart("bar", "WTI minus Brent", both, {"gap": "WTI minus Brent"}, "price", 2)),
        ],
    }

    # 4. the futures price and the fund that holds the futures
    fund = pd.DataFrame({"wti": close["CLUSD"], "fund": close["USO"]}).dropna().loc["2019-12-31":"2020-12-31"]
    fund = fund / fund.loc["2019-12-31"] * 100
    out["nop-fund"] = chart(
        "line", "WTI futures price and the United States Oil Fund", fund, {"wti": "Front-month WTI", "fund": "Oil fund"}, "number", 2,
        subtitle="Daily close, 31 December 2019 = 100, to 31 December 2020",
        note=[
            "The front-month series is a chain of contracts and no position earns it: on 21 April 2020 it is the May contract at $10.01 and on 22 April the June contract at $13.78. The fund's closes are adjusted for share splits.",
            "On 20 April 2020 the front-month line is at -61.6, the settlement price of -$37.63 against $61.06 at the end of 2019.",
        ],
        source=f"{FUTURES_SOURCE}; {FUND_SOURCE}")

    # 5. the gap between WTI and Brent since 2010
    gap = (monthly["Crude oil WTI"] - monthly["Crude oil Brent"]).loc["2010-01":"2024-12"].to_frame("gap")
    out["nop-then-now"] = chart(
        "line", "WTI minus Brent", gap, {"gap": "WTI minus Brent"}, "price", 2, area=True,
        subtitle="Difference between the monthly average spot prices of West Texas Intermediate and Brent, US dollars per barrel, January 2010 to December 2024",
        source=WORLD_BANK_SOURCE)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

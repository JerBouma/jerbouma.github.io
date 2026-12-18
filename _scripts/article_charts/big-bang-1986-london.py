"""The charts of /articles/big-bang-1986-london.

Writes assets/data/article-charts/big-bang-1986-london.json and nothing else.
The index closes need a FinancialModelingPrep key in the environment; the Bank of England's
dataset comes through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/big-bang-1986-london.py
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

SLUG = "big-bang-1986-london"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

FTSE_SOURCE = "FTSE Russell, daily closes of the FTSE 100 via FinancialModelingPrep"
SP_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via FinancialModelingPrep"
NIKKEI_SOURCE = "Nikkei, daily closes of the Nikkei 225 via FinancialModelingPrep"
BOE_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
PRICE_INDEX = "The indices are price indices: dividends are not counted."


def values(series, digits: int = 5) -> list:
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


def monthly_path(closes: pd.Series, start: str, months: int = 120) -> pd.Series:
    """The last close on or before the same day of each month after start, with start at 100."""
    dates = pd.to_datetime(closes.index)
    path = []
    for month in range(months + 1):
        day = pd.Timestamp(start) + pd.DateOffset(months=month)
        path.append(closes.iloc[dates.searchsorted(day, side="right") - 1])
    return pd.Series(path) / closes.loc[start] * 100


def long_run() -> pd.DataFrame:
    """The FTSE 100 and the S&P 500 from 24 October 1986 to December 2025, last close of each month, 24 October 1986 = 100."""
    toolkit = Toolkit(["^FTSE", "^GSPC"], start_date="1984-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False, enforce_source="YahooFinance")
    closes = toolkit.get_historical_data()["Close"].astype(float)
    closes.index = closes.index.astype(str)
    both = pd.DataFrame({"ftse": closes["^FTSE"], "sp500": closes["^GSPC"]}).loc["1986-10-24":"2025-12-31"].ffill()
    both = both / both.loc["1986-10-24"] * 100
    month_ends = both.index.to_series().groupby(both.index.str[:7]).last()
    return both.loc[["1986-10-24"] + list(month_ends)]


def charts() -> dict:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}

    toolkit = Toolkit(["^FTSE", "^GSPC", "^N225"], api_key=API_KEY, start_date="1984-01-01", end_date="2006-12-31", benchmark_ticker=None, progress_bar=False)
    closes = toolkit.get_historical_data()["Close"].astype(float)
    closes.index = closes.index.astype(str)
    ftse = closes["^FTSE"].dropna()
    sp500 = closes["^GSPC"].dropna()
    nikkei = closes["^N225"].dropna()

    economics = Economics(start_date="1960-01-01", end_date="2016-12-31")
    millennium = economics.get_millennium_of_macroeconomic_data(
        series=["Share prices", "Consumer price index", "Consumer price inflation", "Bank Rate", "Consols / long-term government bond yields"]
    )
    millennium.index = millennium.index.astype(str)
    millennium = millennium.astype(float)

    # 1. the index up to Big Bang and in the weeks around it
    before = ftse.loc["1984-01-03":"1987-07-16"].to_frame("close")
    change = ftse.pct_change()
    around = change.loc["1986-10-01":"1986-11-28"].to_frame("change")
    around.index = [pd.Timestamp(day).strftime("%-d %b") for day in around.index]
    out["bb-day"] = {
        "type": "tabs",
        "title": "The FTSE 100 around Big Bang",
        "subtitle": "Daily close of the FTSE 100, 3 January 1984 to 16 July 1987, and its change per trading day, 1 October to 28 November 1986",
        "note": [
            "The FTSE 100 starts on 3 January 1984 at a base of 1,000. It closed at 1,577.1 on Friday 24 October 1986, the last session under the old rules, and at 1,586.2 on Monday 27 October.",
            "The first tab ends at the record close of 16 July 1987, at 2,443.4. " + PRICE_INDEX,
        ],
        "source": FTSE_SOURCE,
        "tabs": [
            tab("Index", chart("line", "FTSE 100, daily close", before, {"close": "FTSE 100"}, "number", 1)),
            tab("Daily changes", chart("bar", "FTSE 100, change per trading day", around, {"change": "Change on the day"}, "percent", 4)),
        ],
    }

    # 2. the crash of October 1987: the round trip, the largest daily falls and London next to New York
    round_trip = ftse.loc["1986-10-24":"1990-01-03"].to_frame("close")
    largest = change.loc[:"2000-12-29"].sort_values().head(10).to_frame("fall")
    largest.index = [pd.Timestamp(day).strftime("%-d %b %Y") for day in largest.index]
    autumn = pd.DataFrame({"ftse": ftse.loc["1987-10-01":"1987-12-31"], "sp500": sp500.loc["1987-10-01":"1987-12-31"]}).ffill()
    autumn = autumn / autumn.loc["1987-10-16"] * 100
    out["bb-crash"] = {
        "type": "tabs",
        "title": "The FTSE 100 in the crash of 1987",
        "subtitle": "Daily close of the FTSE 100, 24 October 1986 to 3 January 1990, its ten largest falls on one day between 1984 and 2000, and the FTSE 100 and the S&P 500 with 16 October 1987 at 100, 1 October to 31 December 1987",
        "note": [
            "The index closed at a record 2,443.4 on 16 July 1987 and at 1,565.2 on 9 November 1987, which is 35.9% lower and 0.8% below the close of 24 October 1986. It first closed above the record on 3 January 1990.",
            "A fall is the change in the close on the previous close. On a day without a close in one of the two markets, the third tab carries the previous close forward.",
            PRICE_INDEX,
        ],
        "source": f"{FTSE_SOURCE}; {SP_SOURCE}",
        "tabs": [
            tab("Index", chart("line", "FTSE 100, daily close", round_trip, {"close": "FTSE 100"}, "number", 1)),
            tab("Largest daily falls", chart("bar", "Largest falls of the FTSE 100 on one day, 1984 to 2000", largest, {"fall": "Change on the day"}, "percent", 4)),
            tab("London and New York", chart("line", "FTSE 100 and S&P 500, 16 October 1987 = 100", autumn, {"ftse": "FTSE 100", "sp500": "S&P 500"}, "number", 1)),
        ],
    }

    # 3. the ten years after Big Bang, next to the S&P 500
    decade = pd.DataFrame({"ftse": ftse.loc["1986-10-24":"1996-10-25"], "sp500": sp500.loc["1986-10-24":"1996-10-25"]}).ffill()
    decade = decade / decade.loc["1986-10-24"] * 100
    year_ends = pd.DataFrame({"ftse": ftse, "sp500": sp500}).ffill()
    year_ends = year_ends.groupby(year_ends.index.str[:4]).last()
    per_year = year_ends.pct_change().loc["1987":"1996"]
    # where it stands: both indices to December 2025, last close of each month. FinancialModelingPrep
    # now starts the FTSE 100 in 1996, so the long run comes from Yahoo Finance through the same Toolkit.
    since = long_run()
    out["bb-decade"] = {
        "type": "tabs",
        "title": "The FTSE 100 and the S&P 500 after Big Bang",
        "subtitle": "Daily closes with 24 October 1986 at 100, to 25 October 1996, each in its own currency, the change per calendar year, 1987 to 1996, and the last close of each month to December 2025",
        "note": [
            "Day 0 is Friday 24 October 1986, the last close before Big Bang. On 25 October 1996 the FTSE 100 closed at 4,022.4, which is 155.1% higher, and the S&P 500 at 700.92, which is 194.2% higher.",
            "The third tab reads the last close of each month. On 31 December 2025 the FTSE 100 closed at 9,931.4, 6.3 times its close of 24 October 1986, and the S&P 500 at 6,845.49, 28.7 times. Without dividends, which were higher in London, the gap overstates the difference in what investors earned.",
            "The FTSE 100 is in pounds and the S&P 500 in dollars. " + PRICE_INDEX,
        ],
        "source": f"{FTSE_SOURCE}; {SP_SOURCE}; FTSE Russell and S&P Dow Jones Indices via Yahoo Finance for the third tab",
        "tabs": [
            tab("24 October 1986 = 100", chart("line", "FTSE 100 and S&P 500, 24 October 1986 = 100", decade, {"ftse": "FTSE 100", "sp500": "S&P 500"}, "number", 1)),
            tab("Per year", chart("bar", "Change per calendar year", per_year, {"ftse": "FTSE 100", "sp500": "S&P 500"}, "percent", 4)),
            tab("1986 to 2025", chart("line", "FTSE 100 and S&P 500, 24 October 1986 = 100, to December 2025", since, {"ftse": "FTSE 100", "sp500": "S&P 500"}, "number", 1)),
        ],
    }

    # 4. UK share prices after consumer prices, their ten-year change, and interest rates and inflation
    real = millennium["Share prices"] / millennium["Consumer price index"]
    level = (real / real.loc["1986"] * 100).loc["1965":"2000"].to_frame("real")
    ten_years = (real / real.shift(10) - 1).loc["1975":"2000"].to_frame("change")
    rates = millennium.loc["1975":"2000", ["Bank Rate", "Consols / long-term government bond yields", "Consumer price inflation"]]
    out["bb-long"] = {
        "type": "tabs",
        "title": "UK share prices, interest rates and inflation",
        "subtitle": "UK share prices divided by consumer prices with 1986 at 100, 1965 to 2000, their change over the ten years before, 1975 to 2000, and Bank Rate, the yield on long-term government bonds and consumer price inflation, 1975 to 2000",
        "note": [
            "The Bank of England's dataset has one value per year for share prices, which follows the level at the end of the year: the series rose 3.3% in 1987, and the FTSE 100 ended that year 2.1% above the end of 1986.",
            "After consumer prices, shares were 2.54 times their level of 1976 in 1986, and 1.63 times their level of 1986 in 1996. Counted from 1972, before the fall of 1973 and 1974, they were 9.4% lower in 1986.",
            "Bank Rate is the rate at the end of the year. Dividends are not counted.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("After consumer prices", chart("line", "UK share prices after consumer prices, 1986 = 100", level, {"real": "Share prices after consumer prices"}, "number", 1, area=True)),
            tab("Ten-year change", chart("bar", "Change in UK share prices after consumer prices over the ten years before", ten_years, {"change": "Change over ten years"}, "percent", 4)),
            tab("Rates and inflation", chart("line", "Bank Rate, long-term bond yield and inflation", rates, {"Bank Rate": "Bank Rate", "Consols / long-term government bond yields": "Long-term bond yield", "Consumer price inflation": "Inflation"}, "percent", 4)),
        ],
    }

    # 5. London after October 1986 next to Tokyo after November 1996
    after = pd.DataFrame({"london": monthly_path(ftse, "1986-10-24"), "tokyo": monthly_path(nikkei, "1996-11-08")})
    since_1996 = pd.DataFrame({name: monthly_path(series, "1996-11-08") for name, series in (("nikkei", nikkei), ("ftse", ftse), ("sp500", sp500))})
    out["bb-then-now"] = {
        "type": "tabs",
        "title": "Share prices after two Big Bangs",
        "subtitle": "FTSE 100 from 24 October 1986 and Nikkei 225 from 8 November 1996, monthly over the ten years after, last close before each reform = 100, and the Nikkei 225, FTSE 100 and S&P 500 from 8 November 1996 to 8 November 2006",
        "note": [
            "Month 0 is the last close before each reform: Friday 24 October 1986 in London and Friday 8 November 1996 in Tokyo, where the plan was announced on Monday 11 November. Each later point is the last close on or before the same day of the month.",
            "After ten years the FTSE 100 was 153.6% above its start, at its close of 24 October 1996, and the Nikkei 225 was 23.5% below it, at its close of 8 November 2006. The lowest daily close of the Nikkei 225 in those years was 7,607.88, on 28 April 2003.",
            "Each index is in its own currency. " + PRICE_INDEX,
        ],
        "source": f"{FTSE_SOURCE}; {NIKKEI_SOURCE}; {SP_SOURCE}",
        "tabs": [
            tab("London and Tokyo", chart("line", "Share prices in the ten years after each reform", after, {"london": "FTSE 100 from October 1986", "tokyo": "Nikkei 225 from November 1996"}, "number", 1, xname="Months since the reform")),
            tab("November 1996 to 2006", chart("line", "Three markets, 8 November 1996 = 100", since_1996, {"nikkei": "Nikkei 225", "ftse": "FTSE 100", "sp500": "S&P 500"}, "number", 1, xname="Months since 8 November 1996")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

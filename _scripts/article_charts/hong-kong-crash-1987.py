"""The charts of /articles/hong-kong-crash-1987.

Writes assets/data/article-charts/hong-kong-crash-1987.json and nothing else.
The Hang Seng, the S&P 500 and the Athens General Index come from Yahoo Finance through the
Finance Toolkit (FinancialModelingPrep's Hang Seng starts in 2003).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/hong-kong-crash-1987.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "hong-kong-crash-1987"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

HSI = "Hang Seng Indexes Company, Hang Seng Index, daily closes via Yahoo Finance"
BOTH = "Hang Seng Indexes Company and S&P Dow Jones Indices, daily closes via Yahoo Finance"
ATHENS = "Hang Seng Indexes Company and Athens Stock Exchange, daily closes via Yahoo Finance"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(axis, *pairs) -> list:
    """Markers at the first axis value on or after each date."""
    axis = [str(x) for x in axis]
    return [{"x": next(value for value in axis if value >= date), "label": label} for date, label in pairs]


def trading_days(close: pd.Series) -> pd.Series:
    """Drop the days the daily series fills with the previous close (holidays and closures)."""
    return close.dropna()[close.dropna().diff() != 0]


def month_end(close: pd.Series) -> pd.Series:
    close = close.copy()
    close.index = close.index.to_timestamp()
    close = close.resample("ME").last()
    close.index = close.index.strftime("%Y-%m")
    return close


def path(close: pd.Series, start: str, days: int = 60) -> pd.Series:
    """Trading days from the last close before the closure, that close = 100."""
    close = close.loc[start:]
    close = close.iloc[: days + 1]
    return (close / close.iloc[0] * 100).reset_index(drop=True)


def charts() -> dict:
    out = {}

    toolkit = Toolkit(["^HSI", "^GSPC"], api_key=API_KEY, start_date="1986-12-01", end_date="2025-12-31", enforce_source="YahooFinance")
    closes = toolkit.get_historical_data()["Close"]
    hsi = trading_days(closes["^HSI"])
    spx = trading_days(closes["^GSPC"])

    # 1. The Hang Seng through 1987, daily closes
    year = hsi.loc["1987-01-01":"1987-12-31"].to_frame("Hang Seng")
    year.index = year.index.astype(str)
    out["hk7-boom"] = line(
        "Hang Seng Index",
        year,
        {"Hang Seng": "Hang Seng"},
        "index",
        0,
        subtitle="Daily closes, 2 January to 31 December 1987",
        source=HSI,
        markers=markers(year.index, ("1987-10-26", "Reopening")),
        note=[
            "The index is a price index: dividends are not included. Days on which the series repeats the previous close (holidays) are left out.",
            "The exchange was closed from Tuesday 20 to Friday 23 October 1987, so the line runs straight from the close of Monday 19 October to that of Monday 26 October.",
        ],
    )

    # 2. The Hang Seng and the S&P 500, September to December 1987, 16 October 1987 = 100
    both = pd.DataFrame({"Hang Seng": hsi, "S&P 500": spx}).loc["1987-09-01":"1987-12-31"]
    # carry each index over the other market's holidays, but keep the Hong Kong closure as a gap
    both = both.ffill()
    both.loc["1987-10-20":"1987-10-23", "Hang Seng"] = np.nan
    both = both / both.loc["1987-10-16"] * 100
    both.index = both.index.astype(str)
    out["hk7-spx"] = line(
        "Hang Seng Index and S&P 500",
        both,
        {"Hang Seng": "Hang Seng", "S&P 500": "S&P 500"},
        "index",
        1,
        subtitle="Daily closes, 1 September to 31 December 1987, close of Friday 16 October 1987 = 100",
        source=BOTH,
        markers=markers(both.index, ("1987-10-19", "Black Monday"), ("1987-10-26", "Reopening")),
        note=[
            "The gap in the Hang Seng line is the week the Hong Kong exchange was closed, 20 to 23 October 1987. On the holidays of one market the other index carries its last close. Hong Kong is twelve or thirteen hours ahead of New York, so Hong Kong's Monday 19 October came before Wall Street's Black Monday.",
            "Both are price indices without dividends, each in its own currency. The Hong Kong dollar was pegged to the US dollar at HK$7.80, so the currency hardly changes the comparison.",
        ],
    )

    # 3. Month-end closes, 1987 to 1992 and 1987 to 2025
    monthly = month_end(hsi).to_frame("Hang Seng")
    peak = hsi.loc["1987"].max()
    regained = hsi.loc["1987-10-02":][hsi.loc["1987-10-02":] > peak].index[0].strftime("%Y-%m")
    short = monthly.loc["1987-01":"1992-12"]
    out["hk7-long"] = {
        "type": "tabs",
        "title": "Hang Seng Index",
        "subtitle": "Month-end closes, January 1987 to December 1992 and to December 2025",
        "note": [
            f"The record close before the crash was {peak:,.1f} on 1 October 1987. The index first closed above it on 16 July 1991.",
            "The index is a price index without dividends, in Hong Kong dollars. The long tab uses a logarithmic scale, on which an equal distance is an equal percentage change.",
        ],
        "source": HSI,
        "tabs": [
            tab(
                "1987 to 1992",
                line(
                    "Hang Seng Index",
                    short,
                    {"Hang Seng": "Hang Seng"},
                    "index",
                    0,
                    markers=markers(short.index, ("1987-10", "Crash"), ("1989-06", "Tiananmen"), (regained, "1987 high regained")),
                ),
            ),
            tab(
                "1987 to 2025",
                line(
                    "Hang Seng Index",
                    monthly,
                    {"Hang Seng": "Hang Seng"},
                    "index",
                    0,
                    log=True,
                    markers=markers(monthly.index, ("1987-10", "Crash")),
                ),
            ),
        ],
    }

    # 4. Then and Now: Hong Kong 1987 and Athens 2015, by trading days from the last close before the closure
    athens_toolkit = Toolkit(["GD.AT"], api_key=API_KEY, start_date="2015-06-01", end_date="2015-12-31", enforce_source="YahooFinance")
    athens = trading_days(athens_toolkit.get_historical_data()["Close"]["GD.AT"])
    paths = pd.DataFrame({
        "Hong Kong 1987": path(hsi, "1987-10-19"),
        "Athens 2015": path(athens, "2015-06-26"),
    })
    paths.index = paths.index.astype(str)
    out["hk7-close"] = line(
        "Hang Seng in 1987 and Athens General Index in 2015",
        paths,
        {"Hong Kong 1987": "Hong Kong 1987", "Athens 2015": "Athens 2015"},
        "index",
        1,
        subtitle="By trading days from the last close before the exchange closed, that close = 100, 60 trading days",
        source=ATHENS,
        note=[
            "Day 0 is the last close before the closure: Monday 19 October 1987 in Hong Kong, closed for four trading days, and Friday 26 June 2015 in Athens, closed for five weeks. Day 1 is the first day of trading after it reopened, 26 October 1987 and 3 August 2015.",
            "Both are price indices without dividends. Days on which the series repeats the previous close are left out.",
        ],
    )

    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

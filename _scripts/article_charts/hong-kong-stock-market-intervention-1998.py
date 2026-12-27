"""The charts of /articles/hong-kong-stock-market-intervention-1998.

Writes assets/data/article-charts/hong-kong-stock-market-intervention-1998.json and nothing else.
The Hang Seng and the Shanghai Composite come from Yahoo Finance through the Finance Toolkit
(FinancialModelingPrep's Hang Seng starts in 2003), the Hong Kong dollar from the Bank for
International Settlements' daily US dollar exchange rates.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/hong-kong-stock-market-intervention-1998.py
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

SLUG = "hong-kong-stock-market-intervention-1998"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

YAHOO = "Hang Seng Indexes Company, Hang Seng Index, daily closes via Yahoo Finance"
BIS_FX = "Bank for International Settlements, US dollar exchange rates"
BOTH = "Hang Seng Indexes Company and Shanghai Stock Exchange, daily closes via Yahoo Finance"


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
    """Drop the holidays the daily series fills with the previous close."""
    return close[close.diff() != 0]


def charts() -> dict:
    out = {}

    # 1. Hong Kong dollars per US dollar, daily 1997 to 1998 and monthly averages 1981 to 2025
    economics = Economics(start_date="1997-01-01", end_date="1998-12-31")
    hkd = economics.get_exchange_rates(countries=["Hong Kong"], period="daily").dropna()
    hkd.index = hkd.index.astype(str)
    economics_long = Economics(start_date="1981-01-01", end_date="2025-12-31")
    hkd_long = economics_long.get_exchange_rates(countries=["Hong Kong"], period="daily").dropna()
    hkd_long.index = hkd_long.index.to_timestamp()
    hkd_long = hkd_long.resample("ME").mean()
    hkd_long.index = hkd_long.index.strftime("%Y-%m")
    out["hki-hkd"] = {
        "type": "tabs",
        "title": "Hong Kong dollars per US dollar",
        "subtitle": "Daily, 1997 to 1998; monthly averages, January 1981 to December 2025",
        "note": [
            "The rate of HK$7.80 dates from 17 October 1983 and applied to the banknotes the banks issue against US dollars. The market rate traded a little stronger, around HK$7.73 to HK$7.75 in 1997 and 1998. The promise of September 1998 to convert banks' clearing balances was at HK$7.75 and moved to HK$7.80 by one pip a day from April 1999.",
            "Since May 2005 the Hong Kong Monetary Authority has bought US dollars at HK$7.75 and sold them at HK$7.85. The rate was at or close to HK$7.85 on more than half the days of 2018, 2019 and 2022.",
            "The long tab shows the average of the daily rates in each month, which smooths out the odd day: on 20 August 1999 the daily series reads HK$7.66 for one day, which looks like a data error.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "1997 to 1998",
                line(
                    "Hong Kong dollars per US dollar",
                    hkd,
                    {"Hong Kong": "HK$ per US$"},
                    "fx",
                    4,
                    markers=markers(hkd.index, ("1997-10-23", "October attack"), ("1998-08-14", "Share buying")),
                ),
            ),
            tab(
                "1981 to 2025",
                line(
                    "Hong Kong dollars per US dollar",
                    hkd_long,
                    {"Hong Kong": "HK$ per US$"},
                    "fx",
                    3,
                    markers=markers(hkd_long.index, ("1983-10", "Peg"), ("2005-05", "7.75 to 7.85")),
                ),
            ),
        ],
    }

    # 2. Hang Seng, daily 1997 to 1999, and month-end closes 1997 to 2025
    toolkit = Toolkit(["^HSI"], api_key=API_KEY, start_date="1997-01-01", end_date="2025-12-31", enforce_source="YahooFinance")
    hsi = toolkit.get_historical_data()["Close"]["^HSI"]
    hsi = trading_days(hsi)
    daily = hsi.loc["1997-01-01":"1999-12-31"].to_frame("Hang Seng")
    daily.index = daily.index.astype(str)
    monthly = hsi.copy()
    monthly.index = monthly.index.to_timestamp()
    monthly = monthly.resample("ME").last().to_frame("Hang Seng")
    monthly.index = monthly.index.strftime("%Y-%m")
    out["hki-hsi"] = {
        "type": "tabs",
        "title": "Hang Seng Index",
        "subtitle": "Daily closes, 1997 to 1999; month-end closes, January 1997 to December 2025",
        "note": [
            "The government bought shares on the ten trading days from 14 to 28 August 1998, when the August futures contract on the index was settled.",
            "The index is a price index: dividends are not included. Days on which the series repeats the previous close (holidays) are left out.",
        ],
        "source": YAHOO,
        "tabs": [
            tab(
                "1997 to 1999",
                line(
                    "Hang Seng Index",
                    daily,
                    {"Hang Seng": "Hang Seng"},
                    "index",
                    0,
                    markers=markers(daily.index, ("1997-07-01", "Handover"), ("1997-10-23", "October attack"), ("1998-08-14", "Share buying")),
                ),
            ),
            tab(
                "1997 to 2025",
                line(
                    "Hang Seng Index",
                    monthly,
                    {"Hang Seng": "Hang Seng"},
                    "index",
                    0,
                    markers=markers(monthly.index, ("1998-08", "Intervention"), ("1999-11", "Tracker Fund")),
                ),
            ),
        ],
    }

    # 3. Hang Seng from 13 August 1998 and Shanghai Composite from 3 July 2015, by trading days
    both = Toolkit(["^HSI", "000001.SS"], api_key=API_KEY, start_date="1998-06-01", end_date="2015-12-31", enforce_source="YahooFinance")
    closes = both.get_historical_data()["Close"]
    hk = trading_days(closes["^HSI"].loc["1998-08-13":"1998-12-31"].dropna()).iloc[:61]
    cn = trading_days(closes["000001.SS"].loc["2015-07-03":"2015-12-31"].dropna()).iloc[:61]
    paths = pd.DataFrame(
        {
            "Hong Kong 1998": (hk / hk.iloc[0] * 100).to_numpy(),
            "China 2015": (cn / cn.iloc[0] * 100).to_numpy(),
        },
        index=range(0, 61),
    )
    out["hki-paths"] = line(
        "Hang Seng in 1998 and Shanghai Composite in 2015",
        paths,
        {"Hong Kong 1998": "Hang Seng 1998", "China 2015": "Shanghai 2015"},
        "number",
        1,
        subtitle="By trading days from the last close before the support buying began, that close = 100, 60 trading days",
        source=BOTH,
        xname="Trading days",
        markers=[{"x": "10", "label": "Hong Kong stops buying"}],
        note=[
            "Day 0 is the last close before the buying: Thursday 13 August 1998 in Hong Kong and Friday 3 July 2015 in Shanghai, the day before the weekend on which the brokers' 120 billion yuan pledge was agreed.",
            "Holidays on which the daily series repeats the previous close are left out, so each step is a trading day.",
        ],
    )
    for chart in out.values():
        for view in chart.get("tabs", [chart]):
            axis = set(view["x"])
            assert all(m["x"] in axis for m in view.get("markers", [])), view["title"]
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

"""The charts of /articles/sony-lost-decades.

Writes assets/data/article-charts/sony-lost-decades.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sony-lost-decades.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "sony-lost-decades"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
COMMON = {"convert_currency": False, "enforce_source": "FinancialModelingPrep"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def history(ticker, benchmark, first, last, key) -> pd.DataFrame:
    """Daily closes of the ticker and its index, fetched one year at a time."""
    parts = []
    for year in range(int(first[:4]), int(last[:4]) + 1):
        toolkit = Toolkit([ticker], api_key=key, start_date=f"{year}-01-01", end_date=f"{year}-12-31", benchmark_ticker=benchmark, **COMMON)
        parts.append(toolkit.get_historical_data()["Close"][[ticker, "Benchmark"]])
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()].dropna().loc[first:last]
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts > 235).all(), f"{ticker}: missing days {counts.to_dict()}"
    return frame


def statements(ticker, key) -> pd.DataFrame:
    """Income statement by fiscal year, labelled by the year in which the fiscal year ends (March)."""
    toolkit = Toolkit([ticker], api_key=key, start_date="1990-01-01", end_date=END, **COMMON)
    income = toolkit.get_income_statement().T.astype(float)
    # the Toolkit labels a fiscal year by the year it starts: 2011 is April 2011 to March 2012
    income.index = [str(int(str(label)) + 1) for label in income.index]
    return income


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Sony against the Nikkei 225 in Tokyo, 30 December 1999 = 100
    tokyo = history("6758.T", "^N225", "1995-01-01", END, key)
    base = "1999-12-30"
    rebased = tokyo / tokyo.loc[base] * 100
    names = {"6758.T": "Sony", "Benchmark": "Nikkei 225"}
    events = [
        {"x": "2003-04-25", "label": "Sony shock"},
        {"x": "2005-03-07", "label": "Stringer named"},
        {"x": "2012-02-01", "label": "Hirai named"},
        {"x": "2014-02-06", "label": "VAIO sold"},
    ]
    out["sny-price"] = {
        "type": "tabs",
        "title": "Share price of Sony",
        "subtitle": "Daily closing price in Tokyo, 30 December 1999 = 100, log scale",
        "note": [
            "Prices are in yen and adjusted for share splits, including the five-for-one split of October 2024. They leave out dividends and the shares of Sony Financial Group that Sony handed to its shareholders when that business was listed on 29 September 2025. The Nikkei 225 is a price index, also without dividends.",
            "30 December 1999 is the last trading day of 1999 in Tokyo. The Sony shock is the first of two days in which the shares fell by the daily limit, after the results of 24 April 2003.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "January 1995 to December 2014", rebased.loc[:"2014-12-31"], names, "number", 1, markers=events, log=True), "label": "1995 to 2014"},
            {**chart("line", "January 1995 to December 2025", rebased, names, "number", 1, markers=events, log=True), "label": "1995 to 2025"},
        ],
    }
    facts["max 2000"] = [rebased.loc["2000-01-01":"2000-12-31", "6758.T"].idxmax(), round(float(rebased.loc["2000-01-01":"2000-12-31", "6758.T"].max()), 1)]
    facts["max 1995-2014"] = [rebased.loc[:"2014-12-31", "6758.T"].idxmax(), round(float(rebased.loc[:"2014-12-31", "6758.T"].max()), 1)]
    facts["min 2000-2014"] = [rebased.loc["2000-01-01":"2014-12-31", "6758.T"].idxmin(), round(float(rebased.loc["2000-01-01":"2014-12-31", "6758.T"].min()), 1)]
    facts["max all"] = [rebased["6758.T"].idxmax(), round(float(rebased["6758.T"].max()), 1)]
    for day in ["2000-03-10", "2003-04-24", "2003-04-28", "2005-03-07", "2007-12-28", "2008-12-30", "2012-02-01", "2012-12-05", "2014-02-06", "2014-12-30", "2017-12-29", "2020-12-30", "2024-12-30", "2025-12-30"]:
        facts[f"price {day}"] = rebased.loc[:day].iloc[-1].round(1).to_dict()
    facts["days 2003"] = (tokyo.pct_change().loc["2003-04-24":"2003-04-30"] * 100).round(1).to_dict(orient="index")
    facts["close yen"] = tokyo.loc[[base, "2012-12-05", "2025-12-30"], "6758.T"].to_dict()

    # 2. revenue, trillions of yen per fiscal year to March
    income = statements("6758.T", key)
    money = pd.DataFrame(
        {
            "revenue": income["Revenue"] / 1e12,
            "operating": income["Operating Income"] / 1e12,
            "net": income["Net Income"] / 1e12,
        }
    )
    out["sny-revenue"] = {
        "type": "bar",
        "title": "Revenue of Sony",
        "subtitle": "Trillions of yen per fiscal year to 31 March, 1996 to 2014",
        "x": list(money.loc["1996":"2014"].index),
        "series": [{"name": "Revenue", "data": values(money.loc["1996":"2014", "revenue"], 2)}],
        "format": "number",
        "markers": [{"x": "2009", "label": "Financial crisis"}],
        "note": [
            "Sales and operating revenue of the whole group, including the film, music and financial services businesses. Each bar is a fiscal year that ends on 31 March: 2009 is April 2008 to March 2009.",
            "Later years are left out because the figures from the year to March 2025 on leave out the financial services business that Sony listed separately in 2025, so they do not compare with the years before.",
        ],
        "source": "Company filings via FinancialModelingPrep",
    }
    facts["money"] = money.round(3).loc["1996":].to_dict(orient="index")
    facts["revenue avg 2001-2014"] = round(float(money.loc["2001":"2014", "revenue"].mean()), 2)
    facts["net sum 2009-2015"] = round(float(money.loc["2009":"2015", "net"].sum()), 3)
    facts["loss years 2009-2015"] = int((money.loc["2009":"2015", "net"] < 0).sum())
    facts["operating margin"] = (money["operating"] / money["revenue"] * 100).round(1).loc["1996":].to_dict()

    # 3. net income, trillions of yen per fiscal year to March
    crisis = [{"x": "2009", "label": "Financial crisis"}, {"x": "2012", "label": "Record loss"}]
    out["sny-profit"] = {
        "type": "tabs",
        "title": "Net income of Sony",
        "subtitle": "Trillions of yen per fiscal year to 31 March",
        "note": [
            "Net income attributable to Sony's shareholders. Each bar is a fiscal year that ends on 31 March: 2012 is April 2011 to March 2012, the year of the record loss.",
            "The loss of the year to March 2012 includes a write-down of deferred tax assets in the United States and Japan, which reduced the profit without any cash going out.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "1996 to 2014", money.loc["1996":"2014"], {"net": "Net income"}, "number", 3, markers=crisis), "label": "1996 to 2014"},
            {**chart("bar", "1996 to 2025", money.loc["1996":"2025"], {"net": "Net income"}, "number", 3, markers=crisis), "label": "1996 to 2025"},
        ],
    }

    # 4. Then and Now: Sharp against the Nikkei 225, 1 April 2016 = 100, and its net income
    sharp = history("6753.T", "^N225", "2015-01-01", "2019-12-31", key)
    pivot = "2016-04-01"
    sharp_rebased = sharp / sharp.loc[pivot] * 100
    sharp_income = statements("6753.T", key)
    sharp_money = pd.DataFrame({"net": sharp_income["Net Income"] / 1e9}).loc["2012":"2020"]
    out["sny-then-now"] = {
        "type": "tabs",
        "title": "Sharp after Foxconn bought it",
        "subtitle": "Daily closing price in Tokyo, 1 April 2016 = 100, and net income in billions of yen per fiscal year to 31 March",
        "note": [
            "Prices are adjusted for the one-for-ten share consolidation of October 2016, so they are ten times the prices quoted before it. They leave out dividends; the Nikkei 225 is a price index.",
            "1 April 2016 is the last close before Sharp and Hon Hai (Foxconn) signed their deal on 2 April 2016. Net income is attributable to Sharp's shareholders; 2016 is April 2015 to March 2016.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {
                **chart(
                    "line",
                    "January 2015 to December 2019",
                    sharp_rebased,
                    {"6753.T": "Sharp", "Benchmark": "Nikkei 225"},
                    "number",
                    1,
                    markers=[{"x": "2016-04-04", "label": "Deal signed"}, {"x": "2016-08-12", "label": "Foxconn in control"}, {"x": "2017-12-07", "label": "Back on first section"}],
                ),
                "label": "Share price",
            },
            {**chart("bar", "Fiscal years to March 2012 to 2020", sharp_money, {"net": "Net income"}, "number", 1, markers=[{"x": "2017", "label": "Foxconn in control"}]), "label": "Net income"},
        ],
    }
    for day in ["2015-01-05", "2016-04-04", "2016-08-12", "2017-04-04", "2017-12-07", "2017-12-29", "2018-12-28", "2019-12-30"]:
        facts[f"sharp {day}"] = sharp_rebased.loc[:day].iloc[-1].round(1).to_dict()
    facts["sharp max"] = [sharp_rebased["6753.T"].idxmax(), round(float(sharp_rebased["6753.T"].max()), 1)]
    facts["sharp min"] = [sharp_rebased["6753.T"].idxmin(), round(float(sharp_rebased["6753.T"].min()), 1)]
    facts["sharp net"] = (sharp_income["Net Income"] / 1e9).round(1).loc["2012":"2025"].to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

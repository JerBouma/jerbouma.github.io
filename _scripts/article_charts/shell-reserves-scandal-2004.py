"""The charts of /articles/shell-reserves-scandal-2004.

Writes assets/data/article-charts/shell-reserves-scandal-2004.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/shell-reserves-scandal-2004.py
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

SLUG = "shell-reserves-scandal-2004"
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


def history(tickers, benchmark, first, last, key) -> pd.DataFrame:
    """Daily closes of the tickers with the close of the index, in blocks of two years."""
    parts = []
    start = pd.Timestamp(first)
    while start <= pd.Timestamp(last):
        stop = min(start + pd.DateOffset(years=2) - pd.Timedelta(days=1), pd.Timestamp(last))
        toolkit = Toolkit(tickers, api_key=key, start_date=str(start.date()), end_date=str(stop.date()), benchmark_ticker=benchmark, **COMMON)
        close = toolkit.get_historical_data()["Close"]
        parts.append(close[tickers + ["Benchmark"]])
        start = stop + pd.Timedelta(days=1)
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()].dropna()
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts.iloc[1:-1] > 240).all(), f"{tickers}: missing days {counts.to_dict()}"
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Shell against BP and the FTSE 100 in London, 8 January 2004 = 100
    london = history(["SHEL.L", "BP.L"], "^FTSE", "2003-01-01", END, key)
    base = "2004-01-08"
    short = london.loc["2003-01-01":"2005-12-31"]
    short = short / short.loc[base] * 100
    long = london / london.loc[base] * 100
    names = {"SHEL.L": "Shell", "BP.L": "BP", "Benchmark": "FTSE 100"}
    events = [
        {"x": "2004-01-09", "label": "Reserves cut"},
        {"x": "2004-03-03", "label": "Chairman out"},
        {"x": "2004-04-19", "label": "Report published"},
        {"x": "2005-07-20", "label": "One company"},
    ]
    out["srs-price"] = {
        "type": "tabs",
        "title": "Share prices of Shell and BP",
        "subtitle": "Daily closing price in London, 8 January 2004 = 100",
        "note": [
            "Prices in pence leave out dividends and are adjusted for share splits. Before 20 July 2005 the Shell line follows the London shares of Shell Transport and Trading, the British parent, scaled to the shares of Royal Dutch Shell. Royal Dutch Petroleum in Amsterdam fell by about the same on 9 January 2004.",
            "8 January 2004 is the last close before the reserves were cut. The FTSE 100 is the price index, also without dividends.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "January 2003 to December 2005", short, names, "number", 1, markers=events), "label": "2003 to 2005"},
            {**chart("line", "January 2003 to December 2025", long, names, "number", 1, markers=[{"x": "2004-01-09", "label": "Reserves cut"}, {"x": "2010-04-20", "label": "Deepwater Horizon"}, {"x": "2020-03-23", "label": "Pandemic low"}]), "label": "2003 to 2025"},
        ],
    }
    facts["day 2004-01-09"] = (london.loc["2004-01-09"] / london.loc["2004-01-08"] - 1).round(4).to_dict()
    for day in ["2004-01-09", "2004-01-30", "2004-03-03", "2004-04-19", "2004-08-24", "2004-10-28", "2004-12-31", "2005-07-20", "2005-12-30", "2007-12-31", "2025-12-31"]:
        facts[f"price {day}"] = long.loc[:day].iloc[-1].round(1).to_dict()
    facts["shell min 2004"] = [long.loc["2004-01-01":"2004-12-31", "SHEL.L"].idxmin(), round(float(long.loc["2004-01-01":"2004-12-31", "SHEL.L"].min()), 1)]

    # 2. net income and capital expenditure, 2000 to 2025
    toolkit = Toolkit(["SHEL"], api_key=key, start_date="1998-01-01", end_date=END, **COMMON)
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    cash = toolkit.get_cash_flow_statement().T.astype(float)
    cash.index = cash.index.astype(str)
    money = pd.DataFrame({"net": income["Net Income"] / 1e9, "capex": -cash["Capital Expenditure"] / 1e9})
    scandal = [{"x": "2004", "label": "Reserves cut"}]
    out["srs-money"] = {
        "type": "tabs",
        "title": "Net income and capital expenditure of Shell",
        "subtitle": "Billions of dollars per calendar year",
        "note": [
            "Capital expenditure is spending on property, plant and equipment from the cash flow statement. Before 2005 the figures are those of the Royal Dutch/Shell Group, which the two parents owned 60 to 40; 2002 and 2003 are as restated after the reserves were cut.",
            "2020 was a loss of $21.7 billion, mostly write-downs of oil and gas fields after the price fell in the pandemic.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "2000 to 2010", money.loc["2000":"2010"], {"net": "Net income", "capex": "Capital expenditure"}, "billions", 2, markers=scandal), "label": "2000 to 2010"},
            {**chart("bar", "2000 to 2025", money.loc["2000":"2025"], {"net": "Net income", "capex": "Capital expenditure"}, "billions", 2, markers=scandal), "label": "2000 to 2025"},
        ],
    }
    facts["money"] = money.round(1).loc["2000":].to_dict(orient="index")
    facts["revenue"] = (income["Revenue"] / 1e9).round(1).loc[["2003", "2004", "2005", "2008", "2025"]].to_dict()

    # 3. Then and Now: Rio Tinto after its write-down of 17 January 2013
    rio = history(["RIO.L"], "^FTSE", "2012-01-01", "2017-12-31", key)
    then = rio.loc["2013-01-16":"2017-12-31"]
    then = then / then.iloc[0] * 100
    out["srs-then-now"] = {
        **chart("line", "Share price of Rio Tinto", then, {"RIO.L": "Rio Tinto", "Benchmark": "FTSE 100"}, "number", 1),
        "subtitle": "Daily closing price in London, 16 January 2013 = 100, to 31 December 2017",
        "markers": [{"x": "2013-01-17", "label": "Write-down, CEO out"}, {"x": "2016-01-20", "label": "Commodity low"}, {"x": "2017-10-17", "label": "SEC and FCA"}],
        "note": [
            "Prices leave out dividends. 16 January 2013 is the last close before Rio Tinto announced the write-down and the departure of its chief executive.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }
    facts["rio day 2013-01-17"] = (rio.loc["2013-01-17"] / rio.loc["2013-01-16"] - 1).round(4).to_dict()
    for day in ["2013-01-17", "2013-06-28", "2013-12-31", "2015-12-31", "2016-01-20", "2017-10-17", "2017-12-29"]:
        facts[f"rio {day}"] = then.loc[:day].iloc[-1].round(1).to_dict()
    facts["rio min"] = [then["RIO.L"].idxmin(), round(float(then["RIO.L"].min()), 1)]
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

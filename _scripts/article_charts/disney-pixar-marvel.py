"""The charts of /articles/disney-pixar-marvel.

Writes assets/data/article-charts/disney-pixar-marvel.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/disney-pixar-marvel.py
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

SLUG = "disney-pixar-marvel"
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
    """Daily close of one ticker with the close of the index, in blocks of two years."""
    parts = []
    start = pd.Timestamp(first)
    while start <= pd.Timestamp(last):
        stop = min(start + pd.DateOffset(years=2) - pd.Timedelta(days=1), pd.Timestamp(last))
        toolkit = Toolkit([ticker], api_key=key, start_date=str(start.date()), end_date=str(stop.date()), benchmark_ticker=benchmark, **COMMON)
        data = toolkit.get_historical_data()
        parts.append(pd.DataFrame({"close": data["Close"][ticker], "index": data["Close"]["Benchmark"]}))
        start = stop + pd.Timedelta(days=1)
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()].dropna()
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts.iloc[1:-1] > 240).all(), f"{ticker}: missing days {counts.to_dict()}"
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. the share price from Iger's first day to the end of 2019, and to the end of 2025
    dis = history("DIS", "^GSPC", "2004-01-01", END, key)
    marks = [
        {"x": "2006-01-24", "label": "Pixar"},
        {"x": "2009-08-31", "label": "Marvel"},
        {"x": "2012-10-31", "label": "Lucasfilm"},
        {"x": "2019-03-20", "label": "Fox"},
    ]
    base = "2005-09-30"
    short = dis.loc[base:"2019-12-31"] / dis.loc[base] * 100
    long = dis.loc[base:END] / dis.loc[base] * 100
    names = {"close": "Disney", "index": "S&P 500"}
    out["dpm-price"] = {
        "type": "tabs",
        "title": "Share price of Disney",
        "subtitle": "Daily closing price, 30 September 2005 = 100",
        "note": [
            "Prices leave out dividends and are adjusted for share splits. The S&P 500 is the price index, also without dividends. 30 September 2005 is the last close before Bob Iger became chief executive.",
            "The markers are the days the deals were announced, except Fox, which is the day the purchase was completed; it was first announced on 14 December 2017. Lucasfilm was announced on 30 October 2012, while the exchanges were closed for Hurricane Sandy, so its marker is on the next trading day.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "Share price of Disney", short, names, "number", 1, markers=marks), "label": "2005 to 2019"},
            {**chart("line", "Share price of Disney", long, names, "number", 1, markers=marks), "label": "2005 to 2025"},
        ],
    }
    for day in ["2006-01-23", "2009-03-09", "2009-08-28", "2012-10-29", "2015-08-04", "2017-12-13", "2019-03-19", "2019-12-31", "2021-03-08", "2023-09-29", "2025-12-31"]:
        facts[f"price {day}"] = long.loc[:day].iloc[-1].round(1).to_dict()
    facts["close 2005-09-30"] = round(float(dis.loc[base, "close"]), 2)
    facts["close 2019-12-31"] = round(float(dis.loc["2019-12-31", "close"]), 2)
    facts["close 2025-12-31"] = round(float(dis.loc[:END, "close"].iloc[-1]), 2)
    top = dis.loc["2019":END, "close"].idxmax()
    facts["record 2019-2025"] = [top, round(float(dis.loc[top, "close"]), 2)]
    low = dis.loc[top:END, "close"].idxmin()
    facts["low after record"] = [low, round(float(dis.loc[low, "close"]), 2), round(float(dis.loc[low, "close"] / dis.loc[top, "close"] - 1), 3)]
    for a, b in [("2006-01-23", "2006-01-25"), ("2009-08-28", "2009-08-31"), ("2012-10-29", "2012-10-31"), ("2017-12-13", "2017-12-14")]:
        facts[f"move {b}"] = round(float(dis.loc[:b, "close"].iloc[-1] / dis.loc[:a, "close"].iloc[-1] - 1), 3)

    # 2. goodwill per quarter, 2006 to 2025
    toolkit = Toolkit(["DIS"], api_key=key, start_date="2006-01-01", end_date=END, quarterly=True, **COMMON)
    sheet = toolkit.get_balance_sheet_statement().T.astype(float)
    sheet.index = sheet.index.astype(str)
    sheet = sheet.loc["2006Q1":"2025Q4"]
    table = pd.DataFrame({"goodwill": sheet["Goodwill"] / 1e9, "equity": sheet["Total Equity"] / 1e9})
    out["dpm-goodwill"] = {
        **chart("line", "Goodwill and equity of Disney", table, {"goodwill": "Goodwill", "equity": "Total equity"}, "billions", 2),
        "subtitle": "Billions of dollars at the end of each quarter, 2006 to 2025",
        "markers": [
            {"x": "2006Q2", "label": "Pixar"},
            {"x": "2009Q4", "label": "Marvel"},
            {"x": "2012Q4", "label": "Lucasfilm"},
            {"x": "2019Q1", "label": "Fox"},
        ],
        "note": [
            "Goodwill is the part of a purchase price that is paid above the value of the assets that can be named and valued one by one, such as buildings, film libraries and brands. It is not written off over time but tested each year, and written down when the business bought is worth less.",
            "The data names goodwill separately from the first quarter of 2006, when it stood at $17.0 billion, mostly from the purchase of Capital Cities/ABC in 1996. Quarters are labelled by the calendar quarter in which Disney's fiscal quarter ends.",
        ],
        "source": "Company filings via FinancialModelingPrep",
    }
    picks = ["2006Q1", "2006Q2", "2009Q4", "2010Q1", "2012Q4", "2013Q1", "2018Q4", "2019Q1", "2019Q2", "2019Q3", "2025Q3", "2025Q4"]
    facts["goodwill"] = table["goodwill"].round(2).reindex(picks).to_dict()
    facts["equity"] = table["equity"].round(2).reindex(picks).to_dict()

    # 3. revenue and operating income per fiscal year, 2000 to 2025
    toolkit = Toolkit(["DIS"], api_key=key, start_date="1995-01-01", end_date=END, **COMMON)
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    sheet = toolkit.get_balance_sheet_statement().T.astype(float)
    sheet.index = sheet.index.astype(str)
    table = pd.DataFrame({"revenue": income["Revenue"] / 1e9, "operating": income["Operating Income"] / 1e9}).loc["2000":"2025"]
    out["dpm-revenue"] = {
        **chart("bar", "Revenue and operating income of Disney", table, {"revenue": "Revenue", "operating": "Operating income"}, "billions", 2),
        "subtitle": "Billions of dollars per fiscal year, 2000 to 2025",
        "markers": [
            {"x": "2006", "label": "Pixar"},
            {"x": "2010", "label": "Marvel"},
            {"x": "2013", "label": "Lucasfilm"},
            {"x": "2019", "label": "Fox"},
        ],
        "note": [
            "Disney's fiscal year ends on the Saturday closest to 30 September, so fiscal 2019 runs from October 2018 to September 2019. Fox is in the figures from 20 March 2019.",
            "Operating income is revenue minus the costs of running the business, before interest and tax. It is lower than the segment operating income Disney reports itself, which leaves out items such as the amortisation of the film and television rights bought with Fox and restructuring charges.",
        ],
        "source": "Company filings via FinancialModelingPrep",
    }
    facts["revenue"] = table["revenue"].round(2).loc[["2005", "2006", "2009", "2010", "2013", "2018", "2019", "2020", "2021", "2024", "2025"]].to_dict()
    facts["operating"] = table["operating"].round(2).loc[["2005", "2006", "2010", "2013", "2018", "2019", "2020", "2021", "2024", "2025"]].to_dict()
    facts["margin"] = (table["operating"] / table["revenue"]).round(3).loc[["2005", "2010", "2015", "2018", "2019", "2020", "2025"]].to_dict()
    facts["debt"] = (sheet["Total Debt"] / 1e9).round(2).loc[["2018", "2019", "2020", "2025"]].to_dict()
    facts["shares"] = (income["Weighted Average Shares Diluted"] / 1e9).round(2).loc[["2006", "2018", "2019", "2020", "2025"]].to_dict()

    # 4. Then and Now: AT&T and Time Warner, October 2016 to the spin-off of WarnerMedia in April 2022
    att = history("T", "^GSPC", "2016-01-01", "2022-04-08", key)
    then = att.loc["2016-10-21":"2022-04-08"] / att.loc["2016-10-21"] * 100
    toolkit = Toolkit(["T"], api_key=key, start_date="2012-01-01", end_date="2022-12-31", **COMMON)
    sheet = toolkit.get_balance_sheet_statement().T.astype(float)
    sheet.index = sheet.index.astype(str)
    balance = pd.DataFrame({"goodwill": sheet["Goodwill"] / 1e9, "debt": sheet["Total Debt"] / 1e9}).loc["2014":"2022"]
    t_marks = [{"x": "2018-06-14", "label": "Time Warner bought"}, {"x": "2021-05-17", "label": "Spin-off agreed"}]
    out["dpm-then-now"] = {
        "type": "tabs",
        "title": "AT&T and Time Warner",
        "subtitle": "Share price with 21 October 2016 = 100 to 8 April 2022, and goodwill and debt in billions of dollars at the end of 2014 to 2022",
        "note": [
            "21 October 2016 is the last close before AT&T agreed to buy Time Warner. 8 April 2022 is the last close before WarnerMedia was spun off and merged with Discovery. Prices leave out dividends, and the data adjusts all of them for the spin-off by the same factor, which leaves the change between the two dates as it was.",
            "Goodwill and total debt are at the end of each calendar year. The jump in 2015 is the purchase of DirecTV.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "Share price of AT&T", then, {"close": "AT&T", "index": "S&P 500"}, "number", 1, markers=t_marks), "label": "Share price"},
            {**chart("bar", "Goodwill and debt of AT&T", balance, {"goodwill": "Goodwill", "debt": "Total debt"}, "billions", 2, markers=[{"x": "2018", "label": "Time Warner"}]), "label": "Goodwill and debt"},
        ],
    }
    facts["att end"] = then.iloc[-1].round(1).to_dict()
    facts["att 2018-06-14"] = then.loc["2018-06-14"].round(1).to_dict()
    facts["att balance"] = balance.round(1).to_dict(orient="index")
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")))
    print(json.dumps(facts, indent=1))

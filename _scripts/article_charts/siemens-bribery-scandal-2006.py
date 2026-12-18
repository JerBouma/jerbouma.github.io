"""The charts of /articles/siemens-bribery-scandal-2006.

Writes assets/data/article-charts/siemens-bribery-scandal-2006.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/siemens-bribery-scandal-2006.py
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

SLUG = "siemens-bribery-scandal-2006"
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


def statements(ticker, key) -> tuple[pd.DataFrame, pd.DataFrame]:
    toolkit = Toolkit([ticker], api_key=key, start_date="1998-01-01", end_date=END, **COMMON)
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    cash = toolkit.get_cash_flow_statement().T.astype(float)
    cash.index = cash.index.astype(str)
    return income, cash


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Siemens against the DAX in Frankfurt, 14 November 2006 = 100
    frankfurt = history(["SIE.DE"], "^GDAXI", "2005-01-01", END, key)
    base = "2006-11-14"
    short = frankfurt.loc["2005-01-01":"2009-12-31"]
    short = short / short.loc[base] * 100
    long = frankfurt / frankfurt.loc[base] * 100
    names = {"SIE.DE": "Siemens", "Benchmark": "DAX"}
    events = [
        {"x": "2006-11-15", "label": "Raids"},
        {"x": "2007-04-25", "label": "Chief executive goes"},
        {"x": "2008-12-15", "label": "Settlement"},
    ]
    out["sie-price"] = {
        "type": "tabs",
        "title": "Share price of Siemens",
        "subtitle": "Daily closing price in Frankfurt, 14 November 2006 = 100",
        "note": [
            "Prices leave out dividends and are not adjusted for the spin-offs of Osram (2013) and Siemens Energy (2020), so the long tab understates what a shareholder who kept those shares had. The DAX is the performance index, which includes dividends.",
            "14 November 2006 is the last close before the Munich prosecutors searched the offices of Siemens.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "January 2005 to December 2009", short, names, "number", 1, markers=events), "label": "2005 to 2009"},
            {**chart("line", "January 2005 to December 2025", long, names, "number", 1, markers=[{"x": "2006-11-15", "label": "Raids"}, {"x": "2008-12-15", "label": "Settlement"}, {"x": "2020-09-28", "label": "Energy spin-off"}]), "label": "2005 to 2025"},
        ],
    }
    for day in ["2006-11-15", "2006-11-16", "2006-12-12", "2007-04-25"]:
        prev = frankfurt.loc[:day].iloc[-2]
        facts[f"day {day}"] = (frankfurt.loc[day] / prev - 1).round(4).to_dict()
    for day in ["2006-11-15", "2006-11-30", "2006-12-29", "2007-04-24", "2007-04-25", "2007-06-29", "2007-12-28", "2008-11-13", "2008-12-15", "2008-12-30", "2009-03-09", "2009-12-30", "2025-12-30"]:
        facts[f"price {day}"] = long.loc[:day].iloc[-1].round(1).to_dict()
    facts["max 2005-2008"] = [short.loc[:"2008-12-31", "SIE.DE"].idxmax(), round(float(short.loc[:"2008-12-31", "SIE.DE"].max()), 1)]
    facts["min 2009"] = [short["SIE.DE"].idxmin(), round(float(short["SIE.DE"].min()), 1)]
    facts["close eur"] = frankfurt.loc[[base, "2025-12-30"], "SIE.DE"].to_dict()

    # 2. profit from continuing operations and revenue, fiscal years to 30 September
    income, cash = statements("SIE.DE", key)
    money = pd.DataFrame({"profit": income["Net Income from Continuing Operations"] / 1e9, "revenue": income["Revenue"] / 1e9})
    scandal = [{"x": "2007", "label": "Raids"}, {"x": "2008", "label": "Fines provision"}]
    out["sie-profit"] = {
        "type": "tabs",
        "title": "Profit of Siemens from continuing operations",
        "subtitle": "Billions of euros per fiscal year to 30 September",
        "note": [
            "Profit after tax from continuing operations, as restated by Siemens for businesses it later sold or spun off; the year shown is the year in which the fiscal year ends, so 2007 runs from October 2006 to September 2007. Fiscal 2008 carried a provision of about €1 billion for the fines and €1.5 billion of restructuring costs before tax.",
            "Siemens' own net income for fiscal 2008 was €5.9 billion, because it includes the gain on the sale of the car-parts business Siemens VDO.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Fiscal 2003 to 2012", money.loc["2003":"2012"], {"profit": "Profit, continuing operations"}, "number", 2, markers=scandal), "label": "2003 to 2012"},
            {**chart("bar", "Fiscal 2003 to 2025", money.loc["2003":"2025"], {"profit": "Profit, continuing operations"}, "number", 2, markers=scandal), "label": "2003 to 2025"},
        ],
    }
    facts["money"] = money.round(2).loc["2003":].to_dict(orient="index")
    facts["margin"] = (money["profit"] / money["revenue"] * 100).round(1).loc["2003":].to_dict()

    # 3. Then and Now: Airbus from the start of 2016 to the end of 2020
    air = history(["AIR.PA"], "^FCHI", "2016-01-01", "2020-12-31", key)
    base_air = "2016-08-05"
    then = air / air.loc[base_air] * 100
    out["sie-then-now"] = {
        **chart("line", "Share price of Airbus", then, {"AIR.PA": "Airbus", "Benchmark": "CAC 40"}, "number", 1),
        "subtitle": "Daily closing price in Paris, 5 August 2016 = 100, January 2016 to December 2020",
        "markers": [{"x": "2016-08-08", "label": "SFO inquiry"}, {"x": "2020-01-31", "label": "Settlement"}],
        "note": [
            "Prices leave out dividends. 5 August 2016 is the last close before the British Serious Fraud Office said it had opened an investigation into Airbus. The CAC 40 is the price index, also without dividends.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }
    for day in ["2016-08-08", "2017-12-29", "2019-12-31", "2020-01-31", "2020-02-03", "2020-12-31"]:
        facts[f"air {day}"] = then.loc[:day].iloc[-1].round(1).to_dict()
    facts["air day 2020-02-03"] = (air.loc["2020-02-03"] / air.loc["2020-01-31"] - 1).round(4).to_dict()
    facts["air day 2016-08-08"] = (air.loc["2016-08-08"] / air.loc["2016-08-05"] - 1).round(4).to_dict()
    air_income, _ = statements("AIR.PA", key)
    facts["air net income"] = (air_income["Net Income"] / 1e9).round(2).loc["2015":"2021"].to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

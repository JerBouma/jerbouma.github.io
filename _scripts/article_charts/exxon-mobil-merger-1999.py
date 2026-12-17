"""The charts of /articles/exxon-mobil-merger-1999.

Writes assets/data/article-charts/exxon-mobil-merger-1999.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/exxon-mobil-merger-1999.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "exxon-mobil-merger-1999"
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

    # 1. the oil price, monthly Brent, 1996 to 2001
    economics = Economics(start_date="1996-01-01", end_date=END)
    brent = economics.get_commodity_prices(commodity="Crude oil Brent")
    brent = pd.DataFrame({"brent": brent.squeeze()}).astype(float)
    brent.index = brent.index.astype(str)
    oil = brent.loc["1996-01":"2001-12"]
    out["xmm-oil"] = {
        **chart("line", "Price of Brent crude oil", oil, {"brent": "Brent"}, "number", 2),
        "subtitle": "Dollars per barrel, monthly average, January 1996 to December 2001",
        "markers": [{"x": "1998-12", "label": "Merger agreed"}, {"x": "1999-11", "label": "Merger completed"}],
        "note": [
            "Monthly averages in dollars of the day, not adjusted for inflation. December 1998, the month the merger was agreed, was the lowest monthly average of these six years.",
        ],
        "source": "World Bank, Commodity Price Data (The Pink Sheet)",
    }
    facts["brent"] = oil["brent"].loc[["1997-01", "1997-12", "1998-06", "1998-11", "1998-12", "1999-02", "1999-11", "1999-12", "2000-09", "2000-12", "2001-12"]].round(1).to_dict()
    facts["brent min"] = [oil["brent"].idxmin(), round(float(oil["brent"].min()), 1)]
    facts["brent 2025"] = brent["brent"].loc["2025-01":"2025-12"].mean().round(1)

    # 2. the share price of Exxon (ExxonMobil from December 1999) against the S&P 500
    xom = history("XOM", "^GSPC", "1998-01-01", END, key)
    base = "1998-11-25"
    short = xom.loc["1998-07-01":"2001-12-31"]
    short = short / short.loc[base] * 100
    long = xom.loc["1998-07-01":END]
    long = long / long.loc[base] * 100
    deal = [{"x": "1998-11-27", "label": "Talks confirmed"}, {"x": "1999-11-30", "label": "Merger completed"}]
    out["xmm-price"] = {
        "type": "tabs",
        "title": "Share price of Exxon and ExxonMobil",
        "subtitle": "Daily closing price, 25 November 1998 = 100",
        "note": [
            "Prices leave out dividends and are adjusted for share splits. The S&P 500 is the price index, also without dividends. 25 November 1998 is the last close before Exxon and Mobil confirmed their talks on 27 November.",
            "Mobil's own shares stopped trading when the merger closed, so only the buyer's shares can be followed.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "July 1998 to December 2001", short, {"close": "Exxon (ExxonMobil)", "index": "S&P 500"}, "number", 1, markers=deal), "label": "1998 to 2001"},
            {**chart("line", "July 1998 to December 2025", long, {"close": "Exxon (ExxonMobil)", "index": "S&P 500"}, "number", 1, markers=[{"x": "1999-11-30", "label": "Merger completed"}, {"x": "2008-07-11", "label": "Oil peak"}, {"x": "2020-03-23", "label": "Pandemic low"}]), "label": "1998 to 2025"},
        ],
    }
    for day in ["1998-11-25", "1998-11-27", "1998-11-30", "1998-12-01", "1999-11-30", "1999-12-31", "2000-12-29", "2001-12-31", "2007-12-31", "2008-12-31", "2014-06-30", "2020-10-30", "2025-12-31"]:
        facts[f"price {day}"] = long.loc[:day].iloc[-1].round(1).to_dict()
    facts["xom max (long)"] = [long["close"].idxmax(), round(float(long["close"].max()), 1)]
    facts["xom max before 2010"] = [long.loc[:"2009"]["close"].idxmax(), round(float(long.loc[:"2009"]["close"].max()), 1)]
    facts["day 1998-12-01"] = round(float(xom.loc["1998-12-01", "close"] / xom.loc["1998-11-30", "close"] - 1), 4)
    facts["days 11-25 to 11-30"] = round(float(xom.loc["1998-11-30", "close"] / xom.loc["1998-11-25", "close"] - 1), 4)

    # 3. net income, 1997 to 2025 (1997 and 1998 restated for the merger)
    toolkit = Toolkit(["XOM"], api_key=key, start_date="1995-01-01", end_date=END, **COMMON)
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    balance.index = balance.index.astype(str)
    profit = pd.DataFrame({"net": income["Net Income"] / 1e9})
    merger = [{"x": "1999", "label": "Merger"}]
    out["xmm-income"] = {
        "type": "tabs",
        "title": "Net income of ExxonMobil",
        "subtitle": "Billions of dollars per calendar year",
        "note": [
            "The merger was booked as a pooling of interests, so ExxonMobil restated 1997 and 1998 as if Exxon and Mobil had always been one company. Earlier years in the data are Exxon alone, which is why the chart starts in 1997.",
            "2020 was a loss of $22.4 billion, mostly write-downs of oil and gas fields after the price fell in the pandemic.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "1997 to 2008", profit.loc["1997":"2008"], {"net": "Net income"}, "billions", 2, markers=merger), "label": "1997 to 2008"},
            {**chart("bar", "1997 to 2025", profit.loc["1997":"2025"], {"net": "Net income"}, "billions", 2, markers=merger), "label": "1997 to 2025"},
        ],
    }
    facts["net income"] = profit["net"].round(2).to_dict()
    facts["revenue"] = (income["Revenue"] / 1e9).round(1).loc["1997":].to_dict()
    facts["capex"] = None
    facts["assets/debt/equity"] = (balance[["Total Assets", "Total Debt", "Total Equity"]] / 1e9).round(1).loc[["1998", "1999", "2000", "2008", "2025"]].to_dict(orient="index")
    facts["goodwill 1999-2001"] = (balance["Goodwill"] / 1e9).round(2).loc["1999":"2001"].to_dict() if "Goodwill" in balance else None

    # 4. Then and Now: Occidental after Anadarko accepted its offer, to the end of 2020
    oxy = history("OXY", "^GSPC", "2019-01-01", "2020-12-31", key)
    then = oxy.loc["2019-05-08":"2020-12-31"]
    then = then / then.iloc[0] * 100
    out["xmm-then-now"] = {
        **chart("line", "Share price of Occidental Petroleum", then, {"close": "Occidental", "index": "S&P 500"}, "number", 1),
        "subtitle": "Daily closing price, 8 May 2019 = 100, to 31 December 2020",
        "markers": [{"x": "2019-08-08", "label": "Anadarko bought"}, {"x": "2020-03-10", "label": "Dividend cut"}],
        "note": [
            "Prices leave out dividends and are adjusted for share splits. 8 May 2019 is the last close before Anadarko accepted Occidental's offer.",
            "On 10 March 2020 Occidental said it would cut its quarterly dividend from 79 cents to 11 cents, and at the end of May it cut it to one cent.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }
    facts["oxy 2020-03-09 day"] = round(float(oxy.loc["2020-03-09", "close"] / oxy.loc["2020-03-06", "close"] - 1), 3)
    facts["oxy min"] = [then["close"].idxmin(), round(float(then["close"].min()), 1)]
    facts["oxy 2019-08-08"] = then.loc["2019-08-08"].round(1).to_dict()
    facts["oxy 2019-12-31"] = then.loc[:"2019-12-31"].iloc[-1].round(1).to_dict()
    facts["oxy 2020-12-31"] = then.iloc[-1].round(1).to_dict()
    otk = Toolkit(["OXY"], api_key=key, start_date="2017-01-01", end_date="2020-12-31", **COMMON)
    obal = otk.get_balance_sheet_statement().T.astype(float)
    oinc = otk.get_income_statement().T.astype(float)
    obal.index = obal.index.astype(str)
    oinc.index = oinc.index.astype(str)
    facts["oxy debt"] = (obal["Total Debt"] / 1e9).round(1).to_dict()
    facts["oxy net income"] = (oinc["Net Income"] / 1e9).round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")))
    print(json.dumps(facts, indent=1, default=str))

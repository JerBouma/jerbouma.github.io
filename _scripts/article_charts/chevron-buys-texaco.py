"""The charts of /articles/chevron-buys-texaco.

Writes assets/data/article-charts/chevron-buys-texaco.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/chevron-buys-texaco.py

Chevron (CVX) and its purchase of Texaco: the Brent oil price from the first talks in 1999 to the
end of 2003, net income and revenue from 1999, and the share price against the S&P 500 from the
last close before the deal was announced (13 October 2000). Shell (SHEL.L) and its purchase of BG
Group (agreed 8 April 2015, completed 15 February 2016) is the Then and Now.

The merger was accounted for as a pooling of interests, so the statements from 1999 show Chevron
and Texaco as if they had always been one company; 1998 and earlier are Chevron alone, which is why
the charts start in 1999.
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

SLUG = "chevron-buys-texaco"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    w = frame.copy()
    w.index = pd.to_datetime(w.index)
    w = w.resample("W-FRI").last().dropna()
    w.index = w.index.strftime("%Y-%m-%d")
    return w


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Brent, monthly, January 1997 to December 2003
    economics = Economics(start_date="1997-01-01", end_date="2025-12-31")
    brent = economics.get_commodity_prices(commodity="Crude oil Brent")
    brent.index = brent.index.astype(str)
    oil = brent.iloc[:, 0].loc["1997-01":"2003-12"].astype(float)
    out["ctx-oil"] = {
        "type": "line",
        "title": "Price of Brent crude oil",
        "subtitle": "US dollars per barrel, monthly average, 1997 to 2003",
        "note": [
            "Monthly averages of the Brent price as published by the World Bank in its commodity price data (the Pink Sheet). Daily prices moved further: Brent fell below $10 on some days in December 1998.",
            "Talks between Chevron and Texaco ended in June 1999, the merger was agreed on 15 October 2000 and announced the next day, and it was completed on 9 October 2001.",
        ],
        "source": "World Bank, Commodity Price Data (Pink Sheet)",
        "x": list(oil.index),
        "series": [{"name": "Brent", "data": values(oil, 2)}],
        "format": "number",
        "markers": [
            {"x": "1999-06", "label": "First talks end"},
            {"x": "2000-10", "label": "Deal agreed"},
            {"x": "2001-10", "label": "Completed"},
        ],
    }
    facts["brent"] = oil.loc[["1998-12", "1999-05", "1999-06", "2000-09", "2000-10", "2001-09", "2001-10", "2001-11", "2001-12", "2002-12", "2003-12"]].round(1).to_dict()
    facts["brent 2004 2005 avg"] = {y: round(float(brent.iloc[:, 0].loc[f"{y}-01":f"{y}-12"].mean()), 1) for y in ["2001", "2002", "2003", "2004", "2005", "2025"]}

    # 2. Net income and revenue, 1999 to 2025
    toolkit = Toolkit(["CVX"], api_key=key, start_date="1999-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = toolkit.get_income_statement().astype(float)
    income.columns = [str(c) for c in income.columns]
    years = [str(y) for y in range(1999, 2026)]
    short = [str(y) for y in range(1999, 2006)]
    net = income.loc["Net Income", years] / 1e9
    revenue = income.loc["Revenue", years] / 1e9
    out["ctx-income"] = {
        "type": "tabs",
        "title": "Net income and revenue of ChevronTexaco",
        "subtitle": "Billions of US dollars, years to 31 December, Chevron and Texaco combined from 1999",
        "note": [
            "The merger was accounted for as a pooling of interests, so the accounts show Chevron and Texaco as one company from 1999, two years before they merged. Chevron's own accounts for 1998 and earlier are not comparable and are left out.",
            "Net income includes one-off items. In 2001 merger costs and write-downs took about $3.5 billion off it and in 2002 about $3.3 billion, most of that the write-down of a stake in the power trader Dynegy. The later years include the companies Chevron bought after Texaco, from Unocal in 2005 to Noble Energy in 2020 and Hess in 2025.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Net income, 1999 to 2005", "x": short, "series": [{"name": "Net income", "data": values(net.loc[short], 2)}], "format": "number",
             "markers": [{"x": "2001", "label": "Merger"}]},
            {"type": "bar", "label": "Revenue, 1999 to 2005", "x": short, "series": [{"name": "Revenue", "data": values(revenue.loc[short], 1)}], "format": "number",
             "markers": [{"x": "2001", "label": "Merger"}]},
            {"type": "bar", "label": "Net income, 1999 to 2025", "x": years, "series": [{"name": "Net income", "data": values(net, 2)}], "format": "number",
             "markers": [{"x": "2001", "label": "Merger"}]},
        ],
    }
    facts["net income bn"] = net.round(2).to_dict()
    facts["revenue bn"] = revenue.round(1).to_dict()
    facts["net margin %"] = (net / revenue * 100).round(1).to_dict()

    # 3. Share price against the S&P 500, 13 October 2000 = 100
    prices = Toolkit(["CVX"], api_key=key, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    close = prices.get_historical_data()["Close"][["CVX", "Benchmark"]].astype(float).dropna()
    close.index = close.index.astype(str)
    close = close.rename(columns={"CVX": "Chevron", "Benchmark": "S&P 500"})
    base = "2000-10-13"
    to_2005 = close.loc[base:"2005-12-30"]
    to_2005 = to_2005 / to_2005.iloc[0] * 100
    full = close.loc[base:]
    full = weekly(full / full.iloc[0] * 100)
    out["ctx-price"] = {
        "type": "tabs",
        "title": "Share price of Chevron against the S&P 500",
        "subtitle": "Closing prices, 13 October 2000 = 100",
        "note": [
            "Both lines are set to 100 at the close of Friday 13 October 2000, the last trading day before the merger was announced. Dividends are left out, which matters for an oil company: Chevron paid out a large part of its profits every year. Prices are adjusted for the two-for-one share split of September 2004.",
            "The longer tab shows the close of each week on a log scale, on which the same percentage move has the same height.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {"type": "line", "label": "2000 to 2005", "x": list(to_2005.index), "series": [
                {"name": n, "data": values(to_2005[n], 1)} for n in ["Chevron", "S&P 500"]
            ], "format": "number", "markers": [
                {"x": "2001-10-09", "label": "Completed"},
                {"x": "2005-05-09", "label": "Renamed Chevron"},
            ]},
            {"type": "line", "label": "2000 to 2025", "x": list(full.index), "log": True, "series": [
                {"name": n, "data": values(full[n], 1)} for n in ["Chevron", "S&P 500"]
            ], "format": "number"},
        ],
    }
    rb = close.loc[base:] / close.loc[base] * 100
    facts["rebased"] = {d: rb.loc[d].round(1).to_dict() for d in ["2000-10-16", "2001-10-09", "2002-12-31", "2003-12-31", "2004-12-31", "2005-05-09", "2005-12-30", "2025-12-31"]}
    facts["close"] = {d: round(float(close["Chevron"].loc[d]), 2) for d in ["2000-10-13", "2000-10-16", "2001-10-09", "2005-12-30", "2025-12-31"]}
    win = rb.loc["2000-10-13":"2003-12-31"]
    facts["chevron low to 2003"] = [win["Chevron"].idxmin(), round(float(win["Chevron"].min()), 1), win["S&P 500"].idxmin(), round(float(win["S&P 500"].min()), 1)]
    facts["day of announcement %"] = (close.pct_change() * 100).loc["2000-10-16"].round(1).to_dict()

    # 4. Then and Now: Shell and BG Group
    shell = Toolkit(["SHEL.L"], api_key=key, start_date="2015-01-01", end_date="2018-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    sc = shell.get_historical_data()["Close"][["SHEL.L", "Benchmark"]].astype(float).dropna()
    sc.index = sc.index.astype(str)
    sc = sc.rename(columns={"SHEL.L": "Shell", "Benchmark": "FTSE 100"})
    sbase = "2015-04-07"
    srb = sc.loc[sbase:] / sc.loc[sbase] * 100
    stat = Toolkit(["SHEL"], api_key=key, start_date="2013-01-01", end_date="2018-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    sinc = stat.get_income_statement().astype(float)
    sbs = stat.get_balance_sheet_statement().astype(float)
    sinc.columns = [str(c) for c in sinc.columns]
    sbs.columns = [str(c) for c in sbs.columns]
    syears = [str(y) for y in range(2014, 2019)]
    snet = sinc.loc["Net Income", syears] / 1e9
    sdebt = sbs.loc["Total Debt", syears] / 1e9
    out["ctx-then-now"] = {
        "type": "tabs",
        "title": "Shell after buying BG Group",
        "subtitle": "Share price against the FTSE 100, and net income and total debt",
        "note": [
            "The share price is that of Shell's A shares in London, in pence, set to 100 with the FTSE 100 at the close of 7 April 2015, the day before the deal was announced. BG's shareholders were paid partly in Shell B shares, which traded close to the A shares. Dividends are left out.",
            "Net income and total debt are in billions of US dollars for the years to 31 December. BG is in Shell's accounts from 15 February 2016.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Share price, 2015 to 2018", "x": list(srb.index), "series": [
                {"name": n, "data": values(srb[n], 1)} for n in ["Shell", "FTSE 100"]
            ], "format": "number", "markers": [
                {"x": "2015-04-08", "label": "Deal agreed"},
                {"x": "2016-02-15", "label": "Completed"},
            ]},
            {"type": "bar", "label": "Net income and debt, 2014 to 2018", "x": syears, "series": [
                {"name": "Net income", "data": values(snet, 2)},
                {"name": "Total debt", "data": values(sdebt, 1)},
            ], "format": "number", "markers": [{"x": "2016", "label": "BG included"}]},
        ],
    }
    facts["shell rebased"] = {d: srb.loc[d].round(1).to_dict() for d in ["2015-04-08", "2016-01-20", "2016-02-15", "2017-12-29", "2018-12-31"]}
    lo = srb.loc[:"2016-12-31", "Shell"]
    facts["shell low"] = [lo.idxmin(), round(float(lo.min()), 1)]
    facts["shell net income bn"] = snet.round(2).to_dict()
    facts["shell total debt bn"] = sdebt.round(1).to_dict()
    facts["brent shell"] = brent.iloc[:, 0].loc[["2014-06", "2015-04", "2016-01", "2016-02", "2018-12"]].round(1).to_dict()
    facts["brent 2018 avg"] = round(float(brent.iloc[:, 0].loc["2018-01":"2018-12"].mean()), 1)
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

"""The charts of /articles/under-armour-fall.

Writes assets/data/article-charts/under-armour-fall.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/under-armour-fall.py

Under Armour (UAA) and the end of its streak of quarters with revenue growth above 20%: growth by
quarter, yearly revenue, gross and operating margin, and the share price against the S&P 500 from
its listing in November 2005. Celsius (CELH) and its largest distributor's stock cut of 2024 is the
Then and Now.

Under Armour moved its fiscal year end from 31 December to 31 March in 2022. The yearly statements
from FinancialModelingPrep cover the calendar years to 2021 and then the fiscal years to March,
labelled by the calendar year they start in (the year to March 2023 as 2022); the quarter from
January to March 2022 is in none of them. The quarterly statements are labelled by calendar quarter.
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

SLUG = "under-armour-fall"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Revenue growth by quarter, 2010 to 2019, and revenue by year to the year to March 2025
    q = Toolkit(["UAA"], api_key=key, start_date="2008-01-01", end_date="2019-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    qi = q.get_income_statement().astype(float)
    qrev = qi.loc["Revenue"]
    growth = (qrev.pct_change(4) * 100).loc["2010Q1":"2019Q4"]
    quarters = [p.end_time.strftime("%Y-%m-%d") for p in growth.index]

    a = Toolkit(["UAA"], api_key=key, start_date="2005-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    inc = a.get_income_statement().astype(float)
    inc.columns = [str(c) for c in inc.columns]
    years = [str(y) for y in range(2005, 2025)]
    labels = [y if int(y) <= 2021 else f"{y}/{str(int(y) + 1)[2:]}" for y in years]
    revenue = inc.loc["Revenue", years] / 1e9
    out["uaf-growth"] = {
        "type": "tabs",
        "title": "Revenue of Under Armour",
        "subtitle": "Growth on the same quarter a year earlier, 2010 to 2019, and revenue by year in billions of US dollars",
        "note": [
            "Growth compares each quarter's revenue with the same quarter a year earlier; each point is dated at the last day of its quarter. From the second quarter of 2010 to the third quarter of 2016 it was above 20% in 26 quarters in a row.",
            "In 2022 Under Armour moved the end of its fiscal year from 31 December to 31 March, so the yearly tab runs in calendar years to 2021 and then in years from April to March: 2024/25 is the year to 31 March 2025. The quarter from January to March 2022 is in none of them.",
            "The yearly accounts in the data start with 2003; the company listed its shares in November 2005.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "area": True, "label": "Growth by quarter, 2010 to 2019", "x": quarters, "series": [{"name": "Revenue growth", "data": values(growth / 100, 4)}], "format": "percent",
             "markers": [{"x": "2016-12-31", "label": "Streak ends"}]},
            {"type": "bar", "label": "Revenue by year, 2005 to 2025", "x": labels, "series": [{"name": "Revenue", "data": values(revenue, 2)}], "format": "number"},
        ],
    }
    facts["growth %"] = dict(zip(quarters, values(growth, 1)))
    facts["revenue bn"] = dict(zip(labels, values(revenue, 3)))
    facts["net income m"] = dict(zip(labels, values(inc.loc["Net Income", years] / 1e6, 1)))
    bs = a.get_balance_sheet_statement().astype(float)
    bs.columns = [str(c) for c in bs.columns]
    facts["inventory m"] = (bs.loc["Inventory", [str(y) for y in range(2014, 2020)]] / 1e6).round(0).to_dict()

    # 2. Gross and operating margin, 2008 to 2021
    myears = [str(y) for y in range(2008, 2022)]
    gross = inc.loc["Gross Profit", myears] / inc.loc["Revenue", myears] * 100
    operating = inc.loc["Operating Income", myears] / inc.loc["Revenue", myears] * 100
    out["uaf-margins"] = {
        "type": "line",
        "title": "Gross and operating margin of Under Armour",
        "subtitle": "Percent of revenue, calendar years 2008 to 2021",
        "note": [
            "Gross margin is revenue minus the cost of the goods sold, as a share of revenue. Operating margin is what is left after selling, marketing, staff and office costs as well.",
            "In this data operating income leaves out restructuring and impairment charges, which net income includes. In 2017 they were $124 million, and Under Armour reported operating income of $28 million, against $151 million here. The chart stops at 2021, the last calendar year before the company moved its fiscal year to end in March.",
        ],
        "source": SOURCE,
        "x": myears,
        "series": [
            {"name": "Gross margin", "data": values(gross / 100, 4)},
            {"name": "Operating margin", "data": values(operating / 100, 4)},
        ],
        "format": "percent",
        "markers": [{"x": "2017", "label": "First loss"}],
    }
    facts["gross margin %"] = gross.round(1).to_dict()
    facts["operating margin %"] = operating.round(1).to_dict()

    # 3. Share price against the S&P 500
    p = Toolkit(["UAA"], api_key=key, start_date="2005-11-18", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    close = p.get_historical_data()["Close"][["UAA", "Benchmark"]].astype(float).dropna()
    close.index = close.index.astype(str)
    close = close.rename(columns={"UAA": "Under Armour", "Benchmark": "S&P 500"})
    base = "2014-12-31"
    short = close.loc[base:"2021-12-31"]
    short = short / short.iloc[0] * 100
    full = close / close.iloc[0] * 100
    weekly = full.copy()
    weekly.index = pd.to_datetime(weekly.index)
    weekly = weekly.resample("W-FRI").last().dropna()
    weekly.index = weekly.index.strftime("%Y-%m-%d")
    out["uaf-price"] = {
        "type": "tabs",
        "title": "Share price of Under Armour against the S&P 500",
        "subtitle": "Closing prices of the class A shares",
        "note": [
            "The shorter tab sets both lines to 100 at the close of 31 December 2014, the longer one at the close of 18 November 2005, the first day of trading; it shows the close of each week on a log scale. Dividends are left out. Under Armour's prices are adjusted for the share split of April 2012 and for the class C shares that holders of class A shares received in April 2016.",
            "The Wall Street Journal reported the federal investigation on Sunday 3 November 2019, so the marker is on Monday 4 November, when Under Armour also lowered its sales forecast for the year. The SEC announced its settlement with Under Armour on 3 May 2021.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {"type": "line", "label": "2015 to 2021", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in ["Under Armour", "S&P 500"]
            ], "format": "number", "markers": [
                {"x": "2015-09-17", "label": "Record"},
                {"x": "2017-01-31", "label": "Streak ends"},
                {"x": "2019-11-04", "label": "Probe reported"},
                {"x": "2021-05-03", "label": "SEC settlement"},
            ]},
            {"type": "line", "label": "2005 to 2025", "x": list(weekly.index), "log": True, "series": [
                {"name": n, "data": values(weekly[n], 1)} for n in ["Under Armour", "S&P 500"]
            ], "format": "number"},
        ],
    }
    ua = close["Under Armour"]
    ret = close.pct_change() * 100
    facts["record"] = [ua.idxmax(), float(ua.max())]
    facts["close"] = {d: float(ua.loc[d]) for d in ["2005-11-18", "2014-12-31", "2015-09-17", "2016-10-24", "2016-10-25", "2017-01-30", "2017-01-31", "2019-11-01", "2019-11-04", "2021-05-03", "2021-05-04", "2021-12-31", "2025-12-31"]}
    facts["day %"] = {d: ret.loc[d].round(1).to_dict() for d in ["2016-10-25", "2017-01-31", "2019-11-04", "2021-05-04"]}
    facts["record to 2017-01-31 %"] = round(float(ua.loc["2017-01-31"] / ua.max() * 100 - 100), 1)
    facts["record to 2019-12-31 %"] = round(float(ua.loc["2019-12-31"] / ua.max() * 100 - 100), 1)
    facts["record to 2025-12-31 %"] = round(float(ua.loc["2025-12-31"] / ua.max() * 100 - 100), 1)
    facts["sp record to 2025 %"] = round(float(close["S&P 500"].loc["2025-12-31"] / close["S&P 500"].loc["2015-09-17"] * 100 - 100), 1)
    facts["rebased 2005 at 2015 record and 2025"] = {d: full.loc[d].round(1).to_dict() for d in ["2015-09-17", "2025-12-31"]}

    # 4. Then and Now: Celsius in 2024, 29 December 2023 = 100
    c = Toolkit(["CELH"], api_key=key, start_date="2023-12-29", end_date="2024-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    cc = c.get_historical_data()["Close"][["CELH", "Benchmark"]].astype(float).dropna()
    cc.index = cc.index.astype(str)
    crb = (cc / cc.iloc[0] * 100).rename(columns={"CELH": "Celsius", "Benchmark": "S&P 500"})
    out["uaf-then-now"] = {
        "type": "line",
        "title": "Share price of Celsius against the S&P 500",
        "subtitle": "Closing prices, 29 December 2023 = 100, 2024",
        "note": [
            "Both lines are set to 100 at the close of 29 December 2023, the last trading day of 2023, and leave out dividends.",
            "Celsius reported its results for the third quarter of 2024 before the market opened on 6 November 2024. Its revenue was about 31% lower than a year earlier, which it put down to its largest distributor, PepsiCo, holding less of its drinks in stock.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "x": list(crb.index),
        "series": [{"name": n, "data": values(crb[n], 1)} for n in ["Celsius", "S&P 500"]],
        "format": "number",
        "markers": [
            {"x": "2024-03-13", "label": "Record"},
            {"x": "2024-11-06", "label": "Sales fall"},
        ],
    }
    cel = cc["CELH"]
    facts["celsius"] = {"record": [cel.idxmax(), float(cel.max())], "2024-11-05": float(cel.loc["2024-11-05"]), "2024-11-06": float(cel.loc["2024-11-06"]), "end": float(cel.iloc[-1]),
                        "record to end %": round(float(cel.iloc[-1] / cel.max() * 100 - 100), 1), "rebased end": crb.iloc[-1].round(1).to_dict()}
    cq = Toolkit(["CELH"], api_key=key, start_date="2022-01-01", end_date="2024-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    cr = cq.get_income_statement().astype(float).loc["Revenue"]
    facts["celsius revenue m and growth %"] = {str(k): [round(float(v) / 1e6, 1), None if pd.isna(g) else round(float(g) * 100, 1)] for (k, v), g in zip(cr.items(), cr.pct_change(4))}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

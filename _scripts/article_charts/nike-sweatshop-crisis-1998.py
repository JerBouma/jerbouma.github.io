"""The charts of /articles/nike-sweatshop-crisis-1998.

Writes assets/data/article-charts/nike-sweatshop-crisis-1998.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nike-sweatshop-crisis-1998.py

Nike (NKE) and the criticism of the factories that made its shoes, 1996 to 1998: revenue and net
income by fiscal year, and the share price against the S&P 500 around the leaked factory audit of
November 1997 and Phil Knight's speech of 12 May 1998. boohoo (BOO.L) after the reports on its
Leicester suppliers in July 2020 is the Then and Now.

Nike's fiscal year ends on 31 May. The yearly statements from FinancialModelingPrep label each
year by the calendar year it mostly falls in (fiscal 1997 as 1996), so 1 is added to each label to
use Nike's own names. boohoo's fiscal year ends in February and gets the same shift (the year to
February 2021 is labelled 2020 in the data).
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

SLUG = "nike-sweatshop-crisis-1998"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
FISCAL = "Nike's fiscal year ends on 31 May, so fiscal 1998 is the year from June 1997 to May 1998. The data labels each year by the calendar year it mostly falls in (fiscal 1998 as 1997); the chart uses Nike's own names."


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def statements(ticker: str, key: str, start: str, end: str) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = toolkit.get_income_statement().astype(float)
    income.columns = [str(int(str(c)) + 1) for c in income.columns]
    return income


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Revenue, fiscal 1993 to 2002 and to 2025
    nke = statements("NKE", key, "1985-01-01", "2025-12-31")
    short = [str(y) for y in range(1993, 2003)]
    full = [str(y) for y in range(1993, 2026)]
    revenue = nke.loc["Revenue", full] / 1e9
    out["nsw-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Nike",
        "subtitle": "Fiscal years to 31 May, billions of US dollars",
        "note": [
            FISCAL,
            "Revenue includes Nike's other brands, such as Cole Haan. The yearly accounts in the data start with fiscal 1986.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1993 to 2002", "x": short, "series": [{"name": "Revenue", "data": values(revenue.loc[short], 2)}], "format": "number"},
            {"type": "bar", "label": "1993 to 2025", "x": full, "series": [{"name": "Revenue", "data": values(revenue, 2)}], "format": "number"},
        ],
    }
    facts["revenue bn"] = revenue.round(3).to_dict()
    facts["revenue growth %"] = (revenue.pct_change() * 100).round(1).loc["1994":].to_dict()
    op = nke.loc["Operating Income", full] / 1e9
    facts["operating margin %"] = (op / revenue * 100).round(1).to_dict()

    # 2. Net income, fiscal 1993 to 2006
    nyrs = [str(y) for y in range(1993, 2007)]
    ni = nke.loc["Net Income", nyrs] / 1e9
    out["nsw-profit"] = {
        "type": "bar",
        "title": "Net income of Nike",
        "subtitle": "Fiscal years to 31 May, billions of US dollars, 1993 to 2006",
        "note": [
            FISCAL,
            "Fiscal 1998 includes a restructuring charge of $129.9 million before tax ($79.5 million after tax) for job cuts and closed offices. Fiscal 2003 includes a charge of $266.1 million for a change in accounting rules on goodwill and trademarks, mostly for the Bauer hockey business; before it, net income rose that year.",
        ],
        "source": SOURCE,
        "x": nyrs,
        "series": [{"name": "Net income", "data": values(ni, 3)}],
        "format": "number",
    }
    facts["net income bn"] = ni.round(3).to_dict()

    # 3. Share price against the S&P 500, 29 December 1995 = 100
    p = Toolkit(["NKE"], api_key=key, start_date="1995-12-29", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    close = p.get_historical_data()["Close"][["NKE", "Benchmark"]].astype(float).dropna()
    close.index = close.index.astype(str)
    rebased = (close / close.iloc[0] * 100).rename(columns={"NKE": "Nike", "Benchmark": "S&P 500"})
    to2000 = rebased.loc[:"2000-12-29"]
    weekly = rebased.copy()
    weekly.index = pd.to_datetime(weekly.index)
    weekly = weekly.resample("W-FRI").last().dropna()
    weekly.index = weekly.index.strftime("%Y-%m-%d")
    marks_daily = [
        {"x": "1997-02-13", "label": "Record"},
        {"x": "1997-11-10", "label": "Audit leaked"},
        {"x": "1998-05-12", "label": "Knight's speech"},
    ]
    out["nsw-price"] = {
        "type": "tabs",
        "title": "Share price of Nike against the S&P 500",
        "subtitle": "Closing prices, 29 December 1995 = 100",
        "note": [
            "Both lines are set to 100 at the close of 29 December 1995 and leave out dividends. Nike's prices are adjusted for its later share splits. The longer tab shows the close of each week on a log scale.",
            "The audit of a Vietnamese factory was reported on the evening of Friday 7 November 1997 and in the papers of Saturday 8 November, so the marker is on Monday 10 November. Phil Knight spoke in Washington on 12 May 1998.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {"type": "line", "label": "1996 to 2000", "x": list(to2000.index), "series": [
                {"name": n, "data": values(to2000[n], 1)} for n in ["Nike", "S&P 500"]
            ], "format": "number", "markers": marks_daily},
            {"type": "line", "label": "1996 to 2025", "x": list(weekly.index), "log": True, "series": [
                {"name": n, "data": values(weekly[n], 1)} for n in ["Nike", "S&P 500"]
            ], "format": "number"},
        ],
    }
    c = close["NKE"]
    ret = close.pct_change()
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in ["1996-06-28", "1997-02-13", "1997-11-06", "1997-11-07", "1997-11-10", "1998-05-11", "1998-05-12", "1998-09-01", "2000-02-25", "2000-12-29", "2025-12-31"] if d in rebased.index}
    facts["day %"] = {d: (ret.loc[d] * 100).round(2).to_dict() for d in ["1997-11-07", "1997-11-10", "1998-05-12"]}
    facts["record"] = [c.loc[:"2000-12-31"].idxmax(), round(float(c.loc[:"2000-12-31"].max()), 3)]
    low = c.loc["1997-02-13":"2000-12-31"]
    facts["low after record"] = [low.idxmin(), round(float(low.min()), 3), round(float(low.min() / c.loc["1997-02-13"] * 100 - 100), 1)]
    facts["sep 1998 low"] = [c.loc["1998-01-01":"1998-12-31"].idxmin(), round(float(c.loc["1998-01-01":"1998-12-31"].min() / c.loc["1997-02-13"] * 100 - 100), 1)]
    facts["record to 1998-05-11 %"] = round(float(c.loc["1998-05-11"] / c.loc["1997-02-13"] * 100 - 100), 1)

    # 4. Then and Now: boohoo after the Leicester reports, 3 July 2020 = 100
    b = Toolkit(["BOO.L"], api_key=key, start_date="2020-06-01", end_date="2020-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    bc = b.get_historical_data()["Close"][["BOO.L", "Benchmark"]].astype(float).dropna().sort_index()
    bc.index = bc.index.astype(str)
    base = "2020-07-03"
    brb = (bc / bc.loc[base] * 100).rename(columns={"BOO.L": "boohoo", "Benchmark": "FTSE 100"})
    out["nsw-then-now"] = {
        "type": "line",
        "title": "Share price of boohoo against the FTSE 100",
        "subtitle": "Closing prices, 3 July 2020 = 100, June to December 2020",
        "note": [
            "Both lines are set to 100 at the close of Friday 3 July 2020, the last trading day before The Sunday Times published its report on a Leicester factory that made clothes for boohoo. boohoo's shares are listed on AIM, the London Stock Exchange's market for smaller companies, and are priced in pence.",
            "The fall of about a fifth on 19 October 2020 followed reports that PwC, boohoo's auditor, would step down.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "x": list(brb.index),
        "series": [{"name": n, "data": values(brb[n], 1)} for n in ["boohoo", "FTSE 100"]],
        "format": "number",
        "markers": [
            {"x": "2020-07-06", "label": "Report"},
            {"x": "2020-09-25", "label": "Review published"},
        ],
    }
    facts["boo close"] = {d: round(float(bc["BOO.L"].loc[d]), 2) for d in ["2020-07-03", "2020-07-06", "2020-07-07", "2020-07-08", "2020-09-24", "2020-09-25", "2020-12-31"]}
    facts["boo rebased"] = {d: brb.loc[d].round(1).to_dict() for d in ["2020-07-08", "2020-09-25", "2020-12-31"]}
    bi = statements("BOO.L", key, "2016-01-01", "2025-12-31")
    facts["boo revenue m"] = (bi.loc["Revenue"] / 1e6).round(1).to_dict()
    facts["boo net income m"] = (bi.loc["Net Income"] / 1e6).round(1).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

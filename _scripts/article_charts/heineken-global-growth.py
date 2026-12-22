"""The charts of /articles/heineken-global-growth.

Writes assets/data/article-charts/heineken-global-growth.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/heineken-global-growth.py

Heineken N.V. (HEIA.AS, listed in Amsterdam) reports in euros and its financial year is the
calendar year; its share price is set against the AEX (^AEX). The accounts start in 2004, the
first year on IFRS; the prices FinancialModelingPrep has start on 14 June 2007. Asahi Group
(2502.T) and its purchases in Europe and Australia are the Then and Now.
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

SLUG = "heineken-global-growth"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"
DEALS = [("2008", "Scottish & Newcastle"), ("2010", "FEMSA"), ("2012", "Tiger"), ("2023", "Distell")]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def row(frame, name) -> pd.Series:
    s = frame.loc[name].astype(float)
    s.index = s.index.astype(str)
    return s


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    out = frame.groupby(dates.to_period("W-FRI")).tail(1)
    if frame.index[0] not in out.index:
        out = pd.concat([frame.iloc[[0]], out]).sort_index()
    return out


def snap(index, day):
    return next(d for d in index if d >= day)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. net revenue, 2004 to 2025
    y = toolkit(["HEIA.AS"], key, "2003-01-01", "2025-12-31")
    inc = y.get_income_statement()
    bal = y.get_balance_sheet_statement()
    cf = y.get_cash_flow_statement()
    years = [str(i) for i in range(2004, 2026)]
    revenue = row(inc, "Revenue") / 1e9
    operating = row(inc, "Operating Income") / 1e9
    net_debt = row(bal, "Net Debt") / 1e9
    out["hgg-revenue"] = {
        "type": "bar",
        "title": "Revenue of Heineken",
        "subtitle": "Billions of euros, after excise duties, 2004 to 2025",
        "note": [
            "Revenue is net of the excise duties Heineken collects on its beer, as FinancialModelingPrep reports it. Scottish & Newcastle's businesses count from spring 2008, FEMSA's beer business from spring 2010, Asia Pacific Breweries from late 2012 and Distell from April 2023.",
            "Heineken has reported on IFRS since 2005, with 2004 restated; earlier years are left out because they were reported on other rules.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Revenue", "data": values(revenue[years], 2)}],
        "format": "number",
        "markers": [{"x": x, "label": l} for x, l in DEALS],
    }
    facts["revenue bn"] = revenue.round(2).to_dict()

    # 2. net debt, 2004 to 2025
    out["hgg-debt"] = {
        "type": "bar",
        "title": "Net debt of Heineken",
        "subtitle": "Billions of euros at the end of each year, 2004 to 2025",
        "note": [
            "Net debt is borrowing minus cash, as FinancialModelingPrep reports it. Heineken paid for Scottish & Newcastle and Asia Pacific Breweries mostly with loans and for FEMSA's beer business with its own shares, which is why 2010 shows no jump.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Net debt", "data": values(net_debt[years], 2)}],
        "format": "number",
        "markers": [{"x": x, "label": l} for x, l in DEALS],
    }
    facts["net debt bn"] = net_debt.round(2).to_dict()
    facts["total debt bn"] = (row(bal, "Total Debt") / 1e9).round(2).to_dict()
    facts["shares bn"] = (row(inc, "Weighted Average Shares") / 1e9).round(3).to_dict()
    facts["dividends paid bn"] = (row(cf, "Dividends Paid") / 1e9).round(2).to_dict()
    facts["capex bn"] = (row(cf, "Capital Expenditure") / 1e9).round(2).to_dict()
    facts["free cash flow bn"] = (row(cf, "Free Cash Flow") / 1e9).round(2).to_dict()

    # 3. operating margin, 2004 to 2019 and 2004 to 2025
    margin = operating / revenue
    short = [str(i) for i in range(2004, 2020)]
    out["hgg-margin"] = {
        "type": "tabs",
        "title": "Operating margin of Heineken",
        "subtitle": "Operating profit as a share of revenue, 2004 to 2019 and 2004 to 2025",
        "note": [
            "Operating profit as reported, with one-off gains and costs included. 2012 is lifted by a one-off gain of about €1.5 billion on the stake in Asia Pacific Breweries that Heineken already held when it bought the rest, and 2020 is lowered by the pandemic and by write-downs.",
            "Revenue is net of excise duties, so the margin is higher than it would be on sales including those duties.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "2004 to 2019", "x": short, "series": [{"name": "Operating margin", "data": values(margin[short], 4)}], "format": "percent",
             "markers": [{"x": x, "label": l} for x, l in DEALS if x in short]},
            {"type": "line", "label": "2004 to 2025", "x": years, "series": [{"name": "Operating margin", "data": values(margin[years], 4)}], "format": "percent",
             "markers": [{"x": x, "label": l} for x, l in DEALS]},
        ],
    }
    facts["operating income bn"] = operating.round(2).to_dict()
    facts["operating margin %"] = (margin * 100).round(1).to_dict()
    facts["net income bn"] = (row(inc, "Net Income") / 1e9).round(2).to_dict()
    facts["gross margin %"] = (row(inc, "Gross Profit") / row(inc, "Revenue") * 100).round(1).to_dict()
    facts["avg margin 2004-2007 %"] = round(float(margin[["2004", "2005", "2006", "2007"]].mean() * 100), 1)
    facts["avg margin 2013-2019 %"] = round(float(margin[[str(i) for i in range(2013, 2020)]].mean() * 100), 1)
    facts["avg margin 2021-2025 %"] = round(float(margin[[str(i) for i in range(2021, 2026)]].mean() * 100), 1)

    # 4. the share price against the AEX, weekly, 31 December 2007 = 100, to 31 December 2025
    close = y.get_historical_data()["Close"][["HEIA.AS"]].astype(float)
    bench = toolkit(["HEIA.AS"], key, "2007-01-01", "2025-12-31", benchmark_ticker="^AEX").get_historical_data()["Close"][["HEIA.AS", "Benchmark"]].astype(float)
    bench.index = bench.index.astype(str)
    bench = bench.dropna()
    base = "2007-12-31"
    long = bench.loc[base:]
    long = long / long.iloc[0] * 100
    w = weekly(long)
    events = [("2008-01-25", "Scottish & Newcastle"), ("2010-01-11", "FEMSA"), ("2012-08-17", "Tiger"), ("2024-07-29", "China write-down")]
    out["hgg-price"] = {
        "type": "line",
        "title": "Share price of Heineken against the AEX",
        "subtitle": "Weekly close, 31 December 2007 = 100, 2007 to 2025",
        "note": [
            "Heineken N.V.'s shares trade in Amsterdam, in euros. Prices are without dividends and adjusted by the data provider for changes in the number of shares. The AEX is the index of the largest companies listed in Amsterdam, Heineken among them.",
        ],
        "source": PRICES,
        "x": list(w.index),
        "series": [
            {"name": "Heineken", "data": values(w["HEIA.AS"], 1)},
            {"name": "AEX", "data": values(w["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": snap(w.index, d), "label": l} for d, l in events],
    }
    facts["first price"] = [bench.index[0], bench.iloc[0].round(2).to_dict()]
    facts["record close"] = [bench["HEIA.AS"].idxmax(), round(float(bench["HEIA.AS"].max()), 2)]
    facts["rebased at record"] = long.loc[bench["HEIA.AS"].idxmax()].round(1).to_dict()
    low = bench.loc["2008-01-01":"2009-12-31", "HEIA.AS"].idxmin()
    facts["2008-09 low"] = [low, round(float(bench.loc[low, "HEIA.AS"]), 2), long.loc[low].round(1).to_dict()]
    for day in ["2007-12-31", "2008-01-25", "2010-01-11", "2012-08-17", "2023-05-04", "2024-07-29", "2019-12-31", "2020-03-16", "2021-12-31", "2023-12-29", "2024-12-31", "2025-12-31"]:
        d = snap(bench.index, day)
        facts[f"close {d}"] = bench.loc[d].round(2).to_dict()
        facts[f"rebased {d}"] = long.loc[d].round(1).to_dict()
    facts["market value end 2025 bn eur"] = round(float(bench["HEIA.AS"].iloc[-1] * row(inc, "Weighted Average Shares")["2025"] / 1e9), 1)

    # 5. Then and Now: Asahi's revenue and net debt, 2015 to 2024
    a = toolkit(["2502.T"], key, "2012-01-01", "2024-12-31")
    ai = a.get_income_statement()
    ab = a.get_balance_sheet_statement()
    ay = [str(i) for i in range(2015, 2025)]
    a_rev = row(ai, "Revenue") / 1e12
    a_nd = row(ab, "Net Debt") / 1e12
    a_op = row(ai, "Operating Income") / 1e12
    out["hgg-then-now"] = {
        "type": "bar",
        "title": "Revenue and net debt of Asahi Group",
        "subtitle": "Trillions of yen, 2015 to 2024",
        "note": [
            "Asahi's financial year is the calendar year. Peroni and Grolsch count from late 2016, the brewers in Central and Eastern Europe from 2017 and Carlton & United Breweries from June 2020. Net debt is borrowing minus cash, as FinancialModelingPrep reports it.",
        ],
        "source": SOURCE,
        "x": ay,
        "series": [
            {"name": "Revenue", "data": values(a_rev[ay], 3)},
            {"name": "Net debt", "data": values(a_nd[ay], 3)},
        ],
        "format": "number",
        "markers": [{"x": "2016", "label": "Peroni, Grolsch"}, {"x": "2017", "label": "Pilsner Urquell"}, {"x": "2020", "label": "Carlton & United"}],
    }
    facts["asahi revenue tn"] = a_rev.round(3).to_dict()
    facts["asahi net debt tn"] = a_nd.round(3).to_dict()
    facts["asahi op margin %"] = (a_op / a_rev * 100).round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

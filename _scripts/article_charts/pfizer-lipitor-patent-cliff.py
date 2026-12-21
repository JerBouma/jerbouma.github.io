"""The charts of /articles/pfizer-lipitor-patent-cliff.

Writes assets/data/article-charts/pfizer-lipitor-patent-cliff.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/pfizer-lipitor-patent-cliff.py

Pfizer's (PFE) financial year is the calendar year. The share price is set against the S&P 500
(^GSPC) from the close of 17 December 1996, the day Lipitor was approved. Bristol Myers Squibb
(BMY) and its Revlimid sales are the Then and Now.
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

SLUG = "pfizer-lipitor-patent-cliff"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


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

    y = toolkit(["PFE"], key, "1985-01-01", "2025-12-31")
    inc = y.get_income_statement()
    cf = y.get_cash_flow_statement()
    bs = y.get_balance_sheet_statement()
    revenue = row(inc, "Revenue") / 1e9
    operating = row(inc, "Operating Income") / 1e9
    net = row(inc, "Net Income") / 1e9
    rnd = row(inc, "Research and Development Expenses") / 1e9
    shares = row(inc, "Weighted Average Shares") / 1e6
    buybacks = (-row(cf, "Common Stock Purchased") / 1e9).clip(lower=0)
    dividends = -row(cf, "Dividends Paid") / 1e9
    debt = row(bs, "Total Debt") / 1e9
    margin = operating / revenue * 100

    # 1. revenue, 1998 to 2013 and 1998 to 2025 (1998 is the first year restated with Warner-Lambert)
    short = [str(i) for i in range(1998, 2014)]
    long = [str(i) for i in range(1998, 2026)]
    events = [
        {"x": "2000", "label": "Warner-Lambert"},
        {"x": "2009", "label": "Wyeth"},
        {"x": "2011", "label": "Patent ends"},
    ]
    out["pfl-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Pfizer",
        "subtitle": "Billions of US dollars, 1998 to 2013 and 1998 to 2025",
        "note": [
            "Pfizer bought Warner-Lambert in June 2000 as a pooling of interests, so 1998 and 1999 are restated as if the two had always been one company. Pharmacia (April 2003) and Wyeth (October 2009) count from the day they were bought.",
            "Each year is as FinancialModelingPrep reports it, often restated later without businesses Pfizer sold or spun off. The fall from 2010 to 2011 is mostly such a change: 2011 and later leave out the animal health business (Zoetis, spun off in 2013), 2010 still includes it. From 2011 to 2013 the basis is the same.",
            "The jump in 2021 and 2022 is the COVID-19 vaccine and treatment.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1998 to 2013", "x": short, "series": [
                {"name": "Pfizer", "data": values(revenue[short], 2)},
            ], "format": "number", "markers": events},
            {"type": "bar", "label": "1998 to 2025", "x": long, "series": [
                {"name": "Pfizer", "data": values(revenue[long], 2)},
            ], "format": "number", "markers": events},
        ],
    }
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["net income bn"] = net.round(2).to_dict()
    facts["debt bn"] = debt.round(2).to_dict()

    # 2. share price against the S&P 500, 17 December 1996 = 100
    p = toolkit(["PFE"], key, "1996-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["PFE", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    base = snap(close.index, "1996-12-17")
    rebased = close.loc[base:].dropna()
    rebased = rebased / rebased.iloc[0] * 100
    to_2012 = weekly(rebased.loc[:"2012-12-31"])
    to_2025 = weekly(rebased)
    names = {"PFE": "Pfizer", "Benchmark": "S&P 500"}
    marks = lambda idx: [
        {"x": snap(idx, "2000-06-19"), "label": "Warner-Lambert"},
        {"x": snap(idx, "2009-10-15"), "label": "Wyeth"},
        {"x": snap(idx, "2011-11-30"), "label": "Patent ends"},
    ]
    out["pfl-price"] = {
        "type": "tabs",
        "title": "Share price of Pfizer against the S&P 500",
        "subtitle": "Weekly close, 17 December 1996 = 100, 1996 to 2012 and 1996 to 2025",
        "note": [
            "17 December 1996 is the day Lipitor was approved in the United States. Prices are without dividends, which Pfizer paid every quarter, and are adjusted for share splits and spin-offs as FinancialModelingPrep reports them, so they can differ from the prices quoted at the time.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "1996 to 2012", "x": list(to_2012.index), "series": [
                {"name": names[c], "data": values(to_2012[c], 1)} for c in ["PFE", "Benchmark"]
            ], "format": "number", "markers": marks(to_2012.index)},
            {"type": "line", "label": "1996 to 2025", "x": list(to_2025.index), "series": [
                {"name": names[c], "data": values(to_2025[c], 1)} for c in ["PFE", "Benchmark"]
            ], "format": "number", "markers": marks(to_2025.index)},
        ],
    }
    facts["base"] = [base, close.loc[base].round(2).to_dict()]
    pre = close["PFE"].loc[:"2002-12-31"]
    facts["pfe max to 2002"] = [pre.idxmax(), round(float(pre.max()), 2)]
    mid = close["PFE"].loc["2003-01-01":"2012-12-31"]
    facts["pfe min 2003-2012"] = [mid.idxmin(), round(float(mid.min()), 2)]
    for day in ["1999-12-31", "2000-06-19", "2006-12-29", "2009-01-26", "2009-10-15", "2010-12-31", "2011-11-30", "2012-12-31", "2019-12-31", "2021-12-16", "2025-12-31"]:
        d = snap(close.index, day)
        facts[f"close {d}"] = close.loc[d].round(2).to_dict()
        facts[f"rebased {d}"] = rebased.loc[d].round(1).to_dict()

    # 3. operating income and research, 2004 to 2015
    o_years = [str(i) for i in range(2004, 2016)]
    out["pfl-profit"] = {
        "type": "tabs",
        "title": "Operating income and research spending of Pfizer",
        "subtitle": "Billions of US dollars, and operating margin in % of revenue, 2004 to 2015",
        "note": [
            "Operating income is revenue minus the cost of making, selling and researching medicines, before interest and tax. Research is research and development expenses as reported.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Operating income and research", "x": o_years, "series": [
                {"name": "Operating income", "data": values(operating[o_years], 2)},
                {"name": "Research and development", "data": values(rnd[o_years], 2)},
            ], "format": "number", "markers": [{"x": "2011", "label": "Patent ends"}]},
            {"type": "line", "label": "Operating margin", "x": o_years, "series": [
                {"name": "Operating margin", "data": values(margin[o_years], 1)},
            ], "format": "percent", "markers": [{"x": "2011", "label": "Patent ends"}]},
        ],
    }
    facts["operating income bn"] = operating.round(2).to_dict()
    facts["operating margin %"] = margin.round(1).to_dict()
    facts["rnd bn"] = rnd.round(2).to_dict()
    facts["buybacks bn"] = buybacks.round(2).to_dict()
    facts["dividends bn"] = dividends.round(2).to_dict()
    facts["shares m"] = shares.round(0).to_dict()
    facts["buybacks 2011-2013 bn"] = round(float(buybacks[["2011", "2012", "2013"]].sum()), 2)

    # 4. Then and Now: Bristol Myers Squibb, Revlimid against its two largest medicines
    b = toolkit(["BMY"], key, "2018-01-01", "2025-12-31")
    seg = b.get_revenue_product_segmentation()
    seg.columns = [str(c) for c in seg.columns]
    b_years = [str(i) for i in range(2020, 2026)]
    b_rev = row(b.get_income_statement(), "Revenue") / 1e9
    out["pfl-then-now"] = {
        "type": "bar",
        "title": "Revenue of Bristol Myers Squibb's three largest medicines",
        "subtitle": "Billions of US dollars, 2020 to 2025",
        "note": [
            "Revlimid came with Celgene, bought in November 2019. Copies of it went on sale in the United States from March 2022 in limited volumes, and without a limit from 31 January 2026.",
        ],
        "source": SOURCE,
        "x": b_years,
        "series": [
            {"name": n, "data": values(seg.loc[n, b_years].astype(float) / 1e9, 2)} for n in ["Revlimid", "Eliquis", "Opdivo"]
        ],
        "format": "number",
        "markers": [{"x": "2022", "label": "First copies"}],
    }
    for n in ["Revlimid", "Eliquis", "Opdivo"]:
        facts[f"bmy {n} bn"] = (seg.loc[n].astype(float) / 1e9).round(2).to_dict()
    facts["bmy revenue bn"] = b_rev.round(2).to_dict()
    facts["bmy net income bn"] = (row(b.get_income_statement(), "Net Income") / 1e9).round(2).to_dict()
    bp = toolkit(["BMY"], key, "2018-12-01", "2025-12-31", benchmark_ticker="^GSPC").get_historical_data()["Close"][["BMY", "Benchmark"]].astype(float)
    bp.index = bp.index.astype(str)
    for day in ["2019-01-02", "2019-11-20", "2021-12-31", "2022-03-01", "2022-12-30", "2025-12-31"]:
        d = snap(bp.index, day)
        facts[f"bmy close {d}"] = bp.loc[d].round(2).to_dict()
    facts["bmy max"] = [bp["BMY"].idxmax(), round(float(bp["BMY"].max()), 2)]
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

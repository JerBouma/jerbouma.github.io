"""The charts of /articles/merck-vioxx-withdrawal.

Writes assets/data/article-charts/merck-vioxx-withdrawal.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/merck-vioxx-withdrawal.py

Merck's (MRK) financial year is the calendar year. Its daily prices before February 2007 are
only in Yahoo Finance's history, so prices come from there; the accounts come from
FinancialModelingPrep. GSK (GSK.L) and the Zantac lawsuits are the Then and Now, against the
FTSE 100 (^FTSE).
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

SLUG = "merck-vioxx-withdrawal"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, source="FinancialModelingPrep", **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source=source, **kwargs)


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


def closes(key, ticker, benchmark, start, end) -> pd.DataFrame:
    c = toolkit([ticker], key, start, end, source="YahooFinance", benchmark_ticker=benchmark).get_historical_data()["Close"][[ticker, "Benchmark"]].astype(float)
    c.index = c.index.astype(str)
    return c.dropna()


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}
    names = {"MRK": "Merck", "GSK.L": "GSK", "Benchmark": None}

    # 1. the share price in 2004, daily, 31 December 2003 = 100, and from the approval to 2025
    close = closes(key, "MRK", "^GSPC", "1999-01-01", "2025-12-31")
    names["Benchmark"] = "S&P 500"
    y2004 = close.loc["2003-12-31":"2004-12-31"]
    y2004 = y2004 / y2004.iloc[0] * 100
    base = snap(close.index, "1999-05-20")
    long = close.loc[base:]
    long = long / long.iloc[0] * 100
    long_w = weekly(long)
    day_marks = [
        {"x": "2004-09-30", "label": "Withdrawal"},
        {"x": "2004-11-01", "label": "Emails reported"},
    ]
    long_marks = [
        {"x": snap(long_w.index, "2004-09-30"), "label": "Withdrawal"},
        {"x": snap(long_w.index, "2007-11-09"), "label": "Settlement"},
        {"x": snap(long_w.index, "2009-11-03"), "label": "Schering-Plough"},
    ]
    out["vio-price"] = {
        "type": "tabs",
        "title": "Share price of Merck against the S&P 500",
        "subtitle": "2004: daily close, 31 December 2003 = 100; 1999 to 2025: weekly close, 20 May 1999 = 100",
        "note": [
            "Prices are without dividends and are adjusted for splits and for the spin-off of Organon in June 2021, so the dollar prices behind the index differ from those quoted at the time. The changes in percent are the same.",
            "20 May 1999 is the day Vioxx was approved in the United States.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2004", "x": list(y2004.index), "series": [
                {"name": names[c], "data": values(y2004[c], 1)} for c in ["MRK", "Benchmark"]
            ], "format": "number", "markers": day_marks},
            {"type": "line", "label": "1999 to 2025", "x": list(long_w.index), "series": [
                {"name": names[c], "data": values(long_w[c], 1)} for c in ["MRK", "Benchmark"]
            ], "format": "number", "markers": long_marks},
        ],
    }
    r = close.pct_change() * 100
    facts["worst days 2004"] = r["MRK"].loc["2004-01-01":"2004-12-31"].nsmallest(4).round(2).to_dict()
    facts["sp500 30 Sep 2004"] = round(float(r["Benchmark"].loc["2004-09-30"]), 2)
    facts["settlement day 2007-11-09"] = r.loc["2007-11-09"].round(2).to_dict()
    facts["max to 2004"] = [close["MRK"].loc[:"2004-12-31"].idxmax(), round(float(close["MRK"].loc[:"2004-12-31"].max()), 2)]
    facts["min 2004-2006"] = [close["MRK"].loc["2004-09-30":"2006-12-31"].idxmin(), round(float(close["MRK"].loc["2004-09-30":"2006-12-31"].min()), 2)]
    for day in ["1999-05-20", "2000-11-29", "2003-12-31", "2004-09-29", "2004-09-30", "2004-10-29", "2004-11-02", "2004-12-31", "2005-12-30", "2007-11-08", "2007-11-09", "2007-12-31", "2009-11-03", "2025-12-31"]:
        d = snap(close.index, day)
        facts[f"close {d}"] = close.loc[d].round(2).to_dict()
    facts["y2004 end"] = y2004.iloc[-1].round(1).to_dict()
    facts["long end"] = long.iloc[-1].round(1).to_dict()
    pre = close.loc["2004-09-29"]
    facts["2004-09-29 to 2025-12-31 x"] = (close.loc["2025-12-31"] / pre).round(2).to_dict()
    facts["2004-09-29 to 2007-12-31 %"] = ((close.loc["2007-12-31"] / pre - 1) * 100).round(1).to_dict()

    # 2. net income, 1999 to 2007
    y = toolkit(["MRK"], key, "1990-01-01", "2025-12-31")
    inc = y.get_income_statement()
    revenue = row(inc, "Revenue") / 1e9
    net = row(inc, "Net Income") / 1e9
    margin = net / revenue * 100
    n_years = [str(i) for i in range(1999, 2008)]
    out["vio-profit"] = {
        "type": "bar",
        "title": "Net income of Merck",
        "subtitle": "Billions of US dollars, 1999 to 2007",
        "note": [
            "Net income is the profit after all costs, interest and tax. 2004 to 2007 include the reserves Merck set aside for its legal defence, about $1.9 billion in total by October 2007, and 2007 the $4.85 billion charge for the settlement.",
        ],
        "source": SOURCE,
        "x": n_years,
        "series": [{"name": "Net income", "data": values(net[n_years], 2)}],
        "format": "number",
        "markers": [{"x": "2004", "label": "Withdrawal"}, {"x": "2007", "label": "Settlement"}],
    }
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["net income bn"] = net.round(2).to_dict()
    facts["net margin %"] = margin.round(1).to_dict()

    # 3. revenue, 2001 to 2025 (2001 is the first year restated without Medco)
    r_years = [str(i) for i in range(2001, 2026)]
    out["vio-revenue"] = {
        "type": "bar",
        "title": "Revenue of Merck",
        "subtitle": "Billions of US dollars, 2001 to 2025",
        "note": [
            "Merck spun off Medco, its drug distribution business, in August 2003; 2001 and later years are restated without it. Schering-Plough counts from 3 November 2009, the day the merger was completed, so 2010 is the first full year.",
        ],
        "source": SOURCE,
        "x": r_years,
        "series": [{"name": "Revenue", "data": values(revenue[r_years], 2)}],
        "format": "number",
        "markers": [{"x": "2004", "label": "Withdrawal"}, {"x": "2009", "label": "Schering-Plough"}],
    }

    # 4. Then and Now: GSK and Zantac against the FTSE 100, 29 July 2022 = 100, to 31 December 2024
    g = closes(key, "GSK.L", "^FTSE", "2022-07-01", "2024-12-31")
    g = g.loc["2022-07-29":]
    g_r = g / g.iloc[0] * 100
    g_w = weekly(g_r)
    out["vio-then-now"] = {
        "type": "line",
        "title": "Share price of GSK against the FTSE 100",
        "subtitle": "Weekly close, 29 July 2022 = 100, 2022 to 2024",
        "note": [
            "The series starts after the demerger of Haleon, GSK's consumer health business, on 18 July 2022. Prices are without dividends.",
        ],
        "source": PRICES,
        "x": list(g_w.index),
        "series": [{"name": n, "data": values(g_w[c], 1)} for c, n in [("GSK.L", "GSK"), ("Benchmark", "FTSE 100")]],
        "format": "number",
        "markers": [
            {"x": snap(g_w.index, "2022-08-11"), "label": "Zantac sell-off"},
            {"x": snap(g_w.index, "2024-10-09"), "label": "Settlement"},
        ],
    }
    gr = g.pct_change() * 100
    facts["gsk days aug 2022"] = gr.loc["2022-08-08":"2022-08-19"].round(2).to_dict()
    facts["gsk days oct 2024"] = gr.loc["2024-10-07":"2024-10-14"].round(2).to_dict()
    for day in ["2022-07-29", "2022-08-09", "2022-08-11", "2022-08-31", "2022-12-30", "2024-10-08", "2024-10-10", "2024-12-31"]:
        d = snap(g.index, day)
        facts[f"gsk {d}"] = g.loc[d].round(1).to_dict()
        facts[f"gsk rebased {d}"] = g_r.loc[d].round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

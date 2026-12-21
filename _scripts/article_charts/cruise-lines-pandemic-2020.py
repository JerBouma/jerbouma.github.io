"""The charts of /articles/cruise-lines-pandemic-2020.

Writes assets/data/article-charts/cruise-lines-pandemic-2020.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cruise-lines-pandemic-2020.py

The accounts are those of Carnival Corporation & plc (CCL), whose year ends on 30 November, and
Royal Caribbean Group (RCL), whose year ends on 31 December, in US dollars as FinancialModelingPrep
reports them. The share prices are set against the S&P 500 (^GSPC). Melco Resorts &
Entertainment (MLCO) against the S&P 500 is the Then and Now.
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

SLUG = "cruise-lines-pandemic-2020"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"
LINES = ["CCL", "RCL"]
NAMES = {"CCL": "Carnival", "RCL": "Royal Caribbean", "Benchmark": "S&P 500", "MLCO": "Melco"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def field(frame, name):
    f = frame.xs(name, level=1).astype(float)
    f.columns = f.columns.astype(str)
    return f


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    out = frame.groupby(dates.to_period("W-FRI")).tail(1)
    if frame.index[0] not in out.index:
        out = pd.concat([frame.iloc[[0]], out]).sort_index()
    return out


def snap(index, day):
    return next(d for d in index if d >= day)


def rebase(close: pd.DataFrame, day: str) -> pd.DataFrame:
    close = close.loc[day:].dropna()
    return close / close.iloc[0] * 100


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # quarterly and yearly accounts
    q = toolkit(LINES, key, "2019-01-01", "2022-12-31", quarterly=True)
    q_revenue = field(q.get_income_statement(), "Revenue") / 1e9
    quarters = list(q_revenue.columns)

    y = toolkit(LINES, key, "2017-01-01", "2025-12-31")
    inc = y.get_income_statement()
    bs = y.get_balance_sheet_statement()
    revenue = field(inc, "Revenue") / 1e9
    operating = field(inc, "Operating Income") / 1e9
    net = field(inc, "Net Income") / 1e9
    interest = field(inc, "Interest Expense") / 1e9
    shares = field(inc, "Weighted Average Shares") / 1e6
    cash = field(bs, "Cash and Short Term Investments") / 1e9
    debt = field(bs, "Total Debt") / 1e9
    equity = field(bs, "Total Equity") / 1e9
    years = [str(i) for i in range(2019, 2026)]

    # 1. revenue, quarterly 2019 to 2022 and yearly 2019 to 2025
    out["crz-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Carnival and Royal Caribbean",
        "subtitle": "Billions of US dollars, by quarter 2019 to 2022 and by year 2019 to 2025",
        "note": [
            "Carnival's year ends on 30 November, so its quarters run from December to February, March to May, June to August and September to November; Royal Caribbean's follow the calendar. Its 2020 is the year to 30 November 2020.",
            "Royal Caribbean reported negative revenue of $34 million for the third quarter of 2020, when its ships did not sail and adjustments to earlier bookings outweighed what came in.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "By quarter, 2019 to 2022", "x": quarters, "series": [
                {"name": NAMES[t], "data": values(q_revenue.loc[t, quarters], 3)} for t in LINES
            ], "format": "number", "markers": [{"x": "2020Q2", "label": "No Sail Order"}, {"x": "2021Q3", "label": "Sailing again"}]},
            {"type": "bar", "label": "By year, 2019 to 2025", "x": years, "series": [
                {"name": NAMES[t], "data": values(revenue.loc[t, years], 2)} for t in LINES
            ], "format": "number"},
        ],
    }
    facts["quarterly revenue bn"] = q_revenue.round(3).to_dict()
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["revenue total bn"] = revenue.sum().round(2).to_dict()
    facts["operating income bn"] = operating.round(2).to_dict()
    facts["operating margin %"] = (operating / revenue * 100).round(1).to_dict()
    facts["net income bn"] = net.round(2).to_dict()
    facts["net loss 2020-2022 bn"] = net[["2020", "2021", "2022"]].sum(axis=1).round(2).to_dict()
    facts["interest expense bn"] = interest.round(2).to_dict()

    # 2. debt of each, 3. number of shares
    out["crz-debt"] = {
        "type": "bar",
        "title": "Debt of Carnival and Royal Caribbean",
        "subtitle": "Total debt in billions of US dollars at the end of each financial year, 2019 to 2025",
        "note": [
            "Total debt as FinancialModelingPrep reports it, including leases. Carnival's figures are at 30 November, Royal Caribbean's at 31 December.",
            "Carnival owed $11.5 billion at the end of its 2019 year and $35.9 billion at the end of 2022; Royal Caribbean $11.7 billion and $24.0 billion.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": NAMES[t], "data": values(debt.loc[t, years], 1)} for t in LINES
        ],
        "format": "number",
    }
    share_index = shares.loc[:, years].div(shares["2019"], axis=0) * 100
    out["crz-shares"] = {
        "type": "line",
        "title": "Number of shares of Carnival and Royal Caribbean",
        "subtitle": "Average shares in issue during each financial year, 2019 = 100, 2019 to 2025",
        "note": [
            "The weighted average number of shares in issue during the year, without the effect of options and convertible notes. In 2019 Carnival had about 690 million shares (Carnival Corporation and Carnival plc together) and Royal Caribbean about 209 million.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": NAMES[t], "data": values(share_index.loc[t], 1)} for t in LINES
        ],
        "format": "number",
    }
    facts["cash bn"] = cash.loc[:, years].round(2).to_dict()
    facts["debt bn"] = debt.round(2).to_dict()
    facts["equity bn"] = equity.loc[:, years].round(2).to_dict()
    facts["shares m"] = shares.loc[:, years].round(0).to_dict()
    facts["shares 2019 = 100"] = share_index.round(1).to_dict()

    # 4. share prices against the S&P 500, 31 December 2019 = 100
    p = toolkit(LINES, key, "2019-12-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][LINES + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    rebased = rebase(close, "2019-12-31")
    short = rebased.loc[:"2022-12-31"]
    w = weekly(rebased)
    cols = LINES + ["Benchmark"]
    out["crz-price"] = {
        "type": "tabs",
        "title": "Share prices of Carnival and Royal Caribbean against the S&P 500",
        "subtitle": "Daily close, 31 December 2019 = 100, 2020 to 2022 and 2020 to 2025",
        "note": [
            "Closing prices adjusted for share splits, without dividends. Carnival is its New York listing (CCL). The long tab shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2020 to 2022", "x": list(short.index), "series": [
                {"name": NAMES[c], "data": values(short[c], 1)} for c in cols
            ], "format": "number", "markers": [
                {"x": snap(short.index, "2020-03-13"), "label": "No Sail Order"},
                {"x": snap(short.index, "2022-10-10"), "label": "Carnival's low"},
            ]},
            {"type": "line", "label": "2020 to 2025", "x": list(w.index), "series": [
                {"name": NAMES[c], "data": values(w[c], 1)} for c in cols
            ], "format": "number"},
        ],
    }
    facts["close 31 Dec 2019"] = close.loc["2019-12-31"].round(2).to_dict()
    facts["low 2020-2022"] = {c: [short[c].idxmin(), round(float(short[c].min()), 1)] for c in short.columns}
    low20 = rebased.loc[:"2020-12-31"]
    facts["low 2020"] = {c: [low20[c].idxmin(), round(float(low20[c].min()), 1)] for c in low20.columns}
    for day in ["2020-03-13", "2020-12-31", "2021-06-30", "2021-12-31", "2022-10-10", "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]:
        d = snap(rebased.index, day)
        facts[f"rebased {d}"] = rebased.loc[d].round(1).to_dict()

    # 5. Then and Now: Melco against the S&P 500, 31 December 2021 = 100
    m = toolkit(["MLCO"], key, "2021-12-01", "2025-12-31", benchmark_ticker="^GSPC")
    mc = m.get_historical_data()["Close"][["MLCO", "Benchmark"]].astype(float)
    mc.index = mc.index.astype(str)
    mr = rebase(mc, "2021-12-31")
    mq = toolkit(["MLCO"], key, "2019-01-01", "2023-12-31", quarterly=True)
    m_revenue = mq.get_income_statement().loc["Revenue"].astype(float) / 1e9
    my = toolkit(["MLCO"], key, "2019-01-01", "2025-12-31")
    m_inc = my.get_income_statement()
    m_bs = my.get_balance_sheet_statement()
    out["crz-then-now"] = {
        "type": "line",
        "title": "Share price of Melco Resorts against the S&P 500",
        "subtitle": "Daily close, 31 December 2021 = 100, 2022 to 2023",
        "note": [
            "Closing prices of Melco's American depositary shares (MLCO), without dividends.",
            "Melco's revenue was $0.24 billion in the third quarter of 2022, against $1.44 billion in the third quarter of 2019. Its total debt, including leases, was $4.8 billion at the end of 2019 and $8.7 billion at the end of 2022.",
        ],
        "source": PRICES,
        "x": list(mr.loc[:"2023-12-29"].index),
        "series": [
            {"name": "Melco", "data": values(mr.loc[:"2023-12-29", "MLCO"], 1)},
            {"name": "S&P 500", "data": values(mr.loc[:"2023-12-29", "Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [
            {"x": snap(mr.index, "2022-07-11"), "label": "Casinos closed"},
            {"x": snap(mr.index, "2023-01-09"), "label": "Travel rules dropped"},
        ],
    }
    facts["mlco close 31 Dec 2021"] = mc.loc["2021-12-31"].round(2).to_dict()
    mr23 = mr.loc[:"2023-12-29"]
    facts["mlco low"] = [mr23["MLCO"].idxmin(), round(float(mr23["MLCO"].min()), 1)]
    facts["mlco high"] = [mr23["MLCO"].idxmax(), round(float(mr23["MLCO"].max()), 1)]
    for day in ["2022-07-11", "2022-10-31", "2022-12-30", "2023-01-09", "2023-01-27", "2023-12-29", "2025-12-31"]:
        d = snap(mr.index, day)
        facts[f"mlco rebased {d}"] = mr.loc[d].round(1).to_dict()
    facts["mlco quarterly revenue bn"] = {str(k): round(float(v), 3) for k, v in m_revenue.items()}
    facts["mlco revenue bn"] = {str(k): round(float(v) / 1e9, 2) for k, v in m_inc.loc["Revenue"].items()}
    facts["mlco net income bn"] = {str(k): round(float(v) / 1e9, 2) for k, v in m_inc.loc["Net Income"].items()}
    facts["mlco debt bn"] = {str(k): round(float(v) / 1e9, 2) for k, v in m_bs.loc["Total Debt"].items()}
    facts["mlco shares m"] = {str(k): round(float(v) / 1e6) for k, v in m_inc.loc["Weighted Average Shares"].items()}
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

"""The charts of /articles/airlines-pandemic-2020.

Writes assets/data/article-charts/airlines-pandemic-2020.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/airlines-pandemic-2020.py

The accounts are those of American Airlines Group (AAL), Delta Air Lines (DAL) and United
Airlines Holdings (UAL), in US dollars by calendar year and quarter, as FinancialModelingPrep
reports them. The share prices are set against the S&P 500 (^GSPC). Boeing (BA) against the
S&P 500 is the Then and Now.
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

SLUG = "airlines-pandemic-2020"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"
AIRLINES = ["AAL", "DAL", "UAL"]
NAMES = {"AAL": "American", "DAL": "Delta", "UAL": "United"}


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
    q = toolkit(AIRLINES, key, "2019-01-01", "2021-12-31", quarterly=True)
    q_revenue = field(q.get_income_statement(), "Revenue") / 1e9
    quarters = list(q_revenue.columns)

    y = toolkit(AIRLINES, key, "2017-01-01", "2025-12-31")
    inc = y.get_income_statement()
    bs = y.get_balance_sheet_statement()
    revenue = field(inc, "Revenue") / 1e9
    operating = field(inc, "Operating Income") / 1e9
    shares = field(inc, "Weighted Average Shares") / 1e6
    cash = field(bs, "Cash and Short Term Investments") / 1e9
    debt = field(bs, "Total Debt") / 1e9
    years = [str(i) for i in range(2019, 2026)]

    # 1. revenue, quarterly 2019 to 2021 and yearly 2019 to 2025
    out["apd-revenue"] = {
        "type": "tabs",
        "title": "Revenue of American, Delta and United",
        "subtitle": "Billions of US dollars, by quarter 2019 to 2021 and by year 2019 to 2025",
        "note": [
            "Revenue of the listed parent companies, American Airlines Group, Delta Air Lines and United Airlines Holdings, as FinancialModelingPrep reports them, in calendar quarters and years.",
            "In the second quarter of 2019 the three together took in $35.9 billion, and in the second quarter of 2020 $4.6 billion. For the whole of 2020 their revenue was $49.8 billion, against $136.0 billion in 2019.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "By quarter, 2019 to 2021", "x": quarters, "series": [
                {"name": NAMES[t], "data": values(q_revenue.loc[t, quarters], 2)} for t in AIRLINES
            ], "format": "number", "markers": [{"x": "2020Q2", "label": "Lockdowns"}]},
            {"type": "bar", "label": "By year, 2019 to 2025", "x": years, "series": [
                {"name": NAMES[t], "data": values(revenue.loc[t, years], 2)} for t in AIRLINES
            ], "format": "number"},
        ],
    }
    facts["quarterly revenue bn"] = q_revenue.round(2).to_dict()
    facts["quarterly revenue total bn"] = q_revenue.sum().round(2).to_dict()
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["revenue total bn"] = revenue.sum().round(2).to_dict()
    facts["revenue total 2020 vs 2019 %"] = round(float((revenue["2020"].sum() / revenue["2019"].sum() - 1) * 100), 1)
    facts["operating income bn"] = operating.round(2).to_dict()
    facts["operating income total bn"] = operating.sum().round(2).to_dict()
    facts["operating margin total %"] = (operating.sum() / revenue.sum() * 100).round(1).to_dict()

    # 2. cash and debt of the three together, and 3. their number of shares
    share_index = shares.loc[:, years].div(shares["2019"], axis=0) * 100
    out["apd-cash-debt"] = {
        "type": "bar",
        "title": "Cash and debt of American, Delta and United",
        "subtitle": "The three together, billions of US dollars at 31 December, 2019 to 2025",
        "note": [
            "Cash is cash, cash equivalents and short-term investments, because American keeps most of its cash in short-term investments. Debt is total debt as FinancialModelingPrep reports it, including leases, which the three have carried on their balance sheets since 2019.",
            "At the end of 2019 the three together held $11.7 billion of cash and owed $71.2 billion; at the end of 2021 the figures were $42.2 billion and $120.2 billion, and at the end of 2025 $23.1 billion and $88.1 billion.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Cash", "data": values(cash.loc[AIRLINES, years].sum(), 1)},
            {"name": "Debt", "data": values(debt.loc[AIRLINES, years].sum(), 1)},
        ],
        "format": "number",
    }
    out["apd-shares"] = {
        "type": "line",
        "title": "Number of shares of American, Delta and United",
        "subtitle": "Average shares in issue during each year, 2019 = 100, 2019 to 2025",
        "note": [
            "The weighted average number of shares in issue during the year, without the effect of options, warrants and convertible bonds. In 2019 American had about 443 million shares, Delta about 651 million and United about 251 million.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": NAMES[t], "data": values(share_index.loc[t], 1)} for t in AIRLINES
        ],
        "format": "number",
    }
    facts["cash bn"] = cash.loc[:, years].round(2).to_dict()
    facts["cash total bn"] = cash.loc[:, years].sum().round(2).to_dict()
    facts["debt bn"] = debt.loc[:, years].round(2).to_dict()
    facts["debt total bn"] = debt.loc[:, years].sum().round(2).to_dict()
    facts["shares m"] = shares.loc[:, years].round(0).to_dict()
    facts["shares 2019 = 100"] = share_index.round(1).to_dict()

    # 4. share prices against the S&P 500, 31 December 2019 = 100
    p = toolkit(AIRLINES, key, "2019-12-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][AIRLINES + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    rebased = rebase(close, "2019-12-31")
    short = rebased.loc[:"2021-12-31"]
    w = weekly(rebased)
    names = {**NAMES, "Benchmark": "S&P 500"}
    out["apd-price"] = {
        "type": "tabs",
        "title": "Share prices of American, Delta and United against the S&P 500",
        "subtitle": "Daily close, 31 December 2019 = 100, 2020 to 2021 and 2020 to 2025",
        "note": [
            "Closing prices adjusted for share splits, without dividends. The long tab shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2020 to 2021", "x": list(short.index), "series": [
                {"name": names[c], "data": values(short[c], 1)} for c in AIRLINES + ["Benchmark"]
            ], "format": "number"},
            {"type": "line", "label": "2020 to 2025", "x": list(w.index), "series": [
                {"name": names[c], "data": values(w[c], 1)} for c in AIRLINES + ["Benchmark"]
            ], "format": "number"},
        ],
    }
    facts["close 31 Dec 2019"] = close.loc["2019-12-31"].round(2).to_dict()
    facts["low 2020"] = {c: [short[c].idxmin(), round(float(short[c].min()), 1)] for c in short.columns}
    for day in ["2020-03-27", "2020-12-31", "2021-12-31", "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]:
        d = snap(rebased.index, day)
        facts[f"rebased {d}"] = rebased.loc[d].round(1).to_dict()

    # 5. Then and Now: Boeing against the S&P 500, 29 December 2023 = 100
    b = toolkit(["BA"], key, "2023-12-01", "2025-12-31", benchmark_ticker="^GSPC")
    bc = b.get_historical_data()["Close"][["BA", "Benchmark"]].astype(float)
    bc.index = bc.index.astype(str)
    br = rebase(bc, "2023-12-29")
    bq = toolkit(["BA"], key, "2023-01-01", "2025-12-31", quarterly=True)
    b_shares = bq.get_income_statement().loc["Weighted Average Shares"].astype(float) / 1e6
    out["apd-then-now"] = {
        "type": "line",
        "title": "Share price of Boeing against the S&P 500",
        "subtitle": "Daily close, 29 December 2023 = 100, to 31 December 2025",
        "note": [
            "Closing prices without dividends. The average number of Boeing shares in issue was about 619 million in the third quarter of 2024 and about 757 million in the third quarter of 2025, after the share sale of October 2024.",
        ],
        "source": PRICES,
        "x": list(br.index),
        "series": [
            {"name": "Boeing", "data": values(br["BA"], 1)},
            {"name": "S&P 500", "data": values(br["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [
            {"x": snap(br.index, "2024-01-08"), "label": "Door panel"},
            {"x": snap(br.index, "2024-09-13"), "label": "Strike"},
            {"x": snap(br.index, "2024-10-28"), "label": "Share sale"},
        ],
    }
    facts["ba close 29 Dec 2023"] = bc.loc["2023-12-29"].round(2).to_dict()
    for day in ["2024-01-08", "2024-09-13", "2024-10-28", "2024-12-31", "2025-12-31"]:
        d = snap(br.index, day)
        facts[f"ba rebased {d}"] = br.loc[d].round(1).to_dict()
    facts["ba low"] = [br["BA"].idxmin(), round(float(br["BA"].min()), 1)]
    facts["ba quarterly shares m"] = {str(k): round(float(v)) for k, v in b_shares.items()}
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

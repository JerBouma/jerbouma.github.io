"""The charts of /articles/unilever-kraft-heinz-bid-2017.

Writes assets/data/article-charts/unilever-kraft-heinz-bid-2017.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/unilever-kraft-heinz-bid-2017.py

Unilever (ULVR.L, the London line) reports in euros and its financial year is the calendar year;
its benchmark is the FTSE 100 (^FTSE). Kraft Heinz (KHC) is the bidder. Anglo American (AAL.L)
and BHP's approach of 2024 are the Then and Now, against the FTSE 100.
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

SLUG = "unilever-kraft-heinz-bid-2017"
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


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. the bid weekend, daily, 16 February 2017 = 100
    p = toolkit(["ULVR.L"], key, "2016-12-01", "2017-06-30", benchmark_ticker="^FTSE").get_historical_data()["Close"][["ULVR.L", "Benchmark"]].astype(float)
    p.index = p.index.astype(str)
    p = p.dropna()
    bid = p.loc["2017-01-03":"2017-06-30"]
    bid = bid / bid.loc["2017-02-16"] * 100
    out["ukh-bid"] = {
        "type": "line",
        "title": "Share price of Unilever against the FTSE 100",
        "subtitle": "Daily close, 16 February 2017 = 100, January to June 2017",
        "note": [
            "16 February 2017 is the last close before the offer became public. The price is Unilever's London line, in pence, without dividends and as adjusted by the data provider, so it can differ from the prices quoted at the time.",
        ],
        "source": PRICES,
        "x": list(bid.index),
        "series": [{"name": n, "data": values(bid[c], 1)} for c, n in [("ULVR.L", "Unilever"), ("Benchmark", "FTSE 100")]],
        "format": "number",
        "markers": [
            {"x": "2017-02-17", "label": "Offer"},
            {"x": "2017-04-06", "label": "Unilever's plan"},
        ],
    }
    r = p.pct_change() * 100
    for day in ["2017-02-17", "2017-02-20", "2017-02-21", "2017-02-22", "2017-04-06"]:
        facts[f"move {day}"] = r.loc[day].round(2).to_dict()
    for day in ["2017-02-17", "2017-02-20", "2017-02-22", "2017-04-06", "2017-06-30"]:
        facts[f"bid chart {day}"] = bid.loc[day].round(1).to_dict()

    # 2. operating margin, 2010 to 2025, and 3. cash to shareholders and debt
    y = toolkit(["ULVR.L"], key, "2009-01-01", "2025-12-31")
    inc = y.get_income_statement()
    cf = y.get_cash_flow_statement()
    bal = y.get_balance_sheet_statement()
    revenue = row(inc, "Revenue")
    operating = row(inc, "Operating Income")
    margin = operating / revenue
    years = [str(i) for i in range(2010, 2026)]
    out["ukh-margin"] = {
        "type": "line",
        "area": True,
        "title": "Operating margin of Unilever",
        "subtitle": "Operating income as a share of revenue, 2010 to 2025",
        "note": [
            "This is the reported operating margin, after restructuring costs and one-off gains. Unilever's target of 20% by 2020 was for its own underlying margin, which leaves those out; that margin was 18.5% in 2020.",
            "2018 is lifted by the gain on selling the spreads business to KKR. The figures for 2025 are for Unilever without its ice cream business, which it demerged in December 2025.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Operating margin", "data": values(margin[years], 4)}],
        "format": "percent",
        "markers": [{"x": "2017", "label": "Offer"}, {"x": "2018", "label": "Spreads sold"}],
    }
    facts["revenue bn"] = (revenue / 1e9).round(2).to_dict()
    facts["operating income bn"] = (operating / 1e9).round(2).to_dict()
    facts["operating margin %"] = (margin * 100).round(1).to_dict()
    facts["net income bn"] = (row(inc, "Net Income") / 1e9).round(2).to_dict()
    facts["shares m"] = (row(inc, "Weighted Average Shares") / 1e6).round(0).to_dict()

    cy = [str(i) for i in range(2012, 2026)]
    buybacks = -row(cf, "Common Stock Purchased") / 1e9
    dividends = -row(cf, "Dividends Paid") / 1e9
    fcf = row(cf, "Free Cash Flow") / 1e9
    debt = row(bal, "Total Debt") / 1e9
    out["ukh-cash"] = {
        "type": "tabs",
        "title": "Cash paid to shareholders and debt of Unilever",
        "subtitle": "Billions of euros, 2012 to 2025",
        "note": [
            "Buybacks are the cash spent on buying back Unilever's own shares in the year, and dividends the cash paid out. Debt is all borrowings at the end of each year, short and long term.",
        ],
        "source": SOURCE,
        "tabs": [
            {
                "type": "bar",
                "stack": True,
                "label": "Paid to shareholders",
                "x": cy,
                "series": [
                    {"name": "Dividends", "data": values(dividends[cy], 2)},
                    {"name": "Buybacks", "data": values(buybacks[cy], 2)},
                ],
                "format": "number",
                "markers": [{"x": "2017", "label": "Offer"}],
            },
            {
                "type": "bar",
                "label": "Debt",
                "x": cy,
                "series": [{"name": "Total debt", "data": values(debt[cy], 2)}],
                "format": "number",
                "markers": [{"x": "2017", "label": "Offer"}],
            },
        ],
    }
    facts["buybacks bn"] = buybacks.round(2).to_dict()
    facts["dividends bn"] = dividends.round(2).to_dict()
    facts["free cash flow bn"] = fcf.round(2).to_dict()
    facts["total debt bn"] = debt.round(2).to_dict()
    facts["paid out 2017+2018"] = round(float(buybacks[["2017", "2018"]].sum() + dividends[["2017", "2018"]].sum()), 2)
    facts["fcf 2017+2018"] = round(float(fcf[["2017", "2018"]].sum()), 2)

    # 4. the target against the bidder, weekly, 16 February 2017 = 100
    c = toolkit(["ULVR.L", "KHC"], key, "2016-12-01", "2025-12-31", benchmark_ticker="^FTSE").get_historical_data()["Close"][["ULVR.L", "KHC", "Benchmark"]].astype(float)
    c.index = c.index.astype(str)
    c = c.dropna()
    long = c.loc["2017-02-16":]
    long = long / long.iloc[0] * 100
    names = [("ULVR.L", "Unilever"), ("KHC", "Kraft Heinz"), ("Benchmark", "FTSE 100")]
    short = weekly(long.loc[:"2019-12-31"])
    full = weekly(long)
    marks = [{"x": "2019-02-22", "label": "Kraft Heinz write-down"}]
    out["ukh-price"] = {
        "type": "tabs",
        "title": "Share prices of Unilever and Kraft Heinz against the FTSE 100",
        "subtitle": "Weekly close, 16 February 2017 = 100",
        "note": [
            "Prices are without dividends, each in its own currency: Unilever in pence in London, Kraft Heinz in dollars in New York. The FTSE 100 is the index of the largest companies listed in London.",
            "Prices are as adjusted by the data provider for changes in the number of shares, including the consolidation of eight new Unilever shares for every nine in December 2025. They do not include the shares of the ice cream business that Unilever's shareholders received at the same time, so from then on Unilever's line understates what a shareholder held by a few percent.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2017 to 2019", "x": list(short.index), "series": [{"name": n, "data": values(short[k], 1)} for k, n in names], "format": "number", "markers": marks},
            {"type": "line", "label": "2017 to 2025", "x": list(full.index), "series": [{"name": n, "data": values(full[k], 1)} for k, n in names], "format": "number", "markers": marks},
        ],
    }
    for day in ["2017-12-29", "2018-12-31", "2019-02-21", "2019-02-22", "2019-12-31", "2024-12-31", "2025-12-31"]:
        facts[f"long {day}"] = long.loc[day].round(1).to_dict()
    facts["khc move 2019-02-22"] = round(float(c["KHC"].pct_change().loc["2019-02-22"] * 100), 2)
    facts["unilever high"] = [long["ULVR.L"].idxmax(), round(float(long["ULVR.L"].max()), 1)]
    facts["unilever close 2025-12-31 pence"] = round(float(c["ULVR.L"].iloc[-1]), 1)
    facts["last date"] = c.index[-1]

    # 5. Then and Now: Anglo American and BHP, daily, 24 April 2024 = 100
    a = toolkit(["AAL.L"], key, "2024-03-01", "2024-12-31", benchmark_ticker="^FTSE").get_historical_data()["Close"][["AAL.L", "Benchmark"]].astype(float)
    a.index = a.index.astype(str)
    a = a.dropna()
    an = a.loc["2024-04-02":"2024-12-31"]
    an = an / an.loc["2024-04-24"] * 100
    out["ukh-then-now"] = {
        "type": "line",
        "title": "Share price of Anglo American against the FTSE 100",
        "subtitle": "Daily close, 24 April 2024 = 100, April to December 2024",
        "note": [
            "24 April 2024 is the last close before BHP's approach became public. Prices are without dividends, in pence in London, as adjusted by the data provider.",
        ],
        "source": PRICES,
        "x": list(an.index),
        "series": [{"name": n, "data": values(an[k], 1)} for k, n in [("AAL.L", "Anglo American"), ("Benchmark", "FTSE 100")]],
        "format": "number",
        "markers": [
            {"x": "2024-04-25", "label": "BHP approach"},
            {"x": "2024-05-29", "label": "BHP walks away"},
        ],
    }
    ra = a.pct_change() * 100
    for day in ["2024-04-25", "2024-05-14", "2024-05-29"]:
        facts[f"anglo move {day}"] = ra.loc[day].round(2).to_dict()
    facts["anglo high"] = [an["AAL.L"].idxmax(), round(float(an["AAL.L"].max()), 1)]
    for day in ["2024-05-29", "2024-12-31"]:
        facts[f"anglo {day}"] = an.loc[day].round(1).to_dict()

    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

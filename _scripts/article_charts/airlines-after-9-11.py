"""The charts of /articles/airlines-after-9-11.

Writes assets/data/article-charts/airlines-after-9-11.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/airlines-after-9-11.py

The yearly accounts are those of Southwest Airlines (LUV) and of the parent companies of
American (AMR, now American Airlines Group, AAL), United (UAL) and Delta (DAL), in US dollars, as
FinancialModelingPrep reports them. The old shares of AMR, UAL Corporation and Delta from before
their bankruptcies are not in the data, so the share price chart shows Southwest against the
S&P 500 (^GSPC). Jet2 (JET2.L) against the FTSE 100 (^FTSE) is the Then and Now.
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

SLUG = "airlines-after-9-11"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"
MAJORS = ["AAL", "DAL", "UAL"]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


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

    # yearly accounts, 2000 to 2025, US dollars
    y = toolkit(["LUV"] + MAJORS, key, "2000-01-01", "2025-12-31")
    inc = y.get_income_statement()
    bs = y.get_balance_sheet_statement()

    def field(frame, name):
        f = frame.xs(name, level=1).astype(float)
        f.columns = f.columns.astype(str)
        return f

    revenue = field(inc, "Revenue") / 1e9
    operating = field(inc, "Operating Income") / 1e9
    equity = field(bs, "Total Equity") / 1e9
    years = [str(i) for i in range(2000, 2007)]
    all_years = [str(i) for i in range(2000, 2026)]

    # 1. revenue, 2000 = 100
    rev_index = pd.DataFrame({
        "Southwest": revenue.loc["LUV"] / revenue.loc["LUV", "2000"] * 100,
        "American, United and Delta": revenue.loc[MAJORS].sum() / revenue.loc[MAJORS, "2000"].sum() * 100,
    })
    out["a911-revenue"] = {
        "type": "line",
        "title": "Revenue of Southwest and of American, United and Delta",
        "subtitle": "Calendar years, 2000 to 2006, 2000 = 100",
        "note": [
            "Revenue of Southwest Airlines and the summed revenue of the parent companies of American (AMR), United (UAL Corporation) and Delta, as FinancialModelingPrep reports them, each set to 100 in 2000. In 2000 the three larger airlines together took in about $56 billion and Southwest about $5.6 billion. American's figures include TWA, whose assets it bought in April 2001, so the fall of the three is somewhat larger than the chart shows.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Southwest", "data": values(rev_index["Southwest"].loc[years], 1)},
            {"name": "American, United and Delta", "data": values(rev_index["American, United and Delta"].loc[years], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2001", "label": "11 September"}],
    }
    facts["revenue bn"] = revenue.loc[:, years].round(2).to_dict()
    facts["revenue index"] = rev_index.loc[years].round(1).to_dict()

    # 2. operating margin, 2000 to 2006 and 2000 to 2025
    margin = pd.DataFrame({
        "Southwest": operating.loc["LUV"] / revenue.loc["LUV"],
        "American, United and Delta": operating.loc[MAJORS].sum() / revenue.loc[MAJORS].sum(),
    })
    out["a911-margin"] = {
        "type": "tabs",
        "title": "Operating margin of Southwest and of American, United and Delta",
        "subtitle": "Operating income as a share of revenue, calendar years, 2000 to 2025",
        "note": [
            "Operating income divided by revenue, as FinancialModelingPrep reports them. For American, United and Delta it is their summed operating income over their summed revenue. Operating income leaves out interest and the reorganisation gains and losses of the bankruptcies. Southwest booked its federal grants, $235 million in 2001 and $271 million in 2003, below operating income, so its margin here is without them. For 2002 and 2003 FinancialModelingPrep's operating income for Southwest ($340 million and $380 million) is lower than in its own annual report for 2003 ($417 million and $483 million, margins of about 7.6% and 8.1%).",
            "From 2008 the three are larger groups: Delta took over Northwest in 2008, United merged with Continental in 2010 and American with US Airways in 2013.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2000 to 2006", "x": years, "series": [
                {"name": "Southwest", "data": values(margin["Southwest"].loc[years])},
                {"name": "American, United and Delta", "data": values(margin["American, United and Delta"].loc[years])},
            ], "format": "percent", "markers": [{"x": "2001", "label": "11 September"}]},
            {"type": "line", "label": "2000 to 2025", "x": all_years, "series": [
                {"name": "Southwest", "data": values(margin["Southwest"].loc[all_years])},
                {"name": "American, United and Delta", "data": values(margin["American, United and Delta"].loc[all_years])},
            ], "format": "percent", "markers": [{"x": "2001", "label": "11 September"}] },
        ],
    }
    facts["operating margin %"] = (margin * 100).round(1).to_dict()
    facts["operating income bn"] = operating.round(2).to_dict()
    facts["majors operating income 2001-2005 bn"] = round(float(operating.loc[MAJORS, "2001":"2005"].sum().sum()), 2)
    facts["luv revenue 2025 bn"] = round(float(revenue.loc["LUV", "2025"]), 2)

    # 3. shareholders' equity, 2000 to 2005
    eq_years = [str(i) for i in range(2000, 2005)]
    out["a911-equity"] = {
        "type": "bar",
        "title": "Shareholders' equity of Southwest and of American, United and Delta",
        "subtitle": "Billions of US dollars at 31 December, 2000 to 2004",
        "note": [
            "Total equity on the balance sheet as FinancialModelingPrep reports it: what the books say is left for shareholders after all debts and other obligations. Below zero, a company owes more than its assets are worth on its books. For American, United and Delta it is the sum of the three.",
            "The chart stops at 2004: United was in bankruptcy from December 2002 to February 2006 and Delta from September 2005 to April 2007, and the accounting for the bankruptcies moves their equity by tens of billions in 2005 and 2006.",
        ],
        "source": SOURCE,
        "x": eq_years,
        "series": [
            {"name": "Southwest", "data": values(equity.loc["LUV", eq_years], 1)},
            {"name": "American, United and Delta", "data": values(equity.loc[MAJORS, eq_years].sum(), 1)},
        ],
        "format": "number",
    }
    facts["equity bn"] = equity.loc[:, eq_years].round(2).to_dict()

    # 4. Southwest against the S&P 500, 10 September 2001 = 100
    p = toolkit(["LUV"], key, "2001-09-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["LUV", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    rebased = rebase(close, "2001-09-10")
    short = rebased.loc[:"2005-12-30"]
    w = weekly(rebased)
    events_short = [
        {"x": snap(short.index, "2002-12-09"), "label": "United bankrupt"},
        {"x": snap(short.index, "2005-09-14"), "label": "Delta bankrupt"},
    ]
    events_long = [
        {"x": snap(w.index, "2005-09-14"), "label": "Delta bankrupt"}
    ]
    out["a911-price"] = {
        "type": "tabs",
        "title": "Share price of Southwest Airlines against the S&P 500",
        "subtitle": "Daily close, 10 September 2001 = 100, 2001 to 2005 and 2001 to 2025",
        "note": [
            "Closing prices adjusted for share splits, without dividends. The shares of AMR, UAL Corporation and Delta from before their bankruptcies are not in the data, so the chart shows Southwest alone against the S&P 500. The long tab shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2001 to 2005", "x": list(short.index), "series": [
                {"name": "Southwest", "data": values(short["LUV"], 1)},
                {"name": "S&P 500", "data": values(short["Benchmark"], 1)},
            ], "format": "number", "markers": events_short},
            {"type": "line", "label": "2001 to 2025", "x": list(w.index), "series": [
                {"name": "Southwest", "data": values(w["LUV"], 1)},
                {"name": "S&P 500", "data": values(w["Benchmark"], 1)},
            ], "format": "number", "markers": events_long},
        ],
    }
    facts["price 10 Sep 2001"] = close.loc["2001-09-10"].round(2).to_dict()
    for day in ["2001-09-17", "2001-12-31", "2002-12-31", "2003-12-31", "2004-12-31", "2005-12-30", "2025-12-31"]:
        d = snap(rebased.index, day)
        facts[f"rebased {d}"] = rebased.loc[d].round(1).to_dict()
    facts["luv min 2001-2005"] = [short["LUV"].idxmin(), round(float(short["LUV"].min()), 1)]
    facts["luv max 2001-2025"] = [rebased["LUV"].idxmax(), round(float(rebased["LUV"].max()), 1)]

    # 5. Then and Now: Jet2 against the FTSE 100, 20 September 2019 = 100
    j = toolkit(["JET2.L"], key, "2019-09-01", "2020-02-21", benchmark_ticker="^FTSE")
    jc = j.get_historical_data()["Close"][["JET2.L", "Benchmark"]].astype(float)
    jc.index = jc.index.astype(str)
    jr = rebase(jc, "2019-09-20")
    out["a911-then-now"] = {
        "type": "line",
        "title": "Share price of Jet2 against the FTSE 100",
        "subtitle": "Daily close, 20 September 2019 = 100, to 21 February 2020",
        "note": [
            "The listed owner of Jet2, called Dart Group until 2020, on London's AIM market; the FTSE 100 is the index of the largest London-listed companies. 20 September 2019 was the last trading day before Thomas Cook went into liquidation. The chart ends on 21 February 2020, before the pandemic reached the travel shares.",
        ],
        "source": PRICES,
        "x": list(jr.index),
        "series": [
            {"name": "Jet2", "data": values(jr["JET2.L"], 1)},
            {"name": "FTSE 100", "data": values(jr["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": snap(jr.index, "2019-09-23"), "label": "Thomas Cook collapses"}],
    }
    facts["jet2 close 20 Sep 2019"] = jc.loc["2019-09-20"].round(2).to_dict()
    for day in ["2019-09-23", "2019-09-27", "2019-12-31", "2020-02-21"]:
        d = snap(jr.index, day)
        facts[f"jet2 rebased {d}"] = jr.loc[d].round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

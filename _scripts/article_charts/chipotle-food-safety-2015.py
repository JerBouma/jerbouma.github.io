"""The charts of /articles/chipotle-food-safety-2015.

Writes assets/data/article-charts/chipotle-food-safety-2015.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/chipotle-food-safety-2015.py

Chipotle's fiscal year is the calendar year, so the yearly statements need no relabelling. The
quarterly statements are labelled by the calendar quarter (2016Q1 is the quarter to 31 March
2016); the chart names them that way. Daily prices come from Yahoo Finance through the Toolkit
and are adjusted for the 50-for-1 share split of June 2024.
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

SLUG = "chipotle-food-safety-2015"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, **kwargs)


def prices(tickers, key, start, end) -> pd.DataFrame:
    tk = toolkit(tickers, key, start, end, benchmark_ticker="^GSPC", enforce_source="YahooFinance")
    close = tk.get_historical_data()["Close"][tickers + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    return close.loc[start:end].dropna()


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. share price against the S&P 500, 30 October 2015 (last close before the closures) = 100
    close = prices(["CMG"], key, "2015-01-02", "2025-12-31")
    rebased = close / close.loc["2015-10-30"] * 100
    w = weekly(rebased)
    w_short = w.loc[:"2018-12-31"]

    def snap(day):
        """The first weekly date on or after an event, so the marker sits on a value of the axis."""
        return next(d for d in w.index if d >= day)

    c = close["CMG"]
    record = c.loc[:"2015-10-30"].idxmax()
    low = c.loc["2015-10-30":"2018-12-31"].idxmin()
    events = [
        {"x": snap(record), "label": "Record"},
        {"x": snap("2015-11-02"), "label": "43 restaurants shut"},
        {"x": snap("2018-02-14"), "label": "Niccol named"},
    ]
    out["cmg-price"] = {
        "type": "tabs",
        "title": "Share price of Chipotle against the S&P 500",
        "subtitle": "30 October 2015 = 100",
        "note": [
            "Both lines are set to 100 on 30 October 2015, the last close before Chipotle shut 43 restaurants in Washington and Oregon, and show the last close of each week. Chipotle's price is adjusted for the 50-for-1 share split of June 2024, and neither line includes dividends.",
            "The longer tab uses a logarithmic scale, so the same distance up or down is the same percentage change.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2015 to 2018", "x": list(w_short.index), "series": [
                {"name": "Chipotle", "data": values(w_short["CMG"], 1)},
                {"name": "S&P 500", "data": values(w_short["Benchmark"], 1)},
            ], "format": "number", "markers": events},
            {"type": "line", "label": "2015 to 2025", "x": list(w.index), "log": True, "series": [
                {"name": "Chipotle", "data": values(w["CMG"], 1)},
                {"name": "S&P 500", "data": values(w["Benchmark"], 1)},
            ], "format": "number", "markers": [events[1], events[2]]},
        ],
    }
    facts["cmg record"] = [record, round(float(c.loc[record]), 3)]
    facts["cmg low"] = [low, round(float(c.loc[low]), 3)]
    facts["record to low %"] = round(float(c.loc[low] / c.loc[record] - 1) * 100, 1)
    facts["day after Niccol %"] = round(float(c.loc["2018-02-14"] / c.loc["2018-02-13"] - 1) * 100, 1)
    after = c.loc["2015-10-31":]
    facts["first close at or above record"] = after[after >= c.loc[record]].index[0]
    days = ["2015-11-02", "2015-12-31", "2016-12-30", "2017-12-29", low, "2018-12-31", "2019-12-31", "2024-12-31", "2025-12-31"]
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in days}
    facts["cmg close"] = {d: round(float(c.loc[d]), 2) for d in ["2015-10-30", "2024-12-31", "2025-12-31"]}

    # 2. quarterly revenue and operating income, 2014 to 2018
    q = toolkit(["CMG"], key, "2014-01-01", "2019-06-30", quarterly=True, enforce_source="FinancialModelingPrep")
    qi = q.get_income_statement().T.astype(float)
    qi.index = qi.index.astype(str)
    qi = qi.loc["2014Q1":"2018Q4"]
    labels = [f"{i[-2:]} {i[:4]}" for i in qi.index]
    out["cmg-quarters"] = {
        "type": "bar",
        "title": "Quarterly revenue of Chipotle",
        "subtitle": "First quarter of 2014 to fourth quarter of 2018, millions of dollars",
        "note": [
            "Chipotle's fiscal year is the calendar year, so Q1 2016 is the quarter to 31 March 2016. Revenue includes the restaurants opened during the period, which is why it fell by less than the sales of the restaurants that were already open.",
        ],
        "source": SOURCE,
        "x": labels,
        "series": [{"name": "Revenue", "data": values(qi["Revenue"] / 1e6, 1)}],
        "format": "number",
        "markers": [{"x": "Q4 2015", "label": "Outbreaks"}, {"x": "Q1 2018", "label": "Niccol named"}],
    }
    facts["quarterly m"] = (qi[["Revenue", "Operating Income", "Net Income"]] / 1e6).round(1).set_axis(labels).to_dict()
    facts["q1 2016 vs q1 2015 %"] = round(float(qi.loc["2016Q1", "Revenue"] / qi.loc["2015Q1", "Revenue"] - 1) * 100, 1)

    # 3 and 4. yearly accounts, 2006 (the year Chipotle listed) to 2025
    y = toolkit(["CMG"], key, "2005-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    inc = y.get_income_statement().T.astype(float)
    cf = y.get_cash_flow_statement().T.astype(float)
    inc.index = inc.index.astype(str)
    cf.index = cf.index.astype(str)
    years = [str(i) for i in range(2006, 2026)]
    short = [str(i) for i in range(2006, 2019)]
    inc, cf = inc.loc[years], cf.loc[years]

    margin = inc["Operating Income"] / inc["Revenue"]
    out["cmg-margin"] = {
        "type": "tabs",
        "title": "Operating margin of Chipotle",
        "subtitle": "Yearly, operating income as a share of revenue",
        "note": [
            "Operating margin is what is left of revenue after the cost of the food, the staff, the rent and the other costs of running the restaurants and the company.",
            "2016 to 2018 carry the costs of the outbreaks and of the extra advertising and promotions that followed; 2020 shows the pandemic.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "2006 to 2018", "x": short, "series": [{"name": "Operating margin", "data": values(margin.loc[short])}], "format": "percent",
             "markers": [{"x": "2015", "label": "Outbreaks"}]},
            {"type": "line", "label": "2006 to 2025", "x": years, "series": [{"name": "Operating margin", "data": values(margin)}], "format": "percent",
             "markers": [{"x": "2015", "label": "Outbreaks"}, {"x": "2018", "label": "Niccol"}]},
        ],
    }
    facts["margin"] = margin.round(4).to_dict()
    facts["net income bn"] = (inc["Net Income"] / 1e9).round(4).to_dict()
    facts["buybacks bn"] = (-cf["Common Stock Purchased"] / 1e9).round(3).to_dict()
    facts["cash from operations bn"] = (cf["Cash Flow from Operations"] / 1e9).round(3).to_dict()

    revenue = inc["Revenue"] / 1e9
    out["cmg-revenue"] = {
        "type": "bar",
        "title": "Revenue of Chipotle",
        "subtitle": "Yearly, 2006 to 2025, billions of dollars",
        "note": [
            "Chipotle's fiscal year is the calendar year, and the data starts in 2006, the year it listed. Revenue counts the sales of all restaurants, including the ones opened during the year.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Revenue", "data": values(revenue, 3)}],
        "format": "number",
        "markers": [{"x": "2015", "label": "Outbreaks"}, {"x": "2018", "label": "Niccol"}],
    }
    facts["revenue bn"] = revenue.round(3).to_dict()

    # 5. Then and Now: McDonald's after the E. coli outbreak of October 2024, 22 October 2024 = 100
    mc = prices(["MCD"], key, "2024-10-01", "2025-12-31")
    mr = mc.loc["2024-10-22":] / mc.loc["2024-10-22"] * 100
    out["cmg-then-now"] = {
        "type": "line",
        "title": "Share price of McDonald's against the S&P 500",
        "subtitle": "22 October 2024 = 100, to 31 December 2025",
        "note": [
            "Both lines are set to 100 on 22 October 2024, the last close before the news of the outbreak linked to the Quarter Pounder. The prices are daily closes and leave out dividends.",
        ],
        "source": PRICES,
        "x": list(mr.index),
        "series": [
            {"name": "McDonald's", "data": values(mr["MCD"], 1)},
            {"name": "S&P 500", "data": values(mr["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2024-10-23", "label": "Outbreak news"}],
    }
    m = mc["MCD"]
    facts["mcd"] = {"2024-10-22": round(float(m.loc["2024-10-22"]), 2), "2024-10-23": round(float(m.loc["2024-10-23"]), 2),
                    "day %": round(float(m.loc["2024-10-23"] / m.loc["2024-10-22"] - 1) * 100, 1),
                    "low": [m.loc["2024-10-23":].idxmin(), round(float(m.loc["2024-10-23":].min()), 2)],
                    "end": round(float(m.iloc[-1]), 2)}
    facts["mcd rebased"] = {d: mr.loc[d].round(1).to_dict() for d in ["2024-10-23", "2024-12-31", facts["mcd"]["low"][0], "2025-06-30", "2025-12-31"]}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

"""The charts of /articles/samsung-galaxy-note-7-recall.

Writes assets/data/article-charts/samsung-galaxy-note-7-recall.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/samsung-galaxy-note-7-recall.py

Samsung Electronics (005930.KS) in Korean won: daily closes against the KOSPI (^KS11), set to 100
at their closes on 1 September 2016, the day before the recall, and its quarterly and yearly
operating profit. LG Chem (051910.KS) against the KOSPI around the Chevrolet Bolt recall of
August 2021 is the Then and Now.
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

SLUG = "samsung-galaxy-note-7-recall"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def snap(index, day):
    return next(d for d in index if d >= day)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. share price against the KOSPI, 1 September 2016 = 100
    p = toolkit(["005930.KS"], key, "2016-06-01", "2025-12-31", benchmark_ticker="^KS11")
    close = p.get_historical_data()["Close"][["005930.KS", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["2016-07-01":].dropna()
    rebased = close / close.loc["2016-09-01"] * 100
    rebased.columns = ["Samsung Electronics", "KOSPI"]
    short = rebased.loc[:"2017-12-31"]
    long = weekly(rebased)
    for day in ["2016-09-01", "2016-10-10", "2016-10-11"]:
        if day not in long.index:
            long = pd.concat([long, rebased.loc[[day]]]).sort_index()
    long = long[~long.index.duplicated()]
    markers = [
        {"x": "2016-09-02", "label": "Recall"},
        {"x": "2016-10-11", "label": "Production ends"},
        {"x": "2017-01-23", "label": "Cause found"},
    ]
    long_markers = [{"x": snap(long.index, m["x"]), "label": m["label"]} for m in markers[:2]]
    out["gn7-price"] = {
        "type": "tabs",
        "title": "Share price of Samsung Electronics against the KOSPI",
        "subtitle": "Closes in Seoul, 1 September 2016 = 100",
        "note": [
            "Samsung Electronics' ordinary shares and the KOSPI are set to 100 at their closes on 1 September 2016, the day before the recall. Prices are adjusted for the 50-for-1 share split of May 2018, so they are a fiftieth of those quoted at the time, and they leave out dividends.",
            "Samsung Electronics is by far the largest company in the KOSPI, so part of the index's moves is Samsung's own and the gap between the two lines understates how Samsung did on its own.",
            "The first tab shows every trading day; the second the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "July 2016 to 2017", "x": list(short.index), "series": [
                {"name": "Samsung Electronics", "data": values(short["Samsung Electronics"], 1)},
                {"name": "KOSPI", "data": values(short["KOSPI"], 1)},
            ], "format": "number", "markers": markers},
            {"type": "line", "label": "July 2016 to 2025", "x": list(long.index), "series": [
                {"name": "Samsung Electronics", "data": values(long["Samsung Electronics"], 1)},
                {"name": "KOSPI", "data": values(long["KOSPI"], 1)},
            ], "format": "number", "markers": long_markers},
        ],
    }
    raw = close["005930.KS"]
    kospi = close["Benchmark"]
    for d in ["2016-08-18", "2016-08-19", "2016-08-23", "2016-09-02", "2016-09-09", "2016-09-12", "2016-10-05", "2016-10-06", "2016-10-07", "2016-10-10", "2016-10-11", "2016-10-12", "2016-10-13", "2016-10-14", "2016-10-27", "2016-11-30", "2016-12-29", "2017-01-23", "2017-04-21", "2017-12-28", "2025-12-30"]:
        i = raw.loc[:d].index[-1]
        prev = raw.loc[:d].index[-2]
        facts[f"close {d}"] = [i, raw[i], rebased.loc[i].round(1).to_dict(), "day %", round(float((raw[i] / raw[prev] - 1) * 100), 1), "kospi day %", round(float((kospi[i] / kospi[prev] - 1) * 100), 1)]
    before = raw.loc[:"2016-08-31"]
    full = toolkit(["005930.KS"], key, "1995-01-02", "2016-08-31").get_historical_data()["Close"]["005930.KS"].astype(float).dropna()
    facts["record before recall"] = [str(full.idxmax()), float(full.max())]
    after = raw.loc["2016-09-01":]
    facts["first record close after recall"] = after[after > full.max()].index[:3].tolist()
    oct_low = raw.loc["2016-10-11":"2016-12-31"]
    facts["low after 11 oct"] = [oct_low.idxmin(), float(oct_low.min()), round(float((oct_low.min() / raw["2016-10-10"] - 1) * 100), 1)]
    facts["first close >= 10 oct after"] = after.loc["2016-10-12":][after.loc["2016-10-12":] >= raw["2016-10-10"]].index[:1].tolist()
    facts["record close 2016"] = [raw.loc[:"2016-12-31"].idxmax(), float(raw.loc[:"2016-12-31"].max())]
    facts["end 2016 vs 1 sep %"] = round(float(rebased.loc[:"2016-12-31"].iloc[-1]["Samsung Electronics"] - 100), 1)
    facts["end 2017 vs 1 sep"] = rebased.loc[:"2017-12-31"].iloc[-1].round(1).to_dict()
    facts["end 2025 vs 1 sep"] = rebased.iloc[-1].round(1).to_dict()
    facts["end 2025 vs 10 oct 2016 x"] = round(float(raw.iloc[-1] / raw["2016-10-10"]), 2)

    # 2. operating profit per quarter, 2015 to 2017, and per year, 2010 to 2025, trillions of won
    q = toolkit(["005930.KS"], key, "2014-01-01", "2017-12-31", quarterly=True)
    qi = q.get_income_statement().T.astype(float)
    qi.index = [str(i) for i in qi.index]
    quarters = [f"{y}Q{n}" for y in (2015, 2016, 2017) for n in (1, 2, 3, 4)]
    q_op = qi["Operating Income"].loc[quarters] / 1e12
    q_rev = qi["Revenue"].loc[quarters] / 1e12
    y = toolkit(["005930.KS"], key, "2009-01-01", "2025-12-31")
    yi = y.get_income_statement().T.astype(float)
    yi.index = [str(i) for i in yi.index]
    years = [str(i) for i in range(2010, 2026)]
    y_op = yi["Operating Income"].loc[years] / 1e12
    y_rev = yi["Revenue"].loc[years] / 1e12
    y_margin = (yi["Operating Income"] / yi["Revenue"]).loc[years]
    q_labels = [f"{s[:4]} Q{s[-1]}" for s in quarters]
    out["gn7-profit"] = {
        "type": "tabs",
        "title": "Operating profit of Samsung Electronics",
        "subtitle": "Trillions of won, per quarter 2015 to 2017 and per year 2010 to 2025",
        "note": [
            "Operating profit of the whole company, in trillions of Korean won, as Samsung reports it under international accounting standards. Its year ends on 31 December.",
            "Samsung estimated the cost of the Note 7 at about 2.6 trillion won of lost operating profit in the third quarter of 2016 (its estimate fell from 7.8 to 5.2 trillion won) and about 3.5 trillion won in the two quarters after it. These are its own estimates of profit it missed, not one charge in the accounts.",
            "The chips, phones, screens and consumer electronics are all in these figures; the accounts in the data don't split them by division.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Quarters, 2015 to 2017", "x": q_labels, "series": [
                {"name": "Operating profit", "data": values(q_op, 2)},
            ], "format": "number", "markers": [{"x": "2016 Q3", "label": "Recall"}]},
            {"type": "bar", "label": "Years, 2010 to 2025", "x": years, "series": [
                {"name": "Operating profit", "data": values(y_op, 1)},
            ], "format": "number", "markers": [{"x": "2016", "label": "Note 7"}]},
        ],
    }
    facts["quarterly op tn"] = q_op.round(2).to_dict()
    facts["quarterly revenue tn"] = q_rev.round(1).to_dict()
    facts["quarterly op margin %"] = (q_op / q_rev * 100).round(1).to_dict()
    facts["yearly op tn"] = y_op.round(1).to_dict()
    facts["yearly revenue tn"] = y_rev.round(1).to_dict()
    facts["yearly op margin %"] = (y_margin * 100).round(1).to_dict()
    facts["revenue 2025 record?"] = bool(y_rev["2025"] == yi["Revenue"].max() / 1e12)
    facts["op 2016 vs 2015 %"] = round(float((y_op["2016"] / y_op["2015"] - 1) * 100), 1)

    # 3. Then and Now: LG Chem against the KOSPI, 19 August 2021 = 100, and its quarterly operating profit
    lg = toolkit(["051910.KS"], key, "2021-06-01", "2021-10-29", benchmark_ticker="^KS11")
    lc = lg.get_historical_data()["Close"][["051910.KS", "Benchmark"]].astype(float)
    lc.index = lc.index.astype(str)
    lc = lc.loc["2021-07-01":"2021-10-29"].dropna()
    lr = lc / lc.loc["2021-08-20"] * 100
    lr.columns = ["LG Chem", "KOSPI"]
    lq = toolkit(["051910.KS"], key, "2020-01-01", "2022-12-31", quarterly=True)
    li = lq.get_income_statement().T.astype(float)
    li.index = [str(i) for i in li.index]
    lquarters = [f"{y}Q{n}" for y in (2020, 2021, 2022) for n in (1, 2, 3, 4)]
    l_op = li["Operating Income"].loc[lquarters] / 1e12
    out["gn7-then-now"] = {
        "type": "tabs",
        "title": "Share price and operating profit of LG Chem",
        "subtitle": "Closes in Seoul, 20 August 2021 = 100; operating profit in trillions of won",
        "note": [
            "LG Chem's shares and the KOSPI are set to 100 at their closes on 20 August 2021, the last day of trading in Seoul before General Motors widened the recall to every Bolt it had built, without dividends.",
            "LG Energy Solution, the maker of the battery cells, belonged to LG Chem until it was listed on its own on 27 January 2022, so its costs are in LG Chem's accounts for 2021. Operating profit is that of the whole company, chemicals included.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Share price, July to October 2021", "x": list(lr.index), "series": [
                {"name": "LG Chem", "data": values(lr["LG Chem"], 1)},
                {"name": "KOSPI", "data": values(lr["KOSPI"], 1)},
            ], "format": "number", "markers": [{"x": "2021-08-23", "label": "All Bolts recalled"}, {"x": "2021-10-13", "label": "Cost agreed"}]},
            {"type": "bar", "label": "Operating profit, 2020 to 2022", "x": [f"{s[:4]} Q{s[-1]}" for s in lquarters], "series": [
                {"name": "Operating profit", "data": values(l_op, 2)},
            ], "format": "number", "markers": [{"x": "2021 Q3", "label": "Bolt recall"}]},
        ],
    }
    lgc = lc["051910.KS"]
    for d in ["2021-07-23", "2021-07-26", "2021-08-20", "2021-08-23", "2021-10-13", "2021-10-14", "2021-10-29"]:
        i = lgc.loc[:d].index[-1]
        prev = lgc.loc[:d].index[-2]
        facts[f"lg close {d}"] = [i, lr.loc[i].round(1).to_dict(), "day %", round(float((lgc[i] / lgc[prev] - 1) * 100), 1)]
    facts["lg low after 20 aug"] = [lr["LG Chem"].loc["2021-08-23":].idxmin(), round(float(lr["LG Chem"].loc["2021-08-23":].min()), 1)]
    facts["lg op tn"] = l_op.round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

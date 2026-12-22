"""The charts of /articles/target-canada-exit.

Writes assets/data/article-charts/target-canada-exit.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/target-canada-exit.py

Target (TGT) buying the Zellers leases on 13 January 2011, opening in Canada in March 2013 and
leaving on 15 January 2015: the share price against the S&P 500 (^GSPC) from 2011 to 2015 and to
2025, net income split into the continuing business and Canada (discontinued operations) for
fiscal 2008 to 2016, and the operating margin to fiscal 2025. Walmart (WMT) selling most of
Walmart Brazil in 2018 is the Then and Now.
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

SLUG = "target-canada-exit"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, progress_bar=False, **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def keep(frame: pd.DataFrame, full: pd.DataFrame, days: list) -> pd.DataFrame:
    for day in days:
        if day not in frame.index and day in full.index:
            frame = pd.concat([frame, full.loc[[day]]]).sort_index()
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}
    marks = [
        {"x": "2013-03-05", "label": "First stores"},
        {"x": "2013-12-19", "label": "Data breach"},
        {"x": "2014-05-05", "label": "CEO leaves"},
        {"x": "2015-01-15", "label": "Exit"},
    ]

    # 1. Target's share price, 12 January 2011 = 100
    p = toolkit(["TGT"], key, "2010-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["2011-01-12":"2025-12-31"]
    names = {"TGT": "Target", "Benchmark": "S&P 500"}
    rebased = (close / close.loc["2011-01-12"] * 100).rename(columns=names)
    short = rebased.loc[:"2015-12-31"]
    long = keep(weekly(rebased), rebased, ["2015-01-15"])
    out["tgc-price"] = {
        "type": "tabs",
        "title": "Share price of Target against the S&P 500",
        "subtitle": "Closing prices, 12 January 2011 = 100",
        "note": [
            "Both lines are set to 100 at the close of 12 January 2011, the day before Target agreed to buy the Zellers leases. It opened its first Canadian stores on 5 March 2013, confirmed the theft of payment card data from its US stores on 19 December 2013, saw its chief executive leave on 5 May 2014 and announced its exit from Canada on 15 January 2015.",
            "Prices are adjusted for share splits and leave out dividends; the S&P 500 is a price index. The long tab shows the last close of each week, on a log scale, where equal distances are equal percentage changes.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2011 to 2015", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in ["Target", "S&P 500"]
            ], "format": "number", "markers": marks},
            {"type": "line", "label": "2011 to 2025", "x": list(long.index), "series": [
                {"name": n, "data": values(long[n], 1)} for n in ["Target", "S&P 500"]
            ], "format": "number", "log": True, "markers": [marks[0], marks[3]]},
        ],
    }
    ret = close.pct_change().rename(columns=names) * 100
    for d in ["2011-01-13", "2013-03-05", "2014-05-05", "2015-01-15"]:
        facts[f"{d} %"] = ret.loc[d].round(2).to_dict()
    for d in ["2013-03-04", "2013-12-31", "2014-02-05", "2014-12-31", "2015-01-14", "2015-01-15", "2015-12-31", "2021-12-31", "2025-12-31"]:
        facts[f"rebased {d}"] = rebased.loc[:d].iloc[-1].round(1).to_dict()
    window = rebased["Target"].loc["2013-03-05":"2015-01-14"]
    facts["low after opening"] = [window.idxmin(), round(float(window.min()), 1)]
    facts["from opening to low %"] = round(float(window.min() / rebased.loc["2013-03-04", "Target"] * 100 - 100), 1)
    facts["S&P 500 from opening to low %"] = round(float(rebased.loc[window.idxmin(), "S&P 500"] / rebased.loc["2013-03-04", "S&P 500"] * 100 - 100), 1)
    facts["from low to exit eve %"] = round(float(rebased.loc["2015-01-14", "Target"] / window.min() * 100 - 100), 1)
    facts["peak 2011-2025"] = [rebased["Target"].idxmax(), round(float(rebased["Target"].max()), 1)]
    facts["close 2025-12-31"] = round(float(close.loc["2025-12-31", "TGT"]), 2)

    # 2. Net income of the continuing business and of Canada, fiscal years shown under the year in which they start
    s = toolkit(["TGT"], key, "1984-01-01", "2026-06-30")
    inc = s.get_income_statement().astype(float)
    inc.columns = [str(c) for c in inc.columns]
    fy = [str(y) for y in range(2008, 2017)]
    continuing = inc.loc["Net Income from Continuing Operations", fy] / 1e9
    canada = inc.loc["Net Income from Discontinued Operations", fy] / 1e9
    allyears = [str(y) for y in range(2008, 2026)]
    margin = inc.loc["Operating Income", allyears] / inc.loc["Revenue", allyears]
    revenue = inc.loc["Revenue", allyears] / 1e9
    fiscal_note = "Target's fiscal year ends on the Saturday nearest to 31 January and is shown under the year in which it starts: 2014 is February 2014 to January 2015, the year in which Target left Canada."
    out["tgc-income"] = {
        "type": "bar",
        "title": "Target's net income, split into Canada and the rest of the company",
        "subtitle": "Net income after tax, billions of US dollars, fiscal years 2008 to 2016",
        "note": [
            fiscal_note,
            "Target restated its accounts after the exit, so Canada shows up as discontinued operations from fiscal 2012, the year before its stores opened, to fiscal 2014, the year of the write-down. The small gains in 2015 and 2016 are discontinued operations too. The rest of Target is net income from continuing operations.",
        ],
        "source": SOURCE,
        "x": fy,
        "series": [
            {"name": "Rest of Target", "data": values(continuing, 3)},
            {"name": "Canada", "data": values(canada, 3)},
        ],
        "format": "number", "stack": True, "markers": [{"x": "2014", "label": "Exit"}],
    }
    out["tgc-margin"] = {
        "type": "tabs",
        "title": "Target's operating margin and revenue",
        "note": [
            fiscal_note + " Operating margin is operating profit as a share of revenue, as reported, for the business without Canada.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Operating margin", "subtitle": "Operating profit as a share of revenue, fiscal years 2008 to 2025", "x": allyears, "series": [
                {"name": "Operating margin", "data": values(margin)},
            ], "format": "percent", "min": 0, "area": True, "markers": [{"x": "2014", "label": "Exit"}]},
            {"type": "bar", "label": "Revenue", "subtitle": "Revenue per fiscal year, billions of US dollars, 2008 to 2025", "x": allyears, "series": [
                {"name": "Revenue", "data": values(revenue, 1)},
            ], "format": "number"},
        ],
    }
    facts["net income bn"] = (inc.loc["Net Income", allyears] / 1e9).round(3).to_dict()
    facts["continuing bn"] = (inc.loc["Net Income from Continuing Operations", allyears] / 1e9).round(3).to_dict()
    facts["canada bn"] = (inc.loc["Net Income from Discontinued Operations", fy] / 1e9).round(3).to_dict()
    facts["canada total 2012-2014 bn"] = round(float(canada.loc["2012":"2014"].sum()), 3)
    facts["loss years since 1985"] = [c for c in inc.columns if inc.loc["Net Income", c] < 0]
    facts["operating margin %"] = (margin * 100).round(2).to_dict()
    facts["revenue bn"] = (inc.loc["Revenue", allyears] / 1e9).round(1).to_dict()
    facts["eps diluted"] = inc.loc["EPS Diluted", allyears].round(2).to_dict()

    # 3. Then and Now: Walmart selling 80% of Walmart Brazil in 2018
    q = toolkit(["WMT"], key, "2017-01-01", "2020-06-30", quarterly=True)
    qi = q.get_income_statement().astype(float)
    qi.columns = [str(c) for c in qi.columns]
    quarters = [c for c in qi.columns if "2017Q1" <= c <= "2019Q4"]
    labels = {c: f"Q{c[-1]} {c[:4]}" for c in quarters}
    wni = qi.loc["Net Income", quarters] / 1e9
    w = toolkit(["WMT"], key, "2018-01-01", "2018-12-31", benchmark_ticker="^GSPC")
    wc = w.get_historical_data()["Close"].astype(float)
    wc.index = wc.index.astype(str)
    wr = (wc.loc["2018-05-31":"2018-12-31"] / wc.loc["2018-05-31"] * 100).rename(columns={"WMT": "Walmart", "Benchmark": "S&P 500"})
    wmarks = [{"x": "2018-06-04", "label": "Brazil sale"}, {"x": "2018-08-16", "label": "Results with the loss"}]
    out["tgc-then-now"] = {
        "type": "tabs",
        "title": "Walmart's net income and share price around the Brazil sale",
        "note": [
            "Walmart's fiscal year runs from February to January; the quarters are named after the calendar year in which the fiscal year starts, so Q2 2018 is May to July 2018, the quarter with the loss on the Brazil sale. Net income is the part attributable to Walmart shareholders, after tax.",
            "The share prices are set to 100 at the close of 31 May 2018. Walmart announced the sale on 4 June 2018 and reported the quarter on 16 August 2018. Prices leave out dividends.",
        ],
        "source": "Company filings and daily prices via FinancialModelingPrep",
        "tabs": [
            {"type": "bar", "label": "Net income per quarter", "subtitle": "Net income, billions of US dollars, fiscal quarters 2017 to 2019", "x": [labels[c] for c in quarters], "series": [
                {"name": "Net income", "data": values(wni, 2)},
            ], "format": "number", "markers": [{"x": "Q2 2018", "label": "Brazil sale"}]},
            {"type": "line", "label": "Share price 2018", "subtitle": "Closing prices, 31 May 2018 = 100", "x": list(wr.index), "series": [
                {"name": n, "data": values(wr[n], 1)} for n in ["Walmart", "S&P 500"]
            ], "format": "number", "markers": wmarks},
        ],
    }
    facts["WMT net income bn"] = wni.round(3).to_dict()
    facts["WMT days %"] = {d: round(float(wc.pct_change().loc[d, "WMT"] * 100), 2) for d in ["2018-06-04", "2018-08-16"]}
    facts["WMT rebased"] = {d: wr.loc[:d].iloc[-1].round(1).to_dict() for d in ["2018-08-15", "2018-08-16", "2018-12-31"]}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

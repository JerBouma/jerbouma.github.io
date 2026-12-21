"""The charts of /articles/jpmorgan-london-whale.

Writes assets/data/article-charts/jpmorgan-london-whale.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/jpmorgan-london-whale.py

JPMorgan's fiscal years are calendar years; the quarterly statements are labelled by the
calendar quarter (2012Q2 is the quarter to 30 June 2012). Net income is the FinancialModelingPrep
field "Net Income", which for JPMorgan is net income applicable to common stock (after preferred
dividends), a little lower than the headline net income in its results. Daily prices come from
Yahoo Finance through the Toolkit and are not adjusted for dividends.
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

SLUG = "jpmorgan-london-whale"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, **kwargs)


def prices(tickers, key, start, end, benchmark) -> pd.DataFrame:
    tk = toolkit(tickers, key, start, end, benchmark_ticker=benchmark, enforce_source="YahooFinance")
    close = tk.get_historical_data()["Close"][tickers + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    return close.loc[start:end].dropna()


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def snap(index, day):
    """The first date of an axis on or after an event, so a marker sits on a value of the axis."""
    return next(d for d in index if d >= day)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. JPMorgan against the S&P 500, 5 April 2012 (last close before the first reports) = 100
    close = prices(["JPM"], key, "2011-01-03", "2025-12-31", "^GSPC")
    rebased = close / close.loc["2012-04-05"] * 100
    short = rebased.loc["2012-01-03":"2013-12-31"]
    long = weekly(rebased.loc["2012-01-03":"2025-12-31"])

    def lines(frame):
        return [
            {"name": "JPMorgan", "data": values(frame["JPM"], 1)},
            {"name": "S&P 500", "data": values(frame["Benchmark"], 1)},
        ]

    reports = {"x": "2012-04-09", "label": "First reports"}
    loss = {"x": "2012-05-11", "label": "$2bn loss"}
    q2 = {"x": "2012-07-13", "label": "Q2 results"}
    fines = {"x": "2013-09-19", "label": "Fines"}
    out["jpw-price"] = {
        "type": "tabs",
        "title": "Share price of JPMorgan against the S&P 500",
        "subtitle": "5 April 2012 = 100",
        "note": [
            "Both lines are set to 100 on 5 April 2012, the last close before the first press reports on the London trades on 6 April, which was Good Friday. The first tab shows daily closes, the second the last close of each week. Neither the prices nor the S&P 500 include dividends.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2012 to 2013", "x": list(short.index), "series": lines(short), "format": "number",
             "markers": [reports, loss, q2, fines]},
            {"type": "line", "label": "2012 to 2025", "x": list(long.index), "series": lines(long), "format": "number",
             "markers": [{"x": snap(list(long.index), "2012-05-11"), "label": "$2bn loss"}]},
        ],
    }
    jpm = close["JPM"]
    facts["jpm close"] = {d: round(float(jpm.loc[d]), 2) for d in
                          ["2012-03-27", "2012-04-05", "2012-04-13", "2012-05-10", "2012-05-11", "2012-07-12", "2012-07-13", "2012-12-31", "2013-12-31", "2025-12-31"]}
    facts["2012 high before"] = [jpm.loc["2012-01-01":"2012-05-10"].idxmax(), round(float(jpm.loc["2012-01-01":"2012-05-10"].max()), 2)]
    low = jpm.loc["2012-04-05":"2012-12-31"]
    facts["2012 low"] = [low.idxmin(), round(float(low.min()), 2), round(float(low.min() / jpm.loc["2012-04-05"] - 1) * 100, 1)]
    facts["may 11 %"] = [round(float(close.loc["2012-05-11", c] / close.loc["2012-05-10", c] - 1) * 100, 1) for c in ["JPM", "Benchmark"]]
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in ["2012-05-11", low.idxmin(), "2012-07-13", "2012-12-31", "2013-12-31", "2025-12-31"]}
    above = jpm.loc["2012-05-11":]
    facts["first close above 5 Apr 2012"] = above[above > jpm.loc["2012-04-05"]].index[0]
    facts["first close above 10 May 2012"] = above[above > jpm.loc["2012-05-10"]].index[0]

    # 2. quarterly net income, 2011 to 2013
    q = toolkit(["JPM"], key, "2010-01-01", "2013-12-31", quarterly=True, enforce_source="FinancialModelingPrep")
    inc = q.get_income_statement()
    qi = inc.loc["JPM"] if "JPM" in inc.index.get_level_values(0) else inc
    qi = qi.T.astype(float)
    qi.index = qi.index.astype(str)
    qi = qi.loc["2011Q1":"2013Q2"]
    labels = [f"{i[-2:]} {i[:4]}" for i in qi.index]
    out["jpw-quarters"] = {
        "type": "bar",
        "title": "Quarterly net income of JPMorgan",
        "subtitle": "Net income applicable to common stock, 2011 to mid-2013, billions of dollars",
        "note": [
            "Net income applicable to common stock is what is left for the ordinary shareholders after the dividends on preferred shares, so it is a little lower than the net income in JPMorgan's headline results.",
            "In July 2012 JPMorgan restated the first quarter of 2012, after it found that the traders had valued part of the positions too high. The chart shows the restated figure.",
        ],
        "source": SOURCE,
        "x": labels,
        "series": [{"name": "Net income", "data": values(qi["Net Income"] / 1e9, 2)}],
        "format": "number",
        "markers": [{"x": "Q2 2012", "label": "Largest loss"}],
    }
    facts["quarterly net income bn"] = (qi["Net Income"] / 1e9).round(2).set_axis(labels).to_dict()
    facts["quarterly revenue bn"] = (qi["Revenue"] / 1e9).round(2).set_axis(labels).to_dict()

    # 3. yearly net income, 2005 to 2025
    y = toolkit(["JPM"], key, "2004-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    yi = y.get_income_statement()
    yi = (yi.loc["JPM"] if "JPM" in yi.index.get_level_values(0) else yi).T.astype(float)
    yi.index = yi.index.astype(str)
    years = [str(i) for i in range(2005, 2026)]
    ni = yi.loc[years, "Net Income"] / 1e9
    out["jpw-years"] = {
        "type": "bar",
        "title": "Yearly net income of JPMorgan",
        "subtitle": "Net income applicable to common stock, 2005 to 2025, billions of dollars",
        "note": [
            "Net income applicable to common stock, after the dividends on preferred shares. JPMorgan took over Bear Stearns and Washington Mutual's banking business in 2008, which makes the years before and after that not quite alike.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Net income", "data": values(ni, 2)}],
        "format": "number",
        "markers": [{"x": "2012", "label": "London Whale"}],
    }
    facts["yearly net income bn"] = ni.round(2).to_dict()
    facts["yearly revenue bn"] = (yi.loc[years, "Revenue"] / 1e9).round(1).to_dict()

    # 4. Then and Now: Allianz against the DAX, 30 July 2021 (last close before its notice of 1 August 2021) = 100
    alv = prices(["ALV.DE"], key, "2021-01-04", "2022-12-31", "^GDAXI")
    base = alv.loc[:"2021-07-30"].index[-1]
    ar = alv.loc["2021-01-04":] / alv.loc[base] * 100
    out["jpw-then-now"] = {
        "type": "line",
        "title": "Share price of Allianz against the DAX",
        "subtitle": "Frankfurt listing, 30 July 2021 = 100, 2021 to 2022",
        "note": [
            "Both lines are set to 100 on 30 July 2021, the last close before Allianz said on 1 August 2021 that the US investigations into its Structured Alpha funds could lead to large payments. The prices are daily closes in euros and leave out dividends.",
        ],
        "source": PRICES,
        "x": list(ar.index),
        "series": [
            {"name": "Allianz", "data": values(ar["ALV.DE"], 1)},
            {"name": "DAX", "data": values(ar["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2021-08-02", "label": "Investigations"}, {"x": "2022-05-17", "label": "Guilty plea"}],
    }
    a = alv["ALV.DE"]
    facts["alv"] = {d: round(float(a.loc[d]), 2) for d in [base, "2021-08-02", "2022-05-16", "2022-05-17"]}
    facts["alv aug 2 %"] = [round(float(alv.loc["2021-08-02", c] / alv.loc[base, c] - 1) * 100, 1) for c in ["ALV.DE", "Benchmark"]]
    facts["alv rebased"] = {d: ar.loc[d].round(1).to_dict() for d in ["2021-08-02", "2022-05-17", ar.index[-1]]}
    ya = toolkit(["ALV.DE"], key, "2018-01-01", "2023-12-31", enforce_source="FinancialModelingPrep").get_income_statement()
    ya = (ya.loc["ALV.DE"] if "ALV.DE" in ya.index.get_level_values(0) else ya).T.astype(float)
    ya.index = ya.index.astype(str)
    facts["alv net income bn"] = (ya["Net Income"] / 1e9).round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

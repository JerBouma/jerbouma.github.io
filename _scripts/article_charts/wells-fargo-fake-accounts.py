"""The charts of /articles/wells-fargo-fake-accounts.

Writes assets/data/article-charts/wells-fargo-fake-accounts.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/wells-fargo-fake-accounts.py

Wells Fargo's and JPMorgan's fiscal years are calendar years; the quarterly balance sheets are
labelled by the calendar quarter (2018Q1 is the quarter to 31 March 2018). Net income is the
FinancialModelingPrep field "Net Income", which for Wells Fargo is net income applicable to
common stock (after preferred dividends). Daily prices come from Yahoo Finance through the
Toolkit and are not adjusted for dividends.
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

SLUG = "wells-fargo-fake-accounts"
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


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. share prices of Wells Fargo and JPMorgan against the S&P 500, 7 September 2016 = 100
    close = prices(["WFC", "JPM"], key, "2016-01-04", "2025-12-31", "^GSPC")
    rebased = close / close.loc["2016-09-07"] * 100
    w = weekly(rebased)
    w_short = w.loc[:"2020-12-31"]

    def snap(day):
        """The first weekly date on or after an event, so the marker sits on a value of the axis."""
        return next(d for d in w.index if d >= day)

    fines = {"x": snap("2016-09-08"), "label": "Fines"}
    cap = {"x": snap("2018-02-05"), "label": "Asset cap"}
    lifted = {"x": snap("2025-06-03"), "label": "Cap lifted"}

    def lines(frame):
        return [
            {"name": "Wells Fargo", "data": values(frame["WFC"], 1)},
            {"name": "JPMorgan", "data": values(frame["JPM"], 1)},
            {"name": "S&P 500", "data": values(frame["Benchmark"], 1)},
        ]

    out["wfc-price"] = {
        "type": "tabs",
        "title": "Share prices of Wells Fargo and JPMorgan against the S&P 500",
        "subtitle": "7 September 2016 = 100",
        "note": [
            "All three lines are set to 100 on 7 September 2016, the last close before the fines for the unauthorized accounts were announced, and show the last close of each week. Neither the prices nor the S&P 500 include dividends.",
            "The fall of 2020 was the pandemic, which hit every bank; Wells Fargo also cut its dividend from 51 cents to 10 cents a share in July 2020.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2016 to 2020", "x": list(w_short.index), "series": lines(w_short), "format": "number",
             "markers": [fines, cap]},
            {"type": "line", "label": "2016 to 2025", "x": list(w.index), "series": lines(w), "format": "number",
             "markers": [fines, cap, lifted]},
        ],
    }
    wfc = close["WFC"]
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in
                        ["2016-09-08", "2016-09-09", "2016-10-12", "2018-02-02", "2018-02-05", "2019-12-31",
                         "2020-02-21", "2021-12-31", "2025-06-02", "2025-06-03", "2025-12-31"]}
    facts["wfc close"] = {d: round(float(wfc.loc[d]), 2) for d in ["2016-09-07", "2016-10-12", "2018-02-02", "2018-02-05", "2025-12-31"]}
    facts["sep7 to oct12 %"] = round(float(wfc.loc["2016-10-12"] / wfc.loc["2016-09-07"] - 1) * 100, 1)
    facts["cap day % wfc, spx"] = [round(float(close.loc["2018-02-05", c] / close.loc["2018-02-02", c] - 1) * 100, 1) for c in ["WFC", "JPM", "Benchmark"]]
    facts["2016-2020 low"] = [wfc.loc[:"2020-12-31"].idxmin(), round(float(wfc.loc[:"2020-12-31"].min()), 2)]

    # full price history of Wells Fargo, to check whether the end of 2025 was a record
    full = prices(["WFC"], key, "1980-01-02", "2025-12-31", "^GSPC")["WFC"]
    facts["record before 2025-12-31"] = [full.loc[:"2025-12-30"].idxmax(), round(float(full.loc[:"2025-12-30"].max()), 2)]
    facts["first data"] = full.index[0]
    jan18 = full.loc["2018-01-02":"2018-02-01"].max()
    after = full.loc["2018-02-02":]
    facts["first close above Jan 2018 high"] = after[after > jan18].index[0]

    # 2. quarterly total assets, Wells Fargo against JPMorgan, 2015 to 2025
    q = toolkit(["WFC", "JPM"], key, "2015-01-01", "2025-12-31", quarterly=True, enforce_source="FinancialModelingPrep")
    bs = q.get_balance_sheet_statement()
    assets = pd.DataFrame({t: bs.loc[(t, "Total Assets")] for t in ["WFC", "JPM"]}).astype(float) / 1e12
    assets.index = assets.index.astype(str)
    assets = assets.loc["2015Q1":"2025Q4"]
    labels = [f"{i[-2:]} {i[:4]}" for i in assets.index]
    out["wfc-assets"] = {
        "type": "line",
        "title": "Total assets of Wells Fargo and JPMorgan",
        "subtitle": "End of each quarter, 2015 to 2025, trillions of dollars",
        "note": [
            "The Federal Reserve held Wells Fargo to its total assets at the end of 2017, about $1.95 trillion, from 2 February 2018 to 3 June 2025. The Fed measured the cap on the average of a quarter's balance sheets; the chart shows the balance sheet on the last day of each quarter.",
        ],
        "source": SOURCE,
        "x": labels,
        "series": [
            {"name": "Wells Fargo", "data": values(assets["WFC"], 3)},
            {"name": "JPMorgan", "data": values(assets["JPM"], 3)},
        ],
        "format": "number",
        "markers": [{"x": "Q1 2018", "label": "Asset cap"}, {"x": "Q2 2025", "label": "Cap lifted"}],
    }
    facts["assets tn"] = assets.round(3).set_axis(labels).to_dict()

    # 3. yearly net income of Wells Fargo, 2010 to 2025
    y = toolkit(["WFC", "JPM"], key, "2009-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    inc = y.get_income_statement()
    years = [str(i) for i in range(2010, 2026)]
    ni = pd.DataFrame({t: inc.loc[(t, "Net Income")] for t in ["WFC", "JPM"]}).astype(float) / 1e9
    ni.index = ni.index.astype(str)
    ni = ni.loc[years]
    out["wfc-income"] = {
        "type": "bar",
        "title": "Net income of Wells Fargo",
        "subtitle": "Yearly, net income applicable to common stock, 2010 to 2025, billions of dollars",
        "note": [
            "Net income applicable to common stock is what is left for the ordinary shareholders after the dividends on preferred shares, so it is a little lower than the net income in Wells Fargo's headline results.",
            "2020 carries the pandemic: provisions for loans that might not be repaid and the costs of cutting jobs.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Net income", "data": values(ni["WFC"], 2)}],
        "format": "number",
        "markers": [{"x": "2016", "label": "Fines"}, {"x": "2018", "label": "Asset cap"}],
    }
    facts["net income bn"] = ni.round(2).to_dict()

    # 4. Then and Now: TD after its guilty plea of 10 October 2024, 9 October 2024 = 100
    td = prices(["TD.TO"], key, "2024-01-02", "2025-12-31", "^GSPTSE")
    tr = td.loc["2024-10-09":] / td.loc["2024-10-09"] * 100
    out["wfc-then-now"] = {
        "type": "line",
        "title": "Share price of TD Bank against the S&P/TSX Composite",
        "subtitle": "Toronto listing, 9 October 2024 = 100, to 31 December 2025",
        "note": [
            "Both lines are set to 100 on 9 October 2024, the last close before TD pleaded guilty in the United States and its American banks were given an asset cap. The prices are daily closes in Canadian dollars and leave out dividends.",
        ],
        "source": PRICES,
        "x": list(tr.index),
        "series": [
            {"name": "TD Bank", "data": values(tr["TD.TO"], 1)},
            {"name": "S&P/TSX", "data": values(tr["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2024-10-10", "label": "Guilty plea"}],
    }
    t = td["TD.TO"]
    facts["td"] = {d: round(float(t.loc[d]), 2) for d in ["2024-01-02", "2024-10-09", "2024-10-10", "2024-10-11", "2025-12-31"]}
    facts["td low after"] = [t.loc["2024-10-10":].idxmin(), round(float(t.loc["2024-10-10":].min()), 2)]
    facts["td rebased"] = {d: tr.loc[d].round(1).to_dict() for d in ["2024-10-10", "2024-10-11", "2024-12-31", facts["td low after"][0], "2025-12-31"]}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

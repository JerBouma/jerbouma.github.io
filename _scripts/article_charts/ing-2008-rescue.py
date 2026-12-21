"""The charts of /articles/ing-2008-rescue.

Writes assets/data/article-charts/ing-2008-rescue.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ing-2008-rescue.py

ING's yearly accounts come from FinancialModelingPrep under the ticker of its New York listing
(ING), in euros; the fiscal year is the calendar year. Daily prices are the Amsterdam listing
(INGA.AS) from Yahoo Finance against the AEX, both without dividends; Yahoo adjusts ING's prices
before December 2009 for the rights issue of that month. TUI (TUI1.DE) is from Yahoo Finance
against the DAX.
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

SLUG = "ing-2008-rescue"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # yearly accounts, 2000 to 2025, euros
    y = toolkit(["ING"], key, "2000-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    inc = y.get_income_statement().T.astype(float)
    bs = y.get_balance_sheet_statement().T.astype(float)
    inc.index = inc.index.astype(str)
    bs.index = bs.index.astype(str)

    # 1. total assets per euro of equity, 2000 to 2012
    grow = [str(i) for i in range(2000, 2013)]
    leverage = bs["Total Assets"] / bs["Total Equity"]
    out["ing-leverage"] = {
        "type": "line",
        "title": "Total assets of ING per euro of equity",
        "subtitle": "At 31 December, 2000 to 2012",
        "note": [
            "Total assets divided by total equity on the balance sheet at the end of each year, as FinancialModelingPrep reports them, for the whole group of bank and insurer. The higher the number, the less of the balance sheet is paid for by the shareholders' own money.",
            "From 2008 the equity includes the 10 billion euros of securities the Dutch state bought in October 2008. Without them ING held about 70 euros of assets per euro of equity at the end of 2008. Regulators measure leverage in other ways, so the level is not a regulatory ratio.",
        ],
        "source": SOURCE,
        "x": grow,
        "series": [{"name": "Assets per euro of equity", "data": values(leverage.loc[grow], 1)}],
        "format": "multiple",
        "markers": [{"x": "2008", "label": "Rescue"}],
    }
    facts["total assets bn"] = (bs["Total Assets"] / 1e9).round(1).to_dict()
    facts["equity bn"] = (bs["Total Equity"] / 1e9).round(1).to_dict()
    facts["assets per equity"] = leverage.round(1).to_dict()
    facts["assets per equity 2008 without state 10bn"] = round(float(bs.loc["2008", "Total Assets"] / (bs.loc["2008", "Total Equity"] - 10e9)), 1)
    # FinancialModelingPrep's Net Income field for 2008 and 2009 does not match ING's results
    # (-729 million and -935 million euros); EPS times diluted shares does for 2008.
    facts["net income field bn"] = (inc["Net Income"] / 1e9).round(2).to_dict()
    facts["eps x diluted shares bn"] = (inc["EPS Diluted"] * inc["Weighted Average Shares Diluted"] / 1e9).round(2).to_dict()

    # 2. share price against the AEX, highest close of 2007 = 100
    p = toolkit(["INGA.AS"], key, "2007-01-01", "2025-12-31", benchmark_ticker="^AEX", enforce_source="YahooFinance")
    close = p.get_historical_data()["Close"][["INGA.AS", "Benchmark"]].astype(float).dropna()
    close.index = close.index.astype(str)
    record = close["INGA.AS"].loc[:"2007-12-31"].idxmax()
    rebased = close.loc[record:] / close.loc[record] * 100
    w = weekly(rebased)
    low = rebased["INGA.AS"].loc[:"2009-12-31"].idxmin()
    if low not in w.index:
        w = pd.concat([w, rebased.loc[[low]]]).sort_index()
    w_short = w.loc[:"2009-12-31"]

    def snap(day):
        """The first weekly date on or after an event, so the marker sits on a value of the axis."""
        return next(d for d in w.index if d >= day)

    events = [
        {"x": snap("2008-10-19"), "label": "State capital"},
        {"x": snap("2009-01-26"), "label": "Mortgage deal"},
        {"x": snap("2009-10-26"), "label": "Split plan"},
    ]
    out["ing-price"] = {
        "type": "tabs",
        "title": "Share price of ING against the AEX",
        "subtitle": "Highest close of 2007 (9 February) = 100",
        "note": [
            "Both lines are set to 100 on 9 February 2007, ING's highest close of that year (its highest of all was in January 2001), and show the last close of each week, plus the close of 6 March 2009, the low. Both are prices without dividends. Yahoo Finance adjusts ING's prices before December 2009 for the rights issue of that month, so the line shows what happened to a shareholder who took up the new shares, and the levels are lower than the prices traded at the time.",
            "The longer tab uses a logarithmic scale, so the same distance up or down is the same percentage change.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2007 to 2009", "x": list(w_short.index), "series": [
                {"name": "ING", "data": values(w_short["INGA.AS"], 1)},
                {"name": "AEX", "data": values(w_short["Benchmark"], 1)},
            ], "format": "number", "markers": events},
            {"type": "line", "label": "2007 to 2025", "x": list(w.index), "log": True, "series": [
                {"name": "ING", "data": values(w["INGA.AS"], 1)},
                {"name": "AEX", "data": values(w["Benchmark"], 1)},
            ], "format": "number", "markers": events},
        ],
    }
    raw = close["INGA.AS"]
    days = ["2007-02-09", "2008-09-12", "2008-10-10", "2008-10-16", "2008-10-17", "2008-10-20", "2009-01-23", "2009-01-26", "2009-03-06", "2009-10-23", "2009-10-26", "2009-12-31", "2014-11-07", "2025-12-30"]
    facts["record"] = [record, round(float(raw.loc[record]), 2)]
    facts["low"] = [low, round(float(raw.loc[low]), 2)]
    facts["close (adjusted)"] = {d: round(float(raw.loc[:d].iloc[-1]), 2) for d in days}
    facts["rebased"] = {d: rebased.loc[:d].iloc[-1].round(1).to_dict() for d in days}
    ret = close.pct_change() * 100
    facts["daily % on event days"] = {d: ret.loc[d].round(1).to_dict() for d in ["2008-10-17", "2008-10-20", "2009-01-26", "2009-10-26"]}
    facts["last close"] = close.index[-1]

    # 3. total assets, 2005 to 2016: the bank without the insurer
    years = [str(i) for i in range(2005, 2017)]
    assets = bs["Total Assets"] / 1e9
    out["ing-assets"] = {
        "type": "bar",
        "title": "Total assets of ING",
        "subtitle": "At 31 December, billions of euros, 2005 to 2016",
        "note": [
            "Total assets of the whole group as FinancialModelingPrep reports them. The insurers and the asset manager left the accounts in steps: ING Direct USA was sold in February 2012, the American insurance business was listed in May 2013 and the European one in July 2014, after which ING sold its remaining shares in both.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Total assets", "data": values(assets.loc[years], 0)}],
        "format": "number",
        "markers": [{"x": "2009", "label": "Split plan"}],
    }
    facts["net income 2023-2025 bn"] = (inc["Net Income"] / 1e9).loc["2023":"2025"].round(2).to_dict()

    # 4. Then and Now: TUI against the DAX, last close of 2019 = 100
    t = toolkit(["TUI1.DE"], key, "2019-12-01", "2025-12-31", benchmark_ticker="^GDAXI", enforce_source="YahooFinance")
    tc = t.get_historical_data()["Close"][["TUI1.DE", "Benchmark"]].astype(float).dropna()
    tc.index = tc.index.astype(str)
    start = tc.loc[:"2019-12-31"].index[-1]
    tr = tc.loc[start:] / tc.loc[start] * 100
    tw = weekly(tr)
    if start not in tw.index:
        tw = pd.concat([tr.loc[[start]], tw]).sort_index()

    def tsnap(day):
        return next(d for d in tw.index if d >= day)

    out["ing-then-now"] = {
        "type": "line",
        "title": "Share price of TUI against the DAX",
        "subtitle": "Last close of 2019 = 100, to 30 December 2025",
        "note": [
            "Both lines are set to 100 at the last close of 2019 and show the last close of each week. Neither includes dividends. Yahoo Finance adjusts TUI's earlier prices for its capital increases and for the share consolidation of February 2023, so the line shows what happened to a shareholder who took up the new shares.",
        ],
        "source": PRICES,
        "x": list(tw.index),
        "series": [
            {"name": "TUI", "data": values(tw["TUI1.DE"], 1)},
            {"name": "DAX", "data": values(tw["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": tsnap("2020-04-08"), "label": "First state loan"}],
    }
    facts["tui rebased"] = {d: tr.loc[:d].iloc[-1].round(1).to_dict() for d in ["2020-03-18", "2020-12-31", "2021-12-30", "2022-12-30", "2023-12-29", "2024-12-30", "2025-12-30"]}
    facts["tui low"] = [tr["TUI1.DE"].idxmin(), round(float(tr["TUI1.DE"].min()), 1)]
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

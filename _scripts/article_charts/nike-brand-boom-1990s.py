"""The charts of /articles/nike-brand-boom-1990s.

Writes assets/data/article-charts/nike-brand-boom-1990s.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nike-brand-boom-1990s.py

Nike's fiscal year ends on 31 May. The yearly statements from FinancialModelingPrep label each
year by the calendar year in which it starts (the year to May 1997 is labelled 1996); the charts
use Nike's own names, so 1 is added to each label (fiscal 1997 is the year to May 1997). The
first year in the data is fiscal 1986. Crocs' fiscal year is the calendar year. Daily prices come
from Yahoo Finance through the Toolkit.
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

SLUG = "nike-brand-boom-1990s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"
FISCAL = "Nike's fiscal year ends on 31 May, so fiscal 1997 is the year from June 1996 to May 1997. The data labels each year by the calendar year it mostly falls in (fiscal 1997 as 1996); the charts use Nike's own names."


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def statements(ticker, key, start, end, shift=0):
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    income.index = (income.index.astype(str).astype(int) + shift).astype(str)
    return income


def prices(tickers, key, start, end) -> pd.DataFrame:
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"][tickers + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    return close.loc[start:end].dropna()


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # Nike's yearly accounts, relabelled to its own fiscal years (label + 1)
    nke = statements("NKE", key, "1980-01-01", "2025-12-31", shift=1)
    nke = nke.loc[[str(y) for y in range(1986, 2026)]]
    short = [str(y) for y in range(1986, 2001)]
    full = list(nke.index)

    # 1. revenue, fiscal 1986 to 2000 and to 2025
    revenue = nke["Revenue"] / 1e9
    out["nkb-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Nike",
        "subtitle": "Fiscal years, billions of dollars",
        "note": [
            FISCAL,
            "The yearly accounts in the data start with fiscal 1986. Revenue includes Nike's other brands, such as Cole Haan (bought in 1988).",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1986 to 2000", "x": short, "series": [{"name": "Revenue", "data": values(revenue.loc[short], 2)}], "format": "number",
             "markers": [{"x": "1987", "label": "Reebok ahead"}, {"x": "1989", "label": "Just Do It"}]},
            {"type": "bar", "label": "1986 to 2025", "x": full, "series": [{"name": "Revenue", "data": values(revenue, 2)}], "format": "number",
             "markers": [{"x": "1989", "label": "Just Do It"}]},
        ],
    }
    facts["revenue bn"] = revenue.round(3).to_dict()
    facts["net income bn"] = (nke["Net Income"] / 1e9).round(3).to_dict()

    # 2. gross and operating margin
    margin = pd.DataFrame({
        "Gross margin": nke["Gross Profit"] / nke["Revenue"],
        "Operating margin": nke["Operating Income"] / nke["Revenue"],
        "Net margin": nke["Net Income"] / nke["Revenue"],
    })
    out["nkb-margin"] = {
        "type": "tabs",
        "title": "Gross and operating margin of Nike",
        "subtitle": "Fiscal years, as a share of revenue",
        "note": [
            "Gross margin is revenue minus the cost of the shoes and clothes Nike buys from its factories, as a share of revenue. Operating margin also takes off advertising, athletes' contracts, staff and offices. " + FISCAL,
            "Operating income in fiscal 1998 includes a restructuring charge of $129.9 million for job cuts and closed offices.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "1986 to 2000", "x": short, "series": [
                {"name": "Gross margin", "data": values(margin.loc[short, "Gross margin"])},
                {"name": "Operating margin", "data": values(margin.loc[short, "Operating margin"])},
            ], "format": "percent", "markers": [{"x": "1998", "label": "Asian crisis"}]},
            {"type": "line", "label": "1986 to 2025", "x": full, "series": [
                {"name": "Gross margin", "data": values(margin["Gross margin"])},
                {"name": "Operating margin", "data": values(margin["Operating margin"])},
            ], "format": "percent", "markers": [{"x": "1998", "label": "Asian crisis"}]},
        ],
    }
    facts["margins"] = margin.round(4).to_dict()

    # 3. share price against the S&P 500, 31 December 1984 = 100
    close = prices(["NKE"], key, "1984-12-31", "2025-12-31")
    rebased = close / close.iloc[0] * 100
    w = weekly(rebased)
    w_short = w.loc[:"2000-12-31"]
    def snap(day):
        """The first weekly date on or after an event, so the marker sits on a value of the axis."""
        return next(d for d in w.index if d >= day)

    marks = [{"x": snap("1985-04-01"), "label": "Air Jordan"}, {"x": snap("1988-07-01"), "label": "Just Do It"}, {"x": snap("1997-02-13"), "label": "Record"}]
    out["nkb-price"] = {
        "type": "tabs",
        "title": "Share price of Nike against the S&P 500",
        "subtitle": "31 December 1984 = 100, log scale",
        "note": [
            "Both lines start at 100 on 31 December 1984 and show the last close of each week. Nike's price is adjusted for share splits, neither line includes dividends. The scale is logarithmic, so the same distance up or down is the same percentage change.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "1985 to 2000", "x": list(w_short.index), "log": True, "series": [
                {"name": "Nike", "data": values(w_short["NKE"], 1)},
                {"name": "S&P 500", "data": values(w_short["Benchmark"], 1)},
            ], "format": "number", "markers": [m for m in marks]},
            {"type": "line", "label": "1985 to 2025", "x": list(w.index), "log": True, "series": [
                {"name": "Nike", "data": values(w["NKE"], 1)},
                {"name": "S&P 500", "data": values(w["Benchmark"], 1)},
            ], "format": "number", "markers": [{"x": snap("1997-02-13"), "label": "1997 record"}, {"x": snap("2021-11-05"), "label": "2021 record"}]},
        ],
    }
    c = close["NKE"]
    facts["nke close"] = {d: round(float(c.loc[d]), 4) for d in ["1984-12-31", "1987-12-31", "1997-02-13", "1998-09-02", "2000-12-29", "2021-11-05", "2025-12-31"] if d in c.index}
    facts["nke rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in ["1985-12-31", "1987-12-31", "1990-12-31", "1997-02-13", "1998-09-02", "2000-12-29", "2025-12-31"] if d in rebased.index}
    facts["nke peak 1997"] = [c.loc["1996":"1998"].idxmax(), round(float(c.loc["1996":"1998"].max()), 4)]
    facts["nke low after peak"] = [c.loc["1997-02-13":"1999-12-31"].idxmin(), round(float(c.loc["1997-02-13":"1999-12-31"].min()), 4)]
    facts["nke low 1984-87"] = [c.loc[:"1987-12-31"].idxmin(), round(float(c.loc[:"1987-12-31"].min()), 4)]
    facts["sp500 peak to low"] = [round(float(close["Benchmark"].loc["1997-02-13"]), 2), round(float(close["Benchmark"].loc[facts["nke low after peak"][0]]), 2)]
    facts["nke record"] = [c.idxmax(), round(float(c.max()), 2)]
    facts["nke 1990 to 1997 peak x"] = round(float(c.loc["1997-02-13"] / c.loc["1989-12-29"]), 2)

    # 4. Then and Now: Crocs from its listing to the end of 2009
    cc = prices(["CROX"], key, "2006-02-08", "2009-12-31")
    cr = cc / cc.iloc[0] * 100
    crox = statements("CROX", key, "2005-01-01", "2010-06-30").loc[[str(y) for y in range(2005, 2010)]]
    yrs = list(crox.index)
    out["nkb-crocs"] = {
        "type": "tabs",
        "title": "Crocs: share price, revenue and net income",
        "note": [
            "The share price is set to 100 at the close of 8 February 2006, Crocs' first day of trading, against the S&P 500 on the same day. It is adjusted for the two-for-one split of June 2007 and the scale is logarithmic.",
            "Net income for 2008 includes write-downs of unsold shoes and of factories and moulds. Crocs' fiscal year is the calendar year.",
        ],
        "source": SOURCE + "; daily prices via Yahoo Finance",
        "tabs": [
            {"type": "line", "label": "Share price", "subtitle": "8 February 2006 = 100, to 31 December 2009, log scale", "x": list(cr.index), "log": True, "series": [
                {"name": "Crocs", "data": values(cr["CROX"], 1)},
                {"name": "S&P 500", "data": values(cr["Benchmark"], 1)},
            ], "format": "number", "markers": [{"x": "2007-10-31", "label": "Record"}]},
            {"type": "bar", "label": "Revenue and net income", "subtitle": "2005 to 2009, millions of dollars", "x": yrs, "series": [
                {"name": "Revenue", "data": values(crox["Revenue"] / 1e6, 1)},
                {"name": "Net income", "data": values(crox["Net Income"] / 1e6, 1)},
            ], "format": "number"},
        ],
    }
    x = cc["CROX"]
    facts["crox"] = {"first": round(float(x.iloc[0]), 3), "peak": [x.idxmax(), round(float(x.max()), 2)], "low": [x.loc["2007-11-01":].idxmin(), round(float(x.loc["2007-11-01":].min()), 3)], "end": round(float(x.iloc[-1]), 2)}
    facts["crox rebased"] = {d: cr.loc[d].round(1).to_dict() for d in [x.idxmax(), x.loc["2007-11-01":].idxmin(), cr.index[-1]]}
    facts["crox statements m"] = (crox[["Revenue", "Gross Profit", "Net Income"]] / 1e6).round(1).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

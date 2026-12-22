"""The charts of /articles/deutsche-bank-decline.

Writes assets/data/article-charts/deutsche-bank-decline.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/deutsche-bank-decline.py

Deutsche Bank's fiscal year is the calendar year and it reports in euros under IFRS, so the
yearly statements need no relabelling or currency conversion. Its daily prices are the Xetra
listing (DBK.DE) from Yahoo Finance, adjusted for the capital increases and with dividends
reinvested ("Adj Close"), against the DAX, which is a performance index and so includes
dividends too. Credit Suisse (CSGN.SW, SIX Swiss Exchange, delisted on 12 June 2023) and the SMI
come from FinancialModelingPrep, as Yahoo Finance no longer has the share.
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

SLUG = "deutsche-bank-decline"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"
PRICES_FMP = "Daily prices via FinancialModelingPrep"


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

    # yearly accounts, 2006 to 2025: IFRS figures (2006 as restated in the 2007 accounts); the
    # years before follow US GAAP, which nets derivatives, so they are left out
    y = toolkit(["DBK.DE"], key, "1999-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    inc = y.get_income_statement().T.astype(float)
    bs = y.get_balance_sheet_statement().T.astype(float)
    inc.index = inc.index.astype(str)
    bs.index = bs.index.astype(str)
    years = [str(i) for i in range(2006, 2026)]
    short = [str(i) for i in range(2006, 2020)]
    inc, bs = inc.loc[years], bs.loc[years]

    # 1. assets per euro of equity, 2006 to 2019
    leverage = bs["Total Assets"] / bs["Total Equity"]
    out["dbk-leverage"] = {
        "type": "line",
        "title": "Total assets of Deutsche Bank per euro of equity",
        "subtitle": "Yearly, at 31 December, 2006 to 2019",
        "note": [
            "Total assets divided by total equity on the balance sheet at the end of each year. The higher the number, the less of the balance sheet is paid for by the shareholders' own money and the smaller the loss that wipes it out.",
            "The figures follow IFRS, which shows derivatives in full on both sides of the balance sheet; 2006 is as restated in the 2007 accounts, the first under IFRS, and earlier years (US GAAP) are left out. Regulators measure leverage in other ways, so the level is not a regulatory ratio; the change over the years is the point.",
        ],
        "source": SOURCE,
        "x": short,
        "series": [{"name": "Assets per euro of equity", "data": values(leverage.loc[short], 1)}],
        "format": "multiple",
        "markers": [{"x": "2008", "label": "Financial crisis"}],
    }
    facts["total assets bn"] = (bs["Total Assets"] / 1e9).round(1).to_dict()
    facts["total equity bn"] = (bs["Total Equity"] / 1e9).round(1).to_dict()
    facts["leverage"] = leverage.round(1).to_dict()

    # 2. net income, 2006 to 2019 and 2006 to 2025
    ni = inc["Net Income"] / 1e9
    ni_markers = [{"x": "2008", "label": "Crisis"}, {"x": "2015", "label": "Cryan's loss"}, {"x": "2019", "label": "Retreat"}]
    out["dbk-net-income"] = {
        "type": "tabs",
        "title": "Net income of Deutsche Bank",
        "subtitle": "Yearly, billions of euros",
        "note": [
            "Net income as FinancialModelingPrep reports it, after the share of minority shareholders and the coupons on the bank's additional tier 1 bonds, so it can differ slightly from the net result in the bank's own releases (a loss of 6.8 billion euros for 2015). The losses of 2015 and 2019 include write-downs of goodwill and of deferred tax assets; the years from 2012 to 2018 carry the costs of the legal cases.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2006 to 2019", "x": short, "series": [{"name": "Net income", "data": values(ni.loc[short], 2)}],
             "format": "number", "markers": ni_markers},
            {"type": "bar", "label": "2006 to 2025", "x": years, "series": [{"name": "Net income", "data": values(ni, 2)}],
             "format": "number", "markers": ni_markers},
        ],
    }
    facts["net income bn"] = ni.round(3).to_dict()
    facts["income before tax bn"] = (inc["Income Before Tax"] / 1e9).round(3).to_dict()

    # 3. shares issued at the end of each year: share capital over the notional value of 2.56 euros
    # a share (no-par shares; 2,066,773,131 shares made up the 5.291 billion euros of 2017 to 2022)
    shares = bs["Common Stock"] / 2.56 / 1e9
    out["dbk-shares"] = {
        "type": "bar",
        "title": "Shares of Deutsche Bank",
        "subtitle": "Shares issued at 31 December, billions, 2006 to 2019",
        "note": [
            "Deutsche Bank's shares have no par value; each stands for 2.56 euros of its share capital, so the share capital on the balance sheet divided by 2.56 gives the number of shares issued. Shares the bank holds itself are counted too.",
            "The large steps are the capital increases of 2010, 2014 and 2017; the smaller steps of 2008, 2009 and 2013 are smaller share issues.",
        ],
        "source": SOURCE,
        "x": short,
        "series": [{"name": "Shares", "data": values(shares.loc[short], 3)}],
        "format": "number",
        "markers": [{"x": "2010", "label": "Postbank"}, {"x": "2014", "label": "Rights issue"}, {"x": "2017", "label": "Rights issue"}],
    }
    facts["shares bn"] = shares.round(3).to_dict()

    # 4. share price with dividends against the DAX, 11 May 2007 (record close) = 100
    p = toolkit(["DBK.DE"], key, "2007-01-01", "2025-12-31", benchmark_ticker="^GDAXI", enforce_source="YahooFinance")
    hist = p.get_historical_data()
    close = hist["Adj Close"][["DBK.DE", "Benchmark"]].astype(float).dropna()
    close.index = close.index.astype(str)
    raw = hist["Close"]["DBK.DE"].astype(float).dropna()
    raw.index = raw.index.astype(str)
    record = raw.loc[:"2007-12-31"].idxmax()
    rebased = close.loc[record:] / close.loc[record] * 100
    w = weekly(rebased)
    w_short = w.loc[:"2019-12-31"]

    def snap(day):
        """The first weekly date on or after an event, so the marker sits on a value of the axis."""
        return next(d for d in w.index if d >= day)

    events = [
        {"x": snap("2008-09-15"), "label": "Lehman"},
        {"x": snap("2016-09-16"), "label": "$14bn demand"},
        {"x": snap("2019-07-08"), "label": "Retreat"},
    ]
    out["dbk-price"] = {
        "type": "tabs",
        "title": "Share price of Deutsche Bank against the DAX",
        "subtitle": "With dividends, record close of 11 May 2007 = 100",
        "note": [
            "Both lines are set to 100 on 11 May 2007, Deutsche Bank's record close, and show the last close of each week. Deutsche Bank's price is adjusted for its capital increases and includes dividends; the DAX is a performance index, which includes dividends as well.",
            "The longer tab uses a logarithmic scale, so the same distance up or down is the same percentage change.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2007 to 2019", "x": list(w_short.index), "series": [
                {"name": "Deutsche Bank", "data": values(w_short["DBK.DE"], 1)},
                {"name": "DAX", "data": values(w_short["Benchmark"], 1)},
            ], "format": "number", "markers": events},
            {"type": "line", "label": "2007 to 2025", "x": list(w.index), "log": True, "series": [
                {"name": "Deutsche Bank", "data": values(w["DBK.DE"], 1)},
                {"name": "DAX", "data": values(w["Benchmark"], 1)},
            ], "format": "number", "markers": events},
        ],
    }
    days = ["2008-12-30", "2015-04-23", "2016-09-15", "2016-09-16", "2016-09-26", "2018-12-27", "2019-04-25", "2019-07-05", "2019-07-08", "2019-12-30", "2020-03-12", "2025-12-30"]
    facts["record"] = [record, round(float(raw.loc[record]), 2)]
    facts["rebased"] = {d: rebased.loc[:d].iloc[-1].round(1).to_dict() for d in days}
    facts["close"] = {d: round(float(raw.loc[:d].iloc[-1]), 2) for d in days}
    facts["low 2007-2019"] = [raw.loc[record:"2019-12-31"].idxmin(), round(float(raw.loc[record:"2019-12-31"].min()), 2)]
    facts["low 2007-2025"] = [raw.loc[record:].idxmin(), round(float(raw.loc[record:].min()), 2)]
    facts["8 Jul 2019 %"] = round(float(raw.loc["2019-07-08"] / raw.loc["2019-07-05"] - 1) * 100, 1)
    facts["16 Sep 2016 %"] = round(float(raw.loc["2016-09-16"] / raw.loc["2016-09-15"] - 1) * 100, 1)

    # 5. Then and Now: Credit Suisse against the SMI, 30 December 2020 = 100, to 12 June 2023
    cs = toolkit(["CSGN.SW"], key, "2020-12-01", "2023-06-12", benchmark_ticker="^SSMI", enforce_source="FinancialModelingPrep")
    cc = cs.get_historical_data()["Close"][["CSGN.SW", "Benchmark"]].astype(float).dropna()
    cc.index = cc.index.astype(str)
    cr = cc.loc["2020-12-30":] / cc.loc["2020-12-30"] * 100
    cw = weekly(cr)
    # keep the daily close of 20 March 2023, the first day after the takeover was announced
    cw = pd.concat([cw, cr.loc[["2023-03-17", "2023-03-20"]]]).sort_index()
    cw = cw[~cw.index.duplicated()]

    def csnap(day):
        return next(d for d in cw.index if d >= day)

    out["dbk-then-now"] = {
        "type": "line",
        "title": "Share price of Credit Suisse against the SMI",
        "subtitle": "30 December 2020 = 100, to 12 June 2023",
        "note": [
            "Both lines are set to 100 on 30 December 2020, the last close of that year, and show the last close of each week, plus the closes of 17 and 20 March 2023 around the takeover. Neither includes dividends, and Credit Suisse's prices are not adjusted for its rights issue of late 2022. Its last day of trading was 12 June 2023, when UBS completed the takeover.",
        ],
        "source": PRICES_FMP,
        "x": list(cw.index),
        "series": [
            {"name": "Credit Suisse", "data": values(cw["CSGN.SW"], 1)},
            {"name": "SMI", "data": values(cw["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": csnap("2021-03-29"), "label": "Archegos"}, {"x": csnap("2022-10-03"), "label": "Run on deposits"}, {"x": "2023-03-20", "label": "UBS takeover"}],
    }
    c = cc["CSGN.SW"]
    facts["cs close"] = {d: round(float(c.loc[:d].iloc[-1]), 3) for d in ["2020-12-30", "2021-03-26", "2021-03-29", "2022-09-30", "2022-12-30", "2023-03-17", "2023-03-20", "2023-06-12"]}
    facts["cs rebased"] = {d: cr.loc[:d].iloc[-1].round(1).to_dict() for d in ["2021-03-29", "2022-12-30", "2023-03-17", "2023-03-20", "2023-06-12"]}
    csi = cs.get_income_statement().T.astype(float)
    csi.index = csi.index.astype(str)
    facts["cs net income bn"] = (csi["Net Income"] / 1e9).round(3).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

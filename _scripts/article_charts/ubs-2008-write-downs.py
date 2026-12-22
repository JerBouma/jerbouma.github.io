"""The charts of /articles/ubs-2008-write-downs.

Writes assets/data/article-charts/ubs-2008-write-downs.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ubs-2008-write-downs.py

UBS's yearly accounts come from FinancialModelingPrep under the ticker of its New York listing
(UBS). Its fiscal year is the calendar year; the figures up to 2017 are in Swiss francs and from
2018 in US dollars, the currency UBS reports in since then, so the charts stop at 2012 and the
dollar years are only used in the text. Daily prices are the Swiss listing (UBSG.SW) from Yahoo
Finance against the SMI; both are prices without dividends. First Republic Bank (FRC, delisted
after 28 April 2023) comes from FinancialModelingPrep, against the S&P 500.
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

SLUG = "ubs-2008-write-downs"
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

    # yearly accounts, 1999 to 2025 (francs to 2017, dollars from 2018)
    y = toolkit(["UBS"], key, "1999-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    inc = y.get_income_statement().T.astype(float)
    bs = y.get_balance_sheet_statement().T.astype(float)
    inc.index = inc.index.astype(str)
    bs.index = bs.index.astype(str)
    grow = [str(i) for i in range(1999, 2013)]
    crisis = [str(i) for i in range(2003, 2013)]

    # 1. total assets per franc of equity, 1999 to 2012 (a ratio, so the currency drops out)
    leverage = bs["Total Assets"] / bs["Total Equity"]
    out["ubs-leverage"] = {
        "type": "line",
        "title": "Total assets of UBS per franc of equity",
        "subtitle": "At 31 December, 1999 to 2012",
        "note": [
            "Total assets divided by total equity on the balance sheet at the end of each year, as FinancialModelingPrep reports them. The higher the number, the less of the balance sheet is paid for by the shareholders' own money and the smaller the loss that wipes it out.",
            "Total assets include the replacement values of derivatives, shown in full on both sides of the balance sheet, which swelled in 2008. Regulators measure leverage in other ways, so the level is not a regulatory ratio; the change over the years is the point.",
        ],
        "source": SOURCE,
        "x": grow,
        "series": [{"name": "Assets per franc of equity", "data": values(leverage.loc[grow], 1)}],
        "format": "multiple",
        "markers": [{"x": "2007", "label": "Write-downs begin"}],
    }
    facts["total assets bn"] = (bs["Total Assets"] / 1e9).loc["1999":"2013"].round(1).to_dict()
    facts["equity bn"] = (bs["Total Equity"] / 1e9).loc["1999":"2013"].round(1).to_dict()
    facts["assets per equity"] = (bs["Total Assets"] / bs["Total Equity"]).loc["1999":"2013"].round(1).to_dict()

    # 2. net income, 2003 to 2012, billions of francs
    ni = inc["Net Income"] / 1e9
    out["ubs-net-income"] = {
        "type": "bar",
        "title": "Net income of UBS",
        "subtitle": "Yearly, billions of Swiss francs, 2003 to 2012",
        "note": [
            "Net income as FinancialModelingPrep reports it from the accounts as restated in later years. UBS first reported a net loss attributable to its shareholders of 19.7 billion francs for 2008, in February 2009; this series shows 21.7 billion, so the bars can differ from the figures in the bank's first releases.",
            "The loss of 2012 falls in the year UBS shrank its investment bank and paid fines over the manipulation of Libor, years after the write-downs of 2007 to 2009.",
        ],
        "source": SOURCE,
        "x": crisis,
        "series": [{"name": "Net income", "data": values(ni.loc[crisis], 2)}],
        "format": "number",
        "markers": [{"x": "2008", "label": "Rescue"}],
    }
    facts["net income bn"] = ni.round(3).to_dict()
    facts["diluted shares bn"] = (inc["Weighted Average Shares Diluted"] / 1e9).loc["2003":"2013"].round(3).to_dict()

    # 3. share price against the SMI, record close of 1 June 2007 = 100
    p = toolkit(["UBSG.SW"], key, "2007-01-01", "2025-12-31", benchmark_ticker="^SSMI", enforce_source="YahooFinance")
    close = p.get_historical_data()["Close"][["UBSG.SW", "Benchmark"]].astype(float).dropna()
    close.index = close.index.astype(str)
    record = close["UBSG.SW"].loc[:"2007-12-31"].idxmax()
    rebased = close.loc[record:] / close.loc[record] * 100
    w = weekly(rebased)
    low = rebased["UBSG.SW"].loc[:"2009-12-31"].idxmin()
    if low not in w.index:
        w = pd.concat([w, rebased.loc[[low]]]).sort_index()
    w_short = w.loc[:"2009-12-31"]

    def snap(day):
        """The first weekly date on or after an event, so the marker sits on a value of the axis."""
        return next(d for d in w.index if d >= day)

    events = [
        {"x": snap("2008-06-02"), "label": "Rights issue"},
        {"x": snap("2008-10-16"), "label": "Rescue"},
    ]
    out["ubs-price"] = {
        "type": "tabs",
        "title": "Share price of UBS against the SMI",
        "subtitle": "Record close of 1 June 2007 = 100",
        "note": [
            "Both lines are set to 100 on 1 June 2007, UBS's record close, and show the last close of each week, plus the close of 9 March 2009, the low. Both are prices without dividends. UBS's prices are not adjusted for its rights issue of June 2008, which sold new shares below the market price, so the fall after it is slightly larger than the loss of a shareholder who took up the new shares.",
            "The longer tab uses a logarithmic scale, so the same distance up or down is the same percentage change.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2007 to 2009", "x": list(w_short.index), "series": [
                {"name": "UBS", "data": values(w_short["UBSG.SW"], 1)},
                {"name": "SMI", "data": values(w_short["Benchmark"], 1)},
            ], "format": "number", "markers": events},
            {"type": "line", "label": "2007 to 2025", "x": list(w.index), "log": True, "series": [
                {"name": "UBS", "data": values(w["UBSG.SW"], 1)},
                {"name": "SMI", "data": values(w["Benchmark"], 1)},
            ], "format": "number", "markers": events},
        ],
    }
    raw = close["UBSG.SW"]
    days = ["2007-06-01", "2007-10-01", "2007-12-10", "2007-12-28", "2008-04-01", "2008-06-02", "2008-10-15", "2008-10-16", "2008-12-30", "2009-03-09", "2009-12-30", "2012-12-28", "2025-12-30"]
    facts["record"] = [record, round(float(raw.loc[record]), 2)]
    facts["low"] = [low, round(float(raw.loc[low]), 2)]
    facts["close"] = {d: round(float(raw.loc[:d].iloc[-1]), 2) for d in days}
    facts["rebased"] = {d: rebased.loc[:d].iloc[-1].round(1).to_dict() for d in days}
    ret = raw.pct_change() * 100
    facts["daily % on event days"] = {d: round(float(ret.loc[d]), 1) for d in ["2007-10-01", "2007-12-10", "2008-04-01", "2008-10-16"]}

    # 4. Then and Now: First Republic Bank against the S&P 500, 30 December 2022 = 100
    fr = toolkit(["FRC"], key, "2022-12-01", "2023-04-28", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    fc = fr.get_historical_data()["Close"][["FRC", "Benchmark"]].astype(float).dropna()
    fc.index = fc.index.astype(str)
    fcr = fc.loc["2022-12-30":] / fc.loc["2022-12-30"] * 100
    out["ubs-then-now"] = {
        "type": "line",
        "title": "Share price of First Republic Bank against the S&P 500",
        "subtitle": "Daily, 30 December 2022 = 100, to 28 April 2023",
        "note": [
            "Both lines are set to 100 on 30 December 2022, the last close of that year, and show every daily close to 28 April 2023, First Republic's last day on the New York Stock Exchange. Neither includes dividends. The bank was closed on 1 May 2023 and JPMorgan Chase took over its deposits and most of its assets.",
        ],
        "source": PRICES_FMP,
        "x": list(fcr.index),
        "series": [
            {"name": "First Republic", "data": values(fcr["FRC"], 2)},
            {"name": "S&P 500", "data": values(fcr["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2023-03-10", "label": "SVB fails"}, {"x": "2023-04-25", "label": "Results"}],
    }
    f = fc["FRC"]
    facts["frc close"] = {d: round(float(f.loc[:d].iloc[-1]), 2) for d in ["2022-12-30", "2023-03-08", "2023-03-09", "2023-03-10", "2023-03-13", "2023-03-16", "2023-04-24", "2023-04-25", "2023-04-28"]}
    facts["frc rebased"] = {d: fcr.loc[:d].iloc[-1].round(1).to_dict() for d in ["2023-03-13", "2023-04-24", "2023-04-25", "2023-04-28"]}
    facts["frc daily % worst"] = (f.pct_change() * 100).nsmallest(4).round(1).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

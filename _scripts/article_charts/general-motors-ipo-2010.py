"""The charts of /articles/general-motors-ipo-2010.

Writes assets/data/article-charts/general-motors-ipo-2010.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/general-motors-ipo-2010.py

General Motors' yearly accounts come from FinancialModelingPrep (GM), in dollars; the fiscal year
is the calendar year. 2008 is the old General Motors, from 2009 the company that bought its
business in July 2009. Prices are daily closes without dividends against the S&P 500 (^GSPC).
Hertz (HTZ) is the Then and Now.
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

SLUG = "general-motors-ipo-2010"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"
IPO_PRICE = 33.0
HERTZ_PRICE = 29.0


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

    # yearly accounts, 2008 to 2025, dollars
    y = toolkit(["GM"], key, "2008-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    inc = y.get_income_statement().T.astype(float)
    bs = y.get_balance_sheet_statement().T.astype(float)
    inc.index = inc.index.astype(str)
    bs.index = bs.index.astype(str)

    # 1. equity and debt, 2008 to 2012
    years = [str(i) for i in range(2008, 2013)]
    out["gmi-balance"] = {
        "type": "bar",
        "title": "Equity and debt of General Motors",
        "subtitle": "At 31 December, billions of dollars, 2008 to 2012",
        "note": [
            "Total equity and total debt on the balance sheet as FinancialModelingPrep reports them. The figures for 2008 are those of the old General Motors, from 2009 those of the new company that bought its business on 10 July 2009.",
            "Total debt does not include the debts the old company left behind in bankruptcy, nor GM's pension obligations.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Total equity", "data": values(bs["Total Equity"].loc[years] / 1e9, 1)},
            {"name": "Total debt", "data": values(bs["Total Debt"].loc[years] / 1e9, 1)},
        ],
        "format": "number",
        "markers": [{"x": "2009", "label": "Bankruptcy"}],
    }
    facts["equity bn"] = (bs["Total Equity"] / 1e9).round(1).to_dict()
    facts["debt bn"] = (bs["Total Debt"] / 1e9).round(1).to_dict()

    # 2. share price against the S&P 500, IPO price = 100
    p = toolkit(["GM"], key, "2010-11-01", "2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    close = p.get_historical_data()["Close"][["GM", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    sp_ipo = close.loc["2010-11-17", "Benchmark"]
    close = close.loc["2010-11-18":].dropna()
    rebased = pd.DataFrame({"GM": close["GM"] / IPO_PRICE * 100, "Benchmark": close["Benchmark"] / sp_ipo * 100})
    start = pd.DataFrame({"GM": [100.0], "Benchmark": [100.0]}, index=["2010-11-17"])
    w = pd.concat([start, weekly(rebased)])
    low = rebased["GM"].loc[:"2013-12-31"].idxmin()
    if low not in w.index:
        w = pd.concat([w, rebased.loc[[low]]]).sort_index()
    w_short = w.loc[:"2013-12-31"]

    def snap(day):
        return next(d for d in w.index if d >= day)

    events = [{"x": snap("2013-12-09"), "label": "Treasury out"}]
    out["gmi-price"] = {
        "type": "tabs",
        "title": "Share price of General Motors against the S&P 500",
        "subtitle": "IPO price of $33 and the S&P 500 on 17 November 2010 = 100",
        "note": [
            "General Motors is set to 100 at its offer price of $33 on 17 November 2010, the S&P 500 at its close that day. The lines show the last close of each week, plus GM's lowest close before 2014. Both are prices without dividends; GM paid no dividend on its common shares until 2014.",
            "The longer tab uses a logarithmic scale, so the same distance up or down is the same percentage change.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2010 to 2013", "x": list(w_short.index), "series": [
                {"name": "General Motors", "data": values(w_short["GM"], 1)},
                {"name": "S&P 500", "data": values(w_short["Benchmark"], 1)},
            ], "format": "number", "markers": events},
            {"type": "line", "label": "2010 to 2025", "x": list(w.index), "log": True, "series": [
                {"name": "General Motors", "data": values(w["GM"], 1)},
                {"name": "S&P 500", "data": values(w["Benchmark"], 1)},
            ], "format": "number", "markers": events},
        ],
    }
    raw = close["GM"]
    facts["first close"] = [raw.index[0], raw.iloc[0]]
    facts["low to 2013"] = [low, round(float(raw.loc[low]), 2)]
    facts["first close >= 33 after mid 2011"] = raw[(raw >= IPO_PRICE) & (raw.index > "2011-06-01")].index[0]
    facts["share of days below 33 to 2013"] = round(float((raw.loc[:"2013-12-31"] < IPO_PRICE).mean() * 100), 1)
    facts["share of days below 33 to 2020"] = round(float((raw.loc[:"2020-12-31"] < IPO_PRICE).mean() * 100), 1)
    facts["covid low"] = [raw.loc["2020-01-01":"2020-12-31"].idxmin(), round(float(raw.loc["2020-01-01":"2020-12-31"].min()), 2)]
    days = ["2011-12-30", "2012-12-31", "2013-12-09", "2013-12-31", "2016-12-30", "2020-12-31", "2025-12-31"]
    facts["close"] = {d: round(float(raw.loc[:d].iloc[-1]), 2) for d in days}
    facts["rebased"] = {d: rebased.loc[:d].iloc[-1].round(1).to_dict() for d in days}

    # 3. revenue and net income, 2010 to 2025
    run = [str(i) for i in range(2010, 2026)]
    out["gmi-profit"] = {
        "type": "tabs",
        "title": "Net income and revenue of General Motors",
        "subtitle": "Billions of dollars, 2010 to 2025",
        "note": [
            "Net income and revenue as FinancialModelingPrep reports them, for the calendar year. Net income for 2017 is left out: FinancialModelingPrep shows close to zero, while GM reported a net loss of about $3.9 billion, after a charge of $6.2 billion on the sale of Opel and Vauxhall to PSA and one of $7.3 billion on its deferred tax assets after the US tax reform of December 2017.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Net income", "x": run, "series": [
                {"name": "Net income", "data": values(inc["Net Income"].loc[run].where(lambda s: s.index != "2017") / 1e9, 2)},
            ], "format": "number"},
            {"type": "bar", "label": "Revenue", "x": run, "series": [
                {"name": "Revenue", "data": values(inc["Revenue"].loc[run] / 1e9, 1)},
            ], "format": "number"},
        ],
    }
    facts["net income bn"] = (inc["Net Income"] / 1e9).round(2).to_dict()
    facts["revenue bn"] = (inc["Revenue"] / 1e9).round(1).to_dict()
    facts["net income 2010-2025 avg bn"] = round(float(inc["Net Income"].loc[run].mean() / 1e9), 2)
    facts["eps diluted"] = inc["EPS Diluted"].round(2).to_dict()
    facts["pe at year end"] = {yr: round(float(raw.loc[:f"{yr}-12-31"].iloc[-1] / inc.loc[yr, "EPS Diluted"]), 1) for yr in run if inc.loc[yr, "EPS Diluted"] > 0.5}

    # 4. diluted shares, 2010 to 2025
    shares = inc["Weighted Average Shares Diluted"] / 1e6
    out["gmi-shares"] = {
        "type": "bar",
        "title": "Diluted shares of General Motors",
        "subtitle": "Weighted average for the year, millions, 2010 to 2025",
        "note": [
            "The weighted average number of shares in the year as FinancialModelingPrep reports it, including the shares that options and warrants would add. It moves with buybacks and new shares, and it lags them: a buyback late in a year shows fully only in the next year's average.",
        ],
        "source": SOURCE,
        "x": run,
        "series": [{"name": "Diluted shares", "data": values(shares.loc[run], 0)}],
        "format": "number",
    }
    facts["diluted shares m"] = shares.round(0).to_dict()

    # 5. Then and Now: Hertz against the S&P 500 from its listing price of $29
    h = toolkit(["HTZ"], key, "2021-11-01", "2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    hc = h.get_historical_data()["Close"][["HTZ", "Benchmark"]].astype(float)
    hc.index = hc.index.astype(str)
    sp_list = hc.loc["2021-11-08", "Benchmark"]
    hc = hc.loc["2021-11-09":].dropna()
    hr = pd.DataFrame({"HTZ": hc["HTZ"] / HERTZ_PRICE * 100, "Benchmark": hc["Benchmark"] / sp_list * 100})
    hw = pd.concat([pd.DataFrame({"HTZ": [100.0], "Benchmark": [100.0]}, index=["2021-11-08"]), weekly(hr)])
    out["gmi-then-now"] = {
        "type": "line",
        "title": "Share price of Hertz against the S&P 500",
        "subtitle": "Listing price of $29 and the S&P 500 on 8 November 2021 = 100, to 31 December 2025",
        "note": [
            "Hertz is set to 100 at $29, the price at which its owners sold shares when it listed on Nasdaq on 9 November 2021, the S&P 500 at its close the day before. The lines show the last close of each week, without dividends; Hertz paid none.",
        ],
        "source": PRICES,
        "x": list(hw.index),
        "series": [
            {"name": "Hertz", "data": values(hw["HTZ"], 1)},
            {"name": "S&P 500", "data": values(hw["Benchmark"], 1)},
        ],
        "format": "number",
    }
    hraw = hc["HTZ"]
    facts["hertz first close"] = [hraw.index[0], hraw.iloc[0]]
    facts["hertz low"] = [hraw.idxmin(), round(float(hraw.min()), 2)]
    facts["hertz rebased"] = {d: hr.loc[:d].iloc[-1].round(1).to_dict() for d in ["2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]}
    hy = toolkit(["HTZ"], key, "2019-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    hinc = hy.get_income_statement().T.astype(float)
    hinc.index = hinc.index.astype(str)
    facts["hertz net income bn"] = (hinc["Net Income"] / 1e9).round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

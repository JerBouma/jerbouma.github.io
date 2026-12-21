"""The charts of /articles/stellantis-fiat-chrysler.

Writes assets/data/article-charts/stellantis-fiat-chrysler.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stellantis-fiat-chrysler.py

The yearly accounts are those of the listed company that was Fiat S.p.A. until 2014, Fiat
Chrysler Automobiles (FCA) until 2020 and Stellantis from 2021, in euros, as FinancialModelingPrep
reports them under STLAM.MI. 2010 is restated without Fiat Industrial (demerged 1 January 2011),
so the charts start there. Prices are the Milan listing (STLAM.MI) against the FTSE MIB
(FTSEMIB.MI), adjusted by FinancialModelingPrep for the Fiat Industrial and Ferrari spin-offs, without
ordinary dividends. Nissan (7201.T) against the Nikkei 225 (^N225) is the Then and Now.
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

SLUG = "stellantis-fiat-chrysler"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"
TICKER = "STLAM.MI"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # yearly accounts, 2009 to 2025, euros
    y = toolkit([TICKER], key, "2009-01-01", "2025-12-31")
    inc = y.get_income_statement().T.astype(float)
    bs = y.get_balance_sheet_statement().T.astype(float)
    inc.index = inc.index.astype(str)
    bs.index = bs.index.astype(str)
    years = [str(i) for i in range(2010, 2026)]
    to_2020 = [str(i) for i in range(2010, 2021)]

    # 1. revenue, 2010 to 2020 and 2010 to 2025
    revenue = inc["Revenue"] / 1e9
    rev_markers = [{"x": "2011", "label": "Chrysler consolidated"}]
    out["stl-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Fiat, FCA and Stellantis",
        "subtitle": "Billions of euros, by calendar year, 2010 to 2025",
        "note": [
            "Revenue of the listed company: Fiat until 2014, Fiat Chrysler Automobiles (FCA) until 2020 and Stellantis from 2021, as FinancialModelingPrep reports it. Fiat consolidated Chrysler from 1 June 2011, when it took control with 46% of the shares (it passed half that July), so 2011 holds seven months of Chrysler. 2010 is restated without the trucks and tractors of Fiat Industrial, which Fiat demerged on 1 January 2011.",
            "Ferrari is included until its spin-off at the start of 2016 and Peugeot, Citroën and Opel from the merger with PSA on 16 January 2021.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2010 to 2020", "x": to_2020, "series": [
                {"name": "Revenue", "data": values(revenue.loc[to_2020], 1)},
            ], "format": "number", "markers": rev_markers},
            {"type": "bar", "label": "2010 to 2025", "x": years, "series": [
                {"name": "Revenue", "data": values(revenue.loc[years], 1)},
            ], "format": "number", "markers": rev_markers + [{"x": "2021", "label": "Merger with PSA"}]},
        ],
    }
    facts["revenue bn"] = revenue.round(1).to_dict()

    # 2. operating margin, 2010 to 2025
    margin = inc["Operating Income"] / inc["Revenue"] * 100
    out["stl-margin"] = {
        "type": "tabs",
        "title": "Operating margin of Fiat, FCA and Stellantis",
        "subtitle": "Operating income as a share of revenue, by calendar year, 2010 to 2025",
        "note": [
            "Operating income divided by revenue, both as FinancialModelingPrep reports them. Operating income here is after restructuring charges and write-downs. In 2025 Stellantis took about €25 billion of such charges on revenue of €154 billion, so its margin here is -14.5%, against -0.5% on the adjusted operating income it puts first in its results, which leaves those charges out.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2010 to 2020", "x": to_2020, "series": [
                {"name": "Operating margin", "data": values(margin.loc[to_2020] / 100, 4)},
            ], "format": "percent"},
            {"type": "bar", "label": "2010 to 2025", "x": years, "series": [
                {"name": "Operating margin", "data": values(margin.loc[years] / 100, 4)},
            ], "format": "percent", "markers": [{"x": "2021", "label": "Merger with PSA"}]},
        ],
    }
    facts["operating margin %"] = margin.round(2).to_dict()
    facts["operating income bn"] = (inc["Operating Income"] / 1e9).round(2).to_dict()
    facts["net income bn"] = (inc["Net Income"] / 1e9).round(2).to_dict()
    facts["avg margin 2010-2020"] = round(float(margin.loc[to_2020].mean()), 2)
    facts["avg margin 2021-2023"] = round(float(margin.loc[["2021", "2022", "2023"]].mean()), 2)

    # 3. cash and debt, 2009 to 2020
    debt_years = [str(i) for i in range(2011, 2021)]
    net_debt = (bs["Total Debt"] - bs["Cash and Cash Equivalents"]) / 1e9
    out["stl-debt"] = {
        "type": "line",
        "title": "Net debt of Fiat and FCA",
        "subtitle": "Total debt minus cash at 31 December, billions of euros, 2011 to 2020",
        "note": [
            "Total debt minus cash and cash equivalents on the balance sheet as FinancialModelingPrep reports them, for the whole group. Below zero, the company holds more cash than it owes. FCA's own industrial net debt leaves out the borrowing of its car loan businesses and other investments, so it reached zero earlier, in the second half of 2018.",
            "The chart starts in 2011, the first year-end with Chrysler's debt and cash in the accounts and without Fiat Industrial.",
        ],
        "source": SOURCE,
        "x": debt_years,
        "area": True,
        "series": [{"name": "Net debt", "data": values(net_debt.loc[debt_years], 1)}],
        "format": "number",
        "markers": [{"x": "2014", "label": "Rest of Chrysler bought"}],
    }
    facts["net debt bn"] = net_debt.round(1).to_dict()
    facts["total debt bn"] = (bs["Total Debt"] / 1e9).round(1).to_dict()
    facts["cash bn"] = (bs["Cash and Cash Equivalents"] / 1e9).round(1).to_dict()
    facts["equity bn"] = (bs["Total Equity"] / 1e9).round(1).to_dict()

    # 4. share price against the FTSE MIB, 29 April 2009 = 100
    p = toolkit([TICKER], key, "2009-04-01", "2025-12-31", benchmark_ticker="FTSEMIB.MI")
    close = p.get_historical_data()["Close"][[TICKER, "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["2009-04-29":].dropna()
    base = close.iloc[0]
    rebased = close / base * 100
    w = weekly(rebased)
    if rebased.index[0] not in w.index:
        w = pd.concat([rebased.iloc[[0]], w]).sort_index()
    w_short = w.loc[:"2021-01-15"]

    def snap(day):
        return next(d for d in w.index if d >= day)

    events = [{"x": snap("2014-10-13"), "label": "FCA in New York"}, {"x": snap("2018-07-25"), "label": "Marchionne dies"}]
    out["stl-price"] = {
        "type": "tabs",
        "title": "Share price of Fiat, FCA and Stellantis against the FTSE MIB",
        "subtitle": "Milan, 29 April 2009 = 100, to 30 December 2025",
        "note": [
            "Fiat, FCA from October 2014 and Stellantis from January 2021, on the Milan stock exchange, against the FTSE MIB index of the largest Italian companies, both set to 100 at their close on 29 April 2009, the day before Chrysler filed for bankruptcy. The lines show the last close of each week, without ordinary dividends.",
            "The share price is adjusted for the shares Fiat handed to its shareholders when it spun off Fiat Industrial in January 2011 and Ferrari in January 2016, as if those shares had been sold and the money put back into Fiat, so the line also carries the value of those two businesses. It is also adjusted for the special payouts around the merger with PSA in January 2021, which makes the daily moves around that date unreliable. The longer tab uses a logarithmic scale, so the same distance up or down is the same percentage change.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2009 to 2021", "x": list(w_short.index), "series": [
                {"name": "Fiat and FCA", "data": values(w_short[TICKER], 1)},
                {"name": "FTSE MIB", "data": values(w_short["Benchmark"], 1)},
            ], "format": "number", "markers": events},
            {"type": "line", "label": "2009 to 2025", "x": list(w.index), "log": True, "series": [
                {"name": "Fiat, FCA and Stellantis", "data": values(w[TICKER], 1)},
                {"name": "FTSE MIB", "data": values(w["Benchmark"], 1)},
            ], "format": "number", "markers": events + [{"x": snap("2021-01-18"), "label": "Stellantis"}]},
        ],
    }
    facts["base close"] = base.round(3).to_dict()
    days = ["2009-06-10", "2011-12-30", "2013-12-31", "2014-01-02", "2014-10-13", "2015-12-31", "2017-12-29", "2018-06-01", "2018-07-24", "2018-07-25", "2018-07-26", "2019-12-31", "2020-03-18", "2021-01-15", "2021-12-31", "2023-12-29", "2024-03-28", "2024-11-29", "2024-12-02", "2025-12-30"]
    facts["rebased"] = {d: rebased.loc[:d].iloc[-1].round(1).to_dict() for d in days}
    facts["close"] = {d: round(float(close[TICKER].loc[:d].iloc[-1]), 2) for d in days}
    facts["peak 2024"] = [close[TICKER].loc["2024-01-01":"2024-12-31"].idxmax(), round(float(close[TICKER].loc["2024-01-01":"2024-12-31"].max()), 2)]
    facts["low 2025"] = [close[TICKER].loc["2025-01-01":"2025-12-31"].idxmin(), round(float(close[TICKER].loc["2025-01-01":"2025-12-31"].min()), 2)]
    facts["peak to 2025 end %"] = round(float(close[TICKER].loc["2025-12-30"] / close[TICKER].loc["2024-01-01":"2024-12-31"].max() * 100 - 100), 1)
    r = close[TICKER].pct_change()
    facts["biggest daily moves"] = {d: round(float(v) * 100, 1) for d, v in r.abs().sort_values().tail(6).items()}

    # 5. Then and Now: Nissan against the Nikkei 225 from 17 December 2024
    n = toolkit(["7201.T"], key, "2024-12-01", "2025-12-31", benchmark_ticker="^N225")
    nc = n.get_historical_data()["Close"][["7201.T", "Benchmark"]].astype(float)
    nc.index = nc.index.astype(str)
    nc = nc.loc["2024-12-17":].dropna()
    nr = nc / nc.iloc[0] * 100
    out["stl-then-now"] = {
        "type": "line",
        "title": "Share price of Nissan against the Nikkei 225",
        "subtitle": "Tokyo, 17 December 2024 = 100, to 30 December 2025",
        "note": [
            "Nissan Motor on the Tokyo stock exchange against the Nikkei 225 index, both set to 100 at their close on 17 December 2024, the day before reports that Nissan and Honda were in merger talks. Daily closes without dividends.",
        ],
        "source": PRICES,
        "x": list(nr.index),
        "series": [
            {"name": "Nissan", "data": values(nr["7201.T"], 1)},
            {"name": "Nikkei 225", "data": values(nr["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2024-12-23", "label": "Talks begin"}, {"x": "2025-02-13", "label": "Talks end"}],
    }
    facts["nissan close"] = {d: round(float(nc["7201.T"].loc[:d].iloc[-1]), 1) for d in ["2024-12-17", "2024-12-18", "2024-12-23", "2025-02-12", "2025-02-13", "2025-12-30"]}
    facts["nissan rebased"] = {d: nr.loc[:d].iloc[-1].round(1).to_dict() for d in ["2024-12-18", "2024-12-23", "2025-02-13", "2025-12-30"]}
    facts["nissan low"] = [nc["7201.T"].idxmin(), round(float(nc["7201.T"].min()), 1)]
    ny = toolkit(["7201.T"], key, "2019-01-01", "2025-12-31")
    ninc = ny.get_income_statement().T.astype(float)
    ninc.index = ninc.index.astype(str)
    facts["nissan net income bn yen"] = (ninc["Net Income"] / 1e9).round(0).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

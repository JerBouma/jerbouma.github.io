"""The charts of /articles/ab-inbev-sabmiller-debt.

Writes assets/data/article-charts/ab-inbev-sabmiller-debt.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ab-inbev-sabmiller-debt.py

AB InBev (ABI.BR, listed in Brussels; BUD is its American depositary share from 2009) reports in
dollars and its financial year is the calendar year; its share price is in euros, against the
Euro Stoxx 50 (^STOXX50E). Takeda (4502.T) and its purchase of Shire are the Then and Now,
against the Nikkei 225 (^N225).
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

SLUG = "ab-inbev-sabmiller-debt"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def row(frame, name) -> pd.Series:
    s = frame.loc[name].astype(float)
    s.index = s.index.astype(str)
    return s


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    out = frame.groupby(dates.to_period("W-FRI")).tail(1)
    if frame.index[0] not in out.index:
        out = pd.concat([frame.iloc[[0]], out]).sort_index()
    return out


def snap(index, day):
    return next(d for d in index if d >= day)


def closes(key, ticker, benchmark, start, end) -> pd.DataFrame:
    c = toolkit([ticker], key, start, end, benchmark_ticker=benchmark).get_historical_data()["Close"][[ticker, "Benchmark"]].astype(float)
    c.index = c.index.astype(str)
    return c.dropna()


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. net debt, 2002 to 2025
    y = toolkit(["ABI.BR"], key, "2001-01-01", "2025-12-31")
    bal = y.get_balance_sheet_statement()
    inc = y.get_income_statement()
    cf = y.get_cash_flow_statement()
    years = [str(i) for i in range(2004, 2026)]
    net_debt = row(bal, "Net Debt") / 1e9
    ebitda = row(inc, "EBITDA") / 1e9
    out["abi-debt"] = {
        "type": "bar",
        "title": "Net debt of AB InBev",
        "subtitle": "Billions of dollars at the end of each year, 2004 to 2025",
        "note": [
            "Net debt is borrowing minus cash. Until November 2008 the company was InBev, formed in 2004 from Interbrew and AmBev. Anheuser-Busch counts from 18 November 2008 and SABMiller from 10 October 2016.",
            "AB InBev has reported in dollars since 2009; the earlier years, which InBev reported in euros, are in dollars as FinancialModelingPrep gives them. Debt owed in euros, pounds and other currencies moves with the exchange rate too.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Net debt", "data": values(net_debt[years], 1)}],
        "format": "number",
        "markers": [{"x": "2008", "label": "Anheuser-Busch"}, {"x": "2016", "label": "SABMiller"}],
    }
    facts["net debt bn"] = net_debt.round(1).to_dict()
    facts["total debt bn"] = (row(bal, "Total Debt") / 1e9).round(1).to_dict()
    facts["ebitda bn"] = ebitda.round(2).to_dict()
    facts["net debt / ebitda"] = (net_debt / ebitda).round(2).to_dict()
    facts["goodwill bn"] = (row(bal, "Goodwill") / 1e9).round(1).to_dict()
    facts["interest expense bn"] = (row(inc, "Interest Expense") / 1e9).round(2).to_dict()
    facts["dividends paid bn"] = (row(cf, "Dividends Paid") / 1e9).round(2).to_dict()
    facts["shares bn"] = (row(inc, "Weighted Average Shares") / 1e9).round(3).to_dict()

    # 2. revenue and EBITDA, 2002 to 2025
    revenue = row(inc, "Revenue") / 1e9
    out["abi-revenue"] = {
        "type": "bar",
        "title": "Revenue and EBITDA of AB InBev",
        "subtitle": "Billions of dollars, 2004 to 2025",
        "note": [
            "EBITDA is the profit before interest, tax, depreciation and amortisation, as FinancialModelingPrep reports it, with one-off costs and gains included. 2008 holds only six weeks of Anheuser-Busch and 2016 less than three months of SABMiller, along with the costs of the deal. 2013 is lifted by a gain of about $6.4 billion on the stake in Grupo Modelo that AB InBev already held when it bought the rest of the Mexican brewer, and 2020 is lowered by the pandemic.",
            "Revenue is in dollars, while most of the beer is sold in reais, pesos, rand and other currencies, so a stronger dollar lowers it without a bottle less being sold.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Revenue", "data": values(revenue[years], 1)},
            {"name": "EBITDA", "data": values(ebitda[years], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2008", "label": "Anheuser-Busch"}, {"x": "2016", "label": "SABMiller"}],
    }
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["ebitda margin %"] = (ebitda / revenue * 100).round(1).to_dict()
    facts["net income bn"] = (row(inc, "Net Income") / 1e9).round(2).to_dict()

    # 3. the share price against the Euro Stoxx 50, weekly, 11 July 2008 = 100
    close = closes(key, "ABI.BR", "^STOXX50E", "2007-01-01", "2025-12-31")
    base = "2008-07-11"
    long = close.loc[base:]
    long = long / long.iloc[0] * 100
    short = long.loc[:"2020-12-31"]
    events = [("2008-11-18", "Anheuser-Busch bought"), ("2016-10-10", "SABMiller bought"), ("2018-10-25", "Dividend halved")]
    out["abi-price"] = {
        "type": "tabs",
        "title": "Share price of AB InBev against the Euro Stoxx 50",
        "subtitle": "Weekly close, 11 July 2008 = 100, 2008 to 2020 and 2008 to 2025",
        "note": [
            "11 July 2008 is the last trading day before Anheuser-Busch agreed to the offer. AB InBev's shares trade in Brussels, in euros. Prices are without dividends and adjusted by the data provider for changes in the number of shares, so they can differ from the prices quoted at the time.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2008 to 2020", "x": list(weekly(short).index), "series": [
                {"name": "AB InBev", "data": values(weekly(short)["ABI.BR"], 1)},
                {"name": "Euro Stoxx 50", "data": values(weekly(short)["Benchmark"], 1)},
            ], "format": "number", "markers": [{"x": snap(weekly(short).index, d), "label": l} for d, l in events]},
            {"type": "line", "label": "2008 to 2025", "x": list(weekly(long).index), "series": [
                {"name": "AB InBev", "data": values(weekly(long)["ABI.BR"], 1)},
                {"name": "Euro Stoxx 50", "data": values(weekly(long)["Benchmark"], 1)},
            ], "format": "number", "markers": [{"x": snap(weekly(long).index, d), "label": l} for d, l in events]},
        ],
    }
    r = close.pct_change() * 100
    facts["record close"] = [close["ABI.BR"].idxmax(), round(float(close["ABI.BR"].max()), 2)]
    facts["rebased at record"] = long.loc[close["ABI.BR"].idxmax()].round(1).to_dict()
    low20 = close.loc["2020-01-01":"2020-12-31", "ABI.BR"].idxmin()
    facts["2020 low"] = [low20, round(float(close.loc[low20, "ABI.BR"]), 2)]
    facts["record to 2020 low %"] = round(float(close.loc[low20, "ABI.BR"] / close["ABI.BR"].max() * 100 - 100), 1)
    facts["move 2018-10-25"] = r.loc["2018-10-25"].round(2).to_dict()
    for day in ["2008-07-11", "2008-11-18", "2009-03-09", "2015-09-15", "2015-11-11", "2016-10-10", "2018-10-24", "2019-12-31", "2020-12-31", "2024-12-31", "2025-12-30"]:
        d = snap(close.index, day)
        facts[f"close {d}"] = close.loc[d].round(2).to_dict()
        facts[f"rebased {d}"] = long.loc[d].round(1).to_dict() if d in long.index else None
    facts["record to 2025-12-30 %"] = round(float(close.loc["2025-12-30", "ABI.BR"] / close["ABI.BR"].max() * 100 - 100), 1)
    facts["sabmiller close 2016-10-10 to 2025-12-30 %"] = (close.loc["2025-12-30"] / close.loc["2016-10-10"] * 100 - 100).round(1).to_dict()
    facts["market value end 2025 bn eur"] = round(float(close.loc["2025-12-30", "ABI.BR"] * row(inc, "Weighted Average Shares")["2025"] / 1e9), 1)

    # 4. Then and Now: Takeda after Shire against the Nikkei 225, 27 March 2018 = 100, to 30 December 2024
    t = toolkit(["4502.T"], key, "2014-01-01", "2025-12-31")
    tb = t.get_balance_sheet_statement()
    ti = t.get_income_statement()
    facts["takeda periods"] = [str(c) for c in tb.columns]
    facts["takeda net debt tn yen"] = (row(tb, "Net Debt") / 1e12).round(2).to_dict()
    facts["takeda ebitda tn yen"] = (row(ti, "EBITDA") / 1e12).round(2).to_dict()
    facts["takeda net debt / ebitda"] = (row(tb, "Net Debt") / row(ti, "EBITDA")).round(2).to_dict()
    facts["takeda revenue tn yen"] = (row(ti, "Revenue") / 1e12).round(2).to_dict()
    p = closes(key, "4502.T", "^N225", "2018-01-01", "2024-12-31").loc["2018-03-27":]
    p_r = p / p.iloc[0] * 100
    p_w = weekly(p_r)
    out["abi-then-now"] = {
        "type": "line",
        "title": "Share price of Takeda against the Nikkei 225",
        "subtitle": "Weekly close, 27 March 2018 = 100, 2018 to 2024",
        "note": [
            "27 March 2018 is the last trading day before Takeda said it was considering an offer for Shire. Takeda's financial year ends on 31 March. Prices are without dividends.",
        ],
        "source": PRICES,
        "x": list(p_w.index),
        "series": [{"name": n, "data": values(p_w[c], 1)} for c, n in [("4502.T", "Takeda"), ("Benchmark", "Nikkei 225")]],
        "format": "number",
        "markers": [{"x": snap(p_w.index, "2019-01-08"), "label": "Shire bought"}],
    }
    for day in ["2018-03-27", "2019-01-08", "2020-03-31", "2022-12-30", "2024-12-30"]:
        d = snap(p.index, day)
        facts[f"takeda close {d}"] = p.loc[d].round(1).to_dict()
        facts[f"takeda rebased {d}"] = p_r.loc[d].round(1).to_dict()
    facts["takeda min"] = [p_r["4502.T"].idxmin(), round(float(p_r["4502.T"].min()), 1)]
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

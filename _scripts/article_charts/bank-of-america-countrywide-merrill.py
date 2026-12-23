"""The charts of /articles/bank-of-america-countrywide-merrill.

Writes assets/data/article-charts/bank-of-america-countrywide-merrill.json and nothing else. Prices
and statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bank-of-america-countrywide-merrill.py

Bank of America (BAC) and its two crisis deals: Countrywide Financial (agreed 11 January 2008,
completed 1 July 2008) and Merrill Lynch (agreed 15 September 2008, completed 1 January 2009).
Charts: the share price against the S&P 500 and the KBW Bank Index, net income for 2005 to 2015
and to 2025, the average number of shares. UBS buying Credit Suisse (agreed 19 March 2023) is the
Then and Now.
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

SLUG = "bank-of-america-countrywide-merrill"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICE_SOURCE = "Daily prices via Yahoo Finance"
EVENTS = [
    {"x": "2008-01-11", "label": "Countrywide"},
    {"x": "2008-09-15", "label": "Merrill Lynch"},
    {"x": "2011-06-29", "label": "Bond settlement"},
    {"x": "2014-08-21", "label": "Justice Department"},
]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def closes(tickers, key, start, end, benchmark):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    close = toolkit.get_historical_data()["Close"].astype(float)
    close.index = pd.to_datetime(close.index.astype(str))
    return close


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Share price against the S&P 500 and the KBW Bank Index, 10 January 2008 = 100
    close = closes(["BAC", "^BKX"], key, "2007-12-01", "2025-12-31", "^GSPC")
    close = close.loc["2008-01-10":].rename(columns={"BAC": "Bank of America", "Benchmark": "S&P 500", "^BKX": "KBW Bank Index"})
    names = ["Bank of America", "S&P 500", "KBW Bank Index"]
    daily = close.copy()
    daily.index = daily.index.strftime("%Y-%m-%d")
    rebased = daily / daily.loc["2008-01-10"] * 100
    moves = daily.pct_change() * 100
    facts["BAC close $"] = {d: round(float(daily.loc[d, "Bank of America"]), 2) for d in ["2008-01-10", "2008-07-01", "2008-09-12", "2008-12-31", "2009-03-06", "2009-12-31", "2011-12-19", "2011-12-30", "2014-08-21", "2025-12-31"]}
    facts["BAC low"] = [daily["Bank of America"].idxmin(), round(float(daily["Bank of America"].min()), 2)]
    facts["BAC low 2010-2012"] = [daily["Bank of America"].loc["2010":"2012"].idxmin(), round(float(daily["Bank of America"].loc["2010":"2012"].min()), 2)]
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in ["2008-09-12", "2009-03-06", "2009-03-09", "2011-12-19", "2014-08-21", "2025-12-31"]}
    facts["day moves %"] = {d: moves.loc[d].round(1).to_dict() for d in ["2008-01-11", "2008-09-15", "2009-01-16", "2009-01-20", "2011-08-08", "2011-06-29"]}
    short = rebased.loc[:"2014-12-31"]
    monthly = close.groupby(close.index.to_period("M")).last()
    monthly.index = monthly.index.strftime("%Y-%m")
    mrebased = monthly / close.loc["2008-01-10"] * 100
    facts["month-end rebased 2025-12"] = mrebased.loc["2025-12"].round(1).to_dict()
    out["bac-price"] = {
        "type": "tabs",
        "title": "Share price of Bank of America against the S&P 500 and the KBW Bank Index",
        "subtitle": "Closing prices, 10 January 2008 = 100",
        "note": [
            "All lines are set to 100 on 10 January 2008, the last day before Bank of America agreed to buy Countrywide, when its shares closed at $39.30. The first tab shows daily closes to 31 December 2014, the second month-end closes to 31 December 2025 on a log scale. Dividends are left out.",
            "The KBW Bank Index follows 24 large US banks, Bank of America among them.",
        ],
        "source": PRICE_SOURCE,
        "tabs": [
            {"type": "line", "label": "2008 to 2014", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in names
            ], "format": "number", "markers": EVENTS},
            {"type": "line", "label": "2008 to 2025", "x": list(mrebased.index), "series": [
                {"name": n, "data": values(mrebased[n], 1)} for n in names
            ], "format": "number", "log": True, "markers": [{"x": e["x"][:7], "label": e["label"]} for e in EVENTS]},
        ],
    }

    # 2. Net income, 2005 to 2015 and to 2025
    yearly = Toolkit(["BAC"], api_key=key, start_date="2004-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = yearly.get_income_statement().astype(float)
    income.columns = [str(c) for c in income.columns]
    years = [str(y) for y in range(2005, 2026)]
    first = [str(y) for y in range(2005, 2016)]
    net = income.loc["Net Income before Deductions", years] / 1e9
    common = income.loc["Net Income", years] / 1e9
    shares = income.loc["Weighted Average Shares", years] / 1e9
    facts["net income bn"] = net.round(2).to_dict()
    facts["net income to common bn"] = common.round(2).to_dict()
    facts["net income 2009-2014 sum bn"] = round(float(net["2009":"2014"].sum()), 1)
    facts["net income 2005-2007 avg bn"] = round(float(net["2005":"2007"].mean()), 1)
    facts["revenue bn"] = (income.loc["Revenue", years] / 1e9).round(1).to_dict()
    out["bac-income"] = {
        "type": "tabs",
        "title": "Net income of Bank of America per year",
        "subtitle": "Billions of US dollars",
        "note": [
            "Net income as reported, before the dividends on preferred shares. In 2009 the dividends and repayment costs of the government's preferred shares turned a profit of $6.3 billion into a loss for common shareholders of $2.2 billion.",
            "Countrywide is included from 1 July 2008 and Merrill Lynch from 1 January 2009. The 2014 figure is as restated in later accounts.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2005 to 2015", "x": first, "series": [{"name": "Net income", "data": values(net[first], 2)}], "format": "number", "markers": [{"x": "2008", "label": "Both deals"}, {"x": "2011", "label": "Bond settlement"}, {"x": "2014", "label": "Justice Department"}]},
            {"type": "bar", "label": "2005 to 2025", "x": years, "series": [{"name": "Net income", "data": values(net, 2)}], "format": "number", "markers": [{"x": "2008", "label": "Both deals"}, {"x": "2014", "label": "Justice Department"}]},
        ],
    }

    # 3. Average number of shares, 2005 to 2015 and to 2025
    eps = common / shares
    facts["shares bn"] = shares.round(2).to_dict()
    facts["earnings per share (to common / basic shares) $"] = eps.round(2).to_dict()
    facts["EPS diluted FMP $"] = income.loc["EPS Diluted", years].round(2).to_dict()
    out["bac-shares"] = {
        "type": "tabs",
        "title": "Average number of shares of Bank of America per year",
        "subtitle": "Billions of shares, weighted average over the year",
        "note": [
            "The weighted average of common shares outstanding over each year, without options and convertibles. The shares issued for Merrill Lynch count from 2009; the common shares sold to repay the government in December 2009 count fully from 2010.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2005 to 2015", "x": first, "series": [{"name": "Shares", "data": values(shares[first], 2)}], "format": "number", "markers": [{"x": "2009", "label": "Merrill Lynch"}]},
            {"type": "bar", "label": "2005 to 2025", "x": years, "series": [{"name": "Shares", "data": values(shares, 2)}], "format": "number", "markers": [{"x": "2009", "label": "Merrill Lynch"}]},
        ],
    }

    # 4. Then and Now: UBS after agreeing to buy Credit Suisse, 17 March 2023 = 100
    uclose = closes(["UBSG.SW"], key, "2023-03-01", "2025-12-31", "^SSMI")
    uclose = uclose.dropna().loc["2023-03-17":].rename(columns={"UBSG.SW": "UBS", "Benchmark": "SMI"})
    udaily = uclose.copy()
    udaily.index = udaily.index.strftime("%Y-%m-%d")
    ureb = udaily / udaily.loc["2023-03-17"] * 100
    umoves = udaily.pct_change() * 100
    facts["UBS close CHF"] = {d: round(float(udaily.loc[d, "UBS"]), 2) for d in ["2023-03-17", "2023-03-20", "2023-06-12", udaily.index[-1]]}
    facts["UBS moves %"] = {d: umoves.loc[d].round(1).to_dict() for d in ["2023-03-20", "2023-08-31", "2025-04-03", "2025-04-04"]}
    facts["UBS rebased last"] = [udaily.index[-1], ureb.iloc[-1].round(1).to_dict()]
    facts["UBS min after"] = [udaily["UBS"].idxmin(), round(float(udaily["UBS"].min()), 2)]
    uinc = Toolkit(["UBS"], api_key=key, start_date="2020-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False).get_income_statement().astype(float)
    uinc.columns = [str(c) for c in uinc.columns]
    facts["UBS net income bn $"] = (uinc.loc["Net Income"] / 1e9).round(2).to_dict()
    out["bac-then-now"] = {
        "type": "line",
        "title": "Share price of UBS against the SMI",
        "subtitle": "Daily closes in Swiss francs, 17 March 2023 = 100, to 30 December 2025",
        "note": [
            "Both lines are set to 100 on 17 March 2023, the last trading day before UBS agreed to buy Credit Suisse, when UBS closed at CHF 17.11. The SMI is the index of the 20 largest Swiss companies. Dividends are left out.",
        ],
        "source": PRICE_SOURCE,
        "x": list(ureb.index),
        "series": [{"name": n, "data": values(ureb[n], 1)} for n in ["UBS", "SMI"]],
        "format": "number",
        "markers": [{"x": "2023-06-12", "label": "Takeover completed"}],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

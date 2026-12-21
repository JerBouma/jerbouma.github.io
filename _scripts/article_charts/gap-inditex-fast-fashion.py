"""The charts of /articles/gap-inditex-fast-fashion.

Writes assets/data/article-charts/gap-inditex-fast-fashion.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gap-inditex-fast-fashion.py

Yearly statements come from FinancialModelingPrep: Gap (GAP, until 2024 GPS) from fiscal 1985,
Inditex (ITX.MC) from fiscal 2004 and H&M (HM-B.ST) from fiscal 2010. Gap and Inditex end their
fiscal year around 31 January; each year is labelled by the calendar year it mostly covers (2025
is the year to January 2026). H&M's year ends on 30 November. Daily prices and the euro-dollar
rate come from Yahoo Finance through the Toolkit.

The yearly Gap statement for fiscal 2008 repeats the figures of 2009 for gross profit, operating
income and net income; those three are replaced by the sum of Gap's four quarters of fiscal 2008.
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

SLUG = "gap-inditex-fast-fashion"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"
FISCAL = "Gap's and Inditex's fiscal years end around 31 January; each year is labelled by the calendar year it mostly covers, so 2025 is the year to January 2026."


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def statements(ticker, key, start, end, quarterly=False):
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, quarterly=quarterly, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    income.index = income.index.astype(str)
    balance.index = balance.index.astype(str)
    return income, balance


def prices(tickers, key, start, end, benchmark="^GSPC") -> pd.DataFrame:
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"][tickers + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    return close.loc[start:end].dropna()


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def snap(index, day: str) -> str:
    return next(d for d in index if d >= day)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # Gap's yearly accounts, with fiscal 2008 rebuilt from its four quarters
    gap, _ = statements("GAP", key, "1985-01-01", "2026-06-30")
    gap_q, _ = statements("GAP", key, "2008-01-01", "2009-06-30", quarterly=True)
    for column in ["Gross Profit", "Operating Income", "Net Income"]:
        gap.loc["2008", column] = gap_q.loc[["2008Q1", "2008Q2", "2008Q3", "2008Q4"], column].sum()
    gap = gap.loc[[str(y) for y in range(1985, 2026)]]
    facts["gap 2008 rebuilt"] = (gap.loc["2008", ["Revenue", "Operating Income", "Net Income"]] / 1e9).round(3).to_dict()

    # 1. Gap's revenue from 1985: the rise and the stall
    out["gif-gap-revenue"] = {
        "type": "bar",
        "title": "Revenue of Gap Inc.",
        "subtitle": "Fiscal years 1985 to 2025, billions of dollars",
        "note": [
            FISCAL,
            "Gap Inc. includes Gap, Banana Republic (bought in 1983), Old Navy (opened in 1994) and Athleta (bought in 2008).",
        ],
        "source": SOURCE,
        "x": list(gap.index),
        "series": [{"name": "Revenue", "data": values(gap["Revenue"] / 1e9, 2)}],
        "format": "number",
        "markers": [{"x": "1994", "label": "Old Navy"}, {"x": "2002", "label": "Drexler leaves"}],
    }
    facts["gap revenue bn"] = (gap["Revenue"] / 1e9).round(2).to_dict()

    # 2. Inditex against Gap, revenue in dollars at the average rate of each fiscal year
    itx, _ = statements("ITX.MC", key, "2004-01-01", "2026-06-30")
    itx = itx.loc[[str(y) for y in range(2004, 2026)]]
    fx_tk = Toolkit(["EURUSD=X"], api_key=key, start_date="2004-01-01", end_date="2026-01-31", convert_currency=False, enforce_source="YahooFinance")
    fx = fx_tk.get_historical_data()["Close"]["EURUSD=X"].astype(float).dropna()
    fx.index = pd.to_datetime(fx.index.astype(str))
    # fiscal year Y runs from 1 February of Y to 31 January of Y+1
    fiscal = (fx.index - pd.DateOffset(months=1)).year.astype(str)
    rate = fx.groupby(fiscal).mean().loc[itx.index]
    years = list(itx.index)
    rev = pd.DataFrame({"Gap": gap.loc[years, "Revenue"] / 1e9, "Inditex": itx["Revenue"] * rate / 1e9, "Inditex EUR": itx["Revenue"] / 1e9, "rate": rate})
    out["gif-revenue"] = {
        "type": "line",
        "title": "Revenue of Gap and Inditex",
        "subtitle": "Fiscal years 2004 to 2025, billions of dollars",
        "note": [
            "Inditex reports in euros. Its revenue is converted to dollars at the average euro-dollar rate of each fiscal year, from February to January. " + FISCAL,
            "The yearly accounts of Inditex in the data start with fiscal 2004.",
        ],
        "source": SOURCE + "; euro-dollar rate via Yahoo Finance",
        "x": years,
        "series": [
            {"name": "Gap", "data": values(rev["Gap"], 2)},
            {"name": "Inditex", "data": values(rev["Inditex"], 2)},
        ],
        "format": "number",
        "markers": [{"x": "2008", "label": "Inditex passes Gap"}],
    }
    facts["revenue usd bn"] = rev.round(2).to_dict()

    # 3. operating margin of both, 2004 to 2025
    margin = pd.DataFrame({
        "Gap": gap.loc[years, "Operating Income"] / gap.loc[years, "Revenue"],
        "Inditex": itx["Operating Income"] / itx["Revenue"],
    })
    out["gif-margin"] = {
        "type": "line",
        "title": "Operating margin of Gap and Inditex",
        "subtitle": "Fiscal years 2004 to 2025, operating income as a share of revenue",
        "note": [
            "Operating income is what is left of revenue after the cost of the clothes, the staff, the stores and write-downs, before interest and tax. " + FISCAL,
            "Gap's figure for 2008 is the sum of its four quarters, because the yearly statement in the data repeats the figures of 2009.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Gap", "data": values(margin["Gap"])},
            {"name": "Inditex", "data": values(margin["Inditex"])},
        ],
        "format": "percent",
        "markers": [{"x": "2020", "label": "Pandemic"}],
    }
    facts["operating margin"] = margin.round(4).to_dict()
    facts["avg margin 2004-2019"] = margin.loc["2004":"2019"].mean().round(4).to_dict()
    facts["inditex net income bn eur"] = (itx["Net Income"] / 1e9).round(2).to_dict()

    # 4. share prices from Inditex's first day of trading, 24 May 2001 = 100
    close = prices(["GAP", "ITX.MC"], key, "2001-05-24", "2025-12-31")
    rebased = close / close.iloc[0] * 100
    short = rebased.loc[:"2008-12-31"]
    long_w = weekly(rebased)
    names = {"GAP": "Gap", "ITX.MC": "Inditex", "Benchmark": "S&P 500"}
    pmarks = [{"x": "2002-05-22", "label": "Drexler leaves"}]
    out["gif-price"] = {
        "type": "tabs",
        "title": "Share prices of Gap and Inditex against the S&P 500",
        "subtitle": "24 May 2001 = 100, each in its own currency",
        "note": [
            "All lines start on 24 May 2001, the first day Inditex traded on the Madrid stock exchange. Gap and the S&P 500 are in dollars, Inditex in euros. The prices are adjusted for share splits, not for dividends.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2001 to 2008", "x": list(short.index), "series": [
                {"name": names[c], "data": values(short[c], 2)} for c in ["GAP", "ITX.MC", "Benchmark"]
            ], "format": "number", "markers": pmarks},
            {"type": "line", "label": "2001 to 2025", "x": list(long_w.index), "series": [
                {"name": names[c], "data": values(long_w[c], 2)} for c in ["GAP", "ITX.MC", "Benchmark"]
            ], "format": "number", "markers": [{"x": snap(long_w.index, m["x"]), "label": m["label"]} for m in pmarks] + [{"x": snap(long_w.index, "2020-03-16"), "label": "Pandemic"}]},
        ],
    }
    for day in ["2001-05-24", "2002-05-22", "2002-05-23", "2007-12-31", "2008-12-31", "2014-12-31", "2019-12-31", "2020-03-20", "2025-12-31"]:
        facts[f"close {day} ({close.loc[:day].index[-1]})"] = close.loc[:day].iloc[-1].round(2).to_dict()
        facts[f"rebased {day}"] = rebased.loc[:day].iloc[-1].round(1).to_dict()
    gap_all = prices(["GAP"], key, "1995-01-01", "2025-12-31")
    facts["gap record"] = (gap_all["GAP"].idxmax(), round(gap_all["GAP"].max(), 2))
    facts["gap 2025-12-31 vs record %"] = round((gap_all["GAP"].iloc[-1] / gap_all["GAP"].max() - 1) * 100, 1)

    # 5. Then and Now: H&M and its unsold stock, reported 27 March 2018
    hm, hm_b = statements("HM-B.ST", key, "2010-01-01", "2026-06-30")
    hm_years = [str(y) for y in range(2010, 2026)]
    hm_frame = pd.DataFrame({
        "margin": hm.loc[hm_years, "Operating Income"] / hm.loc[hm_years, "Revenue"],
        "stock": hm_b.loc[hm_years, "Inventory"] / hm.loc[hm_years, "Revenue"],
    })
    hm_close = prices(["HM-B.ST"], key, "2018-03-26", "2025-12-31", benchmark="^OMX")
    hm_rebased = hm_close / hm_close.iloc[0] * 100
    hm_w = weekly(hm_rebased)
    out["gif-hm"] = {
        "type": "tabs",
        "title": "H&M: share price, unsold stock and operating margin",
        "subtitle": "Share price from 26 March 2018 = 100; fiscal years 2010 to 2025",
        "note": [
            "The share price is the B share in Swedish kronor against the OMX Stockholm All-Share index, both set to 100 at the close of 26 March 2018, the day before H&M reported its first quarter. Neither includes dividends. The chart shows the last close of each week.",
            "Stock is the value of unsold goods at the end of each fiscal year as a share of that year's revenue. H&M's fiscal year ends on 30 November.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {"type": "line", "label": "Share price", "x": list(hm_w.index), "series": [
                {"name": "H&M", "data": values(hm_w["HM-B.ST"], 2)},
                {"name": "OMX Stockholm", "data": values(hm_w["Benchmark"], 2)},
            ], "format": "number"},
            {"type": "bar", "label": "Stock and margin", "x": hm_years, "series": [
                {"name": "Unsold stock", "data": values(hm_frame["stock"])},
                {"name": "Operating margin", "data": values(hm_frame["margin"])},
            ], "format": "percent", "markers": [{"x": "2018", "label": "Unsold stock"}]},
        ],
    }
    facts["hm"] = hm_frame.round(4).to_dict()
    facts["hm inventory sek bn"] = (hm_b.loc[hm_years, "Inventory"] / 1e9).round(1).to_dict()
    for day in ["2018-03-26", "2018-03-27", "2020-03-18", "2022-12-30", "2025-12-30"]:
        facts[f"hm close {day} ({hm_close.loc[:day].index[-1]})"] = hm_close.loc[:day].iloc[-1].round(2).to_dict()
        facts[f"hm rebased {day}"] = hm_rebased.loc[:day].iloc[-1].round(1).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

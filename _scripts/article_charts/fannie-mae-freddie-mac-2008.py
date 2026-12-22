"""The charts of /articles/fannie-mae-freddie-mac-2008.

Writes assets/data/article-charts/fannie-mae-freddie-mac-2008.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/fannie-mae-freddie-mac-2008.py

Fannie Mae (FNMA) and Freddie Mac (FMCC) report in US dollars with a calendar fiscal year. Net
income is "Net Income before Deductions", the profit or loss before the dividends on the senior
preferred stock held by the US Treasury, which is the same measure for both companies in every
year. Money drawn from the Treasury is the cash flow statement's net issuance of preferred
stock, and money paid to it the preferred dividends paid; both are Fannie Mae's only, because
Freddie Mac's first draw (late 2008) is missing from the series. Prices of the two are daily closes
without dividends from Yahoo Finance (FinancialModelingPrep's start in February 2007); the shares traded on the New York Stock Exchange until 2010 and over the counter
after that. NatWest (NWG.L) is the Then and Now chart, against the FTSE 100.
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

SLUG = "fannie-mae-freddie-mac-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"
PRICES_FMP = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, source="FinancialModelingPrep", **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source=source, **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # yearly accounts, 1995 to 2025
    y = toolkit(["FNMA", "FMCC"], key, "1995-01-01", "2025-12-31")
    inc = y.get_income_statement()
    cf = y.get_cash_flow_statement()

    def line(frame, ticker, item):
        s = frame.loc[(ticker, item)].astype(float)
        s.index = s.index.astype(str)
        return s

    # 1. net income before the Treasury's dividends, billions of dollars
    ni = {t: line(inc, t, "Net Income before Deductions") / 1e9 for t in ["FNMA", "FMCC"]}
    short = [str(i) for i in range(2000, 2014)]
    long = [str(i) for i in range(2000, 2026)]
    markers = [{"x": "2008", "label": "Conservatorship"}]
    out["gse-net-income"] = {
        "type": "tabs",
        "title": "Net income of Fannie Mae and Freddie Mac",
        "subtitle": "Yearly, billions of US dollars, before dividends to the Treasury",
        "note": [
            "Net income before the dividends on the senior preferred stock that the US Treasury received from 2008, as FinancialModelingPrep reports it. Both companies have a calendar fiscal year. Fannie Mae's figure for 2004 is missing from the series; Fannie Mae restated its accounts for 2001 to 2004 after an investigation of its accounting.",
            "The large profits of 2013 come mostly from writing back deferred tax assets, tax credits that had been written off during the losses and counted again once the companies were profitable.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2000 to 2013", "x": short, "series": [
                {"name": "Fannie Mae", "data": values(ni["FNMA"].reindex(short), 2)},
                {"name": "Freddie Mac", "data": values(ni["FMCC"].reindex(short), 2)},
            ], "format": "number", "markers": markers},
            {"type": "bar", "label": "2000 to 2025", "x": long, "series": [
                {"name": "Fannie Mae", "data": values(ni["FNMA"].reindex(long), 2)},
                {"name": "Freddie Mac", "data": values(ni["FMCC"].reindex(long), 2)},
            ], "format": "number", "markers": markers},
        ],
    }
    facts["net income bn"] = {t: s.loc["1995":].round(2).to_dict() for t, s in ni.items()}
    facts["losses 2007-2011 bn"] = {t: round(float(s.loc["2007":"2011"].sum()), 1) for t, s in ni.items()}
    facts["profits 2000-2006 bn"] = {t: round(float(s.loc["2000":"2006"].sum()), 1) for t, s in ni.items()}

    # 2. Fannie Mae: money drawn from the Treasury and dividends paid to it, cumulative from 2008
    years = [str(i) for i in range(2008, 2026)]
    drawn = line(cf, "FNMA", "Net Preferred Stock Issued").reindex(years).fillna(0) / 1e9
    paid = -line(cf, "FNMA", "Preferred Dividends Paid").reindex(years).fillna(0) / 1e9
    paid.loc["2008"] = 0.0  # 2008 holds the dividends on the old preferred stock, before the Treasury came in
    out["gse-treasury"] = {
        "type": "line",
        "title": "Fannie Mae: money from the Treasury and dividends paid to it",
        "subtitle": "Cumulative from 2008, billions of US dollars, 2008 to 2025",
        "note": [
            "Money drawn is the net issuance of preferred stock in the cash flow statement: each draw on the Treasury's commitment added to its senior preferred stock. Dividends paid are the preferred dividends paid from 2009; the dividends of 2008 on the preferred stock held by private investors are left out.",
            "From 2013 to 2019 the dividend was the company's whole net worth above a small buffer. Since 2020 Fannie Mae has kept its profits, and they are added to the Treasury's claim instead of paid out, so the dividends line stays flat.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Money drawn", "data": values(drawn.cumsum(), 1)},
            {"name": "Dividends paid", "data": values(paid.cumsum(), 1)},
        ],
        "format": "number",
        "markers": [{"x": "2012", "label": "Net worth sweep"}, {"x": "2019", "label": "Sweep ends"}],
    }
    facts["fnma drawn by year"] = drawn.round(2).to_dict()
    facts["fnma paid by year"] = paid.round(2).to_dict()
    facts["fnma drawn cum"] = drawn.cumsum().round(1).to_dict()
    facts["fnma paid cum"] = paid.cumsum().round(1).to_dict()
    fm_drawn = line(cf, "FMCC", "Net Preferred Stock Issued").loc["2008":"2025"] / 1e9
    fm_paid = -line(cf, "FMCC", "Preferred Dividends Paid").loc["2009":"2025"] / 1e9
    facts["fmcc drawn 2008-2025 (first draw missing)"] = round(float(fm_drawn.sum()), 1)
    facts["fmcc paid 2009-2025"] = round(float(fm_paid.sum()), 1)

    # 3. share prices against the S&P 500, last close of 2006 = 100
    # Yahoo Finance: FinancialModelingPrep's daily prices of both start in February 2007
    p = toolkit(["FNMA", "FMCC"], key, "1990-01-01", "2025-12-31", source="YahooFinance", benchmark_ticker="^GSPC")
    full = p.get_historical_data()["Close"][["FNMA", "FMCC", "Benchmark"]].astype(float)
    full.index = full.index.astype(str)
    close = full.loc["2006-06-01":].dropna()
    base = close.loc[:"2006-12-31"].index[-1]
    rebased = close.loc[base:] / close.loc[base] * 100
    short_p = rebased.loc[:"2008-12-31"]
    w = weekly(rebased)
    for day in ["2008-09-05", "2008-09-08"]:
        if day not in w.index:
            w = pd.concat([w, rebased.loc[[day]]]).sort_index()

    def snap(frame, day):
        return next(d for d in frame.index if d >= day)

    out["gse-price"] = {
        "type": "tabs",
        "title": "Share prices of Fannie Mae and Freddie Mac against the S&P 500",
        "subtitle": "Last close of 2006 = 100",
        "note": [
            "All three lines are set to 100 on 29 December 2006, the last close of that year, and are prices without dividends. The shorter tab shows every daily close, the longer one the last close of each week plus 5 and 8 September 2008, on a logarithmic scale, so the same distance up or down is the same percentage change.",
            "Both shares left the New York Stock Exchange in July 2010 and have traded over the counter since then.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2007 to 2008", "x": list(short_p.index), "series": [
                {"name": "Fannie Mae", "data": values(short_p["FNMA"], 2)},
                {"name": "Freddie Mac", "data": values(short_p["FMCC"], 2)},
                {"name": "S&P 500", "data": values(short_p["Benchmark"], 1)},
            ], "format": "number", "markers": [{"x": "2008-07-30", "label": "Rescue law"}, {"x": "2008-09-08", "label": "Conservatorship"}]},
            {"type": "line", "label": "2007 to 2025", "x": list(w.index), "log": True, "series": [
                {"name": "Fannie Mae", "data": values(w["FNMA"], 2)},
                {"name": "Freddie Mac", "data": values(w["FMCC"], 2)},
                {"name": "S&P 500", "data": values(w["Benchmark"], 1)},
            ], "format": "number", "markers": [{"x": "2008-09-08", "label": "Conservatorship"}, {"x": snap(w, "2012-08-17"), "label": "Net worth sweep"}]},
        ],
    }
    days = [base, "2007-12-31", "2008-07-11", "2008-07-30", "2008-09-05", "2008-09-08", "2008-12-31", "2010-07-08", "2012-08-17", "2013-12-31", "2024-12-31", "2025-12-31"]
    facts["close"] = {d: close.loc[:d].iloc[-1].round(2).to_dict() for d in days}
    facts["rebased"] = {d: rebased.loc[:d].iloc[-1].round(1).to_dict() for d in days}
    facts["daily % 2008-09-08"] = (close.pct_change() * 100).loc["2008-09-08"].round(1).to_dict()
    facts["fnma low"] = [close["FNMA"].idxmin(), round(float(close["FNMA"].min()), 3)]
    lc = full.loc[:"2008-12-31"]
    facts["record"] = {t: [lc[t].idxmax(), round(float(lc[t].max()), 2)] for t in ["FNMA", "FMCC"]}

    # 4. Then and Now: NatWest against the FTSE 100, first government sale of 4 August 2015 = 100
    nw = toolkit(["NWG.L"], key, "2015-07-01", "2025-05-30", benchmark_ticker="^FTSE")
    nc = nw.get_historical_data()["Close"][["NWG.L", "Benchmark"]].astype(float).dropna()
    nc.index = nc.index.astype(str)
    nr = nc.loc["2015-08-04":] / nc.loc["2015-08-04"] * 100
    nwk = weekly(nr)
    if "2025-05-30" not in nwk.index:
        nwk = pd.concat([nwk, nr.loc[["2025-05-30"]]]).sort_index()
    out["gse-then-now"] = {
        "type": "line",
        "title": "Share price of NatWest against the FTSE 100",
        "subtitle": "Weekly, 4 August 2015 = 100, to 30 May 2025",
        "note": [
            "Both lines are set to 100 on 4 August 2015, the day the British government first sold shares in the bank, then called Royal Bank of Scotland, and show the last close of each week to 30 May 2025, when it sold its last shares. Both are prices without dividends, adjusted for NatWest's share consolidation of August 2022; the drop at the end of that month is the special dividend it paid then, not a loss to shareholders.",
        ],
        "source": PRICES_FMP,
        "x": list(nwk.index),
        "series": [
            {"name": "NatWest", "data": values(nwk["NWG.L"], 1)},
            {"name": "FTSE 100", "data": values(nwk["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": snap(nwk, "2020-03-23"), "label": "Pandemic"}],
    }
    nd = ["2015-08-04", "2016-06-27", "2020-09-21", "2024-12-31", "2025-05-30"]
    facts["nwg close"] = {d: nc.loc[:d].iloc[-1].round(1).to_dict() for d in nd}
    facts["nwg rebased"] = {d: nr.loc[:d].iloc[-1].round(1).to_dict() for d in nd}
    facts["nwg low"] = [nr["NWG.L"].idxmin(), round(float(nr["NWG.L"].min()), 1)]
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

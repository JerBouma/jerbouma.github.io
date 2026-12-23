"""The charts of /articles/morgan-stanley-wealth-management.

Writes assets/data/article-charts/morgan-stanley-wealth-management.json and nothing else. Prices,
statements, segments and ratios come through the Finance Toolkit and need a FinancialModelingPrep
key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/morgan-stanley-wealth-management.py

Morgan Stanley (MS) and its turn from trading to wealth management: the Smith Barney joint venture
with Citi (agreed 13 January 2009), James Gorman as chief executive from 1 January 2010, the
purchase of the rest of the venture (completed 28 June 2013), E*TRADE (agreed 20 February 2020)
and Eaton Vance (agreed 8 October 2020). Charts: the share price against Goldman Sachs and the
S&P 500, net revenues by segment, return on equity and price to book against Goldman Sachs. UBS
after its retreat from fixed income (30 October 2012) is the Then and Now.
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

SLUG = "morgan-stanley-wealth-management"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICE_SOURCE = "Daily prices via Yahoo Finance"
EVENTS = [
    {"x": "2013-06-28", "label": "Smith Barney bought out"},
    {"x": "2020-02-20", "label": "E*TRADE"},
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

    # 1. Share price against Goldman Sachs and the S&P 500, 31 December 2009 = 100
    close = closes(["MS", "GS"], key, "2009-12-01", "2025-12-31", "^GSPC")
    close = close.loc["2009-12-31":].rename(columns={"MS": "Morgan Stanley", "GS": "Goldman Sachs", "Benchmark": "S&P 500"})
    names = ["Morgan Stanley", "Goldman Sachs", "S&P 500"]
    daily = close.copy()
    daily.index = daily.index.strftime("%Y-%m-%d")
    rebased = daily / daily.loc["2009-12-31"] * 100
    facts["MS close $"] = {d: round(float(daily.loc[d, "Morgan Stanley"]), 2) for d in ["2009-12-31", "2012-06-04", "2013-06-28", "2019-12-31", "2020-02-19", "2020-12-31", "2025-12-31"]}
    facts["MS low"] = [daily["Morgan Stanley"].idxmin(), round(float(daily["Morgan Stanley"].min()), 2)]
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in ["2012-06-04", "2013-06-28", "2016-12-30", "2019-12-31", "2020-12-31", "2025-12-31"]}
    short = rebased.loc[:"2020-12-31"]
    monthly = close.groupby(close.index.to_period("M")).last()
    monthly.index = monthly.index.strftime("%Y-%m")
    mrebased = monthly / close.loc["2009-12-31"] * 100
    out["msw-price"] = {
        "type": "tabs",
        "title": "Share price of Morgan Stanley against Goldman Sachs and the S&P 500",
        "subtitle": "Closing prices, 31 December 2009 = 100",
        "note": [
            "All lines are set to 100 on 31 December 2009, the last trading day before James Gorman became chief executive, when Morgan Stanley closed at $29.60. The first tab shows daily closes to 31 December 2020, the second month-end closes to 31 December 2025. Dividends are left out.",
        ],
        "source": PRICE_SOURCE,
        "tabs": [
            {"type": "line", "label": "2010 to 2020", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in names
            ], "format": "number", "markers": EVENTS},
            {"type": "line", "label": "2010 to 2025", "x": list(mrebased.index), "series": [
                {"name": n, "data": values(mrebased[n], 1)} for n in names
            ], "format": "number", "markers": [{"x": e["x"][:7], "label": e["label"]} for e in EVENTS]},
        ],
    }

    # 2. Net revenues by segment, 2015 to 2025
    ms = Toolkit(["MS"], api_key=key, start_date="2004-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    seg = ms.get_revenue_product_segmentation().astype(float)
    seg.columns = [str(c) for c in seg.columns]
    years = [str(y) for y in range(2015, 2026)]
    seg = seg[years] / 1e9
    wm = seg.loc["Wealth Management Segment"]
    im = seg.loc["Investment Management Segment"]
    isg = seg.loc["Institutional Securities Segment"]
    total = wm + im + isg
    facts["segments bn"] = {"wealth": wm.round(2).to_dict(), "investment management": im.round(2).to_dict(), "institutional securities": isg.round(2).to_dict(), "sum": total.round(2).to_dict()}
    facts["wealth + IM share"] = ((wm + im) / total).round(3).to_dict()
    facts["wealth share"] = (wm / total).round(3).to_dict()
    wchg = wm.pct_change()
    ichg = isg.pct_change()
    facts["yoy wealth"] = wchg.round(3).to_dict()
    facts["yoy institutional"] = ichg.round(3).to_dict()
    chg_years = years[1:]
    out["msw-mix"] = {
        "type": "tabs",
        "title": "Net revenues of Morgan Stanley by business",
        "subtitle": "Change from the year before and billions of US dollars, 2015 to 2025",
        "note": [
            "Net revenues per segment as reported, before the small eliminations between segments. Institutional Securities is investment banking and trading; Wealth Management is the brokers, E*TRADE from October 2020 and the bank deposits of their clients; Investment Management runs funds, with Eaton Vance from March 2021.",
            "The segment figures in this data start in 2015. In 2022 the fees charged on client assets fell by 1%, while higher interest rates lifted net interest income and losses on investments held for employees' deferred pay cut transactional revenue.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Change from a year before", "x": chg_years, "series": [
                {"name": "Wealth Management", "data": values(wchg[chg_years], 4)},
                {"name": "Institutional Securities", "data": values(ichg[chg_years], 4)},
            ], "format": "percent"},
            {"type": "bar", "label": "Billions of US dollars", "x": years, "series": [
                {"name": "Wealth Management", "data": values(wm, 2)},
                {"name": "Investment Management", "data": values(im, 2)},
                {"name": "Institutional Securities", "data": values(isg, 2)},
            ], "format": "number", "stack": True, "markers": [{"x": "2020", "label": "E*TRADE"}]},
        ],
    }

    # 3. Return on equity and price to book against Goldman Sachs, 2005 to 2025
    both = Toolkit(["MS", "GS"], api_key=key, start_date="2004-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    roe = both.ratios.get_return_on_equity().astype(float)
    ptb = both.ratios.get_price_to_book_ratio().astype(float)
    roe.columns = [str(c) for c in roe.columns]
    ptb.columns = [str(c) for c in ptb.columns]
    ryears = [str(y) for y in range(2005, 2026)]
    facts["roe"] = roe[ryears].round(4).to_dict()
    facts["price to book"] = ptb[ryears].round(2).to_dict()
    facts["roe avg 2010-2016"] = roe[[str(y) for y in range(2010, 2017)]].mean(axis=1).round(4).to_dict()
    facts["roe avg 2017-2025"] = roe[[str(y) for y in range(2017, 2026)]].mean(axis=1).round(4).to_dict()
    lbl = {"MS": "Morgan Stanley", "GS": "Goldman Sachs"}
    out["msw-roe"] = {
        "type": "tabs",
        "title": "Return on equity and price to book of Morgan Stanley and Goldman Sachs",
        "subtitle": "Per year, 2005 to 2025",
        "note": [
            "Return on equity is net income for common shareholders divided by the average shareholders' equity at the start and the end of the year, preferred shares included, so it is a little lower than the return on common equity the banks report. Price to book is the share price at the end of the year divided by the book value per share.",
            "Morgan Stanley's fiscal year ended on 30 November up to 2008 and on 31 December from 2009.",
            "Below 1, the market values a bank at less than the equity in its own accounts.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Return on equity", "x": ryears, "series": [
                {"name": lbl[t], "data": values(roe.loc[t, ryears], 4)} for t in ["MS", "GS"]
            ], "format": "percent", "markers": [{"x": "2010", "label": "Gorman"}, {"x": "2013", "label": "Smith Barney bought out"}]},
            {"type": "line", "label": "Price to book", "x": ryears, "series": [
                {"name": lbl[t], "data": values(ptb.loc[t, ryears], 2)} for t in ["MS", "GS"]
            ], "format": "ratio", "markers": [{"x": "2010", "label": "Gorman"}, {"x": "2013", "label": "Smith Barney bought out"}]},
        ],
    }

    # 4. Then and Now: UBS after its retreat from fixed income, 26 October 2012 = 100
    uclose = closes(["UBSG.SW"], key, "2012-10-01", "2019-12-31", "^SSMI")
    uclose = uclose.dropna().loc["2012-10-26":].rename(columns={"UBSG.SW": "UBS", "Benchmark": "SMI"})
    udaily = uclose.copy()
    udaily.index = udaily.index.strftime("%Y-%m-%d")
    ureb = udaily / udaily.loc["2012-10-26"] * 100
    umoves = udaily.pct_change() * 100
    facts["UBS close CHF"] = {d: round(float(udaily.loc[d, "UBS"]), 2) for d in ["2012-10-26", "2012-10-30", "2015-07-20", udaily.index[-1]]}
    facts["UBS moves %"] = {d: umoves.loc[d].round(1).to_dict() for d in ["2012-10-29", "2012-10-30"]}
    facts["UBS rebased last"] = [udaily.index[-1], ureb.iloc[-1].round(1).to_dict()]
    facts["UBS max"] = [udaily["UBS"].idxmax(), round(float(udaily["UBS"].max()), 2)]
    ubs = Toolkit(["UBS", "MS"], api_key=key, start_date="2010-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    uroe = ubs.ratios.get_return_on_equity().astype(float)
    uroe.columns = [str(c) for c in uroe.columns]
    uyears = [str(y) for y in range(2012, 2020)]
    facts["UBS/MS roe"] = uroe[uyears].round(4).to_dict()
    mclose = closes(["MS"], key, "2012-10-01", "2019-12-31", "^GSPC").loc["2012-10-26":]
    facts["MS and S&P 500, 26 October 2012 = 100, end 2019"] = (mclose.iloc[-1] / mclose.iloc[0] * 100).round(1).to_dict()
    out["msw-then-now"] = {
        "type": "tabs",
        "title": "UBS after its retreat from fixed income",
        "subtitle": "Share price in Swiss francs, 26 October 2012 = 100, and return on equity per year, to 2019",
        "note": [
            "The share price tab sets both lines to 100 on 26 October 2012, the last trading day before the shares jumped, when UBS closed at CHF 12.23. UBS Group replaced UBS AG as the listed company in a one-for-one share exchange in late 2014; the series runs through it. Dividends are left out.",
            "Return on equity is net income for shareholders divided by the average shareholders' equity of the year. UBS reported in Swiss francs up to 2017 and in US dollars from 2018; a ratio is not affected by the currency.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Share price", "x": list(ureb.index), "series": [
                {"name": n, "data": values(ureb[n], 1)} for n in ["UBS", "SMI"]
            ], "format": "number"},
            {"type": "line", "label": "Return on equity", "x": uyears, "series": [
                {"name": lbl.get(t, t), "data": values(uroe.loc[t, uyears], 4)} for t in ["UBS", "MS"]
            ], "format": "percent"},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

"""The charts of /articles/kraft-heinz-write-down-2019.

Writes assets/data/article-charts/kraft-heinz-write-down-2019.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/kraft-heinz-write-down-2019.py

Kraft Heinz (KHC) trades from 6 July 2015; its benchmark is the S&P 500 (^GSPC). Its accounts
before 2015 are those of H.J. Heinz, the accounting acquirer, so the yearly charts start in 2015
(balance sheet) or 2016 (the first full year of the merged company). Warner Bros. Discovery (WBD)
and its goodwill write-down of August 2024 are the Then and Now, against the S&P 500.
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

SLUG = "kraft-heinz-write-down-2019"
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


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # yearly accounts
    y = toolkit(["KHC"], key, "2014-01-01", "2025-12-31")
    inc = y.get_income_statement()
    bal = y.get_balance_sheet_statement()
    cf = y.get_cash_flow_statement()

    # 1. revenue and operating margin, 2016 to 2025
    revenue = row(inc, "Revenue")
    operating = row(inc, "Operating Income")
    margin = operating / revenue
    years = [str(i) for i in range(2016, 2026)]
    marks = [{"x": "2018", "label": "Write-down"}]
    out["khw-sales"] = {
        "type": "tabs",
        "title": "Operating margin and revenue of Kraft Heinz",
        "subtitle": "Operating income as a share of revenue and revenue in billions of dollars, 2016 to 2025",
        "note": [
            "2016 is the first full year of the merged company; the accounts before the merger of July 2015 are those of Heinz alone. Revenue is in dollars, not adjusted for inflation.",
            "The operating margin is after write-downs, which are part of operating costs: the write-downs of 2018 and 2025 turn both years into operating losses.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "area": True, "label": "Operating margin", "x": years, "series": [{"name": "Operating margin", "data": values(margin[years], 4)}], "format": "percent", "markers": marks},
            {"type": "bar", "label": "Revenue", "x": years, "series": [{"name": "Revenue", "data": values(revenue[years] / 1e9, 2)}], "format": "number", "markers": marks},
        ],
    }
    facts["revenue bn"] = (revenue / 1e9).round(2).to_dict()
    facts["operating income bn"] = (operating / 1e9).round(2).to_dict()
    facts["operating margin %"] = (margin * 100).round(1).to_dict()
    facts["net income bn"] = (row(inc, "Net Income") / 1e9).round(2).to_dict()
    facts["dividends paid bn"] = (-row(cf, "Dividends Paid") / 1e9).round(2).to_dict()

    # 2. goodwill and brands on the balance sheet, 2015 to 2025
    goodwill = row(bal, "Goodwill") / 1e9
    intangibles = row(bal, "Intangible Assets") / 1e9
    assets = row(bal, "Total Assets") / 1e9
    share = (goodwill + intangibles) / assets
    by = [str(i) for i in range(2015, 2026)]
    short = [str(i) for i in range(2015, 2020)]
    out["khw-brands"] = {
        "type": "tabs",
        "title": "Goodwill and intangible assets of Kraft Heinz",
        "subtitle": "Billions of dollars at the end of each year",
        "note": [
            "Intangible assets are mostly brands such as Kraft, Oscar Mayer and Heinz, valued when the two companies merged. Goodwill is what was paid on top of the value of everything that could be identified.",
            "The write-down announced in February 2019 was $15.4 billion in the last quarter of 2018 and $15.9 billion over the whole year: about $7.3 billion of goodwill and $8.7 billion of brands and other intangible assets.",
        ],
        "source": SOURCE,
        "tabs": [
            {
                "type": "bar",
                "stack": True,
                "label": "2015 to 2019",
                "x": short,
                "series": [{"name": "Goodwill", "data": values(goodwill[short], 2)}, {"name": "Brands and other intangibles", "data": values(intangibles[short], 2)}],
                "format": "number",
                "markers": marks,
            },
            {
                "type": "bar",
                "stack": True,
                "label": "2015 to 2025",
                "x": by,
                "series": [{"name": "Goodwill", "data": values(goodwill[by], 2)}, {"name": "Brands and other intangibles", "data": values(intangibles[by], 2)}],
                "format": "number",
                "markers": marks + [{"x": "2025", "label": "Second write-down"}],
            },
        ],
    }
    facts["goodwill bn"] = goodwill.round(2).to_dict()
    facts["intangibles bn"] = intangibles.round(2).to_dict()
    facts["goodwill+intangibles bn"] = (goodwill + intangibles).round(2).to_dict()
    facts["total assets bn"] = assets.round(2).to_dict()
    facts["share of assets %"] = (share * 100).round(1).to_dict()
    facts["total debt bn"] = (row(bal, "Total Debt") / 1e9).round(2).to_dict()

    # prices of Kraft Heinz and the S&P 500
    c = toolkit(["KHC"], key, "2015-06-01", "2025-12-31", benchmark_ticker="^GSPC").get_historical_data()["Close"][["KHC", "Benchmark"]].astype(float)
    c.index = c.index.astype(str)
    c = c.dropna()
    names = [("KHC", "Kraft Heinz"), ("Benchmark", "S&P 500")]

    # 3. the day of the write-down, daily, 21 February 2019 = 100
    d = c.loc["2018-12-03":"2019-06-28"]
    d = d / d.loc["2019-02-21"] * 100
    out["khw-day"] = {
        "type": "line",
        "title": "Share price of Kraft Heinz against the S&P 500",
        "subtitle": "Daily close, 21 February 2019 = 100, December 2018 to June 2019",
        "note": [
            "Kraft Heinz announced its results, the write-down and the lower dividend on 21 February 2019 after the market had closed, so its shares reacted the next day. Prices are without dividends, as adjusted by the data provider.",
        ],
        "source": PRICES,
        "x": list(d.index),
        "series": [{"name": n, "data": values(d[k], 1)} for k, n in names],
        "format": "number",
        "markers": [{"x": "2019-02-22", "label": "Write-down"}],
    }
    r = c.pct_change() * 100
    for day in ["2019-02-22", "2019-02-25", "2019-02-26", "2019-02-27"]:
        facts[f"move {day}"] = r.loc[day].round(2).to_dict()
    for day in ["2018-12-03", "2019-02-21", "2019-02-22", "2019-03-29", "2019-06-28"]:
        facts[f"day chart {day}"] = d.loc[day].round(1).to_dict()
    facts["khc close 2019-02-21"] = float(c.loc["2019-02-21", "KHC"])
    facts["khc close 2019-02-22"] = float(c.loc["2019-02-22", "KHC"])

    # 4. the whole story, weekly, 6 July 2015 = 100
    long = c.loc["2015-07-06":]
    long = long / long.iloc[0] * 100
    s = weekly(long.loc[:"2019-12-31"])
    f = weekly(long)
    pm = [{"x": "2017-02-17", "label": "Unilever bid"}, {"x": "2019-02-22", "label": "Write-down"}]
    out["khw-price"] = {
        "type": "tabs",
        "title": "Share price of Kraft Heinz against the S&P 500",
        "subtitle": "Weekly close, 6 July 2015 = 100",
        "note": [
            "6 July 2015 is the first trading day of the merged company; Heinz was owned privately from 2013, so there is no price for it before. Prices are without dividends, as adjusted by the data provider.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2015 to 2019", "x": list(s.index), "series": [{"name": n, "data": values(s[k], 1)} for k, n in names], "format": "number", "markers": pm},
            {"type": "line", "label": "2015 to 2025", "x": list(f.index), "series": [{"name": n, "data": values(f[k], 1)} for k, n in names], "format": "number", "markers": pm + [{"x": "2025-09-02", "label": "Split announced"}]},
        ],
    }
    for day in ["2015-07-06", "2017-02-17", "2019-02-21", "2019-02-22", "2019-12-31", "2024-12-31", "2025-12-31"]:
        facts[f"long {day}"] = long.loc[day].round(1).to_dict()
    facts["khc high"] = [long["KHC"].idxmax(), round(float(long["KHC"].max()), 1), float(c["KHC"].max())]
    facts["khc first close"] = float(c.loc["2015-07-06", "KHC"])
    facts["khc close 2025-12-31"] = float(c["KHC"].iloc[-1])
    facts["last date"] = c.index[-1]

    # 5. Then and Now: Warner Bros. Discovery, weekly, 11 April 2022 = 100
    w = toolkit(["WBD"], key, "2022-04-01", "2024-12-31", benchmark_ticker="^GSPC")
    p = w.get_historical_data()["Close"][["WBD", "Benchmark"]].astype(float)
    p.index = p.index.astype(str)
    p = p.dropna()
    wn = p.loc["2022-04-11":"2024-12-31"]
    wn = wn / wn.iloc[0] * 100
    ww = weekly(wn)
    for extra in ["2024-08-07", "2024-08-08"]:
        if extra not in ww.index:
            ww = pd.concat([ww, wn.loc[[extra]]]).sort_index()
    out["khw-then-now"] = {
        "type": "line",
        "title": "Share price of Warner Bros. Discovery against the S&P 500",
        "subtitle": "Weekly close, 11 April 2022 = 100, April 2022 to December 2024",
        "note": [
            "11 April 2022 is the first trading day of Warner Bros. Discovery after the merger of WarnerMedia and Discovery. The days around the write-down are shown daily. Prices are without dividends, as adjusted by the data provider.",
        ],
        "source": PRICES,
        "x": list(ww.index),
        "series": [{"name": n, "data": values(ww[k], 1)} for k, n in [("WBD", "Warner Bros. Discovery"), ("Benchmark", "S&P 500")]],
        "format": "number",
        "markers": [{"x": "2024-08-08", "label": "Write-down"}],
    }
    rw = p.pct_change() * 100
    facts["wbd move 2024-08-08"] = rw.loc["2024-08-08"].round(2).to_dict()
    for day in ["2022-04-11", "2024-08-07", "2024-08-08", "2024-12-31"]:
        facts[f"wbd {day}"] = wn.loc[day].round(1).to_dict()
    facts["wbd first close"] = float(p.loc["2022-04-11", "WBD"])
    wb = w.get_balance_sheet_statement()
    facts["wbd goodwill bn"] = (row(wb, "Goodwill") / 1e9).round(2).to_dict()
    facts["wbd intangibles bn"] = (row(wb, "Intangible Assets") / 1e9).round(2).to_dict()
    facts["wbd total debt bn"] = (row(wb, "Total Debt") / 1e9).round(2).to_dict()

    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

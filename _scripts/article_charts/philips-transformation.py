"""The charts of /articles/philips-transformation.

Writes assets/data/article-charts/philips-transformation.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/philips-transformation.py

Philips (PHIA.AS, listed in Amsterdam) reports in euros and its financial year is the calendar
year; its share price is set against the AEX (^AEX). Johnson & Johnson (JNJ) and the separation
of Kenvue are the Then and Now, against the S&P 500 (^GSPC).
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

SLUG = "philips-transformation"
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

    y = toolkit(["PHIA.AS"], key, "2003-01-01", "2025-12-31")
    inc = y.get_income_statement()
    years = [str(i) for i in range(2005, 2026)]
    revenue = row(inc, "Revenue") / 1e9
    gross_margin = row(inc, "Gross Profit") / row(inc, "Revenue")
    operating_margin = row(inc, "Operating Income") / row(inc, "Revenue")
    steps = [{"x": "2011", "label": "Van Houten CEO"}, {"x": "2016", "label": "Lighting listed"}, {"x": "2021", "label": "Appliances sold"}]

    # 1. revenue, 2005 to 2025
    out["phx-revenue"] = {
        "type": "bar",
        "title": "Revenue of Philips",
        "subtitle": "Billions of euros, 2005 to 2025",
        "note": [
            "Revenue as FinancialModelingPrep reports it, from the accounts of each year. A business that was sold or about to be sold leaves the figures in the year Philips moved it to discontinued operations, so the steps down in 2011 (televisions), 2017 (lighting) and 2021 (domestic appliances) are reporting steps more than sales that were lost.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Revenue", "data": values(revenue[years], 2)}],
        "format": "number",
        "markers": steps,
    }
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["net income bn"] = (row(inc, "Net Income") / 1e9).round(2).to_dict()

    # 2. gross and operating margin, 2005 to 2025
    out["phx-margin"] = {
        "type": "line",
        "title": "Gross margin and operating margin of Philips",
        "subtitle": "Share of revenue, 2005 to 2025",
        "note": [
            "Gross margin is revenue minus the cost of making what was sold, as a share of revenue. Operating margin is what is left after the running costs as well, before interest and tax, with one-off costs such as restructuring, write-downs and the provisions for the 2021 recall included.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Gross margin", "data": values(gross_margin[years])},
            {"name": "Operating margin", "data": values(operating_margin[years])},
        ],
        "format": "percent",
        "markers": steps,
    }
    facts["gross margin %"] = (gross_margin * 100).round(1).to_dict()
    facts["operating margin %"] = (operating_margin * 100).round(1).to_dict()

    # 3. the share price against the AEX, weekly, 31 March 2011 = 100
    close = closes(key, "PHIA.AS", "^AEX", "2010-01-01", "2025-12-31")
    base = "2011-03-31"
    long = close.loc[base:]
    long = long / long.iloc[0] * 100
    short = long.loc[:"2021-12-31"]
    events = [("2014-09-23", "Split announced"), ("2016-05-27", "Lighting listed"), ("2021-06-14", "Recall")]

    def tab(frame, label):
        w = weekly(frame)
        return {"type": "line", "label": label, "x": list(w.index), "series": [
            {"name": "Philips", "data": values(w["PHIA.AS"], 1)},
            {"name": "AEX", "data": values(w["Benchmark"], 1)},
        ], "format": "number", "markers": [{"x": snap(w.index, d), "label": l} for d, l in events]}

    out["phx-price"] = {
        "type": "tabs",
        "title": "Share price of Philips against the AEX",
        "subtitle": "Weekly close, 31 March 2011 = 100, 2011 to 2021 and 2011 to 2025",
        "note": [
            "31 March 2011 is the last trading day before Frans van Houten became chief executive. Prices are without dividends and as adjusted by the data provider for changes in the number of shares, so they can differ from the prices quoted at the time.",
        ],
        "source": PRICES,
        "tabs": [tab(short, "2011 to 2021"), tab(long, "2011 to 2025")],
    }
    facts["record close"] = [close["PHIA.AS"].idxmax(), round(float(close["PHIA.AS"].max()), 2)]
    facts["rebased at record"] = long.loc[close["PHIA.AS"].idxmax()].round(1).to_dict()
    low11 = close.loc["2011-01-01":"2012-12-31", "PHIA.AS"].idxmin()
    facts["2011-12 low"] = [low11, round(float(close.loc[low11, "PHIA.AS"]), 2), long.loc[low11].round(1).to_dict()]
    low22 = close.loc["2021-06-01":"2023-12-31", "PHIA.AS"].idxmin()
    facts["2021-23 low"] = [low22, round(float(close.loc[low22, "PHIA.AS"]), 2), long.loc[low22].round(1).to_dict()]
    facts["record to 2021-23 low %"] = round(float(close.loc[low22, "PHIA.AS"] / close["PHIA.AS"].max() * 100 - 100), 1)
    for day in ["2011-03-31", "2014-09-22", "2016-05-26", "2019-12-31", "2021-04-23", "2021-06-11", "2021-06-14", "2021-12-31", "2022-12-30", "2025-12-31"]:
        d = snap(close.index, day)
        facts[f"close {d}"] = close.loc[d].round(2).to_dict()
        facts[f"rebased {d}"] = long.loc[d].round(1).to_dict()
    facts["market value end 2025 bn eur"] = round(float(close.iloc[-1]["PHIA.AS"] * row(inc, "Weighted Average Shares")["2025"] / 1e9), 1)
    facts["last date"] = close.index[-1]

    # 4. Then and Now: Johnson & Johnson after it said it would split off Kenvue, 11 November 2021 = 100
    p = closes(key, "JNJ", "^GSPC", "2021-01-01", "2025-12-31").loc["2021-11-11":]
    p_r = p / p.iloc[0] * 100
    p_w = weekly(p_r)
    out["phx-then-now"] = {
        "type": "line",
        "title": "Share price of Johnson & Johnson against the S&P 500",
        "subtitle": "Weekly close, 11 November 2021 = 100, 2021 to 2025",
        "note": [
            "11 November 2021 is the last trading day before Johnson & Johnson said it would separate its consumer health business. Kenvue was listed on 4 May 2023, and on 23 August 2023 Johnson & Johnson completed an exchange of most of its remaining Kenvue shares for its own. Prices are without dividends.",
        ],
        "source": PRICES,
        "x": list(p_w.index),
        "series": [{"name": n, "data": values(p_w[c], 1)} for c, n in [("JNJ", "Johnson & Johnson"), ("Benchmark", "S&P 500")]],
        "format": "number",
        "markers": [{"x": snap(p_w.index, "2023-05-04"), "label": "Kenvue listed"}, {"x": snap(p_w.index, "2023-08-23"), "label": "Exchange done"}],
    }
    for day in ["2021-11-11", "2023-05-04", "2023-08-23", "2023-12-29", "2024-12-31", "2025-12-31"]:
        d = snap(p.index, day)
        facts[f"jnj close {d}"] = p.loc[d].round(2).to_dict()
        facts[f"jnj rebased {d}"] = p_r.loc[d].round(1).to_dict()
    facts["jnj min"] = [p_r["JNJ"].idxmin(), round(float(p_r["JNJ"].min()), 1)]
    j = toolkit(["JNJ"], key, "2019-01-01", "2025-12-31").get_income_statement()
    facts["jnj revenue bn"] = (row(j, "Revenue") / 1e9).round(2).to_dict()
    facts["jnj operating margin %"] = (row(j, "Operating Income") / row(j, "Revenue") * 100).round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

"""The charts of /articles/bayer-monsanto-acquisition.

Writes assets/data/article-charts/bayer-monsanto-acquisition.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bayer-monsanto-acquisition.py

Bayer (BAYN.DE) reports in euros and its financial year is the calendar year; its benchmark is
the DAX (^GDAXI). Philips (PHIA.AS) and the Respironics recall are the Then and Now, against the
AEX (^AEX).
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

SLUG = "bayer-monsanto-acquisition"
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

    # 1. goodwill and other intangible assets, 2014 to 2025
    y = toolkit(["BAYN.DE"], key, "2013-01-01", "2025-12-31")
    bal = y.get_balance_sheet_statement()
    inc = y.get_income_statement()
    years = [str(i) for i in range(2014, 2026)]
    goodwill = row(bal, "Goodwill") / 1e9
    intangibles = row(bal, "Intangible Assets") / 1e9
    out["bym-goodwill"] = {
        "type": "bar",
        "stack": True,
        "title": "Goodwill and other intangible assets of Bayer",
        "subtitle": "Billions of euros at the end of each year, 2014 to 2025",
        "note": [
            "Goodwill is the part of a purchase price above the value of the assets that can be named one by one. The other intangible assets are mostly patents, brands, seed varieties and licences.",
            "Monsanto counts from 7 June 2018, the day the purchase was completed. The falls of 2020, 2023 and 2024 come mostly from write-downs of what the crop business was judged to be worth. Monsanto's assets are valued in dollars, so the exchange rate moves them too.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Goodwill", "data": values(goodwill[years], 2)},
            {"name": "Other intangible assets", "data": values(intangibles[years], 2)},
        ],
        "format": "number",
        "markers": [{"x": "2018", "label": "Monsanto"}],
    }
    facts["goodwill bn"] = goodwill.round(2).to_dict()
    facts["intangibles bn"] = intangibles.round(2).to_dict()
    facts["goodwill + intangibles bn"] = (goodwill + intangibles).round(2).to_dict()
    facts["total debt bn"] = (row(bal, "Total Debt") / 1e9).round(2).to_dict()
    facts["net debt bn"] = (row(bal, "Net Debt") / 1e9).round(2).to_dict()
    facts["total equity bn"] = (row(bal, "Total Equity") / 1e9).round(2).to_dict()
    facts["shares m"] = (row(inc, "Weighted Average Shares") / 1e6).round(1).to_dict()

    # 2. the share price around the first verdicts, daily, 6 June 2018 = 100, to 31 December 2019
    close = closes(key, "BAYN.DE", "^GDAXI", "2015-01-01", "2025-12-31")
    v = close.loc["2018-06-06":"2019-12-31"]
    v = v / v.iloc[0] * 100
    out["bym-verdicts"] = {
        "type": "line",
        "title": "Share price of Bayer against the DAX",
        "subtitle": "Daily close, 6 June 2018 = 100, June 2018 to December 2019",
        "note": [
            "6 June 2018 is the last day before Bayer owned Monsanto. The Johnson verdict came on Friday 10 August 2018 after the close in Frankfurt, so the shares fell on Monday 13 August.",
            "Prices are without dividends and as adjusted by the data provider for changes in the number of shares, so they can differ from those quoted at the time.",
        ],
        "source": PRICES,
        "x": list(v.index),
        "series": [{"name": n, "data": values(v[c], 1)} for c, n in [("BAYN.DE", "Bayer"), ("Benchmark", "DAX")]],
        "format": "number",
        "markers": [
            {"x": "2018-08-13", "label": "First verdict"},
            {"x": "2019-03-20", "label": "Second verdict"},
            {"x": "2019-04-26", "label": "Shareholder vote"},
        ],
    }
    r = close.pct_change() * 100
    facts["bayer worst days"] = r["BAYN.DE"].loc["2016-01-01":].nsmallest(8).round(2).to_dict()
    for day in ["2018-08-13", "2019-03-20", "2019-04-29", "2020-06-24", "2020-06-25", "2020-10-01", "2023-11-20", "2024-11-12"]:
        facts[f"move {day}"] = r.loc[day].round(2).to_dict()
    facts["verdicts end 2019"] = v.iloc[-1].round(1).to_dict()
    facts["verdicts min"] = [v["BAYN.DE"].idxmin(), round(float(v["BAYN.DE"].min()), 1)]
    facts["verdicts at min"] = v.loc[v["BAYN.DE"].idxmin()].round(1).to_dict()
    facts["dax 2018-08-10 to bayer low %"] = round(float(v["Benchmark"].loc[v["BAYN.DE"].idxmin()] / v["Benchmark"].loc["2018-08-10"] * 100 - 100), 1)
    facts["2018-08-10 to 2019 min"] = round(float(v["BAYN.DE"].loc["2018-08-13":].min() / v["BAYN.DE"].loc["2018-08-10"] * 100 - 100), 1)
    facts["record"] = [close["BAYN.DE"].idxmax(), round(float(close["BAYN.DE"].max()), 2)]

    # 3. net income, 2014 to 2025
    revenue = row(inc, "Revenue") / 1e9
    net = row(inc, "Net Income") / 1e9
    out["bym-profit"] = {
        "type": "bar",
        "title": "Net income of Bayer",
        "subtitle": "Billions of euros, 2014 to 2025",
        "note": [
            "Net income is the profit after all costs, interest and tax. 2017 is lifted by Covestro, the plastics business Bayer stopped consolidating that year, and 2020 the write-down of about €9.3 billion on the crop business and the provisions for the Roundup settlement.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Net income", "data": values(net[years], 2)}],
        "format": "number",
        "markers": [{"x": "2018", "label": "Monsanto"}, {"x": "2020", "label": "Settlement"}],
    }
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["net income bn"] = net.round(2).to_dict()
    facts["dividends paid bn"] = (row(y.get_cash_flow_statement(), "Dividends Paid") / 1e9).round(2).to_dict()

    # 4. the share price from the agreement to 2025, weekly, 13 September 2016 = 100
    base = snap(close.index, "2016-09-13")
    long = close.loc[base:]
    long = long / long.iloc[0] * 100
    long_w = weekly(long)
    out["bym-price"] = {
        "type": "line",
        "title": "Share price of Bayer against the DAX",
        "subtitle": "Weekly close, 13 September 2016 = 100, 2016 to 2025",
        "note": [
            "13 September 2016 is the last day before Bayer agreed to buy Monsanto. Prices are without dividends and as adjusted by the data provider for changes in the number of shares.",
        ],
        "source": PRICES,
        "x": list(long_w.index),
        "series": [{"name": n, "data": values(long_w[c], 1)} for c, n in [("BAYN.DE", "Bayer"), ("Benchmark", "DAX")]],
        "format": "number",
        "markers": [
            {"x": snap(long_w.index, "2018-06-07"), "label": "Monsanto bought"},
            {"x": snap(long_w.index, "2020-06-24"), "label": "Settlement"},
            {"x": snap(long_w.index, "2023-06-01"), "label": "New chief executive"},
        ],
    }
    for day in ["2015-04-10", "2016-09-13", "2018-06-06", "2018-08-10", "2018-08-13", "2019-12-30", "2020-06-24", "2020-12-30", "2023-05-31", "2024-12-19", "2024-12-30", "2025-12-30"]:
        d = snap(close.index, day)
        facts[f"close {d}"] = close.loc[d].round(2).to_dict()
        facts[f"rebased {d}"] = long.loc[d].round(1).to_dict() if d in long.index else None
    shares = row(inc, "Weighted Average Shares") / 1e6
    facts["market value end 2024 bn eur"] = round(float(close.loc["2024-12-30", "BAYN.DE"] * shares["2024"] / 1e3), 1)
    facts["market value end 2025 bn eur"] = round(float(close.loc["2025-12-30", "BAYN.DE"] * shares["2025"] / 1e3), 1)
    facts["market value end 2020 bn eur"] = round(float(close.loc["2020-12-30", "BAYN.DE"] * shares["2020"] / 1e3), 1)
    fx = toolkit(["EURUSD=X"], key, "2018-06-01", "2025-12-31").get_historical_data()["Close"]["EURUSD=X"].astype(float)
    fx.index = fx.index.astype(str)
    for day in ["2018-06-07", "2024-12-30", "2025-12-30"]:
        facts[f"eurusd {day}"] = round(float(fx.loc[snap(fx.index, day)]), 4)
    facts["price paid bn eur at 7 June 2018"] = round(63 / float(fx.loc[snap(fx.index, "2018-06-07")]), 1)

    # 5. Then and Now: Philips and the Respironics recall against the AEX, 23 April 2021 = 100, to 31 December 2024
    p = closes(key, "PHIA.AS", "^AEX", "2021-01-01", "2024-12-31").loc["2021-04-23":]
    p_r = p / p.iloc[0] * 100
    p_w = weekly(p_r)
    out["bym-then-now"] = {
        "type": "line",
        "title": "Share price of Philips against the AEX",
        "subtitle": "Weekly close, 23 April 2021 = 100, 2021 to 2024",
        "note": [
            "23 April 2021 is the last trading day before Philips first reported the problem with the foam in its sleep apnea devices, with its results of 26 April 2021. Prices are without dividends.",
        ],
        "source": PRICES,
        "x": list(p_w.index),
        "series": [{"name": n, "data": values(p_w[c], 1)} for c, n in [("PHIA.AS", "Philips"), ("Benchmark", "AEX")]],
        "format": "number",
        "markers": [
            {"x": snap(p_w.index, "2021-06-14"), "label": "Recall"},
            {"x": snap(p_w.index, "2024-04-29"), "label": "Settlement"},
        ],
    }
    pr = p.pct_change() * 100
    facts["philips 2024-04-29"] = pr.loc["2024-04-29"].round(2).to_dict()
    facts["philips min"] = [p_r["PHIA.AS"].idxmin(), round(float(p_r["PHIA.AS"].min()), 1)]
    facts["philips at min"] = p_r.loc[p_r["PHIA.AS"].idxmin()].round(1).to_dict()
    for day in ["2021-06-14", "2022-12-30", "2024-04-26", "2024-04-29", "2024-12-31"]:
        d = snap(p.index, day)
        facts[f"philips rebased {d}"] = p_r.loc[d].round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

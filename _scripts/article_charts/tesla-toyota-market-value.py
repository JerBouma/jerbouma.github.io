"""The charts of /articles/tesla-toyota-market-value.

Writes assets/data/article-charts/tesla-toyota-market-value.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/tesla-toyota-market-value.py

Tesla (TSLA) reports calendar years in dollars. Toyota is its American depositary share in New
York (TM); its financial year runs from April to March and is shown under the year in which it
starts, and its accounts are converted from yen to dollars by the Toolkit. Market value is the
daily close times the shares outstanding of the latest quarter. Rivian (RIVN) against Ford (F)
and General Motors (GM) is the Then and Now.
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

SLUG = "tesla-toyota-market-value"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings and daily prices via FinancialModelingPrep"
FILINGS = "Company filings via FinancialModelingPrep"
NAMES = {"TSLA": "Tesla", "TM": "Toyota", "RIVN": "Rivian", "F": "Ford", "GM": "General Motors"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last trading day of each week, dated on that day, to keep the long charts light."""
    dates = pd.to_datetime(frame.index)
    out = frame.groupby(dates.to_period("W-FRI")).tail(1)
    if frame.index[0] not in out.index:
        out = pd.concat([frame.iloc[[0]], out]).sort_index()
    return out


def snap(index, day):
    return next(d for d in index if d >= day)


def line(label, frame, tickers, markers):
    x = list(frame.index)
    return {
        "type": "line",
        "label": label,
        "x": x,
        "series": [{"name": NAMES[t], "data": values(frame[t], 1)} for t in tickers],
        "format": "number",
        "markers": [{"x": snap(x, d), "label": l} for d, l in markers if x[0] <= d <= x[-1]],
    }


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. market value of Tesla and Toyota, 2019 to 2020 and 2019 to 2025
    q = Toolkit(["TSLA", "TM"], api_key=key, start_date="2018-06-01", end_date="2025-12-31", quarterly=True, benchmark_ticker=None, progress_bar=False)
    value = q.ratios.get_market_cap(show_daily=True, diluted=False).astype(float) / 1e9
    value.index = value.index.astype(str)
    value = value.loc["2019-01-02":"2025-12-31"].dropna()
    ahead = value[value["TSLA"] > value["TM"]]
    facts["first day ahead"] = ahead.index[0]
    facts["ahead from"] = next(d for d in value.index if (value.loc[d:, "TSLA"] > value.loc[d:, "TM"]).all())
    for d in ["2019-01-02", "2019-06-03", "2019-12-31", "2020-06-10", "2020-06-30", "2020-07-01", "2020-12-31", "2021-11-04", "2022-12-30", "2024-12-31", "2025-12-31"]:
        facts[f"value {d}"] = value.loc[snap(value.index, d)].round(1).to_dict()
    facts["tesla max"] = (value["TSLA"].idxmax(), round(float(value["TSLA"].max()), 1))
    facts["tesla min"] = (value["TSLA"].idxmin(), round(float(value["TSLA"].min()), 1))
    facts["ratio 2020-12-31"] = round(float(value.loc["2020-12-31", "TSLA"] / value.loc["2020-12-31", "TM"]), 2)
    facts["ratio 2025-12-31"] = round(float(value.loc["2025-12-31", "TSLA"] / value.loc["2025-12-31", "TM"]), 2)
    events = [("2020-07-01", "Tesla ahead"), ("2020-12-21", "S&P 500")]
    short = weekly(value.loc[:"2020-12-31"])
    long = weekly(value)
    out["tvt-value"] = {
        "type": "tabs",
        "title": "Market value of Tesla and Toyota",
        "subtitle": "Billions of dollars, weekly, 2019 to 2020 and 2019 to 2025",
        "note": [
            "Market value is the closing price times the average shares outstanding in the latest quarterly accounts. For Toyota that is its depositary share in New York, in dollars, and the shares outstanding leave out the shares Toyota holds itself. Reports in July 2020 that counted those shares, at Tokyo prices, put Toyota's value at about $200 billion; on this measure it was about $175 billion.",
            "On this measure Tesla first closed above Toyota on 10 June 2020, fell back a day later, and stayed ahead from 29 June. The chart shows the last trading day of each week.",
        ],
        "source": SOURCE,
        "tabs": [
            line("2019 to 2020", short, ["TSLA", "TM"], events),
            line("2019 to 2025", long, ["TSLA", "TM"], events),
        ],
    }

    # 2. revenue of Tesla and Toyota, 2015 to 2025 (Toyota to the year from April 2024)
    y = Toolkit(["TSLA", "TM"], api_key=key, start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    inc = y.get_income_statement()
    years = [str(i) for i in range(2015, 2026)]

    def row(ticker, name):
        s = inc.loc[(ticker, name)].astype(float) / 1e9
        s.index = s.index.astype(str)
        return s.reindex(years)

    revenue = {t: row(t, "Revenue") for t in ["TSLA", "TM"]}
    net = {t: row(t, "Net Income") for t in ["TSLA", "TM"]}
    facts["revenue bn"] = {t: s.round(1).to_dict() for t, s in revenue.items()}
    facts["net income bn"] = {t: s.round(2).to_dict() for t, s in net.items()}
    facts["tesla tax 2023 bn"] = round(float(row("TSLA", "Income Tax Expense")["2023"]), 2)
    out["tvt-revenue"] = {
        "type": "bar",
        "title": "Revenue of Tesla and Toyota",
        "subtitle": "Billions of dollars, 2015 to 2025",
        "note": [
            "Toyota's financial year runs from April to March and is shown under the year in which it starts, so 2019 is April 2019 to March 2020; the year from April 2025 had not ended by December 2025, so Toyota's bars stop at 2024. Toyota's revenue is converted from yen to dollars, so part of every change is the exchange rate. Both include the companies' lending arms.",
        ],
        "source": FILINGS,
        "x": years,
        "series": [{"name": NAMES[t], "data": values(revenue[t], 1)} for t in ["TSLA", "TM"]],
        "format": "number",
        "markers": [{"x": "2020", "label": "Tesla ahead in value"}],
    }

    # 3. market value against revenue (price to sales), 2015 to 2025
    ps = y.ratios.get_price_to_sales_ratio().astype(float)
    ps.columns = ps.columns.astype(str)
    ps = ps.reindex(columns=years)
    facts["price to sales"] = ps.round(2).to_dict(orient="index")
    out["tvt-sales"] = {
        "type": "line",
        "title": "Market value against revenue of Tesla and Toyota",
        "subtitle": "Price-to-sales ratio, end of each financial year, 2015 to 2025",
        "note": [
            "The price-to-sales ratio is the share price divided by revenue per share, which is the same as market value divided by a year's revenue. Tesla's is taken at the end of each calendar year and Toyota's at the end of its financial year in March, with Toyota's year shown under the year in which it starts.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": NAMES[t], "data": values(ps.loc[t], 2)} for t in ["TSLA", "TM"]],
        "format": "multiple",
        "markers": [{"x": "2020", "label": "Tesla ahead in value"}],
    }

    # 4. net income of Tesla and Toyota, 2015 to 2025
    out["tvt-profit"] = {
        "type": "bar",
        "title": "Net income of Tesla and Toyota",
        "subtitle": "Billions of dollars, 2015 to 2025",
        "note": [
            "Net income attributable to shareholders, as reported. Tesla's 2023 profit includes a one-off tax gain of about $5.9 billion, when it booked tax losses of earlier years as an asset; without it the profit would have been close to $9 billion.",
            "Toyota's financial year runs from April to March and is shown under the year in which it starts; its figures are converted from yen to dollars and stop at the year from April 2024.",
        ],
        "source": FILINGS,
        "x": years,
        "series": [{"name": NAMES[t], "data": values(net[t], 2)} for t in ["TSLA", "TM"]],
        "format": "number",
    }

    # 5. Then and Now: Rivian against Ford and GM, 10 November 2021 to 31 December 2025
    r = Toolkit(["RIVN", "F", "GM"], api_key=key, start_date="2021-01-04", end_date="2025-12-31", quarterly=True, benchmark_ticker=None, progress_bar=False)
    rv = r.ratios.get_market_cap(show_daily=True, diluted=False).astype(float) / 1e9
    rv.index = rv.index.astype(str)
    # Rivian's 2021 share counts are averages over a year it spent mostly unlisted: until the
    # count of its first full quarter as a listed company (January to March 2022) applies, use that count
    shares = r.get_income_statement().loc[("RIVN", "Weighted Average Shares")].astype(float)
    shares.index = shares.index.astype(str)
    close = r.get_historical_data()["Close"]["RIVN"].astype(float)
    close.index = close.index.astype(str)
    early = close.loc["2021-11-10":"2022-03-30"] * shares.loc["2022Q1"] / 1e9
    rv.loc[early.index, "RIVN"] = early
    rv = rv.loc["2021-11-10":"2025-12-31"].dropna()
    for d in ["2021-11-10", "2021-11-16", "2021-12-31", "2022-01-03", "2022-03-30", "2022-03-31", "2022-05-11", "2022-12-30", "2025-12-31"]:
        facts[f"rivian {d}"] = rv.loc[snap(rv.index, d)].round(1).to_dict()
    facts["rivian peak"] = (rv["RIVN"].idxmax(), round(float(rv["RIVN"].max()), 1))
    facts["rivian close peak, end"] = (round(float(close.max()), 2), round(float(close.loc["2025-12-31"]), 2))
    facts["rivian shares 2022Q1 bn"] = round(float(shares.loc["2022Q1"] / 1e9), 3)
    rinc = r.get_income_statement()
    facts["rivian revenue bn"] = {str(k): v for k, v in (rinc.loc[("RIVN", "Revenue")].astype(float) / 1e9).round(2).items()}
    facts["rivian net income bn"] = {str(k): v for k, v in (rinc.loc[("RIVN", "Net Income")].astype(float) / 1e9).round(2).items()}
    w = rv
    x = list(w.index)
    out["tvt-then-now"] = {
        "type": "line",
        "title": "Market value of Rivian, Ford and General Motors",
        "subtitle": "Billions of dollars, daily, 10 November 2021 to 31 December 2025",
        "note": [
            "Market value is the closing price times the average shares outstanding in the latest quarterly accounts. Rivian's accounts for 2021 average its shares over a year in which it was mostly not yet listed, so until the end of March 2022 its value uses the average shares of its first full quarter as a listed company, January to March 2022.",
            "Rivian listed on 10 November 2021 at an offer price of $78 a share.",
        ],
        "source": SOURCE,
        "x": x,
        "series": [{"name": NAMES[t], "data": values(w[t], 1)} for t in ["RIVN", "F", "GM"]],
        "format": "number",
        "markers": [{"x": snap(x, "2021-11-16"), "label": "Rivian peak"}],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

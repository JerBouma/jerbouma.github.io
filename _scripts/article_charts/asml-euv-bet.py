"""The charts of /articles/asml-euv-bet.

Writes assets/data/article-charts/asml-euv-bet.json and nothing else. Prices and statements come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/asml-euv-bet.py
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

SLUG = "asml-euv-bet"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
COMMON = {"convert_currency": False, "enforce_source": "FinancialModelingPrep"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def history(tickers, benchmark, first, last, key) -> pd.DataFrame:
    """Daily closes of the tickers with the close of the index, in blocks of two years."""
    parts = []
    start = pd.Timestamp(first)
    while start <= pd.Timestamp(last):
        stop = min(start + pd.DateOffset(years=2) - pd.Timedelta(days=1), pd.Timestamp(last))
        toolkit = Toolkit(tickers, api_key=key, start_date=str(start.date()), end_date=str(stop.date()), benchmark_ticker=benchmark, **COMMON)
        close = toolkit.get_historical_data()["Close"]
        parts.append(close[tickers + ["Benchmark"]])
        start = stop + pd.Timedelta(days=1)
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()].dropna()
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts.iloc[1:-1] > 240).all(), f"{tickers}: missing days {counts.to_dict()}"
    return frame


def statements(ticker, key) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date="1995-01-01", end_date=END, **COMMON)
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    for name, frame in {"Gross Margin": toolkit.ratios.get_gross_margin(), "Operating Margin": toolkit.ratios.get_operating_margin()}.items():
        ratio = frame.loc[ticker].astype(float)
        ratio.index = ratio.index.astype(str)
        income[name] = ratio
    return income


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. research and development spending, billions of euros per calendar year
    income = statements("ASML.AS", key)
    money = pd.DataFrame(
        {
            "rd": income["Research and Development Expenses"] / 1e9,
            "revenue": income["Revenue"] / 1e9,
            "gross": income["Gross Margin"],
            "operating": income["Operating Margin"],
            "net": income["Net Income"] / 1e9,
        }
    )
    bets = [{"x": "2012", "label": "Customers invest"}, {"x": "2013", "label": "Cymer bought"}]
    out["asml-rd"] = {
        "type": "tabs",
        "title": "Research and development spending of ASML",
        "subtitle": "Billions of euros per year",
        "note": [
            "Research and development costs as booked in the income statement for each calendar year. Intel, TSMC and Samsung agreed in 2012 to pay €1.38 billion towards ASML's research over five years.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "2005 to 2023", money.loc["2005":"2023"], {"rd": "Research and development"}, "number", 2, markers=bets), "label": "2005 to 2023"},
            {**chart("bar", "2005 to 2025", money.loc["2005":"2025"], {"rd": "Research and development"}, "number", 2, markers=bets), "label": "2005 to 2025"},
        ],
    }
    facts["money"] = money.round(3).loc["2005":].to_dict(orient="index")
    facts["rd share"] = (money["rd"] / money["revenue"] * 100).round(1).loc["2005":].to_dict()
    facts["rd 2010-2017"] = round(float(money.loc["2010":"2017", "rd"].sum()), 2)

    # 2. ASML against the AEX in Amsterdam, 6 July 2012 = 100
    amsterdam = history(["ASML.AS"], "^AEX", "2010-01-01", END, key)
    base = "2012-07-06"
    names = {"ASML.AS": "ASML", "Benchmark": "AEX"}
    short = amsterdam.loc[:"2023-12-31"] / amsterdam.loc[base] * 100
    long = amsterdam / amsterdam.loc[base] * 100
    events = [
        {"x": "2012-07-09", "label": "Intel deal"},
        {"x": "2016-11-03", "label": "Zeiss stake"},
        {"x": "2019-10-07", "label": "TSMC EUV chips"},
    ]
    out["asml-price"] = {
        "type": "tabs",
        "title": "Share price of ASML",
        "subtitle": "Daily closing price in Amsterdam, 6 July 2012 = 100, log scale",
        "note": [
            "Prices leave out dividends and the €9.18 per share that ASML paid back to its shareholders in December 2012, when it combined every 100 shares into 77; the prices before that are adjusted for the share consolidation. The AEX is the price index of Amsterdam's largest companies, also without dividends.",
            "6 July 2012 is the last close before ASML announced the customer co-investment programme with Intel on 9 July 2012.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "January 2010 to December 2023", short, names, "number", 1, markers=events, log=True), "label": "2010 to 2023"},
            {**chart("line", "January 2010 to December 2025", long, names, "number", 1, markers=events, log=True), "label": "2010 to 2025"},
        ],
    }
    for day in ["2012-07-09", "2012-12-31", "2013-05-30", "2016-11-03", "2016-12-30", "2017-12-29", "2019-12-31", "2021-11-17", "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]:
        facts[f"price {day}"] = long.loc[:day].iloc[-1].round(1).to_dict()
    facts["max"] = [long["ASML.AS"].idxmax(), round(float(long["ASML.AS"].max()), 1)]
    facts["day 2012-07-09"] = (amsterdam.loc["2012-07-09"] / amsterdam.loc[base] - 1).round(4).to_dict()
    facts["close eur"] = amsterdam.loc[[base, "2023-12-29", "2025-12-31"], "ASML.AS"].to_dict()

    # 3. revenue, billions of euros per year
    machines = [{"x": "2017", "label": "First production EUV"}, {"x": "2019", "label": "Chips made with EUV"}]
    out["asml-revenue"] = {
        "type": "tabs",
        "title": "Revenue of ASML",
        "subtitle": "Billions of euros per year",
        "note": [
            "Total net sales, systems and service together; ASML reports in euros and its year ends in late December.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "2005 to 2023", money.loc["2005":"2023"], {"revenue": "Revenue"}, "number", 2, markers=machines), "label": "2005 to 2023"},
            {**chart("bar", "2005 to 2025", money.loc["2005":"2025"], {"revenue": "Revenue"}, "number", 2, markers=machines), "label": "2005 to 2025"},
        ],
    }

    # 4. gross and operating margin
    out["asml-margin"] = {
        **chart("line", "Gross and operating margin of ASML", money.loc["2005":"2025"], {"gross": "Gross margin", "operating": "Operating margin"}, "percent", 4),
        "subtitle": "Share of revenue per year, 2005 to 2025",
        "markers": [{"x": "2017", "label": "First production EUV"}],
        "note": [
            "Gross margin is revenue minus the cost of the machines and service sold, as a share of revenue; operating margin also takes off research and development and the selling and general costs. 2009 was the year chip makers stopped buying in the financial crisis, which is why both margins fell so far.",
        ],
        "source": "Company filings via FinancialModelingPrep",
    }

    # 5. Then and Now: Vertex against the S&P 500, 18 October 2019 = 100
    vertex = history(["VRTX"], "^GSPC", "2018-01-01", END, key)
    base_v = "2019-10-18"
    then = vertex / vertex.loc[base_v] * 100
    out["asml-then-now"] = {
        **chart("line", "Share price of Vertex Pharmaceuticals", then, {"VRTX": "Vertex", "Benchmark": "S&P 500"}, "number", 1),
        "subtitle": "Daily closing price in New York, 18 October 2019 = 100, January 2018 to December 2025",
        "markers": [{"x": "2019-10-21", "label": "Trikafta approved"}],
        "note": [
            "Prices leave out dividends; Vertex paid none in this period. The S&P 500 is the price index. 18 October 2019 is the last close before the US Food and Drug Administration approved Trikafta on Monday 21 October 2019.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }
    for day in ["2019-10-21", "2019-10-22", "2020-07-20", "2022-12-30", "2023-12-29", "2025-12-31"]:
        facts[f"vrtx {day}"] = then.loc[:day].iloc[-1].round(1).to_dict()
    vi = statements("VRTX", key)
    facts["vrtx revenue"] = (vi["Revenue"] / 1e9).round(2).loc["2014":].to_dict()
    facts["vrtx net"] = (vi["Net Income"] / 1e9).round(2).loc["2014":].to_dict()
    facts["vrtx margin"] = (vi["Operating Income"] / vi["Revenue"] * 100).round(1).loc["2014":].to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

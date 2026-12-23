"""The charts of /articles/blackberry-collapse.

Writes assets/data/article-charts/blackberry-collapse.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/blackberry-collapse.py

Daily prices come from Yahoo Finance through the Toolkit, yearly statements from
FinancialModelingPrep. BlackBerry's fiscal year runs from March to the end of February (or the
first days of March) of the next year. The Toolkit labels it by the year in which it starts; the
script adds one so that each year carries the company's own name for it: 2011 is the year to
26 February 2011 and 2026 the year to 28 February 2026.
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

SLUG = "blackberry-collapse"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
FISCAL = "BlackBerry's fiscal year runs from March to the end of February and is named after the year it ends in, as the company does: 2011 is the year to 26 February 2011, 2014 the year to 1 March 2014 and 2026 the year to 28 February 2026. The Toolkit and its MCP server label each year by the calendar year it mostly falls in (2010 for the year to February 2011), so the chart adds one."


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


def prices(ticker, key, start, end, benchmark) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    frame = pd.concat({"close": history["Close"][ticker], "bench": history["Close"]["Benchmark"]}, axis=1).astype(float)
    frame.index = frame.index.astype(str)
    return frame.loc[start:end].dropna()


def statements(ticker, key, start, end, shift=0) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    frame = pd.DataFrame({
        "revenue": income["Revenue"],
        "gross": income["Gross Profit"],
        "operating": income["Operating Income"],
        "net": income["Net Income"],
    })
    frame["gm"] = frame["gross"] / frame["revenue"]
    frame["om"] = frame["operating"] / frame["revenue"]
    frame.index = (frame.index + shift).astype(str)
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}
    bb = statements("BB", key, "2002-01-01", "2026-12-31", shift=1)

    # 1. revenue and net income, fiscal 2004 to 2017, and revenue to 2026
    money = bb[["revenue", "net"]] / 1e9
    short = money.loc["2004":"2017"]
    long = money.loc["2004":"2026"]
    iphone = {"x": "2008", "label": "iPhone"}
    bb10 = {"x": "2013", "label": "BlackBerry 10"}
    phones = {"x": "2017", "label": "Phones end"}
    out["bby-revenue"] = {
        "type": "tabs",
        "title": "Revenue and net income of BlackBerry",
        "subtitle": "Billions of dollars, fiscal years to February",
        "note": [
            FISCAL,
            "The company was called Research In Motion until 30 January 2013. The loss of fiscal 2014 includes a charge of about $0.9 billion on unsold phones, most of them the BlackBerry Z10, and the write-down of the value of its long-term assets.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Revenue, 2004 to 2017", short, {"revenue": "Revenue"}, "number", 2, markers=[iphone, bb10, phones]), "label": "Revenue"},
            {**chart("bar", "Net income, 2004 to 2017", short, {"net": "Net income"}, "number", 2, markers=[iphone, bb10, phones]), "label": "Net income"},
            {**chart("bar", "Revenue, 2004 to 2026", long, {"revenue": "Revenue"}, "number", 2, markers=[iphone, phones]), "label": "Revenue to 2026"},
        ],
    }
    facts["revenue bn"] = money["revenue"].round(3).to_dict()
    facts["net bn"] = money["net"].round(3).to_dict()

    # 2. gross margin, fiscal 2004 to 2026
    margins = bb[["gm"]].loc["2004":"2026"]
    out["bby-margin"] = {
        "type": "line",
        "title": "Gross margin of BlackBerry",
        "subtitle": "Share of revenue, fiscal years to February 2004 to 2026",
        "note": [
            "Gross margin is revenue minus the direct cost of the phones, services and software sold, as a share of revenue. " + FISCAL,
            "In fiscal 2014 the gross margin was just below zero because of the charge of about $0.9 billion on unsold phones.",
        ],
        "source": SOURCE,
        "x": list(margins.index),
        "series": [{"name": "Gross margin", "data": values(margins["gm"], 4)}],
        "format": "percent",
        "markers": [iphone, bb10, phones],
    }
    facts["gm"] = (bb["gm"].loc["2004":"2026"] * 100).round(1).to_dict()
    facts["om"] = (bb["om"].loc["2004":"2026"] * 100).round(1).to_dict()

    # 3. share price against the S&P 500 from 8 January 2007, the last close before the iPhone
    px = prices("BB", key, "2007-01-08", "2016-12-30", "^GSPC")
    rebased = px / px.iloc[0] * 100
    events = [
        {"x": "2008-06-19", "label": "Record"},
        {"x": "2012-01-23", "label": "CEOs step down"},
        {"x": "2013-11-04", "label": "Sale dropped"},
        {"x": "2016-09-28", "label": "Phones end"},
    ]
    out["bby-price"] = {
        "type": "line",
        "title": "Share price of BlackBerry against the S&P 500",
        "subtitle": "Daily close, 8 January 2007 = 100, to 30 December 2016, log scale",
        "note": [
            "Both lines start at the close of 8 January 2007, the day before Apple showed the iPhone. The scale is logarithmic, so an equal distance up or down is an equal percentage change.",
            "The shares were listed as RIMM on Nasdaq until February 2013 and as BBRY until October 2017; Yahoo Finance gives the whole history under BB. Prices are adjusted for the three-for-one split of August 2007. Neither line includes dividends; BlackBerry paid none.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "x": list(rebased.index),
        "series": [
            {"name": "BlackBerry", "data": values(rebased["close"], 2)},
            {"name": "S&P 500", "data": values(rebased["bench"], 2)},
        ],
        "format": "number",
        "log": True,
        "markers": events,
    }
    for day in ["2007-01-09", "2008-06-19", "2008-12-31", "2011-02-17", "2012-01-23", "2013-09-20", "2013-11-04", "2016-09-28", "2016-12-30"]:
        row = rebased.loc[:day].iloc[-1]
        facts[f"price {day} ({row.name})"] = {"BB": round(row["close"], 1), "S&P 500": round(row["bench"], 1), "BB raw": round(px.loc[row.name, "close"], 2)}
    facts["BB low to 2016"] = (rebased["close"].idxmin(), round(rebased["close"].min(), 1))
    facts["fall from record to end 2016"] = round((px["close"].iloc[-1] / px["close"].max() - 1) * 100, 1)
    full = prices("BB", key, "2007-01-08", "2025-12-31", "^GSPC")
    facts["BB close 2025-12-31"] = round(full["close"].iloc[-1], 2)
    facts["fall from record to end 2025"] = round((full["close"].iloc[-1] / full["close"].max() - 1) * 100, 1)

    # 4. Then and Now: Chegg after ChatGPT, share price against the S&P 500 and results
    ch = prices("CHGG", key, "2022-11-29", "2025-12-31", "^GSPC")
    ch_rebased = ch / ch.iloc[0] * 100
    chegg = statements("CHGG", key, "2018-01-01", "2025-12-31")
    ch_money = (chegg[["revenue", "operating"]] / 1e6).loc["2019":"2025"]
    out["bby-chegg"] = {
        "type": "tabs",
        "title": "Chegg after ChatGPT",
        "subtitle": "Share price, 29 November 2022 = 100, to 31 December 2025, and yearly results",
        "note": [
            "The price lines start at the close of 29 November 2022, the day before OpenAI made ChatGPT public. Neither line includes dividends; Chegg paid none.",
            "Revenue and operating income are in millions of dollars per calendar year. The operating loss of 2024 includes write-downs of goodwill and other assets.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {
                "type": "line",
                "title": "Chegg and the S&P 500, 2022 to 2025",
                "x": list(ch_rebased.index),
                "series": [
                    {"name": "Chegg", "data": values(ch_rebased["close"], 2)},
                    {"name": "S&P 500", "data": values(ch_rebased["bench"], 2)},
                ],
                "format": "number",
                "log": True,
                "markers": [{"x": "2023-05-02", "label": "Warning"}],
                "label": "Share price",
            },
            {**chart("bar", "Revenue, millions of dollars, 2019 to 2025", ch_money, {"revenue": "Revenue"}, "number", 1, markers=[{"x": "2022", "label": "ChatGPT"}]), "label": "Revenue"},
            {**chart("bar", "Operating income, millions of dollars, 2019 to 2025", ch_money, {"operating": "Operating income"}, "number", 1, markers=[{"x": "2022", "label": "ChatGPT"}]), "label": "Operating income"},
        ],
    }
    for day in ["2023-05-01", "2023-05-02", "2023-12-29", "2024-12-31", "2025-12-31"]:
        row = ch_rebased.loc[:day].iloc[-1]
        facts[f"chegg {day} ({row.name})"] = {"Chegg": round(row["close"], 1), "S&P 500": round(row["bench"], 1)}
    facts["chegg 2 May return"] = round((ch.loc["2023-05-02", "close"] / ch.loc["2023-05-01", "close"] - 1) * 100, 1)
    facts["chegg money m"] = ch_money.round(0).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

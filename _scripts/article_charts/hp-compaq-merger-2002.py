"""The charts of /articles/hp-compaq-merger-2002.

Writes assets/data/article-charts/hp-compaq-merger-2002.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/hp-compaq-merger-2002.py

Daily prices come from Yahoo Finance through the Toolkit, yearly statements from
FinancialModelingPrep. HP's fiscal year ends on 31 October; the Toolkit labels the year to
October 2002 as 2002. The years 2014 and 2015 are HP Inc. as restated after the split of
1 November 2015, the years to 2013 the whole of the old Hewlett-Packard.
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

SLUG = "hp-compaq-merger-2002"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
SOURCE = "Company filings via FinancialModelingPrep"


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


def prices(ticker, key, start, end, benchmark, column="Close") -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    frame = pd.concat({"close": history[column][ticker], "bench": history[column]["Benchmark"]}, axis=1).astype(float)
    frame.index = frame.index.astype(str)
    return frame.loc[start:end].dropna()


def statements(ticker, key, start, end=END) -> pd.DataFrame:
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
    frame.index = frame.index.astype(str)
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}
    hp = statements("HPQ", key, "1997-01-01")

    # 1. HP share price against the S&P 500 from 31 August 2001, the last close before the deal
    px = prices("HPQ", key, "2001-08-31", "2007-12-31", "^GSPC")
    rebased = px / px.iloc[0] * 100
    events = [
        {"x": "2001-09-04", "label": "Deal"},
        {"x": "2002-03-19", "label": "Vote"},
        {"x": "2005-02-09", "label": "Fiorina out"},
    ]
    out["hpc-price"] = {
        "type": "line",
        "title": "Share price of HP against the S&P 500",
        "subtitle": "Daily closing price, 31 August 2001 = 100, to 31 December 2007",
        "note": [
            "The lines start at the close of Friday 31 August 2001. The deal was announced after the market closed on Monday 3 September, Labor Day, so 4 September was the first day of trading on it. The New York exchanges were closed from 11 to 14 September 2001.",
            "HP's prices are adjusted for splits and for the spin-off of Hewlett Packard Enterprise in November 2015, so the lines show changes, not the prices traded at the time. Neither line includes dividends.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "x": list(rebased.index),
        "series": [
            {"name": "HP", "data": values(rebased["close"], 2)},
            {"name": "S&P 500", "data": values(rebased["bench"], 2)},
        ],
        "format": "number",
        "markers": events,
    }
    for day in ["2001-09-04", "2001-09-21", "2002-03-19", "2002-05-03", "2002-10-09", "2005-02-08", "2005-02-09", "2006-12-29", "2007-12-31"]:
        row = rebased.loc[:day].iloc[-1]
        facts[f"price {day} ({row.name})"] = {"HP": round(row["close"], 1), "S&P 500": round(row["bench"], 1)}
    facts["first day return"] = round((px["close"].iloc[1] / px["close"].iloc[0] - 1) * 100, 1)
    low = rebased["close"].idxmin()
    facts["HP low"] = (low, round(rebased["close"].min(), 1))

    # 2. revenue and net income, fiscal 1998 to 2007, and revenue to 2025
    money = hp[["revenue", "net"]] / 1e9
    short = money.loc["1998":"2007"]
    long = money.loc["1998":"2025"]
    merger = {"x": "2002", "label": "Compaq"}
    out["hpc-revenue"] = {
        "type": "tabs",
        "title": "Revenue and net income of HP",
        "subtitle": "Billions of dollars per fiscal year to 31 October, 1998 to 2025",
        "note": [
            "HP's fiscal year ends on 31 October. Compaq joined on 3 May 2002, so the year to October 2002 holds six months of it and the year to October 2003 is the first full year.",
            "In the third tab the years to 2013 are the whole of Hewlett-Packard. HP split in two on 1 November 2015, and the figures from 2014 are those of HP Inc., the PC and printer company, as restated after the split; the drop between 2013 and 2014 is the split, not a fall in sales.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Revenue, 1998 to 2007", short, {"revenue": "Revenue"}, "number", 2, markers=[merger]), "label": "Revenue"},
            {**chart("bar", "Net income, 1998 to 2007", short, {"net": "Net income"}, "number", 2, markers=[merger]), "label": "Net income"},
            {**chart("bar", "Revenue, 1998 to 2025", long, {"revenue": "Revenue"}, "number", 2, markers=[merger, {"x": "2014", "label": "HP Inc."}]), "label": "Revenue to 2025"},
        ],
    }
    facts["revenue bn"] = money["revenue"].round(2).to_dict()
    facts["net bn"] = money["net"].round(2).to_dict()

    # 3. operating and gross margin, fiscal 1998 to 2010
    margins = hp[["om", "gm"]].loc["1998":"2010"]
    out["hpc-margin"] = {
        "type": "tabs",
        "title": "Operating and gross margin of HP",
        "subtitle": "Share of revenue per fiscal year to 31 October, 1998 to 2010",
        "note": [
            "Operating margin is operating income, revenue minus the cost of sales and the running costs before interest and tax, as a share of revenue. In 2002 it includes the costs of the merger and of cutting jobs. Gross margin is revenue minus the direct cost of the goods and services sold, as a share of revenue.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("line", "Operating margin, 1998 to 2010", margins, {"om": "Operating margin"}, "percent", 4, markers=[merger, {"x": "2005", "label": "Hurd"}]), "label": "Operating margin"},
            {**chart("line", "Gross margin, 1998 to 2010", margins, {"gm": "Gross margin"}, "percent", 4, markers=[merger]), "label": "Gross margin"},
        ],
    }
    facts["om"] = (hp["om"].loc["1998":"2025"] * 100).round(1).to_dict()
    facts["gm"] = (hp["gm"].loc["1998":"2025"] * 100).round(1).to_dict()

    # 4. Then and Now: Bayer after Monsanto, share price against the DAX and net income
    bay = prices("BAYN.DE", key, "2016-09-13", "2020-12-30", "^GDAXI")
    bay_rebased = bay / bay.iloc[0] * 100
    bay_adj = prices("BAYN.DE", key, "2016-09-13", "2020-12-30", "^GDAXI", column="Adj Close")
    bayer = statements("BAYN.DE", key, "2014-01-01")
    bay_net = (bayer[["net"]] / 1e9).loc["2015":"2020"]
    bay_events = [
        {"x": "2016-09-14", "label": "Deal"},
        {"x": "2018-06-07", "label": "Completed"},
        {"x": "2019-04-26", "label": "Vote"},
    ]
    out["hpc-bayer"] = {
        "type": "tabs",
        "title": "Bayer after buying Monsanto",
        "subtitle": "Share price against the DAX, 13 September 2016 = 100, to 30 December 2020, and net income per year, 2015 to 2020",
        "note": [
            "The price lines start at the close of 13 September 2016, the day before Bayer and Monsanto announced their agreement. The DAX includes reinvested dividends and Bayer's line does not; with its dividends Bayer's line would have ended 2020 at about " + str(round(bay_adj["close"].iloc[-1] / bay_adj["close"].iloc[0] * 100)) + " instead of " + str(round(bay_rebased["close"].iloc[-1])) + ".",
            "Net income is in billions of euros. The loss of 2020 includes the provisions for the settlement of the Roundup claims.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {
                "type": "line",
                "title": "Bayer and the DAX, 2016 to 2020",
                "x": list(bay_rebased.index),
                "series": [
                    {"name": "Bayer", "data": values(bay_rebased["close"], 2)},
                    {"name": "DAX", "data": values(bay_rebased["bench"], 2)},
                ],
                "format": "number",
                "markers": bay_events,
                "label": "Share price",
            },
            {**chart("bar", "Net income, billions of euros, 2015 to 2020", bay_net, {"net": "Net income"}, "number", 2, markers=[{"x": "2018", "label": "Monsanto"}]), "label": "Net income"},
        ],
    }
    for day in ["2016-09-14", "2017-12-29", "2018-06-07", "2018-08-13", "2019-04-26", "2020-12-30"]:
        row = bay_rebased.loc[:day].iloc[-1]
        facts[f"bayer {day} ({row.name})"] = {"Bayer": round(row["close"], 1), "DAX": round(row["bench"], 1)}
    facts["bayer with dividends end"] = round(bay_adj["close"].iloc[-1] / bay_adj["close"].iloc[0] * 100, 1)
    facts["bayer net bn"] = bayer["net"].loc["2015":"2020"].div(1e9).round(2).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

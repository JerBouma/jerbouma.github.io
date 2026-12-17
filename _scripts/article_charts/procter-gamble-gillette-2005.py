"""The charts of /articles/procter-gamble-gillette-2005.

Writes assets/data/article-charts/procter-gamble-gillette-2005.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/procter-gamble-gillette-2005.py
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

SLUG = "procter-gamble-gillette-2005"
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


def history(ticker, benchmark, first, last, key) -> pd.DataFrame:
    """Daily close of one ticker with the close of the index, in blocks of two years."""
    parts = []
    start = pd.Timestamp(first)
    while start <= pd.Timestamp(last):
        stop = min(start + pd.DateOffset(years=2) - pd.Timedelta(days=1), pd.Timestamp(last))
        toolkit = Toolkit([ticker], api_key=key, start_date=str(start.date()), end_date=str(stop.date()), benchmark_ticker=benchmark, **COMMON)
        data = toolkit.get_historical_data()
        parts.append(pd.DataFrame({"close": data["Close"][ticker], "index": data["Close"]["Benchmark"]}))
        start = stop + pd.Timedelta(days=1)
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()].dropna()
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts.iloc[1:-1] > 240).all(), f"{ticker}: missing days {counts.to_dict()}"
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. the share price around the deal, and to the end of 2025
    pg = history("PG", "^GSPC", "2004-01-01", END, key)
    base = "2005-01-27"
    short = pg.loc["2004-07-01":"2007-12-31"]
    short = short / short.loc[base] * 100
    long = pg.loc["2004-07-01":END]
    long = long / long.loc[base] * 100
    deal = [{"x": "2005-01-28", "label": "Deal announced"}, {"x": "2005-10-03", "label": "Gillette joins"}]
    out["pgg-price"] = {
        "type": "tabs",
        "title": "Share price of Procter & Gamble",
        "subtitle": "Daily closing price, 27 January 2005 = 100",
        "note": [
            "Prices leave out dividends and are adjusted for share splits. The S&P 500 is the price index, also without dividends. 27 January 2005 is the last close before the deal was announced.",
            "Gillette's own shares stopped trading when the deal closed, so only the buyer's shares can be followed.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "July 2004 to December 2007", short, {"close": "Procter & Gamble", "index": "S&P 500"}, "number", 1, markers=deal), "label": "2004 to 2007"},
            {**chart("line", "July 2004 to December 2025", long, {"close": "Procter & Gamble", "index": "S&P 500"}, "number", 1, markers=[{"x": "2005-10-03", "label": "Gillette joins"}, {"x": "2019-07-30", "label": "Gillette write-down"}]), "label": "2004 to 2025"},
        ],
    }
    for day in ["2005-01-27", "2005-01-28", "2005-09-30", "2005-10-03", "2006-12-29", "2007-12-31", "2009-03-09", "2015-12-31", "2019-07-29", "2019-07-30", "2025-12-31"]:
        facts[f"price {day}"] = long.loc[:day].iloc[-1].round(1).to_dict()
    facts["close 2005-01-27"] = round(float(pg.loc["2005-01-27", "close"]), 2)
    facts["close 2025-12-31"] = round(float(pg.loc[:END, "close"].iloc[-1]), 2)
    facts["day of announcement"] = round(float(pg.loc["2005-01-28", "close"] / pg.loc["2005-01-27", "close"] - 1), 4)

    # 2. revenue, fiscal 1995 to 2025
    toolkit = Toolkit(["PG"], api_key=key, start_date="1990-01-01", end_date=END, **COMMON)
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    balance.index = balance.index.astype(str)
    revenue = pd.DataFrame({"revenue": income["Revenue"] / 1e9})
    gillette = [{"x": "2006", "label": "Gillette"}]
    out["pgg-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Procter & Gamble",
        "subtitle": "Billions of dollars per fiscal year to 30 June",
        "note": [
            "P&G's fiscal year ends on 30 June. Gillette was part of the company from 1 October 2005, so fiscal 2006 holds nine months of it and fiscal 2007 is the first full year.",
            "Revenue fell between fiscal 2014 and 2017 mostly because P&G sold or spun off brands, among them its pet food, Duracell batteries and a large group of beauty brands, and because the dollar rose against other currencies.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Fiscal 1995 to 2010", revenue.loc["1995":"2010"], {"revenue": "Revenue"}, "billions", 2, markers=gillette), "label": "1995 to 2010"},
            {**chart("bar", "Fiscal 1995 to 2025", revenue.loc["1995":"2025"], {"revenue": "Revenue"}, "billions", 2, markers=gillette), "label": "1995 to 2025"},
        ],
    }
    facts["revenue"] = revenue["revenue"].round(2).loc[["2000", "2004", "2005", "2006", "2007", "2008", "2009", "2012", "2017", "2025"]].to_dict()
    facts["shares diluted (bn)"] = (income["Weighted Average Shares Diluted"] / 1e9).round(3).loc[["2005", "2006", "2007", "2008", "2010", "2025"]].to_dict()

    # 3. goodwill and other intangible assets against total assets, fiscal 1998 to 2025
    table = pd.DataFrame({
        "intangible": balance["Goodwill and Intangible Assets"] / 1e9,
        "assets": balance["Total Assets"] / 1e9,
    }).loc["1998":"2025"]
    out["pgg-goodwill"] = {
        **chart("line", "Goodwill and intangible assets of Procter & Gamble", table, {"intangible": "Goodwill and other intangibles", "assets": "Total assets"}, "billions", 2),
        "subtitle": "Billions of dollars at 30 June, fiscal 1998 to 2025",
        "markers": [{"x": "2006", "label": "Gillette"}, {"x": "2016", "label": "Duracell sold"}, {"x": "2019", "label": "Write-down"}],
        "note": [
            "Goodwill is the part of a purchase price that is not matched by assets on the bought company's balance sheet; the other intangibles here are mostly brands. The data shows goodwill and other intangibles as one figure before fiscal 2006 and separately from then on, so they are added up throughout.",
            "In fiscal 2019 P&G wrote down the goodwill and brand value of Gillette's shaving business by about $8 billion after tax, which is why net income fell to $3.6 billion that year.",
        ],
        "source": "Company filings via FinancialModelingPrep",
    }
    facts["intangibles"] = table.round(2).loc[["2004", "2005", "2006", "2007", "2014", "2015", "2016", "2018", "2019", "2025"]].to_dict(orient="index")
    facts["goodwill only"] = (balance["Goodwill"] / 1e9).round(2).loc[["2006", "2018", "2019", "2025"]].to_dict()
    facts["equity"] = (balance["Total Equity"] / 1e9).round(2).loc[["2005", "2006"]].to_dict()
    facts["net income"] = (income["Net Income"] / 1e9).round(2).loc[["2005", "2006", "2007", "2008", "2018", "2019", "2025"]].to_dict()

    # 4. gross and operating margin, fiscal 1995 to 2025
    margins = pd.DataFrame({
        "gross": income["Gross Profit"] / income["Revenue"],
        "operating": income["Operating Income"] / income["Revenue"],
    }).loc["1995":"2025"]
    out["pgg-margins"] = {
        **chart("line", "Margins of Procter & Gamble", margins, {"gross": "Gross margin", "operating": "Operating margin"}, "percent", 4),
        "subtitle": "Gross profit and operating income as a share of revenue, fiscal 1995 to 2025",
        "markers": [{"x": "2006", "label": "Gillette"}, {"x": "2019", "label": "Write-down"}],
        "note": [
            "Operating income is after the write-downs of goodwill and brands, which lower the margin in fiscal 2012 (appliances and salon hair care), fiscal 2015 (Duracell and other brands) and fiscal 2019 (Gillette's shaving business).",
        ],
        "source": "Company filings via FinancialModelingPrep",
    }
    facts["margins"] = margins.round(3).loc[["1999", "2001", "2004", "2005", "2006", "2007", "2008", "2009", "2012", "2018", "2019", "2025"]].to_dict(orient="index")

    # 5. Then and Now: Kraft Heinz, from its first trading day to the end of 2019
    khc = history("KHC", "^GSPC", "2015-07-06", "2019-12-31", key)
    then = khc / khc.iloc[0] * 100
    out["pgg-then-now"] = {
        **chart("line", "Share price of Kraft Heinz", then, {"close": "Kraft Heinz", "index": "S&P 500"}, "number", 1),
        "subtitle": "Daily closing price, 6 July 2015 = 100, to 31 December 2019",
        "markers": [{"x": "2019-02-22", "label": "Write-down"}],
        "note": [
            "Prices leave out dividends and are adjusted for share splits. 6 July 2015 is the first day the shares of the merged company traded.",
            "On 21 February 2019, after the close, Kraft Heinz wrote down the value of its Kraft and Oscar Mayer brands and goodwill by $15.4 billion, cut its dividend and said it had received a subpoena from the SEC. The shares closed 27% lower the next day.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }
    facts["khc peak"] = [then["close"].idxmax(), round(float(then["close"].max()), 1)]
    facts["khc fall 2019-02-22"] = round(float(khc.loc["2019-02-22", "close"] / khc.loc["2019-02-21", "close"] - 1), 3)
    facts["khc 2019-12-31"] = then.iloc[-1].round(1).to_dict()
    toolkit = Toolkit(["KHC"], api_key=key, start_date="2014-01-01", end_date="2019-12-31", **COMMON)
    kbal = toolkit.get_balance_sheet_statement().T.astype(float)
    kinc = toolkit.get_income_statement().T.astype(float)
    kbal.index = kbal.index.astype(str)
    kinc.index = kinc.index.astype(str)
    facts["khc intangibles"] = (kbal["Goodwill and Intangible Assets"] / 1e9).round(1).to_dict()
    facts["khc assets"] = (kbal["Total Assets"] / 1e9).round(1).to_dict()
    facts["khc net income"] = (kinc["Net Income"] / 1e9).round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")))
    print(json.dumps(facts, indent=1))

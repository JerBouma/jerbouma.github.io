"""The charts of /articles/aig-2008-bailout.

Writes assets/data/article-charts/aig-2008-bailout.json and nothing else. Prices and statements come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/aig-2008-bailout.py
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

SLUG = "aig-2008-bailout"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def statement(frame) -> pd.DataFrame:
    frame = frame.T.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def month_ends(frame) -> pd.DataFrame:
    """The last close of each month."""
    return frame.groupby(frame.index.str[:7]).last()


def closes(tickers, benchmark, blocks, common) -> pd.DataFrame:
    """Daily closes of the tickers and the index, fetched in blocks of years."""
    parts = []
    for first, last in blocks:
        toolkit = Toolkit(tickers, start_date=first, end_date=last, benchmark_ticker=benchmark, **common)
        parts.append(toolkit.get_historical_data()["Close"].astype(float).rename(columns={"Benchmark": "INDEX"}))
    frame = pd.concat(parts)
    frame.index = frame.index.astype(str)
    return frame[[*tickers, "INDEX"]].dropna()


def charts() -> tuple[dict, dict]:
    out = {}
    common = {"api_key": os.environ["FINANCIAL_MODELING_PREP_KEY"], "convert_currency": False, "enforce_source": "FinancialModelingPrep"}

    blocks = [("2006-01-01", "2012-12-31"), ("2013-01-01", "2019-12-31"), ("2020-01-01", END)]
    prices = closes(["AIG"], "^GSPC", blocks, common)
    months = month_ends(prices)
    rebased = months.loc["2006-12":] / months.loc["2006-12"] * 100
    names = {"AIG": "AIG", "INDEX": "S&P 500"}
    adjusted = "Prices leave out dividends and are adjusted for the swap of twenty old shares for one new share in the summer of 2009, and for the warrants that shareholders received in January 2011."

    # 1. the share price around the crisis and over the longer run
    out["aig-price"] = {
        "type": "tabs",
        "title": "Share price of AIG",
        "subtitle": "Last close of each month, December 2006 = 100, to December 2010 and to December 2025",
        "note": [
            adjusted,
            "Without the adjustment for the warrants, the share price at the end of 2025 was 6.0 on this scale and not 6.7.",
        ],
        "source": "Daily prices via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("2006 to 2010", chart("line", "Share price and index", rebased.loc[:"2010-12"], names, "number", 1)),
            tab("2006 to 2025", chart("line", "Share price and index", rebased, names, "number", 1)),
        ],
    }

    # 2. the weeks of the rescue
    weeks = prices.loc["2008-08-29":"2008-10-31"]
    weeks = weeks / weeks.iloc[0] * 100
    out["aig-weeks"] = {
        **chart("line", "AIG's share price in the weeks of the rescue", weeks, names, "number", 1),
        "subtitle": "Daily closing price, 29 August 2008 = 100, to 31 October 2008",
        "note": [
            "On Friday 12 September the shares closed at $12.14 in the dollars of the time, on Monday 15 September at $4.76, according to the Financial Crisis Inquiry Commission. The loan of the Federal Reserve was announced in the evening of Tuesday 16 September.",
            adjusted,
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }

    # 3. net income
    toolkit = Toolkit(["AIG"], start_date="1990-01-01", end_date=END, **common)
    income = statement(toolkit.get_income_statement())
    balance = statement(toolkit.get_balance_sheet_statement())
    result = income[["Net Income before Deductions"]] / 1e9
    line = {"Net Income before Deductions": "Net income"}
    out["aig-result"] = {
        "type": "tabs",
        "title": "AIG's net income",
        "subtitle": "Billions of dollars per year, 1990 to 2010 and 1990 to 2025",
        "note": [
            "Net income for all shareholders, before dividends on preferred stock. The Finance Toolkit calls it net income before deductions.",
            "The large profit of 2011 is mostly a tax item: AIG decided that it would be able to use tax credits from its earlier losses after all and booked their value in one go.",
            "The loss of 2024 comes from taking the life insurer Corebridge out of the accounts.",
        ],
        "source": "Company filings via FinancialModelingPrep, data to 2025",
        "tabs": [
            tab("1990 to 2010", chart("bar", "Net income", result.loc["1990":"2010"], line, "number", 1)),
            tab("1990 to 2025", chart("bar", "Net income", result.loc["1990":"2025"], line, "number", 1)),
        ],
    }

    # 4. the size of the company
    assets = balance[["Total Liabilities and Equity"]].loc["2000":"2025"] / 1e9
    out["aig-assets"] = {
        "type": "tabs",
        "title": "AIG's total assets",
        "subtitle": "Billions of dollars at the end of each year, 2000 to 2012 and 2000 to 2025",
        "note": [
            "Total assets are everything the company owns, mostly the bonds and other investments that an insurer holds to pay future claims. A life insurer needs far more of them than an insurer of cars or buildings.",
            "I used total liabilities and equity, which is the same amount by definition, because the total assets of 2010 are incomplete in the data.",
            "The step down in 2024 is the life insurer Corebridge, which left the accounts in June of that year.",
        ],
        "source": "Company filings via FinancialModelingPrep, data to 2025",
        "tabs": [
            tab("2000 to 2012", chart("bar", "Total assets", assets.loc["2000":"2012"], {"Total Liabilities and Equity": "Total assets"}, "number", 0)),
            tab("2000 to 2025", chart("bar", "Total assets", assets, {"Total Liabilities and Equity": "Total assets"}, "number", 0)),
        ],
    }

    # 5. AIA after it was sold
    asia = closes(["1299.HK"], "^HSI", [("2010-10-29", "2015-12-31"), ("2016-01-01", "2020-12-31"), ("2021-01-01", END)], common)
    pair = pd.DataFrame({"AIA": month_ends(asia)["1299.HK"], "AIG": months["AIG"]}).loc["2010-10":]
    sold = pair / pair.iloc[0] * 100
    out["aig-aia"] = {
        **chart("line", "Share prices of AIA and AIG", sold, {"AIA": "AIA", "AIG": "AIG"}, "number", 1),
        "subtitle": "Last close of each month, October 2010 = 100, to December 2025",
        "note": [
            "AIA is measured in Hong Kong dollars, which are tied to the US dollar within a narrow band. It started trading on 29 October 2010.",
            "Prices leave out dividends. Those of AIG are adjusted for the warrants of January 2011.",
        ],
        "source": "Daily prices via FinancialModelingPrep, data to 31 December 2025",
    }

    # 6. then and now: Uniper
    gas = closes(["UN01.DE"], "^GDAXI", [("2021-12-01", "2022-12-30")], common).loc["2021-12-30":]
    gas = gas / gas.iloc[0] * 100
    out["aig-then-now"] = {
        **chart("line", "Uniper's share price in 2022", gas, {"UN01.DE": "Uniper", "INDEX": "DAX"}, "number", 1),
        "subtitle": "Daily closing price in Frankfurt, 30 December 2021 = 100, to 30 December 2022",
        "note": [
            "Prices leave out dividends and are adjusted for the later swap of Uniper's old shares for a smaller number of new ones.",
            "The DAX counts dividends as if they were reinvested.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }

    rate = Toolkit(["HKDUSD=X"], start_date="2025-12-01", end_date=END, api_key=common["api_key"], convert_currency=False).get_historical_data()["Close"]["HKDUSD=X"].dropna().iloc[-1]
    count = {
        "AIG": income.loc["2025", "Weighted Average Shares"],
        "AIA": statement(Toolkit(["1299.HK"], start_date="2020-01-01", end_date=END, **common).get_income_statement()).loc["2025", "Weighted Average Shares"],
    }
    r = result["Net Income before Deductions"]
    summary = {
        "rebased": rebased.loc[["2007-12", "2008-08", "2008-12", "2009-02", "2010-12", "2025-12"]].round(1).to_dict("index"),
        "weeks": weeks.loc[["2008-09-12", "2008-09-15", "2008-09-16", "2008-09-17", "2008-10-31"]].round(1).to_dict("index"),
        "result": r.round(1).to_dict(),
        "sums": {"1990-2007": r.loc["1990":"2007"].sum(), "2000-2007": r.loc["2000":"2007"].sum()},
        "assets": assets["Total Liabilities and Equity"].round(0).to_dict(),
        "sold": sold.loc[["2012-12", "2025-12"]].round(1).to_dict("index"),
        "market value": {"AIG": count["AIG"] * prices["AIG"].iloc[-1] / 1e9, "AIA": count["AIA"] * asia["1299.HK"].iloc[-1] * rate / 1e9, "rate": rate, "AIA price": asia["1299.HK"].iloc[-1]},
        "uniper": gas.iloc[[0, 40, 125, 145, 185, -1]].round(1).to_dict("index"),
        "points": {k: [len(t["x"]) for t in v.get("tabs", [v])] for k, v in out.items()},
        "gaps": {k: sum(d is None for t in v.get("tabs", [v]) for s in t["series"] for d in s["data"]) for k, v in out.items()},
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":"), ensure_ascii=False) + "\n")
    for key, value in numbers.items():
        print(key)
        for row in value.items():
            print("  ", row)

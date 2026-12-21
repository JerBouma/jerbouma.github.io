"""The charts of /articles/motorola-split-2011.

Writes assets/data/article-charts/motorola-split-2011.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/motorola-split-2011.py

Daily prices come from Yahoo Finance through the Toolkit, yearly statements from
FinancialModelingPrep. Motorola Solutions (MSI) carries the history of Motorola Inc.: the
statements before 2010 are those of the whole company, from 2010 those of Motorola Solutions
alone. The 2009 figures mix both and are left out.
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

SLUG = "motorola-split-2011"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
BREAK = "The figures to 2008 are those of Motorola Inc. as a whole, phones included. From 2010 they are those of Motorola Solutions alone, the part that kept the company's history after the split of 4 January 2011. The figures for 2009 in the data mix the two and are left out."
ZEBRA = "From 2012 the figures leave out the enterprise business that was sold to Zebra Technologies in October 2014; 2010 and 2011 still include it."


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def prices(tickers, key, start, end) -> pd.DataFrame:
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"][tickers + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    return close.loc[start:end].dropna()


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    toolkit = Toolkit(["MSI"], api_key=key, start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    frame = pd.DataFrame({
        "revenue": income["Revenue"] / 1e9,
        "operating": income["Operating Income"] / 1e9,
        "net": income["Net Income"] / 1e9,
    }).loc["1985":"2025"]
    frame["om"] = frame["operating"] / frame["revenue"]
    frame.loc["2009"] = None

    razr = {"x": "2004", "label": "RAZR"}
    split = {"x": "2011", "label": "Split"}

    # 1. revenue: Motorola 1985 to 2008, Motorola Solutions 2010 to 2025, each on its own axis
    old = frame.loc["1985":"2008"]
    new = frame.loc["2010":"2025"]
    out["mot-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Motorola and Motorola Solutions",
        "subtitle": "Billions of dollars per year",
        "note": [BREAK, ZEBRA],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Motorola, 1985 to 2008", "title": "Motorola, phones included, 1985 to 2008", "x": list(old.index), "series": [{"name": "Revenue", "data": values(old["revenue"], 2)}], "format": "number", "markers": [razr]},
            {"type": "bar", "label": "Motorola Solutions, 2010 to 2025", "title": "Motorola Solutions, 2010 to 2025", "x": list(new.index), "series": [{"name": "Revenue", "data": values(new["revenue"], 2)}], "format": "number", "markers": [split]},
        ],
    }
    facts["revenue bn"] = frame["revenue"].round(2).to_dict()
    facts["net bn"] = frame["net"].round(2).to_dict()

    # 2. operating margin, 1985 to 2025
    out["mot-margin"] = {
        "type": "line",
        "title": "Operating margin of Motorola",
        "subtitle": "Operating income as a share of revenue, 1985 to 2025",
        "note": [
            "Operating margin is operating income, the profit before interest and taxes, as a share of revenue. " + BREAK,
            "The losses of 2001 and 2002 include large charges for job cuts and closed factories. The loss of 2014 comes from a one-off pension settlement loss of $1.9 billion, for moving part of the pension plan to an insurer and paying lump sums to former employees.",
        ],
        "source": SOURCE,
        "x": list(frame.index),
        "series": [{"name": "Operating margin", "data": values(frame["om"], 4)}],
        "format": "percent",
        "markers": [razr, split],
    }
    facts["om %"] = (frame["om"] * 100).round(1).to_dict()

    # 3. share price before the split against the S&P 500, 31 December 2003 = 100
    pre = prices(["MSI"], key, "2003-12-31", "2011-01-03")
    pre_r = pre / pre.iloc[0] * 100
    out["mot-before"] = {
        "type": "line",
        "title": "Share price of Motorola against the S&P 500",
        "subtitle": "Daily close, 31 December 2003 = 100, to 3 January 2011",
        "note": [
            "The prices are those of Motorola Inc. until the split, adjusted by Yahoo Finance for the spin-off of Motorola Mobility and the reverse split of 4 January 2011, so the line shows the percentage changes of the time. Neither line includes dividends.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "x": list(pre_r.index),
        "series": [
            {"name": "Motorola", "data": values(pre_r["MSI"], 2)},
            {"name": "S&P 500", "data": values(pre_r["Benchmark"], 2)},
        ],
        "format": "number",
        "markers": [
            {"x": "2006-10-13", "label": "Record"},
            {"x": "2008-03-26", "label": "Split plan"},
        ],
    }
    for day in ["2006-10-13", "2006-12-29", "2008-03-25", "2008-03-26", "2009-03-06", "2011-01-03"]:
        row = pre_r.loc[:day].iloc[-1]
        facts[f"before {day} ({row.name})"] = row.round(1).to_dict()
    facts["fall record to 2009 low %"] = round((pre.loc["2009-03-06", "MSI"] / pre.loc["2006-10-13", "MSI"] - 1) * 100, 1)
    facts["day of split plan %"] = round((pre.loc["2008-03-26", "MSI"] / pre.loc["2008-03-25", "MSI"] - 1) * 100, 1)

    # 4. Motorola Solutions after the split against the S&P 500, 4 January 2011 = 100
    post = prices(["MSI"], key, "2011-01-04", "2025-12-31")
    post_r = post / post.iloc[0] * 100
    out["mot-after"] = {
        "type": "line",
        "title": "Share price of Motorola Solutions against the S&P 500",
        "subtitle": "Daily close, 4 January 2011 = 100, to 31 December 2025, log scale",
        "note": [
            "Both lines start at the close of 4 January 2011, the first day Motorola Solutions traded on its own. The scale is logarithmic, so an equal distance up or down is an equal percentage change. Neither line includes dividends.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "x": list(post_r.index),
        "series": [
            {"name": "Motorola Solutions", "data": values(post_r["MSI"], 2)},
            {"name": "S&P 500", "data": values(post_r["Benchmark"], 2)},
        ],
        "format": "number",
        "log": True,
        "markers": [
            {"x": "2011-08-15", "label": "Google offer"},
            {"x": "2014-10-27", "label": "Zebra sale"},
        ],
    }
    for day in ["2011-08-15", "2012-05-22", "2014-10-27", "2024-12-31", "2025-12-31"]:
        row = post_r.loc[:day].iloc[-1]
        facts[f"after {day} ({row.name})"] = row.round(1).to_dict()
    facts["MSI close 2011-01-04"] = round(post["MSI"].iloc[0], 2)
    facts["MSI close 2025-12-31"] = round(post["MSI"].iloc[-1], 2)

    # 5. Then and Now: DowDuPont in three, 3 June 2019 = 100, to 31 December 2024
    dd = prices(["CTVA", "DOW", "DD"], key, "2019-06-03", "2024-12-31")
    dd_r = dd / dd.iloc[0] * 100
    out["mot-dowdupont"] = {
        "type": "tabs",
        "title": "Corteva, Dow and DuPont after DowDuPont's split",
        "subtitle": "Daily close, 3 June 2019 = 100, to 31 December 2024",
        "note": [
            "The lines start at the close of 3 June 2019, the first day Corteva traded on its own after Dow (1 April 2019). DuPont is the company that stayed after both spin-offs. None of the lines includes dividends.",
            "The chart stops at the end of 2024 because DuPont spun off its electronics business as Qnity on 1 November 2025, which breaks the comparison of its share price across that date.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {"type": "line", "label": "Corteva and Dow", "title": "Corteva, Dow and the S&P 500", "x": list(dd_r.index), "series": [
                {"name": "Corteva", "data": values(dd_r["CTVA"], 2)},
                {"name": "Dow", "data": values(dd_r["DOW"], 2)},
                {"name": "S&P 500", "data": values(dd_r["Benchmark"], 2)},
            ], "format": "number"},
            {"type": "line", "label": "DuPont", "title": "DuPont and the S&P 500", "x": list(dd_r.index), "series": [
                {"name": "DuPont", "data": values(dd_r["DD"], 2)},
                {"name": "S&P 500", "data": values(dd_r["Benchmark"], 2)},
            ], "format": "number"},
        ],
    }
    facts["dowdupont 2024-12-31"] = dd_r.iloc[-1].round(1).to_dict()
    facts["dowdupont 2021-12-31"] = dd_r.loc[:"2021-12-31"].iloc[-1].round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

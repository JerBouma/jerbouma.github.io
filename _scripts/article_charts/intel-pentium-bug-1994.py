"""The charts of /articles/intel-pentium-bug-1994.

Writes assets/data/article-charts/intel-pentium-bug-1994.json and nothing else. Prices and statements
of Intel and Samsung Electronics come through the Finance Toolkit and need a FinancialModelingPrep key
in the environment (FINANCIAL_MODELING_PREP_KEY). Intel's cost of sales for the quarters of 1993 is in
its annual report for 1994 (Form 10-K), Samsung's profit per division in its quarterly releases.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/intel-pentium-bug-1994.py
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

SLUG = "intel-pentium-bug-1994"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CHARGE, TAX = 475, 0.365  # millions of dollars before tax, and Intel's tax rate throughout 1994

# net revenues and cost of sales in millions of dollars, Intel's Form 10-K for 1994
QUARTERS_1993 = pd.DataFrame(
    {"sales": [2023, 2130, 2240, 2389], "cost": [718, 766, 833, 935]},
    index=["1993Q1", "1993Q2", "1993Q3", "1993Q4"],
)
YEAR_1993 = 1 - 3252 / 8782
# operating profit in trillions of won, Samsung's quarterly results
SAMSUNG = pd.DataFrame(
    {"mobile": [3.89, 4.32, 0.10, 2.50, 2.07, 4.06, 3.29, 2.42], "chips": [2.63, 2.64, 3.37, 4.95, 6.31, 8.03, 9.96, 10.90]},
    index=[f"{year} Q{quarter}" for year in (2016, 2017) for quarter in range(1, 5)],
)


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


def closes(toolkit, ticker) -> pd.DataFrame:
    price = toolkit.get_historical_data()["Close"].astype(float).rename(columns={ticker: "company", "Benchmark": "index"}).dropna()
    price.index = price.index.astype(str)
    return price


def spaced(frame) -> pd.DataFrame:
    """1993Q1 becomes 1993 Q1."""
    frame = frame.copy()
    frame.index = [label.replace("Q", " Q") for label in frame.index]
    return frame


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    common = {"api_key": key, "enforce_source": "FinancialModelingPrep"}

    # 1. the share price
    intel = Toolkit(["INTC"], start_date="1993-12-01", end_date="1996-12-31", benchmark_ticker="^GSPC", **common)
    price = closes(intel, "INTC")
    rebased = price / price.loc["1994-11-21"] * 100
    days = rebased.loc["1994-10-28":"1995-02-28"]
    dated = rebased.loc["1993-12-31":"1996-12-31"]
    weekly = dated.groupby(pd.to_datetime(dated.index).to_period("W-FRI")).tail(1)
    both = {"company": "Intel", "index": "S&P 500"}
    out["pbug-price"] = {
        "type": "tabs",
        "title": "Intel and the S&P 500",
        "subtitle": "Closing prices, 21 November 1994 = 100; daily from 28 October 1994 to 28 February 1995, and weekly from the end of 1993 to the end of 1996",
        "note": [
            "21 November 1994 is the last close before CNN reported the flaw. Dividends are left out.",
            "The prices in the database are adjusted for later share splits. The annual report for 1994 gives $66.13 and $57.81 as the highest and lowest close of the fourth quarter in the prices of the time, which fall on 21 November and 19 December.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            tab("Four months", chart("line", "Intel and the S&P 500, daily", days, both, "number", 1)),
            tab("1994 to 1996", chart("line", "Intel and the S&P 500, weekly", weekly, both, "number", 1)),
        ],
    }

    # 2. net income and revenue per quarter
    quarterly = Toolkit(["INTC"], start_date="1992-01-01", end_date="1996-12-31", quarterly=True, **common)
    income = statement(quarterly.get_income_statement()) / 1e6
    profit = pd.DataFrame({"net": income["Net Income"], "sales": income["Revenue"], "gross": income["Gross Profit"]})
    profit["after_tax"] = 0.0
    profit.loc["1994Q4", "after_tax"] = CHARGE * (1 - TAX)
    shown = spaced(profit.loc["1993Q1":"1996Q4"])
    out["pbug-profit"] = {
        "type": "tabs",
        "title": "Intel's net income and revenue",
        "subtitle": "Billions of dollars per quarter, 1993 to 1996",
        "note": [
            f"The charge after tax is $475 million at Intel's tax rate of 36.5% for 1994, which gives ${CHARGE * (1 - TAX):.0f} million. Intel gave the effect as $0.70 per share.",
            "Net income in the first quarter of 1995 includes a gain of $58 million before tax from the settlement of lawsuits with Advanced Micro Devices. Without it the quarter would still have been a record.",
        ],
        "source": "Company statements via FinancialModelingPrep; Intel press release of 17 January 1995 for the charge",
        "tabs": [
            tab("Net income", chart("bar", "Net income", shown / 1000, {"net": "Net income", "after_tax": "Charge after tax"}, "number", 3, stack=True)),
            tab("Revenue", chart("bar", "Revenue", shown / 1000, {"sales": "Revenue"}, "number", 3)),
        ],
    }

    # 3. gross margin
    margin = pd.DataFrame({"reported": profit["gross"] / profit["sales"]}).loc["1994Q1":"1996Q4"]
    margin = pd.concat([pd.DataFrame({"reported": 1 - QUARTERS_1993["cost"] / QUARTERS_1993["sales"]}), margin])
    margin["without"] = margin["reported"]
    margin.loc["1994Q4", "without"] = (profit.loc["1994Q4", "gross"] + CHARGE) / profit.loc["1994Q4", "sales"]
    yearly = Toolkit(["INTC"], start_date="1994-01-01", end_date="2025-12-31", **common)
    annual = statement(yearly.get_income_statement()) / 1e6
    by_year = pd.DataFrame({"margin": annual["Gross Profit"] / annual["Revenue"]})
    by_year = pd.concat([pd.DataFrame({"margin": [YEAR_1993]}, index=["1993"]), by_year]).sort_index()
    out["pbug-margin"] = {
        "type": "tabs",
        "title": "Intel's gross margin",
        "subtitle": "Gross profit as a share of revenue, per quarter from 1993 to 1996 and per year from 1993 to 2025",
        "note": [
            "The figures for 1993 are from Intel's annual report for 1994. The database leaves depreciation out of the cost of sales before 1994, which would put the margin of 1993 at 71% instead of 63%.",
            "Without the charge means that $475 million is added back to the gross profit of the fourth quarter of 1994. The small part that was booked as lower revenue is not corrected, because Intel didn't publish it.",
        ],
        "source": "Intel annual report (Form 10-K) for 1994; company statements via FinancialModelingPrep from 1994",
        "tabs": [
            tab("1993 to 1996", chart("line", "Gross margin per quarter", spaced(margin), {"without": "Without the charge", "reported": "As reported"}, "percent", directLabels=False)),
            tab("1993 to 2025", chart("line", "Gross margin per year", by_year, {"margin": "Gross margin"}, "percent")),
        ],
    }

    # 4. then and now: Samsung
    samsung = Toolkit(["005930.KS"], start_date="2016-01-01", end_date="2017-12-31", benchmark_ticker="^KS11", convert_currency=False, **common)
    s_price = closes(samsung, "005930.KS")
    s_rebased = s_price / s_price.loc["2016-10-10"] * 100
    s_weekly = s_rebased.groupby(pd.to_datetime(s_rebased.index).to_period("W-FRI")).tail(1)
    out["pbug-then-now"] = {
        "type": "tabs",
        "title": "Samsung Electronics: profit per division and share price",
        "subtitle": "Operating profit in trillions of won per quarter, 2016 to 2017; weekly closing prices, 10 October 2016 = 100, January 2016 to December 2017",
        "note": [
            "Mobile is the IT & Mobile Communications division, which also sells network equipment. Chips is the semiconductor business. Displays and consumer electronics are left out.",
            "10 October 2016 is the last close before Samsung ended the Note 7. Prices are adjusted for the share split of 2018 and leave out dividends.",
        ],
        "source": "Samsung Electronics quarterly results, 2016 and 2017; prices via FinancialModelingPrep",
        "tabs": [
            tab("Operating profit", chart("bar", "Operating profit per division", SAMSUNG, {"mobile": "Mobile", "chips": "Chips"}, "number", 2)),
            tab("Share price", chart("line", "Samsung Electronics and the KOSPI", s_weekly, {"company": "Samsung Electronics", "index": "KOSPI"}, "number", 1)),
        ],
    }

    long = closes(Toolkit(["INTC"], start_date="1993-12-01", end_date="2025-12-31", benchmark_ticker="^GSPC", **common), "INTC")
    change = price.pct_change()
    drop = price.loc["1994-11-21":"1994-12-19"]
    group = statement(Toolkit(["005930.KS"], start_date="2016-01-01", end_date="2017-12-31", quarterly=True, convert_currency=False, **common).get_income_statement())["Operating Income"] / 1e12
    summary = {
        "fall_intel_index": (drop.iloc[-1] / drop.iloc[0] - 1).to_dict(),
        "fall_from_october": price.loc["1994-12-19", "company"] / price.loc["1994-10-28", "company"] - 1,
        "low_between": [drop["company"].idxmin(), price.loc["1994-10-01":"1994-12-31", "company"].idxmax()],
        "moves": {d: change["company"].loc[d] for d in ["1994-11-22", "1994-12-12", "1994-12-20", "1995-01-17", "1995-01-18"]},
        "first_back": price.loc["1994-12-20":].query("company >= 4.13").index[0],
        "years": {f"{a}:{b}": (price.loc[b] / price.loc[a] - 1).to_dict() for a, b in [("1993-12-31", "1994-12-30"), ("1994-12-30", "1995-12-29"), ("1994-11-21", "1996-12-31")]},
        "lost_value_bn": (66.13 - 57.81) * 413 / 1000,
        "after_tax": CHARGE * (1 - TAX),
        "net": profit.round(0)[["net", "sales"]].to_dict("index"),
        "q4_without": profit.loc["1994Q4", "net"] + CHARGE * (1 - TAX),
        "margin": margin.round(4).to_dict("index"),
        "margin_year": by_year["margin"].round(4).to_dict(),
        "margin_1994_without": (annual.loc["1994", "Gross Profit"] + CHARGE) / annual.loc["1994", "Revenue"],
        "points_1994": [CHARGE / annual.loc["1994", "Revenue"], YEAR_1993],
        "annual": annual.loc[["1994", "1995", "1996", "2024", "2025"], ["Revenue", "Net Income"]].to_dict("index"),
        "highest_margin": [by_year["margin"].idxmax(), by_year["margin"].idxmin()],
        "samsung": {d: s_price.loc[d].tolist() for d in ["2016-09-01", "2016-10-07", "2016-10-10", "2016-10-11", "2017-12-28"]},
        "samsung_move": s_price["company"].pct_change().loc["2016-10-11"],
        "samsung_change": (s_price.loc["2017-12-28"] / s_price.loc["2016-10-10"] - 1).to_dict(),
        "samsung_back": s_price.loc["2016-10-11":].query("company >= 33600").index[0],
        "samsung_group": group.round(2).to_dict(),
        "intel_2025": long.iloc[-1].tolist(),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, default=str, indent=0))

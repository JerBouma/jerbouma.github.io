"""The charts of /articles/netflix-qwikster-2011.

Writes assets/data/article-charts/netflix-qwikster-2011.json and nothing else. The daily prices of
Netflix, Unity and the S&P 500 and the quarterly statements come through the Finance Toolkit and
need a FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY). Subscribers and
contribution profit by segment aren't in that source, so they are taken from the letters to
shareholders that Netflix filed with the SEC for the second quarter of 2011 to the fourth quarter
of 2013.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/netflix-qwikster-2011.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "netflix-qwikster-2011"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

# total unique US subscribers in millions at the end of each quarter
SUBSCRIBERS = {
    "2010Q1": 13.97, "2010Q2": 15.00, "2010Q3": 16.80, "2010Q4": 19.50, "2011Q1": 22.80, "2011Q2": 24.59,
    "2011Q3": 23.79, "2011Q4": 24.40, "2012Q1": 26.07, "2012Q2": 26.49, "2012Q3": 27.51,
}  # fmt: skip
PLAN_QUARTERS = ["2011Q3", "2011Q4", "2012Q1", "2012Q2", "2012Q3", "2012Q4", "2013Q1", "2013Q2", "2013Q3", "2013Q4"]
STREAMING = [21.45, 21.67, 23.41, 23.94, 25.10, 27.15, 29.17, 29.81, 31.09, 33.42]
DVD = [13.93, 11.17, 10.09, 9.24, 8.61, 8.22, 7.98, 7.51, 7.15, 6.93]

# contribution profit in millions of dollars: US (streaming and DVD) and international
US_PROFIT = {
    "2010Q1": 111, "2010Q2": 130, "2010Q3": 130, "2010Q4": 151.7, "2011Q1": 186.9, "2011Q2": 213.0,
    "2011Q3": 219.4, "2011Q4": 245.9, "2012Q1": 212.6, "2012Q2": 216.9, "2012Q3": 221.6, "2012Q4": 236.8,
}  # fmt: skip
INTERNATIONAL_PROFIT = {
    "2010Q1": 0, "2010Q2": 0, "2010Q3": -3, "2010Q4": -9.4, "2011Q1": -10.7, "2011Q2": -9.3,
    "2011Q3": -23.3, "2011Q4": -59.7, "2012Q1": -102.7, "2012Q2": -89.4, "2012Q3": -92.4, "2012Q4": -104.8,
}  # fmt: skip

LETTERS = "Netflix letters to shareholders filed with the SEC, second quarter of 2011 to fourth quarter of 2013"

PEAK = pd.Timestamp("2011-07-13")
UNITY_BEFORE = pd.Timestamp("2023-09-12")  # last close before the market could react to the Runtime Fee
SPLITS = 70  # 7-for-1 in July 2015 and 10-for-1 in November 2025


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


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


def quarters(frame) -> pd.DataFrame:
    """Quarters written as Q3 2011."""
    frame = frame.copy()
    frame.index = [f"{label[4:]} {label[:4]}" for label in frame.index]
    return frame


def statement(frame) -> pd.DataFrame:
    frame = frame.T.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def days(frame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = [str(d.date()) for d in frame.index]
    return frame


def weekly(frame) -> pd.DataFrame:
    return frame.groupby(frame.index.to_period("W-FRI")).tail(1)


def closes(toolkit, names) -> pd.DataFrame:
    prices = toolkit.get_historical_data()["Close"].astype(float).rename(columns=names).dropna()
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    toolkit = Toolkit(["NFLX"], api_key=key, start_date="2010-01-01", end_date="2013-12-31", quarterly=True, benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

    # 1. the share price
    prices = closes(toolkit, {"NFLX": "netflix", "Benchmark": "index"})
    rebased = prices / prices.loc[PEAK] * 100
    names = {"netflix": "Netflix", "index": "S&P 500"}

    # the same series up to December 2025, to show where the price stands
    long = Toolkit(["NFLX"], api_key=key, start_date="2010-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    long_prices = closes(long, {"NFLX": "netflix", "Benchmark": "index"})
    long_rebased = long_prices / long_prices.loc[PEAK] * 100
    out["qk-price"] = {
        "type": "tabs",
        "title": "Share price of Netflix and the S&P 500",
        "subtitle": "Closing prices, 13 July 2011 = 100, daily from July to December 2011, weekly from January 2010 to December 2013 and, in the third tab, to December 2025",
        "note": [
            "Both lines are set to 100 on 13 July 2011, the day after the new prices were announced and Netflix's highest close until September 2013. Dividends are left out, and Netflix paid none.",
            "The source adjusts the price for the splits of 2015 and 2025, 70 for 1 together, and rounds it to cents before November 2011, so the daily values carry a rounding error of up to 0.3 points.",
        ],
        "source": "Daily closing prices on Nasdaq and of the S&P 500 via FinancialModelingPrep",
        "tabs": [
            tab("July to December 2011", chart("line", "Daily closing prices", days(rebased.loc["2011-07-01":"2011-12-30"]), names, "number", 1)),
            tab("2010 to 2013", chart("line", "Weekly closing prices", days(weekly(rebased.loc["2010-01-01":"2013-12-31"])), names, "number", 1)),
            tab("2010 to 2025", chart("line", "Weekly closing prices, 2010 to 2025", days(weekly(long_rebased.loc["2010-01-01":"2025-12-31"])), names, "number", 1)),
        ],
    }

    # 2. subscribers
    subs = pd.DataFrame({"total": pd.Series(SUBSCRIBERS)})
    plans = pd.DataFrame({"streaming": STREAMING, "dvd": DVD}, index=PLAN_QUARTERS)
    out["qk-subscribers"] = {
        "type": "tabs",
        "title": "Netflix subscribers in the United States",
        "subtitle": "Millions at the end of each quarter: unique subscribers from the first quarter of 2010 to the third of 2012, and subscriptions per plan from the third quarter of 2011 to the fourth of 2013",
        "note": [
            "A unique subscriber counts once, whether they take streaming, DVDs or both. Someone with both counts in each of the two plans, so the plans add up to more than the total. Free trials are included.",
            "From the first quarter of 2012 Netflix no longer counted members whose payment had failed. It estimated the effect at less than 200,000 streaming members. It stopped publishing the number of unique subscribers after the third quarter of 2012.",
        ],
        "source": LETTERS,
        "tabs": [
            tab("Unique subscribers", chart("bar", "Unique subscribers", quarters(subs), {"total": "Unique subscribers"}, "number", 2)),
            tab("Per plan", chart("line", "Subscriptions per plan", quarters(plans), {"streaming": "Streaming", "dvd": "DVD"}, "number", 2)),
        ],
    }

    # 3. revenue and profit
    income = statement(toolkit.get_income_statement()).loc["2010Q1":"2013Q4"]
    accounts = income[["Revenue", "Operating Income", "Net Income"]] / 1e6
    segments = pd.DataFrame({"us": pd.Series(US_PROFIT), "international": pd.Series(INTERNATIONAL_PROFIT)})
    out["qk-profit"] = {
        "type": "tabs",
        "title": "Netflix's contribution profit, operating income and revenue",
        "subtitle": "Millions of dollars per quarter: contribution profit of the US and of the other countries from 2010 to 2012, operating income and revenue from 2010 to 2013",
        "note": [
            "Contribution profit is revenue minus the cost of revenue and marketing. It leaves out technology, development and overhead. The US is streaming and DVD together.",
            "The contribution profit is as first reported. In 2013 Netflix moved some marketing costs out of it, which lifts the US figure for 2012 from $888 million to $907 million and leaves the international one the same.",
        ],
        "source": LETTERS + "; quarterly statements via FinancialModelingPrep",
        "tabs": [
            tab("Contribution profit", chart("bar", "Contribution profit", quarters(segments), {"us": "United States", "international": "International"}, "number", 1)),
            tab("Operating income", chart("bar", "Operating income", quarters(accounts), {"Operating Income": "Operating income"}, "number", 1)),
            tab("Revenue", chart("bar", "Revenue", quarters(accounts), {"Revenue": "Revenue"}, "number", 1)),
        ],
    }

    # 4. shares bought and sold, and cash
    cash_flow = statement(toolkit.get_cash_flow_statement()).loc["2010Q1":"2013Q4"] / 1e6
    balance = statement(toolkit.get_balance_sheet_statement()).loc["2010Q1":"2013Q4"] / 1e6
    capital = pd.DataFrame(
        {
            "bought": cash_flow["Common Stock Purchased"].abs(),
            "sold": cash_flow["Common Stock Issued"],
            "cash": balance["Cash and Short Term Investments"],
            "fcf": cash_flow["Free Cash Flow"],
        }
    )
    out["qk-capital"] = {
        "type": "tabs",
        "title": "Shares Netflix bought back and sold, and its cash",
        "subtitle": "Millions of dollars per quarter, 2010 to 2012, and cash and short-term investments at the end of each quarter, 2010 to 2013",
        "note": [
            "Shares sold includes what employees paid to exercise options, which is nearly all of it outside the fourth quarter of 2011. The $200 million convertible note of November 2011 is debt, so it shows in the cash and not in the shares sold.",
        ],
        "source": "Netflix quarterly statements via FinancialModelingPrep",
        "tabs": [
            tab("Bought and sold", chart("bar", "Shares bought back and sold", quarters(capital.loc[:"2012Q4"]), {"bought": "Bought back", "sold": "Sold"}, "number", 1)),
            tab("Cash", chart("bar", "Cash and short-term investments", quarters(capital), {"cash": "Cash and short-term investments"}, "number", 1)),
        ],
    }

    # 5. then and now: Unity and the Runtime Fee
    unity = Toolkit(["U"], api_key=key, start_date="2022-10-01", end_date="2024-12-31", quarterly=True, benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    u_prices = closes(unity, {"U": "unity", "Benchmark": "index"})
    u_rebased = u_prices / u_prices.loc[UNITY_BEFORE] * 100
    u_income = statement(unity.get_income_statement()).loc["2022Q4":"2024Q4"] / 1e6
    out["qk-then-now"] = {
        "type": "tabs",
        "title": "Unity after the Runtime Fee",
        "subtitle": "Daily closing prices, 12 September 2023 = 100, September 2023 to December 2024; revenue per quarter in millions of dollars, fourth quarter of 2022 to fourth quarter of 2024",
        "note": [
            "Both lines are set to 100 on 12 September 2023, the day Unity announced the fee.",
            "Revenue in the fourth quarter of 2023 includes about $99 million from ending an agreement with Wētā FX. The decline in 2024 is also the result of a reset in which Unity closed or ran down parts of its business.",
        ],
        "source": "Daily closing prices on the New York Stock Exchange and of the S&P 500, and Unity's quarterly statements, via FinancialModelingPrep",
        "tabs": [
            tab("Share price", chart("line", "Unity and the S&P 500", days(u_rebased.loc["2023-09-01":"2024-12-31"]), {"unity": "Unity", "index": "S&P 500"}, "number", 1)),
            tab("Revenue", chart("bar", "Revenue", quarters(u_income), {"Revenue": "Revenue"}, "number", 1)),
        ],
    }

    # the numbers the text uses
    n, r = prices["netflix"] * SPLITS, rebased
    eps = income["Net Income"] / income["Weighted Average Shares Diluted"] * SPLITS
    trailing = eps.rolling(4).sum()
    low = pd.Timestamp("2012-09-25")
    pe = {"2011-07-13": n.loc[PEAK] / trailing["2011Q1"], "2012-09-25": n.loc[low] / trailing["2012Q2"]}
    change = np.log([trailing["2012Q2"] / trailing["2011Q1"], pe["2012-09-25"] / pe["2011-07-13"]])
    years = lambda s: s.groupby(s.index.str[:4]).sum().round(1).to_dict()  # noqa: E731
    dates = ["2011-07-12", "2011-07-13", "2011-08-31", "2011-09-14", "2011-09-15", "2011-09-16", "2011-09-19", "2011-10-07", "2011-10-10", "2011-10-24", "2011-10-25", "2011-11-21", "2011-11-25", "2012-09-25", "2013-01-23", "2013-01-24", "2013-09-09", "2013-09-10", "2013-12-31"]
    summary = {
        "price": {d: [round(n.loc[d], 2), *r.loc[d].round(1).tolist()] for d in dates},
        "moves": {d: round(prices["netflix"].pct_change().loc[d], 4) for d in dates},
        "low_2011": [str(n.loc["2011"].loc["2011-07":].idxmin().date())],
        "low_after": [str(n.loc["2011-07":"2013"].idxmin().date())],
        "first_above_peak": str(n.loc["2011-07-14":][n.loc["2011-07-14":] > n.loc[PEAK]].index[0].date()),
        "eps": eps.round(2).to_dict(),
        "trailing": trailing.round(2).to_dict(),
        "pe": pe,
        "log_shares": (change / change.sum()).round(3).tolist(),
        "accounts": accounts.round(1).to_dict(),
        "years": {c: years(accounts[c]) for c in accounts},
        "segments_years": {c: years(segments[c]) for c in segments},
        "capital": capital.round(1).to_dict(),
        "bought_2011": years(capital["bought"]),
        "unity": {d: [u_prices.loc[d, "unity"], *u_rebased.loc[d].round(1).tolist()] for d in ["2023-09-12", "2023-09-13", "2023-09-22", "2023-10-09", "2023-12-27", "2024-08-07", "2024-09-11", "2024-09-12", "2024-12-31"]},
        "unity_low": [str(u_prices["unity"].loc["2023-09":].idxmin().date()), str(u_prices["unity"].loc["2023-09":"2023-12"].idxmin().date()), u_rebased["unity"].loc["2023-09":"2023-12"].min()],
        "unity_day": u_prices.pct_change().loc["2023-09-13"].round(4).to_dict(),
        "unity_revenue": u_income["Revenue"].round(1).to_dict(),
    }
    end = pd.Timestamp("2025-12-31")
    top = long_rebased["netflix"].idxmax()
    summary["end_of_2025"] = {
        "times": (long_rebased.loc[end] / 100).round(2).to_dict(),
        "top": [str(top.date()), round(long_rebased.loc[top, "netflix"] / 100, 2)],
        "from_top": round(long_prices.loc[end, "netflix"] / long_prices.loc[top, "netflix"] - 1, 4),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, default=str))

"""The charts of /articles/netflix-subscriber-loss-2022.

Writes assets/data/article-charts/netflix-subscriber-loss-2022.json and nothing else. The daily
prices of Netflix, Charter and the S&P 500 and the quarterly statements come through the Finance
Toolkit and need a FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY).
Paid memberships aren't in that source, so they are taken from the summary table of Netflix's
letters to shareholders for the fourth quarter of 2020 to the fourth quarter of 2024.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/netflix-subscriber-loss-2022.py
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

SLUG = "netflix-subscriber-loss-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

# paid streaming memberships in millions at the end of each quarter, and the number added in it
MEMBERS = {
    "2020Q1": 182.86, "2020Q2": 192.95, "2020Q3": 195.15, "2020Q4": 203.66, "2021Q1": 207.64, "2021Q2": 209.18,
    "2021Q3": 213.56, "2021Q4": 221.84, "2022Q1": 221.64, "2022Q2": 220.67, "2022Q3": 223.09, "2022Q4": 230.75,
    "2023Q1": 232.50, "2023Q2": 238.39, "2023Q3": 247.15, "2023Q4": 260.28, "2024Q1": 269.60, "2024Q2": 277.65,
    "2024Q3": 282.72, "2024Q4": 301.63,
}  # fmt: skip
ADDED = [15.77, 10.09, 2.20, 8.51, 3.98, 1.54, 4.38, 8.28, -0.20, -0.97, 2.41, 7.66, 1.75, 5.89, 8.76, 13.12, 9.33, 8.05, 5.07, 18.91]

# the day each quarter was published: Netflix after the close, Charter before the opening
NETFLIX_PUBLISHED = {
    "2020Q4": "2021-01-19", "2021Q1": "2021-04-20", "2021Q2": "2021-07-20", "2021Q3": "2021-10-19",
    "2021Q4": "2022-01-20", "2022Q1": "2022-04-19", "2022Q2": "2022-07-19", "2022Q3": "2022-10-18",
    "2022Q4": "2023-01-19", "2023Q1": "2023-04-18", "2023Q2": "2023-07-19", "2023Q3": "2023-10-18",
    "2023Q4": "2024-01-23", "2024Q1": "2024-04-18", "2024Q2": "2024-07-18", "2024Q3": "2024-10-17", "2024Q4": "2025-01-21", "2025Q1": "2025-04-17",
    "2025Q2": "2025-07-17", "2025Q3": "2025-10-21",
}  # fmt: skip
CHARTER_PUBLISHED = {
    "2021Q2": "2021-07-30", "2021Q3": "2021-10-29", "2021Q4": "2022-01-28", "2022Q1": "2022-04-29",
    "2022Q2": "2022-07-29", "2022Q3": "2022-10-28", "2022Q4": "2023-01-27", "2023Q1": "2023-04-28",
    "2023Q2": "2023-07-28", "2023Q3": "2023-10-27", "2023Q4": "2024-02-02", "2024Q1": "2024-04-26",
    "2024Q2": "2024-07-26", "2024Q3": "2024-11-01", "2024Q4": "2025-01-31", "2025Q1": "2025-04-25",
    "2025Q2": "2025-07-25", "2025Q3": "2025-10-31",
}  # fmt: skip

LETTERS = "Netflix letters to shareholders, fourth quarter of 2020 to fourth quarter of 2024"
PEAK = pd.Timestamp("2021-11-17")
LOW = pd.Timestamp("2022-05-11")
CHARTER_PEAK = pd.Timestamp("2021-09-02")
SPLIT = 10  # 10-for-1 in November 2025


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


def published(trailing, dates, index, after_close) -> pd.Series:
    """The trailing earnings per share that had been published on each trading day."""
    known = pd.Series({pd.Timestamp(day): trailing[quarter] for quarter, day in dates.items() if quarter in trailing.index})
    if after_close:
        known.index = known.index + pd.Timedelta(days=1)
    return known.reindex(known.index.union(index)).ffill().reindex(index)


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    toolkit = Toolkit(["NFLX"], api_key=key, start_date="2019-01-01", end_date="2024-12-31", quarterly=True, benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

    # 1. the share price
    prices = closes(toolkit, {"NFLX": "netflix", "Benchmark": "index"})
    rebased = prices / prices.loc[PEAK] * 100
    names = {"netflix": "Netflix", "index": "S&P 500"}
    out["n22-price"] = {
        "type": "tabs",
        "title": "Share price of Netflix and the S&P 500",
        "subtitle": "Closing prices, 17 November 2021 = 100, daily from October 2021 to December 2022 and weekly from January 2021 to December 2024",
        "note": [
            "Both lines are set to 100 on 17 November 2021, Netflix's highest close before the fall. Dividends are left out; Netflix paid none.",
            "The source adjusts the price for the split of 10 for 1 in November 2025. The amounts in these notes are in dollars of before that split.",
            "In dollars of before the split, the shares fell from $349 to $226 on 20 April 2022 and reached their low of $166 on 11 May. They closed above their record again on 20 August 2024 and ended 2024 at $891.",
        ],
        "source": "Daily closing prices on Nasdaq and of the S&P 500 via FinancialModelingPrep",
        "tabs": [
            tab("October 2021 to 2022", chart("line", "Daily closing prices", days(rebased.loc["2021-10-01":"2022-12-30"]), names, "number", 1)),
            tab("2021 to 2024", chart("line", "Weekly closing prices", days(weekly(rebased.loc["2021-01-01":"2024-12-31"])), names, "number", 1)),
        ],
    }

    # 2. paid memberships
    members = pd.DataFrame({"total": pd.Series(MEMBERS)})
    members["added"] = ADDED
    out["n22-members"] = {
        "type": "tabs",
        "title": "Netflix paid memberships",
        "subtitle": "Millions, worldwide, added in each quarter and in total at the end of it, first quarter of 2020 to fourth quarter of 2024",
        "note": [
            "A paid membership is an account that pays for streaming, so a household that uses someone else's account isn't counted. Extra members, whom an account holder can add for a fee, aren't counted either.",
            "The first quarter of 2022 includes a loss of 0.7 million memberships in Russia, where Netflix suspended its service.",
            "Netflix added 37 million memberships in 2020, 18 million in 2021, 9 million in 2022, 30 million in 2023 and 41 million in 2024. For the second quarter of 2022 it had forecast a loss of 2.0 million; it lost 1.0 million.",
        ],
        "source": LETTERS,
        "tabs": [
            tab("Added per quarter", chart("bar", "Paid memberships added", quarters(members), {"added": "Memberships added"}, "number", 2)),
            tab("Total", chart("bar", "Paid memberships", quarters(members), {"total": "Paid memberships"}, "number", 2)),
        ],
    }

    # 3. the price-to-earnings ratio
    income = statement(toolkit.get_income_statement())
    eps = income["Net Income"] / income["Weighted Average Shares Diluted"]
    trailing = eps.rolling(4).sum()
    valuation = prices.loc["2021-01-20":"2024-12-31", ["netflix"]].copy()
    valuation["eps"] = published(trailing, NETFLIX_PUBLISHED, valuation.index, True)
    valuation["pe"] = valuation["netflix"] / valuation["eps"]
    earnings = pd.DataFrame({"eps": trailing * SPLIT}).loc["2020Q4":"2024Q4"]

    # the same ratio up to December 2025, to show where it stands
    long = Toolkit(["NFLX"], api_key=key, start_date="2019-01-01", end_date="2025-12-31", quarterly=True, benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    long_prices = closes(long, {"NFLX": "netflix", "Benchmark": "index"})
    long_income = statement(long.get_income_statement())
    long_trailing = (long_income["Net Income"] / long_income["Weighted Average Shares Diluted"]).rolling(4).sum()
    long_valuation = long_prices.loc["2021-01-20":"2025-12-31", ["netflix"]].copy()
    long_valuation["eps"] = published(long_trailing, NETFLIX_PUBLISHED, long_valuation.index, True)
    long_valuation["pe"] = long_valuation["netflix"] / long_valuation["eps"]
    out["n22-multiple"] = {
        "type": "tabs",
        "title": "Netflix's price-to-earnings ratio and earnings per share",
        "subtitle": "Share price divided by the earnings per share of the last four published quarters, weekly, 20 January 2021 to 31 December 2024 and, in the third tab, to 31 December 2025; diluted earnings per share over four quarters in dollars, fourth quarter of 2020 to fourth quarter of 2024",
        "note": [
            "The ratio uses only the quarters that had been published on the day, so it steps when Netflix reports. Earnings per share are net income divided by the diluted number of shares, in dollars of before the split of 2025.",
            "Net income includes gains and losses on Netflix's debt in euros, such as a gain of $162 million in the first quarter of 2022.",
            "From 17 November 2021 to 11 May 2022 the ratio went from 62 to 15 while earnings per share went from $11.09 to $11.02, so more than 99% of the fall came from the ratio; on 20 April 2022 alone it went from 31 to 21. Earnings per share later fell to $9.31 over the four quarters to March 2023. Of the rise from the low to the end of 2024, 72% came from the ratio and 28% from earnings per share. Over the four quarters to September 2025 earnings per share were $23.94.",
        ],
        "source": "Daily closing prices on Nasdaq and Netflix's quarterly statements via FinancialModelingPrep",
        "tabs": [
            tab("Price-to-earnings ratio", chart("line", "Price-to-earnings ratio", days(weekly(valuation)), {"pe": "Price-to-earnings ratio"}, "multiple", 1)),
            tab("Earnings per share", chart("bar", "Earnings per share over four quarters", quarters(earnings), {"eps": "Earnings per share"}, "price", 2)),
            tab("Ratio, 2021 to 2025", chart("line", "Price-to-earnings ratio, 2021 to 2025", days(weekly(long_valuation)), {"pe": "Price-to-earnings ratio"}, "multiple", 1)),
        ],
    }

    # 4. growth, margin and cash
    cash_flow = statement(toolkit.get_cash_flow_statement()) / 1e9
    accounts = pd.DataFrame({"growth": income["Revenue"].pct_change(4), "margin": income["Operating Income"] / income["Revenue"]}).loc["2020Q1":"2024Q4"]
    per_year = lambda s: s.groupby(s.index.str[:4]).sum()  # noqa: E731
    cash = pd.DataFrame({"fcf": per_year(cash_flow["Free Cash Flow"]), "bought": per_year(cash_flow["Common Stock Purchased"]).abs()}).loc["2019":"2024"]
    out["n22-growth"] = {
        "type": "tabs",
        "title": "Netflix's revenue growth, operating margin and free cash flow",
        "subtitle": "Revenue against the same quarter a year earlier and operating income as a share of revenue, first quarter of 2020 to fourth quarter of 2024; free cash flow and shares bought back in billions of dollars per year, 2019 to 2024",
        "note": [
            "Growth is in reported dollars. In the fourth quarter of 2022 revenue grew 1.9% in dollars and 10% at constant exchange rates, according to Netflix.",
            "The fourth quarter has a lower margin in every year because Netflix releases more and markets more in it. Free cash flow is the cash from operations minus capital spending. Netflix's own figure for 2021 is $27 million lower because it also deducts the change in other assets.",
            "The strikes of writers and actors in 2023 held back about $1 billion of spending on content, which lifted that year's free cash flow.",
        ],
        "source": "Netflix quarterly statements via FinancialModelingPrep",
        "tabs": [
            tab("Revenue growth", chart("bar", "Revenue growth", quarters(accounts), {"growth": "Revenue growth"}, "percent")),
            tab("Operating margin", chart("bar", "Operating margin", quarters(accounts), {"margin": "Operating margin"}, "percent")),
            tab("Free cash flow", chart("bar", "Free cash flow and share buybacks", cash, {"fcf": "Free cash flow", "bought": "Shares bought back"}, "number", 2)),
        ],
    }

    # 5. then and now: Charter
    charter = Toolkit(["CHTR"], api_key=key, start_date="2020-01-01", end_date="2025-12-31", quarterly=True, benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    c_prices = closes(charter, {"CHTR": "charter", "Benchmark": "index"})
    c_rebased = c_prices / c_prices.loc[CHARTER_PEAK] * 100
    c_income = statement(charter.get_income_statement())
    c_eps = c_income["Net Income"] / c_income["Weighted Average Shares Diluted"]
    c_trailing = c_eps.rolling(4).sum()
    c_valuation = c_prices.loc["2021-09-01":"2025-12-31", ["charter"]].copy()
    c_valuation["eps"] = published(c_trailing, CHARTER_PUBLISHED, c_valuation.index, False)
    c_valuation["pe"] = c_valuation["charter"] / c_valuation["eps"]
    out["n22-then-now"] = {
        "type": "tabs",
        "title": "Charter Communications: share price, earnings per share and price-to-earnings ratio",
        "subtitle": "Weekly closing prices, 2 September 2021 = 100; diluted earnings per share over four quarters in dollars; share price divided by the last four published quarters, September 2021 to December 2025",
        "note": [
            "Both lines in the first tab are set to 100 on 2 September 2021, Charter's highest close. Dividends are left out; Charter paid none on its common shares.",
            "Charter bought back shares in every year, which lifts the earnings per share for the same profit.",
            "Charter lost 117,000 internet customers in the second quarter of 2025, when its shares fell 18% on the day of the results, and 119,000 in the fourth. It had 30.1 million at the end of 2021 and 29.7 million at the end of 2025. Its net income over four quarters rose 32% from September 2021 to December 2025 and its diluted number of shares fell 31%. Revenue was $54.8 billion in 2025 against $55.1 billion in 2024.",
        ],
        "source": "Daily closing prices on Nasdaq and of the S&P 500, and Charter's quarterly statements, via FinancialModelingPrep",
        "tabs": [
            tab("Share price", chart("line", "Charter and the S&P 500", days(weekly(c_rebased.loc["2021-08-28":"2025-12-31"])), {"charter": "Charter", "index": "S&P 500"}, "number", 1)),
            tab("Earnings per share", chart("bar", "Earnings per share over four quarters", quarters(pd.DataFrame({"eps": c_trailing}).loc["2021Q2":"2025Q3"]), {"eps": "Earnings per share"}, "price", 2)),
            tab("Price-to-earnings ratio", chart("line", "Price-to-earnings ratio", days(weekly(c_valuation)), {"pe": "Price-to-earnings ratio"}, "multiple", 1)),
        ],
    }

    # the numbers the text uses
    n = prices["netflix"]
    dates = ["2021-11-17", "2022-01-20", "2022-01-21", "2022-04-19", "2022-04-20", "2022-05-11", "2022-12-30", "2023-12-29", "2024-08-20", "2024-12-31"]
    end = pd.Timestamp("2024-12-31")

    def split(frame, price, a, b):
        change = np.log(frame.loc[b] / frame.loc[a])
        return {"price": change[price], "eps": change["eps"] / change[price], "pe": change["pe"] / change[price]}

    c_end = pd.Timestamp("2025-12-31")
    ni = c_income["Net Income"].rolling(4).sum() / 1e9
    summary = {
        "price": {d: [round(n.loc[d] * SPLIT, 2), *rebased.loc[d].round(1).tolist()] for d in dates},
        "valuation": {d: [round(valuation.loc[d, "eps"] * SPLIT, 2), round(valuation.loc[d, "pe"], 1)] for d in dates},
        "moves": {d: n.pct_change().loc[d].round(4) for d in ["2022-01-21", "2022-04-20"]},
        "worst_day_source": [str(n.pct_change().idxmin().date())],
        "peak_low": [str(n.loc["2021":"2022"].idxmax().date()), str(n.loc["2022"].idxmin().date())],
        "above_peak": str(n.loc["2022":][n.loc["2022":] > n.loc[PEAK]].index[0].date()),
        "fall": split(valuation, "netflix", PEAK, LOW),
        "rise": split(valuation, "netflix", LOW, end),
        "day_pe": [valuation.loc[d, "pe"].round(1) for d in ["2022-01-20", "2022-01-21", "2022-04-19", "2022-04-20"]],
        "added_year": members["added"].groupby(members.index.str[:4]).sum().round(2).to_dict(),
        "accounts": accounts.round(4).to_dict(),
        "revenue_year": per_year(income["Revenue"] / 1e9).round(2).to_dict(),
        "margin_year": (per_year(income["Operating Income"]) / per_year(income["Revenue"])).round(4).to_dict(),
        "cash": cash.round(3).to_dict(),
        "low_since": str(n.loc["2019":"2022-05-10"][n.loc["2019":"2022-05-10"] <= n.loc[LOW]].index.max()),
        "charter": {d: [c_valuation.loc[d, "charter"], *c_rebased.loc[d].round(1).tolist(), round(c_valuation.loc[d, "eps"], 2), round(c_valuation.loc[d, "pe"], 1)] for d in ["2021-09-02", "2024-02-01", "2024-02-02", "2025-07-24", "2025-07-25", "2025-12-31"]},
        "charter_split": split(c_valuation, "charter", CHARTER_PEAK, c_end),
        "charter_peak": str(c_prices["charter"].idxmax().date()),
        "charter_worst": str(c_prices["charter"].pct_change().idxmin().date()),
        "charter_day": c_prices.pct_change().loc["2025-07-25"].round(4).to_dict(),
        "charter_income": [ni["2021Q2"], ni["2025Q3"]],
        "charter_shares": [c_income["Weighted Average Shares Diluted"][q] / 1e6 for q in ("2021Q2", "2025Q3")],
        "charter_revenue": per_year(c_income["Revenue"] / 1e9).round(2).to_dict(),
        "check_members": members["total"].diff().sub(members["added"]).abs().max(),
    }
    long_end = pd.Timestamp("2025-12-31")
    summary["end_of_2025"] = {
        "price_before_split": round(long_prices.loc[long_end, "netflix"] * SPLIT, 2),
        "eps": round(long_valuation.loc[long_end, "eps"] * SPLIT, 2),
        "pe": round(long_valuation.loc[long_end, "pe"], 1),
        "calendar_eps": {y: round(v * SPLIT, 2) for y, v in (long_income["Net Income"] / long_income["Weighted Average Shares Diluted"]).groupby(long_income.index.str[:4]).sum().items()},
        "price_change_2025": round(long_prices.loc[long_end, "netflix"] / long_prices.loc["2024-12-31", "netflix"] - 1, 4),
        "pe_range_2025": [round(long_valuation.loc["2025", "pe"].min(), 1), str(long_valuation.loc["2025", "pe"].idxmin().date()), round(long_valuation.loc["2025", "pe"].max(), 1), str(long_valuation.loc["2025", "pe"].idxmax().date())],
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, default=str))

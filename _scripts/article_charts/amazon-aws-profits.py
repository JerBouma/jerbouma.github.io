"""The charts of /articles/amazon-aws-profits.

Writes assets/data/article-charts/amazon-aws-profits.json and nothing else. The daily prices of
Amazon, Alphabet and the S&P 500 and Amazon's cash flow statements come through the Finance Toolkit
and need a FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY). Operating
income by segment isn't in that source, so it is taken from the segment notes of the annual reports
on Form 10-K: Amazon's for 2016, 2019, 2022, 2024 and 2025, Alphabet's for 2020, 2023 and 2024.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/amazon-aws-profits.py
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

SLUG = "amazon-aws-profits"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

YEARS = [str(year) for year in range(2014, 2025)]

# Amazon, millions of dollars, per segment
SALES = {
    "aws": [4644, 7880, 12219, 17459, 25655, 35026, 45370, 62202, 80096, 90757, 107556],
    "north": [50834, 63708, 79785, 106110, 141366, 170773, 236282, 279833, 315880, 352828, 387497],
    "international": [33510, 35418, 43983, 54297, 65866, 74723, 104412, 127787, 118007, 131200, 142906],
}
OPERATING = {
    "aws": [458, 1507, 3108, 4331, 7296, 9201, 13531, 18532, 22841, 24631, 39834],
    "north": [360, 1425, 2361, 2837, 7267, 7033, 8651, 7271, -2847, 14877, 24967],
    "international": [-640, -699, -1283, -3062, -2142, -1693, 717, -924, -7746, -2656, 3792],
}
ADDITIONS = {
    "aws": [4295, 4681, 5193, 9190, 9783, 13058, 16530, 22047, 27755, 24843, 53267],
    "north": [2833, 2485, 5132, 13200, 10749, 11752, 29889, 37397, 23682, 17529, 24348],
    "international": [767, 658, 1680, 5196, 2476, 3298, 8072, 10259, 6711, 4144, 6643],
    "corporate": [1586, 1801, 1580, 2197, 2060, 1910, 3485, 2622, 2688, 1828, 1494],
}
DEPRECIATION_AWS = [1673, 2576, 3461, 4524, 6095, 8158, 7603, 10653, 9876, 12531, 13320]
CONSOLIDATED_SALES = [88988, 107006, 135987, 177866, 232887, 280522, 386064, 469822, 513983, 574785, 637959]
CONSOLIDATED_OPERATING = [178, 2233, 4186, 4106, 12421, 14541, 22899, 24879, 12248, 36852, 68593]
CONSOLIDATED_ADDITIONS = [9481, 9625, 13585, 29783, 25068, 30018, 57976, 72325, 60836, 48344, 85752]

# Amazon in 2025, millions of dollars, only used by the longer tab of the segments chart
SALES_2025 = {"aws": 128725, "north": 426305, "international": 161894}
OPERATING_2025 = {"aws": 45606, "north": 29619, "international": 4750}
CONSOLIDATED_SALES_2025, CONSOLIDATED_OPERATING_2025 = 716924, 79975

# Alphabet's Google Cloud, millions of dollars, 2018 to 2024
CLOUD_YEARS = [str(year) for year in range(2018, 2025)]
CLOUD_SALES = [5838, 8918, 13059, 19206, 26280, 33088, 43229]
CLOUD_OPERATING = [-4348, -4645, -5607, -2282, -1922, 1716, 6112]
ALPHABET_OPERATING = [27524, 34231, 41224, 78714, 74842, 84293, 112390]

PRICES = "Daily closing prices on Nasdaq and of the S&P 500 via FinancialModelingPrep"
NOTES = "Amazon annual reports on Form 10-K for 2016, 2019, 2022 and 2024, segment information"

DISCLOSED = pd.Timestamp("2015-04-23")  # last close before the first results with AWS as a segment
NEXT_DAY = pd.Timestamp("2015-04-24")
END = pd.Timestamp("2024-12-31")
CLOUD_DISCLOSED = pd.Timestamp("2021-02-02")  # last close before Alphabet's first operating loss for Google Cloud
CLOUD_NEXT_DAY = pd.Timestamp("2021-02-03")


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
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


def weekly(frame):
    frame = frame.groupby(frame.index.to_period("W-FRI")).tail(1).copy()
    frame.index = [str(d.date()) for d in frame.index]
    return frame


def closes(toolkit, names) -> pd.DataFrame:
    prices = toolkit.get_historical_data()["Close"].astype(float).rename(columns=names).dropna()
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    sales, operating, additions = (pd.DataFrame(d, index=YEARS) for d in (SALES, OPERATING, ADDITIONS))
    total_sales, total_operating = (pd.Series(d, index=YEARS) for d in (CONSOLIDATED_SALES, CONSOLIDATED_OPERATING))
    assert (sales.sum(axis=1) == total_sales).all()
    assert (operating.sum(axis=1) == total_operating).all()
    assert additions.sum(axis=1).tolist() == CONSOLIDATED_ADDITIONS

    amazon = Toolkit(["AMZN"], api_key=key, start_date="2014-01-01", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

    # 1. the share price around the first results with AWS as a segment, and to the end of 2024
    prices = closes(amazon, {"AMZN": "amzn", "Benchmark": "index"})
    rebased = prices / prices.loc[DISCLOSED] * 100
    around = rebased.loc["2015-01-01":"2015-12-31"].copy()
    around.index = [str(d.date()) for d in around.index]
    out["aws-price"] = {
        "type": "tabs",
        "title": "Share price of Amazon and the S&P 500",
        "subtitle": "Closing prices, 23 April 2015 = 100, daily for 2015 and weekly from January 2014 to December 2024",
        "note": [
            "Both lines are set to 100 on 23 April 2015. Amazon published its results for the first quarter of 2015 after the close of that day, so the first price that reflects them is the close of 24 April.",
            "Prices are adjusted for Amazon's 20-for-1 share split of June 2022 and leave out dividends, which Amazon didn't pay in these years. The S&P 500 is a price index.",
            "At the end of 2015 Amazon was 73% above its close of 23 April 2015 and the S&P 500 3% below it. At the end of 2024 Amazon was at 11.3 times that close and the S&P 500 at 2.8 times, or 28% and 11% a year.",
        ],
        "source": PRICES,
        "tabs": [
            tab("2015", chart("line", "Amazon and the S&P 500 in 2015", around, {"amzn": "Amazon", "index": "S&P 500"}, "number", 1)),
            tab("2014 to 2024", chart("line", "Amazon and the S&P 500", weekly(rebased.loc[:END]), {"amzn": "Amazon", "index": "S&P 500"}, "number", 1)),
        ],
    }

    # 2. operating income by segment, and AWS's share of sales and of operating income
    shares = pd.DataFrame({"sales": sales["aws"] / total_sales, "operating": operating["aws"] / total_operating})
    assert sum(SALES_2025.values()) == CONSOLIDATED_SALES_2025
    assert sum(OPERATING_2025.values()) == CONSOLIDATED_OPERATING_2025
    longer = shares.copy()
    longer.loc["2025"] = [SALES_2025["aws"] / CONSOLIDATED_SALES_2025, OPERATING_2025["aws"] / CONSOLIDATED_OPERATING_2025]
    share_names = {"operating": "Share of operating income", "sales": "Share of revenue"}
    out["aws-segments"] = {
        "type": "tabs",
        "title": "Amazon's operating income by segment",
        "subtitle": "Per year, 2014 to 2024, in billions of dollars; AWS as a percentage of Amazon's revenue and operating income, 2015 to 2024 and, in the third tab, to 2025",
        "note": [
            "Segment operating income is after stock-based compensation and other operating expense. Amazon reported it before those costs in 2015, so the figures of its first releases are higher than the ones here: $1.86 billion instead of $1.51 billion for 2015.",
            "AWS is more than 100% of operating income when the other two segments lose money together, as in 2017 and 2022. The second and third tabs start in 2015, because operating income in 2014 was only $178 million and AWS was 2.6 times that.",
        ],
        "source": "Amazon annual reports on Form 10-K for 2016, 2019, 2022, 2024 and 2025, segment information",
        "tabs": [
            tab("Operating income", chart("bar", "Operating income by segment", operating / 1e3, {"aws": "AWS", "north": "North America", "international": "International"}, "number", 2, stack=True)),
            tab("AWS's share to 2024", chart("line", "AWS as a share of Amazon, 2015 to 2024", shares.loc["2015":], share_names, "percent", 4)),
            tab("AWS's share to 2025", chart("line", "AWS as a share of Amazon, 2015 to 2025", longer.loc["2015":], share_names, "percent", 4)),
        ],
    }

    # 3. operating margin of AWS and of the rest of Amazon, and revenue
    rest_sales = sales["north"] + sales["international"]
    rest_operating = operating["north"] + operating["international"]
    margins = pd.DataFrame({"aws": operating["aws"] / sales["aws"], "rest": rest_operating / rest_sales, "group": total_operating / total_sales})
    revenue = pd.DataFrame({"aws": sales["aws"], "rest": rest_sales}) / 1e3
    out["aws-margins"] = {
        "type": "tabs",
        "title": "Operating margin of AWS and of the rest of Amazon",
        "subtitle": "Operating income as a percentage of revenue and revenue in billions of dollars, per year, 2014 to 2024",
        "note": [
            "The rest of Amazon is the North America and International segments added together: the online and physical stores, the services to other sellers, subscriptions and advertising. Amazon doesn't report operating income for those activities separately.",
            "Amazon assumed a longer life for its servers from 2020, 2022 and 2024, which spreads their cost over more years and lowers depreciation in those years. Most of that lands in AWS.",
        ],
        "source": NOTES,
        "tabs": [
            tab("Operating margin", chart("line", "Operating margin", margins, {"aws": "AWS", "rest": "Rest of Amazon"}, "percent", 4)),
            tab("Revenue", chart("bar", "Revenue", revenue, {"aws": "AWS", "rest": "Rest of Amazon"}, "number", 2, stack=True)),
        ],
    }

    # 4. additions to property and equipment by segment, and the group's cash flow
    flow = amazon.get_cash_flow_statement().T.astype(float)
    flow.index = flow.index.astype(str)
    cash = pd.DataFrame({"operations": flow["Cash Flow from Operations"], "capex": -flow["Capital Expenditure"]}).loc["2014":"2024"] / 1e9
    invested = pd.DataFrame({"aws": additions["aws"], "rest": additions["north"] + additions["international"], "corporate": additions["corporate"]}) / 1e3
    out["aws-capex"] = {
        "type": "tabs",
        "title": "Amazon's investment by segment, and its cash flow",
        "subtitle": "Additions to property and equipment per segment, and cash from operations and capital expenditure of the group, per year, 2014 to 2024, in billions of dollars",
        "note": [
            "Additions to property and equipment include what Amazon leases under finance leases, which was most of AWS's additions until 2019 and almost nothing in 2024. They are counted when an asset is added, not when it is paid for, so they differ from the capital expenditure in the second tab.",
            "The rest of Amazon is the North America and International segments, and corporate is what Amazon doesn't assign to a segment.",
            "Capital expenditure is the cash paid for property and equipment, before the proceeds from sales and incentives.",
        ],
        "source": NOTES + "; cash flow statements via FinancialModelingPrep",
        "tabs": [
            tab("By segment", chart("bar", "Additions to property and equipment", invested, {"aws": "AWS", "rest": "Rest of Amazon", "corporate": "Corporate"}, "number", 2, stack=True)),
            tab("Cash flow", chart("line", "Cash from operations and capital expenditure", cash, {"operations": "Cash from operations", "capex": "Capital expenditure"}, "number", 2)),
        ],
    }

    # 5. then and now: Alphabet after it first reported an operating result for Google Cloud
    alphabet = Toolkit(["GOOGL"], api_key=key, start_date="2020-06-01", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    g_prices = closes(alphabet, {"GOOGL": "googl", "Benchmark": "index"})
    g_rebased = g_prices / g_prices.loc[CLOUD_DISCLOSED] * 100
    cloud = pd.DataFrame({"sales": CLOUD_SALES, "operating": CLOUD_OPERATING, "group": ALPHABET_OPERATING}, index=CLOUD_YEARS)
    out["aws-then-now"] = {
        "type": "tabs",
        "title": "Google Cloud's operating income, and Alphabet's share price",
        "subtitle": "Operating income per year, 2018 to 2024, in billions of dollars; weekly closing prices, 2 February 2021 = 100, June 2020 to December 2024",
        "note": [
            "Alphabet changed how it divides shared costs over its segments in 2023 and recast 2021 and 2022, which made the cloud loss of 2021 $2.3 billion instead of the $3.1 billion first reported. The years 2018 to 2020 are as first reported, so they don't compare exactly with the later ones.",
            "Both lines in the second tab are set to 100 on 2 February 2021. Alphabet published its results after the close of that day. The price is that of the class A shares, without dividends, and the S&P 500 is a price index.",
        ],
        "source": "Alphabet annual reports on Form 10-K for 2020, 2023 and 2024; daily closing prices via FinancialModelingPrep",
        "tabs": [
            tab("Google Cloud", chart("bar", "Operating income of Google Cloud", cloud / 1e3, {"operating": "Operating income"}, "number", 2)),
            tab("Share price", chart("line", "Alphabet and the S&P 500", weekly(g_rebased.loc[:END]), {"googl": "Alphabet", "index": "S&P 500"}, "number", 1)),
        ],
    }

    # the numbers the text uses
    contribution = pd.DataFrame({"aws": operating["aws"] / total_sales, "rest": rest_operating / total_sales}) * 100
    years = (END - DISCLOSED).days / 365.25
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "close": {str(d.date()): prices.loc[d].round(2).to_dict() for d in (DISCLOSED, NEXT_DAY, END)},
        "day": (prices.loc[NEXT_DAY] / prices.loc[DISCLOSED] - 1).round(4).to_dict(),
        "biggest_days_2014_2024": prices["amzn"].pct_change().nlargest(5).round(4).rename(lambda d: str(d.date())).to_dict(),
        "end_2015": rebased.loc["2015-12-31"].round(1).to_dict(),
        "end": rebased.loc[END].round(1).to_dict(),
        "cagr": ((prices.loc[END] / prices.loc[DISCLOSED]) ** (1 / years) - 1).round(4).to_dict(),
        "low_2022": [str(prices.loc["2022", "amzn"].idxmin().date()), round(rebased.loc["2022", "amzn"].min(), 1), round(prices.loc["2022", "amzn"].min() / prices.loc["2021", "amzn"].max() - 1, 4)],
        "sum_operating": operating.sum().to_dict(),
        "sum_total": int(total_operating.sum()),
        "aws_share_of_sum": round(operating["aws"].sum() / total_operating.sum(), 4),
        "aws_share_of_sales_sum": round(sales["aws"].sum() / total_sales.sum(), 4),
        "share_to_2023": round(operating["aws"].loc[:"2023"].sum() / total_operating.loc[:"2023"].sum(), 4),
        "rest_operating": rest_operating.to_dict(),
        "shares": (shares * 100).round(1).to_dict(),
        "margins": (margins * 100).round(1).to_dict(),
        "rest_margin_sum": round(rest_operating.sum() / rest_sales.sum() * 100, 2),
        "aws_margin_sum": round(operating["aws"].sum() / sales["aws"].sum() * 100, 2),
        "aws_growth": round(sales["aws"].loc["2024"] / sales["aws"].loc["2014"], 2),
        "rest_growth": round(rest_sales.loc["2024"] / rest_sales.loc["2014"], 2),
        "contribution": contribution.round(2).to_dict(),
        "margin_2024_before_life_change": round((39834 - 3200) / 107556 * 100, 1),
        "additions_sum": additions.sum().to_dict(),
        "additions_share": round(additions["aws"].sum() / additions.sum().sum(), 4),
        "additions_share_by_year": (additions["aws"] / additions.sum(axis=1) * 100).round(1).to_dict(),
        "aws_additions_to_sales": (additions["aws"] / sales["aws"] * 100).round(1).to_dict(),
        "aws_operating_before_depreciation_minus_additions": (operating["aws"] + pd.Series(DEPRECIATION_AWS, index=YEARS) - additions["aws"]).to_dict(),
        "cash": cash.round(1).to_dict(),
        "cloud_margin": (cloud["operating"] / cloud["sales"] * 100).round(1).to_dict(),
        "cloud_share": (cloud["operating"] / cloud["group"] * 100).round(1).to_dict(),
        "cloud_sum_losses": int(cloud["operating"].loc["2018":"2022"].sum()),
        "googl_close": {str(d.date()): g_prices.loc[d].round(2).to_dict() for d in (CLOUD_DISCLOSED, CLOUD_NEXT_DAY, END)},
        "googl_day": (g_prices.loc[CLOUD_NEXT_DAY] / g_prices.loc[CLOUD_DISCLOSED] - 1).round(4).to_dict(),
        "googl_end": g_rebased.loc[END].round(1).to_dict(),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=None, default=str).replace("}, ", "},\n"))

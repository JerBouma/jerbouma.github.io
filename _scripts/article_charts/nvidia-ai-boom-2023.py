"""The charts of /articles/nvidia-ai-boom-2023.

Writes assets/data/article-charts/nvidia-ai-boom-2023.json and nothing else. Prices, statements and
segment revenue come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

The quarters of the Toolkit follow the calendar: 2023Q1 is Nvidia's quarter to 30 April 2023. The
segment table labels that same quarter 2023Q2, so it is moved back by one quarter here and checked
against total revenue.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nvidia-ai-boom-2023.py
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

SLUG = "nvidia-ai-boom-2023"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
ARM_2022 = 1.353  # billions of dollars, write-off of the prepayment for Arm in the quarter to 1 May 2022
MONTHS = {1: "Apr", 2: "Jul", 3: "Oct", 4: "Jan"}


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
    return frame.T.astype(float)


def month(period) -> str:
    """The month in which Nvidia's quarter ends: 2023Q1 is Apr 2023, 2023Q4 is Jan 2024."""
    return f"{MONTHS[period.quarter]} {period.year + (period.quarter == 4)}"


def named(frame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = [month(p) for p in frame.index]
    return frame


def weekly(frame) -> pd.DataFrame:
    return frame.groupby(pd.to_datetime(frame.index).to_period("W-FRI")).tail(1)


def charts() -> tuple[dict, dict]:
    out = {}
    common = {"api_key": os.environ["FINANCIAL_MODELING_PREP_KEY"], "enforce_source": "FinancialModelingPrep"}

    nvidia = Toolkit(["NVDA"], start_date="2021-01-01", end_date="2026-01-31", quarterly=True, **common)
    income = statement(nvidia.get_income_statement())
    segments = statement(nvidia.get_revenue_product_segmentation()) / 1e9
    segments.index = segments.index - 1
    quarters = income.loc["2022Q1":"2025Q4"].index
    segments = segments.loc[quarters]
    revenue = income["Revenue"] / 1e9
    assert len(quarters) == 16 and (segments.sum(axis=1) - revenue.loc[quarters]).abs().max() < 0.01

    # 1. revenue per segment
    split = pd.DataFrame(
        {
            "data": segments["Data Center"],
            "gaming": segments["Gaming"],
            "other": segments[["Automotive", "OEM And Other", "Professional Visualization"]].sum(axis=1),
        }
    )
    split_names = {"data": "Data centre", "gaming": "Gaming", "other": "Other"}
    out["nai-segments"] = {
        "type": "tabs",
        "title": "Nvidia's revenue per segment",
        "subtitle": "Billions of dollars per quarter; quarters to April 2022 to January 2025 in the first tab and to January 2026 in the second",
        "note": [
            "Nvidia's quarters end on the last Sunday of April, July, October and January. The months on the axis are those end dates, so the quarter of the outlook of 24 May 2023 is the one to July 2023.",
            "Data centre includes the networking equipment that is sold with the chips. Other is professional visualisation, automotive and sales to computer makers.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            tab("2022 to January 2025", chart("bar", "Revenue per segment", named(split.loc[:"2024Q4"]), split_names, "number", 3, stack=True)),
            tab("2022 to January 2026", chart("bar", "Revenue per segment", named(split), split_names, "number", 3, stack=True)),
        ],
    }

    # 2. gross margin, operating expenses and operating margin
    margins = pd.DataFrame(
        {
            "gross": income["Gross Profit"] / income["Revenue"],
            "operating": income["Operating Income"] / income["Revenue"],
            "expenses": income["Operating Expenses"] / income["Revenue"],
        }
    ).loc[quarters]
    out["nai-margin"] = {
        "type": "tabs",
        "title": "Nvidia's margins and operating expenses",
        "subtitle": "Share of revenue per quarter, quarters ending April 2022 to January 2026",
        "note": [
            "The gross margin is what is left of revenue after the cost of the chips. The operating margin also takes off research, marketing and administration.",
            "The quarter to April 2022 has a write-off of $1.35 billion in operating expenses for the cancelled purchase of Arm. The quarter to July 2022 has about $1.32 billion of charges, mostly for unsold stock, and the quarter to April 2025 has $4.5 billion of such charges for the H20 chip after the export rules for China changed.",
        ],
        "source": "Company filings via FinancialModelingPrep; Nvidia's quarterly reports for the notes",
        "tabs": [
            tab("Margins", chart("line", "Gross and operating margin", named(margins), {"gross": "Gross margin", "operating": "Operating margin"}, "percent")),
            tab("Operating expenses", chart("bar", "Operating expenses as a share of revenue", named(margins), {"expenses": "Operating expenses"}, "percent")),
        ],
    }

    # 3. share price against earnings per share
    earnings = income["EPS Diluted"].rolling(4).sum()
    value = statement(nvidia.models.get_enterprise_value_breakdown())
    worth = pd.DataFrame({"price": value["Share Price"], "eps": earnings, "cap": value["Market Capitalization"] / 1e12})
    worth["pe"] = worth["price"] / worth["eps"]
    worth = worth.loc["2021Q4":"2025Q4"]
    indexed = (worth[["price", "eps"]] / worth.loc["2023Q1", ["price", "eps"]] * 100).loc["2023Q1":]
    out["nai-price"] = {
        "type": "tabs",
        "title": "Nvidia's share price, earnings and market value",
        "subtitle": "Share price and earnings per share with the end of April 2023 = 100; price-to-earnings ratio; market value in trillions of dollars; at the end of each quarter to January 2026",
        "note": [
            "Earnings per share are the diluted earnings reported for the last four quarters together, under the American accounting rules. The price is the close on the last trading day of Nvidia's quarter, which is a few weeks before the results of that quarter are published.",
            "Prices and earnings per share are adjusted for the share splits of July 2021 and June 2024 and leave out dividends. Market value is the price times the average number of diluted shares of the quarter.",
        ],
        "source": "Company filings and daily prices via FinancialModelingPrep, data to 25 January 2026",
        "tabs": [
            tab("Price and earnings", chart("line", "Share price and earnings per share", named(indexed), {"price": "Share price", "eps": "Earnings per share"}, "number", 1)),
            tab("Price-to-earnings", chart("line", "Price-to-earnings ratio", named(worth), {"pe": "Price-to-earnings ratio"}, "multiple", 1)),
            tab("Market value", chart("bar", "Market value", named(worth), {"cap": "Market value"}, "number", 3)),
        ],
    }

    # 4. the investments of four large customers
    buyers = {"AMZN": "Amazon", "MSFT": "Microsoft", "GOOGL": "Alphabet", "META": "Meta"}
    cloud = Toolkit(list(buyers), start_date="2021-01-01", end_date="2025-12-31", quarterly=True, **common)
    capex = -cloud.get_cash_flow_statement().xs("Capital Expenditure", level=1).T.astype(float) / 1e9
    yearly = capex.groupby(capex.index.year).sum()
    against = pd.DataFrame({"capex": capex.sum(axis=1), "data": segments["Data Center"]}).loc["2022Q1":"2025Q4"]
    out["nai-capex"] = {
        "type": "tabs",
        "title": "Capital expenditure of Amazon, Microsoft, Alphabet and Meta",
        "subtitle": "Billions of dollars per calendar year, 2021 to 2025, and per quarter next to Nvidia's data centre revenue, 2022 to 2025",
        "note": [
            "Capital expenditure is the purchase of property and equipment in the cash flow statement. It includes buildings and, for Amazon, warehouses, and it leaves out equipment that is leased.",
            "Microsoft's fiscal year ends in June, so its quarters are added up to calendar years. Nvidia's quarters end about four weeks after those of the four companies.",
        ],
        "source": "Company filings via FinancialModelingPrep, data to 31 December 2025 (Nvidia to 25 January 2026)",
        "tabs": [
            tab("Per company", chart("bar", "Capital expenditure per year", yearly, buyers, "number", 3, stack=True)),
            tab("Against Nvidia", chart("line", "Capital expenditure and Nvidia's data centre revenue", against, {"capex": "The four companies", "data": "Nvidia data centres"}, "number", 3)),
        ],
    }

    # 5. then and now: Super Micro
    both = Toolkit(["SMCI", "NVDA"], start_date="2020-01-01", end_date="2026-01-31", **common)
    statements = both.get_income_statement()
    server, chips = statement(statements.loc["SMCI"]), statement(statements.loc["NVDA"])
    server.index, chips.index = server.index.astype(str), chips.index.astype(str)
    server, chips = server.loc["2021":"2025"], chips.loc["2020":"2025"]
    supermicro = pd.DataFrame({"revenue": server["Revenue"] / 1e9, "margin": server["Gross Profit"] / server["Revenue"], "net": server["Net Income"] / 1e9})
    prices = Toolkit(["SMCI", "NVDA"], start_date="2023-05-01", end_date="2025-12-31", benchmark_ticker="^GSPC", **common)
    close = prices.get_historical_data()["Close"].astype(float).rename(columns={"Benchmark": "SP500"}).dropna()
    close.index = close.index.astype(str)
    rebased = weekly((close / close.loc["2023-05-24"] * 100).loc["2023-05-24":])
    out["nai-then-now"] = {
        "type": "tabs",
        "title": "Super Micro's revenue, gross margin and share price",
        "subtitle": "Billions of dollars and gross profit as a share of revenue per fiscal year to the end of June, 2021 to 2025; weekly closing prices, 24 May 2023 = 100, to 31 December 2025",
        "note": [
            "Super Micro's fiscal year ends on 30 June, so fiscal 2024 ran from July 2023 to June 2024.",
            "Prices are adjusted for the share splits of both companies in 2024 and leave out dividends.",
        ],
        "source": "Company filings and daily prices via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("Revenue", chart("bar", "Revenue", supermicro, {"revenue": "Revenue"}, "number", 3)),
            tab("Gross margin", chart("line", "Gross margin", supermicro, {"margin": "Gross margin"}, "percent")),
            tab("Share price", chart("line", "Super Micro and Nvidia", rebased, {"SMCI": "Super Micro", "NVDA": "Nvidia"}, "number", 1)),
        ],
    }

    annual = pd.DataFrame({c: chips[c] / 1e9 for c in ["Revenue", "Cost of Goods Sold", "Gross Profit", "Operating Expenses", "Research and Development Expenses", "Operating Income", "Net Income"]})
    share = annual.div(annual["Revenue"], axis=0)
    daily = close.pct_change()
    data_year = segments["Data Center"].groupby(segments.index.year).sum()
    summary = {
        "segments": split.round(2).to_dict("index"),
        "data_year": data_year.to_dict(),
        "data_share": (split["data"] / split.sum(axis=1)).round(3).to_dict(),
        "margins": margins.round(4).to_dict("index"),
        "annual": annual.round(2).to_dict("index"),
        "share": share.round(4).to_dict("index"),
        "opex_2022_without_arm": (annual.loc["2022", "Operating Expenses"] - ARM_2022) / annual.loc["2022", "Revenue"],
        "worth": worth.round(3).to_dict("index"),
        "indexed": indexed.round(1).to_dict("index"),
        "capex": yearly.assign(total=yearly.sum(axis=1)).round(1).to_dict("index"),
        "against": against.round(1).to_dict("index"),
        "supermicro": supermicro.round(4).to_dict("index"),
        "day": daily.loc[["2023-05-25", "2024-08-07", "2024-10-30"]].round(4).to_dict("index"),
        "close": close.loc[["2023-05-24", "2024-03-13", "2024-12-31", "2025-12-31"]].to_dict("index"),
        "peak": close.idxmax().to_dict(),
    }
    return out, {k: {str(a): b for a, b in v.items()} if isinstance(v, dict) else v for k, v in summary.items()}


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    for key, value in numbers.items():
        print(key)
        for row in value.items() if isinstance(value, dict) else [value]:
            print("  ", row)

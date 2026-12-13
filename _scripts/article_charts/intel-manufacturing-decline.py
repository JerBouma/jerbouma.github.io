"""The charts of /articles/intel-manufacturing-decline.

Writes assets/data/article-charts/intel-manufacturing-decline.json and nothing else. Prices and
statements of Intel, TSMC, AMD and Wolfspeed come through the Finance Toolkit and need a
FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY). The change in useful
life (2023) and the charges on factories (2024) are in Intel's Form 10-K for 2024.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/intel-manufacturing-decline.py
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

SLUG = "intel-manufacturing-decline"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
USEFUL_LIFE_2023, CHARGES_2024 = 2.5, 3.3  # billions of dollars, Intel's Form 10-K for 2024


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


def weekly(frame) -> pd.DataFrame:
    return frame.groupby(pd.to_datetime(frame.index).to_period("W-FRI")).tail(1)


def charts() -> tuple[dict, dict]:
    out = {}
    common = {"api_key": os.environ["FINANCIAL_MODELING_PREP_KEY"], "enforce_source": "FinancialModelingPrep"}

    intel = Toolkit(["INTC"], start_date="2010-01-01", end_date="2025-12-31", **common)
    income = statement(intel.get_income_statement()) / 1e9
    cash = statement(intel.get_cash_flow_statement()) / 1e9

    # 1. operating income and revenue
    out["ims-results"] = {
        "type": "tabs",
        "title": "Intel's operating income and revenue",
        "subtitle": "Billions of dollars per fiscal year, 2010 to 2025",
        "note": [
            "Operating income is what is left of revenue after the cost of making the chips, research, marketing and restructuring, before interest and tax. For 2024 it includes $7.0 billion of restructuring and other charges.",
            "Intel's fiscal year ends on the last Saturday of December.",
        ],
        "source": "Company statements via FinancialModelingPrep",
        "tabs": [
            tab("Operating income", chart("bar", "Operating income", income, {"Operating Income": "Operating income"}, "number", 3)),
            tab("Revenue", chart("bar", "Revenue", income, {"Revenue": "Revenue"}, "number", 3)),
        ],
    }

    # 2. share prices
    prices = Toolkit(["INTC", "AMD", "TSM"], start_date="2015-07-01", end_date="2025-12-31", benchmark_ticker="^GSPC", **common)
    close = prices.get_historical_data()["Close"].astype(float).rename(columns={"Benchmark": "SP500"}).dropna()
    close.index = close.index.astype(str)
    ten_years = weekly((close / close.loc["2015-07-15"] * 100).loc["2015-07-15":])
    after_2020 = weekly((close / close.loc["2020-07-23"] * 100).loc["2020-07-23":])
    out["ims-price"] = {
        "type": "tabs",
        "title": "Share prices of Intel, the S&P 500, AMD and TSMC",
        "subtitle": "Weekly closing prices; 15 July 2015 = 100 in the first tab, 23 July 2020 = 100 in the second, both to 31 December 2025",
        "note": [
            "15 July 2015 is the last close before the market could react to the first delay of 10 nanometer, and 23 July 2020 the last one before the delay of 7 nanometer. Intel publishes its results after the market closes.",
            "Prices are adjusted for share splits and leave out dividends. TSMC is its New York listing, in dollars.",
        ],
        "source": "Daily prices via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("2015 to 2025", chart("line", "Intel and the S&P 500", ten_years, {"INTC": "Intel", "SP500": "S&P 500"}, "number", 1)),
            tab("From July 2020", chart("line", "Intel, AMD and TSMC", after_2020, {"INTC": "Intel", "AMD": "AMD", "TSM": "TSMC"}, "number", 1)),
        ],
    }

    # 3. gross margin
    both = Toolkit(["INTC", "TSM"], start_date="2010-01-01", end_date="2025-12-31", **common)
    margin = statement(both.ratios.get_gross_margin().loc[["INTC", "TSM"]])
    costs = pd.DataFrame({"revenue": income["Revenue"], "cost": income["Cost of Goods Sold"]})
    out["ims-margin"] = {
        "type": "tabs",
        "title": "Gross margin, revenue and cost of sales",
        "subtitle": "Gross profit as a share of revenue, Intel and TSMC, and Intel's revenue and cost of sales in billions of dollars, per year, 2010 to 2025",
        "note": [
            "From January 2023 Intel writes off certain machines over eight years instead of five. It estimated that this added about $2.5 billion to the gross profit of 2023, which is 4.6 percentage points of margin.",
            "The cost of sales for 2024 includes $3.3 billion of charges on factories and machines, mostly for Intel 7. That is 6.2 percentage points of margin.",
            "TSMC is a contract manufacturer and doesn't design its own chips, so the two levels are not fully comparable. The direction is.",
        ],
        "source": "Company statements via FinancialModelingPrep; Intel Form 10-K for 2024 for the notes",
        "tabs": [
            tab("Gross margin", chart("line", "Gross margin", margin, {"INTC": "Intel", "TSM": "TSMC"}, "percent")),
            tab("Revenue and cost", chart("line", "Intel's revenue and cost of sales", costs, {"revenue": "Revenue", "cost": "Cost of sales"}, "number", 3)),
        ],
    }

    # 4. capital expenditure, free cash flow and what went to shareholders
    money = pd.DataFrame(
        {
            "capex": -cash["Capital Expenditure"],
            "free": cash["Free Cash Flow"],
            "buybacks": -cash["Common Stock Purchased"],
            "dividends": -cash["Dividends Paid"],
        }
    )
    out["ims-capex"] = {
        "type": "tabs",
        "title": "Intel's factories, free cash flow and shareholders",
        "subtitle": "Billions of dollars per fiscal year, 2010 to 2025",
        "note": [
            "Capital expenditure is the line additions to property, plant and equipment of the cash flow statement. Free cash flow is the cash from operations minus that amount.",
            "Intel's own adjusted free cash flow is less negative, because it also counts government incentives and the money that partners pay towards the factories.",
        ],
        "source": "Company statements via FinancialModelingPrep",
        "tabs": [
            tab("Investment and cash flow", chart("bar", "Capital expenditure and free cash flow", money, {"capex": "Capital expenditure", "free": "Free cash flow"}, "number", 3)),
            tab("Shareholders", chart("bar", "Share buybacks and dividends", money, {"buybacks": "Buybacks", "dividends": "Dividends"}, "number", 3, stack=True)),
        ],
    }

    # 5. then and now: Wolfspeed
    wolf = Toolkit(["WOLF"], start_date="2020-01-01", end_date="2025-12-31", **common)
    w_income = statement(wolf.get_income_statement()) / 1e9
    w_cash = statement(wolf.get_cash_flow_statement()) / 1e9
    w_debt = statement(wolf.get_balance_sheet_statement())["Total Debt"] / 1e9
    wolfspeed = pd.DataFrame(
        {
            "revenue": w_income["Revenue"],
            "capex": -w_cash["Capital Expenditure"],
            "margin": w_income["Gross Profit"] / w_income["Revenue"],
        }
    )
    out["ims-then-now"] = {
        "type": "tabs",
        "title": "Wolfspeed's revenue, investment and gross margin",
        "subtitle": "Billions of dollars and gross profit as a share of revenue, per fiscal year to the end of June, 2020 to 2025",
        "note": [
            "Fiscal 2025 ran from 1 July 2024 to 29 June 2025, so it ends the day before Wolfspeed filed for Chapter 11.",
            "The gross margin includes the cost of factory space that stood unused, $105 million in fiscal 2025 according to Wolfspeed. That is 14 percentage points of revenue.",
        ],
        "source": "Company statements via FinancialModelingPrep; Wolfspeed results for fiscal 2025 for the notes",
        "tabs": [
            tab("Revenue and investment", chart("bar", "Revenue and capital expenditure", wolfspeed, {"revenue": "Revenue", "capex": "Capital expenditure"}, "number", 3)),
            tab("Gross margin", chart("line", "Gross margin", wolfspeed, {"margin": "Gross margin"}, "percent")),
        ],
    }

    daily = close.pct_change()
    cost, sales = costs["cost"], costs["revenue"]
    span = lambda column, a, b: money.loc[a:b, column].sum()
    summary = {
        "results": income[["Revenue", "Operating Income", "Net Income", "Cost of Goods Sold"]].round(2).to_dict("index"),
        "margin": margin.round(4).to_dict("index"),
        "days": {d: daily.loc[d].round(4).to_dict() for d in ["2015-07-16", "2018-04-27", "2020-07-24", "2024-08-02"]},
        "moves": {f"{a}:{b}": (close.loc[b] / close.loc[a] - 1).round(4).to_dict() for a, b in [("2015-07-15", "2020-07-23"), ("2020-07-23", "2024-12-31"), ("2020-07-23", "2025-12-31"), ("2024-12-31", "2025-12-31")]},
        "price": close.loc[["2020-07-23", "2024-12-31", "2025-12-31"], "INTC"].to_dict(),
        "margin_2024_at_cost_of_2021": 1 - cost["2021"] / sales["2024"],
        "margin_2023_old_life": margin.loc["2023", "INTC"] - USEFUL_LIFE_2023 / sales["2023"],
        "margin_2024_without_charges": margin.loc["2024", "INTC"] + CHARGES_2024 / sales["2024"],
        "revenue_change": sales["2024"] / sales["2021"] - 1,
        "capex": [span("capex", "2015", "2020"), span("capex", "2022", "2024"), money["capex"].to_dict()],
        "free": [span("free", "2015", "2020"), span("free", "2022", "2024"), span("free", "2022", "2025")],
        "returned": [span("buybacks", "2015", "2020"), span("dividends", "2015", "2020")],
        "capex_share": (money["capex"] / sales).round(3).to_dict(),
        "wolf": wolfspeed.round(4).to_dict("index"),
        "wolf_sums": wolfspeed[["revenue", "capex"]].sum().to_dict(),
        "wolf_debt": w_debt.round(2).to_dict(),
        "wolf_net": w_income["Net Income"].round(3).to_dict(),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, default=str, indent=0))

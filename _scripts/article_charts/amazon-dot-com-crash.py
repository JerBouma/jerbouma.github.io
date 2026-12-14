"""The charts of /articles/amazon-dot-com-crash.

Writes assets/data/article-charts/amazon-dot-com-crash.json and nothing else. The daily prices of
Amazon, Zoom and the S&P 500 and the annual statements of Amazon and Zoom come through the Finance
Toolkit and need a FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/amazon-dot-com-crash.py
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

SLUG = "amazon-dot-com-crash"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

NASDAQ = "Daily closing prices on Nasdaq and of the S&P 500 via FinancialModelingPrep"
FILINGS = "Amazon annual reports via FinancialModelingPrep"
ZOOM = "Daily closing prices on Nasdaq and of the S&P 500, and Zoom annual reports, via FinancialModelingPrep"

PEAK = pd.Timestamp("1999-12-10")
ZOOM_PEAK = pd.Timestamp("2020-10-19")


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


def statement(frame, start, end) -> pd.DataFrame:
    frame = frame.T.astype(float)
    frame.index = frame.index.astype(str)
    return frame.loc[start:end]


def weekly(frame):
    frame = frame.groupby(frame.index.to_period("W-FRI")).tail(1)
    frame = frame.copy()
    frame.index = [str(d.date()) for d in frame.index]
    return frame


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    toolkit = Toolkit(["AMZN"], api_key=key, start_date="1997-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    history = toolkit.get_historical_data()
    prices = history["Close"].astype(float).rename(columns={"AMZN": "amzn", "Benchmark": "index"}).dropna()
    prices.index = pd.to_datetime(prices.index.astype(str))

    # 1. the share price from 1999 to 2003 and on to 2025, both set to 100 at Amazon's record close of 10 December 1999
    rebased = prices / prices.loc[PEAK] * 100
    names = {"amzn": "Amazon", "index": "S&P 500"}
    out["amz-price"] = {
        "type": "tabs",
        "title": "Share price of Amazon and the S&P 500",
        "subtitle": "Weekly closing prices, 10 December 1999 = 100, January 1999 to December 2003 and, in the second tab, to December 2025",
        "note": [
            "Each point is the last close of a week, so the lowest daily close, 5.6 on 28 September 2001, shows as a slightly higher weekly point. Both lines are set to 100 on 10 December 1999, Amazon's highest close before October 2009.",
            "Amazon paid no dividends, so the line is its full return. The S&P 500 is a price index without dividends. Amazon's prices are adjusted for its share splits, the last of them in June 2022. The second tab has a log scale, on which equal steps are equal percentage moves.",
        ],
        "source": NASDAQ,
        "tabs": [
            tab("1999 to 2003", chart("line", "Amazon and the S&P 500, 1999 to 2003", weekly(rebased.loc["1999-01-01":"2003-12-31"]), names, "number", 1)),
            tab("1999 to 2025", chart("line", "Amazon and the S&P 500, 1999 to 2025", weekly(rebased.loc["1999-01-01":"2025-12-31"]), names, "number", 1, log=True)),
        ],
    }

    # 2. revenue and margins per calendar year, 1997 to 2004
    income = statement(toolkit.get_income_statement(), "1997", "2004")
    accounts = pd.DataFrame(
        {
            "revenue": income["Revenue"] / 1e9,
            "gross": income["Gross Profit"] / income["Revenue"],
            "operating": income["Operating Income"] / income["Revenue"],
            "net": income["Net Income"] / income["Revenue"],
            "net_income": income["Net Income"] / 1e9,
            "operating_income": income["Operating Income"] / 1e9,
        }
    )
    out["amz-revenue"] = {
        "type": "tabs",
        "title": "Amazon's revenue and margins",
        "subtitle": "Per calendar year, 1997 to 2004; revenue in billions of dollars, margins as a share of revenue",
        "note": [
            "Amazon's fiscal year is the calendar year. The operating loss of 2000 includes $322 million of amortisation of goodwill and other intangibles, a $184 million impairment of those assets, related to some of the companies Amazon bought in 1999, and $200 million of restructuring-related and other charges. In 2001 the amortisation was $181 million and the restructuring-related charges $182 million.",
            "The net margin also carries Amazon's losses on its stakes in other internet companies and the interest on its convertible notes.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Revenue", chart("bar", "Revenue", accounts, {"revenue": "Revenue"}, "number", 3)),
            tab("Margins", chart("line", "Gross, operating and net margin", accounts, {"gross": "Gross margin", "operating": "Operating margin", "net": "Net margin"}, "percent", 4)),
        ],
    }

    # 3. cash flow, cash and debt per calendar year, 1997 to 2004
    cash_flow = statement(toolkit.get_cash_flow_statement(), "1997", "2004")
    balance = statement(toolkit.get_balance_sheet_statement(), "1997", "2004")
    cash = pd.DataFrame(
        {
            "operating": cash_flow["Operating Cash Flow"] / 1e9,
            "capex": cash_flow["Capital Expenditure"] / 1e9,
            "fcf": cash_flow["Free Cash Flow"] / 1e9,
            "cash": balance["Cash and Short Term Investments"] / 1e9,
            "debt": balance["Total Debt"] / 1e9,
            "equity": balance["Total Equity"] / 1e9,
            "interest": income["Interest Expense"] / 1e9,
        }
    )
    out["amz-cash"] = {
        "type": "tabs",
        "title": "Amazon's cash flow, cash and debt",
        "subtitle": "Per calendar year, 1997 to 2004, in billions of dollars; cash and debt at 31 December",
        "note": [
            "Free cash flow is the cash from operations minus the money spent on property and equipment, the definition Amazon used itself. Cash includes short-term investments ('marketable securities' in Amazon's reports).",
            "Most of the debt is three bond issues: 10% senior discount notes that raised about $326 million in May 1998, $1.25 billion of 4.75% convertible notes issued in February 1999 and €690 million of 6.875% convertible notes issued in February 2000. Amazon's shareholders' equity was below zero from the end of 2000 to the end of 2004.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Free cash flow", chart("bar", "Cash from operations, capital spending and free cash flow", cash, {"operating": "Cash from operations", "capex": "Capital spending", "fcf": "Free cash flow"}, "number", 3)),
            tab("Cash and debt", chart("bar", "Cash and short-term investments against total debt", cash, {"cash": "Cash and short-term investments", "debt": "Total debt"}, "number", 3)),
        ],
    }

    # 4. then and now: Zoom after its record close of 19 October 2020
    zoom = Toolkit(["ZM"], api_key=key, start_date="2019-04-18", end_date="2023-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    z_prices = zoom.get_historical_data()["Close"].astype(float).rename(columns={"ZM": "zm", "Benchmark": "index"}).dropna()
    z_prices.index = pd.to_datetime(z_prices.index.astype(str))
    z_rebased = z_prices / z_prices.loc[ZOOM_PEAK] * 100
    # Zoom's fiscal year to 31 January 2024 is labelled 2023 in the source, so the statements are fetched to the end of 2024
    z_statements = Toolkit(["ZM"], api_key=key, start_date="2019-01-01", end_date="2024-12-31", enforce_source="FinancialModelingPrep")
    z_income = statement(z_statements.get_income_statement(), "2019", "2023")
    z_cash_flow = statement(z_statements.get_cash_flow_statement(), "2019", "2023")
    z_accounts = pd.DataFrame({"revenue": z_income["Revenue"] / 1e9, "fcf": z_cash_flow["Free Cash Flow"] / 1e9, "net": z_income["Net Income"] / 1e9})
    z_accounts.index = [f"FY{int(year) + 1}" for year in z_accounts.index]
    out["amz-then-now"] = {
        "type": "tabs",
        "title": "Zoom after its record of October 2020",
        "subtitle": "Weekly closing prices, 19 October 2020 = 100, January 2020 to December 2023; revenue and free cash flow in billions of dollars per fiscal year to 31 January, 2020 to 2024",
        "note": [
            "Both lines are set to 100 on 19 October 2020, Zoom's highest close. Each point is the last close of a week; Zoom paid no dividends and the S&P 500 is a price index.",
            "Zoom's fiscal year ends on 31 January, so FY2021 is February 2020 to January 2021. Free cash flow is the cash from operations minus capital spending.",
        ],
        "source": ZOOM,
        "tabs": [
            tab("Share price", chart("line", "Zoom and the S&P 500", weekly(z_rebased.loc["2020-01-01":"2023-12-31"]), {"zm": "Zoom", "index": "S&P 500"}, "number", 1)),
            tab("Revenue and free cash flow", chart("bar", "Revenue and free cash flow", z_accounts, {"revenue": "Revenue", "fcf": "Free cash flow"}, "number", 3)),
        ],
    }

    # the numbers the text uses
    p, r = prices, rebased
    low = p["amzn"].loc["2000":"2003"].idxmin()
    back = p["amzn"].loc["2000":]
    z_low = z_prices["zm"].loc[ZOOM_PEAK:"2023-12-31"].idxmin()
    days = {d: [round(p.loc[d, "amzn"], 4), round(p.loc[d, "index"], 2)] for d in ["1999-12-10", "2000-03-10", "2000-06-22", "2000-06-23", "2000-12-29", "2001-01-30", "2001-01-31", "2001-12-31", "2002-01-22", "2002-01-23", "2002-12-31", "2003-12-31"]}
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "peak": [str(PEAK.date()), round(p.loc[PEAK, "amzn"], 4), round(p.loc[PEAK, "index"], 2), "split factor 240: ", round(p.loc[PEAK, "amzn"] * 240, 2)],
        "record_before": [str(p["amzn"].loc[:"2009-10-22"].idxmax().date())],
        "low": [str(low.date()), round(p.loc[low, "amzn"], 4), round(r.loc[low, "amzn"], 1), round(r.loc[low, "index"], 1), round(p.loc[low, "amzn"] * 240, 2)],
        "low_index_2000_2003": [str(p["index"].loc["2000":"2003"].idxmin().date()), round(r["index"].loc["2000":"2003"].min(), 1)],
        "days": days,
        "rebased": {d: r.loc[d].round(1).to_dict() for d in ["2000-12-29", "2001-12-31", "2002-12-31", "2003-12-31"]},
        "june_23_2000": round(p.loc["2000-06-23", "amzn"] / p.loc["2000-06-22", "amzn"] - 1, 4),
        "jan_31_2001": round(p.loc["2001-01-31", "amzn"] / p.loc["2001-01-30", "amzn"] - 1, 4),
        "end_2025": {"close": round(float(p.loc["2025-12-31", "amzn"]), 2), "rebased": r.loc["2025-12-31"].round(1).to_dict()},
        "record_to_2025": [str(p["amzn"].loc[:"2025-12-31"].idxmax().date()), round(float(p["amzn"].loc[:"2025-12-31"].max()), 2)],
        "low_to_end_2003": round(p.loc["2003-12-31", "amzn"] / p.loc[low, "amzn"], 2),
        "at_index_low": round(p.loc["2002-10-09", "amzn"] / p.loc[low, "amzn"], 2),
        "end_1999_to_end_2001": round(p.loc["2001-12-31", "amzn"] / p.loc["1999-12-31", "amzn"] - 1, 4),
        "back_price": str(back[back > p.loc[PEAK, "amzn"]].index[0].date()),
        "accounts": accounts.round(4).to_dict(),
        "price_to_sales": {str(k): round(float(v), 2) for k, v in toolkit.ratios.get_price_to_sales_ratio().iloc[0].items()},
        "revenue_per_share": (income["Revenue"] / income["Weighted Average Shares"]).round(4).to_dict(),
        "growth": accounts["revenue"].pct_change().round(4).to_dict(),
        "cash": cash.round(4).to_dict(),
        "z_peak": [round(z_prices.loc[ZOOM_PEAK, "zm"], 2), round(z_prices.loc[ZOOM_PEAK, "index"], 2)],
        "z_low": [str(z_low.date()), round(z_prices.loc[z_low, "zm"], 2), round(z_rebased.loc[z_low, "zm"], 1)],
        "z_end_2023": z_rebased.loc["2023-12-29"].round(1).to_dict(),
        "z_end_2023_price": round(z_prices.loc["2023-12-29", "zm"], 2),
        "z_accounts": z_accounts.round(4).to_dict(),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=str))

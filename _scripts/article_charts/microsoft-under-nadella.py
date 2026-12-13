"""The charts of /articles/microsoft-under-nadella.

Writes assets/data/article-charts/microsoft-under-nadella.json and nothing else. The daily prices
of Microsoft, SAP, the S&P 500 and the DAX and the annual statements, revenue by product and
price-to-earnings ratios of Microsoft and SAP come through the Finance Toolkit and need a
FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/microsoft-under-nadella.py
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

SLUG = "microsoft-under-nadella"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

NASDAQ = "Daily closing prices on Nasdaq and of the S&P 500 via FinancialModelingPrep"
FILINGS = "Microsoft annual reports via FinancialModelingPrep"
XETRA = "Daily closing prices on Xetra and of the DAX, and SAP annual reports, via FinancialModelingPrep"

BEFORE = pd.Timestamp("2014-02-03")  # last close before Nadella's appointment on 4 February 2014
FISCAL_END = pd.Timestamp("2024-06-28")  # last trading day of the fiscal year to June 2024
SAP_BEFORE = pd.Timestamp("2020-10-23")  # last close before SAP's new outlook of 25 October 2020
SAP_END = pd.Timestamp("2024-12-30")  # last trading day of 2024 on Xetra

PRODUCTS = {
    "Server products and cloud services": "cloud",
    "Office products and cloud services": "office",
    "Windows": "windows",
}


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


def ratio_row(frame, ticker) -> pd.Series:
    row = frame.loc[ticker] if ticker in frame.index else frame.iloc[0]
    row = row.astype(float)
    row.index = row.index.astype(str)
    return row


def weekly(frame):
    frame = frame.groupby(frame.index.to_period("W-FRI")).tail(1)
    frame = frame.copy()
    frame.index = [str(d.date()) for d in frame.index]
    return frame


def closes(toolkit, names) -> pd.DataFrame:
    prices = toolkit.get_historical_data()["Close"].astype(float).rename(columns=names).dropna()
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    toolkit = Toolkit(["MSFT"], api_key=key, start_date="2009-01-01", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

    # 1. the share price from Nadella's appointment to the end of the fiscal year to June 2024, and the market value
    prices = closes(toolkit, {"MSFT": "msft", "Benchmark": "index"})
    rebased = prices / prices.loc[BEFORE] * 100
    weeks = weekly(rebased.loc["2014-01-01":str(FISCAL_END.date())])
    market_cap = ratio_row(toolkit.ratios.get_market_cap(), "MSFT") / 1e9
    value = pd.DataFrame({"cap": market_cap}).loc["2010":"2024"]
    # the same share prices to the end of 2025, for the third tab
    later = Toolkit(["MSFT"], api_key=key, start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    long_prices = closes(later, {"MSFT": "msft", "Benchmark": "index"})
    long_rebased = long_prices / long_prices.loc[BEFORE] * 100
    long_weeks = weekly(long_rebased.loc["2014-01-01":"2025-12-31"])
    out["msn-price"] = {
        "type": "tabs",
        "title": "Share price of Microsoft and the S&P 500, and Microsoft's market value",
        "subtitle": "Weekly closing prices, 3 February 2014 = 100, January 2014 to June 2024 and, in the third tab, to December 2025; market value in billions of dollars at the end of each fiscal year to June, 2010 to 2024",
        "note": [
            "Each point is the last close of a week, without dividends, and the S&P 500 is a price index. Both lines are set to 100 on 3 February 2014, the last close before Microsoft named Satya Nadella chief executive.",
            "The market value is the share price at the end of the fiscal year times the number of shares.",
            "The third tab runs the lines of the first tab on to 31 December 2025, again without dividends.",
        ],
        "source": NASDAQ,
        "tabs": [
            tab("Share price", chart("line", "Microsoft and the S&P 500", weeks, {"msft": "Microsoft", "index": "S&P 500"}, "number", 1)),
            tab("Market value", chart("bar", "Market value", value, {"cap": "Market value"}, "number", 1)),
            tab("2014 to 2025", chart("line", "Microsoft and the S&P 500", long_weeks, {"msft": "Microsoft", "index": "S&P 500"}, "number", 1)),
        ],
    }

    # 2. revenue by product line, fiscal years 2017 to 2024
    income = statement(toolkit.get_income_statement(), "2009", "2024")
    segments = toolkit.get_revenue_product_segmentation()
    segments = segments.droplevel(0) if isinstance(segments.index, pd.MultiIndex) else segments
    segments = segments.T.astype(float)
    segments.index = segments.index.astype(str)
    mix = pd.DataFrame({short: segments[name] for name, short in PRODUCTS.items()}).loc["2017":"2024"] / 1e9
    mix["revenue"] = income["Revenue"].loc["2017":"2024"] / 1e9
    mix["other"] = mix["revenue"] - mix[["cloud", "office", "windows"]].sum(axis=1)
    share = mix[["cloud", "office", "windows", "other"]].div(mix["revenue"], axis=0) * 100
    out["msn-mix"] = {
        "type": "tabs",
        "title": "Microsoft's revenue by product",
        "subtitle": "Per fiscal year to 30 June, 2017 to 2024, in billions of dollars and as a percentage of revenue",
        "note": [
            "Server products and cloud services is mostly Azure and the server software Microsoft sells to companies, such as SQL Server and Windows Server. Office products and cloud services includes Office 365 for companies and consumers. Windows is the licences sold with new PCs and to companies.",
            "Everything else is revenue minus those three: Xbox and gaming (with Activision Blizzard from October 2023), LinkedIn (from December 2016), search and news advertising, Surface and other devices, and enterprise services. The product lines in the source start in the fiscal year to June 2017, so the chart starts there.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Billions of dollars", chart("bar", "Revenue by product", mix, {"cloud": "Server and cloud", "office": "Office", "windows": "Windows", "other": "Everything else"}, "number", 2, stack=True)),
            tab("Share of revenue", chart("line", "Share of revenue", share / 100, {"cloud": "Server and cloud", "office": "Office", "windows": "Windows"}, "percent", 4)),
        ],
    }

    # 3. gross and operating margin, and capital spending as a share of revenue
    cash_flow = statement(toolkit.get_cash_flow_statement(), "2009", "2024")
    margins = pd.DataFrame(
        {
            "gross": income["Gross Profit"] / income["Revenue"] * 100,
            "operating": income["Operating Income"] / income["Revenue"] * 100,
            "capex": -cash_flow["Capital Expenditure"] / income["Revenue"] * 100,
        }
    ).loc["2010":"2024"]
    out["msn-margins"] = {
        "type": "tabs",
        "title": "Microsoft's gross and operating margin, and capital spending",
        "subtitle": "Per fiscal year to 30 June, 2010 to 2024, as a percentage of revenue",
        "note": [
            "Gross margin is revenue minus the cost of revenue, and operating margin operating income, both divided by revenue. The dip in 2015 is $10.0 billion of impairment, integration and restructuring costs, most of them for the phone business bought from Nokia, which the operating margin carries and the gross margin does not.",
            "Capital spending is the cash paid for property and equipment in the cash flow statement, most of it data centres. It leaves out the data centres Microsoft leases.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Margins", chart("line", "Gross and operating margin", margins / 100, {"gross": "Gross margin", "operating": "Operating margin"}, "percent", 4)),
            tab("Capital spending", chart("bar", "Capital spending as a share of revenue", margins / 100, {"capex": "Capital spending"}, "percent", 4)),
        ],
    }

    # 4. price-to-earnings ratio, and the share price split into earnings per share and the ratio
    pe = ratio_row(toolkit.ratios.get_price_to_earnings_ratio(), "MSFT")
    fiscal_close = prices["msft"].groupby(prices.index.year).apply(lambda s: s.loc[: f"{s.index[0].year}-06-30"].iloc[-1])
    fiscal_close.index = fiscal_close.index.astype(str)
    split = pd.DataFrame({"price": fiscal_close, "eps": income["EPS Diluted"], "pe": pe}).loc["2014":"2024"]
    split_index = split / split.loc["2014"] * 100
    ratio = pd.DataFrame({"pe": pe}).loc["2010":"2024"]
    out["msn-pe"] = {
        "type": "tabs",
        "title": "Microsoft's price-to-earnings ratio",
        "subtitle": "Share price on the last trading day of June divided by the diluted earnings per share of the fiscal year to June, 2010 to 2024, and the three of them with 2014 = 100",
        "note": [
            "The ratio uses the earnings per share of the fiscal year that has just ended, so a one-off charge lifts it for a year: the Nokia write-down in 2015 and a $13.7 billion tax charge from the US tax reform of December 2017 in 2018.",
            "In the second tab the share price is the earnings per share times the ratio, so the price line is the product of the other two, all set to 100 in the fiscal year to June 2014.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Price-to-earnings ratio", chart("line", "Price-to-earnings ratio", ratio, {"pe": "Price-to-earnings ratio"}, "number", 1)),
            tab("Price, earnings and ratio", chart("line", "Share price, earnings per share and the ratio, 2014 = 100", split_index, {"price": "Share price", "eps": "Earnings per share", "pe": "Price-to-earnings ratio"}, "number", 1)),
        ],
    }

    # 5. then and now: SAP after its new outlook of 25 October 2020
    sap = Toolkit(["SAP.DE"], api_key=key, start_date="2018-01-01", end_date="2024-12-31", benchmark_ticker="^GDAXI", enforce_source="FinancialModelingPrep")
    s_prices = closes(sap, {"SAP.DE": "sap", "Benchmark": "index"})
    s_rebased = s_prices / s_prices.loc[SAP_BEFORE] * 100
    s_income = statement(sap.get_income_statement(), "2018", "2024")
    s_margins = pd.DataFrame(
        {
            "gross": s_income["Gross Profit"] / s_income["Revenue"] * 100,
            "operating": s_income["Operating Income"] / s_income["Revenue"] * 100,
        }
    )
    out["msn-then-now"] = {
        "type": "tabs",
        "title": "SAP after its outlook of October 2020",
        "subtitle": "Weekly closing prices, 23 October 2020 = 100, September 2020 to December 2024; gross and operating margin per year, 2018 to 2024, as a percentage of revenue",
        "note": [
            "Both lines are set to 100 on 23 October 2020, the last close before SAP lowered its outlook on Sunday 25 October 2020. Each point is the last close of a week, without dividends. The DAX is a total return index, so it includes dividends and the SAP line does not.",
            "SAP's fiscal year is the calendar year. The operating margin of 2024 carries the costs of the restructuring SAP announced on 23 January 2024, which it put at about €2 billion at the time.",
        ],
        "source": XETRA,
        "tabs": [
            tab("Share price", chart("line", "SAP and the DAX", weekly(s_rebased.loc["2020-09-01":str(SAP_END.date())]), {"sap": "SAP", "index": "DAX"}, "number", 1)),
            tab("Margins", chart("line", "Gross and operating margin", s_margins / 100, {"gross": "Gross margin", "operating": "Operating margin"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    p, r = prices, rebased
    s_low = s_prices["sap"].loc[SAP_BEFORE:SAP_END].idxmin()
    accounts = pd.DataFrame(
        {
            "revenue": income["Revenue"] / 1e9,
            "operating": income["Operating Income"] / 1e9,
            "net": income["Net Income"] / 1e9,
            "eps": income["EPS Diluted"],
            "capex": -cash_flow["Capital Expenditure"] / 1e9,
            "fcf": cash_flow["Free Cash Flow"] / 1e9,
        }
    ).loc["2013":"2024"]
    summary = {
        "end_2025": [str(long_prices.index[-1].date()), long_prices.iloc[-1].round(2).to_dict(), long_rebased.iloc[-1].round(1).to_dict()],
        "cagr_2025": [round((long_rebased.iloc[-1][c] / 100) ** (1 / ((long_prices.index[-1] - BEFORE).days / 365.25)) - 1, 4) for c in ["msft", "index"]],
        "high_to_2025": [str(long_prices["msft"].idxmax().date()), round(float(long_prices["msft"].max()), 2)],
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "before": [str(BEFORE.date()), p.loc[BEFORE].round(2).to_dict()],
        "appointment_day": round(p.loc["2014-02-04", "msft"] / p.loc[BEFORE, "msft"] - 1, 4),
        "fiscal_end": [str(FISCAL_END.date()), p.loc[FISCAL_END].round(2).to_dict(), r.loc[FISCAL_END].round(1).to_dict()],
        "low_after": [str(p["msft"].loc[BEFORE:FISCAL_END].idxmin().date()), round(p["msft"].loc[BEFORE:FISCAL_END].min(), 2)],
        "cagr_price": round((p.loc[FISCAL_END, "msft"] / p.loc[BEFORE, "msft"]) ** (1 / ((FISCAL_END - BEFORE).days / 365.25)) - 1, 4),
        "cagr_index": round((p.loc[FISCAL_END, "index"] / p.loc[BEFORE, "index"]) ** (1 / ((FISCAL_END - BEFORE).days / 365.25)) - 1, 4),
        "market_cap": value["cap"].round(1).to_dict(),
        "mix": mix.round(2).to_dict(),
        "share": share.round(1).to_dict(),
        "mix_growth": (mix.loc["2024"] / mix.loc["2017"]).round(2).to_dict(),
        "margins": margins.round(1).to_dict(),
        "accounts": accounts.round(3).to_dict(),
        "pe": ratio["pe"].round(1).to_dict(),
        "split": split.round(3).to_dict(),
        "split_ratio": (split.loc["2024"] / split.loc["2014"]).round(3).to_dict(),
        "sap_close": {str(d.date()): round(s_prices.loc[d, "sap"], 2) for d in [SAP_BEFORE, pd.Timestamp("2020-10-26"), s_low, SAP_END]},
        "sap_day": round(s_prices.loc["2020-10-26", "sap"] / s_prices.loc[SAP_BEFORE, "sap"] - 1, 4),
        "sap_dax_day": round(s_prices.loc["2020-10-26", "index"] / s_prices.loc[SAP_BEFORE, "index"] - 1, 4),
        "sap_low": [str(s_low.date()), round(s_rebased.loc[s_low, "sap"], 1), round(s_rebased.loc[s_low, "index"], 1)],
        "sap_end": s_rebased.loc[SAP_END].round(1).to_dict(),
        "sap_from_low": round(s_prices.loc[SAP_END, "sap"] / s_prices.loc[s_low, "sap"], 3),
        "sap_margins": s_margins.round(1).to_dict(),
        "sap_accounts": (s_income[["Revenue", "Operating Income", "Net Income"]] / 1e9).round(2).to_dict(),
        "sap_pe": ratio_row(sap.ratios.get_price_to_earnings_ratio(), "SAP.DE").round(1).to_dict(),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=str))

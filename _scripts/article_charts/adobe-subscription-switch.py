"""The charts of /articles/adobe-subscription-switch.

Writes assets/data/article-charts/adobe-subscription-switch.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/adobe-subscription-switch.py

Daily prices come from Yahoo Finance through the Toolkit, statements from FinancialModelingPrep.
Adobe's fiscal year ends on the Friday closest to 30 November, and FinancialModelingPrep labels
each year by the calendar year it ends in, so "2013" is Adobe's fiscal 2013. Autodesk's fiscal
year ends on 31 January, and FinancialModelingPrep labels it by the calendar year it starts in:
"2016" is the year to January 2017, which Autodesk calls fiscal 2017. The script relabels those.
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

SLUG = "adobe-subscription-switch"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def prices(ticker, key, start, end, benchmark="^GSPC") -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    frame = pd.concat({"close": history["Close"][ticker], "bench": history["Close"]["Benchmark"]}, axis=1).astype(float)
    frame.index = frame.index.astype(str)
    return frame.dropna().loc[start:end]


def statements(ticker, key, start, end) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    cash = toolkit.get_cash_flow_statement().T.astype(float)
    years = pd.DataFrame({
        "revenue": income["Revenue"],
        "gross": income["Gross Profit"],
        "operating": income["Operating Income"],
        "net": income["Net Income"],
        "shares": income["Weighted Average Shares Diluted"],
        "ocf": cash["Cash Flow from Operations"],
        "fcf": cash["Free Cash Flow"],
        "buybacks": -cash["Common Stock Purchased"],
        "deferred": balance["Deferred Revenue"] + balance["Deferred Revenue Non Current"].fillna(0),
    })
    years.index = years.index.astype(str)
    return years


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    years = statements("ADBE", key, "2007-01-01", END)
    years.index = [f"FY{label}" for label in years.index]
    years = years.loc["FY2008":"FY2025"]
    bn = years / 1e9
    short = bn.loc[:"FY2018"]
    marks = [{"x": "FY2012", "label": "Creative Cloud"}, {"x": "FY2013", "label": "Suite dropped"}]

    # 1. revenue, fiscal 2008 to 2018 and to 2025
    out["adb-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Adobe",
        "subtitle": "Billions of dollars per fiscal year (to late November or early December)",
        "note": [
            "Adobe's fiscal year ends on the Friday closest to 30 November. Creative Cloud went on sale in May 2012, in fiscal 2012, and in May 2013, in fiscal 2013, Adobe said it would stop developing Creative Suite.",
            "Fiscal 2009 was the year of the financial crisis, when sales of boxed software fell.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Fiscal 2008 to 2018", short, {"revenue": "Revenue"}, "number", 3, markers=marks), "label": "2008 to 2018"},
            {**chart("bar", "Fiscal 2008 to 2025", bn, {"revenue": "Revenue"}, "number", 3, markers=marks), "label": "2008 to 2025"},
        ],
    }
    facts["revenue bn"] = bn["revenue"].round(3).to_dict()
    facts["revenue change FY2012-FY2013 %"] = round((years.loc["FY2013", "revenue"] / years.loc["FY2012", "revenue"] - 1) * 100, 1)
    facts["revenue x FY2012-FY2018"] = round(years.loc["FY2018", "revenue"] / years.loc["FY2012", "revenue"], 2)
    facts["revenue x FY2012-FY2025"] = round(years.loc["FY2025", "revenue"] / years.loc["FY2012", "revenue"], 2)

    # 2. deferred revenue and cash from operations, fiscal 2008 to 2018
    out["adb-deferred"] = {
        "type": "tabs",
        "title": "Deferred revenue and operating cash flow of Adobe",
        "subtitle": "Billions of dollars per fiscal year, fiscal 2008 to 2018; deferred revenue at the end of each year",
        "note": [
            "Deferred revenue is money customers have paid or been billed for that Adobe has not yet earned, mostly the unused part of annual subscriptions. It is a liability on the balance sheet and turns into revenue month by month. Current and non-current deferred revenue are added together.",
            "Cash from operations is the cash the business brought in before spending on equipment, buybacks and acquisitions.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Deferred revenue", short, {"deferred": "Deferred revenue"}, "number", 3, markers=marks), "label": "Deferred revenue"},
            {**chart("bar", "Revenue and cash from operations", short, {"revenue": "Revenue", "ocf": "Cash from operations"}, "number", 3, markers=marks), "label": "Cash from operations"},
        ],
    }
    facts["deferred bn"] = bn["deferred"].round(3).to_dict()
    facts["ocf bn"] = bn["ocf"].round(3).to_dict()
    facts["fcf bn"] = bn["fcf"].round(3).to_dict()

    # 3. gross and operating margin
    margins = pd.DataFrame({"gross": years["gross"] / years["revenue"], "operating": years["operating"] / years["revenue"]})
    out["adb-margins"] = {
        "type": "tabs",
        "title": "Gross and operating margin of Adobe",
        "subtitle": "Share of revenue per fiscal year",
        "note": [
            "The operating margin is operating income, after the cost of sales, research, marketing and administration, as a share of revenue. Gross margin is revenue minus the cost of delivering it, as a share of revenue.",
            "Fiscal 2024 holds the $1 billion fee Adobe paid in December 2023 when it gave up its purchase of Figma.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("line", "Fiscal 2008 to 2018", margins.loc[:"FY2018"], {"gross": "Gross margin", "operating": "Operating margin"}, "percent", 4, markers=marks), "label": "2008 to 2018"},
            {**chart("line", "Fiscal 2008 to 2025", margins, {"gross": "Gross margin", "operating": "Operating margin"}, "percent", 4, markers=marks), "label": "2008 to 2025"},
        ],
    }
    facts["margins"] = margins.round(3).to_dict()
    facts["net income bn"] = bn["net"].round(3).to_dict()
    facts["diluted shares bn"] = bn["shares"].round(3).to_dict()

    # 4. share price against the S&P 500, 8 November 2011 = 100
    daily = prices("ADBE", key, "2011-11-08", END)
    rebased = daily / daily.iloc[0] * 100
    peak = daily["close"].idxmax()
    names = {"close": "Adobe", "bench": "S&P 500"}
    price_marks = [{"x": "2011-11-09", "label": "Investor meeting"}, {"x": "2013-05-06", "label": "Suite dropped"}]
    out["adb-price"] = {
        "type": "tabs",
        "title": "Share price of Adobe and the S&P 500",
        "subtitle": "Daily closing price, 8 November 2011 = 100",
        "note": [
            "Both lines are prices without dividends, adjusted for share splits; Adobe paid no dividend. 8 November 2011 is the last trading day before the meeting in New York where Adobe told investors it would move to subscriptions.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "November 2011 to December 2018", rebased.loc[:"2018-12-31"], names, "number", 1, markers=price_marks), "label": "2011 to 2018"},
            {**chart("line", "November 2011 to December 2025", rebased, names, "number", 1, markers=price_marks + [{"x": peak, "label": "Record"}]), "label": "2011 to 2025"},
        ],
    }
    def at(day):
        return daily.loc[:day].iloc[-1]
    facts["price"] = {
        "start": daily.iloc[0].round(2).to_dict(),
        "9 Nov 2011 day change": (daily.pct_change().loc["2011-11-09"] * 100).round(1).to_dict(),
        "6 May 2013": at("2013-05-06").round(2).to_dict(),
        "x at 31 Dec 2014": (at("2014-12-31") / daily.iloc[0]).round(2).to_dict(),
        "x at 31 Dec 2018": (at("2018-12-31") / daily.iloc[0]).round(2).to_dict(),
        "peak": {"day": peak, "close": daily.loc[peak, "close"], "x": round(daily.loc[peak, "close"] / daily.iloc[0]["close"], 2)},
        "end": daily.iloc[-1].round(2).to_dict(),
        "x at end": (daily.iloc[-1] / daily.iloc[0]).round(2).to_dict(),
        "end vs peak %": round((daily.iloc[-1]["close"] / daily.loc[peak, "close"] - 1) * 100, 1),
        "market value at end bn (FY2025 diluted shares)": round(daily.iloc[-1]["close"] * years.loc["FY2025", "shares"] / 1e9, 0),
        "market value at start bn (FY2011 shares 0.504bn)": round(daily.iloc[0]["close"] * 0.504, 1),
    }

    # 5. Then and Now: Autodesk, fiscal 2014 to 2021, and its share price from January 2015 to January 2020
    a_years = statements("ADSK", key, "2012-01-01", END)
    a_years.index = [f"FY{int(label) + 1}" for label in a_years.index]
    a_years = a_years.loc["FY2014":"FY2021"]
    a_bn = a_years / 1e9
    a_daily = prices("ADSK", key, "2015-01-30", "2020-01-31")
    a_rebased = a_daily / a_daily.iloc[0] * 100
    a_marks = [{"x": "FY2017", "label": "Licences end"}]
    out["adb-then-now"] = {
        "type": "tabs",
        "title": "Revenue, cash flow and share price of Autodesk",
        "subtitle": "Billions of dollars per fiscal year (to 31 January), fiscal 2014 to 2021; daily closing price against the S&P 500, 30 January 2015 = 100",
        "note": [
            "Autodesk stopped selling new perpetual licences for most standalone products on 31 January 2016, the last day of its fiscal 2016, and for most of its suites in July 2016. Fiscal 2017 is the year to 31 January 2017.",
            "Free cash flow is cash from operations minus capital spending. Prices are without dividends; Autodesk paid none.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {**chart("bar", "Fiscal 2014 to 2021", a_bn, {"revenue": "Revenue", "fcf": "Free cash flow"}, "number", 3, markers=a_marks), "label": "Revenue and cash flow"},
            {**chart("line", "30 January 2015 to 31 January 2020", a_rebased, {"close": "Autodesk", "bench": "S&P 500"}, "number", 1, markers=[{"x": "2016-02-01", "label": "Licences end"}]), "label": "Share price"},
        ],
    }
    facts["autodesk"] = {
        "years bn": a_bn[["revenue", "fcf", "operating", "deferred"]].round(3).to_dict(),
        "operating margin": (a_years["operating"] / a_years["revenue"]).round(3).to_dict(),
        "price start": a_daily.iloc[0].round(2).to_dict(),
        "x at end": (a_daily.iloc[-1] / a_daily.iloc[0]).round(2).to_dict(),
        "closes": {day: round(a_daily.loc[:day, "close"].iloc[-1], 2) for day in ["2015-01-30", "2016-01-29", "2018-01-31", "2020-01-31"]},
        "low": {"day": a_daily["close"].idxmin(), "close": a_daily["close"].min()},
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

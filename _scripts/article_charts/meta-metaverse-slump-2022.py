"""The charts of /articles/meta-metaverse-slump-2022.

Writes assets/data/article-charts/meta-metaverse-slump-2022.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/meta-metaverse-slump-2022.py

Daily prices come from Yahoo Finance through the Toolkit, statements, revenue by segment and the
number of employees from FinancialModelingPrep. Meta's fiscal year is the calendar year, and so
is Ford's.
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

SLUG = "meta-metaverse-slump-2022"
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


def statements(ticker, key, start, end) -> tuple[pd.DataFrame, Toolkit]:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    cash = toolkit.get_cash_flow_statement().T.astype(float)
    years = pd.DataFrame({
        "revenue": income["Revenue"],
        "operating": income["Operating Income"],
        "net": income["Net Income"],
        "rnd": income["Research and Development Expenses"],
        "shares": income["Weighted Average Shares Diluted"],
        "ocf": cash["Cash Flow from Operations"],
        "capex": -cash["Capital Expenditure"],
        "fcf": cash["Free Cash Flow"],
        "buybacks": -cash["Common Stock Purchased"],
    })
    years["costs"] = years["revenue"] - years["operating"]
    years.index = years.index.astype(str)
    return years, toolkit


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    years, toolkit = statements("META", key, "2016-01-01", END)
    years = years.loc["2017":"2025"]
    bn = years / 1e9
    short = bn.loc[:"2023"]

    # 1. revenue, costs and operating income, 2017 to 2023
    out["mvs-costs"] = {
        "type": "bar",
        "title": "Revenue, costs and operating income of Meta",
        "subtitle": "Billions of dollars per year, 2017 to 2023",
        "note": [
            "Costs are revenue minus operating income: the cost of running the apps and data centres, research and development, marketing and administration, Reality Labs included. Meta's year is the calendar year.",
            "Meta reported Reality Labs as a separate segment from the last quarter of 2021; its operating loss is Meta's own figure, after Meta's allocation of shared costs.",
        ],
        "source": SOURCE,
        **chart("bar", "Revenue, costs and operating income of Meta", short, {"revenue": "Revenue", "costs": "Costs", "operating": "Operating income"}, "number", 3, markers=[{"x": "2021", "label": "Renamed Meta"}]),
    }
    facts["bn"] = bn[["revenue", "costs", "operating", "net", "rnd", "capex", "fcf", "buybacks", "ocf"]].round(3).to_dict()
    facts["revenue change 2022 %"] = round((years.loc["2022", "revenue"] / years.loc["2021", "revenue"] - 1) * 100, 1)
    facts["costs change 2022 %"] = round((years.loc["2022", "costs"] / years.loc["2021", "costs"] - 1) * 100, 1)
    facts["operating change 2022 %"] = round((years.loc["2022", "operating"] / years.loc["2021", "operating"] - 1) * 100, 1)
    facts["rnd change 2022 %"] = round((years.loc["2022", "rnd"] / years.loc["2021", "rnd"] - 1) * 100, 1)

    segments = toolkit.get_revenue_product_segmentation().T.astype(float) / 1e9
    segments.index = segments.index.astype(str)
    facts["segments bn"] = segments.round(3).to_dict()

    # 2. share price against the S&P 500, 31 December 2020 = 100
    daily = prices("META", key, "2020-12-31", END)
    rebased = daily / daily.iloc[0] * 100
    peak = daily.loc[:"2021-12-31", "close"].idxmax()
    low = daily.loc["2022-01-01":"2022-12-31", "close"].idxmin()
    names = {"close": "Meta", "bench": "S&P 500"}
    marks = [
        {"x": "2021-10-28", "label": "Renamed Meta"},
        {"x": "2022-02-03", "label": "Users fall"},
        {"x": "2022-10-27", "label": "Spending plan"},
        {"x": "2023-02-02", "label": "Year of efficiency"},
    ]
    out["mvs-price"] = {
        "type": "tabs",
        "title": "Share price of Meta and the S&P 500",
        "subtitle": "Daily closing price, 31 December 2020 = 100",
        "note": [
            "Both lines are prices without dividends, adjusted for share splits. Meta paid its first dividend in March 2024. The record close of 2021 was on 7 September and the low of 2022 on 3 November.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "December 2020 to December 2023", rebased.loc[:"2023-12-31"], names, "number", 1, markers=marks), "label": "2021 to 2023"},
            {**chart("line", "December 2020 to December 2025", rebased, names, "number", 1, markers=marks), "label": "2021 to 2025"},
        ],
    }
    returns = daily.pct_change()

    def at(day):
        return daily.loc[:day].iloc[-1]

    facts["price"] = {
        "start": daily.iloc[0].round(2).to_dict(),
        "peak": {"day": peak, "close": daily.loc[peak, "close"]},
        "low": {"day": low, "close": daily.loc[low, "close"], "from peak %": round((daily.loc[low, "close"] / daily.loc[peak, "close"] - 1) * 100, 1)},
        "day moves %": {d: (returns.loc[d] * 100).round(1).to_dict() for d in ["2021-10-28", "2022-02-03", "2022-10-27", "2022-11-09", "2023-02-02"]},
        "2022 %": ((at("2022-12-30") / at("2021-12-31") - 1) * 100).round(1).to_dict(),
        "2023 %": ((at("2023-12-29") / at("2022-12-30") - 1) * 100).round(1).to_dict(),
        "x low to 2023-12-29": round(at("2023-12-29")["close"] / daily.loc[low, "close"], 2),
        "first close above 2021 peak": daily.loc[low:].index[daily.loc[low:, "close"] > daily.loc[peak, "close"]][0],
        "end": daily.iloc[-1].round(2).to_dict(),
        "x end vs start": (daily.iloc[-1] / daily.iloc[0]).round(2).to_dict(),
        "end vs 2021 peak x": round(daily.iloc[-1]["close"] / daily.loc[peak, "close"], 2),
        "record": {"day": daily["close"].idxmax(), "close": daily["close"].max()},
        "market value bn": {
            "peak (2021 diluted shares)": round(daily.loc[peak, "close"] * years.loc["2021", "shares"] / 1e9),
            "low (2022 diluted shares)": round(daily.loc[low, "close"] * years.loc["2022", "shares"] / 1e9),
            "end (2025 diluted shares)": round(daily.iloc[-1]["close"] * years.loc["2025", "shares"] / 1e9),
            "2 Feb 2022 to 3 Feb 2022 loss (2021 shares)": round((at("2022-02-02")["close"] - at("2022-02-03")["close"]) * years.loc["2021", "shares"] / 1e9),
        },
    }

    # 3. capital spending, free cash flow and buybacks, 2017 to 2023 and to 2025
    cash_names = {"capex": "Capital spending", "fcf": "Free cash flow", "buybacks": "Buybacks"}
    out["mvs-capex"] = {
        "type": "tabs",
        "title": "Capital spending, free cash flow and buybacks of Meta",
        "subtitle": "Billions of dollars per year",
        "note": [
            "Capital spending is what Meta paid for servers, data centres and offices. Free cash flow is cash from operations minus capital spending. Buybacks are the shares Meta bought back in the year.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "2017 to 2023", short, cash_names, "number", 3), "label": "2017 to 2023"},
            {**chart("bar", "2017 to 2025", bn, cash_names, "number", 3), "label": "2017 to 2025"},
        ],
    }

    # 4. employees and operating margin, 2017 to 2023 and to 2025
    employees = toolkit.get_employee_count().astype(float)
    employees = employees.iloc[:, 0] if isinstance(employees, pd.DataFrame) else employees
    employees.index = employees.index.astype(str)
    frame = pd.DataFrame({"employees": employees.reindex(years.index) / 1000, "margin": years["operating"] / years["revenue"]})
    out["mvs-efficiency"] = {
        "type": "tabs",
        "title": "Employees and operating margin of Meta",
        "subtitle": "Employees at the end of each year, thousands; operating income as a share of revenue",
        "note": [
            "Employees are counted at the end of each year. The 2022 and 2023 costs include severance and the closing of office space, so part of the swing in the margin is one-off.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Employees, 2017 to 2023", frame.loc[:"2023"], {"employees": "Employees (thousands)"}, "number", 3), "label": "Employees"},
            {**chart("line", "Operating margin, 2017 to 2023", frame.loc[:"2023"], {"margin": "Operating margin"}, "percent", 4), "label": "Margin to 2023"},
            {**chart("line", "Operating margin, 2017 to 2025", frame, {"margin": "Operating margin"}, "percent", 4), "label": "Margin to 2025"},
        ],
    }
    facts["employees"] = employees.to_dict()
    facts["margin"] = frame["margin"].round(3).to_dict()

    # 5. Then and Now: Ford, share price against the S&P 500 from 22 March 2023 and net income 2021 to 2025
    f_years, _ = statements("F", key, "2020-01-01", END)
    f_bn = (f_years / 1e9).loc["2021":"2025"]
    f_daily = prices("F", key, "2023-03-22", END)
    f_rebased = f_daily / f_daily.iloc[0] * 100
    out["mvs-then-now"] = {
        "type": "tabs",
        "title": "Share price and profit of Ford",
        "subtitle": "Daily closing price against the S&P 500, 22 March 2023 = 100; net income in billions of dollars per year, 2021 to 2025",
        "note": [
            "22 March 2023 is the day before Ford first showed the losses of Model e, its electric car business, as a segment of their own. Prices are without dividends.",
            "Net income in 2025 holds a large part of the charges Ford announced in December 2025, when it scaled back its large electric cars.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "22 March 2023 to 31 December 2025", f_rebased, {"close": "Ford", "bench": "S&P 500"}, "number", 1, markers=[{"x": "2023-03-23", "label": "Model e reported"}, {"x": "2025-12-15", "label": "EV charges"}]), "label": "Share price"},
            {**chart("bar", "Net income, 2021 to 2025", f_bn, {"net": "Net income", "operating": "Operating income"}, "number", 3), "label": "Profit"},
        ],
    }
    facts["ford"] = {
        "bn": f_bn[["revenue", "operating", "net", "capex", "fcf"]].round(3).to_dict(),
        "start": f_daily.iloc[0].round(2).to_dict(),
        "end": f_daily.iloc[-1].round(2).to_dict(),
        "x end": (f_daily.iloc[-1] / f_daily.iloc[0]).round(3).to_dict(),
        "low": {"day": f_daily["close"].idxmin(), "close": f_daily["close"].min()},
        "high": {"day": f_daily["close"].idxmax(), "close": f_daily["close"].max()},
        "around 15 Dec 2025": f_daily.loc["2025-12-10":"2025-12-19"].round(2).to_dict(),
        "returns 15-16 Dec 2025 %": (f_daily.pct_change().loc["2025-12-15":"2025-12-16"] * 100).round(1).to_dict(),
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

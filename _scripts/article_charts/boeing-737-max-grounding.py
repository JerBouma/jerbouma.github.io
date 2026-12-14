"""The charts of /articles/boeing-737-max-grounding.

Writes assets/data/article-charts/boeing-737-max-grounding.json and nothing else. The daily
prices of Boeing, Airbus, RTX and the S&P 500 and the annual statements of Boeing and RTX come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/boeing-737-max-grounding.py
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

SLUG = "boeing-737-max-grounding"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

NYSE = "Daily closing prices on the New York Stock Exchange via FinancialModelingPrep"
PRICES = "Daily closing prices on the New York Stock Exchange and Euronext Paris via FinancialModelingPrep"
FILINGS = "Boeing annual reports via FinancialModelingPrep"
RTX = "Daily closing prices and RTX annual and quarterly reports via FinancialModelingPrep"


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


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    # Boeing against the S&P 500, and Airbus in Paris on the same trading days
    boeing = Toolkit(["BA"], api_key=key, start_date="2012-01-03", end_date="2023-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    prices = boeing.get_historical_data()["Close"].astype(float).rename(columns={"BA": "ba", "Benchmark": "index"})
    prices.index = pd.to_datetime(prices.index.astype(str))
    airbus = Toolkit(["AIR.PA"], api_key=key, start_date="2018-01-02", end_date="2023-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    air = airbus.get_historical_data()["Close"]["AIR.PA"].astype(float)
    air.index = pd.to_datetime(air.index.astype(str))
    prices["airbus"] = air.reindex(prices.index).ffill()
    prices = prices.loc["2018-01-02":].dropna()

    # all set to 100 on 8 March 2019, the last close before the Ethiopian Airlines crash of Sunday 10 March
    base = pd.Timestamp("2019-03-08")
    rebased = prices / prices.loc[base] * 100
    rebased["relative"] = rebased["ba"] / rebased["index"] * 100

    def daily(frame):
        frame = frame.copy()
        frame.index = frame.index.strftime("%Y-%m-%d")
        return frame

    # 1. the two crashes, October 2018 to December 2019
    crashes = daily(rebased.loc["2018-10-01":"2019-12-31"])
    out["max-crashes"] = {
        "type": "tabs",
        "title": "Share price of Boeing and the S&P 500 around the two crashes",
        "subtitle": "Daily closing prices without dividends, 8 March 2019 = 100, 1 October 2018 to 31 December 2019, and the share price of Boeing divided by the index",
        "note": [
            "Both lines are set to 100 on Friday 8 March 2019, the last close before Ethiopian Airlines flight 302 crashed on Sunday 10 March. Lion Air flight 610 had crashed on 29 October 2018, on the morning of a trading day in New York.",
            "The second tab divides the Boeing line by the S&P 500 line. A falling line means Boeing did worse than the index, whatever the direction of the market.",
        ],
        "source": NYSE,
        "tabs": [
            tab("Share price", chart("line", "Boeing and the S&P 500", crashes, {"ba": "Boeing", "index": "S&P 500"}, "number", 1)),
            tab("Against the index", chart("line", "Boeing divided by the S&P 500", crashes, {"relative": "Boeing relative to the S&P 500"}, "number", 1)),
        ],
    }

    # 2. revenue and operating income, 2015 to 2023
    income = statement(boeing.get_income_statement(), "2012", "2023")
    accounts = pd.DataFrame(
        {
            "revenue": income["Revenue"] / 1e9,
            "operating": income["Operating Income"] / 1e9,
            "net": income["Net Income"] / 1e9,
            "margin": income["Operating Income"] / income["Revenue"],
        }
    ).loc["2015":"2023"]
    # the third tab runs to 2025, the rest of the article stops at 2023
    later = Toolkit(["BA"], api_key=key, start_date="2015-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")
    l_income = statement(later.get_income_statement(), "2015", "2025")
    l_accounts = pd.DataFrame({"revenue": l_income["Revenue"] / 1e9, "operating": l_income["Operating Income"] / 1e9})
    out["max-income"] = {
        "type": "tabs",
        "title": "Boeing's revenue and operating income",
        "subtitle": "Per year, 2015 to 2023, in billions of US dollars, and operating income as a share of revenue; in the third tab revenue and operating income from 2015 to 2025",
        "note": [
            "Boeing's financial year is the calendar year. Operating income is the loss or earnings from operations in Boeing's own accounts, before interest and tax.",
            "Boeing booked most of the compensation it agreed with airlines for the grounding as a reduction of revenue, so part of the fall in revenue in 2019 is a charge and not lost sales.",
            "The losses of 2020 and later also include the fall in air travel during the Covid-19 pandemic and charges on the 777X and 787 programmes.",
            "Operating income of 2025 includes a gain of $9.6 billion on the sale of Boeing's Digital Aviation Solutions business. Boeing delivered 806 commercial planes in 2018, 380 in 2019 and 157 in 2020. About 400 finished MAX planes were in storage in December 2019.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("2015 to 2023", chart("bar", "Revenue and operating income", accounts, {"revenue": "Revenue", "operating": "Operating income"}, "number", 2)),
            tab("Operating margin", chart("bar", "Operating income as a share of revenue", accounts, {"margin": "Operating margin"}, "percent", 4)),
            tab("2015 to 2025", chart("bar", "Revenue and operating income, 2015 to 2025", l_accounts, {"revenue": "Revenue", "operating": "Operating income"}, "number", 2)),
        ],
    }

    # 3. debt, cash and shareholder payouts
    balance = statement(boeing.get_balance_sheet_statement(), "2012", "2023")
    cash = statement(boeing.get_cash_flow_statement(), "2012", "2023")
    sheet = pd.DataFrame(
        {
            "debt": balance["Total Debt"] / 1e9,
            "cash": balance["Cash and Short Term Investments"] / 1e9,
            "equity": balance["Total Shareholder Equity"] / 1e9,
        }
    ).loc["2015":"2023"]
    flows = pd.DataFrame(
        {
            "operations": cash["Cash Flow from Operations"] / 1e9,
            "payouts": -(cash["Common Stock Purchased"] + cash["Dividends Paid"]) / 1e9,
            "borrowed": cash["Net Debt Issued"] / 1e9,
        }
    ).loc["2015":"2023"]
    out["max-debt"] = {
        "type": "tabs",
        "title": "Boeing's debt, cash and shareholder payouts",
        "subtitle": "At the end of each year, 2015 to 2023, in billions of US dollars: total debt, cash and short-term investments, and shareholders' equity; cash from operations, buybacks and dividends, and net borrowing per year",
        "note": [
            "Total debt includes short-term debt and lease obligations. Shareholders' equity is the book value: it turned negative at the end of 2019, after years in which Boeing returned more cash than it earned and the losses of the grounding were taken off retained earnings.",
            "Buybacks and dividends are the cash paid in each year. Boeing paused its buybacks in April 2019 and suspended its dividend on 20 March 2020. The last dividend was paid in the first quarter of 2020. From 2013 to 2019 the buybacks came to $43.4 billion and the dividends to $20.8 billion, against a net income of $38.5 billion.",
        ],
        "source": "Boeing annual reports via FinancialModelingPrep",
        "tabs": [
            tab("Debt, cash and equity", chart("bar", "Total debt, cash and shareholders' equity", sheet, {"debt": "Total debt", "cash": "Cash and short-term investments", "equity": "Shareholders' equity"}, "number", 2)),
            tab("Cash flow", chart("bar", "Cash from operations, buybacks and dividends, and net borrowing", flows, {"operations": "Cash from operations", "payouts": "Buybacks and dividends", "borrowed": "Net borrowing"}, "number", 2)),
        ],
    }

    # 4. the shares to the end of 2023, against the S&P 500 and Airbus, weekly
    weekly = rebased.loc["2018-01-02":"2023-12-31"]
    weekly = weekly.groupby(weekly.index.to_period("W-FRI")).tail(1)
    out["max-years"] = {
        "type": "line",
        "title": "Share price of Boeing, Airbus and the S&P 500",
        "subtitle": "Weekly closing prices without dividends, 8 March 2019 = 100, January 2018 to 29 December 2023, Boeing and the S&P 500 in US dollars, Airbus in euros",
        "note": [
            "Each point is the last close of a week. All three lines are set to 100 on 8 March 2019, the last close before the second crash.",
            "Airbus trades in Paris in euros. Its line is shown in its own currency, so it leaves out the moves of the euro against the dollar.",
            "The Covid-19 pandemic hit both aircraft makers from March 2020. Airbus is in the chart as the company that went through the pandemic without a grounded best-seller.",
        ],
        "source": PRICES,
        "x": [str(d.date()) for d in weekly.index],
        "series": [
            {"name": "Boeing", "data": values(weekly["ba"], 1)},
            {"name": "Airbus", "data": values(weekly["airbus"], 1)},
            {"name": "S&P 500", "data": values(weekly["index"], 1)},
        ],
        "format": "number",
    }

    # 5. then and now: RTX after the powder metal problem in Pratt & Whitney's geared turbofan
    rtx = Toolkit(["RTX"], api_key=key, start_date="2021-01-04", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    r_prices = rtx.get_historical_data()["Close"].astype(float).rename(columns={"RTX": "rtx", "Benchmark": "index"}).dropna()
    r_prices.index = pd.to_datetime(r_prices.index.astype(str))
    r_base = pd.Timestamp("2023-07-24")
    r_rebased = r_prices / r_prices.loc[r_base] * 100
    r_income = statement(rtx.get_income_statement(), "2019", "2024")
    r_accounts = pd.DataFrame({"operating": r_income["Operating Income"] / 1e9, "net": r_income["Net Income"] / 1e9}).loc["2021":"2024"]
    out["max-then-now"] = {
        "type": "tabs",
        "title": "RTX after the engine recall",
        "subtitle": "Daily closing prices without dividends, 24 July 2023 = 100, 3 July 2023 to 31 December 2024; operating income and net income per year, 2021 to 2024, in billions of US dollars",
        "note": [
            "Both lines are set to 100 on 24 July 2023, the last close before RTX reported the problem with its results on the morning of 25 July.",
            "RTX booked a charge of $2.9 billion before tax for the engine problem in the third quarter of 2023, its 51% share of the engine programme, mostly as a reduction of sales. That is why revenue and operating income dip in 2023.",
        ],
        "source": RTX,
        "tabs": [
            tab("Share price", chart("line", "RTX and the S&P 500", daily(r_rebased.loc["2023-07-03":"2024-12-31"]), {"rtx": "RTX", "index": "S&P 500"}, "number", 1)),
            tab("Profit, 2021 to 2024", chart("bar", "Operating income and net income", r_accounts, {"operating": "Operating income", "net": "Net income"}, "number", 2)),
        ],
    }

    # the numbers the text uses
    s = prices["ba"]
    r = rebased
    low_2019 = r["ba"].loc[base:"2019-12-31"].idxmin()
    low_2020 = r["ba"].loc["2020"].idxmin()
    r_low = r_rebased["rtx"].loc[r_base:].idxmin()
    back = r_rebased["rtx"].loc[r_low:]
    q = Toolkit(["RTX"], api_key=key, start_date="2022-01-03", end_date="2024-12-31", quarterly=True, enforce_source="FinancialModelingPrep").get_income_statement()
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "lion_air_day": round(s.loc["2018-10-29"] / s.loc["2018-10-26"] - 1, 4),
        "record_close": [str(s.loc["2018":"2019-03-09"].idxmax().date()), round(s.loc["2018":"2019-03-09"].max(), 2)],
        "two_days": round(s.loc["2019-03-12"] / s.loc[base] - 1, 4),
        "mar11": round(s.loc["2019-03-11"] / s.loc[base] - 1, 4),
        "low_2019": [str(low_2019.date()), round(r.loc[low_2019, "ba"], 1)],
        "end_2019": r.loc["2019-12-31"].round(1).to_dict(),
        "low_2020": [str(low_2020.date()), round(r.loc[low_2020, "ba"], 1), round(s.loc[low_2020], 2), round(r.loc[low_2020, "airbus"], 1), round(r.loc[low_2020, "index"], 1)],
        "ungrounding": r.loc["2020-11-18"].round(1).to_dict(),
        "end_2023": r.loc["2023-12-29"].round(1).to_dict(),
        "close": {d: round(s.loc[d], 2) for d in ["2019-03-08", "2019-03-01", "2020-11-18", "2023-12-29"]},
        "accounts": accounts.round(3).to_dict(),
        "accounts_to_2025": l_accounts.round(3).to_dict(),
        "sheet": sheet.round(2).to_dict(),
        "flows": flows.round(2).to_dict(),
        "buybacks_2013_2019": round(-cash.loc["2013":"2019", "Common Stock Purchased"].sum() / 1e9, 2),
        "dividends_2013_2019": round(-cash.loc["2013":"2019", "Dividends Paid"].sum() / 1e9, 2),
        "net_income_2013_2019": round(income.loc["2013":"2019", "Net Income"].sum() / 1e9, 2),
        "cfo_2013_2018": round(cash.loc["2013":"2018", "Cash Flow from Operations"].sum() / 1e9, 2),
        "losses_2019_2023": round(income.loc["2019":"2023", "Net Income"].sum() / 1e9, 2),
        "shares": (income["Weighted Average Shares"] / 1e6).round(1).to_dict(),
        "interest": (income["Interest Expense"] / 1e9).round(2).to_dict(),
        "rtx_day": round(r_prices["rtx"].loc["2023-07-25"] / r_prices["rtx"].loc[r_base] - 1, 4),
        "rtx_low": [str(r_low.date()), round(r_rebased.loc[r_low, "rtx"], 1), round(r_rebased.loc[r_low, "index"], 1)],
        "rtx_back_100": str(back[back >= 100].index[0].date()) if (back >= 100).any() else None,
        "rtx_sep11": round(r_prices["rtx"].loc["2023-09-11"] / r_prices["rtx"].loc["2023-09-08"] - 1, 4),
        "rtx_end_2023": r_rebased.loc["2023-12-29"].round(1).to_dict(),
        "rtx_end_2024": r_rebased.loc["2024-12-31"].round(1).to_dict(),
        "rtx_accounts": (r_income[["Revenue", "Operating Income", "Net Income"]] / 1e9).round(2).to_dict(),
        "rtx_quarters": {str(k): v for k, v in (q.loc[["Revenue", "Operating Income", "Net Income"]] / 1e9).round(2).T.to_dict(orient="index").items()},
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=str))

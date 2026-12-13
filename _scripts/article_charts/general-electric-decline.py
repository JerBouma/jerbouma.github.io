"""The charts of /articles/general-electric-decline.

Writes assets/data/article-charts/general-electric-decline.json and nothing else. The annual
statements and daily prices of General Electric and Siemens and the S&P 500 come through the
Finance Toolkit and need a FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/general-electric-decline.py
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

SLUG = "general-electric-decline"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FILINGS = "General Electric annual reports (Form 10-K) via FinancialModelingPrep"
SHARE_PRICES = "Daily closing prices: General Electric via Yahoo Finance, S&P 500 via FinancialModelingPrep"
SIEMENS = "Siemens annual reports via FinancialModelingPrep"

CAPITAL_NOTE = "The figures are those of the whole group, with GE Capital included. Almost all of the debt was GE Capital's."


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


def statements(toolkit):
    income = toolkit.get_income_statement().T.astype(float)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    cash_flow = toolkit.get_cash_flow_statement().T.astype(float)
    for frame in (income, balance, cash_flow):
        frame.index = frame.index.astype(str)
    return income, balance, cash_flow


def charts() -> dict:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    ge = Toolkit(["GE"], api_key=key, start_date="1990-01-01", end_date="2024-12-31", benchmark_ticker="^GSPC")
    income, balance, cash_flow = statements(ge)
    income = income.loc["1990":"2024"]
    balance = balance.loc["1990":"2024"]
    cash_flow = cash_flow.loc["1990":"2024"]

    # 1. net income
    profit = pd.DataFrame({"net": income["Net Income"]})
    out["ge-income"] = chart(
        "bar",
        "Net income of General Electric",
        profit,
        {"net": "Net income"},
        "usd",
        0,
        subtitle="General Electric, calendar years 1990 to 2024, in US dollars",
        note=[
            "Net income is after tax, as attributed to ordinary shareholders, and includes the results of businesses that were sold or spun off.",
            "Some years carry the restated figure of a later annual report, which can differ from the first one by a few hundred million dollars.",
        ],
        source=FILINGS,
    )

    # 2. debt and equity
    debt = pd.DataFrame({"debt": balance["Total Debt"], "equity": balance["Total Shareholder Equity"], "assets": balance["Total Assets"]})
    debt["multiple"] = debt["debt"] / debt["equity"]
    out["ge-debt"] = {
        "type": "tabs",
        "title": "Debt and equity of General Electric",
        "subtitle": "General Electric including GE Capital, end of calendar years 1990 to 2024: in US dollars, and debt as a multiple of shareholders' equity",
        "note": [
            CAPITAL_NOTE,
            "Debt is short-term and long-term borrowing together. Equity is the shareholders' equity of General Electric without minority interests.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Debt and equity", chart("line", "Debt and shareholders' equity", debt, {"debt": "Debt", "equity": "Shareholders' equity"}, "usd", 0, directLabels=False)),
            tab("Debt to equity", chart("line", "Debt as a multiple of shareholders' equity", debt, {"multiple": "Debt to equity"}, "multiple", 2)),
        ],
    }

    # 3. dividends and share buybacks
    payout = pd.DataFrame({"dividends": -cash_flow["Dividends Paid"], "buybacks": -cash_flow["Common Stock Purchased"]}).loc["2005":"2024"]
    out["ge-payout"] = chart(
        "bar",
        "Dividends and share buybacks of General Electric",
        payout,
        {"dividends": "Dividends paid", "buybacks": "Shares bought back"},
        "usd",
        0,
        subtitle="General Electric, calendar years 2005 to 2024, cash paid in US dollars",
        note=[
            "Both series come from the cash flow statement: dividends paid to shareholders and cash spent on buying back GE's own shares.",
            "The exchange of GE shares for shares of Synchrony Financial in November 2015 is not in the buybacks, because no cash was paid.",
        ],
        source=FILINGS,
    )

    # 4. the share price against the S&P 500
    # requested from 2000, GE's prices and dividends come from Yahoo Finance and are complete; a request from 1990 misses the dividends before 2007
    recent = Toolkit(["GE"], api_key=key, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")
    history = recent.get_historical_data()["Close"].astype(float)
    history.index = history.index.astype(str)
    history = history.rename(columns={"GE": "ge", "Benchmark": "index"}).loc["2000-01-03":"2025-12-31"].dropna()
    prices = history.loc[:"2024-12-31"]
    rebased = prices.loc["2000-08-28":] / prices.loc["2000-08-28"] * 100
    # the same series to the end of 2025, for the paragraph on where it stands
    to_date = history.loc["2000-08-28":] / history.loc["2000-08-28"] * 100
    out["ge-shares"] = {
        "type": "tabs",
        "title": "Share price of General Electric and the S&P 500",
        "subtitle": "Daily closing prices without dividends, 28 August 2000 = 100: to the end of 2009, and to the end of 2024 and of 2025 on a logarithmic axis",
        "note": [
            "Both lines are set to 100 on 28 August 2000, the highest close of General Electric in this series. Dividends are left out of both.",
            "The GE price is adjusted for the 1-for-8 reverse split of 2021 and for the spin-offs of GE HealthCare in January 2023 and GE Vernova in April 2024, so the line does not drop on the days the new shares were handed out.",
            "The second and third tabs have a logarithmic axis, on which equal distances are equal percentage changes.",
        ],
        "source": SHARE_PRICES,
        "tabs": [
            tab("2000 to 2009", chart("line", "General Electric and the S&P 500", rebased.loc[:"2009-12-31"], {"ge": "General Electric", "index": "S&P 500"}, "number", 1)),
            tab("2000 to 2024", chart("line", "General Electric and the S&P 500", rebased, {"ge": "General Electric", "index": "S&P 500"}, "number", 1, log=True)),
            tab("2000 to 2025", chart("line", "General Electric and the S&P 500", to_date, {"ge": "General Electric", "index": "S&P 500"}, "number", 1, log=True)),
        ],
    }

    # 5. then and now: Siemens, which split in three between 2018 and 2020
    siemens = Toolkit(["SIE.DE"], api_key=key, start_date="2005-01-01", end_date="2024-12-31", benchmark_ticker=None, convert_currency=False)
    s_income, s_balance, _ = statements(siemens)
    german = pd.DataFrame(
        {
            "net": s_income["Net Income"] / 1e9,
            "debt": s_balance["Total Debt"] / 1e9,
            "equity": s_balance["Total Shareholder Equity"] / 1e9,
        }
    ).loc["2005":"2024"]
    german["multiple"] = german["debt"] / german["equity"]
    compare = pd.DataFrame({"siemens": german["multiple"], "ge": debt["multiple"].loc["2005":"2024"]})
    out["ge-then-now"] = {
        "type": "tabs",
        "title": "Debt, equity and net income of Siemens",
        "subtitle": "Siemens, fiscal years to 30 September of 2005 to 2024, in billions of euros; debt as a multiple of shareholders' equity next to General Electric",
        "note": [
            "Siemens' fiscal year ends on 30 September, so 2020 is the year to 30 September 2020, two days after Siemens Energy began trading.",
            "Debt is short-term and long-term borrowing together. General Electric's multiple is that of the end of each calendar year.",
        ],
        "source": SIEMENS + "; " + FILINGS,
        "tabs": [
            tab("Debt to equity", chart("line", "Debt as a multiple of shareholders' equity", compare, {"siemens": "Siemens", "ge": "General Electric"}, "multiple", 2, directLabels=False)),
            tab("Debt and equity", chart("line", "Debt and shareholders' equity", german, {"debt": "Debt", "equity": "Shareholders' equity"}, "count", 1)),
            tab("Net income", chart("bar", "Net income", german, {"net": "Net income"}, "count", 1)),
        ],
    }

    # the numbers the text uses
    adjusted = recent.get_historical_data()["Adj Close"]["GE"].astype(float)
    adjusted.index = adjusted.index.astype(str)
    close = prices["ge"]
    index = prices["index"]
    change = close.pct_change()
    n = income["Net Income"]

    def move(series, start, end):
        return round(series.loc[end] / series.loc[start] - 1, 4)

    s_close = siemens.get_historical_data()["Close"].astype(float)
    s_close.index = s_close.index.astype(str)

    dates = ["2000-08-28", "2001-09-07", "2002-10-09", "2007-10-09", "2008-09-30", "2008-10-01", "2009-02-27", "2009-03-05", "2009-12-31", "2015-04-09", "2015-04-10", "2016-07-20", "2016-12-30", "2017-06-12", "2017-11-13", "2017-12-29", "2018-06-26", "2018-10-01", "2018-12-11", "2018-12-31", "2020-05-15", "2021-11-09", "2022-12-30", "2024-04-02", "2024-12-31"]
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "net income (m)": (n / 1e6).round(0).to_dict(),
        "revenue (m)": (income["Revenue"] / 1e6).round(0).to_dict(),
        "net income 2000 to 2007": move(n, "2000", "2007"),
        "sum net income 2015-2021, 2017-2019, 2000-2008, 1990-2014": (n.loc["2015":"2021"].sum() / 1e6, n.loc["2017":"2019"].sum() / 1e6, n.loc["2000":"2008"].sum() / 1e6, n.loc["1990":"2014"].sum() / 1e6),
        "loss years": [y for y in n.index if n[y] < 0],
        "debt (m)": (debt["debt"] / 1e6).round(0).to_dict(),
        "equity (m)": (debt["equity"] / 1e6).round(0).to_dict(),
        "assets (m)": (debt["assets"] / 1e6).round(0).to_dict(),
        "debt to equity": debt["multiple"].round(2).to_dict(),
        "debt to assets": (debt["debt"] / debt["assets"]).round(3).to_dict(),
        "short-term debt (m)": (balance["Short Term Debt"] / 1e6).round(0).to_dict(),
        "short share of debt": (balance["Short Term Debt"] / balance["Total Debt"]).round(3).to_dict(),
        "debt 2000 to 2008": move(debt["debt"], "2000", "2008"),
        "debt 2008 to 2016, 2008 to 2024": (move(debt["debt"], "2008", "2016"), move(debt["debt"], "2008", "2024")),
        "roe": (n / debt["equity"]).round(3).to_dict(),
        "roa": (n / debt["assets"]).round(4).to_dict(),
        "dividends (m)": (payout["dividends"] / 1e6).round(0).to_dict(),
        "buybacks (m)": (payout["buybacks"] / 1e6).round(0).to_dict(),
        "dividends+buybacks 2005-2008, 2015-2017, 2005-2017": ((payout.sum(axis=1).loc["2005":"2008"].sum()) / 1e6, payout.sum(axis=1).loc["2015":"2017"].sum() / 1e6, payout.sum(axis=1).loc["2005":"2017"].sum() / 1e6),
        "net income 2005-2008, 2015-2017": (n.loc["2005":"2008"].sum() / 1e6, n.loc["2015":"2017"].sum() / 1e6),
        "cash from operations (m)": (cash_flow["Cash Flow from Operations"] / 1e6).round(0).to_dict(),
        "high 2000-2024": (close.max(), close.idxmax()),
        "low 2000-2024": (close.min(), close.idxmin()),
        "low 2000-2009": (close.loc[:"2009-12-31"].min(), close.loc[:"2009-12-31"].idxmin()),
        "low 2010-2019": (close.loc["2010-01-01":"2019-12-31"].min(), close.loc["2010-01-01":"2019-12-31"].idxmin()),
        "high 2010-2019": (close.loc["2010-01-01":"2019-12-31"].max(), close.loc["2010-01-01":"2019-12-31"].idxmax()),
        "high 2003-2008": (close.loc["2003-01-01":"2008-12-31"].max(), close.loc["2003-01-01":"2008-12-31"].idxmax()),
        "index high 2007": (index.loc["2007-01-01":"2007-12-31"].max(), index.loc["2007-01-01":"2007-12-31"].idxmax()),
        "rebased": {d: (round(rebased.loc[d, "ge"], 1), round(rebased.loc[d, "index"], 1)) for d in dates},
        "end of 2025 rebased": to_date.loc["2025-12-31"].round(1).to_dict(),
        "first close above the record": to_date["ge"].iloc[1:][to_date["ge"].iloc[1:] > 100].index[0],
        "change in 2025": move(history["ge"], "2024-12-31", "2025-12-31"),
        "largest one-day rises and falls 2000-2024": (change.sort_values().tail(4).round(4).to_dict(), change.sort_values().head(4).round(4).to_dict()),
        "high 2016 to low 2018": move(close, "2016-07-20", "2018-12-11"),
        "index 2016-07-20 to 2018-12-11": move(index, "2016-07-20", "2018-12-11"),
        "2016-07-19 and 2018-12-12 rebased, change": (round(rebased.loc["2016-07-19", "ge"], 1), round(rebased.loc["2018-12-12", "ge"], 1), move(close, "2016-07-19", "2018-12-12"), move(index, "2016-07-19", "2018-12-12")),
        "with dividends reinvested, 2000-08-28 to 2024-12-31": round(float(adjusted.loc["2024-12-31"] / adjusted.loc["2000-08-28"] - 1), 4),
        "low 2020 to end 2024, multiple": round(close.loc["2024-12-31"] / close.loc["2020-05-15"], 2),
        "2007: roe, roa, assets to equity, short debt to equity": (round(n["2007"] / debt.loc["2007", "equity"], 4), round(n["2007"] / debt.loc["2007", "assets"], 4), round(debt.loc["2007", "assets"] / debt.loc["2007", "equity"], 2), round(balance.loc["2007", "Short Term Debt"] / debt.loc["2007", "equity"], 2)),
        "average close 2016, 2018": (round(close.loc["2016-01-01":"2016-12-31"].mean(), 2), round(close.loc["2018-01-01":"2018-12-31"].mean(), 2), round(close.loc["2018-12-11"] / close.loc["2016-01-01":"2016-12-31"].mean() - 1, 4)),
        "siemens (bn euro)": german.round(2).to_dict(),
        "siemens close 2018-03-15, 2020-09-25, 2020-09-28, 2024-09-30": [(d, round(float(s_close.loc[d].iloc[0] if hasattr(s_close.loc[d], "iloc") else s_close.loc[d]), 2)) for d in ["2018-03-15", "2020-09-25", "2020-09-28", "2024-09-30"]],
    }
    for name, value in summary.items():
        print(name, ":", value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

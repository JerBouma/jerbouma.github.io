"""The charts of /articles/exxon-valdez-1989.

Writes assets/data/article-charts/exxon-valdez-1989.json and nothing else. The daily prices of
Exxon, Vale, the S&P 500 and the Ibovespa and the annual statements of both companies come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/exxon-valdez-1989.py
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

SLUG = "exxon-valdez-1989"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PRICES = "Daily closing prices via FinancialModelingPrep"
FILINGS = "Exxon annual reports via FinancialModelingPrep"
VALE = "Daily closing prices and Vale annual reports via FinancialModelingPrep"

SPLIT_NOTE = (
    "The prices are adjusted for the two share splits of 1997 and 2001, which together made four shares out of one, "
    "and rounded to whole cents: the close of 23 March 1989 is 11.13, or $44.52 in the shares of the time. One cent "
    "is about 0.1% of that price."
)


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


def move(series, start, end):
    return round(series.loc[end] / series.loc[start] - 1, 4)


def first_back(frame, column, start, level=100):
    later = frame.loc[start:]
    hits = later[later[column] >= level]
    return hits.index[0] if len(hits) else None


def charts() -> dict:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    company = Toolkit(["XOM"], api_key=key, start_date="1985-01-01", end_date="1994-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    history = company.get_historical_data()
    prices = history["Close"].astype(float)
    prices.index = prices.index.astype(str)
    prices = prices.rename(columns={"XOM": "xom", "Benchmark": "index"}).dropna()
    volume = history["Volume"]["XOM"].astype(float)
    volume.index = volume.index.astype(str)
    dividends = history["Dividends"]["XOM"].astype(float)
    dividends.index = dividends.index.astype(str)

    # both set to 100 on 23 March 1989, the last close before the spill (24 March was Good Friday)
    base = "1989-03-23"
    rebased = prices / prices.loc[base] * 100
    rebased["relative"] = rebased["xom"] / rebased["index"] * 100

    # 1. the weeks after the spill
    weeks = rebased.loc["1989-03-01":"1989-06-30"]
    traded = pd.DataFrame({"volume": volume.loc["1989-03-01":"1989-06-30"] / 1e6})
    out["xv-spill"] = {
        "type": "tabs",
        "title": "Share price of Exxon and the S&P 500 after the spill",
        "subtitle": "Daily closing prices without dividends, 23 March 1989 = 100, and shares of Exxon traded per day in millions, 1 March to 30 June 1989",
        "note": [
            "Both lines are set to 100 on 23 March 1989, the last close before the Exxon Valdez ran aground shortly after midnight on 24 March. That day was Good Friday and the New York Stock Exchange was closed, so the first close after the spill is that of 27 March.",
            SPLIT_NOTE,
            "The shares traded are counted in the shares that exist after the splits, four for each share of 1989.",
        ],
        "source": PRICES,
        "tabs": [
            tab("Share price", chart("line", "Exxon and the S&P 500", weeks, {"xom": "Exxon", "index": "S&P 500"}, "number", 1)),
            tab("Shares traded", chart("bar", "Shares of Exxon traded per day", traded, {"volume": "Shares traded (millions)"}, "number", 1)),
        ],
    }

    # 2. the accounts, 1985 to 1994
    income = company.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    income = income.loc["1985":"1994"]
    accounts = pd.DataFrame(
        {
            "operating": income["Operating Income"] / 1e9,
            "other": income["Total Other Income Expenses"] / 1e9,
            "net": income["Net Income"] / 1e9,
        }
    )
    out["xv-profit"] = {
        "type": "bar",
        "title": "Exxon's operating income, other income and expenses, and net income",
        "subtitle": "Per year, 1985 to 1994, in billions of US dollars",
        "note": [
            "Operating income is the result of the operations before the items the accounts show below it. The spill costs of 1989 are in the line of other income and expenses, which turned from a gain of $0.1 billion in 1988 to a cost of $3.0 billion in 1989.",
            "Net income is after tax and after the share of minority shareholders. Exxon's financial year is the calendar year.",
            "The statements in this source start in 1985.",
        ],
        "source": FILINGS,
        "x": list(accounts.index),
        "series": [
            {"name": "Operating income", "data": values(accounts["operating"], 2)},
            {"name": "Other income and expenses", "data": values(accounts["other"], 2)},
            {"name": "Net income", "data": values(accounts["net"], 2)},
        ],
        "format": "number",
    }

    # 3. the years after: total return against the S&P 500 total return index
    returns = Toolkit(["XOM"], api_key=key, start_date="1988-01-01", end_date="1994-12-31", benchmark_ticker="^SP500TR", enforce_source="FinancialModelingPrep")
    total = returns.get_historical_data()
    total = pd.DataFrame({"xom": total["Adj Close"]["XOM"], "index": total["Close"]["Benchmark"]}).astype(float).dropna()
    total.index = total.index.astype(str)
    t_rebased = total / total.loc[base] * 100
    t_rebased["relative"] = t_rebased["xom"] / t_rebased["index"] * 100
    years = t_rebased.loc["1988-01-04":"1994-12-30"]
    # the same ratio to the end of 2025, at month ends, on Yahoo Finance: the adjusted close of
    # FinancialModelingPrep for Exxon breaks on 2 January 2008
    longer = Toolkit(["XOM"], start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker="^SP500TR", enforce_source="YahooFinance")
    long_total = longer.get_historical_data()["Adj Close"][["XOM", "Benchmark"]].astype(float).dropna()
    long_total.index = long_total.index.astype(str)
    long_rebased = long_total / long_total.loc[base] * 100
    long_relative = long_rebased["XOM"] / long_rebased["Benchmark"] * 100
    month_ends = pd.DataFrame({"relative": long_relative.groupby(long_relative.index.str[:7]).last()})
    print("to 2025: total return rebased", long_rebased.iloc[-1].round(2).to_dict(), "relative", round(long_relative.iloc[-1], 1), "end 2008", round(month_ends.loc["2008-12", "relative"], 1))
    out["xv-years"] = {
        "type": "tabs",
        "title": "Total return of Exxon and the S&P 500 after the spill",
        "subtitle": "Daily, dividends reinvested, 23 March 1989 = 100, 4 January 1988 to 30 December 1994, and the return of Exxon divided by that of the index; in the third tab at month ends to December 2025",
        "note": [
            "Exxon's line is its share price with each dividend reinvested on the day the shares went ex-dividend. The S&P 500 line is the total return index, which reinvests the dividends of the companies in the index. The data of that index starts on 4 January 1988.",
            "The second tab divides the first line by the second. A falling line means Exxon did worse than the index, whatever the direction of the market, and 100 is the ratio of 23 March 1989.",
            "Exxon paid out about 5% of its share price a year in dividends in these years, against about 3.5% for the index, so a comparison of share prices alone would put Exxon well behind.",
            "The third tab runs the ratio of the second to December 2025, at month ends, on prices from Yahoo Finance. The adjusted prices of FinancialModelingPrep for Exxon break on 2 January 2008, which would halve the return from that day on.",
        ],
        "source": "Daily prices and dividends via FinancialModelingPrep (third tab: Yahoo Finance), S&P 500 Total Return index",
        "tabs": [
            tab("Total return", chart("line", "Exxon and the S&P 500, dividends reinvested", years, {"xom": "Exxon", "index": "S&P 500 total return"}, "number", 1)),
            tab("Against the index", chart("line", "Exxon divided by the S&P 500, dividends reinvested", years, {"relative": "Exxon relative to the S&P 500"}, "number", 1)),
            tab("Against the index, to 2025", chart("line", "Exxon divided by the S&P 500, 1988 to 2025", month_ends, {"relative": "Exxon relative to the S&P 500"}, "number", 1)),
        ],
    }

    # 4. then and now: Vale after the dam collapse at Brumadinho on 25 January 2019
    mine = Toolkit(["VALE3.SA"], api_key=key, start_date="2016-01-01", end_date="2020-12-31", benchmark_ticker="^BVSP", convert_currency=False, enforce_source="FinancialModelingPrep")
    v_prices = mine.get_historical_data()["Close"].astype(float)
    v_prices.index = v_prices.index.astype(str)
    v_prices = v_prices.rename(columns={"VALE3.SA": "vale", "Benchmark": "index"}).dropna()
    v_base = "2019-01-24"
    v_rebased = v_prices / v_prices.loc[v_base] * 100
    v_income = mine.get_income_statement().T.astype(float)
    v_income.index = v_income.index.astype(str)
    v_income = v_income.loc["2016":"2020"]
    v_accounts = pd.DataFrame(
        {
            "operating": v_income["Operating Income"] / 1e9,
            "net": v_income["Net Income"] / 1e9,
        }
    )
    out["xv-then-now"] = {
        "type": "tabs",
        "title": "Vale after the dam collapse at Brumadinho",
        "subtitle": "Daily closing prices in São Paulo without dividends, 24 January 2019 = 100, 2 January 2019 to 30 December 2020; operating income and net income per year, 2016 to 2020, in billions of US dollars",
        "note": [
            "Both lines are set to 100 on 24 January 2019. The dam failed around midday on 25 January, a holiday in São Paulo on which the exchange was closed, so the first close after the collapse is that of 28 January.",
            "Vale reports in US dollars. Its financial year is the calendar year.",
            "The Ibovespa fell further than Vale in the market fall of March 2020, which lifts the ratio of the two in that month.",
        ],
        "source": VALE,
        "tabs": [
            tab("Share price", chart("line", "Vale and the Ibovespa", v_rebased.loc["2019-01-02":"2020-12-30"], {"vale": "Vale", "index": "Ibovespa"}, "number", 1)),
            tab("Profit, 2016 to 2020", chart("bar", "Operating income and net income", v_accounts, {"operating": "Operating income", "net": "Net income"}, "number", 2)),
        ],
    }

    # the numbers the text uses
    close = prices["xom"]
    index = prices["index"]
    change = close.pct_change()
    back = first_back(rebased, "xom", "1989-03-28")
    v_close = v_prices["vale"]
    v_back = first_back(v_rebased, "vale", "2019-01-28")
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "closes 22, 23, 27 Mar 1989": (close.loc["1989-03-22"], close.loc["1989-03-23"], close.loc["1989-03-27"]),
        "in 1989 dollars (x4)": {d: round(close.loc[d] * 4, 3) for d in ["1989-03-23", "1989-03-27", "1989-04-11", "1989-04-21", "1994-09-15", "1994-09-16"]},
        "27 Mar: xom, index": (move(close, base, "1989-03-27"), move(index, base, "1989-03-27")),
        "low after spill to June": (close.loc[base:"1989-06-30"].min(), close.loc[base:"1989-06-30"].idxmin(), move(close, base, close.loc[base:"1989-06-30"].idxmin()), move(index, base, close.loc[base:"1989-06-30"].idxmin())),
        "first close back (from 28 Mar)": back,
        "trading days to that": len(close.loc[base:back]) - 1,
        "rebased on dates": {d: rebased.loc[d].round(1).to_dict() for d in ["1989-03-31", "1989-04-11", "1989-04-21", "1989-06-08", "1989-06-30", "1989-12-29"]},
        "relative low to June": (round(rebased["relative"].loc[base:"1989-06-30"].min(), 1), rebased["relative"].loc[base:"1989-06-30"].idxmin()),
        "largest one-day falls 1985-1994": change.loc["1985":"1994"].sort_values().head(5).round(4).to_dict(),
        "spill-week daily changes": change.loc["1989-03-27":"1989-04-14"].round(4).to_dict(),
        "median volume 3 Jan to 23 Mar 1989 (m)": round(volume.loc["1989-01-03":base].median() / 1e6, 2),
        "max volume 27 Mar to 30 Jun (m)": (volume.loc["1989-03-27":"1989-06-30"].max() / 1e6, volume.loc["1989-03-27":"1989-06-30"].idxmax()),
        "volume 27 Mar to 7 Apr (m)": (volume.loc["1989-03-27":"1989-04-07"] / 1e6).round(2).to_dict(),
        "dividends 1988-1991": dividends[dividends > 0].loc["1988":"1991"].to_dict(),
        "weighted shares 1989 (m, in 1989 shares)": round(income.loc["1989", "Weighted Average Shares"] / 4e6, 1),
        "operating income (bn)": accounts["operating"].round(3).to_dict(),
        "other (bn)": accounts["other"].round(3).to_dict(),
        "net income (bn)": accounts["net"].round(3).to_dict(),
        "pre-tax (bn)": (income["Income Before Tax"] / 1e9).round(3).to_dict(),
        "tax (bn)": (income["Income Tax Expense"] / 1e9).round(3).to_dict(),
        "revenue (bn)": (income["Revenue"] / 1e9).round(3).to_dict(),
        "net income 1988 to 1989, 1989 to 1990": (move(income["Net Income"], "1988", "1989"), move(income["Net Income"], "1989", "1990")),
        "operating income 1988 to 1989": move(income["Operating Income"], "1988", "1989"),
        "total return rebased": {d: t_rebased.loc[d].round(1).to_dict() for d in ["1988-01-04", "1989-12-29", "1990-09-24", "1990-12-31", "1991-12-31", "1993-12-31", "1994-09-15", "1994-09-16", "1994-12-30"]},
        "total return relative low/high after spill": (round(t_rebased["relative"].loc[base:].min(), 1), t_rebased["relative"].loc[base:].idxmin(), round(t_rebased["relative"].loc[base:].max(), 1), t_rebased["relative"].loc[base:].idxmax()),
        "relative 4 Jan 1988 (total return)": round(t_rebased.loc["1988-01-04", "relative"], 1),
        "price-only rebased 30 Dec 1994": rebased.loc["1994-12-30"].round(1).to_dict(),
        "Sep 1994 closes and change": {d: (close.loc[d], round(change.loc[d], 4), round(index.pct_change().loc[d], 4)) for d in ["1994-09-13", "1994-09-14", "1994-09-15", "1994-09-16", "1994-09-19", "1994-09-20"]},
        "vale closes": {d: v_close.loc[d] for d in ["2019-01-24", "2019-01-28", "2019-01-29", "2019-12-30", "2020-12-30"]},
        "vale 24 Jan to 28 Jan, index": (move(v_close, v_base, "2019-01-28"), move(v_prices["index"], v_base, "2019-01-28")),
        "vale low 2019": (v_close.loc[v_base:"2019-12-31"].min(), v_close.loc[v_base:"2019-12-31"].idxmin(), move(v_close, v_base, v_close.loc[v_base:"2019-12-31"].idxmin())),
        "vale first back": v_back,
        "vale trading days to back": len(v_close.loc[v_base:v_back]) - 1,
        "vale rebased dates": {d: v_rebased.loc[d].round(1).to_dict() for d in ["2019-12-30", "2020-01-17", "2020-03-23", "2020-12-30"]},
        "vale accounts (bn)": v_accounts.round(3).to_dict(),
        "vale other (bn)": (v_income["Total Other Income Expenses"] / 1e9).round(3).to_dict(),
        "vale revenue (bn)": (v_income["Revenue"] / 1e9).round(3).to_dict(),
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

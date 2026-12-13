"""The charts of /articles/tylenol-recall-1982.

Writes assets/data/article-charts/tylenol-recall-1982.json and nothing else. The daily prices of
Johnson & Johnson, Bridgestone, the S&P 500 and the Nikkei 225 and the annual statements of both
companies come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/tylenol-recall-1982.py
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

SLUG = "tylenol-recall-1982"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PRICES = "Daily closing prices via FinancialModelingPrep"
LONG_PRICES = "Daily closing prices via FinancialModelingPrep, and via Yahoo Finance in the third tab"
FILINGS = "Johnson & Johnson annual reports via FinancialModelingPrep"
BRIDGESTONE = "Daily closing prices and Bridgestone annual reports via FinancialModelingPrep"

SPLIT_NOTE = (
    "The prices are adjusted for the share splits since 1982, which together made 16 shares out of one, and rounded to "
    "whole cents: the close of 29 September 1982 is 2.88. One cent is about 0.4% of that price, so the changes in the "
    "share price are given in whole percentages."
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


def charts() -> dict:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    company = Toolkit(["JNJ"], api_key=key, start_date="1980-01-01", end_date="1992-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    history = company.get_historical_data()
    prices = history["Close"].astype(float)
    prices.index = prices.index.astype(str)
    prices = prices.rename(columns={"JNJ": "jnj", "Benchmark": "index"}).dropna()
    volume = history["Volume"]["JNJ"].astype(float)
    volume.index = volume.index.astype(str)

    # both set to 100 on 29 September 1982, the last close before the deaths were linked to Tylenol
    base = "1982-09-29"
    rebased = prices / prices.loc[base] * 100
    rebased["relative"] = rebased["jnj"] / rebased["index"] * 100

    # 1. the weeks around the recall
    weeks = rebased.loc["1982-09-01":"1982-12-31"]
    traded = pd.DataFrame({"volume": volume.loc["1982-09-01":"1982-12-31"] / 1e6})
    out["tyl-recall"] = {
        "type": "tabs",
        "title": "Share price of Johnson & Johnson and the S&P 500 around the recall",
        "subtitle": "Daily closing prices without dividends, 29 September 1982 = 100, and shares traded per day in millions, 1 September to 31 December 1982",
        "note": [
            "Both lines are set to 100 on 29 September 1982, the last close before the deaths were linked to Tylenol on 30 September.",
            SPLIT_NOTE,
            "The shares traded are counted in the shares that exist after the later splits, 16 for each share of 1982.",
        ],
        "source": PRICES,
        "tabs": [
            tab("Share price", chart("line", "Johnson & Johnson and the S&P 500", weeks, {"jnj": "Johnson & Johnson", "index": "S&P 500"}, "number", 1)),
            tab("Shares traded", chart("bar", "Shares of Johnson & Johnson traded per day", traded, {"volume": "Shares traded (millions)"}, "number", 1)),
        ],
    }

    # 2. the two years after, and the decade against the index
    after = rebased.loc[base:"1984-12-31"]
    decade = rebased.loc["1980-01-02":"1990-12-31"]
    # the same ratio to the end of 2025, at the last close of each month. FinancialModelingPrep returns about 19 years
    # per request, so this one comes from Yahoo Finance
    recent = Toolkit(["JNJ"], api_key=key, start_date="1980-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="YahooFinance")
    long_prices = recent.get_historical_data()["Close"].astype(float)
    long_prices.index = long_prices.index.astype(str)
    long_prices = long_prices.rename(columns={"JNJ": "jnj", "Benchmark": "index"}).dropna()
    long_rebased = long_prices / long_prices.loc[base] * 100
    long_rebased["relative"] = long_rebased["jnj"] / long_rebased["index"] * 100
    month_ends = long_rebased.groupby(long_rebased.index.str[:7]).tail(1)
    out["tyl-after"] = {
        "type": "tabs",
        "title": "Share price of Johnson & Johnson and the S&P 500 after the recall",
        "subtitle": "Daily closing prices without dividends, 29 September 1982 = 100: both to the end of 1984, and the share price divided by the index from 1980 to 1990 and, at the end of each month, to 2025",
        "note": [
            "The second and third tabs divide the rebased share price by the rebased index. A falling line means the shares did worse than the S&P 500, whatever the direction of the market, and 100 is the ratio of 29 September 1982.",
            SPLIT_NOTE,
            "Dividends are left out on both sides. Johnson & Johnson paid about 2% of its share price a year in the 1980s.",
        ],
        "source": LONG_PRICES,
        "tabs": [
            tab("1982 to 1984", chart("line", "Johnson & Johnson and the S&P 500", after, {"jnj": "Johnson & Johnson", "index": "S&P 500"}, "number", 1)),
            tab("Against the index, 1980 to 1990", chart("line", "Johnson & Johnson divided by the S&P 500", decade, {"relative": "Johnson & Johnson relative to the S&P 500"}, "number", 1)),
            tab("Against the index, 1980 to 2025", chart("line", "Johnson & Johnson divided by the S&P 500", month_ends, {"relative": "Johnson & Johnson relative to the S&P 500"}, "number", 1)),
        ],
    }

    # 3. the second poisoning, February 1986, and the accounts around it
    income = company.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    income = income.loc["1985":"1989"]
    accounts = pd.DataFrame(
        {
            "revenue": income["Revenue"],
            "net": income["Net Income"],
            "operating": income["Operating Income"],
        }
    )
    base_1986 = "1986-02-07"
    second = (prices.loc["1986-01-02":"1986-04-30"] / prices.loc[base_1986] * 100)
    out["tyl-1986"] = {
        "type": "tabs",
        "title": "Johnson & Johnson around the second poisoning",
        "subtitle": "Daily closing prices without dividends, 7 February 1986 = 100, 2 January to 30 April 1986; operating income and net income per year, 1985 to 1989, in US dollars",
        "note": [
            "Both lines are set to 100 on 7 February 1986, the last close before the death in Yonkers on 8 February.",
            "Operating income is before the charges of 1986, which the accounts show below it. Net income is after those charges and after tax.",
            "The statements start in 1985, so the years of the first recall are not in the second tab.",
        ],
        "source": "Daily closing prices and Johnson & Johnson annual reports via FinancialModelingPrep",
        "tabs": [
            tab("Share price, 1986", chart("line", "Johnson & Johnson and the S&P 500", second, {"jnj": "Johnson & Johnson", "index": "S&P 500"}, "number", 1)),
            tab("Profit, 1985 to 1989", chart("bar", "Operating income and net income", accounts, {"operating": "Operating income", "net": "Net income"}, "usd", 0)),
        ],
    }

    # 4. then and now: Bridgestone after the Firestone recall of August 2000
    tyres = Toolkit(["5108.T"], api_key=key, start_date="2000-01-01", end_date="2005-12-31", benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")
    t_prices = tyres.get_historical_data()["Close"].astype(float)
    t_prices.index = t_prices.index.astype(str)
    t_prices = t_prices.rename(columns={"5108.T": "bridgestone", "Benchmark": "index"}).dropna()
    t_base = "2000-08-08"
    t_rebased = t_prices / t_prices.loc[t_base] * 100
    t_income = tyres.get_income_statement().T.astype(float)
    t_income.index = t_income.index.astype(str)
    t_income = t_income.loc["2000":"2005"]
    t_accounts = pd.DataFrame(
        {
            "operating": t_income["Operating Income"] / 1e9,
            "net": t_income["Net Income"] / 1e9,
            "other": t_income["Total Other Income Expenses"] / 1e9,
        }
    )
    out["tyl-then-now"] = {
        "type": "tabs",
        "title": "Bridgestone after the Firestone recall",
        "subtitle": "Daily closing prices without dividends, 8 August 2000 = 100, 4 January 2000 to 30 December 2005; operating income and net income per year, 2000 to 2005, in billions of Japanese yen",
        "note": [
            "Both lines are set to 100 on 8 August 2000, the last close in Tokyo before the recall was announced in Washington on 9 August.",
            "Operating income is before the losses on the recall and on the American business, which Bridgestone booked below it as extraordinary items.",
            "Bridgestone's financial year is the calendar year.",
        ],
        "source": BRIDGESTONE,
        "tabs": [
            tab("Share price", chart("line", "Bridgestone and the Nikkei 225", t_rebased.loc["2000-01-04":"2005-12-30"], {"bridgestone": "Bridgestone", "index": "Nikkei 225"}, "number", 1)),
            tab("Profit, 2000 to 2005", chart("bar", "Operating income and net income", t_accounts, {"operating": "Operating income", "net": "Net income"}, "number", 1)),
        ],
    }

    # the numbers the text uses
    close = prices["jnj"]
    index = prices["index"]
    change = close.pct_change()

    def move(series, start, end):
        return round(series.loc[end] / series.loc[start] - 1, 4)

    def first_back(frame, column, start, level=100):
        later = frame.loc[start:]
        hits = later[later[column] >= level]
        return hits.index[0] if len(hits) else None

    t_close = t_prices["bridgestone"]
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "close 28, 29, 30 Sep, 5 Oct 1982": (close.loc["1982-09-28"], close.loc["1982-09-29"], close.loc["1982-09-30"], close.loc["1982-10-05"]),
        "in 1982 dollars (x16)": [round(close.loc[d] * 16, 3) for d in ["1982-09-28", "1982-09-29", "1982-09-30", "1982-10-05", "1982-11-08", "1982-11-11", "1982-12-31", "1984-07-19", "1984-10-16", "1986-02-07", "1986-02-14"]],
        "29 Sep to 30 Sep, to 5 Oct: jnj, index": (move(close, base, "1982-09-30"), move(close, base, "1982-10-05"), move(index, base, "1982-09-30"), move(index, base, "1982-10-05")),
        "low Sep-Dec 1982": (close.loc[base:"1982-12-31"].min(), close.loc[base:"1982-12-31"].idxmin()),
        "first close back at 29 Sep level": first_back(rebased, "jnj", "1982-10-06"),
        "trading days 29 Sep to that day": len(close.loc[base:first_back(rebased, "jnj", "1982-10-06")]) - 1,
        "rebased on 8 Nov, 11 Nov, 31 Dec 1982": {d: rebased.loc[d].round(1).to_dict() for d in ["1982-11-08", "1982-11-11", "1982-12-31"]},
        "relative low Oct 1982": (round(rebased["relative"].loc[base:"1982-12-31"].min(), 1), rebased["relative"].loc[base:"1982-12-31"].idxmin()),
        "largest one-day falls 1980-1992": change.sort_values().head(6).round(4).to_dict(),
        "median volume 4 Jan to 28 Sep 1982 (m)": round(volume.loc["1982-01-04":"1982-09-28"].median() / 1e6, 2),
        "volume 30 Sep to 13 Oct (m)": (volume.loc["1982-09-30":"1982-10-13"] / 1e6).round(1).to_dict(),
        "volume 30 Sep-6 Oct sum (m), in 1982 shares (m)": (round(volume.loc["1982-09-30":"1982-10-06"].sum() / 1e6, 1), round(volume.loc["1982-09-30":"1982-10-06"].sum() / 16e6, 1)),
        "volume max 1980-1992": (volume.loc["1980-01-02":"1992-12-31"].max() / 1e6, volume.loc["1980-01-02":"1992-12-31"].idxmax()),
        "end of years rebased": {d: rebased.loc[d].round(1).to_dict() for d in ["1980-01-02", "1981-12-31", "1982-12-31", "1983-12-30", "1984-12-31", "1985-12-31", "1986-12-31", "1989-12-29", "1990-12-31"]},
        "relative low 1982-1990": (round(rebased["relative"].loc[base:"1990-12-31"].min(), 1), rebased["relative"].loc[base:"1990-12-31"].idxmin()),
        "jnj and index on the relative low": rebased.loc[rebased["relative"].loc[base:"1990-12-31"].idxmin()].round(1).to_dict(),
        "jnj low after recall to 1990": (round(rebased["jnj"].loc["1983-01-03":"1990-12-31"].min(), 1), rebased["jnj"].loc["1983-01-03":"1990-12-31"].idxmin()),
        "jnj high 1983": (round(rebased["jnj"].loc["1982-10-06":"1983-12-30"].max(), 1), rebased["jnj"].loc["1982-10-06":"1983-12-30"].idxmax()),
        "relative first back at 100": first_back(rebased, "relative", "1982-10-06"),
        "jnj last close below 100 (before 1990)": rebased["jnj"].loc[base:"1990-12-31"][rebased["jnj"].loc[base:"1990-12-31"] < 100].index[-1],
        "relative 2 Jan 1980, 31 Dec 1981": (round(rebased.loc["1980-01-02", "relative"], 1), round(rebased.loc["1981-12-31", "relative"], 1)),
        "2 Jan 1980 to 29 Sep 1982: jnj, index": (move(close, "1980-01-02", base), move(index, "1980-01-02", base)),
        "month ends to 2025": len(month_ends),
        "relative at the end of 2023, 2024, 2025": [month_ends["relative"].loc[d].round(1) for d in ["2023-12-29", "2024-12-31", "2025-12-31"]],
        "end of 2025 rebased": month_ends.loc["2025-12-31"].round(1).to_dict(),
        "relative month-end high": (round(month_ends["relative"].max(), 1), month_ends["relative"].idxmax()),
        "last month end below 100": month_ends["relative"][month_ends["relative"] < 100].index[-1],
        "1986 closes": close.loc["1986-02-06":"1986-02-19"].to_dict(),
        "7 Feb to 14 Feb 1986: jnj, index": (move(close, base_1986, "1986-02-14"), move(index, base_1986, "1986-02-14")),
        "14 Feb 1986 one day": round(change.loc["1986-02-14"], 4),
        "1986 low after 7 Feb": (close.loc[base_1986:"1986-04-30"].min(), close.loc[base_1986:"1986-04-30"].idxmin()),
        "1986 first back": first_back(second, "jnj", "1986-02-10"),
        "1986 trading days to back": len(close.loc[base_1986:first_back(second, "jnj", "1986-02-10")]) - 1,
        "1986 rebased 30 Apr": second.loc["1986-04-30"].round(1).to_dict(),
        "revenue (m)": (income["Revenue"] / 1e6).round(1).to_dict(),
        "operating income (m)": (income["Operating Income"] / 1e6).round(1).to_dict(),
        "net income (m)": (income["Net Income"] / 1e6).round(1).to_dict(),
        "other income and expenses (m)": (income["Total Other Income Expenses"] / 1e6).round(1).to_dict(),
        "pre-tax (m)": (income["Income Before Tax"] / 1e6).round(1).to_dict(),
        "net income 1985 to 1986, 1986 to 1987": (move(income["Net Income"], "1985", "1986"), move(income["Net Income"], "1986", "1987")),
        "operating income 1985 to 1986": move(income["Operating Income"], "1985", "1986"),
        "revenue 1985 to 1986": move(income["Revenue"], "1985", "1986"),
        "weighted shares 1985 (m, in 1982 shares)": round(income.loc["1985", "Weighted Average Shares"] / 16e6, 1),
        "bridgestone closes": {d: t_close.loc[d] for d in ["2000-08-04", "2000-08-08", "2000-08-10", "2000-08-31", "2000-09-11", "2000-12-29"]},
        "bridgestone 8 Aug to 10 Aug, 31 Aug, 11 Sep, year end 2000": [move(t_close, t_base, d) for d in ["2000-08-10", "2000-08-31", "2000-09-11", "2000-12-29"]],
        "nikkei same": [move(t_prices["index"], t_base, d) for d in ["2000-08-10", "2000-08-31", "2000-09-11", "2000-12-29"]],
        "bridgestone low": (t_close.loc[t_base:].min(), t_close.loc[t_base:].idxmin(), move(t_close, t_base, t_close.loc[t_base:].idxmin()), move(t_prices["index"], t_base, t_close.loc[t_base:].idxmin())),
        "bridgestone first back": first_back(t_rebased, "bridgestone", "2000-08-10"),
        "nikkei on that day": round(t_rebased.loc[first_back(t_rebased, "bridgestone", "2000-08-10"), "index"], 1),
        "bridgestone end 2005": t_rebased.loc["2005-12-30"].round(1).to_dict(),
        "bridgestone first trading day": t_prices.index[0],
        "bridgestone accounts (bn yen)": t_accounts.round(1).to_dict(),
        "bridgestone pre-tax (bn yen)": (t_income["Income Before Tax"] / 1e9).round(1).to_dict(),
        "bridgestone revenue (bn yen)": (t_income["Revenue"] / 1e9).round(1).to_dict(),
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

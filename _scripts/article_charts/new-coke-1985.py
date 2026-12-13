"""The charts of /articles/new-coke-1985.

Writes assets/data/article-charts/new-coke-1985.json and nothing else. The annual
statements and daily prices of Coca-Cola, PepsiCo, Sonos and the S&P 500 come through the Finance
Toolkit and need a FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/new-coke-1985.py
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

SLUG = "new-coke-1985"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FILINGS = "Coca-Cola annual reports via FinancialModelingPrep"
PRICES = "Daily closing prices via FinancialModelingPrep"
LONG_PRICES = "Daily closing prices via FinancialModelingPrep, and via Yahoo Finance in the third tab"
SONOS = "Sonos quarterly reports (Form 10-Q and 10-K) via FinancialModelingPrep"

CENT_NOTE = "The prices are adjusted for later share splits and rounded to the cent, which is 0.7% of Coca-Cola's adjusted price of 1985 and 0.3% of PepsiCo's. A change of one day is therefore known to about half a percentage point."


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def charts() -> dict:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    cola = Toolkit(["KO", "PEP"], api_key=key, start_date="1984-01-01", end_date="1989-12-31", benchmark_ticker="^GSPC")
    history = cola.get_historical_data()
    history.index = history.index.astype(str)
    prices = history["Close"].astype(float).rename(columns={"KO": "ko", "PEP": "pep", "Benchmark": "index"})
    prices = prices.loc["1984-01-03":"1987-12-31"].dropna()
    volume = history["Volume"].astype(float).rename(columns={"KO": "ko", "PEP": "pep", "Benchmark": "index"})
    base = "1985-04-22"
    rebased = prices / prices.loc[base] * 100
    names = {"ko": "Coca-Cola", "pep": "PepsiCo", "index": "S&P 500"}

    # 1. the year 1985, day by day
    out["nc-days"] = chart(
        "line",
        "Share prices of Coca-Cola and PepsiCo and the S&P 500",
        rebased.loc["1985-01-02":"1985-12-31"],
        names,
        "number",
        1,
        subtitle="Daily closing prices without dividends, 2 January to 31 December 1985, 22 April 1985 = 100",
        directLabels=False,
        note=[
            "All three lines are set to 100 on 22 April 1985, the last close before the new formula was announced. The old formula returned on 11 July 1985. Dividends are left out of all three lines.",
            CENT_NOTE,
        ],
        source=PRICES,
    )

    # 2. four years, and both shares against the index
    relative = pd.DataFrame({"ko": prices["ko"] / prices["index"], "pep": prices["pep"] / prices["index"]})
    relative = relative / relative.loc[base] * 100
    # the same ratio to the end of 2025, at the last close of each month. FinancialModelingPrep repeats one price
    # for both shares from 1994 to 2006 in a request this long, so this one comes from Yahoo Finance
    recent = Toolkit(["KO", "PEP"], api_key=key, start_date="1984-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="YahooFinance")
    long_prices = recent.get_historical_data()["Close"].astype(float)
    long_prices.index = long_prices.index.astype(str)
    long_prices = long_prices.rename(columns={"KO": "ko", "PEP": "pep", "Benchmark": "index"}).dropna()
    long_relative = long_prices[["ko", "pep"]].div(long_prices["index"], axis=0)
    long_relative = long_relative / long_relative.loc[base] * 100
    month_ends = long_relative.groupby(long_relative.index.str[:7]).tail(1)
    out["nc-years"] = {
        "type": "tabs",
        "title": "Coca-Cola and PepsiCo against the S&P 500",
        "subtitle": "Daily closing prices without dividends, 3 January 1984 to 31 December 1987, 22 April 1985 = 100: the share prices, and each share price divided by the S&P 500, in the third tab at the end of each month to December 2025",
        "note": [
            "In the second and third tabs a line above 100 means the share has done better than the S&P 500 since 22 April 1985, and a line below 100 that it has done worse.",
            CENT_NOTE,
        ],
        "source": LONG_PRICES,
        "tabs": [
            tab("Share prices", chart("line", "Share prices and the S&P 500", rebased, names, "number", 1)),
            tab("Against the index, 1984 to 1987", chart("line", "Share price divided by the S&P 500", relative, {"ko": "Coca-Cola", "pep": "PepsiCo"}, "number", 1)),
            tab("Against the index, 1984 to 2025", chart("line", "Share price divided by the S&P 500", month_ends, {"ko": "Coca-Cola", "pep": "PepsiCo"}, "number", 1, directLabels=False)),
        ],
    }

    # 3. the annual accounts of Coca-Cola
    income = cola.get_income_statement().loc["KO"].T.astype(float)
    income.index = income.index.astype(str)
    income = income.loc["1985":"1989"]
    accounts = pd.DataFrame({"revenue": income["Revenue"], "operating": income["Operating Income"]})
    accounts["margin"] = accounts["operating"] / accounts["revenue"]
    out["nc-accounts"] = {
        "type": "tabs",
        "title": "Revenue and operating income of Coca-Cola",
        "subtitle": "The Coca-Cola Company, calendar years 1985 to 1989, in US dollars",
        "note": [
            "The statements in this dataset start in 1985, so the year of the new formula is the first bar and there is no year before it to compare with.",
            "The group changed in these years. The bottling subsidiary Coca-Cola Enterprises sold shares to the public on 21 November 1986, which left Coca-Cola with about 49% of it, and under an agreement of 1 October 1987 the entertainment business was transferred to Tri-Star Pictures. Revenue of 1987 and later is therefore that of a smaller group.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Revenue", chart("bar", "Revenue", accounts, {"revenue": "Revenue"}, "usd", 0)),
            tab("Operating income", chart("bar", "Operating income", accounts, {"operating": "Operating income"}, "usd", 0)),
        ],
    }

    # 4. then and now: Sonos and its redesigned app
    sonos = Toolkit(["SONO"], api_key=key, start_date="2023-01-01", end_date="2025-01-31", benchmark_ticker="^GSPC", quarterly=True)
    s_history = sonos.get_historical_data()
    s_history.index = s_history.index.astype(str)
    s_prices = s_history["Close"].astype(float).rename(columns={"SONO": "sonos", "Benchmark": "index"})
    s_prices = s_prices.loc["2024-01-02":"2025-01-13"].dropna()
    s_base = "2024-05-06"
    s_rebased = s_prices / s_prices.loc[s_base] * 100
    s_income = sonos.get_income_statement().T.astype(float)
    s_income.index = s_income.index.astype(str)
    quarters = pd.DataFrame({"revenue": s_income["Revenue"]}).loc["2023Q1":"2024Q4"]
    quarters["change"] = quarters["revenue"].pct_change(4)
    quarters.index = [f"Q{label[-1]} {label[:4]}" for label in quarters.index]
    out["nc-then-now"] = {
        "type": "tabs",
        "title": "Share price and revenue of Sonos",
        "subtitle": "Daily closing prices of Sonos and the S&P 500, 2 January 2024 to 13 January 2025, 6 May 2024 = 100; revenue per calendar quarter, 2023 and 2024, in US dollars",
        "note": [
            "Both lines are set to 100 on 6 May 2024, the last close before the redesigned app was released. Sonos paid no dividend, and the S&P 500 is shown without dividends.",
            "Sonos closes its fiscal year around the end of September. The quarters are shown by calendar quarter: Q3 2024 is the quarter to 28 September 2024 and Q4 2024 the quarter to 28 December 2024.",
        ],
        "source": "Daily closing prices and Sonos quarterly reports via FinancialModelingPrep",
        "tabs": [
            tab("Share price", chart("line", "Sonos and the S&P 500", s_rebased, {"sonos": "Sonos", "index": "S&P 500"}, "number", 1)),
            tab("Revenue", chart("bar", "Revenue per quarter", quarters, {"revenue": "Revenue"}, "usd", 0)),
        ],
    }

    # the numbers the text uses
    change = prices.pct_change()
    year = change.loc["1985-01-02":"1985-12-31"]
    window = rebased.loc[base:"1985-07-11"]
    rel_window = relative.loc[base:"1985-07-11"]
    before = change.loc["1984-04-25":base]

    def move(frame, start, end):
        return (frame.loc[end] / frame.loc[start] - 1).round(4).to_dict()

    after = relative["ko"].loc["1985-07-12":]
    s_window = s_rebased.loc[s_base:]
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "closes 22, 23 Apr, 3 May, 5, 9, 10, 11 Jul 1985": prices.loc[["1985-04-22", "1985-04-23", "1985-05-03", "1985-07-05", "1985-07-09", "1985-07-10", "1985-07-11"]].to_dict("index"),
        "3 Jan 1984 to 22 Apr 1985": move(prices, "1984-01-03", base),
        "23 Apr 1985": year.loc["1985-04-23"].round(4).to_dict(),
        "days in 1985 on which KO fell at least as much as on 23 Apr": int((year["ko"] <= year.loc["1985-04-23", "ko"]).sum()) - 1,
        "largest falls KO 1985": year["ko"].sort_values().head(6).round(4).to_dict(),
        "largest rises KO 1985": year["ko"].sort_values().tail(4).round(4).to_dict(),
        "trading days 1985": len(year),
        "daily std 251 days to 22 Apr 1985": before.std().round(4).to_dict(),
        "22 Apr to 3 May": move(prices, base, "1985-05-03"),
        "KO low in window": (window["ko"].min(), window["ko"].idxmin()),
        "22 Apr to 5 Jul": move(prices, base, "1985-07-05"),
        "22 Apr to 9 Jul": move(prices, base, "1985-07-09"),
        "22 Apr to 10 Jul": move(prices, base, "1985-07-10"),
        "22 Apr to 11 Jul": move(prices, base, "1985-07-11"),
        "5 Jul to 11 Jul": move(prices, "1985-07-05", "1985-07-11"),
        "8 to 11 Jul daily": change.loc["1985-07-08":"1985-07-11"].round(4).to_dict("index"),
        "relative low in window": (round(rel_window["ko"].min(), 1), rel_window["ko"].idxmin(), round(rel_window["pep"].loc[rel_window["ko"].idxmin()], 1)),
        "relative on 3 May, 9 Jul, 11 Jul, end 1985, 1986, 1987": relative.loc[["1985-05-03", "1985-07-09", "1985-07-11", "1985-12-31", "1986-12-31", "1987-12-31"]].round(1).to_dict("index"),
        "relative KO first back at 100": after[after >= 100].index[0],
        "relative KO low after 11 Jul": (round(after.loc[:"1985-12-31"].min(), 1), after.loc[:"1985-12-31"].idxmin()),
        "trading days 22 Apr to that day": len(prices.loc[base:after[after >= 100].index[0]]) - 1,
        "rebased 3 Jan 1984, end 1984, 1985, 1986, 1987": rebased.loc[["1984-01-03", "1984-12-31", "1985-12-31", "1986-12-31", "1987-12-31"]].round(1).to_dict("index"),
        "relative 3 Jan 1984, end 1984": relative.loc[["1984-01-03", "1984-12-31"]].round(1).to_dict("index"),
        "month ends to 2025": len(month_ends),
        "relative month-end high KO": (round(month_ends["ko"].max(), 1), month_ends["ko"].idxmax()),
        "relative at the end of 2024, 2025": month_ends.loc[["2024-12-31", "2025-12-31"]].round(1).to_dict("index"),
        "volume KO 22-26 Apr, 8-12 Jul (m)": (volume["ko"].loc["1985-04-22":"1985-04-26"] / 1e6).round(1).to_dict() | (volume["ko"].loc["1985-07-08":"1985-07-12"] / 1e6).round(1).to_dict(),
        "volume KO mean Jan-Mar 1985 (m)": round(volume["ko"].loc["1985-01-02":"1985-03-29"].mean() / 1e6, 1),
        "revenue (m)": (accounts["revenue"] / 1e6).round(0).to_dict(),
        "operating income (m)": (accounts["operating"] / 1e6).round(0).to_dict(),
        "operating margin": accounts["margin"].round(4).to_dict(),
        "revenue, operating income 1985 to 1986": (round(accounts.loc["1986", "revenue"] / accounts.loc["1985", "revenue"] - 1, 4), round(accounts.loc["1986", "operating"] / accounts.loc["1985", "operating"] - 1, 4)),
        "net income (m)": (income["Net Income"] / 1e6).round(0).to_dict(),
        "sonos closes": s_prices.loc[["2024-05-06", "2024-05-07", "2024-08-07", "2024-08-08", "2024-08-22", "2024-12-31", "2025-01-13"]].to_dict("index"),
        "sonos low": (round(s_window["sonos"].min(), 1), s_window["sonos"].idxmin(), round(s_window.loc[s_window["sonos"].idxmin(), "index"], 1)),
        "sonos rebased 7 Aug, 8 Aug, 13 Jan": s_rebased.loc[["2024-08-07", "2024-08-08", "2025-01-13"]].round(1).to_dict("index"),
        "sonos ever back at 100 after 7 May": bool((s_window["sonos"].loc["2024-05-08":] >= 100).any()),
        "sonos max after 7 May": (round(s_window["sonos"].loc["2024-05-08":].max(), 1), s_window["sonos"].loc["2024-05-08":].idxmax()),
        "sonos revenue (m)": (quarters["revenue"] / 1e6).round(1).to_dict(),
        "sonos revenue change on a year": quarters["change"].round(4).to_dict(),
        "sonos calendar 2024 H2 vs 2023 H2": round(quarters["revenue"].iloc[6:8].sum() / quarters["revenue"].iloc[2:4].sum() - 1, 4),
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

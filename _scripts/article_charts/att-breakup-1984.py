"""The charts of /articles/att-breakup-1984.

Writes assets/data/article-charts/att-breakup-1984.json and nothing else. The daily prices and
annual statements of Southwestern Bell (ticker T), Bell Atlantic (ticker VZ), eBay, PayPal and the
S&P 500 come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/att-breakup-1984.py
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

SLUG = "att-breakup-1984"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PRICES = "Daily closing prices via FinancialModelingPrep"
FILINGS = "Annual reports of Southwestern Bell and Bell Atlantic via FinancialModelingPrep"

TICKER_NOTE = "Southwestern Bell is the company behind the ticker T: it was renamed SBC Communications, bought AT&T Corp. on 18 November 2005 and took its name. Bell Atlantic is the company behind the ticker VZ, which became Verizon Communications on 30 June 2000. The AT&T that was broken up, and the five other regional companies, have no prices in this dataset."
DIVIDEND_NOTE = "The prices are adjusted for later share splits and spin-offs and leave out dividends, and the S&P 500 is the price index. The regional companies paid a higher dividend than the average share in the index, so the lines understate their lead."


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

    bells = Toolkit(["T", "VZ"], api_key=key, start_date="1983-11-01", end_date="1996-12-31", benchmark_ticker="^GSPC")
    history = bells.get_historical_data()
    history.index = history.index.astype(str)
    columns = {"T": "swb", "VZ": "ba", "Benchmark": "index"}
    prices = history["Close"].astype(float).rename(columns=columns)
    prices = prices.loc["1983-11-21":"1996-02-08"].dropna()
    base = "1983-12-30"
    rebased = prices / prices.loc[base] * 100
    relative = pd.DataFrame({"swb": prices["swb"] / prices["index"], "ba": prices["ba"] / prices["index"]})
    relative = relative / relative.loc[base] * 100
    names = {"swb": "Southwestern Bell", "ba": "Bell Atlantic", "index": "S&P 500"}
    pair = {"swb": "Southwestern Bell", "ba": "Bell Atlantic"}

    # 1. the first six years
    six = slice("1983-11-21", "1989-12-29")
    out["att-shares"] = {
        "type": "tabs",
        "title": "Share prices of Southwestern Bell and Bell Atlantic and the S&P 500",
        "subtitle": "Daily closing prices without dividends, 21 November 1983 to 29 December 1989, 30 December 1983 = 100: the share prices, and each share price divided by the S&P 500",
        "note": [
            "All lines are set to 100 on 30 December 1983, the last close before the breakup took effect on 1 January 1984. The prices of the regional shares start on 21 November 1983.",
            TICKER_NOTE,
            DIVIDEND_NOTE,
        ],
        "source": PRICES,
        "tabs": [
            tab("Share prices", chart("line", "Share prices and the S&P 500", rebased.loc[six], names, "number", 1)),
            tab("Against the index", chart("line", "Share price divided by the S&P 500", relative.loc[six], pair, "number", 1)),
        ],
    }

    # 2. the multiple and the earnings behind it
    income = bells.get_income_statement()
    eps = income.xs("EPS Diluted", level=1).T.astype(float)
    eps.index = eps.index.astype(str)
    eps = eps.rename(columns=columns).loc["1985":"1992"]
    year_end_prices = prices[["swb", "ba"]].groupby(prices.index.str[:4]).last().loc["1985":"1992"]
    ratio = year_end_prices / eps
    treasury = bells.get_treasury_data()
    treasury.index = treasury.index.astype(str)
    ten_year = treasury["Close"]["10 Year"].astype(float)
    out["att-multiple"] = {
        "type": "tabs",
        "title": "Price-to-earnings ratio and earnings per share of Southwestern Bell and Bell Atlantic",
        "subtitle": "Closing price at the end of each year divided by the diluted earnings per share of that year, and those earnings per share in US dollars, 1985 to 1992",
        "note": [
            "The statements in this dataset start in 1985, so the multiple at the breakup itself cannot be calculated. The chart stops at 1992 because the dataset shows a loss for Southwestern Bell in 1993 and for Bell Atlantic in 1994, and a multiple of a loss says nothing.",
            "Bell Atlantic earned $1.36 a share in 1989 after $1.67 in 1988, which lifts its multiple for 1989. On the earnings of 1988 the multiple at the end of 1989 would be 15.0. Both amounts are adjusted for later share splits.",
            "Earnings per share and prices are both adjusted for later share splits and spin-offs, so the dollar amounts are lower than those reported at the time. The ratio is not affected. Turned around, Southwestern Bell's ratio is an earnings yield of 11.8% at the end of 1985 and 5.7% at the end of 1989. The yield on a 10-year US Treasury bond went from 9.00% to 7.93% between the same two days, so the fall in interest rates explains a small part of the change.",
        ],
        "source": "Daily closing prices and annual reports of Southwestern Bell and Bell Atlantic via FinancialModelingPrep",
        "tabs": [
            tab("Price-to-earnings ratio", chart("line", "Price-to-earnings ratio at the end of the year", ratio, pair, "number", 1)),
            tab("Earnings per share", chart("bar", "Diluted earnings per share", eps, pair, "number", 2)),
        ],
    }

    # 3. the business: revenue and net income
    statements = {}
    for ticker, name in (("T", "swb"), ("VZ", "ba")):
        frame = income.loc[ticker].T.astype(float)
        frame.index = frame.index.astype(str)
        statements[name] = frame.loc["1985":"1992"]
    revenue = pd.DataFrame({name: frame["Revenue"] for name, frame in statements.items()})
    net_income = pd.DataFrame({name: frame["Net Income"] for name, frame in statements.items()})
    margin = net_income / revenue
    out["att-accounts"] = {
        "type": "tabs",
        "title": "Revenue and net income of Southwestern Bell and Bell Atlantic",
        "subtitle": "Calendar years 1985 to 1992, in US dollars",
        "note": [
            "The statements in this dataset start in 1985, the second year after the breakup.",
            "For Southwestern Bell the dataset shows lower revenue in 1988 than in the years around it ($7.3 billion after $8.0 billion in 1987). I could not check that year against a filing and read the series from its first and last year.",
            "Revenue grew 3.4% a year at Southwestern Bell and 4.8% a year at Bell Atlantic from 1985 to 1992. Net income was 12.6% of revenue at Southwestern Bell in 1985 and 13.0% in 1992, and at Bell Atlantic 12.0% and 10.6%.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Revenue", chart("bar", "Revenue", revenue, pair, "usd", 0)),
            tab("Net income", chart("bar", "Net income", net_income, pair, "usd", 0)),
        ],
    }

    # 4. the whole period under the decree, against the index, and the same series to December 2025
    later = Toolkit(["T", "VZ"], api_key=key, start_date="1983-11-01", end_date="2025-12-31", benchmark_ticker="^GSPC")
    later_history = later.get_historical_data()
    later_history.index = later_history.index.astype(str)
    later_prices = later_history["Close"].astype(float).rename(columns=columns).loc["1983-11-21":"2025-12-31"].dropna()
    later_relative = pd.DataFrame({name: later_prices[name] / later_prices["index"] for name in pair})
    later_relative = later_relative / later_relative.loc[base] * 100
    month_ends = later_relative.groupby(later_relative.index.str[:7]).last()
    out["att-decree"] = {
        "type": "tabs",
        "title": "Southwestern Bell and Bell Atlantic against the S&P 500",
        "note": [
            "A line above 100 means the share has done better than the S&P 500 since 30 December 1983, and a rising line that it is doing better than the index at that moment. The first tab ends on 8 February 1996, the day the Telecommunications Act of 1996 replaced the decree.",
            DIVIDEND_NOTE,
            "Dividends count for far more over the 42 years of the second tab than over the years of the first, so without them its lines miss much more of what a shareholder earned. In the second tab Southwestern Bell is the company called AT&T from 2005 and Bell Atlantic is Verizon. On 31 December 2025 Southwestern Bell stood at 6.7 times its close of 30 December 1983, Bell Atlantic at 5.6 times and the S&P 500 at 41.5 times, all without dividends. At a month end Bell Atlantic was last ahead of the index in September 2001 and Southwestern Bell in March 2009.",
        ],
        "source": PRICES,
        "tabs": [
            tab("1983 to 1996", chart("line", "Southwestern Bell and Bell Atlantic against the S&P 500", relative, pair, "number", 1,
                subtitle="Daily closing price without dividends divided by the S&P 500, 21 November 1983 to 8 February 1996, 30 December 1983 = 100",
                directLabels=False)),
            tab("1983 to 2025", chart("line", "Southwestern Bell and Bell Atlantic against the S&P 500", month_ends, pair, "number", 1,
                subtitle="Month-end closing price without dividends divided by the S&P 500, November 1983 to December 2025, 30 December 1983 = 100",
                directLabels=False)),
        ],
    }
    print("to December 2025, times 30 Dec 1983:", (later_prices.loc["2025-12-31"] / later_prices.loc[base]).round(2).to_dict())
    print("to December 2025, against the index:", later_relative.loc["2025-12-31"].round(1).to_dict())
    print("last day at or above the index:", {name: later_relative[name][later_relative[name] >= 100].index[-1] for name in pair})

    # 5. then and now: eBay and PayPal
    pair_2015 = Toolkit(["EBAY", "PYPL"], api_key=key, start_date="2015-01-01", end_date="2022-12-31", benchmark_ticker="^GSPC")
    e_history = pair_2015.get_historical_data()
    e_history.index = e_history.index.astype(str)
    e_columns = {"EBAY": "ebay", "PYPL": "paypal", "Benchmark": "index"}
    e_prices = e_history["Close"].astype(float).rename(columns=e_columns)
    e_prices = e_prices.loc["2015-07-06":"2022-12-30"].dropna()
    e_base = "2015-07-17"
    e_rebased = e_prices / e_prices.loc[e_base] * 100
    e_income = pair_2015.get_income_statement()
    e_eps = e_income.xs("EPS Diluted", level=1).T.astype(float)
    e_eps.index = e_eps.index.astype(str)
    e_eps = e_eps.rename(columns=e_columns).loc["2015":"2022"]
    e_ratio = e_prices[["ebay", "paypal"]].groupby(e_prices.index.str[:4]).last() / e_eps
    e_names = {"paypal": "PayPal", "ebay": "eBay", "index": "S&P 500"}
    out["att-then-now"] = {
        "type": "tabs",
        "title": "Share prices of PayPal and eBay, and PayPal's price-to-earnings ratio",
        "subtitle": "Daily closing prices of PayPal, eBay and the S&P 500 without dividends, 6 July 2015 to 30 December 2022, 17 July 2015 = 100; PayPal's closing price at the end of each year divided by the diluted earnings per share of that year, and those earnings per share in US dollars, 2015 to 2022",
        "note": [
            "All three lines are set to 100 on 17 July 2015, the day eBay distributed the PayPal shares. PayPal's prices from 6 to 17 July 2015 are those of the trading ahead of the distribution, and eBay's prices before the distribution are adjusted for it.",
            "PayPal paid no dividend in these years. eBay paid one from 2019, which the lines leave out, and the S&P 500 is the price index.",
        ],
        "source": "Daily closing prices and PayPal annual reports via FinancialModelingPrep",
        "tabs": [
            tab("Share prices", chart("line", "PayPal, eBay and the S&P 500", e_rebased, e_names, "number", 1)),
            tab("Price-to-earnings ratio", chart("line", "PayPal's price-to-earnings ratio at the end of the year", e_ratio, {"paypal": "PayPal"}, "number", 1)),
            tab("Earnings per share", chart("bar", "PayPal's diluted earnings per share", e_eps, {"paypal": "PayPal"}, "number", 2)),
        ],
    }

    # the numbers the text uses
    year_ends = prices.groupby(prices.index.str[:4]).last()
    by_year = year_ends.pct_change()

    def move(frame, start, end):
        return (frame.loc[end] / frame.loc[start] - 1).round(4).to_dict()

    span = lambda frame, a, b, years: {name: (round(frame.loc[b, name] / frame.loc[a, name] - 1, 4), round((frame.loc[b, name] / frame.loc[a, name]) ** (1 / years) - 1, 4)) for name in frame.columns}
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "first and last day, days": (prices.index[0], prices.index[-1], len(prices)),
        "closes": prices.loc[["1983-11-21", base, "1984-01-03", "1989-12-29", "1996-02-08"]].to_dict("index"),
        "rebased": rebased.loc[["1983-11-21", "1984-01-03", "1984-12-31", "1985-12-31", "1987-10-16", "1987-10-19", "1987-12-31", "1988-12-30", "1989-12-29", "1994-12-30", "1995-12-29", "1996-02-08"]].round(1).to_dict("index"),
        "relative": relative.loc[["1984-12-31", "1985-12-31", "1987-10-16", "1987-10-19", "1988-12-30", "1989-12-29", "1990-12-31", "1993-12-31", "1994-12-30", "1996-02-08"]].round(1).to_dict("index"),
        "30 Dec 1983 to 29 Dec 1989": move(prices, base, "1989-12-29"),
        "30 Dec 1983 to 8 Feb 1996": move(prices, base, "1996-02-08"),
        "29 Dec 1989 to 8 Feb 1996": move(prices, "1989-12-29", "1996-02-08"),
        "31 Dec 1985 to 29 Dec 1989": move(prices, "1985-12-31", "1989-12-29"),
        "31 Dec 1985 to 31 Dec 1992": move(prices, "1985-12-31", "1992-12-31"),
        "by calendar year": by_year.round(4).to_dict("index"),
        "19 Oct 1987": prices.pct_change().loc["1987-10-19"].round(4).to_dict(),
        "relative high": {name: (round(relative[name].max(), 1), relative[name].idxmax()) for name in relative},
        "relative low after 3 Jan 1984": {name: (round(relative[name].loc["1984-01-03":].min(), 1), relative[name].loc["1984-01-03":].idxmin()) for name in relative},
        "days below 100 against the index from 3 Jan 1984": (relative.loc["1984-01-03":] < 100).sum().to_dict(),
        "days below 100 to end 1989": (relative.loc["1984-01-03":"1989-12-29"] < 100).sum().to_dict(),
        "p/e": ratio.round(2).to_dict("index"),
        "eps": eps.round(4).to_dict("index"),
        "eps 1985 to 1989": move(eps, "1985", "1989"),
        "eps 1985 to 1992": move(eps, "1985", "1992"),
        "BA p/e end 1989 on 1988 eps": round(prices.loc["1989-12-29", "ba"] / eps.loc["1988", "ba"], 1),
        "earnings yield": (1 / ratio).round(4).to_dict("index"),
        "10-year Treasury yield": ten_year.loc[["1983-12-30", "1985-12-31", "1989-12-29", "1992-12-31", "1996-02-08"]].round(4).to_dict(),
        "revenue (m)": (revenue / 1e6).round(0).to_dict("index"),
        "net income (m)": (net_income / 1e6).round(0).to_dict("index"),
        "net margin": margin.round(4).to_dict("index"),
        "revenue 1985 to 1992 (total, per year)": span(revenue, "1985", "1992", 7),
        "revenue 1985 to 1987 (total, per year)": span(revenue, "1985", "1987", 2),
        "net income 1985 to 1992 (total, per year)": span(net_income, "1985", "1992", 7),
        "ebay, paypal closes": e_prices.loc[["2015-07-06", e_base, "2015-07-20", "2020-12-31", "2021-07-23", "2022-12-30"]].to_dict("index"),
        "paypal share of the two on 17 Jul 2015": round(e_prices.loc[e_base, "paypal"] / (e_prices.loc[e_base, "paypal"] + e_prices.loc[e_base, "ebay"]), 4),
        "17 Jul 2015 to 30 Dec 2022": move(e_prices, e_base, "2022-12-30"),
        "17 Jul 2015 to 31 Dec 2020": move(e_prices, e_base, "2020-12-31"),
        "paypal high": (round(e_rebased["paypal"].max(), 1), e_rebased["paypal"].idxmax(), round(e_rebased.loc[e_rebased["paypal"].idxmax(), "index"], 1)),
        "paypal high to 30 Dec 2022": round(e_prices.loc["2022-12-30", "paypal"] / e_prices["paypal"].max() - 1, 4),
        "rebased end of years": e_rebased.groupby(e_rebased.index.str[:4]).last().round(1).to_dict("index"),
        "paypal p/e": e_ratio["paypal"].round(1).to_dict(),
        "ebay p/e": e_ratio["ebay"].round(1).to_dict(),
        "paypal eps": e_eps["paypal"].round(2).to_dict(),
        "paypal eps 2015 to 2022, 2015 to 2020": (round(e_eps.loc["2022", "paypal"] / e_eps.loc["2015", "paypal"] - 1, 4), round(e_eps.loc["2020", "paypal"] / e_eps.loc["2015", "paypal"] - 1, 4)),
        "year-end price paypal 2015 to 2022": round(e_prices.loc["2022-12-30", "paypal"] / e_prices.loc["2015-12-31", "paypal"] - 1, 4),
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

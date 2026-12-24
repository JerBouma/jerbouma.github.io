"""The charts of /articles/harley-davidson-1986-listing.

Writes assets/data/article-charts/harley-davidson-1986-listing.json and nothing else.
Prices and statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/harley-davidson-1986-listing.py

Harley-Davidson (HOG): bought from AMF by its managers in June 1981, refinanced by Heller Financial
at the end of 1985, listed in July 1986, bought Holiday Rambler in December 1986 and sold it in
1996, asked for the end of the motorcycle tariff in March 1987, record close on 22 November 2006.
Charts: total debt and equity 1985 to 1990, revenue, net margin and the share price against the
S&P 500 from the first trading day. Ferrari (RACE), listed on 21 October 2015, is the Then and Now.

FinancialModelingPrep's statements for Harley-Davidson start in 1985. Its operating income for
2003 does not agree with the net income of that year, so the margin chart uses net income.
Yahoo Finance's HOG prices start on 8 July 1986.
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

SLUG = "harley-davidson-1986-listing"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def prices(tickers, key, start, end, benchmark):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    data = toolkit.get_historical_data()["Close"].astype(float)
    data.index = pd.to_datetime(data.index.astype(str))
    return data.sort_index()


def month_end(frame):
    out = frame.groupby(frame.index.to_period("M")).last()
    out.index = out.index.strftime("%Y-%m")
    return out


def statements(ticker, key, start):
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    frames = [toolkit.get_income_statement().astype(float), toolkit.get_balance_sheet_statement().astype(float)]
    for frame in frames:
        frame.columns = [str(c) for c in frame.columns]
    return frames


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    income, balance = statements("HOG", key, "1985-01-01")
    years = [str(y) for y in range(1985, 2026)]
    short = [y for y in years if y <= "2006"]

    # 1. Total debt and equity, 1985 to 1990
    early = [str(y) for y in range(1985, 1991)]
    debt = balance.loc["Total Debt", early] / 1e6
    equity = balance.loc["Total Equity", early] / 1e6
    facts["total debt m"] = debt.round(1).to_dict()
    facts["total equity m"] = equity.round(1).to_dict()
    facts["debt to equity"] = (debt / equity).round(2).to_dict()
    out["hog-rescue"] = {
        "type": "bar",
        "title": "Total debt and equity of Harley-Davidson",
        "subtitle": "Millions of US dollars at the end of each year, 1985 to 1990",
        "note": [
            "Total debt is short-term borrowings plus long-term debt; equity is the shareholders' book value. FinancialModelingPrep's statements for Harley-Davidson start in 1985.",
            "The debt at the end of 1986 includes the bonds sold with the shares in July 1986 and the borrowing for Holiday Rambler, bought in December 1986.",
        ],
        "source": SOURCE,
        "x": early,
        "series": [
            {"name": "Total debt", "data": values(debt, 1)},
            {"name": "Equity", "data": values(equity, 1)},
        ],
        "format": "number",
        "markers": [{"x": "1986", "label": "Listing"}],
    }

    # 2. Revenue, 1985 to 2006 and 1985 to 2025
    revenue = income.loc["Revenue", years] / 1e9
    facts["revenue bn"] = revenue.round(3).to_dict()
    facts["revenue 1986-2006 multiple"] = round(float(revenue["2006"] / revenue["1986"]), 1)
    facts["revenue 1996-2006 multiple"] = round(float(revenue["2006"] / revenue["1996"]), 2)
    facts["revenue 2025 vs 2006"] = round(float(revenue["2025"] / revenue["2006"] - 1), 3)
    out["hog-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Harley-Davidson",
        "subtitle": "Billions of US dollars, calendar years",
        "note": [
            "Holiday Rambler, a maker of motorhomes bought in December 1986, is in the figures from 1987 to 1994. From 1995 the figures are for motorcycles and related products only, after the business was sold in 1996.",
            "From 2008 the figures include the interest income of Harley-Davidson Financial Services, which lends to buyers and dealers; before that they leave it out.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1985 to 2006", "x": short, "series": [
                {"name": "Revenue", "data": values(revenue[short], 3)},
            ], "format": "number", "markers": [{"x": "1986", "label": "Listing"}, {"x": "1996", "label": "Holiday Rambler sold"}]},
            {"type": "bar", "label": "1985 to 2025", "x": years, "series": [
                {"name": "Revenue", "data": values(revenue, 3)},
            ], "format": "number", "markers": [{"x": "1986", "label": "Listing"}, {"x": "2006", "label": "Record share price"}]},
        ],
    }

    # 3. Net margin, 1985 to 2006 and 1985 to 2025
    margin = income.loc["Net Income", years] / income.loc["Revenue", years]
    facts["net income m"] = (income.loc["Net Income", years] / 1e6).round(1).to_dict()
    facts["net margin"] = margin.round(4).to_dict()
    facts["eps diluted"] = income.loc["EPS Diluted", ["1986", "2006"]].round(3).to_dict()
    facts["eps multiple"] = round(float(income.loc["EPS Diluted", "2006"] / income.loc["EPS Diluted", "1986"]), 0)
    out["hog-margin"] = {
        "type": "tabs",
        "title": "Net margin of Harley-Davidson",
        "subtitle": "Net income as a percentage of revenue, calendar years",
        "note": [
            "Net income as FinancialModelingPrep reports it. The loss of 1993 comes from a write-off on Holiday Rambler and a one-off charge when the company changed how it books the health care of its retired workers.",
            "Net income includes the profit of the lending arm, Harley-Davidson Financial Services, in every year, but revenue includes its income only from 2008. The margins before 2008 are therefore a little higher than they would be on the later basis.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1985 to 2006", "x": short, "series": [
                {"name": "Net margin", "data": values(margin[short], 4)},
            ], "format": "percent", "markers": [{"x": "1986", "label": "Listing"}]},
            {"type": "bar", "label": "1985 to 2025", "x": years, "series": [
                {"name": "Net margin", "data": values(margin, 4)},
            ], "format": "percent", "markers": [{"x": "2009", "label": "Loss"}]},
        ],
    }

    # 4. Share price against the S&P 500 from 8 July 1986 = 100
    close = prices(["HOG"], key, "1986-07-01", "2025-12-31", "^GSPC")
    close = close.rename(columns={"HOG": "Harley-Davidson", "Benchmark": "S&P 500"})
    names = ["Harley-Davidson", "S&P 500"]
    close = close.loc["1986-07-08":, names].dropna()
    rebased = close / close.iloc[0] * 100
    daily = close.copy()
    daily.index = daily.index.strftime("%Y-%m-%d")
    r = rebased.copy()
    r.index = r.index.strftime("%Y-%m-%d")
    hog = close["Harley-Davidson"]
    peak_day = hog.idxmax()
    facts["first day"] = {"date": close.index[0].strftime("%Y-%m-%d"), **daily.iloc[0].round(4).to_dict()}
    facts["peak"] = {"date": peak_day.strftime("%Y-%m-%d"), "close": round(float(hog.max()), 2), **r.loc[peak_day.strftime("%Y-%m-%d")].round(1).to_dict()}
    facts["rebased year ends"] = {y: r.loc[r.index[r.index.str.startswith(y)][-1]].round(1).to_dict() for y in ["1986", "1987", "1990", "1996", "2000", "2006", "2009", "2025"]}
    low_87 = hog.loc["1987-10-01":"1988-01-31"]
    facts["low after 1987 crash"] = {"date": low_87.idxmin().strftime("%Y-%m-%d"), "close": round(float(low_87.min()), 4)}
    low_09 = hog.loc["2008-01-01":"2009-12-31"]
    facts["low 2009"] = {"date": low_09.idxmin().strftime("%Y-%m-%d"), "close": round(float(low_09.min()), 2), "from peak": round(float(low_09.min() / hog.max() - 1), 3)}
    facts["2025 close"] = round(float(hog.iloc[-1]), 2)
    facts["2025 vs peak"] = round(float(hog.iloc[-1] / hog.max() - 1), 3)
    first = month_end(rebased.loc[:"2006-12-31"])
    full = month_end(rebased)
    out["hog-price"] = {
        "type": "tabs",
        "title": "Share price of Harley-Davidson against the S&P 500",
        "subtitle": "Month-end closes, 8 July 1986 = 100, log scale",
        "note": [
            "Both lines are set to 100 on 8 July 1986, the first day of trading in Harley-Davidson shares. Prices are adjusted for share splits; dividends are left out.",
            "The axis is logarithmic, so equal distances are equal percentage changes.",
        ],
        "source": "Daily prices via Yahoo Finance, data to 31 December 2025",
        "tabs": [
            {"type": "line", "label": "1986 to 2006", "x": list(first.index), "series": [
                {"name": n, "data": values(first[n], 1)} for n in names
            ], "format": "number", "log": True, "markers": [
                {"x": "1987-10", "label": "1987 crash"},
                {"x": "2006-11", "label": "Record"},
            ]},
            {"type": "line", "label": "1986 to 2025", "x": list(full.index), "series": [
                {"name": n, "data": values(full[n], 1)} for n in names
            ], "format": "number", "log": True, "markers": [
                {"x": "2006-11", "label": "Record"},
                {"x": "2009-03", "label": "2009 low"},
            ]},
        ],
    }

    # 5. Then and Now: Ferrari from its listing on 21 October 2015
    race = prices(["RACE"], key, "2015-10-01", "2025-12-31", "^GSPC")
    race = race.rename(columns={"RACE": "Ferrari", "Benchmark": "S&P 500"}).loc["2015-10-21":, ["Ferrari", "S&P 500"]].dropna()
    race_rebased = race / race.iloc[0] * 100
    rr = race_rebased.copy()
    rr.index = rr.index.strftime("%Y-%m-%d")
    facts["RACE first"] = {"date": race.index[0].strftime("%Y-%m-%d"), **race.iloc[0].round(2).to_dict()}
    facts["RACE rebased"] = {y: rr.loc[rr.index[rr.index.str.startswith(y)][-1]].round(1).to_dict() for y in ["2015", "2019", "2022", "2024", "2025"]}
    r_income, _ = statements("RACE", key, "2013-01-01")
    r_years = [str(y) for y in range(2015, 2026)]
    r_margin = r_income.loc["Operating Income", r_years] / r_income.loc["Revenue", r_years]
    facts["RACE revenue bn eur"] = (r_income.loc["Revenue", r_years] / 1e9).round(2).to_dict()
    facts["RACE operating margin"] = r_margin.round(4).to_dict()
    rm = month_end(race_rebased)
    out["hog-race"] = {
        "type": "tabs",
        "title": "Share price and operating margin of Ferrari",
        "subtitle": "Share price against the S&P 500, 21 October 2015 = 100; operating margin, 2015 to 2025",
        "note": [
            "The share price is the New York listing in US dollars, set to 100 on 21 October 2015, the first day of trading, with month-end closes and without dividends.",
            "The operating margin is operating income divided by revenue, both in euros, as FinancialModelingPrep reports them.",
        ],
        "source": "Daily prices via Yahoo Finance, data to 31 December 2025; company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Share price, 2015 to 2025", "x": list(rm.index), "series": [
                {"name": n, "data": values(rm[n], 1)} for n in ["Ferrari", "S&P 500"]
            ], "format": "number", "markers": [{"x": "2020-03", "label": "Pandemic"}]},
            {"type": "bar", "label": "Operating margin, 2015 to 2025", "x": r_years, "series": [
                {"name": "Operating margin", "data": values(r_margin, 4)},
            ], "format": "percent"},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":"), ensure_ascii=False))
    print(json.dumps(facts, indent=1, default=str))

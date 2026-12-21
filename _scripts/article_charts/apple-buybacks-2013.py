"""The charts of /articles/apple-buybacks-2013.

Writes assets/data/article-charts/apple-buybacks-2013.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/apple-buybacks-2013.py

Daily prices come from Yahoo Finance through the Toolkit, yearly statements from
FinancialModelingPrep. Apple's fiscal year ends on the last Saturday of September; Lowe's
year ends around the start of February, and its fiscal 2025 runs to 30 January 2026.
"""

import json
import logging
import os
import sys
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "apple-buybacks-2013"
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
    return frame.loc[start:end].dropna()


def statements(ticker, key, start, end=END) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    cash_flow = toolkit.get_cash_flow_statement().T.astype(float)
    frame = pd.DataFrame({
        "revenue": income["Revenue"],
        "net": income["Net Income"],
        "shares": income["Weighted Average Shares Diluted"],
        "eps": income["EPS Diluted"],
        "cash": balance["Cash and Short Term Investments"] + balance["Long Term Investments"],
        "debt": balance["Total Debt"] - balance["Capital Lease Obligations"].fillna(0),
        "equity": balance["Total Shareholder Equity"],
        "buybacks": -cash_flow["Common Stock Purchased"],
        "dividends": -cash_flow["Dividends Paid"],
        "fcf": cash_flow["Free Cash Flow"],
    })
    frame.index = frame.index.astype(str)
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}
    apple = statements("AAPL", key, "2009-01-01")

    # 1. cash and investments against debt, fiscal 2010 to 2025
    money = apple[["cash", "debt"]].loc["2010":"2025"] / 1e9
    money["net"] = money["cash"] - money["debt"]
    names = {"cash": "Cash and investments", "debt": "Debt"}
    out["abb-cash"] = {
        "type": "tabs",
        "title": "Cash and debt of Apple",
        "subtitle": "Billions of dollars at the end of each fiscal year, 2010 to 2025",
        "note": [
            "Cash and investments are cash and short-term and long-term marketable securities together. At the end of fiscal 2013, $111.3 billion of the $146.8 billion was held by subsidiaries outside the United States, and bringing it home would have cost US tax. The tax law of December 2017 taxed that money once, wherever it was kept.",
            "Debt is the bonds Apple sold from 2013 and its commercial paper, without leases. Apple's fiscal year ends on the last Saturday of September.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Fiscal 2010 to 2023", money.loc["2010":"2023"], names, "number", 2, markers=[{"x": "2013", "label": "Bonds"}, {"x": "2018", "label": "Tax law"}]), "label": "2010 to 2023"},
            {**chart("bar", "Fiscal 2010 to 2025", money, names, "number", 2, markers=[{"x": "2013", "label": "Bonds"}, {"x": "2018", "label": "Tax law"}]), "label": "2010 to 2025"},
        ],
    }
    facts["money bn"] = money.round(1).to_dict()

    # 2. buybacks and dividends against free cash flow, fiscal 2012 to 2025
    paid = pd.DataFrame({
        "returned": apple["buybacks"] + apple["dividends"],
        "fcf": apple["fcf"],
    }).loc["2012":"2025"] / 1e9
    pnames = {"returned": "Buybacks and dividends", "fcf": "Free cash flow"}
    out["abb-return"] = {
        "type": "tabs",
        "title": "Buybacks and dividends of Apple and its free cash flow",
        "subtitle": "Billions of dollars per fiscal year, 2012 to 2025",
        "note": [
            "Buybacks and dividends are the cash Apple paid for its own shares and to its shareholders in the year, from the cash flow statement. Free cash flow is the cash from operations minus capital spending.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Fiscal 2012 to 2023", paid.loc["2012":"2023"], pnames, "number", 2), "label": "2012 to 2023"},
            {**chart("bar", "Fiscal 2012 to 2025", paid, pnames, "number", 2), "label": "2012 to 2025"},
        ],
    }
    facts["buybacks bn"] = (apple["buybacks"] / 1e9).loc["2012":"2025"].round(1).to_dict()
    facts["dividends bn"] = (apple["dividends"] / 1e9).loc["2012":"2025"].round(1).to_dict()
    facts["fcf bn"] = paid["fcf"].round(1).to_dict()
    facts["buybacks sum 2013-2023 bn"] = round(apple["buybacks"].loc["2013":"2023"].sum() / 1e9, 1)
    facts["buybacks sum 2013-2025 bn"] = round(apple["buybacks"].loc["2013":"2025"].sum() / 1e9, 1)
    facts["returned sum 2013-2025 bn"] = round(paid["returned"].loc["2013":"2025"].sum(), 1)
    facts["fcf sum 2013-2025 bn"] = round(paid["fcf"].loc["2013":"2025"].sum(), 1)

    # 3. share count, and net income against earnings per share
    shares = (apple[["shares"]].loc["2012":"2025"] / 1e9)
    growth = pd.DataFrame({
        "net": apple["net"] / apple.loc["2013", "net"] * 100,
        "eps": apple["eps"] / apple.loc["2013", "eps"] * 100,
    }).loc["2013":"2025"]
    out["abb-shares"] = {
        "type": "tabs",
        "title": "Shares of Apple, its net income and earnings per share",
        "subtitle": "Billions of shares, and fiscal 2013 = 100, per fiscal year to 2025",
        "note": [
            "The number of shares is the diluted weighted average over each fiscal year, adjusted for the seven-for-one split of June 2014 and the four-for-one split of August 2020.",
            "Earnings per share is net income divided by that number of shares, so it grows faster than net income when the share count falls. Both are set to 100 in fiscal 2013, the first year of the buybacks.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Shares, fiscal 2012 to 2025", shares, {"shares": "Shares"}, "number", 3, markers=[{"x": "2013", "label": "First buyback"}]), "label": "Shares"},
            {**chart("line", "Net income and earnings per share, fiscal 2013 = 100", growth, {"eps": "Earnings per share", "net": "Net income"}, "number", 1), "label": "Per share"},
        ],
    }
    facts["shares bn"] = shares["shares"].round(3).to_dict()
    facts["shares fall 2012->2023 %"] = round((1 - apple.loc["2023", "shares"] / apple.loc["2012", "shares"]) * 100, 1)
    facts["shares fall 2012->2025 %"] = round((1 - apple.loc["2025", "shares"] / apple.loc["2012", "shares"]) * 100, 1)
    facts["net bn"] = (apple["net"] / 1e9).loc["2012":"2025"].round(2).to_dict()
    facts["eps"] = apple["eps"].loc["2012":"2025"].to_dict()
    facts["growth 2013=100"] = growth.round(1).to_dict()

    # 4. share price against the S&P 500, 22 April 2013 = 100
    price = prices("AAPL", key, "2013-04-22", END)
    rebased = price / price.iloc[0] * 100
    pmarkers = [{"x": "2013-04-23", "label": "Buyback plan"}, {"x": "2018-05-01", "label": "$100 billion"}]
    out["abb-price"] = {
        "type": "tabs",
        "title": "Share price of Apple and the S&P 500",
        "subtitle": "Daily closing price, 22 April 2013 = 100, to 2023 and to 2025",
        "note": [
            "The lines start at the close of 22 April 2013, the day before Apple announced its buyback plan. Prices are adjusted for the splits of 2014 and 2020 and are without dividends.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "22 April 2013 to 29 December 2023", rebased.loc[:"2023-12-29"], {"close": "Apple", "bench": "S&P 500"}, "number", 1, markers=pmarkers), "label": "2013 to 2023"},
            {**chart("line", "22 April 2013 to 31 December 2025", rebased, {"close": "Apple", "bench": "S&P 500"}, "number", 1, markers=pmarkers), "label": "2013 to 2025"},
        ],
    }
    facts["price start"] = price.iloc[0].round(4).to_dict()
    facts["rebased 2023-12-29"] = rebased.loc["2023-12-29"].round(1).to_dict()
    facts["rebased end"] = rebased.iloc[-1].round(1).to_dict()
    facts["low 2013"] = rebased.loc[:"2013-12-31"].min().round(1).to_dict()
    facts["day 2013-04-24"] = rebased.loc["2013-04-23":"2013-05-01"].round(1).to_dict()

    # 5. then and now: Lowe's from fiscal 2017 to 2025
    lowes = statements("LOW", key, "2016-01-01", "2026-03-31").loc["2017":"2025"]
    low = pd.DataFrame({
        "shares": lowes["shares"] / 1e6,
        "debt": lowes["debt"] / 1e9,
        "equity": lowes["equity"] / 1e9,
        "buybacks": lowes["buybacks"] / 1e9,
    })
    low_price = prices("LOW", key, "2018-06-29", END)
    low_rebased = low_price / low_price.iloc[0] * 100
    out["abb-lowes"] = {
        "type": "tabs",
        "title": "Shares, debt and equity of Lowe's and its share price",
        "subtitle": "Fiscal 2017 to 2025, and the share price from 29 June 2018 = 100",
        "note": [
            "What is plotted: the diluted number of shares in millions, debt and equity in billions of dollars at the end of each fiscal year, and the daily closing price against the S&P 500 to 31 December 2025. Lowe's fiscal year ends on the Friday closest to 31 January, so fiscal 2025 runs to 30 January 2026. Debt includes the leases of stores from fiscal 2019.",
            "Equity is the book value of the shareholders' stake: assets minus debts and other liabilities. It turns negative when a company has paid out more, through buybacks and dividends, than it has kept from its profits. Prices are without dividends.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {**chart("bar", "Shares in millions", low, {"shares": "Shares"}, "number", 0, markers=[{"x": "2018", "label": "New chief executive"}]), "label": "Shares"},
            {**chart("bar", "Debt and equity in billions of dollars", low, {"debt": "Debt", "equity": "Equity"}, "number", 2), "label": "Debt"},
            {**chart("line", "29 June 2018 to 31 December 2025", low_rebased, {"close": "Lowe's", "bench": "S&P 500"}, "number", 1), "label": "Share price"},
        ],
    }
    facts["lowes"] = low.round(2).to_dict()
    facts["lowes net bn"] = (lowes["net"] / 1e9).round(2).to_dict()
    facts["lowes eps"] = lowes["eps"].to_dict()
    facts["lowes rebased end"] = low_rebased.iloc[-1].round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    if "--facts" in sys.argv:
        print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

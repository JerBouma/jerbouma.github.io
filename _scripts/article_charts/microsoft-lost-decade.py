"""The charts of /articles/microsoft-lost-decade.

Writes assets/data/article-charts/microsoft-lost-decade.json and nothing else. The daily prices
and dividends of Microsoft, Disney and the S&P 500 and the annual statements and price-to-earnings
ratios of Microsoft and Disney come through the Finance Toolkit and need a FinancialModelingPrep
key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/microsoft-lost-decade.py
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

SLUG = "microsoft-lost-decade"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

NASDAQ = "Daily closing prices on Nasdaq and of the S&P 500 via FinancialModelingPrep"
NASDAQ_AND_YAHOO = NASDAQ + " and, for the third tab, Yahoo Finance"
FILINGS = "Microsoft annual reports via FinancialModelingPrep"
NYSE = "Daily closing prices on the New York Stock Exchange and Disney annual reports via FinancialModelingPrep"

PEAK = pd.Timestamp("1999-12-27")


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


def weekly(frame):
    frame = frame.groupby(frame.index.to_period("W-FRI")).tail(1)
    frame = frame.copy()
    frame.index = [str(d.date()) for d in frame.index]
    return frame


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    toolkit = Toolkit(["MSFT"], api_key=key, start_date="1994-01-01", end_date="2016-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    history = toolkit.get_historical_data()
    prices = pd.DataFrame(
        {
            "msft": history["Close"]["MSFT"].astype(float),
            "adjusted": history["Adj Close"]["MSFT"].astype(float),
            "index": history["Close"]["Benchmark"].astype(float),
        }
    )
    prices.index = pd.to_datetime(prices.index.astype(str))
    prices = prices.dropna()

    # 1. the share price from 1998 to 2016, all set to 100 at the record close of 27 December 1999
    rebased = prices / prices.loc[PEAK] * 100
    weeks = weekly(rebased.loc["1998-03-01":"2016-12-31"])
    # the same share prices to the end of 2025, for the third tab
    later = Toolkit(["MSFT"], api_key=key, start_date="1998-03-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="YahooFinance")
    long_history = later.get_historical_data()["Close"].astype(float).rename(columns={"MSFT": "msft", "Benchmark": "index"}).dropna()
    long_history.index = pd.to_datetime(long_history.index.astype(str))
    long_rebased = long_history / long_history.loc[PEAK] * 100
    long_weeks = weekly(long_rebased.loc["1998-03-01":"2025-12-31"])
    out["mld-price"] = {
        "type": "tabs",
        "title": "Share price of Microsoft and the S&P 500",
        "subtitle": "Weekly closing prices, 27 December 1999 = 100, March 1998 to December 2016 and, in the third tab, to December 2025",
        "note": [
            "Each point is the last close of a week. The lines are set to 100 on 27 December 1999, Microsoft's highest close before 2016. The daily prices of Microsoft in the source start in February 1998.",
            "The first tab leaves dividends out of both lines, and the S&P 500 is a price index. The second tab adds Microsoft's dividends back in, as if each one had been reinvested in the shares on the first day they traded without it, including the special dividend of $3 a share, paid in December 2004.",
            "The third tab runs the lines of the first tab on to 31 December 2025, again without dividends. It uses the closing prices of Yahoo Finance.",
        ],
        "source": NASDAQ_AND_YAHOO,
        "tabs": [
            tab("Share price", chart("line", "Microsoft and the S&P 500", weeks, {"msft": "Microsoft", "index": "S&P 500"}, "number", 1)),
            tab("With dividends", chart("line", "Microsoft with and without dividends", weeks, {"msft": "Share price", "adjusted": "With dividends reinvested"}, "number", 1)),
            tab("1998 to 2025", chart("line", "Microsoft and the S&P 500", long_weeks, {"msft": "Microsoft", "index": "S&P 500"}, "number", 1)),
        ],
    }

    # 2. revenue, net income and earnings per share per fiscal year to 30 June, 1995 to 2014
    income = statement(toolkit.get_income_statement(), "1995", "2016")
    accounts = pd.DataFrame(
        {
            "revenue": income["Revenue"] / 1e9,
            "net": income["Net Income"] / 1e9,
            "eps": income["EPS Diluted"],
            "shares": income["Weighted Average Shares Diluted"] / 1e9,
        }
    )
    ballmer = accounts.loc["1995":"2014"]
    out["mld-earnings"] = {
        "type": "tabs",
        "title": "Microsoft's revenue, net income and earnings per share",
        "subtitle": "Per fiscal year to 30 June, 1995 to 2014; revenue and net income in billions of dollars, earnings per share in dollars",
        "note": [
            "Microsoft's fiscal year ends on 30 June, so 2000 is July 1999 to June 2000. Earnings per share are diluted and adjusted for later share splits, including the two-for-one split of February 2003.",
            "The dip in 2012 is a $6.2 billion write-down of goodwill in Microsoft's online services business, which took $0.73 off earnings per share.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Net income and revenue", chart("bar", "Net income and revenue", ballmer, {"net": "Net income", "revenue": "Revenue"}, "number", 2)),
            tab("Earnings per share", chart("bar", "Diluted earnings per share", ballmer, {"eps": "Earnings per share"}, "number", 2)),
        ],
    }

    # 3. price-to-earnings ratio at the end of each fiscal year, and the price split into earnings and the multiple
    pe = toolkit.ratios.get_price_to_earnings_ratio().loc["MSFT"].astype(float)
    pe.index = pe.index.astype(str)
    fiscal_close = prices["msft"].groupby(prices.index.year).apply(lambda s: s.loc[: f"{s.index[0].year}-06-30"].iloc[-1])
    fiscal_close.index = fiscal_close.index.astype(str)
    split = pd.DataFrame({"price": fiscal_close, "eps": accounts["eps"], "pe": pe}).loc["2000":"2014"]
    split_index = split / split.loc["2000"] * 100
    ratio = pd.DataFrame({"pe": pe}).loc["1998":"2014"]
    out["mld-pe"] = {
        "type": "tabs",
        "title": "Microsoft's price-to-earnings ratio",
        "subtitle": "Share price on the last trading day of June divided by the diluted earnings per share of the fiscal year to June, 1998 to 2014, and the three of them with 2000 = 100",
        "note": [
            "The ratio uses the earnings per share of the fiscal year that has just ended and the share price on its last day, so it looks back, and a one-off charge in a year lifts it. It starts in 1998 because the daily prices of Microsoft in the source start in February 1998.",
            "In the second tab the share price is the earnings per share times the ratio, so the price line is the product of the other two, all set to 100 in the fiscal year to June 2000.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Price-to-earnings ratio", chart("line", "Price-to-earnings ratio", ratio, {"pe": "Price-to-earnings ratio"}, "number", 1)),
            tab("Price, earnings and ratio", chart("line", "Share price, earnings per share and the ratio, 2000 = 100", split_index, {"price": "Share price", "eps": "Earnings per share", "pe": "Price-to-earnings ratio"}, "number", 1)),
        ],
    }

    # 4. cash handed back to shareholders and the number of shares
    cash_flow = statement(toolkit.get_cash_flow_statement(), "1995", "2016")
    payout = pd.DataFrame(
        {
            "buybacks": -cash_flow["Common Stock Purchased"] / 1e9,
            "dividends": -cash_flow["Dividends Paid"] / 1e9,
            "fcf": cash_flow["Free Cash Flow"] / 1e9,
        }
    ).loc["1995":"2014"]
    out["mld-payout"] = {
        "type": "tabs",
        "title": "Microsoft's buybacks, dividends and number of shares",
        "subtitle": "Per fiscal year to 30 June, 1995 to 2014; cash paid in billions of dollars, shares in billions",
        "note": [
            "Buybacks are the cash paid for Microsoft's own shares and dividends the cash paid to shareholders, both from the cash flow statement. Microsoft paid its first dividend on its common shares in March 2003 (the small amounts before that were not paid on the common shares), and the dividends of the fiscal year to June 2005 include the special dividend of $3 a share, about $32 billion, paid in December 2004.",
            "The number of shares is the diluted weighted average of each year, adjusted for the share splits. Microsoft also issued shares to its employees every year, so the buybacks did not all reduce the count.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Buybacks and dividends", chart("bar", "Buybacks and dividends", payout, {"buybacks": "Buybacks", "dividends": "Dividends"}, "number", 2, stack=True)),
            tab("Number of shares", chart("bar", "Diluted number of shares", ballmer, {"shares": "Shares"}, "number", 3)),
        ],
    }

    # 5. then and now: Disney after its results of 4 August 2015
    disney = Toolkit(["DIS"], api_key=key, start_date="2013-01-01", end_date="2018-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    d_prices = disney.get_historical_data()["Close"].astype(float).rename(columns={"DIS": "dis", "Benchmark": "index"}).dropna()
    d_prices.index = pd.to_datetime(d_prices.index.astype(str))
    d_base = pd.Timestamp("2015-08-04")
    d_rebased = d_prices / d_prices.loc[d_base] * 100
    d_income = statement(disney.get_income_statement(), "2014", "2018")
    d_pe = disney.ratios.get_price_to_earnings_ratio().loc["DIS"].astype(float) if isinstance(disney.ratios.get_price_to_earnings_ratio().index, pd.MultiIndex) else disney.ratios.get_price_to_earnings_ratio().iloc[0].astype(float)
    d_pe.index = d_pe.index.astype(str)
    d_accounts = pd.DataFrame({"eps": d_income["EPS Diluted"], "pe": d_pe}).loc["2014":"2018"]
    out["mld-then-now"] = {
        "type": "tabs",
        "title": "Disney after its results of August 2015",
        "subtitle": "Weekly closing prices, 4 August 2015 = 100, August 2015 to December 2018; diluted earnings per share in dollars and price-to-earnings ratio per fiscal year to September or October, 2014 to 2018",
        "note": [
            "Both lines are set to 100 on 4 August 2015, the last close before the shares reacted to Disney's results for the quarter to June 2015, published after the close that day. Each point is the last close of a week, without dividends.",
            "Disney's fiscal year ends on the Saturday nearest 30 September. The earnings per share of the year to September 2018 include a lower US tax rate from January 2018. The price-to-earnings ratio uses the share price at the end of each fiscal year.",
        ],
        "source": NYSE,
        "tabs": [
            tab("Share price", chart("line", "Disney and the S&P 500", weekly(d_rebased.loc["2015-08-01":"2018-12-31"]), {"dis": "Disney", "index": "S&P 500"}, "number", 1)),
            tab("Earnings per share", chart("bar", "Diluted earnings per share", d_accounts, {"eps": "Earnings per share"}, "number", 2)),
            tab("Price-to-earnings ratio", chart("bar", "Price-to-earnings ratio", d_accounts, {"pe": "Price-to-earnings ratio"}, "number", 1)),
        ],
    }

    # the numbers the text uses
    p = prices
    r = rebased
    low = p["msft"].loc["2000":"2014"].idxmin()
    back = p["msft"].loc["2000":]
    back_adjusted = p["adjusted"].loc["2000":]
    payout_2001_2014 = payout.loc["2001":"2014"]
    summary = {
        "end_2025": [str(long_history.index[-1].date()), long_history.iloc[-1].round(2).to_dict(), long_rebased.iloc[-1].round(1).to_dict()],
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "peak": [str(PEAK.date()), round(p.loc[PEAK, "msft"], 2), round(p.loc[PEAK, "index"], 2)],
        "record_before_2016": [str(p["msft"].loc[:"2016-10-20"].idxmax().date()), round(p["msft"].loc[:"2016-10-20"].max(), 2)],
        "april_3_2000": round(p.loc["2000-04-03", "msft"] / p.loc["2000-03-31", "msft"] - 1, 4),
        "april_3_2000_index": round(p.loc["2000-04-03", "index"] / p.loc["2000-03-31", "index"] - 1, 4),
        "end_2000": r.loc["2000-12-29"].round(1).to_dict(),
        "low": [str(low.date()), round(p.loc[low, "msft"], 2), round(r.loc[low, "msft"], 1), round(r.loc[low, "index"], 1)],
        "nadella_2014_02_04": r.loc["2014-02-04"].round(1).to_dict(),
        "end_2014": r.loc["2014-12-31"].round(1).to_dict(),
        "back_price": str(back[back >= p.loc[PEAK, "msft"]].index[0].date()),
        "back_adjusted": str(back_adjusted[back_adjusted >= p.loc[PEAK, "adjusted"]].index[0].date()),
        "accounts": accounts.round(3).to_dict(),
        "pe": pe.round(1).to_dict(),
        "pe_at_peak_fy1999_eps": round(p.loc[PEAK, "msft"] / accounts.loc["1999", "eps"], 1),
        "split": split.round(3).to_dict(),
        "payout": payout.round(2).to_dict(),
        "payout_2001_2014": {"buybacks": round(payout_2001_2014["buybacks"].sum(), 1), "dividends": round(payout_2001_2014["dividends"].sum(), 1), "fcf": round(payout_2001_2014["fcf"].sum(), 1)},
        "d_day": round(d_prices.loc["2015-08-05", "dis"] / d_prices.loc[d_base, "dis"] - 1, 4),
        "d_close": {d: round(d_prices.loc[d, "dis"], 2) for d in ["2015-08-04", "2015-08-05", "2018-12-31"]},
        "d_end_2018": d_rebased.loc["2018-12-31"].round(1).to_dict(),
        "d_low": [str(d_rebased["dis"].loc[d_base:"2018-12-31"].idxmin().date()), round(d_rebased["dis"].loc[d_base:"2018-12-31"].min(), 1)],
        "d_income": d_income[["Revenue", "Operating Income", "Net Income", "EPS Diluted", "Weighted Average Shares Diluted"]].to_dict(),
        "d_pe": d_pe.round(1).to_dict(),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    # FinancialModelingPrep has returned a long request with Microsoft flat from 1999 to 2007; never write that
    if numbers["peak"][1] != 59.56:
        raise SystemExit(f"Microsoft closed at $59.56 on 27 December 1999, the source returns {numbers['peak'][1]}: nothing written")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=str))

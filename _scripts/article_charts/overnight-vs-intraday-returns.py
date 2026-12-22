"""The charts of /articles/overnight-vs-intraday-returns.

Writes assets/data/article-charts/overnight-vs-intraday-returns.json and nothing else. Everything comes through the
Finance Toolkit (`Toolkit.get_historical_data`, Yahoo Finance enforced), one ticker per fetch so that no market gets
the holidays of another filled in as days without a move:

- daily open, close and adjusted close of the SPDR S&P 500 ETF (SPY) from January 1993, the Invesco QQQ, iShares
  Russell 2000 (IWM) and SPDR Dow Jones (DIA) funds, the iShares S&P/TSX 60 fund (XIU.TO), and the DAX, Nikkei 225
  and Euro Stoxx 50 indices;
- the S&P 500 index itself (^GSPC), for the trap of its opening prices.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/overnight-vs-intraday-returns.py

A day's return from close to close is split into two parts that multiply back to it:
overnight = open(t) x f(t) / adjusted close(t-1) - 1, with f(t) = adjusted close(t) / close(t), so that a dividend
that goes ex overnight is added back to the night it belongs to; intraday = close(t) / open(t) - 1.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "overnight-vs-intraday-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
END = "data to 31 December 2025"
SPY_SOURCE = "State Street, SPDR S&P 500 ETF Trust (SPY), daily open and close via Yahoo Finance"
MARKETS = {
    "SPY": ("S&P 500 (SPY)", "fund"),
    "QQQ": ("Nasdaq-100 (QQQ)", "fund"),
    "DIA": ("Dow Jones (DIA)", "fund"),
    "IWM": ("Russell 2000 (IWM)", "fund"),
    "XIU.TO": ("S&P/TSX 60 (XIU)", "fund"),
    "^GDAXI": ("DAX", "index"),
    "^STOXX50E": ("Euro Stoxx 50", "index"),
    "^N225": ("Nikkei 225", "index"),
}


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def fetch(ticker, start="1990-01-01"):
    from financetoolkit import Toolkit

    toolkit = Toolkit([ticker], api_key=KEY, start_date=start, end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data()
    prices.columns = [c[0] if isinstance(c, tuple) else c for c in prices.columns]
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices.loc[:"2025-12-31"]


def split(prices):
    """Overnight and intraday returns that multiply to the close-to-close return with dividends."""
    prices = prices[(prices["Open"] > 0) & (prices["Close"] > 0)]
    factor = prices["Adj Close"] / prices["Close"]
    overnight = prices["Open"] * factor / prices["Adj Close"].shift(1) - 1
    intraday = prices["Close"] / prices["Open"] - 1
    total = prices["Adj Close"].pct_change()
    return pd.DataFrame({"overnight": overnight, "intraday": intraday, "total": total}).dropna()


def annual(returns):
    growth = (1 + returns).prod()
    return growth ** (252 / len(returns)) - 1


def tstat(x):
    return x.mean() / x.std() * np.sqrt(len(x))


def main():
    spy_prices = fetch("SPY", "1993-01-01")
    spy = split(spy_prices)
    charts = {}

    # 1. growth of $1, month-end points of the daily compounding
    growth = (1 + spy).cumprod()
    monthly = growth.resample("ME").last()
    first = pd.DataFrame({c: [1.0] for c in growth.columns}, index=[spy.index[0] - pd.Timedelta(days=1)])
    monthly = pd.concat([first, monthly])
    x = [d.strftime("%Y-%m") for d in monthly.index]
    charts["ovn-growth"] = {
        "type": "line",
        "title": "Growth of $1 in SPY, overnight and during trading hours",
        "subtitle": "Value of $1 invested 29 January 1993, month-end, log scale, dividends reinvested",
        "source": f"{SPY_SOURCE}; {END}",
        "format": "number",
        "log": True,
        "min": 0.3,
        "x": x,
        "series": [
            {"name": "Held throughout", "data": [r(v, 3) for v in monthly["total"]]},
            {"name": "Overnight only", "data": [r(v, 3) for v in monthly["overnight"]]},
            {"name": "Trading hours only", "data": [r(v, 3) for v in monthly["intraday"]]},
        ],
        "markers": [{"x": "2008-01", "label": "Cliff, Cooper and Gulen, 2008"}],
        "note": [
            "Overnight is the return from one day's close to the next day's opening price, trading hours the return from the opening price to the close. The two multiply to the return from close to close, so the held-throughout line is the product of the other two.",
            "Dividends are added to the night on which SPY goes ex-dividend, when its price drops by the dividend before the open. Without them the overnight return is about 8.0% a year instead of 10.0%. No trading costs.",
            "The opening price is SPY's open as reported by Yahoo Finance. IVV, a second fund on the S&P 500, gives the same split over the dates both traded (from May 2000).",
        ],
    }

    # 2. before and after 2008, and by decade
    halves = {"1993 to 2007": spy.loc["1993":"2007"], "2008 to 2025": spy.loc["2008":"2025"]}
    decades = {"1993-99": spy.loc["1993":"1999"], "2000s": spy.loc["2000":"2009"], "2010s": spy.loc["2010":"2019"], "2020-25": spy.loc["2020":"2025"]}

    def bar(periods, label):
        return {
            "type": "bar",
            "label": label,
            "cards": False,
            "title": "Yearly return of SPY overnight and during trading hours",
            "format": "percent",
            "x": list(periods),
            "series": [
                {"name": "Overnight", "data": [r(annual(d["overnight"]), 3) for d in periods.values()]},
                {"name": "Trading hours", "data": [r(annual(d["intraday"]), 3) for d in periods.values()]},
            ],
        }

    before, after = halves["1993 to 2007"], halves["2008 to 2025"]
    a, b = before["overnight"] - before["intraday"], after["overnight"] - after["intraday"]
    change_t = (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))
    charts["ovn-periods"] = {
        "type": "tabs",
        "title": "Yearly return of SPY overnight and during trading hours",
        "subtitle": "Compounded return per year, dividends reinvested, 1993 to 2025",
        "source": f"{SPY_SOURCE}; {END}",
        "tabs": [bar(halves, "Before and after 2008"), bar(decades, "By decade")],
        "note": [
            "The first period starts on 29 January 1993, when SPY started trading. 2008 is the year of Cliff, Cooper and Gulen's working paper.",
            f"From 1993 to 2007 the gap between the average overnight and trading-hours day was too large to be chance (t-value {tstat(a):.1f}); from 2008 to 2025 it could be chance (t-value {tstat(b):.1f}). The fall in the gap between the two periods is itself not clearly beyond chance (t-value {change_t:.1f}).",
        ],
    }

    # 3. other markets, 2008 to 2025
    rows = {}
    for ticker, (name, _) in MARKETS.items():
        d = spy if ticker == "SPY" else split(fetch(ticker, "2007-01-01"))
        d = d.loc["2008":"2025"]
        rows[name] = (annual(d["overnight"]), annual(d["intraday"]), tstat(d["overnight"] - d["intraday"]), d.index[0].date())
        print(name, round(rows[name][0] * 100, 2), round(rows[name][1] * 100, 2), "t", round(rows[name][2], 1), rows[name][3])
    chance = [name for name, v in rows.items() if abs(v[2]) < 2]
    index_stale = {}
    for ticker in ["^GDAXI", "^STOXX50E", "^N225"]:
        p = fetch(ticker, "2007-01-01").loc["2008":"2025"]
        index_stale[ticker] = (p["Open"] == p["Close"].shift(1)).mean()
    print("index opens equal to previous close 2008-2025:", {k: round(v, 3) for k, v in index_stale.items()})
    exs1 = split(fetch("EXS1.DE", "2007-01-01")).loc["2008":"2025"]
    ewj = split(fetch("EWJ", "2007-01-01")).loc["2008":"2025"]
    print("EXS1 2008-2025 overnight %.2f intraday %.2f" % (annual(exs1["overnight"]) * 100, annual(exs1["intraday"]) * 100))
    print("EWJ 2008-2025 overnight %.2f intraday %.2f" % (annual(ewj["overnight"]) * 100, annual(ewj["intraday"]) * 100))
    charts["ovn-markets"] = {
        "type": "bar",
        "title": "Yearly return overnight and during trading hours by market",
        "subtitle": "Compounded return per year in local currency, 2008 to 2025",
        "source": f"Daily open and close of the funds (SPY, QQQ, DIA, IWM, XIU) and indices (DAX, Euro Stoxx 50, Nikkei 225) via Yahoo Finance; {END}",
        "format": "percent",
        "x": list(rows),
        "series": [
            {"name": "Overnight", "data": [r(v[0], 3) for v in rows.values()]},
            {"name": "Trading hours", "data": [r(v[1], 3) for v in rows.values()]},
        ],
        "note": [
            "Each market's overnight return runs from its own close to its own next open. The funds include dividends; of the indices the DAX is a total return index, the Euro Stoxx 50 and Nikkei 225 are price indices, so their dividends are missing from both parts.",
            f"The gap between overnight and trading hours could be chance for {', '.join(chance)}; for the other markets it is unlikely to be chance (t-values of 2.1 to 3.3).",
            f"The opening prices of the three indices are their own first values of the day: from 2008 to 2025 they equal the previous close on at most {max(index_stale.values()):.1%} of days. A fund on the DAX traded in Frankfurt (EXS1) gives the same direction, {annual(exs1['overnight']):.1%} a year overnight against {annual(exs1['intraday']):.1%} during trading hours.",
            f"EWJ, a fund of Japanese shares that trades in New York while Tokyo is closed, went the other way in dollars: {annual(ewj['overnight']):.1%} a year overnight in New York against {annual(ewj['intraday']):.1%} during New York trading hours, which are Tokyo's night.",
        ],
    }

    # 4. traps: trading costs and the index's opening price
    costs = {}
    for bp in [0, 1, 2]:
        costs[bp] = (1 + spy["overnight"] - bp / 10000).cumprod().resample("ME").last()
    hold = growth["total"].resample("ME").last()
    cx = [d.strftime("%Y-%m") for d in hold.index]
    for bp in [0, 1, 2]:
        print(f"overnight only at {bp} bp per round trip: {annual(spy['overnight'] - bp / 10000) * 100:.2f}% a year, $1 -> {costs[bp].iloc[-1]:.2f}")
    print(f"held throughout: {annual(spy['total']) * 100:.2f}% a year, $1 -> {hold.iloc[-1]:.2f}")

    index = split(fetch("^GSPC", "1992-12-01"))
    years = range(1993, 2026)
    stale = fetch("^GSPC", "1992-12-01")
    stale_share = (stale["Open"] == stale["Close"].shift(1)).groupby(stale.index.year).mean()
    idx_year = (1 + index["overnight"]).groupby(index.index.year).prod() - 1
    spy_year = (1 + spy["overnight"]).groupby(spy.index.year).prod() - 1
    print("index overnight 1993-2005", round(annual(index.loc["1993":"2005", "overnight"]) * 100, 2), "SPY", round(annual(spy.loc["1993":"2005", "overnight"]) * 100, 2))
    charts["ovn-traps"] = {
        "type": "tabs",
        "title": "Two traps in overnight returns",
        "source": f"{SPY_SOURCE}, and S&P Dow Jones Indices, S&P 500 (^GSPC) via Yahoo Finance; {END}",
        "note": [
            "Overnight only means buying SPY at every close and selling it at the next open, about 252 round trips a year. One basis point per round trip is 0.01% of the amount traded, for the spread and commissions together. At 2 basis points the return falls to about 4.6% a year. Taxes and the price impact of large orders are left out.",
            f"The index's opening price in this data equals the previous close on {stale_share.loc[1996:2005].mean():.0%} of days from 1996 to 2005, so its overnight return is close to zero by construction. From 2014 it never does, and the index comes closer to SPY: about 7% a year overnight from 2014 to 2025, against about 9% for SPY with its dividends.",
        ],
        "tabs": [
            {
                "type": "line",
                "label": "Trading costs",
                "title": "Growth of $1 in SPY held overnight only, after trading costs",
                "subtitle": "Value of $1 invested 29 January 1993, month-end, log scale, cost per round trip from close to open",
                "format": "number",
                "log": True,
                "x": cx,
                "series": [
                    {"name": "Held throughout", "data": [r(v, 3) for v in hold]},
                    {"name": "Overnight, no costs", "data": [r(v, 3) for v in costs[0]]},
                    {"name": "Overnight, 1 bp a night", "data": [r(v, 3) for v in costs[1]]},
                ],
            },
            {
                "type": "bar",
                "label": "The index's opening price",
                "title": "Overnight return of the S&P 500 index and of SPY by year",
                "subtitle": "Return from close to next open, compounded per year, 1993 to 2025",
                "format": "percent",
                "x": [str(y) for y in years],
                "series": [
                    {"name": "SPY", "data": [r(spy_year.get(y)) for y in years]},
                    {"name": "S&P 500 index", "data": [r(idx_year.get(y)) for y in years]},
                ],
            },
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")

    # numbers used in the text
    print("SPY full: overnight %.2f%% intraday %.2f%% total %.2f%%" % (annual(spy.overnight) * 100, annual(spy.intraday) * 100, annual(spy.total) * 100))
    print("growth of $1:", {c: round(growth[c].iloc[-1], 2) for c in growth.columns})
    for k, d in {**halves, **decades}.items():
        print(k, "overnight %.2f intraday %.2f total %.2f" % (annual(d.overnight) * 100, annual(d.intraday) * 100, annual(d.total) * 100))
    print("t gap", round(tstat(a), 2), round(tstat(b), 2), "change", round(change_t, 2))
    print("vol overnight %.1f intraday %.1f total %.1f" % tuple(spy[c].std() * np.sqrt(252) * 100 for c in ["overnight", "intraday", "total"]))
    print("arith mean share overnight", round(spy.overnight.mean() / (spy.overnight.mean() + spy.intraday.mean()), 2))
    raw = (spy_prices["Open"] / spy_prices["Close"].shift(1) - 1).dropna()
    print("overnight without dividends %.2f" % (annual(raw) * 100))
    best = spy.overnight.sort_values().index[-10:]
    print("overnight without best 10 nights %.2f" % (annual(spy.overnight.drop(best)) * 100))
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

"""The charts of /articles/barings-collapse-1995.

Writes assets/data/article-charts/barings-collapse-1995.json and nothing else.
All prices come from the Finance Toolkit (FinancialModelingPrep), which needs the key in
FINANCIAL_MODELING_PREP_API_KEY:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/barings-collapse-1995.py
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

SLUG = "barings-collapse-1995"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ["FINANCIAL_MODELING_PREP_API_KEY"]

SOURCE = "Daily closing prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", area=False, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def history(tickers, start, end, source=None) -> pd.DataFrame:
    """Daily closes and the Toolkit's daily returns, with the dates as text."""
    extra = {"enforce_source": source} if source else {}
    toolkit = Toolkit(tickers=tickers, api_key=KEY, start_date=start, end_date=end, benchmark_ticker=None, **extra)
    data = toolkit.get_historical_data()
    close, ret = data["Close"], data["Return"]
    if isinstance(close, pd.Series):
        close, ret = close.to_frame(tickers[0]), ret.to_frame(tickers[0])
    close.index = close.index.astype(str)
    ret.index = ret.index.astype(str)
    return close.loc[start:end].astype(float), ret.loc[start:end].astype(float)


def long_nikkei() -> pd.Series:
    """Daily Nikkei 225 closes from 1989 to 2025 from Yahoo Finance (FinancialModelingPrep has no 1993), in windows."""
    parts = []
    for start, end in [("1989-01-01", "2001-12-31"), ("2002-01-01", "2013-12-31"), ("2014-01-01", "2025-12-31")]:
        close, _ = history(["^N225"], start, end, source="YahooFinance")
        parts.append(close["^N225"])
    series = pd.concat(parts)
    return series[~series.index.duplicated()].sort_index()


def charts() -> dict:
    out = {}

    close, ret = history(["^N225"], "1994-01-01", "1995-12-31")
    nikkei = close["^N225"]

    # 1. The Nikkei 225 around the collapse, and from 1989 to 2025
    daily = nikkei.loc["1994-11-01":"1995-07-31"].to_frame("Nikkei")
    monthly = long_nikkei()
    monthly.index = pd.to_datetime(monthly.index)
    monthly = monthly.resample("ME").last()
    monthly.index = monthly.index.strftime("%Y-%m")
    monthly = monthly.to_frame("Nikkei")
    out["brg-nikkei"] = {
        "type": "tabs",
        "title": "Nikkei 225",
        "subtitle": "Closing level of the index",
        "note": [
            "The Nikkei 225 is the main index of the Tokyo stock market, the price of 225 large Japanese companies without their dividends. Barings' Singapore office traded futures and options on it on the Singapore exchange (SIMEX) and in Osaka.",
            f"The index closed at {nikkei.loc['1995-01-13']:,.0f} on Friday 13 January 1995, the last trading day before the Kobe earthquake, at {nikkei.loc['1995-02-24']:,.0f} on Friday 24 February and at {nikkei.loc['1995-02-27']:,.0f} on Monday 27 February, the first trading day after Barings went into administration. Its low of 1995 was {nikkei.loc['1995-01-01':'1995-12-31'].min():,.0f} on {pd.Timestamp(nikkei.loc['1995-01-01':'1995-12-31'].idxmin()).day} {pd.Timestamp(nikkei.loc['1995-01-01':'1995-12-31'].idxmin()):%B}.",
            f"The second tab shows the last close of each month, from Yahoo Finance, since FinancialModelingPrep has no prices of the index for 1993. The index closed 1989 at {monthly.loc['1989-12', 'Nikkei']:,.0f} and 2025 at {monthly.loc['2025-12', 'Nikkei']:,.0f}.",
        ],
        "source": "Daily closing prices via FinancialModelingPrep and Yahoo Finance",
        "tabs": [
            tab(
                "November 1994 to July 1995",
                line(
                    "Nikkei 225",
                    daily,
                    {"Nikkei": "Nikkei 225"},
                    "number",
                    0,
                    markers=[{"x": "1995-01-17", "label": "Kobe earthquake"}, {"x": "1995-02-27", "label": "Barings fails"}],
                ),
            ),
            tab(
                "1989 to 2025",
                line(
                    "Nikkei 225",
                    monthly.loc["1989-01":"2025-12"],
                    {"Nikkei": "Nikkei 225"},
                    "number",
                    0,
                    area=True,
                    markers=[{"x": "1989-12", "label": "1989 high"}, {"x": "1995-02", "label": "Barings fails"}],
                ),
            ),
        ],
    }

    # 2. The daily moves of the Nikkei before and after the earthquake
    moves = ret["^N225"].loc["1994-10-01":"1995-03-31"].to_frame("Move")
    calm = ret["^N225"].loc["1994-10-01":"1995-01-16"].abs().mean()
    after = ret["^N225"].loc["1995-01-17":"1995-02-24"].abs().mean()
    out["brg-moves"] = line(
        "Daily change of the Nikkei 225",
        moves,
        {"Move": "Daily change"},
        "percent",
        4,
        kind="bar",
        subtitle="Change of the closing level from the trading day before, 3 October 1994 to 31 March 1995",
        markers=[{"x": "1995-01-17", "label": "Kobe earthquake"}, {"x": "1995-02-27", "label": "Barings fails"}],
        note=[
            "Selling a straddle means selling a call and a put option at the same strike price. The seller keeps the premium if the index stays close to that price and loses more the further it moves, in either direction, which is why the size of the daily moves mattered to the Singapore book as much as their direction.",
            f"From 3 October 1994 to 13 January 1995 the index moved {calm:.1%} on an average day, up or down. From the earthquake of 17 January to Friday 24 February, the last trading day before Barings failed, it moved {after:.1%}. The largest fall was {-ret['^N225'].loc['1995-01-23']:.1%} on Monday 23 January, the first trading day of the week after the earthquake.",
        ],
        source=SOURCE,
    )

    # 3. Then and Now: Societe Generale in January 2008
    sg_close, _ = history(["GLE.PA", "BNP.PA", "^FCHI"], "2007-12-01", "2008-02-15")
    indexed = sg_close / sg_close.loc["2008-01-18"] * 100
    window = indexed.loc["2008-01-02":"2008-02-15"]
    out["brg-socgen"] = line(
        "Société Générale, BNP Paribas and the CAC 40",
        window,
        {"GLE.PA": "Société Générale", "BNP.PA": "BNP Paribas", "^FCHI": "CAC 40"},
        "number",
        1,
        subtitle="Daily closing prices, 2 January to 15 February 2008, 18 January 2008 = 100",
        markers=[{"x": "2008-01-21", "label": "Positions sold"}, {"x": "2008-01-24", "label": "Loss announced"}],
        note=[
            "Each series is set to 100 at its close of Friday 18 January 2008, the last trading day before the bank began to close the positions it had found that weekend. The chart ends on 15 February 2008, before the bank's rights issue of €5.5 billion began, so the moves in it are not affected by that issue.",
            f"On 24 January, the day the loss was announced, Société Générale closed {100 - indexed.loc['2008-01-24', 'GLE.PA']:.1f}% below its close of 18 January and the CAC 40 {100 - indexed.loc['2008-01-24', '^FCHI']:.1f}% below. On 15 February 2008 Société Générale stood at {indexed.loc['2008-02-15', 'GLE.PA']:.0f}, BNP Paribas at {indexed.loc['2008-02-15', 'BNP.PA']:.0f} and the CAC 40 at {indexed.loc['2008-02-15', '^FCHI']:.0f}.",
        ],
        source=SOURCE,
    )

    # numbers for the text
    print("nikkei", nikkei.loc[["1994-12-30", "1995-01-13", "1995-01-23", "1995-02-24", "1995-02-27"]].to_dict())
    low = nikkei.loc["1995-01-01":"1995-12-31"]
    print("low 1995", low.idxmin(), low.min(), "1994 range", nikkei.loc["1994-01-01":"1994-12-31"].min(), nikkei.loc["1994-01-01":"1994-12-31"].max())
    print("drop 16 Jan to 24 Feb", nikkei.loc["1995-02-24"] / nikkei.loc["1995-01-13"] - 1, "to low", low.min() / nikkei.loc["1995-01-13"] - 1)
    print("avg move", calm, after, after / calm)
    print("monthly", monthly.loc[["1989-12", "1995-02", "2025-12"], "Nikkei"].to_dict(), monthly["Nikkei"].idxmax(), monthly["Nikkei"].max())
    print("2025-12 vs 1995-02", monthly.loc["2025-12", "Nikkei"] / monthly.loc["1995-02", "Nikkei"], "gaps", int(monthly["Nikkei"].isna().sum()), "max 1989", monthly.loc[:"1990-01", "Nikkei"].max())
    daily_long = long_nikkei()
    print("first above 1989 close", daily_long[(daily_long.index > "1990-06-01") & (daily_long > monthly.loc["1989-12", "Nikkei"])].index[0])
    print("socgen", indexed.loc[["2008-01-21", "2008-01-23", "2008-01-24", "2008-01-25", "2008-02-15"]].round(1).to_string())
    print("min", window.min().round(1).to_dict(), window.idxmin().to_dict())
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

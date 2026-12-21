"""The charts of /articles/shell-unification-2005.

Writes assets/data/article-charts/shell-unification-2005.json and nothing else. Prices come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/shell-unification-2005.py

The two parents are compared through their New York listings, both in dollars and at the same
closing time: SHEL carries Royal Dutch Petroleum before 20 July 2005 and the A share after it,
RDS-B carries Shell Transport and Trading before and the B share after, both as adjusted by the
data provider to the 2005 exchange terms (two A shares for each Royal Dutch share, 0.287333 B
shares for each Shell Transport share), so their ratio is 1 at parity. The share price chart
uses SHEL.L in London against the FTSE 100 (^FTSE). BHP Group Limited (BHP) and BHP Group Plc
(BBL), also in New York, are the Then and Now.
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

SLUG = "shell-unification-2005"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
PRICES = "Daily prices via FinancialModelingPrep"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def history(key, tickers, start_year, end, step=3, field="Close", **kwargs) -> pd.DataFrame:
    """Daily data fetched a few years at a time, joined into one frame."""
    parts = []
    last = int(end[:4])
    for year in range(start_year, last + 1, step):
        stop = min(f"{year + step - 1}-12-31", end)
        parts.append(toolkit(tickers, key, f"{year}-01-01", stop, **kwargs).get_historical_data()[field])
    frame = pd.concat(parts)
    frame = frame[~frame.index.duplicated()]
    frame.index = frame.index.astype(str)
    return frame


def weekly(frame):
    """The last value of each week, dated on the day it was traded."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def snap(index, day):
    return next(d for d in index if d >= day)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1 and 2. Royal Dutch (later the A share) against Shell Transport (later the B share) in New York
    ny = history(key, ["SHEL", "RDS-B"], 1995, "2022-01-28")[["SHEL", "RDS-B"]].astype(float).dropna()
    gap = ny["SHEL"] / ny["RDS-B"] - 1
    twins = gap.loc["1995-01-01":"2005-07-19"]
    classes = gap.loc["2005-07-20":"2022-01-28"]
    tw = weekly(twins)
    out["shu-gap"] = {
        "type": "line",
        "title": "Price of Royal Dutch against Shell Transport",
        "subtitle": "Premium (+) or discount (-) of Royal Dutch to the price that matches its 60% share, weekly, 1995 to July 2005",
        "note": [
            "Both parents compared in New York, in dollars and at the same closing time, with each price converted to the shares it was swapped for in July 2005: two A shares for each Royal Dutch share and about 0.29 B shares for each Shell Transport share. At those terms both claimed the same slice of the group, so a gap of zero means the two were priced alike. The exact share counts moved a little before 2005, so earlier gaps are close but not exact.",
            "Standard & Poor's said on 9 July 2002, after the close, that Royal Dutch would leave the S&P 500 on 19 July. Shell proposed one parent company on 28 October 2004.",
        ],
        "source": PRICES,
        "x": list(tw.index),
        "series": [{"name": "Royal Dutch premium", "data": values(tw)}],
        "format": "percent",
        "markers": [{"x": snap(tw.index, "2002-07-10"), "label": "Out of the S&P 500"}, {"x": snap(tw.index, "2004-10-28"), "label": "One company proposed"}],
    }
    yearly = twins.groupby(twins.index.str[:4]).mean()
    facts["twin gap yearly mean %"] = (yearly * 100).round(1).to_dict()
    facts["twin gap max"] = [twins.idxmax(), round(float(twins.max()) * 100, 1)]
    for day in ["2002-07-09", "2002-07-10", "2002-07-19", "2002-07-31", "2004-10-27", "2004-10-28", "2005-07-19"]:
        d = snap(twins.index, day)
        facts[f"gap {d}"] = round(float(twins.loc[d]) * 100, 1)
    facts["gap mean 1995-2001H1 %"] = round(float(twins.loc["1995-01-01":"2002-07-09"].mean()) * 100, 1)
    facts["gap mean 2002-07-20..2004-10-27 %"] = round(float(twins.loc["2002-07-20":"2004-10-27"].mean()) * 100, 1)

    cw = weekly(classes)
    out["shu-classes"] = {
        "type": "line",
        "title": "Price of the A share against the B share of Royal Dutch Shell",
        "subtitle": "Premium (+) or discount (-) of the A share to the B share, weekly, July 2005 to January 2022",
        "note": [
            "Both share classes in New York, in dollars and at the same closing time. Each A and B share had the same claim on the company and received the same dividend before tax, but A shares were paid from the Netherlands and B shares from Britain, so their owners were taxed differently.",
            "The two classes were merged into one line of shares at the end of January 2022.",
        ],
        "source": PRICES,
        "x": list(cw.index),
        "series": [{"name": "A share premium", "data": values(cw)}],
        "format": "percent",
    }
    yc = classes.groupby(classes.index.str[:4]).mean()
    facts["class gap yearly mean %"] = (yc * 100).round(1).to_dict()
    facts["class gap min/max"] = [classes.idxmin(), round(float(classes.min()) * 100, 1), classes.idxmax(), round(float(classes.max()) * 100, 1)]
    facts["class gap mean abs %"] = round(float(classes.abs().mean()) * 100, 1)
    facts["class gap last"] = [classes.index[-1], round(float(classes.iloc[-1]) * 100, 2)]

    # 3. Shell in London against the FTSE 100, 27 October 2004 = 100
    ldn = history(key, ["SHEL.L"], 2004, "2025-12-31", benchmark_ticker="^FTSE")[["SHEL.L", "Benchmark"]].astype(float).dropna()
    base = "2004-10-27"
    long = ldn.loc[base:]
    long = long / long.iloc[0] * 100
    short = long.loc[:"2007-12-31"]
    events = [("2005-07-20", "Royal Dutch Shell listed"), ("2022-01-31", "One share class")]

    def tab(frame, label):
        w = weekly(frame)
        marks = [{"x": snap(w.index, d), "label": l} for d, l in events if d <= w.index[-1]]
        return {"type": "line", "label": label, "x": list(w.index), "series": [
            {"name": "Shell", "data": values(w["SHEL.L"], 1)},
            {"name": "FTSE 100", "data": values(w["Benchmark"], 1)},
        ], "format": "number", "markers": marks}

    out["shu-price"] = {
        "type": "tabs",
        "title": "Share price of Shell against the FTSE 100",
        "subtitle": "Weekly close in London, 27 October 2004 = 100, 2004 to 2007 and 2004 to 2025",
        "note": [
            "27 October 2004 is the last close before the proposal to put both companies under one parent. Before July 2005 the line is Shell Transport and Trading, converted by the data provider to the B shares it was swapped for, then the B share, and from 2022 the single Shell share. Prices are without dividends.",
        ],
        "source": PRICES,
        "tabs": [tab(short, "2004 to 2007"), tab(long, "2004 to 2025")],
    }
    for day in ["2004-10-27", "2004-10-28", "2005-07-19", "2005-07-20", "2005-12-30", "2006-12-29", "2007-12-31", "2022-01-31", "2025-12-31"]:
        d = snap(ldn.index, day)
        facts[f"ldn close {d}"] = ldn.loc[d].round(2).to_dict()
        facts[f"ldn rebased {d}"] = long.loc[d].round(1).to_dict()
    y = toolkit(["SHEL"], key, "2003-01-01", "2025-12-31")
    inc = y.get_income_statement()
    for name in ["Revenue", "Net Income", "Operating Income"]:
        s = inc.loc[name].astype(float) / 1e9
        s.index = s.index.astype(str)
        facts[f"shel {name} bn"] = s.loc["2003":"2025"].round(1).to_dict()
    shares = inc.loc["Weighted Average Shares"].astype(float)
    shares.index = shares.index.astype(str)
    facts["shares 2025 bn"] = round(float(shares["2025"]) / 1e9, 3)

    # 4. Then and Now: BHP Plc against BHP Limited in New York, to 28 January 2022
    bhp = history(key, ["BBL", "BHP"], 2016, "2022-01-28")[["BBL", "BHP"]].astype(float).dropna()
    # BHP Limited's prices in the data were lowered afterwards for the Woodside shares handed out in
    # June 2022 (a distribution Plc holders, by then Limited holders, also received). Undo that with
    # the size of the distribution against the price before it, from the Sydney listing.
    ax = toolkit(["BHP.AX"], key, "2022-05-01", "2022-06-30").get_historical_data()
    dividend = ax["Dividends"]["BHP.AX"].astype(float)
    ex = dividend[dividend > 3].index[0]
    before = float(ax["Close"]["BHP.AX"].astype(float).loc[:ex].iloc[-2])
    factor = (before + float(dividend.loc[ex])) / before
    plc = bhp["BBL"] / (bhp["BHP"] * factor) - 1
    pw = weekly(plc)
    out["shu-then-now"] = {
        "type": "line",
        "title": "Price of BHP Group Plc against BHP Group Limited",
        "subtitle": "Premium (+) or discount (-) of the Plc share to the Limited share, weekly, 2016 to January 2022",
        "note": [
            "Both companies in New York, in dollars and at the same closing time, through their listed depositary shares of two shares each. One Plc share had the same claim on the group as one Limited share, and on 28 January 2022 each Plc share was swapped for one Limited share.",
            f"The data provider later lowered Limited's earlier prices for the Woodside shares it handed out in June 2022; the chart undoes that by the size of the distribution against the price before it (a factor of {factor:.3f}).",
        ],
        "source": PRICES,
        "x": list(pw.index),
        "series": [{"name": "Plc discount", "data": values(pw)}],
        "format": "percent",
        "markers": [{"x": snap(pw.index, "2021-08-17"), "label": "Unification announced"}],
    }
    facts["bhp factor"] = [str(ex), round(factor, 4)]
    facts["bhp yearly mean %"] = (plc.groupby(plc.index.str[:4]).mean() * 100).round(1).to_dict()
    for day in ["2021-08-16", "2021-08-17", "2021-12-31", "2022-01-28"]:
        d = snap(plc.index, day)
        facts[f"bhp gap {d}"] = round(float(plc.loc[d]) * 100, 1)
    facts["bhp min"] = [plc.idxmin(), round(float(plc.min()) * 100, 1)]
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

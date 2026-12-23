"""The charts of /articles/leading-economic-indicators-stocks.

Writes assets/data/article-charts/leading-economic-indicators-stocks.json and nothing else. Everything comes through
the Finance Toolkit:

- the OECD composite leading indicator, amplitude adjusted, monthly (`Economics.get_composite_leading_indicator`);
- the OECD share price indices of Germany, Japan, the United Kingdom, France and Canada (`Economics.get_share_prices`);
- daily closes of the S&P 500 (^GSPC) via Yahoo Finance (`Toolkit.get_historical_data`);
- the NBER recession months (`Economics.get_recession_indicator`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/leading-economic-indicators-stocks.py

The stock market low of a recession is the lowest daily close of the S&P 500 from the first recession month to 24
months after the last (or the month before the next recession); the indicator's low is the month with its lowest
reading over the same months. For the returns, the change of the indicator in month m (against month m-1) is published
in month m+1, so it is compared with the share price change of month m+2.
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

SLUG = "leading-economic-indicators-stocks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US = "United States"
OTHERS = ["Germany", "Japan", "United Kingdom", "France", "Canada"]
OECD = "OECD, Composite leading indicator (amplitude adjusted)"
SPX = "S&P Dow Jones Indices, S&P 500 (daily closes) via Yahoo Finance"
NBER = "National Bureau of Economic Research, US business cycle dates"
END = "data to 31 December 2025"
PATHS = ["1973-75", "1981-82", "2001", "2007-09"]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def monthly(frame):
    frame = frame.astype(float).copy()
    frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    return frame


def load():
    from financetoolkit import Economics, Toolkit

    economics = Economics(start_date="1950-01-01", end_date="2025-12-31")
    cli = monthly(economics.get_composite_leading_indicator(countries=[US, *OTHERS]))
    shares = monthly(economics.get_share_prices(countries=OTHERS))
    recession = monthly(economics.get_recession_indicator()[US])
    toolkit = Toolkit(
        ["^GSPC"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="1950-01-03",
        end_date="2025-12-31",
        benchmark_ticker=None,
        progress_bar=False,
        enforce_source="YahooFinance",
    )
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    close = close[close.index.dayofweek < 5].dropna().astype(float)
    return cli, shares, recession, close


def label(first, last):
    a, b = (first - 1).year, last.year
    return str(a) if a == b else f"{a}-{str(b)[2:]}"


def recessions(recession, close, cli):
    months = recession.loc["1947-01":"2025-12"]
    starts = [m for m in months.index[1:] if months[m] == 1 and months[m - 1] == 0]
    lasts = [m for m in months.index[:-1] if months[m] == 1 and months[m + 1] == 0]
    rows = []
    for i, (first, last) in enumerate(zip(starts, lasts)):
        if first < pd.Period("1957-01", "M"):
            continue
        limit = min(last + 24, starts[i + 1] - 1) if i + 1 < len(starts) else last + 24
        low = close.loc[first.start_time : limit.end_time].idxmin()
        low_month = pd.Period(low, "M")
        cli_low = cli.loc[first:limit].idxmin()
        rows.append(
            {
                "name": label(first, last),
                "first": first,
                "last": last,
                "low": low,
                "low_month": low_month,
                "cli_low": cli_low,
                "gap": (cli_low - low_month).n,
                "gain": close.loc[: cli_low.end_time].iloc[-1] / close[low] - 1,
            }
        )
    return pd.DataFrame(rows)


def rising_falling(price, cli, start, end):
    """Average monthly price change, annualised, in month m+2 after the indicator rose or fell in month m."""
    ret = price.pct_change().shift(-2)
    rising = (cli.diff() > 0).where(cli.diff().notna())
    data = pd.DataFrame({"ret": ret, "rising": rising}).loc[start:end].dropna()
    up, down = data.loc[data["rising"] == 1, "ret"], data.loc[data["rising"] == 0, "ret"]
    diff = up.mean() - down.mean()
    t = diff / np.sqrt(up.var() / len(up) + down.var() / len(down))
    ann = lambda x: (1 + x.mean()) ** 12 - 1
    return {"rising": ann(up), "falling": ann(down), "all": ann(data["ret"]), "n_up": len(up), "n_down": len(down), "t": t, "first": data.index[0], "last": data.index[-1]}


def spells(cli, recession, months=6):
    """Spells of at least `months` months with the indicator below 100, and whether a recession was under way or began within 18 months."""
    below, out, start = cli < 100, [], None
    for month, value in below.items():
        if value and start is None:
            start = month
        if not value and start is not None:
            if (month - start).n >= months:
                out.append((start, month - 1))
            start = None
    rows = []
    for a, b in out:
        rows.append({"start": a, "end": b, "recession": bool(recession.loc[a - 1 : a + 18].max() == 1), "low": cli.loc[a:b].min()})
    return pd.DataFrame(rows)


def main():
    cli, shares, recession, close = load()
    us = cli[US].dropna()
    month_end = close.resample("ME").last()
    month_end.index = month_end.index.to_period("M")
    table = recessions(recession, close, us)
    print(table.drop(columns=["first", "last"]).to_string())
    print("median gap", table["gap"].median(), "shares first", (table["gap"] > 0).sum(), "same", (table["gap"] == 0).sum(), "median gain", round(table["gain"].median(), 3))
    print("before the end of the recession: shares", [(row.last - row.low_month).n for row in table.itertuples()], "index", [(row.last - row.cli_low).n for row in table.itertuples()])
    charts = {}

    # 1. Months from the stock market low to the indicator's low
    charts["lei-low"] = {
        "type": "bar",
        "title": "Months from the stock market low to the leading indicator's low",
        "subtitle": "US recessions, 1957-58 to 2020; months from the lowest daily close of the S&P 500 to the lowest reading of the OECD composite leading indicator for the US",
        "source": f"{SPX}; {OECD}; {NBER}; {END}",
        "format": "number",
        "x": table["name"].tolist(),
        "series": [{"name": "Months", "data": [int(v) for v in table["gap"]]}],
        "note": [
            "Both lows are taken from the first month of the recession to 24 months after its last month, or to the month before the next recession. A positive number means the S&P 500 hit its low first; in 1982 the indicator turned three months before shares did.",
            f"In the month of the indicator's low, the S&P 500 stood a median {table['gain'].median():.0%} above its own low. The indicator is the OECD's revised series as published in December 2025, not the readings available at the time.",
        ],
    }

    # 2. Both through four recessions
    tabs = []
    for name in PATHS:
        row = table[table["name"] == name].iloc[0]
        span = pd.period_range(row["first"] - 18, max(row["low_month"], row["cli_low"]) + 12, freq="M")
        tabs.append(
            {
                "label": name,
                "type": "line",
                "title": f"The S&P 500 and the leading indicator, {name} recession",
                "subtitle": f"S&P 500 at the end of each month (left) and the OECD composite leading indicator for the US, long-run average = 100 (right), {span[0].strftime('%B %Y')} to {span[-1].strftime('%B %Y')}",
                "source": f"{SPX}; {OECD}; {END}",
                "format": "amount",
                "format2": "number",
                "x": [str(m) for m in span],
                "series": [
                    {"name": "S&P 500", "data": [r(month_end.get(m), 2) for m in span]},
                    {"name": "Leading indicator", "axis": 1, "data": [r(us.get(m), 2) for m in span]},
                ],
                "bands": [{"from": str(row["first"]), "to": str(row["last"]), "label": "Recession"}],
                "markers": [{"x": str(row["low_month"]), "label": "Stock low"}, {"x": str(row["cli_low"]), "label": "Indicator low"}],
            }
        )
    tabs[0]["note"] = [
        "The shaded months are the recession as dated by the NBER. The stock low is the month of the lowest daily close; the line shows month-end closes, so it doesn't always reach that low.",
        "The leading indicator is scaled so that its long-run average is 100: above 100 points to activity above its trend, below 100 to activity below it. Share prices are one of the series it is built from.",
    ]
    charts["lei-paths"] = {"type": "tabs", "title": "The S&P 500 and the US leading indicator through four recessions", "source": f"{SPX}; {OECD}; {END}", "note": tabs[0].pop("note"), "tabs": tabs}

    # 3. Share price changes after the indicator rose or fell
    tabs, us_res = [], {}
    for start, end, name in [("1956-01", "1989-12", "1956 to 1989"), ("1990-01", "2025-12", "1990 to 2025")]:
        res = rising_falling(month_end, us, start, end)
        us_res[name] = res
        print(name, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in res.items()})
        tabs.append(
            {
                "label": name,
                "type": "bar",
                "title": "The S&P 500 after the US leading indicator rose or fell",
                "subtitle": f"Average monthly price change of the S&P 500, annualised, two months after a month in which the OECD composite leading indicator rose or fell, {name}",
                "source": f"{SPX}; {OECD}; {END}",
                "format": "percent",
                "cards": False,
                "x": ["Indicator rose", "Indicator fell"],
                "series": [{"name": "Price change a year", "data": [r(res["rising"]), r(res["falling"])]}],
                "note": [
                    f"{res['n_up']} months after a rise and {res['n_down']} after a fall; all months averaged {res['all']:.1%} a year. The indicator for a month is published in the month after, so the share price change is that of the month after publication. Price changes only, without dividends.",
                    f"The gap between the two has a t-value of {res['t']:.1f} (Welch). The indicator is the OECD's revised series as published in December 2025: its smoothing uses later months, so the gap overstates what the readings of the time could have given.",
                ],
            }
        )
    world = {k: rising_falling(shares[k].dropna(), cli[k].dropna(), "1961-01", "2025-12") for k in OTHERS}
    for k, v in world.items():
        print(k, round(v["rising"], 4), round(v["falling"], 4), round(v["t"], 2), v["first"], v["last"])
    tabs.append(
        {
            "label": "Five other markets",
            "type": "bar",
            "title": "Share prices after the national leading indicator rose or fell",
            "subtitle": "Average monthly change of the OECD share price index, annualised, two months after a month in which the country's composite leading indicator rose or fell, 1961 to 2025",
            "source": f"OECD, Share prices; {OECD}; {END}",
            "format": "percent",
            "cards": False,
            "x": OTHERS,
            "series": [
                {"name": "Indicator rose", "data": [r(world[k]["rising"]) for k in OTHERS]},
                {"name": "Indicator fell", "data": [r(world[k]["falling"]) for k in OTHERS]},
            ],
            "note": [
                "The OECD share price indices are monthly averages of daily prices, without dividends, in local currency. " + ", ".join(f"{k} t-value {world[k]['t']:.1f}" for k in OTHERS) + "."
            ],
        }
    )
    early, late = us_res["1956 to 1989"], us_res["1990 to 2025"]
    notes = [
        "The indicator for a month is published in the month after, so each rise or fall is compared with the price change of the month after publication. Price changes only, without dividends: month-end closes for the S&P 500, and for the other markets the OECD share price indices, which are monthly averages of daily prices in local currency.",
        f"From 1956 to 1989, {early['n_up']} months followed a rise and {early['n_down']} a fall, and all months averaged {early['all']:.1%} a year; the gap between the two groups has a t-value of {early['t']:.1f} (Welch). From 1990 to 2025, {late['n_up']} and {late['n_down']} months, an average of {late['all']:.1%} and a t-value of {late['t']:.1f}. In the other markets the t-values are " + ", ".join(f"{world[k]['t']:.1f} ({k})" for k in OTHERS) + ".",
        "The indicator is the OECD's revised series as published in December 2025. Its smoothing uses later months, so these gaps overstate what the readings of the time could have given.",
    ]
    for tab in tabs:
        tab.pop("note")
    charts["lei-ret"] = {"type": "tabs", "title": "Share prices after the leading indicator rose or fell", "source": f"{SPX}; OECD, Share prices; {OECD}; {END}", "note": notes, "tabs": tabs}

    # hindsight check: the indicator's change against the share price change of the months around it
    change, ret = us.diff(), month_end.pct_change()
    for k in [-2, -1, 0, 1, 2]:
        print("corr of index change in m with S&P change in m", f"{-k:+d}", round(pd.concat([change, ret.shift(k)], axis=1).dropna().loc["1956":"2025"].corr().iloc[0, 1], 3))

    # 4. Spells below 100
    sp = spells(us, recession)
    print(sp.to_string(), "without", (~sp["recession"]).sum(), "of", len(sp))
    span = pd.period_range("1957-01", "2025-12", freq="M")
    months = recession.loc["1957-01":"2025-12"]
    starts = [m for m in months.index[1:] if months[m] == 1 and months[m - 1] == 0]
    lasts = [m for m in months.index[:-1] if months[m] == 1 and months[m + 1] == 0]
    false = sp[~sp["recession"]]
    charts["lei-false"] = {
        "type": "line",
        "title": "The US leading indicator and recessions",
        "subtitle": "OECD composite leading indicator for the US, long-run average = 100, monthly, 1957 to 2025; NBER recessions shaded",
        "source": f"{OECD}; {NBER}; {END}",
        "format": "number",
        "x": [str(m) for m in span],
        "directLabels": False,
        "series": [{"name": "Leading indicator", "data": [r(us.get(m), 2) for m in span]}, {"name": "Long-run average", "data": [100] * len(span)}],
        "bands": [{"from": str(a), "to": str(b), "label": ""} for a, b in zip(starts, lasts)],
        "note": [
            f"Since 1957 the indicator stayed below 100 for six months or more {len(sp)} times. {len(false)} of them came with no recession under way or starting within 18 months: " + ", ".join(str(a.year) for a in false["start"]) + ".",
            "The 2018-20 spell is counted as followed by a recession, the one of the pandemic in the spring of 2020, which no indicator of the economy foresaw.",
        ],
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

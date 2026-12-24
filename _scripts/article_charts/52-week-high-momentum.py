"""The charts of /articles/52-week-high-momentum.

Writes assets/data/article-charts/52-week-high-momentum.json and nothing else. The factor returns come from the
Global Factor Data of Jensen, Kelly and Pedersen (2023), the public files behind jkpfactors.com: each month all
shares of a country are sorted into thirds on a signal, and the factor is the top third minus the bottom third,
held for one month. Two signals are used: `prc_highprc_252d`, the price divided by its highest price of the
last 252 trading days (the 52-week high ratio of George and Hwang, 2004), and `ret_12_1`, the return over the
twelve months up to one month before (ordinary momentum). Both come value-weighted with capped weights
(`vw_cap`) and equal-weighted (`ew`). The files end in December 2024.

The article's Python buttons fetch the same files with `toolkit.performance.get_jkp_factor_returns`, a Finance
Toolkit function that is still being built (logged in .claude/automation/toolkit-gaps.md). Until then this script
downloads the public CSV files once into CACHE:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/52-week-high-momentum.py
"""

import io
import json
import os
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

SLUG = "52-week-high-momentum"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("WKH_CACHE", f"/root/.cache/website-tools/{SLUG}"))
URL = "https://jkpfactors.s3.amazonaws.com/public/%5B{region}%5D_%5B{signal}%5D_%5Bmonthly%5D_%5B{weighting}%5D.zip"
SOURCE = "Jensen, Kelly and Pedersen, Global Factor Data (jkpfactors.com); data to 31 December 2024"
HIGH, MOM = "prc_highprc_252d", "ret_12_1"
WEIGHTS = {"vw_cap": "Value-weighted", "ew": "Equal-weighted"}
MARKETS = {"usa": "United States", "gbr": "United Kingdom", "deu": "Germany", "jpn": "Japan", "world_ex_us": "World outside the US"}
BUILD = (
    "Each month Jensen, Kelly and Pedersen sort all shares of a country into thirds on the signal, with the "
    "breakpoints taken from the largest shares (NYSE shares in the United States), and the factor is the top third "
    "minus the bottom third over the next month. It is a paper portfolio without costs. Value-weighted portfolios "
    "cap each share's weight at the market value of the 80th percentile of NYSE shares, so a few giants do not "
    "dominate."
)
SIGNAL = (
    "The 52-week high ratio is a share's price at the end of the month divided by its highest price of the last "
    "252 trading days. Shares close to their high (a ratio near 1) are bought and shares far below it are sold."
)


def series(region: str, signal: str, weighting: str) -> pd.Series:
    """Monthly returns of one factor, as decimals by month, cached."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"{region}_{signal}_{weighting}.csv"
    if not path.exists():
        request = urllib.request.Request(URL.format(region=region, signal=signal, weighting=weighting), headers={"User-Agent": "Mozilla/5.0"})
        with zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(request, timeout=60).read())) as archive:
            path.write_bytes(archive.read(archive.namelist()[0]))
    table = pd.read_csv(path, parse_dates=["date"])
    return table.set_index(table["date"].dt.to_period("M"))["ret"].loc[:"2024-12"].astype(float)


def r(x, digits: int = 4):
    return None if pd.isna(x) else round(float(x), digits)


def t_value(x: pd.Series) -> float:
    return float(x.mean() / x.std() * np.sqrt(x.count()))


def growth(x: pd.Series, start: str) -> tuple[list, list]:
    """Value of one dollar at each month-end, starting at 1 at the end of `start`."""
    value = (1 + x).cumprod()
    return [start] + [str(m) for m in value.index], [1.0] + [r(v, 4) for v in value]


def main() -> None:
    us = {(s, w): series("usa", s, w) for s in (HIGH, MOM) for w in WEIGHTS}
    charts = {}

    # 1. average return per year before, during and after George and Hwang's sample
    periods = {"Jul 1926 to Jun 1963": ("1926-07", "1963-06"), "Jul 1963 to Dec 2001 (the paper's years)": ("1963-07", "2001-12"), "Jan 2002 to Dec 2024": ("2002-01", "2024-12")}
    rows = {}
    for w, label in WEIGHTS.items():
        x = us[(HIGH, w)]
        rows[label] = [x[a:b].mean() * 12 for a, b in periods.values()]
        for (name, (a, b)) in periods.items():
            print(f"periods {label:15s} {name:42s} {x[a:b].mean() * 100:.2f}% a month, t {t_value(x[a:b]):.2f}")
    charts["wkh-periods"] = {
        "type": "bar",
        "title": "The 52-week high strategy in US shares per period",
        "subtitle": "Average return per year of US shares near their 52-week high minus shares far below it, before, during and after the sample of George and Hwang (2004)",
        "x": list(periods),
        "series": [{"name": label, "data": [r(v) for v in values]} for label, values in rows.items()],
        "format": "percent",
        "note": [
            SIGNAL,
            BUILD,
            "Average return per year is twelve times the average monthly return. In George and Hwang's own test, all US shares equally weighted and each group held for six months, the strategy earned 0.45% a month from July 1963 to December 2001.",
            "The equal-weighted strategy earned 0.44% a month from July 1963 to December 2001 (t-value 1.9), 0.38% from 2002 to 2024 (t-value 1.2) and -0.38% before July 1963 (t-value -1.2). Value-weighted: 0.21% (t-value 1.0), 0.26% (0.9) and -0.11% (-0.4).",
        ],
        "source": SOURCE,
    }

    # 2. value of one dollar over the whole period, with the two rebounds
    x_axis, vw = growth(us[(HIGH, "vw_cap")], "1926-05")
    _, ew = growth(us[(HIGH, "ew")], "1926-05")
    for w, label in WEIGHTS.items():
        x = us[(HIGH, w)]
        print(f"growth {label}: one dollar to {(1 + x).prod():.2f}, average {x.mean() * 100:.2f}% a month, t {t_value(x):.2f}")
        for a, b in [("1932-06", "1933-07"), ("1933-04", "1933-07"), ("2009-03", "2009-05"), ("2009-01", "2009-12")]:
            print(f"   {label} {a} to {b}: {(1 + x[a:b]).prod() - 1:.3f}")
        rest = x[~x.index.year.isin([1932, 1933, 2009])]
        print(f"   {label} without 1932, 1933 and 2009: {rest.mean() * 100:.2f}% a month, t {t_value(rest):.2f}")
        top = (1 + x).cumprod()
        print(f"   {label} highest value {top.max():.2f} in {top.idxmax()}")
    charts["wkh-growth"] = {
        "type": "line",
        "title": "Value of one dollar in the 52-week high strategy",
        "subtitle": "US shares near their 52-week high minus shares far below it, value of one dollar (log scale), month-end values, May 1926 to December 2024",
        "x": x_axis,
        "series": [{"name": "Value-weighted", "data": vw}, {"name": "Equal-weighted", "data": ew}],
        "format": "price",
        "log": True,
        "markers": [{"x": "1933-07", "label": "1933 rebound"}, {"x": "2009-05", "label": "2009 rebound"}],
        "note": [
            SIGNAL,
            BUILD,
            "Value-weighted, the strategy lost 55% from April to July 1933 and 41% from March to May 2009. Without 1932, 1933 and 2009 it averaged 0.25% a month (t-value 1.9), against 0.10% a month with them.",
        ],
        "source": SOURCE,
    }

    # 3. against ordinary momentum: value of one dollar, and what each adds beyond the other
    h, m = us[(HIGH, "vw_cap")], us[(MOM, "vw_cap")]
    both = pd.concat([h, m], axis=1, keys=["h", "m"]).dropna()
    x_axis, high_line = growth(both["h"], "1926-12")
    _, mom_line = growth(both["m"], "1926-12")
    alone, beyond = {}, {}
    for w, label in WEIGHTS.items():
        d = pd.concat([us[(HIGH, w)], us[(MOM, w)]], axis=1, keys=["h", "m"]).dropna()
        hm = sm.OLS(d["h"], sm.add_constant(d["m"])).fit()
        mh = sm.OLS(d["m"], sm.add_constant(d["h"])).fit()
        alone[label] = [d["h"].mean() * 12, d["m"].mean() * 12]
        beyond[label] = [hm.params["const"] * 12, mh.params["const"] * 12]
        print(f"race {label}: 52wh {d['h'].mean() * 100:.2f}% (t {t_value(d['h']):.2f}), momentum {d['m'].mean() * 100:.2f}% (t {t_value(d['m']):.2f}) a month")
        print(f"   52wh beyond momentum {hm.params['const'] * 100:.2f}% a month (t {hm.tvalues['const']:.2f}), momentum beyond 52wh {mh.params['const'] * 100:.2f}% (t {mh.tvalues['const']:.2f}), correlation {d['h'].corr(d['m']):.2f}")
        print(f"   one dollar: 52wh {(1 + d['h']).prod():.2f}, momentum {(1 + d['m']).prod():.2f}")
        for a, b in [("1963-07", "2001-12"), ("2002-01", "2024-12")]:
            p = d[a:b]
            o1 = sm.OLS(p["h"], sm.add_constant(p["m"])).fit()
            o2 = sm.OLS(p["m"], sm.add_constant(p["h"])).fit()
            print(f"   {a} to {b}: 52wh {p['h'].mean() * 100:.2f}%, momentum {p['m'].mean() * 100:.2f}%, 52wh beyond {o1.params['const'] * 100:.2f}% (t {o1.tvalues['const']:.2f}), momentum beyond {o2.params['const'] * 100:.2f}% (t {o2.tvalues['const']:.2f})")
    labels = ["52-week high", "Momentum"]
    charts["wkh-race"] = {
        "type": "tabs",
        "title": "The 52-week high against ordinary momentum",
        "subtitle": "US shares, value of one dollar in each strategy (log scale, December 1926 to December 2024), and the average return per year of each on its own and beyond what the other explains",
        "tabs": [
            {
                "type": "line",
                "label": "Value of one dollar",
                "title": "Value of one dollar, value-weighted",
                "x": x_axis,
                "series": [{"name": "52-week high", "data": high_line}, {"name": "Momentum", "data": mom_line}],
                "format": "price",
                "log": True,
                "markers": [{"x": "1933-07", "label": "1933 rebound"}, {"x": "2009-05", "label": "2009 rebound"}],
            },
            {
                "type": "bar",
                "label": "On its own",
                "title": "Average return per year",
                "x": labels,
                "series": [{"name": label, "data": [r(v) for v in values]} for label, values in alone.items()],
                "format": "percent",
            },
            {
                "type": "bar",
                "label": "Beyond the other",
                "title": "Average return per year beyond what the other strategy explains",
                "x": labels,
                "series": [{"name": label, "data": [r(v) for v in values]} for label, values in beyond.items()],
                "format": "percent",
            },
        ],
        "note": [
            "Momentum buys the third of shares with the highest return over the twelve months up to one month before and sells the third with the lowest. The 52-week high strategy buys the third closest to its 52-week high and sells the third furthest below it. Both are built the same way by Jensen, Kelly and Pedersen.",
            "The return beyond the other strategy is the constant of a regression of one strategy's monthly returns on the other's, times twelve. Value-weighted, the 52-week high strategy earned -0.40% a month beyond momentum (t-value -3.8) and momentum 0.55% a month beyond the 52-week high (t-value 5.8). The two strategies' monthly returns have a correlation of 0.73.",
            "From July 1963 to December 2001, momentum beyond the 52-week high was 0.71% a month (t-value 4.2), value-weighted, and the 52-week high beyond momentum -0.26% (t-value -1.4). From 2002 to 2024 neither added anything beyond the other.",
        ],
        "source": SOURCE,
    }

    # 4. other markets, January 1987 to December 2024
    tabs = []
    for w, label in WEIGHTS.items():
        values = {MARKETS[k]: [series(k, s, w)["1987-01":"2024-12"] for s in (HIGH, MOM)] for k in MARKETS}
        for name, (a, b) in values.items():
            print(f"markets {label:15s} {name:22s} 52wh {a.mean() * 100:.2f}% (t {t_value(a):.2f}), momentum {b.mean() * 100:.2f}% (t {t_value(b):.2f}) a month")
        tabs.append(
            {
                "type": "bar",
                "label": label,
                "title": f"Average return per year, {label.lower()}",
                "x": list(values),
                "series": [
                    {"name": "52-week high", "data": [r(a.mean() * 12) for a, _ in values.values()]},
                    {"name": "Momentum", "data": [r(b.mean() * 12) for _, b in values.values()]},
                ],
                "format": "percent",
            }
        )
    charts["wkh-markets"] = {
        "type": "tabs",
        "title": "The 52-week high and momentum in other markets",
        "subtitle": "Average return per year of shares near their 52-week high minus shares far below it, and of ordinary momentum, January 1987 to December 2024, in US dollars",
        "tabs": tabs,
        "note": [
            SIGNAL,
            "Outside the United States the breakpoints come from the largest shares of each country, and the returns are in US dollars. The world outside the US includes the emerging markets. Data for other countries starts in August 1986, so all markets are shown from January 1987.",
            "Equal-weighted, the 52-week high strategy earned 1.03% a month in the United Kingdom (t-value 5.1), 0.93% in Germany (4.0), 0.53% in the world outside the US (3.8), 0.56% in the United States (2.1) and -0.27% in Japan (-1.3). Value-weighted the figures were 0.38%, 0.58%, 0.30%, 0.34% and -0.18%.",
        ],
        "source": SOURCE,
    }

    # 5. calendar months, January against the rest
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    bars = {}
    for w, label in WEIGHTS.items():
        x = us[(HIGH, w)]["1927-01":"2024-12"]
        by_month = x.groupby(x.index.month).mean()
        bars[label] = [r(by_month[i]) for i in range(1, 13)]
        january = x.index.month == 1
        print(f"months {label}: January {x[january].mean() * 100:.2f}%, other months {x[~january].mean() * 100:.2f}% (t {t_value(x[~january]):.2f})")
        for a, b in [("1927-01", "1963-06"), ("1963-07", "2001-12"), ("2002-01", "2024-12")]:
            p = x[a:b]
            j = p.index.month == 1
            print(f"   {a} to {b}: January {p[j].mean() * 100:.2f}%, other months {p[~j].mean() * 100:.2f}% (t {t_value(p[~j]):.2f})")
        print(f"   Januaries with a loss: {(x[january] < 0).sum()} of {january.sum()}")
    charts["wkh-months"] = {
        "type": "bar",
        "title": "The 52-week high strategy per calendar month",
        "subtitle": "US shares near their 52-week high minus shares far below it, average return per calendar month, January 1927 to December 2024",
        "x": months,
        "series": [{"name": label, "data": data} for label, data in bars.items()],
        "format": "percent",
        "note": [
            SIGNAL,
            "Value-weighted, the strategy lost 2.8% in the average January and earned 0.36% in the average other month (t-value 2.3). Equal-weighted: -5.9% and 0.66% (t-value 4.1). It lost money in 70 of the 98 Januaries, value-weighted.",
        ],
        "source": SOURCE,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

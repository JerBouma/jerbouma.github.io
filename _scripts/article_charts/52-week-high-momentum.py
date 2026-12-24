"""The charts of /articles/52-week-high-momentum.

Writes assets/data/article-charts/52-week-high-momentum.json and nothing else. The factor returns come from the
Global Factor Data of Jensen, Kelly and Pedersen (2023), the public files behind jkpfactors.com: each month all
shares of a country are sorted into thirds on a signal, and the factor is the top third minus the bottom third,
held for one month. Two signals are used: `prc_highprc_252d`, the price divided by its highest price of the
last 252 trading days (the 52-week high ratio of George and Hwang, 2004), and `ret_12_1`, the return over the
twelve months up to one month before (ordinary momentum). Both come value-weighted with capped weights
(`vw_cap`) and equal-weighted (`ew`). The release used runs to December 2025.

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
URL = "https://data.jkpfactors.com/public/%5B{region}%5D_%5B{signal}%5D_%5Bmonthly%5D_%5B{weighting}%5D.zip"
SOURCE = "Jensen, Kelly and Pedersen, Global Factor Data (jkpfactors.com); data to 31 December 2025"
HIGH, MOM = "prc_highprc_252d", "ret_12_1"
WEIGHTS = {"vw_cap": "Value-weighted", "ew": "Equal-weighted"}
MARKETS = {"usa": "United States", "gbr": "United Kingdom", "deu": "Germany", "jpn": "Japan"}
BUILD = (
    "Each month Jensen, Kelly and Pedersen sort the shares of a country into thirds on the signal. The breakpoints "
    "come from the shares larger than the 20th percentile of NYSE shares, and the smaller shares are put into the "
    "three groups with the same breakpoints. The factor is the top third minus the bottom third over the next month, "
    "a paper portfolio without costs. Value-weighted portfolios weight shares by market value capped at the 80th "
    "percentile of NYSE shares, so no single giant dominates."
)
SIGNAL = (
    "The 52-week high ratio is a share's price at the end of the month divided by its highest price of the last "
    "252 trading days. Shares close to their high (a ratio near 1) are bought and shares far below it are sold."
)
PERIODS = {"Jul 1926 to Jun 1963": ("1926-07", "1963-06"), "Jul 1963 to Dec 2001": ("1963-07", "2001-12"), "Jan 2002 to Dec 2025": ("2002-01", "2025-12")}


def series(region: str, signal: str, weighting: str) -> pd.Series:
    """Monthly returns of one factor, as decimals by month, cached."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"{region}_{signal}_{weighting}.csv"
    if not path.exists():
        request = urllib.request.Request(URL.format(region=region, signal=signal, weighting=weighting), headers={"User-Agent": "Mozilla/5.0"})
        with zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(request, timeout=60).read())) as archive:
            path.write_bytes(archive.read(archive.namelist()[0]))
    table = pd.read_csv(path, parse_dates=["date"])
    return table.set_index(table["date"].dt.to_period("M"))["ret"].loc[:"2025-12"].astype(float)


def r(x, digits: int = 4):
    return None if pd.isna(x) else round(float(x), digits)


def t_value(x: pd.Series) -> float:
    return float(x.mean() / x.std() * np.sqrt(x.count()))


def pct(x: float, digits: int = 2) -> str:
    return f"{x * 100:.{digits}f}%"


def growth(x: pd.Series, start: str) -> tuple[list, list]:
    """Value of one dollar at each month-end, starting at 1 at the end of `start`."""
    value = (1 + x).cumprod()
    return [start] + [str(m) for m in value.index], [1.0] + [r(v, 4) for v in value]


def compound(x: pd.Series, a: str, b: str) -> float:
    return float((1 + x[a:b]).prod() - 1)


def main() -> None:
    us = {(s, w): series("usa", s, w) for s in (HIGH, MOM) for w in WEIGHTS}
    vw, ew = us[(HIGH, "vw_cap")], us[(HIGH, "ew")]
    charts = {}

    # 1. average return per year before, during and after George and Hwang's sample
    stats = {w: {name: (us[(HIGH, w)][a:b].mean(), t_value(us[(HIGH, w)][a:b])) for name, (a, b) in PERIODS.items()} for w in WEIGHTS}
    for w, label in WEIGHTS.items():
        for name, (m, t) in stats[w].items():
            print(f"periods {label:15s} {name:22s} {pct(m)} a month, {pct(m * 12, 1)} a year, t {t:.2f}")
    e, v = stats["ew"], stats["vw_cap"]
    keys = list(PERIODS)
    charts["wkh-periods"] = {
        "type": "bar",
        "cards": False,
        "title": "The 52-week high strategy in US shares per period",
        "subtitle": "Average return per year, before, during and after the years George and Hwang studied",
        "x": [k.replace("Jul 1963 to Dec 2001", "Jul 1963 to Dec 2001 (the paper's years)") for k in keys],
        "series": [{"name": label, "data": [r(stats[w][k][0] * 12) for k in keys]} for w, label in WEIGHTS.items()],
        "format": "percent",
        "note": [
            "US shares near their 52-week high minus shares far below it. " + SIGNAL,
            BUILD,
            "Average return per year is twelve times the average monthly return. In George and Hwang's own test, all US shares equally weighted, the top and bottom 30% and each group held for six months, the strategy earned 0.45% a month from July 1963 to December 2001.",
            f"Equal-weighted, the strategy earned {pct(e[keys[1]][0])} a month from July 1963 to December 2001 (t-value {e[keys[1]][1]:.1f}), {pct(e[keys[2]][0])} from 2002 to 2025 (t-value {e[keys[2]][1]:.1f}) and {pct(e[keys[0]][0])} before July 1963 (t-value {e[keys[0]][1]:.1f}). Value-weighted: {pct(v[keys[1]][0])} ({v[keys[1]][1]:.1f}), {pct(v[keys[2]][0])} ({v[keys[2]][1]:.1f}) and {pct(v[keys[0]][0])} ({v[keys[0]][1]:.1f}).",
        ],
        "source": SOURCE,
    }

    # 2. value of one dollar over the whole period, with the rebounds
    x_axis, vw_line = growth(vw, "1926-05")
    _, ew_line = growth(ew, "1926-05")
    facts = {}
    for w, label in WEIGHTS.items():
        x = us[(HIGH, w)]
        value = (1 + x).cumprod()
        rest = x[~x.index.year.isin([1932, 1933, 2009])]
        facts[w] = {
            "end": value.iloc[-1], "peak": value.max(), "peak_at": value.idxmax(), "mean": x.mean(), "t": t_value(x),
            "1932": compound(x, "1932-07", "1932-08"), "1933": compound(x, "1933-04", "1933-07"), "2009": compound(x, "2009-03", "2009-05"),
            "rest": rest.mean(), "rest_t": t_value(rest),
        }
        f = facts[w]
        print(f"growth {label}: one dollar to {f['end']:.2f}, high {f['peak']:.2f} in {f['peak_at']}, average {pct(f['mean'])} a month (t {f['t']:.2f})")
        print(f"   Jul-Aug 1932 {f['1932']:.3f}, Apr-Jul 1933 {f['1933']:.3f}, Mar-May 2009 {f['2009']:.3f}, without 1932, 1933, 2009 {pct(f['rest'])} (t {f['rest_t']:.2f})")
        print("   value", value["1932-05":"1933-08"].round(2).tolist())
    f = facts["vw_cap"]
    charts["wkh-growth"] = {
        "type": "line",
        "title": "Value of one dollar in the 52-week high strategy",
        "subtitle": "US shares, log scale, May 1926 to December 2025",
        "x": x_axis,
        "series": [{"name": "Value-weighted", "data": vw_line}, {"name": "Equal-weighted", "data": ew_line}],
        "format": "price",
        "log": True,
        "markers": [{"x": "1932-08", "label": "1932-33 rebounds"}, {"x": "2009-05", "label": "2009 rebound"}],
        "note": [
            "US shares near their 52-week high minus shares far below it, month-end values. " + SIGNAL,
            BUILD,
            f"Value-weighted, the strategy lost {pct(-f['1932'], 0)} in July and August 1932, {pct(-f['1933'], 0)} from April to July 1933 and {pct(-f['2009'], 0)} from March to May 2009. It averaged {pct(f['mean'])} a month over the whole period (t-value {f['t']:.1f}) and {pct(f['rest'])} without 1932, 1933 and 2009 (t-value {f['rest_t']:.1f}).",
        ],
        "source": SOURCE,
    }

    # 3. against ordinary momentum: value of one dollar, and what each adds beyond the other
    both = pd.concat([vw, us[(MOM, "vw_cap")]], axis=1, keys=["h", "m"]).dropna()
    x_axis, high_line = growth(both["h"], "1926-12")
    _, mom_line = growth(both["m"], "1926-12")
    alone, beyond, race = {}, {}, {}
    for w, label in WEIGHTS.items():
        d = pd.concat([us[(HIGH, w)], us[(MOM, w)]], axis=1, keys=["h", "m"]).dropna()
        hm = sm.OLS(d["h"], sm.add_constant(d["m"])).fit()
        mh = sm.OLS(d["m"], sm.add_constant(d["h"])).fit()
        alone[label] = [d["h"].mean() * 12, d["m"].mean() * 12]
        beyond[label] = [hm.params["const"] * 12, mh.params["const"] * 12]
        race[w] = {"hm": hm.params["const"], "hm_t": hm.tvalues["const"], "mh": mh.params["const"], "mh_t": mh.tvalues["const"], "corr": d["h"].corr(d["m"]), "h_end": (1 + d["h"]).prod(), "m_end": (1 + d["m"]).prod(), "m": d["m"].mean(), "m_t": t_value(d["m"])}
        q = race[w]
        print(f"race {label}: momentum {pct(q['m'])} a month (t {q['m_t']:.2f}); 52wh beyond momentum {pct(q['hm'])} (t {q['hm_t']:.2f}), momentum beyond 52wh {pct(q['mh'])} (t {q['mh_t']:.2f}), correlation {q['corr']:.2f}; one dollar {q['h_end']:.2f} against {q['m_end']:.2f}")
        for a, b in [("1963-07", "2001-12"), ("2002-01", "2025-12")]:
            p_ = d[a:b]
            o1 = sm.OLS(p_["h"], sm.add_constant(p_["m"])).fit()
            o2 = sm.OLS(p_["m"], sm.add_constant(p_["h"])).fit()
            race[w][a] = (o1.params["const"], o1.tvalues["const"], o2.params["const"], o2.tvalues["const"])
            print(f"   {a} to {b}: 52wh {pct(p_['h'].mean())}, momentum {pct(p_['m'].mean())}, 52wh beyond {pct(o1.params['const'])} (t {o1.tvalues['const']:.2f}), momentum beyond {pct(o2.params['const'])} (t {o2.tvalues['const']:.2f})")
    q = race["vw_cap"]
    labels = ["52-week high", "Momentum"]
    charts["wkh-race"] = {
        "type": "tabs",
        "title": "The 52-week high against ordinary momentum",
        "subtitle": "US shares, December 1926 to December 2025",
        "tabs": [
            {
                "type": "line",
                "label": "Value of one dollar",
                "title": "Value of one dollar, value-weighted (log scale)",
                "x": x_axis,
                "series": [{"name": "52-week high", "data": high_line}, {"name": "Momentum", "data": mom_line}],
                "format": "price",
                "log": True,
                "markers": [{"x": "1932-08", "label": "1932-33 rebounds"}, {"x": "2009-05", "label": "2009 rebound"}],
            },
            {
                "type": "bar",
                "cards": False,
                "label": "On its own",
                "title": "Average return per year",
                "x": labels,
                "series": [{"name": label, "data": [r(v) for v in values]} for label, values in alone.items()],
                "format": "percent",
            },
            {
                "type": "bar",
                "cards": False,
                "label": "Beyond the other",
                "title": "Average return per year beyond what the other strategy explains",
                "x": labels,
                "series": [{"name": label, "data": [r(v) for v in values]} for label, values in beyond.items()],
                "format": "percent",
            },
        ],
        "note": [
            "Momentum buys the third of shares with the highest return over the twelve months up to one month before and sells the third with the lowest. The 52-week high strategy buys the third closest to its 52-week high and sells the third furthest below it. Both are built the same way by Jensen, Kelly and Pedersen.",
            f"The return beyond the other strategy is the constant of a regression of one strategy's monthly returns on the other's, times twelve. Value-weighted, the 52-week high strategy earned {pct(q['hm'])} a month beyond momentum (t-value {q['hm_t']:.1f}) and momentum {pct(q['mh'])} a month beyond the 52-week high (t-value {q['mh_t']:.1f}). The two strategies' monthly returns have a correlation of {q['corr']:.2f}.",
            f"From July 1963 to December 2001, momentum beyond the 52-week high was {pct(q['1963-07'][2])} a month (t-value {q['1963-07'][3]:.1f}), value-weighted, and the 52-week high beyond momentum {pct(q['1963-07'][0])} (t-value {q['1963-07'][1]:.1f}). From 2002 to 2025: {pct(q['2002-01'][2])} (t-value {q['2002-01'][3]:.1f}) and {pct(q['2002-01'][0])} (t-value {q['2002-01'][1]:.1f}).",
        ],
        "source": SOURCE,
    }

    # 4. other markets, January 1987 to December 2025, equal-weighted first
    tabs, mk = [], {}
    for w in ["ew", "vw_cap"]:
        label = WEIGHTS[w]
        values = {MARKETS[k]: [series(k, s, w)["1987-01":"2025-12"] for s in (HIGH, MOM)] for k in MARKETS}
        mk[w] = {name: (a.mean(), t_value(a), b.mean(), t_value(b)) for name, (a, b) in values.items()}
        for name, (a, ta, b, tb) in mk[w].items():
            print(f"markets {label:15s} {name:15s} 52wh {pct(a)} ({pct(a * 12, 1)} a year, t {ta:.2f}), momentum {pct(b)} ({pct(b * 12, 1)}, t {tb:.2f})")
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
    e, v = mk["ew"], mk["vw_cap"]
    order = list(MARKETS.values())
    charts["wkh-markets"] = {
        "type": "tabs",
        "title": "The 52-week high and momentum in four countries",
        "subtitle": "January 1987 to December 2025, in US dollars",
        "tabs": tabs,
        "note": [
            "Shares near their 52-week high minus shares far below it, and ordinary momentum, each built within the country. " + SIGNAL,
            "Outside the United States the breakpoints come from the shares of each country above the 20th percentile of NYSE market values, and the returns are in US dollars. Data for the other countries starts in August 1986, so all four are shown from January 1987.",
            "Equal-weighted, the 52-week high strategy earned " + ", ".join(f"{pct(e[n][0])} a month in {n} (t-value {e[n][1]:.1f})" for n in order) + ". Value-weighted: " + ", ".join(f"{pct(v[n][0])} ({v[n][1]:.1f})" for n in order) + ".",
        ],
        "source": SOURCE,
    }

    # 5. calendar months, January against the rest
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    bars, jan = {}, {}
    for w, label in WEIGHTS.items():
        x = us[(HIGH, w)]["1927-01":"2025-12"]
        by_month = x.groupby(x.index.month).mean()
        bars[label] = [r(by_month[i]) for i in range(1, 13)]
        j = x.index.month == 1
        jan[w] = (x[j].mean(), x[~j].mean(), t_value(x[~j]), int((x[j] < 0).sum()), int(j.sum()))
        print(f"months {label}: January {pct(jan[w][0])}, other months {pct(jan[w][1])} (t {jan[w][2]:.2f}), Januaries with a loss {jan[w][3]} of {jan[w][4]}")
        for a, b in PERIODS.values():
            p_ = x[a:b]
            jj = p_.index.month == 1
            print(f"   {a} to {b}: January {pct(p_[jj].mean())}, other months {pct(p_[~jj].mean())} (t {t_value(p_[~jj]):.2f})")
    a, b = jan["vw_cap"], jan["ew"]
    charts["wkh-months"] = {
        "type": "bar",
        "title": "The 52-week high strategy per calendar month",
        "subtitle": "US shares, average return, January 1927 to December 2025",
        "x": months,
        "series": [{"name": label, "data": data} for label, data in bars.items()],
        "format": "percent",
        "note": [
            "US shares near their 52-week high minus shares far below it. " + SIGNAL,
            f"Value-weighted, the strategy returned {pct(a[0], 1)} in the average January and {pct(a[1])} in the average other month (t-value {a[2]:.1f}), and it lost money in {a[3]} of the {a[4]} Januaries. Equal-weighted: {pct(b[0], 1)} and {pct(b[1])} (t-value {b[2]:.1f}), with a loss in {b[3]} of the {b[4]} Januaries.",
        ],
        "source": SOURCE,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

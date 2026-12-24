"""The charts of /articles/short-term-reversal.

Writes assets/data/article-charts/short-term-reversal.json and nothing else. The US series come from Kenneth
French's data library: the short-term reversal factor (ST_Rev, last month's losers minus last month's winners,
from February 1926) and the six portfolios formed on size and the prior month's return it is built from. The
other countries come from the Global Factor Data of Jensen, Kelly and Pedersen (2023), the `ret_1_0` factor
(the past month's return, signed so that losers minus winners is positive). The market factor comes from the
Finance Toolkit (`toolkit.performance.get_factor_returns`).

The article's Python buttons fetch the reversal series with `toolkit.performance.get_factor_returns("ST_Rev")`,
`toolkit.performance.get_fama_and_french_portfolios("size_short_term_reversal")` and
`toolkit.performance.get_jkp_factor_returns("ret_1_0")`, Finance Toolkit functions or options that are still
being built (logged in .claude/automation/toolkit-gaps.md). Until then this script downloads the public files
once into CACHE:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/short-term-reversal.py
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
from financetoolkit import Toolkit

SLUG = "short-term-reversal"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("STR_CACHE", f"/root/.cache/website-tools/{SLUG}"))
FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/{name}_CSV.zip"
JKP = "https://data.jkpfactors.com/public/%5B{region}%5D_%5Bret_1_0%5D_%5Bmonthly%5D_%5B{weighting}%5D.zip"
END = "2025-12"
SOURCE_FF = "Kenneth R. French Data Library, Short-Term Reversal Factor; data to 31 December 2025"
SOURCE_SIZE = "Kenneth R. French Data Library, 6 Portfolios Formed on Size and Short-Term Reversal; data to 31 December 2025"
SOURCE_JKP = "Jensen, Kelly and Pedersen, Global Factor Data (jkpfactors.com); data to 31 December 2025"
BUILD = (
    "Each month Ken French splits US shares (NYSE, AMEX and NASDAQ) at the median NYSE market value into small and "
    "big, and on the past month's return at the 30th and 70th NYSE percentiles into losers, middle and winners. The "
    "reversal factor is the average of the small and big losers minus the average of the small and big winners, "
    "value-weighted and held for one month, a paper portfolio without costs."
)
PERIODS = {
    "1926 to 1933": ("1926-02", "1933-12"),
    "1934 to 1987": ("1934-01", "1987-12"),
    "1988 to 2025": ("1988-01", END),
}
MARKETS = {"usa": "United States", "gbr": "United Kingdom", "deu": "Germany", "jpn": "Japan"}


def download(url: str, path: Path) -> None:
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(request, timeout=60).read())) as archive:
        path.write_bytes(archive.read(archive.namelist()[0]))


def french(name: str, block: int = 0) -> pd.DataFrame:
    """One monthly block of a Ken French CSV file, as decimals by month, cached."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"{name}.csv"
    if not path.exists():
        download(FRENCH.format(name=name), path)
    lines = path.read_text().splitlines()
    header = [i for i, line in enumerate(lines) if line.startswith(",")][block]
    columns = [c.strip() for c in lines[header].split(",")[1:]]
    rows = []
    for line in lines[header + 1 :]:
        parts = line.split(",")
        if len(parts[0].strip()) != 6:
            break
        rows.append(parts)
    index = pd.PeriodIndex([row[0].strip() for row in rows], freq="M")
    table = pd.DataFrame([[float(x) for x in row[1:]] for row in rows], index=index, columns=columns) / 100
    return table.loc[:END]


def jkp(region: str, weighting: str) -> pd.Series:
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"jkp_{region}_ret_1_0_{weighting}.csv"
    if not path.exists():
        download(JKP.format(region=region, weighting=weighting), path)
    table = pd.read_csv(path, parse_dates=["date"])
    return table.set_index(table["date"].dt.to_period("M"))["ret"].loc[:END].astype(float)


def r(x, digits: int = 4):
    return None if pd.isna(x) else round(float(x), digits)


def t_value(x: pd.Series) -> float:
    return float(x.mean() / x.std() * np.sqrt(x.count()))


def pct(x: float, digits: int = 1) -> str:
    return f"{x * 100:.{digits}f}%"


def main() -> None:
    st = french("F-F_ST_Reversal_Factor")["ST_Rev"]
    six = french("6_Portfolios_ME_Prior_1_0")
    deciles_ew = french("10_Portfolios_Prior_1_0", block=1)
    toolkit = Toolkit(["SPY"], benchmark_ticker=None)
    market = toolkit.performance.get_factor_returns("Mkt-RF", period="monthly")["Mkt-RF"].loc[:END]
    charts = {}

    # 1. average return per year before, during and after Jegadeesh's sample, and per decade
    stats = {name: (st[a:b].mean() * 12, t_value(st[a:b])) for name, (a, b) in PERIODS.items()}
    for name, (m, t) in stats.items():
        print(f"periods {name:42s} {pct(m, 2)} a year, t {t:.2f}")
    early, late = st["1934-01":"1987-12"], st["1988-01":END]
    t_gap = (early.mean() - late.mean()) / np.sqrt(early.var() / len(early) + late.var() / len(late))
    decades = st.groupby((st.index.year // 10) * 10).mean() * 12
    spread = deciles_ew["Lo PRIOR"] - deciles_ew["Hi PRIOR"]
    print(f"gap between the two periods t {t_gap:.1f}; equal-weighted extreme deciles 1934-1987 {pct(spread['1934-01':'1987-12'].mean(), 2)} a month")
    print("decades", decades.round(4).to_dict())
    keys = list(PERIODS)
    charts["str-periods"] = {
        "type": "tabs",
        "title": "The short-term reversal strategy in US shares",
        "subtitle": "Average return per year, last month's losers minus winners; Jegadeesh studied 1934 to 1987",
        "tabs": [
            {
                "label": "Per period",
                "type": "bar",
                "cards": False,
                "x": keys,
                "series": [{"name": "Reversal factor", "data": [r(stats[k][0]) for k in keys]}],
                "format": "percent",
            },
            {
                "label": "Per decade",
                "type": "bar",
                "cards": False,
                "x": [("1926-1929" if d == 1920 else ("2020-2025" if d == 2020 else f"{d}s")) for d in decades.index],
                "series": [{"name": "Reversal factor", "data": [r(v) for v in decades]}],
                "format": "percent",
            },
        ],
        "note": [
            BUILD,
            "Average return per year is twelve times the average monthly return. The 1920s start in February 1926 and the last bar runs from 2020 to 2025.",
            f"From 1934 to 1987 the factor earned {pct(stats[keys[1]][0], 2)} a year (t-value {stats[keys[1]][1]:.1f}), from 1988 to 2025 {pct(stats[keys[2]][0], 2)} (t-value {stats[keys[2]][1]:.1f}) and from 1926 to 1933 {pct(stats[keys[0]][0], 2)} (t-value {stats[keys[0]][1]:.1f}). The gap between the last two periods has a t-value of {t_gap:.1f}. Jegadeesh (1990) sorted shares on a forecast from several past months and found 2.49% a month between the extreme tenths in 1934 to 1987; the equal-weighted lowest minus highest tenth on last month's return alone earned {pct(spread['1934-01':'1987-12'].mean(), 2)} a month in the same years.",
        ],
        "source": SOURCE_FF,
    }

    # 2. value of one dollar, and the return beyond the market
    growth = (1 + st).cumprod()
    peak = growth.idxmax()
    print(f"growth: 1987-12 {growth['1987-12']:.0f}, peak {peak} {growth.max():.0f}, 2025-12 {growth.iloc[-1]:.0f}, from peak {growth.iloc[-1] / growth.max() - 1:.3f}")
    for y in (2024, 2025):
        print(y, round((1 + st[str(y)]).prod() - 1, 4))
    data = pd.concat([st, market], axis=1).dropna()
    beyond = {}
    for name, (a, b) in PERIODS.items():
        x = data.loc[a:b]
        fit = sm.OLS(x["ST_Rev"], sm.add_constant(x["Mkt-RF"])).fit()
        beyond[name] = (fit.params["const"] * 12, fit.tvalues["const"], fit.params["Mkt-RF"])
        print(f"beyond market {name:42s} {pct(beyond[name][0], 2)} a year, t {beyond[name][1]:.2f}, beta {beyond[name][2]:.2f}")
    market_late = data.loc["1988-01":END, "Mkt-RF"].mean() * 12
    print(f"market premium 1988-2025 {pct(market_late, 2)}")
    charts["str-growth"] = {
        "type": "tabs",
        "title": "Value of one dollar in the short-term reversal strategy",
        "subtitle": "US shares, January 1926 to December 2025",
        "tabs": [
            {
                "label": "Value of one dollar",
                "type": "line",
                "x": ["1926-01"] + [str(m) for m in growth.index],
                "series": [{"name": "Reversal factor", "data": [1.0] + [r(v, 3) for v in growth]}],
                "format": "price",
                "log": True,
                "markers": [{"x": "1990-07", "label": "Jegadeesh published"}, {"x": str(peak), "label": "Peak"}],
            },
            {
                "label": "Beyond the market",
                "type": "bar",
                "cards": False,
                "x": keys,
                "series": [
                    {"name": "Average return", "data": [r(stats[k][0]) for k in keys]},
                    {"name": "Beyond the market's moves", "data": [r(beyond[k][0]) for k in keys]},
                ],
                "format": "percent",
            },
        ],
        "note": [
            "Log scale: each step up the axis is the same percentage gain. The value of one dollar compounds the monthly returns of the factor, without costs.",
            f"The return beyond the market is the constant of a regression of the factor's monthly returns on the market's return above Treasury bills, times twelve. From 1988 to 2025 the factor moved {beyond[keys[2]][2]:.2f} times the market's move (t-value of the constant {beyond[keys[2]][1]:.1f}), and the market earned {pct(market_late)} a year above bills; from 1934 to 1987 the constant was {pct(beyond[keys[1]][0])} a year (t-value {beyond[keys[1]][1]:.1f}).",
        ],
        "source": SOURCE_FF + "; market factor from the same library",
    }

    # 3. small and big shares
    small = six["SMALL LoPRIOR"] - six["SMALL HiPRIOR"]
    big = six["BIG LoPRIOR"] - six["BIG HiPRIOR"]
    size_periods = {k: v for k, v in PERIODS.items() if k != keys[0]}
    size = {}
    for name, (a, b) in size_periods.items():
        size[name] = (small[a:b].mean() * 12, t_value(small[a:b]), big[a:b].mean() * 12, t_value(big[a:b]))
        print(f"size {name:42s} small {pct(size[name][0], 2)} (t {size[name][1]:.1f}), big {pct(size[name][2], 2)} (t {size[name][3]:.1f})")
    ext_early, ext_late = spread["1934-01":"1987-12"], spread["1988-01":END]
    print(f"equal-weighted extreme tenths: 1934-1987 {pct(ext_early.mean(), 2)} a month ({pct(ext_early.mean() * 12)} a year, t {t_value(ext_early):.1f}), 1988-2025 {pct(ext_late.mean(), 2)} a month ({pct(ext_late.mean() * 12)} a year, t {t_value(ext_late):.1f})")
    s1, s2 = list(size_periods)
    charts["str-size"] = {
        "type": "bar",
        "cards": False,
        "title": "Short-term reversal in small and large US shares",
        "subtitle": "Average return per year, last month's losers minus last month's winners",
        "x": list(size_periods),
        "series": [
            {"name": "Small companies", "data": [r(size[k][0]) for k in size_periods]},
            {"name": "Large companies", "data": [r(size[k][2]) for k in size_periods]},
        ],
        "format": "percent",
        "note": [
            "Small companies are below the median NYSE market value, large companies above it. Each bar is the losers minus the winners of last month within that size group, value-weighted, held for one month and without costs.",
            f"Small companies: {pct(size[s1][0])} a year from 1934 to 1987 (t-value {size[s1][1]:.1f}) and {pct(size[s2][0])} from 1988 to 2025 (t-value {size[s2][1]:.1f}). Large companies: {pct(size[s1][2])} ({size[s1][3]:.1f}) and {pct(size[s2][2])} ({size[s2][3]:.1f}). With every share weighted equally and only the lowest and highest tenth on last month's return, the reversal earned {pct(ext_early.mean(), 2)} a month from 1934 to 1987 (t-value {t_value(ext_early):.1f}) and {pct(ext_late.mean(), 2)} a month from 1988 to 2025 (t-value {t_value(ext_late):.1f}), from Ken French's 10 portfolios formed on the prior month's return.",
        ],
        "source": SOURCE_SIZE + "; 10 Portfolios Formed on Prior 1-0 Return",
    }

    # 4. other markets, value-weighted
    windows = {"1987 to 2025": ("1987-01", END), "2010 to 2025": ("2010-01", END)}
    markets = {}
    for region, name in MARKETS.items():
        s = jkp(region, "vw_cap")
        e = jkp(region, "ew")
        markets[region] = {w: (s[a:b].mean() * 12, t_value(s[a:b])) for w, (a, b) in windows.items()}
        print(f"market {name:15s}", {w: (pct(m, 2), round(t, 1)) for w, (m, t) in markets[region].items()}, "ew 1987-2025", pct(e["1987-01":END].mean() * 12, 2))
    w1, w2 = list(windows)
    charts["str-markets"] = {
        "type": "tabs",
        "title": "Short-term reversal in four countries",
        "subtitle": "Average return per year, last month's losers minus last month's winners, in US dollars",
        "tabs": [
            {
                "label": w,
                "type": "bar",
                "cards": False,
                "x": list(MARKETS.values()),
                "series": [{"name": "Reversal factor", "data": [r(markets[region][w][0]) for region in MARKETS]}],
                "format": "percent",
            }
            for w in windows
        ],
        "note": [
            "Each month Jensen, Kelly and Pedersen sort the shares of a country into thirds on the past month's return. The breakpoints come from the shares larger than the 20th percentile of NYSE shares, and the factor is the bottom third minus the top third, weighted by market value capped at the 80th percentile of NYSE shares and held for one month, without costs.",
            "From 1987 to 2025: " + ", ".join(f"{MARKETS[g]} {pct(markets[g][w1][0])} a year (t-value {markets[g][w1][1]:.1f})" for g in MARKETS) + ". With equal weights the numbers for Germany and Britain swing far apart, which points to the price jumps of very small, thinly traded shares rather than a pattern an investor could use.",
        ],
        "source": SOURCE_JKP,
    }

    # 5. calendar months, before and after 1988
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    month_periods = {"1927 to 1987": ("1927-01", "1987-12"), "1988 to 2025": ("1988-01", END)}
    months = {}
    for name, (a, b) in month_periods.items():
        x = st[a:b]
        other = x[x.index.month != 1]
        months[name] = x.groupby(x.index.month).mean()
        print(f"months {name}: January {pct(months[name][1], 2)}, other months {pct(other.mean(), 2)} a month, {pct(other.mean() * 12, 2)} a year (t {t_value(other):.1f})")
    m1, m2 = list(month_periods)
    other_late = st["1988-01":END][st["1988-01":END].index.month != 1]
    charts["str-months"] = {
        "type": "bar",
        "title": "The short-term reversal strategy per calendar month",
        "subtitle": "US shares, average return in each month",
        "x": month_names,
        "series": [{"name": name, "data": [r(months[name][m]) for m in range(1, 13)]} for name in month_periods],
        "format": "percent",
        "note": [
            BUILD,
            f"From 1988 to 2025 the factor earned {pct(months[m2][1], 2)} in the average January and {pct(other_late.mean(), 2)} in the average other month (t-value {t_value(other_late):.1f}).",
        ],
        "source": SOURCE_FF,
    }

    # break-even cost per trade if both sides are replaced in full every month (four trades of the portfolio's size)
    for name, (a, b) in list(PERIODS.items())[1:]:
        print(f"break-even cost per trade {name}: {pct(st[a:b].mean() / 4, 3)}")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

"""The charts of /articles/long-term-reversal.

Writes assets/data/article-charts/long-term-reversal.json and nothing else. The US series come from Kenneth
French's data library: the long-term reversal factor (LT_Rev, losers minus winners on the return from 60 to 13
months back, from January 1931), the six portfolios formed on size and that return it is built from, the ten
portfolios formed on it, and the three factors (Mkt-RF, SMB, HML). The other countries come from the Global
Factor Data of Jensen, Kelly and Pedersen (2023), the `ret_60_12` factor (signed so that losers minus winners
is positive).

The article's Python buttons fetch the reversal series with `toolkit.performance.get_factor_returns("LT_Rev")`,
`toolkit.performance.get_fama_and_french_portfolios("size_long_term_reversal")`,
`get_fama_and_french_portfolios("prior_60_13_deciles")` and `toolkit.performance.get_jkp_factor_returns("ret_60_12")`,
Finance Toolkit functions or options that are still being built (logged in .claude/automation/toolkit-gaps.md).
Until then this script downloads the public files once into CACHE:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/long-term-reversal.py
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

SLUG = "long-term-reversal"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("LTR_CACHE", f"/root/.cache/website-tools/{SLUG}"))
FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/{name}_CSV.zip"
JKP = "https://data.jkpfactors.com/public/%5B{region}%5D_%5Bret_60_12%5D_%5Bmonthly%5D_%5B{weighting}%5D.zip"
END = "2025-12"
SOURCE_FF = "Kenneth R. French Data Library, Long-Term Reversal Factor; data to 31 December 2025"
SOURCE_SIZE = "Kenneth R. French Data Library, 6 and 10 Portfolios Formed on Prior (13-60) Return; data to 31 December 2025"
SOURCE_JKP = "Jensen, Kelly and Pedersen, Global Factor Data (jkpfactors.com); data to 31 December 2025"
BUILD = (
    "Each month Ken French splits US shares (NYSE, AMEX and NASDAQ) at the median NYSE market value into small and "
    "big, and on the return from five years to one year back (months 60 to 13) at the 30th and 70th NYSE "
    "percentiles into losers, middle and winners. The reversal factor is the average of the small and big losers "
    "minus the average of the small and big winners, value-weighted and re-sorted every month, a paper portfolio "
    "without costs."
)
EARLY = ("1931-01", "1982-12")
LATE = ("1983-01", END)
PERIODS = {"1931 to 1982": EARLY, "1983 to 2025": LATE}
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
    lines = path.read_text(errors="ignore").splitlines()
    header = [i for i, line in enumerate(lines) if line.startswith(",")][block]
    columns = [c.strip() for c in lines[header].split(",")[1:]]
    rows = []
    for line in lines[header + 1 :]:
        parts = line.split(",")
        if len(parts[0].strip()) != 6:
            break
        rows.append(parts)
    index = pd.PeriodIndex([row[0].strip() for row in rows], freq="M")
    table = pd.DataFrame([[float(x) for x in row[1:]] for row in rows], index=index, columns=columns)
    table = table.where(table > -99) / 100
    return table.loc[:END]


def jkp(region: str, weighting: str) -> pd.Series:
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"jkp_{region}_ret_60_12_{weighting}.csv"
    if not path.exists():
        download(JKP.format(region=region, weighting=weighting), path)
    table = pd.read_csv(path, parse_dates=["date"])
    return table.set_index(table["date"].dt.to_period("M"))["ret"].loc[:END].astype(float)


def r(x, digits: int = 4):
    return None if pd.isna(x) else round(float(x), digits)


def t_value(x: pd.Series) -> float:
    x = x.dropna()
    return float(x.mean() / x.std() * np.sqrt(x.count()))


def pct(x: float, digits: int = 1) -> str:
    return f"{x * 100:.{digits}f}%"


def main() -> None:
    lt = french("F-F_LT_Reversal_Factor")["LT_Rev"]
    factors = french("F-F_Research_Data_Factors")
    six = french("6_Portfolios_ME_Prior_60_13")
    deciles_vw = french("10_Portfolios_Prior_60_13", block=0)
    deciles_ew = french("10_Portfolios_Prior_60_13", block=1)
    charts = {}
    keys = list(PERIODS)

    # 1. average return per year in and after De Bondt and Thaler's sample, and per decade
    stats = {k: (lt[a:b].mean() * 12, t_value(lt[a:b])) for k, (a, b) in PERIODS.items()}
    early, late = lt[EARLY[0] : EARLY[1]], lt[LATE[0] : LATE[1]]
    t_gap = (early.mean() - late.mean()) / np.sqrt(early.var() / len(early) + late.var() / len(late))
    for k, (m, t) in stats.items():
        print(f"periods {k}: {pct(m, 2)} a year, t {t:.2f}")
    print(f"gap t {t_gap:.1f}; whole period {pct(lt.mean() * 12, 2)} (t {t_value(lt):.1f})")
    no30s = lt["1940-01":"1982-12"]
    print(f"1940-1982 {pct(no30s.mean() * 12, 2)} (t {t_value(no30s):.1f})")
    decades = lt.groupby((lt.index.year // 10) * 10).mean() * 12
    print("decades", (decades * 100).round(1).to_dict())
    charts["ltr-periods"] = {
        "type": "tabs",
        "title": "The long-term reversal strategy in US shares",
        "subtitle": "Average return per year, past losers minus past winners",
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
                "x": [("1931-1939" if d == 1930 else ("2020-2025" if d == 2020 else f"{d}s")) for d in decades.index],
                "series": [{"name": "Reversal factor", "data": [r(v) for v in decades]}],
                "format": "percent",
            },
        ],
        "note": [
            BUILD,
            "Average return per year is twelve times the average monthly return. The first decade starts in January 1931 and the last bar runs from 2020 to 2025. De Bondt and Thaler's data ran from 1926 to 1982.",
            f"From 1931 to 1982 the factor earned {pct(stats[keys[0]][0], 2)} a year (t-value {stats[keys[0]][1]:.1f}) and from 1983 to 2025 {pct(stats[keys[1]][0], 2)} (t-value {stats[keys[1]][1]:.1f}). The gap between the two periods has a t-value of {t_gap:.1f}. Without the 1930s, from 1940 to 1982, the factor earned {pct(no30s.mean() * 12, 2)} a year (t-value {t_value(no30s):.1f}).",
        ],
        "source": SOURCE_FF,
    }

    # 2. value of one dollar
    growth = (1 + lt).cumprod()
    peak = growth.idxmax()
    mid = {
        "1983 to 2003": lt["1983-01":"2003-12"],
        "2004 to 2025": lt["2004-01":END],
    }
    for k, x in mid.items():
        print(f"growth {k}: {pct(x.mean() * 12, 2)} a year (t {t_value(x):.1f}), compound {pct((1 + x).prod() - 1)}")
    hml = factors["HML"]
    hml_growth = (1 + hml["1931-01":END]).cumprod()
    print(
        f"growth: 1982-12 {growth['1982-12']:.2f}, peak {peak} {growth.max():.2f}, 2025-12 {growth.iloc[-1]:.2f}, "
        f"from peak {growth.iloc[-1] / growth.max() - 1:.3f}; HML same months {hml_growth.iloc[-1] / hml_growth[peak] - 1:.3f}; "
        f"low after peak {growth[peak:].idxmin()} {growth[peak:].min():.2f}"
    )
    charts["ltr-growth"] = {
        "type": "line",
        "title": "Value of one dollar in the long-term reversal strategy",
        "subtitle": "US shares, December 1930 to December 2025, log scale",
        "x": ["1930-12"] + [str(m) for m in growth.index],
        "series": [{"name": "Reversal factor", "data": [1.0] + [r(v, 3) for v in growth]}],
        "format": "price",
        "log": True,
        "markers": [{"x": "1985-07", "label": "Paper published"}, {"x": str(peak), "label": "Peak"}],
        "note": [
            "Log scale: each step up the axis is the same percentage gain. The value of one dollar compounds the monthly returns of the factor, without costs.",
            f"One dollar grew to ${growth['1982-12']:.2f} by December 1982 and ${growth.max():.2f} at its peak in January 2004, and was worth ${growth.iloc[-1]:.2f} in December 2025, {pct(1 - growth.iloc[-1] / growth.max(), 0)} below the peak. The value factor (HML) fell {pct(1 - hml_growth.iloc[-1] / hml_growth[peak], 0)} over the same months.",
        ],
        "source": SOURCE_FF,
    }

    # 3. return beyond the market, and beyond the market, size and value
    data = pd.concat([lt.rename("LT_Rev"), factors], axis=1).dropna()
    beyond = {}
    for k, (a, b) in PERIODS.items():
        x = data.loc[a:b]
        capm = sm.OLS(x["LT_Rev"], sm.add_constant(x["Mkt-RF"])).fit()
        three = sm.OLS(x["LT_Rev"], sm.add_constant(x[["Mkt-RF", "SMB", "HML"]])).fit()
        beyond[k] = {
            "capm": capm.params["const"] * 12,
            "capm_t": capm.tvalues["const"],
            "three": three.params["const"] * 12,
            "three_t": three.tvalues["const"],
            "hml": three.params["HML"],
            "smb": three.params["SMB"],
            "corr": x["LT_Rev"].corr(x["HML"]),
            "hml_mean": x["HML"].mean() * 12,
        }
        print(f"beyond {k}: " + ", ".join(f"{n} {v:.3f}" for n, v in beyond[k].items()))
    charts["ltr-value"] = {
        "type": "bar",
        "cards": False,
        "title": "The long-term reversal strategy beyond the market, size and value",
        "subtitle": "US shares, return per year",
        "x": keys,
        "series": [
            {"name": "Average", "data": [r(stats[k][0]) for k in keys]},
            {"name": "Beyond market", "data": [r(beyond[k]["capm"]) for k in keys]},
            {"name": "Beyond three factors", "data": [r(beyond[k]["three"]) for k in keys]},
        ],
        "format": "percent",
        "note": [
            "The return beyond the factors is the constant of a regression of the reversal factor's monthly returns on the market's return above Treasury bills (Mkt-RF), and in the third bar also on the size (SMB) and value (HML) factors of Fama and French, times twelve.",
            f"1931 to 1982: beyond the market {pct(beyond[keys[0]]['capm'])} a year (t-value {beyond[keys[0]]['capm_t']:.1f}), beyond all three {pct(beyond[keys[0]]['three'])} (t-value {beyond[keys[0]]['three_t']:.1f}), with a value loading of {beyond[keys[0]]['hml']:.2f} and a correlation with HML of {beyond[keys[0]]['corr']:.2f}. 1983 to 2025: {pct(beyond[keys[1]]['capm'])} ({beyond[keys[1]]['capm_t']:.1f}) and {pct(beyond[keys[1]]['three'])} ({beyond[keys[1]]['three_t']:.1f}), value loading {beyond[keys[1]]['hml']:.2f}, correlation {beyond[keys[1]]['corr']:.2f}.",
        ],
        "source": SOURCE_FF + "; Fama/French 3 Factors from the same library",
    }

    # 4. other markets, value-weighted with capped weights, 1991 to 2025
    window = ("1991-01", END)
    markets = {}
    for region, name in MARKETS.items():
        s = jkp(region, "vw_cap")[window[0] : window[1]]
        markets[region] = (s.mean() * 12, t_value(s), str(s.index[0]))
        print(f"market {name}: {pct(markets[region][0], 2)} a year, t {markets[region][1]:.1f}, from {markets[region][2]}")
    us_long = jkp("usa", "vw_cap")
    print(f"JKP usa {us_long.index[0]}-1982 {pct(us_long[:'1982-12'].mean() * 12, 2)} (t {t_value(us_long[:'1982-12']):.1f})")
    charts["ltr-markets"] = {
        "type": "bar",
        "cards": False,
        "title": "Long-term reversal in four countries",
        "subtitle": "Average return per year, past losers minus past winners, in US dollars, 1991 to 2025",
        "x": list(MARKETS.values()),
        "series": [{"name": "Reversal factor", "data": [r(markets[g][0]) for g in MARKETS]}],
        "format": "percent",
        "note": [
            "Each month Jensen, Kelly and Pedersen sort the shares of a country into thirds on the return from 60 to 12 months back. The breakpoints come from the shares larger than the 20th percentile of NYSE shares, and the factor is the bottom third minus the top third, weighted by market value capped at the 80th percentile of NYSE shares, without costs. The series for Britain, Germany and Japan start in January 1991.",
            "From 1991 to 2025: " + ", ".join(f"{MARKETS[g]} {pct(markets[g][0])} a year (t-value {markets[g][1]:.1f})" for g in MARKETS) + ".",
        ],
        "source": SOURCE_JKP,
    }

    # 5. calendar months, before and after 1983
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    months = {}
    other = {}
    for k, (a, b) in PERIODS.items():
        x = lt[a:b]
        months[k] = x.groupby(x.index.month).mean()
        other[k] = x[x.index.month != 1]
        share = months[k][1] / (x.mean() * 12)
        print(f"months {k}: January {pct(months[k][1], 2)}, other {pct(other[k].mean(), 2)} a month ({pct(other[k].mean() * 11, 2)} over 11 months, t {t_value(other[k]):.1f}), January share {share:.2f}")
    charts["ltr-months"] = {
        "type": "bar",
        "title": "The long-term reversal strategy per calendar month",
        "subtitle": "US shares, average return in each month",
        "x": month_names,
        "series": [{"name": k, "data": [r(months[k][m]) for m in range(1, 13)]} for k in keys],
        "format": "percent",
        "note": [
            BUILD,
            f"From 1931 to 1982 the factor earned {pct(months[keys[0]][1], 2)} in the average January and {pct(other[keys[0]].mean(), 2)} in the average other month (t-value {t_value(other[keys[0]]):.1f}); from 1983 to 2025 {pct(months[keys[1]][1], 2)} and {pct(other[keys[1]].mean(), 2)} (t-value {t_value(other[keys[1]]):.1f}).",
        ],
        "source": SOURCE_FF,
    }

    # 6. small and big, and equal-weighted extreme tenths
    small = six["SMALL LoPRIOR"] - six["SMALL HiPRIOR"]
    big = six["BIG LoPRIOR"] - six["BIG HiPRIOR"]
    ext_ew = deciles_ew["Lo PRIOR"] - deciles_ew["Hi PRIOR"]
    ext_vw = deciles_vw["Lo PRIOR"] - deciles_vw["Hi PRIOR"]
    sz = {}
    for k, (a, b) in PERIODS.items():
        sz[k] = {
            "small": small[a:b].mean() * 12, "small_t": t_value(small[a:b]),
            "big": big[a:b].mean() * 12, "big_t": t_value(big[a:b]),
            "ew": ext_ew[a:b].mean() * 12, "ew_t": t_value(ext_ew[a:b]),
            "vw": ext_vw[a:b].mean() * 12, "vw_t": t_value(ext_vw[a:b]),
        }
        print(f"size {k}: " + ", ".join(f"{n} {v:.3f}" for n, v in sz[k].items()))
    size_chart_not_used = {  # numbers go to Data and method

        "type": "tabs",
        "title": "Long-term reversal by size and by weighting",
        "subtitle": "US shares, average return per year, losers minus winners of the past five years",
        "tabs": [
            {
                "label": "Small and large",
                "type": "bar",
                "cards": False,
                "x": keys,
                "series": [
                    {"name": "Small companies", "data": [r(sz[k]["small"]) for k in keys]},
                    {"name": "Large companies", "data": [r(sz[k]["big"]) for k in keys]},
                ],
                "format": "percent",
            },
            {
                "label": "Extreme tenths",
                "type": "bar",
                "cards": False,
                "x": keys,
                "series": [
                    {"name": "Equal weights", "data": [r(sz[k]["ew"]) for k in keys]},
                    {"name": "Value weights", "data": [r(sz[k]["vw"]) for k in keys]},
                ],
                "format": "percent",
            },
        ],
        "note": [
            "Small companies are below the median NYSE market value, large companies above it; each bar is the losers minus the winners within that size group, value-weighted. The extreme tenths are the bottom minus the top tenth of all shares on the return from 60 to 13 months back, with every share counting equally or by its market value.",
            f"1931 to 1982: small {pct(sz[keys[0]]['small'])} (t-value {sz[keys[0]]['small_t']:.1f}), large {pct(sz[keys[0]]['big'])} ({sz[keys[0]]['big_t']:.1f}), equal-weighted tenths {pct(sz[keys[0]]['ew'])} ({sz[keys[0]]['ew_t']:.1f}), value-weighted tenths {pct(sz[keys[0]]['vw'])} ({sz[keys[0]]['vw_t']:.1f}). 1983 to 2025: {pct(sz[keys[1]]['small'])} ({sz[keys[1]]['small_t']:.1f}), {pct(sz[keys[1]]['big'])} ({sz[keys[1]]['big_t']:.1f}), {pct(sz[keys[1]]['ew'])} ({sz[keys[1]]['ew_t']:.1f}) and {pct(sz[keys[1]]['vw'])} ({sz[keys[1]]['vw_t']:.1f}).",
        ],
        "source": SOURCE_SIZE,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

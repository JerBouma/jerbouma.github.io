"""The charts of /articles/interest-rates-mean-reverting.

Writes assets/data/article-charts/interest-rates-mean-reverting.json and nothing else. The yields are the yearly
long-term government bond yields of 15 countries from the Global Macro Database, through the Finance Toolkit's
get_long_term_interest_rate (gmdb_source=True); inflation is get_inflation_rate (yearly, the same database). The
unit root tests are the Toolkit's get_unit_root_test (Augmented Dickey-Fuller with a constant, lags chosen by the
AIC) and get_kpss_test.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/interest-rates-mean-reverting.py

The main sample is 1870 to 2025, with the gaps inside a country's record (Germany 1922-23 and 1944-47, Spain
1937-39, Belgium 1914-18) filled by straight lines; Switzerland starts in 1880. The simulations use a fixed seed.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "interest-rates-mean-reverting"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
COUNTRIES = [
    "United States", "United Kingdom", "France", "Netherlands", "Germany", "Italy", "Spain", "Belgium",
    "Denmark", "Norway", "Sweden", "Switzerland", "Japan", "Canada", "Australia",
]
SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen), long-term government bond yields; data to 31 December 2025"
SIMULATIONS = 500
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def unit_root(data, regression="c"):
    econometrics = Econometrics(data=data, changes="none")
    return econometrics.get_unit_root_test(period="yearly", regression=regression)


def kpss(data):
    econometrics = Econometrics(data=data, changes="none")
    return econometrics.get_kpss_test(period="yearly")


def ar1(series):
    """Slope, long-run mean and shock volatility of an AR(1) fitted by OLS, and its half-life in years."""
    x = series.dropna().values
    slope, constant = np.polyfit(x[:-1], x[1:], 1)
    residuals = x[1:] - (constant + slope * x[:-1])
    half_life = np.log(0.5) / np.log(slope) if 0 < slope < 1 else np.inf
    return slope, constant / (1 - slope), residuals.std(ddof=2), half_life


def simulate(slope, mean, volatility, years, rng, simulations=SIMULATIONS):
    """AR(1) paths with 100 years of burn-in; slope 1 is a random walk that starts at the mean."""
    out = np.empty((years, simulations))
    level = np.full(simulations, mean)
    for t in range(-100, years):
        level = mean + slope * (level - mean) + rng.normal(0, volatility, simulations)
        if t >= 0:
            out[t] = level
    if slope == 1:
        out = out - out[0] + mean
    return pd.DataFrame(out, index=pd.period_range("1800", periods=years, freq="Y"))


def forecast_errors(series, horizon, first_origin=1900):
    """Out-of-sample errors of three forecasts made with only the years up to each origin."""
    y = series.dropna()
    years, v = y.index.year.values, y.values
    rows = []
    for i in range(len(v) - horizon):
        if years[i] < first_origin:
            continue
        known = v[: i + 1]
        slope, constant = np.polyfit(known[:-1], known[1:], 1)
        if slope < 1:
            mean = constant / (1 - slope)
            reversion = mean + slope**horizon * (known[-1] - mean)
        else:
            reversion = known[-1]
        rows.append({
            "Origin": years[i],
            "No change": v[i + horizon] - known[-1],
            "Return to the mean": v[i + horizon] - reversion,
            "Historical average": v[i + horizon] - known.mean(),
        })
    return pd.DataFrame(rows).set_index("Origin")


def diebold_mariano(loss_a, loss_b, horizon):
    """Mean loss differential over its Newey-West standard error with horizon - 1 lags."""
    d = np.asarray(loss_a) - np.asarray(loss_b)
    n, dc = len(d), d - d.mean()
    variance = dc @ dc / n
    for k in range(1, horizon):
        variance += 2 * (1 - k / horizon) * (dc[k:] @ dc[:-k]) / n
    return d.mean() / np.sqrt(variance / n)


def main():
    economics = Economics(api_key=KEY, start_date="1700-01-01", end_date="2025-12-31")
    yields_all = economics.get_long_term_interest_rate(countries=COUNTRIES, period="yearly", gmdb_source=True)
    yields_all = yields_all.loc[:"2025", COUNTRIES]
    inflation_all = economics.get_inflation_rate(countries=COUNTRIES, period="yearly").loc[:"2025", COUNTRIES]
    yields = yields_all.loc["1870":"2025"].interpolate(limit_area="inside")
    inflation = inflation_all.loc["1870":"2025"]
    log = {}
    rng = np.random.default_rng(0)
    charts = {}

    # 1. The US yield and its average
    us = yields["United States"]
    average = us.mean()
    side = np.sign(us - average)
    runs, current, start = [], None, None
    for year, s in side.items():
        if s != current:
            if current is not None:
                runs.append((current, str(start), str(previous), int(previous.year - start.year + 1)))
            current, start = s, year
        previous = year
    runs.append((current, str(start), str(previous), int(previous.year - start.year + 1)))
    log["us"] = {
        "1870": r(us.iloc[0]), "2025": r(us.iloc[-1]), "average": r(average), "max": (str(us.idxmax()), r(us.max())),
        "min": (str(us.idxmin()), r(us.min())), "longest runs": sorted(runs, key=lambda x: -x[3])[:4],
        "crossings": len(runs) - 1,
    }
    years = [str(p) for p in us.index]
    charts["irm-us"] = {
        "type": "line",
        "title": "US long-term government bond yield and its average",
        "subtitle": "Yearly average, %, 1870 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": years,
        "series": [
            {"name": "Yield", "data": [r(v) for v in us]},
            {"name": "Average, 1870 to 2025", "data": [r(average)] * len(us)},
        ],
        "markers": [{"x": "1981", "label": "1981 peak"}, {"x": "2020", "label": "Low"}],
        "note": [
            f"The yield averaged {average:.1%} over the 156 years. It was {us.iloc[0]:.1%} in 1870 and {us.iloc[-1]:.1%} in 2025, "
            f"with a high of {us.max():.1%} in {us.idxmax()} and a low of {us.min():.1%} in {us.idxmin()}.",
            "The Global Macro Database's yearly series; Shiller's monthly yield of US government bonds, averaged per year, "
            "moves with it (a correlation of 0.999 from 1871).",
        ],
    }

    # 2. The unit root test in 15 countries, 1870 to 2025 and each country's full record
    tests = {}
    tabs = []
    for label, data in (("1870 to 2025", yields), ("Each country's full record", yields_all.loc[:"2025"].interpolate(limit_area="inside"))):
        result = unit_root(data)
        stats = result.loc["ADF Statistic"].astype(float)
        critical = result.loc["Critical Value 5%"].astype(float)
        rejects = result.loc["Reject Unit Root (5%)"].astype(bool)
        order = stats.sort_values().index
        first_years = {c: str(data[c].first_valid_index()) for c in COUNTRIES}
        tests[label] = {
            "rejects": int(rejects.sum()), "p": result.loc["P-Value"].astype(float).round(3).to_dict(),
            "stat": stats.round(2).to_dict(), "first": first_years,
        }
        tabs.append({
            "label": label,
            "type": "bar",
            "x": list(order),
            "format": "ratio",
            "series": [
                {"name": "Test statistic", "data": [r(stats[c], 2) for c in order]},
                {"name": "5% critical value", "data": [r(critical[c], 2) for c in order]},
            ],
        })
    for start in ("1801", "1805"):
        france = unit_root(yields_all.loc[start:"2025", ["France"]])
        tests[f"france from {start}"] = bool(france.loc["Reject Unit Root (5%)", "France"])
    gaps = {c: [str(y) for y in yields_all[c].loc[yields_all[c].first_valid_index():"2025"].index[yields_all[c].loc[yields_all[c].first_valid_index():"2025"].isna()]] for c in COUNTRIES}
    tests["gaps"] = {c: v for c, v in gaps.items() if v}
    assert tests["gaps"] == {
        "United Kingdom": ["1728"], "Germany": ["1922", "1923", "1944", "1945", "1946", "1947"],
        "Spain": [str(y) for y in range(1824, 1834)] + ["1937", "1938", "1939"], "Belgium": [str(y) for y in range(1914, 1919)],
        "Norway": ["1821", "1843", "1844"],
    }, tests["gaps"]
    k = kpss(yields)
    tests["kpss 1870"] = {"rejects stationarity": int(k.loc["Reject Stationarity (5%)"].astype(bool).sum()),
                          "which": list(k.columns[k.loc["Reject Stationarity (5%)"].astype(bool)])}
    trend = unit_root(yields, regression="ct")
    tests["with trend 1870"] = int(trend.loc["Reject Unit Root (5%)"].astype(bool).sum())
    log["tests"] = tests
    full = tests["Each country's full record"]
    rejected_full = [c for c in COUNTRIES if full["p"][c] < 0.05]
    charts["irm-test"] = {
        "type": "tabs",
        "title": "The unit root test on long-term bond yields in 15 countries",
        "subtitle": "Test statistic and 5% critical value, yearly yields; below the critical value rejects a random walk",
        "source": SOURCE,
        "note": [
            "The Augmented Dickey-Fuller test with a constant, the number of lagged changes chosen by the AIC. Its starting "
            "assumption is a random walk: the yield has no level it returns to. A statistic below the 5% critical value "
            "rejects that in favour of a yield that reverts to its mean.",
            f"From 1870 to 2025 no country rejects the random walk (Switzerland from 1880). "
            f"On each country's full record, which starts between {min(full['first'].values())} (United Kingdom) and {max(full['first'].values())}, "
            f"{WORDS[len(rejected_full)]} reject it: {', '.join(rejected_full[:-1])} and {rejected_full[-1]}. France's very low statistic comes from yields of 20% to 34% "
            "in 1798 to 1800, after the French state had defaulted on two thirds of its debt; "
            + ("from 1801 it still rejects the random walk, narrowly, " if tests["france from 1801"] else "from 1801 it no longer rejects the random walk, ")
            + ("and from 1805 it no longer does." if not tests["france from 1805"] else "and from 1805 too."),
            "Gaps inside a record are filled with a straight line between the years on either side: the United Kingdom in 1728, "
            "Germany in 1922 to 1923 and 1944 to 1947, Spain in 1824 to 1833 and 1937 to 1939, Belgium in 1914 to 1918 and Norway in "
            "1821 and 1843 to 1844. Switzerland's record starts in 1880.",
            f"The KPSS test turns the question around and starts from a yield that reverts to its mean. From 1870 it rejects that in "
            f"{tests['kpss 1870']['rejects stationarity']} of the 15 countries ({' and '.join(tests['kpss 1870']['which'])}), so in the other "
            f"{15 - tests['kpss 1870']['rejects stationarity']} neither test can rule out the other's answer. The 15 countries are not "
            "independent tests: they shared the same wars, the same inflation of the 1970s and the same fall of yields after 1981.",
        ],
        "tabs": tabs,
    }

    # 3. Half-lives and how often the test finds slow reversion
    fits = {c: ar1(yields[c]) for c in COUNTRIES}
    half_lives = pd.Series({c: fits[c][3] for c in COUNTRIES})
    us_slope, us_mean, us_vol, us_half = fits["United States"]
    median_half = half_lives.median()
    log["half lives"] = half_lives.round(1).to_dict()
    log["us fit"] = (round(us_slope, 3), round(us_mean, 4), round(us_vol, 4), round(us_half, 1))
    spans = [25, 50, 75, 100, 125, 150, 175, 200, 225, 250]
    cases = [("5 years", 0.5 ** (1 / 5)), ("10 years", 0.5 ** (1 / 10)),
             (f"{median_half:.0f} years", 0.5 ** (1 / median_half)),
             (f"{us_half:.0f} years (US)", us_slope), ("Random walk", 1.0)]
    power = {}
    for name, slope in cases:
        power[name] = []
        for n in spans:
            sims = simulate(slope, us_mean, us_vol, n, rng)
            power[name].append(float(unit_root(sims).loc["Reject Unit Root (5%)"].astype(bool).mean()))
    log["power"] = {k: dict(zip(spans, v)) for k, v in power.items()}
    charts["irm-power"] = {
        "type": "line",
        "title": "Share of simulated mean-reverting yields found to revert",
        "subtitle": "Share of simulated yields found to revert, by years of data and half-life of the pull",
        "source": SOURCE,
        "format": "percent",
        "xname": "Years of data",
        "x": [str(n) for n in spans],
        "series": [{"name": name, "data": [r(v, 3) for v in power[name]]} for name, _ in cases],
        "note": [
            f"Each point is {SIMULATIONS} simulated yields that revert to a mean at a fixed speed (a first-order autoregression), "
            f"with the long-run level ({us_mean:.1%}) and yearly shocks ({us_vol:.2%}) of the US yield from 1870 to 2025, tested with the same "
            "Augmented Dickey-Fuller test. The half-life is the time in which a gap from the mean halves on average.",
            f"Fitted on 1870 to 2025, the half-life is {us_half:.0f} years for the US and {median_half:.0f} years in the median of the 15 countries (the line of {median_half:.0f} years). "
            "A fit by least squares tends to make a slow series look faster than it is, so the true half-lives may be longer.",
            "The random walk line is the false alarm rate: how often the test finds reversion in a yield that has none.",
        ],
    }

    # 4. Forecasts made at the time: return to the mean against no change
    forecast = {}
    errors_by = {(c, h): forecast_errors(yields[c], h) for c in COUNTRIES for h in (10, 5, 1)}

    def extra_error(horizon, first=1900, last=2025):
        out = {}
        for c in COUNTRIES:
            e = errors_by[(c, horizon)].loc[first:last]
            rmse = np.sqrt((e**2).mean())
            out[c] = {
                "Return to the mean": rmse["Return to the mean"] / rmse["No change"] - 1,
                "Historical average": rmse["Historical average"] / rmse["No change"] - 1,
                "dm": diebold_mariano(e["Return to the mean"] ** 2, e["No change"] ** 2, horizon),
                "rmse no change": rmse["No change"], "n": len(e),
            }
        return pd.DataFrame(out).T

    for horizon in (10, 5, 1):
        extra = extra_error(horizon)
        forecast[horizon] = {
            "reversion worse in": int((extra["Return to the mean"] > 0).sum()),
            "average worse in": int((extra["Historical average"] > 0).sum()),
            "median extra reversion": r(extra["Return to the mean"].median(), 3),
            "median extra average": r(extra["Historical average"].median(), 3),
            "significant": {c: r(v, 2) for c, v in extra["dm"].items() if abs(v) > 1.96},
            "better": list(extra.index[extra["Return to the mean"] < 0]),
            "us no change error": r(extra.loc["United States", "rmse no change"]),
            "n": int(extra["n"].iloc[0]),
        }
    CAP = 0.5
    periods = [("All forecasts from 1900", 1900, 2015), ("Made 1900 to 1949", 1900, 1949), ("Made 1950 to 1980", 1950, 1980), ("Made 1981 to 2015", 1981, 2015)]
    tabs = []
    forecast["periods"] = {}
    for label, first, last in periods:
        extra = extra_error(10, first, last)
        forecast["periods"][label] = {"worse in": int((extra["Return to the mean"] > 0).sum()), "median": r(extra["Return to the mean"].median(), 3),
                                      "significant": {c: r(v, 2) for c, v in extra["dm"].items() if abs(v) > 1.96}}
        order = extra["Return to the mean"].sort_values().index
        forecast["periods"][label]["cut"] = {c: r(extra.loc[c, "Return to the mean"], 2) for c in order if extra.loc[c, "Return to the mean"] > CAP}
        tabs.append({
            "label": label,
            "type": "bar",
            "x": list(order),
            "format": "percent",
            "series": [{"name": "Return to the mean", "data": [r(min(extra.loc[c, "Return to the mean"], CAP), 3) for c in order]}],
        })
    log["forecast"] = forecast
    f10, f5, f1 = forecast[10], forecast[5], forecast[1]
    fp = forecast["periods"]
    max_sig = max(len(forecast[h]["significant"]) for h in (10, 5, 1))
    charts["irm-forecast"] = {
        "type": "tabs",
        "title": "Error of a return to the mean against no change",
        "subtitle": "Ten-year forecasts of the yield made at the time, extra error against no change, %",
        "source": SOURCE,
        "note": [
            "Every year from 1900, each forecast uses only the yields from 1870 up to that year. No change forecasts the yield "
            "of that year. Return to the mean fits a first-order autoregression to the years known and lets the gap from its mean "
            "close at the fitted speed. The bars show how much larger (above zero) or smaller the root mean squared error of the "
            "return to the mean was than that of no change, ten years ahead, for forecasts made in the years of each tab (the last in 2015).",
            f"Over all forecasts, returning to the mean had more error than no change in {f10['reversion worse in']} of the 15 countries ten years ahead "
            f"({f10['median extra reversion']:.1%} more in the median one), in {f5['reversion worse in']} five years ahead and in {f1['reversion worse in']} one year ahead. "
            f"Made from 1900 to 1949 it had more error in {fp['Made 1900 to 1949']['worse in']} countries, from 1950 to 1980 in {fp['Made 1950 to 1980']['worse in']}, "
            f"and from 1981 to 2015 in {fp['Made 1981 to 2015']['worse in']}. A Diebold-Mariano test with Newey-West errors finds a difference beyond chance "
            f"in at most {WORDS[max_sig]} country per horizon over all forecasts.",
            f"Forecasting the historical average of the years known had more error than no change in all 15 countries at every horizon: "
            f"{f10['median extra average']:.0%} more ten years ahead and {f1['median extra average'] + 1:.1f} times the error one year ahead in the median country. "
            "The filled gaps in the German, Spanish and Belgian records use the years after them, so the few forecasts made inside a gap are not strictly made with the years known then.",
            "So that the other bars stay readable, bars above 50% are cut at 50%: "
            + "; ".join(f"{c}'s forecasts {label.lower()}, with {v:.0%} more error" for label, d in fp.items() for c, v in d["cut"].items()) + ".",
        ],
        "tabs": tabs,
    }

    # 5. Where it misleads: the start year, and real yields
    by_start = {}
    for start in range(1870, 1991):
        result = unit_root(us.loc[str(start):].to_frame("United States"))
        by_start[start] = (float(result.loc["ADF Statistic", "United States"]), float(result.loc["Critical Value 5%", "United States"]),
                           bool(result.loc["Reject Unit Root (5%)", "United States"]))
    by_start = pd.DataFrame(by_start, index=["stat", "critical", "reject"]).T
    log["start"] = {"rejecting starts": [int(s) for s in by_start.index[by_start["reject"].astype(bool)]],
                    "1870": r(by_start.loc[1870, "stat"], 2), "1951": r(by_start.loc[1951, "stat"], 2), "1981": r(by_start.loc[1981, "stat"], 2)}

    real = yields - inflation
    real_test = unit_root(real)
    real_rejects = real_test.loc["Reject Unit Root (5%)"].astype(bool)
    placebo = {}
    for c in COUNTRIES:
        y = yields[c].dropna()
        changes = y.diff().dropna().values
        paths = {}
        for s in range(200):
            walk = y.iloc[0] + np.concatenate([[0], np.cumsum(rng.choice(changes, len(changes)))])
            paths[s] = walk - inflation[c].loc[y.index].values
        placebo[c] = float(unit_root(pd.DataFrame(paths, index=y.index)).loc["Reject Unit Root (5%)"].astype(bool).mean())
    placebo = pd.Series(placebo)
    real_1951 = unit_root((yields - inflation).loc["1951":"2025"]).loc["Reject Unit Root (5%)"].astype(bool)
    log["real"] = {"rejects 1870": int(real_rejects.sum()), "rejects 1951": int(real_1951.sum()),
                   "placebo": placebo.round(3).to_dict(), "placebo median": r(placebo.median(), 3),
                   "placebo min": (placebo.idxmin(), r(placebo.min(), 3))}
    order = placebo.sort_values().index
    charts["irm-traps"] = {
        "type": "tabs",
        "title": "The unit root test by start year and on yields minus inflation",
        "subtitle": "US yield from each start year to 2025, and random walks minus inflation",
        "source": SOURCE,
        "note": [
            f"First tab: the Augmented Dickey-Fuller statistic of the US yield from the year on the axis to 2025, against its 5% critical value. "
            f"The test rejects a random walk only for starts from {min(log['start']['rejecting starts'])} to {max(log['start']['rejecting starts'])}: "
            "a sample that opens at the peak of 1981 and then falls.",
            f"Second tab: yields minus that year's inflation, from 1870 to 2025, pass the test in all {int(real_rejects.sum())} countries. To see what that is worth, "
            "I built 200 random walks per country from its own yearly yield changes, drawn at random, and subtracted the country's actual inflation. "
            f"The test found those to revert too, in {placebo.min():.0%} ({placebo.idxmin()}) to {placebo.max():.0%} of the runs, against 5% for a test that works as it should. "
            "The swings of inflation from year to year make almost any series look mean-reverting to the test.",
        ],
        "tabs": [
            {
                "label": "US yield, by start year",
                "type": "line",
                "x": [str(s) for s in by_start.index],
                "xname": "First year of the sample",
                "format": "ratio",
                "series": [
                    {"name": "Test statistic", "data": [r(v, 2) for v in by_start["stat"]]},
                    {"name": "5% critical value", "data": [r(v, 2) for v in by_start["critical"]]},
                ],
                "markers": [{"x": "1951", "label": "Fed-Treasury accord"}, {"x": "1981", "label": "1981 peak"}],
            },
            {
                "label": "Yields minus inflation",
                "type": "bar",
                "x": list(order),
                "format": "percent",
                "series": [{"name": "Random walks found to revert", "data": [r(placebo[c], 3) for c in order]}],
            },
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(log, indent=1, default=str))


if __name__ == "__main__":
    main()

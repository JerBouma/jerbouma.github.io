"""The charts of /articles/cointegration-pairs.

Writes assets/data/article-charts/cointegration-pairs.json and nothing else. The data are the World Bank's monthly
Brent and WTI prices (Pink Sheet), the members of the S&P 500 at the end of every year from 1989 to 2025 with their
weekly total-return prices (FinancialModelingPrep through the Finance Toolkit's Discovery and Toolkit classes), and
the industries of the Finance Database:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cointegration-pairs.py

Every test is the Engle-Granger test of the Finance Toolkit (Econometrics class) on the logarithm of the prices. A
pair passes when the test finds a link at the 5% level with the ticker that comes first in the alphabet as the
dependent one. The windows are back to back: a pair is tested in one window and again in the next, among the index
members at the end of the year before the first window that have a weekly price throughout both windows.
"""

import json
import os
from pathlib import Path

import financedatabase as fd
import numpy as np
import pandas as pd
from financetoolkit import Discovery, Econometrics, Economics, Toolkit

SLUG = "cointegration-pairs"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")
SOURCE_OIL = "World Bank, Commodity Price Data (The Pink Sheet), monthly averages; data to 31 December 2025"
SOURCE_STOCKS = "Weekly total-return prices via FinancialModelingPrep and Yahoo Finance; data to 31 December 2025"
SOURCE_PAIRS = (
    "S&P 500 members (S&P Dow Jones Indices), weekly total-return prices via FinancialModelingPrep and Yahoo Finance, "
    "industries from the Finance Database; data to 31 December 2025"
)
SECOND_CLASS = {"GOOG", "FOX", "NWS", "DISCK", "DISCB", "UA", "CMCSK", "VIA", "LBTYK", "ZG", "BF.A", "HEI.A", "LEN.B", "MOG.B", "BRK.A"}
WINDOWS = {2: "Two years", 3: "Three years", 5: "Five years"}


def r4(value):
    return None if value is None or pd.isna(value) else round(float(value), 4)


def engle_granger(prices):
    """Engle-Granger test of every pair in the frame, on log prices, with the first ticker in the alphabet as the dependent."""
    result = Econometrics(data=np.log(prices)).get_engle_granger_cointegration()
    result = result.reset_index()
    return result[result["Dependent"] < result["Independent"]].set_index(["Dependent", "Independent"])


def oil_chart(facts):
    economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
    oil = economics.get_commodity_prices(commodity=["Crude oil Brent", "Crude oil WTI"]).loc["1990-01":"2025-12"]
    periods = {"1990 to 2010": ("1990-01", "2010-12"), "2011 to 2015": ("2011-01", "2015-12"), "2016 to 2025": ("2016-01", "2025-12")}
    tests = {}
    for name, (start, end) in periods.items():
        test = engle_granger(oil.loc[start:end]).iloc[0]
        tests[name] = {"statistic": r4(test["Engle-Granger Statistic"]), "p": r4(test["P-Value"]), "link": bool(test["Cointegrated (5%)"])}
    gap = oil["Crude oil Brent"] - oil["Crude oil WTI"]
    facts["oil tests"] = tests
    facts["oil gap"] = {name: round(float(gap.loc[start:end].mean()), 2) for name, (start, end) in periods.items()}
    facts["oil gap within $3, 1990-2010"] = round(float((gap.loc["1990-01":"2010-12"].abs() < 3).mean()), 3)
    facts["oil gap max"] = [str(gap.idxmax()), round(float(gap.max()), 1)]
    facts["oil price range 1990-2010"] = [float(oil.loc["1990-01":"2010-12"].min().min()), float(oil.loc["1990-01":"2010-12"].max().max())]
    gregory_hansen = Econometrics(data=np.log(oil)).get_engle_granger_cointegration(method="gregory_hansen").iloc[0]
    facts["gregory-hansen"] = {"statistic": r4(gregory_hansen["Gregory-Hansen ADF Statistic"]), "break": str(gregory_hansen["Break Date"]),
                               "critical 5%": r4(gregory_hansen["Critical Value 5%"])}
    six = {}
    for start in range(1990, 2026, 6):
        test = engle_granger(oil.loc[f"{start}-01":f"{start + 5}-12"]).iloc[0]
        six[f"{start}-{str(start + 5)[2:]}"] = (r4(test["Engle-Granger Statistic"]), bool(test["Cointegrated (5%)"]), float(test["Critical Value 5%"]))
    facts["oil six-year windows"] = six
    critical = max(v[2] for v in six.values())
    x = [str(p) for p in oil.index]
    markers = [{"x": "2011-01", "label": "Cushing bottleneck"}]
    return {
        "type": "tabs",
        "title": "Brent and WTI crude oil",
        "subtitle": "Monthly average price in US dollars per barrel, and the Engle-Granger test per six years, 1990 to 2025",
        "tabs": [
            {"label": "Prices", "type": "line", "x": x, "format": "price", "markers": markers,
             "series": [{"name": "Brent", "data": [r4(v) for v in oil["Crude oil Brent"]]},
                        {"name": "WTI", "data": [r4(v) for v in oil["Crude oil WTI"]]}]},
            {"label": "Brent minus WTI", "type": "line", "x": x, "format": "price", "markers": markers,
             "series": [{"name": "Brent minus WTI", "data": [r4(v) for v in gap]}]},
            {"label": "Test per six years", "type": "bar", "cards": False, "x": list(six), "format": "number",
             "series": [{"name": "Engle-Granger statistic", "data": [v[0] for v in six.values()]}],
             "hlines": [{"label": "A link below this line", "value": round(critical, 2)}]},
        ],
        "source": SOURCE_OIL,
        "note": [
            "Monthly averages of daily prices as the World Bank publishes them, so a gap within a month is smoothed out. "
            "WTI is priced at Cushing, Oklahoma, Brent in the North Sea.",
            f"On the logarithm of the monthly prices the Engle-Granger test finds a link from 1990 to 2010 (statistic "
            f"{tests['1990 to 2010']['statistic']:.1f}, p-value below 0.001) and none from 2011 to 2015 (p-value "
            f"{tests['2011 to 2015']['p']:.2f}) or from 2016 to 2025 ({tests['2016 to 2025']['p']:.2f}). The Gregory-Hansen test, "
            f"which allows one shift in the gap, puts the shift in {pd.Period(facts['gregory-hansen']['break'][:7], 'M').strftime('%B %Y')}.",
            "Per six years the test runs on the 72 months of each window; a bar below the line (the 5% critical value) "
            "means it found a link in those years.",
        ],
    }


def ko_pep_chart(facts):
    toolkit = Toolkit(["KO", "PEP"], api_key=API_KEY, benchmark_ticker=None, start_date="1990-01-01", end_date="2025-12-31")
    prices = toolkit.get_historical_data(period="weekly")["Adj Close"].loc["1990":"2025"]
    prices.index = prices.index.to_timestamp()
    windows, statistics, links = [], [], []
    for start in range(1990, 2026, 3):
        window = prices.loc[str(start):str(start + 2)]
        test = engle_granger(window).iloc[0]
        windows.append(f"{start}-{str(start + 2)[2:]}")
        statistics.append(r4(test["Engle-Granger Statistic"]))
        links.append(bool(test["Cointegrated (5%)"]))
        critical = float(test["Critical Value 5%"])
    facts["KO PEP windows"] = dict(zip(windows, zip(statistics, links)))
    facts["KO PEP critical"] = round(critical, 2)
    rebased = prices / prices.iloc[0]
    monthly = rebased.resample("ME").last()
    return {
        "type": "tabs",
        "title": "Coca-Cola and PepsiCo",
        "subtitle": "Total-return price, 1 at the start of 1990, and the Engle-Granger test per three years, 1990 to 2025",
        "tabs": [
            {"label": "Prices", "type": "line", "log": True, "x": [d.strftime("%Y-%m") for d in monthly.index], "format": "number",
             "series": [{"name": "Coca-Cola", "data": [r4(v) for v in monthly["KO"]]},
                        {"name": "PepsiCo", "data": [r4(v) for v in monthly["PEP"]]}]},
            {"label": "Test per three years", "type": "bar", "cards": False, "x": windows, "format": "number",
             "series": [{"name": "Engle-Granger statistic", "data": statistics}],
             "hlines": [{"label": "A link below this line", "value": round(critical, 2)}]},
        ],
        "source": SOURCE_STOCKS,
        "note": [
            "Prices with dividends reinvested. The test runs on the logarithm of the weekly prices of each three years, "
            "with Coca-Cola as the dependent share; the line is the 5% critical value, so a bar below it means the test "
            "found a link in those three years.",
        ],
    }


def stale(prices):
    """Shares whose price did not change in more than 5% of the weeks: prices carried forward rather than traded."""
    return (prices.diff() == 0).mean() > 0.05


def persistence(prices, snapshots, industry, years, rng):
    """Pass or fail per pair in two back-to-back windows of the given length, in real and in shuffled industries."""
    rows = []
    for start in range(1990, 2026 - 2 * years + 1, years):
        first, second = (str(start), str(start + years - 1)), (str(start + years), str(start + 2 * years - 1))
        members = [t for t in sorted(snapshots[start - 1]) if t in prices.columns and t in industry.index and t not in SECOND_CLASS]
        both = prices.loc[first[0]:second[1], members]
        members = [t for t in members if both[t].notna().all()]
        members = [t for t in members if not stale(prices.loc[first[0]:first[1], t]) and not stale(prices.loc[second[0]:second[1], t])]
        groups = pd.Series(industry[members].values, index=members)
        # the same shares dealt into industries of the same sizes at random, as a control
        shuffled = pd.Series(rng.permutation(groups.values), index=members)
        for kind, labels in (("same", groups), ("shuffled", shuffled)):
            for _, names in labels.groupby(labels):
                names = sorted(names.index)
                if len(names) < 2:
                    continue
                tests = [engle_granger(prices.loc[a:b, names])["Cointegrated (5%)"] for a, b in (first, second)]
                before, after = np.log(prices.loc[first[0]:first[1], names]), np.log(prices.loc[second[0]:second[1], names])
                for pair in tests[0].index:
                    if kind == "shuffled" and groups[pair[0]] == groups[pair[1]]:
                        continue  # only pairs from different real industries
                    # the gap with the hedge ratio of the first window, carried into the second window unchanged
                    slope, intercept = np.polyfit(before[pair[1]], before[pair[0]], 1)
                    gap_before = before[pair[0]] - intercept - slope * before[pair[1]]
                    gap_after = after[pair[0]] - intercept - slope * after[pair[1]]
                    in_range = float(((gap_after - gap_before.mean()).abs() <= 2 * gap_before.std()).mean())
                    rows.append({"start": start, "kind": kind, "a": pair[0], "b": pair[1],
                                 "before": bool(tests[0][pair]), "after": bool(tests[1][pair]), "in range": in_range})
        same = [r for r in rows if r["start"] == start and r["kind"] == "same"]
        print(years, start, len(members), len(same), flush=True)
    return pd.DataFrame(rows)


def rates(table):
    passed, failed = table[table["before"]], table[~table["before"]]
    return {"pairs": len(table), "passed before": int(len(passed)), "pass rate": r4(table["before"].mean()),
            "again after a pass": r4(passed["after"].mean()), "after a fail": r4(failed["after"].mean()),
            "in range after a pass": r4(passed["in range"].mean()), "in range after a fail": r4(failed["in range"].mean())}


def simulated(rng, half_life=None, weeks=157, pairs=1000):
    """Pass rate of the test on simulated pairs of three years of weekly log prices: B a random walk and A = B plus a gap
    that halves in `half_life` weeks on average (a linked pair), or two independent random walks (half_life None)."""
    index = pd.date_range("2000-01-07", periods=weeks, freq="W-FRI")
    passed = 0
    for _ in range(pairs):
        b = np.cumsum(rng.normal(0, 0.035, weeks))
        if half_life is None:
            a = np.cumsum(rng.normal(0, 0.035, weeks))
        else:
            phi = 0.5 ** (1 / half_life)
            gap = np.zeros(weeks)
            gap[0] = rng.normal(0, 0.08)
            shocks = rng.normal(0, 0.08 * np.sqrt(1 - phi**2), weeks)
            for t in range(1, weeks):
                gap[t] = phi * gap[t - 1] + shocks[t]
            a = b + gap
        walks = pd.DataFrame(np.exp(np.column_stack([a, b])), index=index, columns=["A", "B"])
        passed += bool(engle_granger(walks)["Cointegrated (5%)"].iloc[0])
    return r4(passed / pairs)


def in_range_simulated(rng, half_life=None, weeks=157, pairs=3000):
    """Share of the weeks in which the gap of a made-up pair stays within its old range (average plus or minus two
    standard deviations) in the second three years, with the hedge ratio fitted on the first three years."""
    shares = []
    for _ in range(pairs):
        b = np.cumsum(rng.normal(0, 0.035, 2 * weeks))
        if half_life is None:
            a = np.cumsum(rng.normal(0, 0.035, 2 * weeks))
        else:
            phi = 0.5 ** (1 / half_life)
            gap = np.zeros(2 * weeks)
            gap[0] = rng.normal(0, 0.08)
            shocks = rng.normal(0, 0.08 * np.sqrt(1 - phi**2), 2 * weeks)
            for t in range(1, 2 * weeks):
                gap[t] = phi * gap[t - 1] + shocks[t]
            a = b + gap
        slope, intercept = np.polyfit(b[:weeks], a[:weeks], 1)
        before = a[:weeks] - intercept - slope * b[:weeks]
        after = a[weeks:] - intercept - slope * b[weeks:]
        shares.append(float((np.abs(after - before.mean()) <= 2 * before.std()).mean()))
    return r4(np.mean(shares))


def main():
    charts, facts = {}, {}
    charts["coi-oil"] = oil_chart(facts)
    charts["coi-kopep"] = ko_pep_chart(facts)

    cache = os.environ.get("COINTEGRATION_CACHE")  # optional folder with snaps.pkl and weekly.pkl of an earlier fetch
    if cache:
        snapshots = {year: set(names) for year, names in pd.read_pickle(Path(cache) / "snaps.pkl").items()}
        prices = pd.read_pickle(Path(cache) / "weekly.pkl")["Adj Close"]
    else:
        discovery = Discovery(api_key=API_KEY)
        snapshots = {year: set(discovery.get_index_constituents(index="S&P 500", date=f"{year}-12-31").index) for year in range(1989, 2026)}
        tickers = sorted(set().union(*snapshots.values()))
        toolkit = Toolkit(tickers, api_key=API_KEY, benchmark_ticker=None, start_date="1989-01-01", end_date="2025-12-31", rounding=None)
        prices = toolkit.get_historical_data(period="weekly")["Adj Close"]
    tickers = sorted(set().union(*snapshots.values()))
    prices.index = prices.index.to_timestamp()
    prices = prices.where(prices > 0)
    equities = fd.Equities().select()
    industry = equities[~equities.index.duplicated()]["industry"].reindex(tickers).dropna()

    # a fresh seed per window length, so that every shuffle can be reproduced on its own
    results = {years: persistence(prices, snapshots, industry, years, np.random.default_rng(0)) for years in WINDOWS}
    for years, table in results.items():
        facts[f"{years} years"] = {kind: rates(table[table["kind"] == kind]) for kind in ("same", "shuffled")}
    main_table = results[3]
    same = main_table[main_table["kind"] == "same"]
    facts["3 years per window"] = {
        int(start): rates(group) for start, group in same.groupby("start")
    }
    rng = np.random.default_rng(1)
    power = {"No link": simulated(rng, None, pairs=3000)}
    for label, weeks in (("A month", 4), ("A quarter", 13), ("Half a year", 26), ("A year", 52)):
        power[label] = simulated(rng, weeks)
    facts["power"] = power
    rng = np.random.default_rng(2)
    facts["in range simulated"] = {label: in_range_simulated(rng, weeks) for label, weeks in
                                   (("No link", None), ("A month", 4), ("A quarter", 13), ("Half a year", 26), ("A year", 52))}
    facts["3 years both windows"] = int((same["before"] & same["after"]).sum())
    gaps = same.groupby("start").apply(lambda g: g[g["before"]]["after"].mean() - g[~g["before"]]["after"].mean())
    facts["3 years gap per window"] = {int(k): r4(v) for k, v in gaps.items()}
    facts["3 years gap t-value across windows"] = round(float(gaps.mean() / gaps.std() * np.sqrt(len(gaps))), 2)

    three = facts["3 years"]
    labels = ["Passed in the three years before", "Failed in the three years before"]
    charts["coi-repeat"] = {
        "type": "tabs",
        "title": "Pairs of S&P 500 shares in the same industry, tested in back-to-back windows",
        "subtitle": "Share of pairs, by result of the cointegration test in the three years before, 1990 to 2025",
        "tabs": [
            {"label": "Passed in the next three years", "type": "bar", "x": labels, "format": "percent",
             "series": [{"name": "Passed in the next three years", "data": [three["same"]["again after a pass"], three["same"]["after a fail"]]}]},
            {"label": "Gap stayed in its old range", "type": "bar", "x": labels, "format": "percent",
             "series": [{"name": "Weeks the gap stayed in its old range", "data": [three["same"]["in range after a pass"], three["same"]["in range after a fail"]]}]},
        ],
        "source": SOURCE_PAIRS,
        "note": [
            f"{three['same']['pairs']:,} pairs of shares in the same industry, each tested in one three-year window and again in the next "
            "(1990-92 and 1993-95, up to 2020-22 and 2023-25), among the index members at the end of the year before that had a weekly "
            "price throughout both windows. A pair passes when the Engle-Granger test on the logarithm of weekly total-return prices finds "
            "a link at the 5% level, with the ticker first in the alphabet as the dependent share.",
            f"The difference between the two bars of the first tab, taken per window, has a t-value of "
            f"{facts['3 years gap t-value across windows']:.1f} across the 11 windows. The old range of the gap is its average plus or minus "
            "two standard deviations in the first window, with the hedge ratio of the first window kept unchanged in the second.",
            f"In made-up prices with the same rule, the gap of a pair that really is linked, with a gap that halves in about a quarter, stays in "
            f"its old range in {facts['in range simulated']['A quarter']:.0%} of the weeks, and that of two prices without a link in "
            f"{facts['in range simulated']['No link']:.0%}.",
            f"As a control, the same shares dealt into industries of the same sizes at random give {three['shuffled']['pairs']:,} pairs of "
            f"shares from different industries; {three['shuffled']['pass rate']:.1%} of them passed in the first window, against "
            f"{three['same']['pass rate']:.1%} of the pairs in the same industry.",
        ],
    }
    charts["coi-power"] = {
        "type": "bar",
        "title": "Simulated pairs that pass the cointegration test",
        "subtitle": "Share of pairs that pass on three years of weekly prices, by how fast the gap between the two prices closes",
        "x": list(power),
        "series": [{"name": "Passed the test", "data": list(power.values())}],
        "format": "percent",
        "source": "Simulated prices; the same Engle-Granger test at the 5% level",
        "note": [
            "Each pair is 157 weeks of made-up log prices: one a random walk with a weekly volatility of 3.5%, the other the same walk plus a "
            "gap that halves on average in the time on the axis, with a typical size of 8%. No link means two independent random walks. "
            "3,000 pairs without a link and 1,000 for each half-life.",
        ],
    }
    window_values = {years: facts[f"{years} years"]["same"] for years in WINDOWS}
    charts["coi-window"] = {
        "type": "bar",
        "title": "Pairs of S&P 500 shares in the same industry that passed the cointegration test again",
        "subtitle": "Share of pairs that passed in the next window, by result in the window before and window length, 1990 to 2025",
        "x": list(WINDOWS.values()),
        "series": [{"name": "Passed before", "data": [window_values[y]["again after a pass"] for y in WINDOWS]},
                   {"name": "Failed before", "data": [window_values[y]["after a fail"] for y in WINDOWS]}],
        "format": "percent",
        "source": SOURCE_PAIRS,
        "note": [
            "Back-to-back windows from 1990: two years (1990-91 and 1992-93, up to 2022-23 and 2024-25), three years and "
            "five years (1990-94 and 1995-99, up to 2015-19 and 2020-24). Same test and rule as in the chart on three years.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

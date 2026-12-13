"""The charts of /articles/okuns-law-growth-unemployment.

Writes assets/data/article-charts/okuns-law-growth-unemployment.json and nothing else, and prints
the numbers the text uses. Needs FRED_API_KEY in the environment for the payrolls.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/okuns-law-growth-unemployment.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "okuns-law-growth-unemployment"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US = "United States"
COUNTRIES = ["United States", "Canada", "United Kingdom", "Germany", "France", "Italy", "Spain", "Netherlands", "Belgium", "Sweden", "Norway", "Denmark", "Finland", "Switzerland", "Austria", "Ireland", "Portugal", "Japan", "Australia", "New Zealand"]
END = "data to 31 December 2025"
PANDEMIC = [2020, 2021]


def values(series, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def by_year(frame):
    frame = frame.astype(float)
    frame.index = [int(str(i)[:4]) for i in frame.index]
    return frame


def fit(y, x, lags=2):
    """Slope, constant, Newey-West error of the slope, R squared and number of years."""
    d = pd.concat([y, x], axis=1).dropna().to_numpy()
    xs = np.column_stack([np.ones(len(d)), d[:, 1]])
    coef = np.linalg.lstsq(xs, d[:, 0], rcond=None)[0]
    rest = d[:, 0] - xs @ coef
    scores = xs * rest[:, None]
    middle = scores.T @ scores
    for lag in range(1, lags + 1):
        g = scores[lag:].T @ scores[:-lag]
        middle += (1 - lag / (lags + 1)) * (g + g.T)
    inverse = np.linalg.inv(xs.T @ xs)
    return {"slope": coef[1], "constant": coef[0], "steady": -coef[0] / coef[1], "error": float(np.sqrt((inverse @ middle @ inverse)[1, 1])), "r2": 1 - rest.var() / d[:, 0].var(), "n": len(d)}


def points(x, y, named):
    out = []
    for year in x.index:
        point = {"name": str(year), "x": round(x[year], 4), "y": round(y[year], 4)}
        if year in named:
            if named[year]:
                point["pos"] = named[year]
        else:
            point["label"] = False
        out.append(point)
    return out


def charts():
    out, facts = {}, {}

    # the United States, per year
    long = Economics(start_date="1959-01-01", end_date="2025-12-31", fred_api_key=os.environ["FRED_API_KEY"], rounding=8)
    payrolls = long.get_nonfarm_payrolls()[US].astype(float)
    us = pd.DataFrame({
        "growth": by_year(long.get_gross_domestic_product(US, inflation_adjusted=True, growth=True))[US],
        "change": by_year(long.get_unemployment_rate(US, period="yearly"))[US].diff(),
        "rate": by_year(long.get_unemployment_rate(US, period="yearly"))[US],
        "jobs": payrolls.groupby(payrolls.index.year).mean().pct_change(),
    })
    us["per job"] = us["growth"] - us["jobs"]
    okun = lambda growth: 4 * 0.0030 - 0.30 * growth  # his quarterly equation over four quarters
    us["okun"] = okun(us["growth"])
    us = us.loc[1960:]
    data = us.loc[1961:]

    for name, part in {"1961-1983": data.loc[1961:1983], "1984-2025": data.loc[1984:], "1984-2025 without 2020-2021": data.loc[1984:].drop(PANDEMIC), "1961-2025": data, "1961-2025 without 2020-2021": data.drop(PANDEMIC), "2006-2025 without 2020-2021": data.loc[2006:].drop(PANDEMIC)}.items():
        facts[f"US {name}"] = {**fit(part["change"], part["growth"]), "output per point of unemployment": fit(part["growth"], part["change"])["slope"], "miss of Okun": (part["change"] - part["okun"]).abs().mean(), "bias of Okun": (part["change"] - part["okun"]).mean()}
    nine = data.loc[2011:2019]
    facts["2011-2019"] = {"growth": nine["growth"].mean(), "okun in total": nine["okun"].sum(), "change in total": nine["change"].sum(), "rate 2010": us["rate"][2010], "rate 2019": us["rate"][2019], "lowest okun": nine["okun"].min()}
    for year in (1975, 1982, 2009, 2020, 2021, 2022, 2025):
        facts[f"US {year}"] = us.loc[year].to_dict()

    # 1. Okun's own line through the years after his paper
    old, new = data.loc[1961:1983], data.loc[1984:].drop(PANDEMIC)
    rng = np.random.default_rng(1)
    draw = lambda part, rows: fit(part["change"].iloc[rows].reset_index(drop=True), part["growth"].iloc[rows].reset_index(drop=True))["steady"]
    gap = np.percentile([draw(old, rng.integers(0, len(old), len(old))) - draw(new, rng.integers(0, len(new), len(new))) for _ in range(4000)], [2.5, 97.5])
    facts["gap in steady growth"] = {"low": gap[0], "high": gap[1]}
    facts["US 2006-2025 without 2009 and 2020-2021"] = fit(data["change"].loc[2006:].drop([2009, *PANDEMIC]), data["growth"])
    facts["per job 2011-2019"] = nine[["jobs", "per job"]].mean().to_dict()

    tabs = []
    for a, b, named in ((1961, 1983, {1961: None, 1966: None, 1971: None, 1974: None, 1975: None, 1982: None, 1980: None, 1983: None}), (1984, 2025, {1984: None, 2009: None, 2014: None, 2020: None, 2021: None, 2022: None, 1999: None, 2008: None, 2025: "top"})):
        part = data.loc[a:b]
        ends = [part["growth"].min(), part["growth"].max()]
        tabs.append({"type": "scatter", "label": f"{a} to {b}", "title": f"Growth and the change in unemployment, {a} to {b}", "xname": "Growth of real GDP", "yname": "Change in unemployment", "xformat": "percent", "yformat": "percent", "points": points(part["growth"], part["change"], named), "curve": [[round(v, 4), round(okun(v), 4)] for v in ends]})
    early, late, calm = facts["US 1961-1983"], facts["US 1984-2025"], facts["US 1984-2025 without 2020-2021"]
    out["okl-us"] = {
        "type": "tabs", "title": "Growth and the change in unemployment in the United States", "subtitle": "Per year, with the line of Okun's equation of 1962; changes in unemployment in percentage points",
        "source": f"Global Macro Database; line from Okun (1962), {END}",
        "note": ["The line is the equation Okun printed for a quarter, change in unemployment = 0.30 - 0.30 times growth, added up over four quarters: 1.2 - 0.30 times growth in a year. He fitted it to 1947 to 1960, so no year in the chart was used for it.",
                 f"The best straight line through the years themselves is {early['constant'] * 100:.1f} - {-early['slope']:.2f} times growth from 1961 to 1983 (standard error of the slope {early['error']:.2f}) and {late['constant'] * 100:.1f} - {-late['slope']:.2f} times growth from 1984 to 2025 ({late['error']:.2f}), or {-calm['slope']:.2f} ({calm['error']:.2f}) without 2020 and 2021. The errors allow for years that resemble each other (Newey-West, two lags)."],
        "tabs": tabs,
    }

    # 2. the growth that keeps unemployment where it is
    rule = Economics(start_date="1961-01-01", end_date="2025-12-31", rounding=8).get_okuns_law(US, period="yearly", window=20)
    rule = by_year(rule[US]).dropna()
    parts = us[["growth", "jobs", "per job"]].loc[1961:].rolling(20).mean().dropna()
    facts["steady growth"] = rule["Potential Growth"].loc[[1980, 1990, 2000, 2010, 2019, 2025]].to_dict()
    facts["rolling slope"] = rule["Okun Coefficient"].loc[[1980, 1990, 2000, 2010, 2019, 2020, 2025]].to_dict()
    facts["rolling parts"] = parts.loc[[1980, 2000, 2019, 2025]].to_dict()
    x = [str(y) for y in rule.index]
    recent = facts["US 2006-2025 without 2020-2021"]
    out["okl-steady"] = {
        "type": "tabs", "title": "Growth that keeps US unemployment unchanged", "subtitle": "United States, over the twenty years up to each year",
        "source": f"Global Macro Database; Bureau of Labor Statistics via FRED for the number of jobs, {END}",
        "note": ["A straight line of the change in unemployment on growth is fitted to every window of twenty years. The first tab is the growth at which that line gives no change. The third tab is the slope of the line.",
                 f"2020 and 2021 are in every window from 2020 and make the slope steeper. Without them the twenty years to 2025 give a growth rate of {recent['steady'] * 100:.1f}% and a slope of {recent['slope']:.2f}. The growth rate from 1961 to 1983 ({early['steady'] * 100:.1f}%) and that from 1984 to 2025 without 2020 and 2021 ({calm['steady'] * 100:.1f}%) differ by more than chance: in 4,000 random redraws of the years the gap lies between {gap[0] * 100:.1f} and {gap[1] * 100:.1f} points in 95% of the cases. The two slopes don't differ clearly.",
                 "Output per job is the growth of GDP minus the growth of the number of jobs outside farming."],
        "tabs": [
            {"type": "line", "label": "Growth needed", "title": "Growth at which unemployment stays the same", "x": x, "format": "percent", "series": [{"name": "Growth needed", "data": values(rule["Potential Growth"])}]},
            {"type": "line", "label": "Jobs and output per job", "title": "Average yearly growth of jobs and of output per job", "x": [str(y) for y in parts.index], "format": "percent", "series": [{"name": "Jobs", "data": values(parts["jobs"])}, {"name": "Output per job", "data": values(parts["per job"])}]},
            {"type": "line", "label": "Slope", "title": "Points of unemployment per point of growth", "x": x, "format": "ratio", "series": [{"name": "Slope", "data": values(rule["Okun Coefficient"], 3)}]},
        ],
    }

    # 3. the rule as a forecast: Okun's equation against one refitted every year on the twenty years before
    before = rule.shift(1)
    table = pd.DataFrame({"Actual": data["change"], "Okun": data["okun"], "Updated": before["Intercept"] + before["Okun Coefficient"] * data["growth"]}).loc[1981:]
    for a, b in ((1981, 2025), (1981, 2007), (2011, 2019)):
        part = table.loc[a:b]
        facts[f"miss {a}-{b}"] = {"Okun": (part["Actual"] - part["Okun"]).abs().mean(), "Updated": (part["Actual"] - part["Updated"]).abs().mean(), "no change": part["Actual"].abs().mean()}
    facts["table"] = (table.loc[2008:2025] * 100).round(2).T.to_dict()
    miss = facts["miss 1981-2025"]
    out["okl-forecast"] = {
        "type": "line", "title": "Change in US unemployment and two versions of the rule", "subtitle": "United States, per year, percentage points, 1981 to 2025", "source": f"Global Macro Database; Okun (1962), {END}",
        "note": ["Both versions are given the growth that actually happened, so this tests the rule and not a growth forecast. The updated version is refitted every year on the twenty years before it.",
                 f"The average miss from 1981 to 2025 is {miss['Okun'] * 100:.2f} points for Okun's equation and {miss['Updated'] * 100:.2f} for the updated one. Assuming no change at all misses by {miss['no change'] * 100:.2f}."],
        "x": [str(y) for y in table.index], "format": "percent",
        "series": [{"name": "Actual", "data": values(table["Actual"])}, {"name": "Okun in 1962", "data": values(table["Okun"])}, {"name": "Updated", "data": values(table["Updated"])}],
    }

    # 4. twenty countries
    world = Economics(start_date="1979-01-01", end_date="2025-12-31", rounding=8)
    change = by_year(world.get_unemployment_rate(COUNTRIES, period="yearly")[COUNTRIES]).diff()
    growth = by_year(world.get_gross_domestic_product(COUNTRIES, inflation_adjusted=True, growth=True)[COUNTRIES])
    before20 = pd.DataFrame({c: fit(change[c].loc[1980:2019], growth[c].loc[1980:2019]) for c in COUNTRIES}).T.sort_values("slope")
    with20 = pd.DataFrame({c: fit(change[c].loc[1980:2025], growth[c].loc[1980:2025]) for c in COUNTRIES}).T.sort_values("slope")
    law = Economics(start_date="1980-01-01", end_date="2019-12-31", rounding=8).get_okuns_law(COUNTRIES, period="yearly")["Okun Coefficient"].astype(float)
    assert (law.loc[COUNTRIES] - before20["slope"].loc[COUNTRIES]).abs().max() < 1e-6
    facts["countries to 2019"] = before20.round(3).to_dict("index")
    facts["countries to 2025"] = with20["slope"].round(3).to_dict()
    facts["median"] = {"to 2019": before20["slope"].median(), "to 2025": with20["slope"].median(), "r2": before20["r2"].median()}
    bar = lambda table, label: {"type": "hbar", "label": label, "title": f"Fall in unemployment per point of growth, {label}", "x": list(table.index), "format": "ratio", "series": [{"name": "Points of unemployment", "data": values(-table["slope"])}]}
    weakest = before20["slope"].div(before20["error"]).idxmax()
    facts["weakest"] = {weakest: before20.loc[weakest].to_dict()}
    out["okl-countries"] = {
        "type": "tabs", "title": "Fall in unemployment for a point of extra growth", "subtitle": "Twenty countries, percentage points of unemployment, yearly data from 1980", "source": f"Global Macro Database, {END}",
        "note": [f"The slope of the change in unemployment on growth, with the sign turned around. In {weakest} the slope to 2019 is the least certain, {-before20.loc[weakest, 'slope']:.2f} with a standard error of {before20.loc[weakest, 'error']:.2f}, which could simply be chance. The other 19 are at least twice their standard error (Newey-West, two lags).",
                 "Ball, Leigh and Loungani compare the two in levels, unemployment and output against their trends, which gives 0.85 for Spain, 0.15 for Japan and 0.14 for Austria from 1980 to 2011."],
        "tabs": [bar(before20, "1980 to 2019"), bar(with20, "1980 to 2025")],
    }

    # 5. what those lines say about 2020
    said = before20["constant"] + before20["slope"] * growth.loc[2020]
    year = pd.DataFrame({"Rule": said, "Actual": change.loc[2020], "Growth": growth.loc[2020]}).loc[["United States", "Canada", "Spain", "United Kingdom", "Portugal", "France", "Italy", "Germany"]]
    facts["2020"] = (pd.DataFrame({"Rule": said, "Actual": change.loc[2020], "Growth": growth.loc[2020]}) * 100).round(2).to_dict("index")
    facts["below the rule in 2020"] = int((change.loc[2020] - said < 0).sum())
    facts["Ireland"] = growth["Ireland"].loc[[2015]].to_dict()
    out["okl-2020"] = {
        "type": "bar", "title": "Change in unemployment in 2020 and what the rule gives", "subtitle": "Percentage points against 2019, rule fitted per country to 1980 to 2019", "source": "Global Macro Database, data to 31 December 2020",
        "note": ["The rule is each country's own line from 1980 to 2019, given the growth of 2020. Real GDP changed by " + ", ".join(f"{year.loc[c, 'Growth'] * 100:.1f}% in {'the ' if c.startswith('United') else ''}{c}" for c in year.index) + "."],
        "x": list(year.index), "format": "percent", "series": [{"name": "Rule", "data": values(year["Rule"])}, {"name": "Actual", "data": values(year["Actual"])}],
    }
    return out, facts


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(numbers, indent=1, default=lambda v: round(float(v), 5)))

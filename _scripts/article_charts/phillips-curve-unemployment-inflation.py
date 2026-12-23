"""The charts of /articles/phillips-curve-unemployment-inflation.

Writes assets/data/article-charts/phillips-curve-unemployment-inflation.json and nothing else, and
prints the numbers the text uses. Needs FRED_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/phillips-curve-unemployment-inflation.py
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

SLUG = "phillips-curve-unemployment-inflation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US = "United States"
COUNTRIES = ["United States", "Canada", "United Kingdom", "Germany", "France", "Italy", "Spain", "Netherlands", "Belgium", "Sweden", "Norway", "Denmark", "Finland", "Switzerland", "Austria", "Ireland", "Portugal", "Japan", "Australia", "New Zealand"]
END = "data to 31 December 2025"


def values(series, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def yearly(frame):
    series = frame[US].astype(float)
    return series.groupby(series.index.year).mean()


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
    return {"slope": coef[1], "constant": coef[0], "error": float(np.sqrt((inverse @ middle @ inverse)[1, 1])), "r2": 1 - rest.var() / d[:, 0].var(), "n": len(d)}


def points(x, y, named):
    d = pd.concat([x, y], axis=1).dropna()
    out = []
    for year, (a, b) in d.iterrows():
        point = {"name": str(year), "x": round(a, 4), "y": round(b, 4)}
        if year in named:
            if named[year]:
                point["pos"] = named[year]
        else:
            point["label"] = False
        out.append(point)
    return out


def line(f, x):
    low, high = x.min(), x.max()
    return [[round(v, 4), round(f["constant"] + f["slope"] * v, 4)] for v in (low, high)]


def names(*years, **other):
    return {**{y: None for y in years}, **{int(k[1:]): v for k, v in other.items()}}


def charts():
    out, facts = {}, {}
    key = os.environ["FRED_API_KEY"]

    # 1. Phillips's own curve on British data
    uk = Economics(start_date="1855-01-01", end_date="2016-12-31").get_millennium_of_macroeconomic_data(series=["Unemployment rate", "Earnings per head"], rounding=8).astype(float)
    uk.index = uk.index.year
    british = pd.DataFrame({"unemployment": uk["Unemployment rate"], "wages": uk["Earnings per head"].pct_change(fill_method=None)})
    phillips = lambda u: (-0.900 + 9.638 * (u * 100) ** -1.394) / 100
    british["miss"] = british["wages"] - phillips(british["unemployment"])
    for a, b in ((1861, 1913), (1914, 1957), (1958, 1969), (1970, 1982), (1958, 1982), (1993, 2016)):
        part = british.loc[a:b]
        facts[f"UK {a}-{b}"] = {"average distance": part["miss"].abs().mean(), "average miss": part["miss"].mean(), "correlation": part["wages"].corr(part["unemployment"]), "wages": part["wages"].mean(), "unemployment": part["unemployment"].mean()}
    facts["UK 1975"] = british.loc[1975].to_dict()
    old, new = british.loc[1861:1913], british.loc[1958:1982]
    curve = lambda a, b: [[round(u, 4), round(phillips(u), 4)] for u in np.linspace(a, b, 40)]
    out["phc-uk"] = {
        "type": "tabs", "title": "Wage growth and unemployment in Britain", "subtitle": "Change in earnings per head against the unemployment rate, per year, with Phillips's curve of 1958",
        "source": "Bank of England, A millennium of macroeconomic data (v3.1); curve from Phillips (1958)",
        "note": ["The line is the equation Phillips printed: wage growth in percent = -0.900 + 9.638 times unemployment in percent to the power -1.394. He fitted it to the averages of six groups of years from 1861 to 1913, with an index of wage rates. The dots use the Bank of England's earnings per head, so they differ from his own figures.",
                 f"On average the dots are {facts['UK 1861-1913']['average distance'] * 100:.1f} points from the line in the first tab, and {facts['UK 1958-1969']['average miss'] * 100:.1f} points above it from 1958 to 1969 and {facts['UK 1970-1982']['average miss'] * 100:.1f} points from 1970 to 1982."],
        "tabs": [
            {"type": "scatter", "label": "1861 to 1913", "title": "The years Phillips fitted", "xname": "Unemployment rate", "yname": "Wage growth", "xformat": "percent", "yformat": "percent", "points": points(old["unemployment"], old["wages"], names(1872, 1879, 1886, 1900)), "curve": curve(old["unemployment"].min(), old["unemployment"].max())},
            {"type": "scatter", "label": "1958 to 1982", "title": "The years after he published", "xname": "Unemployment rate", "yname": "Wage growth", "xformat": "percent", "yformat": "percent", "points": points(new["unemployment"], new["wages"], names(1958, 1965, 1970, 1975, 1977, 1980, 1982)), "curve": curve(new["unemployment"].min(), new["unemployment"].max())},
        ],
    }

    # 2. the United States per decade
    economics = Economics(start_date="1955-01-01", end_date="2025-12-31", fred_api_key=key)
    data = pd.DataFrame({
        "unemployment": yearly(economics.get_unemployment_rate(US, period="monthly", rounding=8)),
        "gap": yearly(economics.get_unemployment_rate(US, period="monthly", gap=True, rounding=8)),
        "cpi": yearly(economics.get_inflation_rate(US, rounding=8)),
        "core": yearly(economics.get_inflation_rate(US, measure="core_pce", rounding=8)),
        "tightness": yearly(economics.get_labour_market_tightness(US, period="monthly", rounding=8)),
    })
    data["change"] = data["core"].diff()
    for year in (1963, 1966, 1969, 1971, 1974, 1979, 1982, 1983, 2002, 2009, 2010, 2014, 2019, 2020, 2021, 2022, 2023, 2024, 2025):
        facts[f"US {year}"] = data.loc[year].to_dict()
    facts["tightness peak"] = data["tightness"].to_dict()
    source = f"Bureau of Labor Statistics via the OECD and the Bank for International Settlements, {END}"
    tabs = []
    for a, b, named in ((1960, 1969, names(1960, 1961, 1964, 1966, 1968, 1969, _1963="right")), (1970, 1982, {**{y: None for y in range(1970, 1983)}, 1973: "top", 1974: "left"}), (1983, 2025, names(1983, 1990, 2002, 2009, 2010, 2015, 2019, 2020, 2021, 2022, 2025))):
        part = data.loc[a:b]
        f = fit(part["cpi"], part["unemployment"])
        facts[f"US level {a}-{b}"] = f
        tab = {"type": "scatter", "label": f"{a} to {b}", "title": f"Average per year, {a} to {b}", "xname": "Unemployment rate", "yname": "Inflation", "xformat": "percent", "yformat": "percent", "points": points(part["unemployment"], part["cpi"], named)}
        tab["curve"] = line(f, part["unemployment"])
        tabs.append(tab)
    f60, f70, f83 = (facts[f"US level {p}"] for p in ("1960-1969", "1970-1982", "1983-2025"))
    out["phc-us"] = {
        "type": "tabs", "title": "Inflation and unemployment in the United States", "subtitle": "Consumer price inflation against the unemployment rate, averages per year", "source": source,
        "note": ["The line is the best straight line through the years of each tab. " + f"A point more unemployment went together with {f60['slope']:.2f} points of inflation from 1960 to 1969 (standard error {f60['error']:.2f}), {f70['slope']:+.2f} from 1970 to 1982 ({f70['error']:.2f}) and {f83['slope']:+.2f} from 1983 to 2025 ({f83['error']:.2f}). The errors allow for years that resemble each other (Newey-West, two lags). Only the first differs clearly from zero.",
                 "The last month is December 2025. October 2025 has no unemployment rate, because the survey was not held during the government shutdown."],
        "tabs": tabs,
    }

    # 3. the change in inflation against the unemployment gap
    tabs = []
    for a, b, named in ((1961, 1983, names(1961, 1966, 1968, 1974, 1975, 1976, 1980, 1981, 1982, 1983)), (1984, 2019, names(1984, 1992, 2000, 2009, 2010, 2011, 2012, 2019))):
        part = data.loc[a:b]
        f = fit(part["change"], part["gap"])
        facts[f"US change {a}-{b}"] = f
        tabs.append({"type": "scatter", "label": f"{a} to {b}", "title": f"Change in core inflation, {a} to {b}", "xname": "Unemployment above its natural rate", "yname": "Change in core inflation", "xformat": "percent", "yformat": "percent", "points": points(part["gap"], part["change"], named), "curve": line(f, part["gap"])})
    part = data.loc[1961:1983].drop([1974, 1975])
    facts["US change without 1974-1975"] = fit(part["change"], part["gap"])
    facts["US change 1961-1983 unemployment itself"] = fit(data["change"].loc[1961:1983], data["unemployment"].loc[1961:1983])
    facts["US change 1984-2025"] = fit(data["change"].loc[1984:2025], data["gap"].loc[1984:2025])
    rolling = pd.Series({y: fit(data["change"].loc[y - 19:y], data["gap"].loc[y - 19:y])["slope"] for y in range(1980, 2026)})
    facts["rolling"] = rolling.to_dict()
    tabs.append({"type": "line", "label": "Over twenty years", "title": "Change in core inflation per point of unemployment above its natural rate, in points", "x": [str(y) for y in rolling.index], "format": "ratio", "series": [{"name": "Slope", "data": values(rolling, 3), "area": True}]})
    a, b = facts["US change 1961-1983"], facts["US change 1984-2019"]
    out["phc-change"] = {
        "type": "tabs", "title": "Change in core inflation and the unemployment gap", "subtitle": "United States, averages per year, core inflation against the year before",
        "source": f"Bureau of Economic Analysis; Bureau of Labor Statistics and Congressional Budget Office via FRED, {END}",
        "note": ["Core inflation is the twelve-month change of the price index of personal consumption expenditures without food and energy. The natural rate of unemployment is the estimate of the Congressional Budget Office.",
                 f"The slope of the line is {a['slope']:.2f} for 1961 to 1983 (standard error {a['error']:.2f}, R² {a['r2']:.2f}) and {b['slope']:.2f} for 1984 to 2019 ({b['error']:.2f}, R² {b['r2']:.2f}), with Newey-West errors (two lags). The second can't be told apart from zero.",
                 "Each year in the third tab is the slope over the twenty years that end in it."],
        "tabs": tabs,
    }
    # what the old slope would have done to inflation after 2008
    slump = data.loc[2009:2014]
    facts["slump"] = {"sum of gaps": slump["gap"].sum(), "old slope says": a["slope"] * slump["gap"].sum(), "actual": data.loc[2014, "core"] - data.loc[2008, "core"], "mean gap": slump["gap"].mean()}

    # 4. expected inflation
    expected = Economics(start_date="1982-01-01", end_date="2025-12-31", fred_api_key=key).get_model_inflation_expectations([10], rounding=8)
    expected = expected.iloc[:, 0].astype(float)
    expected = expected.groupby(expected.index.year).mean()
    facts["expected"] = expected.to_dict()
    both = data.loc[1982:2025]
    out["phc-expected"] = {
        "type": "line", "title": "Core inflation and the inflation expected over ten years", "directLabels": False, "subtitle": "United States, averages per year, 1982 to 2025", "x": [str(y) for y in both.index], "format": "percent",
        "series": [{"name": "Core inflation", "data": values(both["core"])}, {"name": "Expected over ten years", "data": values(expected.reindex(both.index))}],
        "source": f"Bureau of Economic Analysis; Federal Reserve Bank of Cleveland via FRED, {END}",
        "note": ["Expected inflation is the average yearly rise in consumer prices over the next ten years according to a model of the Federal Reserve Bank of Cleveland, which uses Treasury yields, inflation data, inflation swaps and surveys.",
                 "Core inflation is the price index of personal consumption expenditures without food and energy, which usually rises a little more slowly than the consumer prices in the expectation."],
    }

    # 5. vacancies
    recent = data.loc[2001:2025]
    facts["tight fit"] = {"2001-2025": fit(recent["core"], recent["tightness"]), "2001-2019": fit(data["core"].loc[2001:2019], data["tightness"].loc[2001:2019])}
    common = "Bureau of Economic Analysis; Bureau of Labor Statistics"
    out["phc-tight"] = {
        "type": "tabs", "title": "Core inflation and the labour market since 2001", "subtitle": "United States, averages per year, 2001 to 2025", "source": f"{common}, {END}",
        "note": ["Vacancies per unemployed person is calculated from the job openings rate and the unemployment rate. The number is a few percent lower than the count of openings divided by the count of unemployed people, because the two surveys cover slightly different groups.",
                 "Core inflation is the price index of personal consumption expenditures without food and energy."],
        "tabs": [
            {"type": "scatter", "label": "Vacancies", "title": "Core inflation against vacancies per unemployed person", "xname": "Vacancies per unemployed person", "yname": "Core inflation", "xformat": "ratio", "yformat": "percent", "points": points(recent["tightness"], recent["core"], names(2001, 2009, 2019, 2021, 2022, 2023, 2024, 2025, _2020="bottom"))},
            {"type": "scatter", "label": "Unemployment", "title": "Core inflation against the unemployment rate", "xname": "Unemployment rate", "yname": "Core inflation", "xformat": "percent", "yformat": "percent", "points": points(recent["unemployment"], recent["core"], names(2001, 2009, 2015, 2019, 2020, 2021, 2022, 2023, 2024, 2025))},
        ],
    }

    # 6. twenty countries
    wide = Economics(start_date="1959-01-01", end_date="2025-12-31")
    u = wide.get_unemployment_rate(COUNTRIES, period="yearly", rounding=8)[COUNTRIES].astype(float)
    p = wide.get_inflation_rate(COUNTRIES, period="yearly", rounding=8)[COUNTRIES].astype(float)
    u.index, p.index = u.index.year, p.index.year
    tabs = []
    for a, b in ((1960, 1969), (1970, 1982), (1990, 2019)):
        c = pd.Series({k: u[k].loc[a:b].corr(p[k].loc[a:b]) for k in COUNTRIES}).sort_values()
        facts[f"countries {a}-{b}"] = {"below zero": int((c < 0).sum()), "median": c.median(), "all": c.round(2).to_dict()}
        tabs.append({"type": "bar", "label": f"{a} to {b}", "title": f"Correlation per country, {a} to {b}", "x": list(c.index), "format": "ratio", "cards": False, "series": [{"name": "Correlation", "data": values(c, 3)}]})
    for a, b in ((1961, 1983), (1984, 2019), (2020, 2025)):
        c = pd.Series({k: u[k].loc[a:b].corr((p[k].diff() if b < 2020 else p[k]).loc[a:b]) for k in COUNTRIES})
        facts[f"countries check {a}-{b}"] = {"below zero": int((c < 0).sum()), "median": c.median()}
    change = facts["countries check 1961-1983"]
    out["phc-countries"] = {
        "type": "tabs", "title": "Unemployment and inflation in twenty countries", "subtitle": "Yearly unemployment rate and consumer price inflation; below zero means the two move in opposite directions",
        "source": "Global Macro Database",
        "note": ["A correlation of -1 means that the two always move in opposite directions, 0 that they have nothing to do with each other and 1 that they always move together. Between about -0.6 and 0.6 a correlation over ten years can simply be chance, and between about -0.4 and 0.4 one over thirty years.",
                 f"With the change in inflation instead of its level, {'all twenty' if change['below zero'] == 20 else str(change['below zero']) + ' of the twenty'} are below zero from 1961 to 1983."],
        "tabs": tabs,
    }
    return out, facts


if __name__ == "__main__":
    specs, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": specs}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(numbers, indent=None, default=lambda v: float(v)).replace("}, ", "},\n"))

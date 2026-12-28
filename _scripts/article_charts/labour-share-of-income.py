"""The charts of /articles/labour-share-of-income.

Writes assets/data/article-charts/labour-share-of-income.json and nothing else.

The US shares of gross domestic income come from the Bureau of Economic Analysis (NIPA table 1.11, yearly from
1929, via FRED): compensation of employees (A4002E1A156NBEA), wages and salaries (A4102E1A156NBEA), supplements
(A038RE1A156NBEA), taxes on production and imports (W056RE1A156NBEA), subsidies (A107RE1A156NBEA), proprietors'
income (A041RE1A156NBEA), rental income of persons (A048RE1A156NBEA), domestic corporate profits
(A445RE1A156NBEA), net interest (W272RE1A156NBEA), business transfer payments (B029RE1A156NBEA), the current
surplus of government enterprises (A108RE1A156NBEA) and consumption of fixed capital (A262RE1A156NBEA). The
Finance Toolkit doesn't have this table yet; it is asked for in toolkit-gaps.md as
economics.get_gross_domestic_income_shares(), so until then this script reads it from FRED itself (free key in
FRED_API_KEY). The UK share comes from the Toolkit's Bank of England millennium dataset and the G7 shares from
the Toolkit's ILO labour income shares (get_labour_share).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/labour-share-of-income.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "labour-share-of-income"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US_SOURCE = "Bureau of Economic Analysis, National Income and Product Accounts (shares of gross domestic income, table 1.11), via FRED; data to 31 December 2025"
UK_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1); data to 2016"
ILO_SOURCE = "International Labour Organization, ILO modelled estimates of the labour income share; data to 31 December 2025"

PARTS = {
    "compensation": "A4002E1A156NBEA",
    "wages": "A4102E1A156NBEA",
    "supplements": "A038RE1A156NBEA",
    "production_taxes": "W056RE1A156NBEA",
    "subsidies": "A107RE1A156NBEA",
    "proprietors": "A041RE1A156NBEA",
    "rent": "A048RE1A156NBEA",
    "profits": "A445RE1A156NBEA",
    "interest": "W272RE1A156NBEA",
    "transfers": "B029RE1A156NBEA",
    "government_enterprises": "A108RE1A156NBEA",
    "depreciation": "A262RE1A156NBEA",
}
G7 = ["Canada", "France", "Germany", "Italy", "Japan", "United Kingdom", "United States"]


def fred(series: str) -> pd.Series:
    response = requests.get(
        "https://api.stlouisfed.org/fred/series/observations",
        params={"series_id": series, "api_key": os.environ["FRED_API_KEY"], "file_type": "json", "observation_start": "1929-01-01", "observation_end": "2025-12-31"},
        timeout=60,
    )
    rows = response.json()["observations"]
    values = pd.Series({int(row["date"][:4]): (float(row["value"]) if row["value"] != "." else np.nan) for row in rows})
    return values / 100


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def load() -> pd.DataFrame:
    data = pd.DataFrame({name: fred(series) for name, series in PARTS.items()}).loc[1929:2025]
    data["government_enterprises"] = data["government_enterprises"].fillna(0)  # BEA counts it from 1959
    data["taxes"] = data["production_taxes"] - data["subsidies"]
    data["other"] = data["interest"] + data["rent"] + data["transfers"] + data["government_enterprises"]
    total = data[["compensation", "taxes", "proprietors", "profits", "other", "depreciation"]].sum(axis=1)
    assert total.sub(1).abs().max() < 0.005, "the shares of gross domestic income don't add up"
    assert (data["wages"] + data["supplements"] - data["compensation"]).abs().max() < 0.002
    # the employees' part of income outside proprietors, applied to proprietors too
    data["with_self_employed"] = data["compensation"] / (1 - data["taxes"] - data["proprietors"])
    # employees' share of income after depreciation and production taxes
    data["net"] = data["compensation"] / (1 - data["depreciation"] - data["taxes"])
    return data


def main():
    data = load()
    years = [str(y) for y in data.index]
    charts = {}
    comp = data["compensation"]
    postwar = comp.loc[1947:2000]
    end = comp.loc[2023:2025].mean()

    # 1. employees' share of US income, 1929 to 2025
    assert comp.loc[2025] < comp.loc[1936:2024].min()
    charts["lsh-us"] = {
        "type": "line", "title": "Employees' share of US income",
        "subtitle": "Compensation of employees as a share of gross domestic income, yearly, 1929 to 2025",
        "x": years, "format": "percent", "area": True,
        "series": [{"name": "Employees' share", "data": [r(v) for v in comp]}],
        "markers": [{"x": "2000", "label": "Dot-com peak"}],
        "source": US_SOURCE,
        "note": [
            "Compensation is wages and salaries plus what employers pay into pensions, health insurance and social security. Gross domestic income is everything earned in producing US output: compensation, profits, interest, rents, the income of the self-employed, depreciation and taxes on production.",
            f"From 1947 to 2000 the share averaged {postwar.mean() * 100:.1f}% and stayed between {postwar.min() * 100:.1f}% ({postwar.idxmin()}) and {postwar.max() * 100:.1f}% ({postwar.idxmax()}), with a standard deviation of {postwar.std() * 100:.1f} percentage points. It averaged {end * 100:.1f}% from 2023 to 2025 and was {comp.loc[2025] * 100:.1f}% in 2025, lower than in every year since 1935 ({comp.loc[1935] * 100:.1f}%).",
        ],
    }

    # 2. where the points went
    names = {"compensation": "Employee pay", "profits": "Corporate profits", "depreciation": "Depreciation", "proprietors": "Self-employed income", "other": "Interest, rent and other", "taxes": "Production taxes"}

    def change(first, last):
        before = data.loc[first:last, list(names)].mean()
        after = data.loc[2023:2025, list(names)].mean()
        return (after - before) * 100

    tabs = []
    for (first, last), label in [((1947, 2000), "From the 1947-2000 average"), ((1990, 1999), "From the 1990s average")]:
        c = change(first, last)
        tabs.append({
            "type": "bar", "label": label, "title": "Change in the shares of US income",
            "subtitle": f"Average share of gross domestic income in 2023 to 2025 minus the average of {first} to {last}, percentage points",
            "x": list(names.values()), "format": "number",
            "series": [{"name": "Change, percentage points", "data": [r(v, 2) for v in c]}],
        })
    c1, c2 = change(1947, 2000), change(1990, 1999)
    charts["lsh-parts"] = {
        "type": "tabs", "title": "Change in the shares of US income", "tabs": tabs, "source": US_SOURCE,
        "note": [
            "The six parts add up to all of gross domestic income, so the changes add up to zero. Corporate profits are those of domestic industries, with the national accounts' adjustments for inventory gains and depreciation at current cost. Depreciation is the consumption of fixed capital: the wear on buildings, machines and software. Production taxes are taxes on production and imports less subsidies.",
            "From the 1947-2000 average to 2023-2025: " + "; ".join(f"{names[k].lower()} {c1[k]:+.1f}" for k in names) + " points. From the 1990s: " + "; ".join(f"{names[k].lower()} {c2[k]:+.1f}" for k in names) + " points.",
            f"Of the fall in employee pay since the 1990s, wages and salaries account for {(data['wages'].loc[2023:2025].mean() - data['wages'].loc[1990:1999].mean()) * 100:+.1f} points and benefits for {(data['supplements'].loc[2023:2025].mean() - data['supplements'].loc[1990:1999].mean()) * 100:+.1f}.",
        ],
    }

    # 3. Britain, 1855 to 2016
    economics = Economics(start_date="1850-01-01", end_date="2025-12-31")
    uk = economics.get_millennium_of_macroeconomic_data(series="Labour share, whole economy excluding rents")
    uk = uk.iloc[:, 0].dropna()
    uk.index = [int(str(i)[:4]) for i in uk.index]
    uk = uk.loc[1855:2016]
    before, after = uk.loc[1855:1913], uk.loc[1920:2016]
    charts["lsh-uk"] = {
        "type": "line", "title": "Labour's share of UK income",
        "subtitle": "Labour share of the whole economy excluding rents, yearly, 1855 to 2016",
        "x": [str(y) for y in uk.index], "format": "percent", "area": True,
        "series": [{"name": "Labour's share", "data": [r(v) for v in uk]}],
        "markers": [{"x": "1914", "label": "First World War"}],
        "source": UK_SOURCE,
        "note": [
            "The Bank of England's series is the income of employees and an estimate of the labour income of the self-employed, as a share of national income without rents. Leaving rents out makes the level higher than in measures of the whole economy, so it can't be compared with the US or ILO figures, only with itself over time.",
            f"From 1855 to 1913 the share averaged {before.mean() * 100:.1f}% (between {before.min() * 100:.1f}% and {before.max() * 100:.1f}%), and from 1920 to 2016 {after.mean() * 100:.1f}% (between {after.min() * 100:.1f}% in {after.idxmin()} and {after.max() * 100:.1f}% in {after.idxmax()}). The standard deviation was {before.std() * 100:.1f} percentage points before 1914 and {after.std() * 100:.1f} after 1920. The series ends in 2016.",
        ],
    }

    # 4. the G7 after 2004
    ilo = Economics(start_date="2004-01-01", end_date="2025-12-31").get_labour_share(countries=G7)
    first3, last3 = ilo.iloc[:3].mean(), ilo.iloc[-3:].mean()
    g7 = ((last3 - first3) * 100).sort_values(ascending=False)
    charts["lsh-g7"] = {
        "type": "hbar", "title": "Change in labour's share of income in the G7",
        "subtitle": "ILO labour income share, average of 2023 to 2025 minus the average of 2004 to 2006, percentage points",
        "x": list(g7.index), "format": "number", "highlight": list(g7.index).index("United States"),
        "series": [{"name": "Change, percentage points", "data": [r(v, 2) for v in g7]}],
        "source": ILO_SOURCE,
        "note": [
            "The ILO's labour income share counts the pay of employees and an estimate of the labour income of the self-employed, based on what employees with similar characteristics earn, as a share of GDP. The data starts in 2004, and the latest years are modelled estimates that the ILO revises.",
            "Average of 2004 to 2006 and of 2023 to 2025: " + "; ".join(f"{c} {first3[c] * 100:.1f}% and {last3[c] * 100:.1f}%" for c in g7.index) + ".",
        ],
    }

    # 5. three ways to count it
    measures = {"Employees, share of all income": "compensation", "With the self-employed": "with_self_employed", "After depreciation": "net"}
    base = {k: data[v].loc[1947:2000].mean() for k, v in measures.items()}
    last = {k: data[v].loc[2023:2025].mean() for k, v in measures.items()}
    sel = data["with_self_employed"]
    charts["lsh-measures"] = {
        "type": "line", "title": "Three measures of labour's share of US income",
        "subtitle": "Compensation of employees as a share of gross domestic income, of income without proprietors' income, and of income after depreciation, yearly, 1929 to 2025",
        "x": years, "format": "percent",
        "series": [{"name": k, "data": [r(x) for x in data[v]]} for k, v in measures.items()],
        "source": US_SOURCE,
        "note": [
            "The first measure is the one in the first chart. The other two leave taxes on production less subsidies out of income. With the self-employed, proprietors' income is split between labour and capital in the same proportion as the rest of income, which is the same as employees' pay over income without proprietors. After depreciation takes the consumption of fixed capital out of income as well.",
            "Average of 1947 to 2000 and of 2023 to 2025: " + "; ".join(f"{k.lower()} {base[k] * 100:.1f}% and {last[k] * 100:.1f}% ({(last[k] - base[k]) * 100:+.1f} points)" for k in measures) + f". With the self-employed the share was {sel.loc[2025] * 100:.1f}% in 2025, the lowest since the series starts in 1929 (the earlier low was {sel.loc[1929:2024].min() * 100:.1f}% in {sel.loc[1929:2024].idxmin()}).",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"wrote {OUTPUT}")
    for chart in charts.values():
        for paragraph in chart.get("note", []):
            print("-", paragraph)


if __name__ == "__main__":
    main()

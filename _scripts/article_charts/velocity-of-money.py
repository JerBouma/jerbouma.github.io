"""The charts of /articles/velocity-of-money.

Writes assets/data/article-charts/velocity-of-money.json and nothing else. Everything comes through the Finance
Toolkit's Economics class: the Global Macro Database's yearly money supply and nominal GDP, the OECD's US
three-month interest rate and the Bank of England's millennium of macroeconomic data (UK broad money, nominal
GDP and Bank Rate, 1844 to 2016).

The velocity of money is nominal GDP over the money stock. The Global Macro Database dates the US M2 of each
December to the year after (its 2021 value is the December 2020 level of the Federal Reserve's H.6 release), so
the US M2 is moved back a year and ends in December 2024. The US M1 of the database is a yearly average and is
not moved.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/velocity-of-money.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "velocity-of-money"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen), US M2 money supply and nominal GDP; data to 31 December 2025"
OECD = "Global Macro Database (Müller, Xu, Lehbib and Chen), US M2 and nominal GDP; OECD, US three-month interest rate; data to 31 December 2025"
BOE = "Bank of England, A millennium of macroeconomic data (v3.1), broad money, nominal GDP and Bank Rate; Global Macro Database (Müller, Xu, Lehbib and Chen), M2 and nominal GDP; data to 31 December 2025"
SHORT = {"United States": "US", "United Kingdom": "UK"}


def r(value, digits=4):
    return None if pd.isna(value) else round(float(value), digits)


def load_us(economics):
    money = economics.get_money_supply(countries="United States", rounding=30)
    gdp = economics.get_gross_domestic_product(countries="United States", rounding=30)
    rate = economics.get_short_term_interest_rate(countries="United States")
    for frame in (money, gdp):
        frame.index = frame.index.astype(str).str[:4].astype(int)
    rate.index = rate.index.to_timestamp()
    us = pd.DataFrame({
        "M2": money[("M2", "United States")].shift(-1),
        "M1": money[("M1", "United States")],
        "GDP": gdp["United States"],
    })
    us["Rate"] = rate["United States"].groupby(rate.index.year).mean()
    us = us.loc[1959:2024]
    us["Velocity"] = us["GDP"] / us["M2"]
    us["Velocity M1"] = us["GDP"] / us["M1"]
    return us


def main():
    economics = Economics(start_date="1950-01-01", end_date="2025-12-31")
    us = load_us(economics)
    numbers = {}
    out = {}

    # 1. US M2 velocity
    v = us["Velocity"]
    numbers["velocity 1960-1991 min max mean"] = [r(v.loc[1960:1991].min(), 3), r(v.loc[1960:1991].max(), 3), r(v.loc[1960:1991].mean(), 3)]
    numbers["peak"] = [int(v.idxmax()), r(v.max(), 3)]
    numbers["low"] = [int(v.idxmin()), r(v.min(), 3)]
    numbers["velocity 2007 2019 2020 2021 2024"] = [r(v[y], 3) for y in (2007, 2019, 2020, 2021, 2024)]
    numbers["sd of yearly change 1961-1990, 1991-2024"] = [r(v.pct_change().loc[1961:1990].std()), r(v.pct_change().loc[1991:].std())]
    out["vom-us"] = {
        "type": "line",
        "title": "Velocity of money in the United States",
        "subtitle": "Nominal GDP over the M2 money stock in December, times a year, 1959 to 2024",
        "x": [str(i) for i in us.index],
        "series": [{"name": "Velocity of M2", "data": [r(x, 3) for x in v], "area": True}],
        "format": "ratio",
        "markers": [{"x": "1979", "label": "Volcker"}, {"x": "1997", "label": "Peak"}, {"x": "2008", "label": "Financial crisis"}, {"x": "2020", "label": "Pandemic"}],
        "note": [
            "Velocity is the year's nominal GDP divided by the M2 money stock: how many times a year the average dollar of M2 was spent on what the economy produced. M2 includes cash, checking and savings deposits, small time deposits and retail money market funds.",
            "M2 is the December level of the Federal Reserve's H.6 release as the Global Macro Database holds it; the database dates each December to the year after, so the series here is moved back a year and ends in December 2024. With the yearly average of M2 instead, velocity in 2020 would be a little higher, but the shape is the same.",
        ],
        "source": GMD,
    }

    # 2. velocity against the three-month rate
    both = us.dropna(subset=["Rate"])
    changes = both[["Velocity", "Rate"]].diff().dropna()
    numbers["rate years"] = [int(both.index[0]), int(both.index[-1])]
    numbers["corr levels all, to 1990, from 1991"] = [r(both["Velocity"].corr(both["Rate"]), 3), r(both.loc[:1990, "Velocity"].corr(both.loc[:1990, "Rate"]), 3), r(both.loc[1991:, "Velocity"].corr(both.loc[1991:, "Rate"]), 3)]
    numbers["corr changes all, to 1990, from 1991"] = [r(changes["Velocity"].corr(changes["Rate"]), 3), r(changes.loc[:1990, "Velocity"].corr(changes.loc[:1990, "Rate"]), 3), r(changes.loc[1991:, "Velocity"].corr(changes.loc[1991:, "Rate"]), 3)]
    n = len(changes)
    c = changes["Velocity"].corr(changes["Rate"])
    numbers["t of corr of changes"] = r(c * np.sqrt((n - 2) / (1 - c ** 2)), 2)
    numbers["rates 1981 2009-2015 avg 2023"] = [r(both.loc[1981, "Rate"]), r(both.loc[2009:2015, "Rate"].mean()), r(both.loc[2023, "Rate"])]
    numbers["velocity 2021 to 2024 rise"] = r(v[2024] / v[2021] - 1)
    out["vom-rate"] = {
        "type": "line",
        "title": "Velocity of money and the three-month interest rate in the United States",
        "subtitle": "Nominal GDP over M2 (left) and the yearly average three-month interest rate (right), 1964 to 2024",
        "x": [str(i) for i in both.index],
        "series": [
            {"name": "Velocity of M2", "data": [r(x, 3) for x in both["Velocity"]]},
            {"name": "Three-month rate", "data": [r(x) for x in both["Rate"]], "axis": 1},
        ],
        "format": "ratio",
        "format2": "percent",
        "markers": [{"x": "1981", "label": "Rates peak"}, {"x": "2008", "label": "Rates near zero"}, {"x": "2022", "label": "Fed raises rates"}],
        "note": [
            "From one year to the next, velocity and the three-month rate moved in the same direction: the correlation of their yearly changes is {:.2f} from 1965 to 2024 (t-value {:.1f}), {:.2f} to 1990 and {:.2f} from 1991. A correlation of 1 means two series move exactly together and 0 that they are unrelated.".format(
                numbers["corr changes all, to 1990, from 1991"][0], numbers["t of corr of changes"], numbers["corr changes all, to 1990, from 1991"][1], numbers["corr changes all, to 1990, from 1991"][2]),
            "In levels the correlation is {:.2f} to 1990 and {:.2f} from 1991, but only {:.2f} over the whole period: after 2008 velocity sat lower at the same rate than before. The three-month rate is the OECD's short-term interest rate for the United States, the average of the year's months.".format(
                numbers["corr levels all, to 1990, from 1991"][1], numbers["corr levels all, to 1990, from 1991"][2], numbers["corr levels all, to 1990, from 1991"][0]),
        ],
        "source": OECD,
    }

    # 3. spending = money growth + change in velocity
    periods = [(1960, 1970), (1970, 1980), (1980, 1990), (1990, 2000), (2000, 2008), (2008, 2019), (2019, 2021), (2021, 2024)]
    labels, money_g, gdp_g, vel_g = [], [], [], []
    decomposition = {}
    for first, last in periods:
        years = last - first
        g = (us.loc[last, ["M2", "GDP", "Velocity"]] / us.loc[first, ["M2", "GDP", "Velocity"]]) ** (1 / years) - 1
        label = f"{first} to {last}"
        labels.append(label)
        money_g.append(r(g["M2"]))
        gdp_g.append(r(g["GDP"]))
        vel_g.append(r(g["Velocity"]))
        decomposition[label] = {"money": r(g["M2"]), "nominal GDP": r(g["GDP"]), "velocity": r(g["Velocity"])}
    whole = (us.loc[2024, ["M2", "GDP", "Velocity"]] / us.loc[1960, ["M2", "GDP", "Velocity"]]) ** (1 / 64) - 1
    decomposition["1960 to 2024"] = {k: r(x) for k, x in whole.items()}
    numbers["decomposition"] = decomposition
    numbers["money 2019 to 2021, 2021 to 2024"] = [r(us.loc[2021, "M2"] / us.loc[2019, "M2"] - 1), r(us.loc[2024, "M2"] / us.loc[2021, "M2"] - 1)]
    numbers["gdp 2021 to 2024"] = r(us.loc[2024, "GDP"] / us.loc[2021, "GDP"] - 1)
    out["vom-decomp"] = {
        "type": "bar",
        "title": "Growth of money, spending and velocity in the United States",
        "subtitle": "Average a year: M2 in December, nominal GDP and the velocity of M2, 1960 to 2024",
        "x": labels,
        "series": [
            {"name": "M2", "data": money_g},
            {"name": "Nominal GDP", "data": gdp_g},
            {"name": "Velocity", "data": vel_g},
        ],
        "format": "percent",
        "note": [
            "Nominal GDP is the money stock times its velocity, so the growth of nominal GDP is about the growth of money plus the change in velocity. Each period runs from the year in its label to the next year in its label; the growth rates are compounded averages a year.",
            "From 1960 to 2024 M2 grew {:.1%} a year and nominal GDP {:.1%}, while velocity changed by {:.1%} a year.".format(whole["M2"], whole["GDP"], whole["Velocity"]),
        ],
        "source": GMD,
    }

    # 4. Britain since 1844, and 21 countries since 1965
    millennium = Economics(start_date="1700-01-01", end_date="2025-12-31")
    boe = millennium.get_millennium_of_macroeconomic_data(
        series=["Broad Money", "Nominal UK GDP at market prices (£mn)", "Bank Rate (%, calendar year average)"], rounding=30
    )
    boe.index = boe.index.astype(str).str[:4].astype(int)
    uk = pd.DataFrame({
        "Money": boe["Broad Money"],
        "GDP": boe["Nominal UK GDP at market prices (£mn)"],
        "Bank Rate": boe["Bank Rate (%, calendar year average)"],
    }).loc[1844:2016]
    uk["Velocity"] = uk["GDP"] / uk["Money"]
    uv = uk["Velocity"]
    numbers["uk velocity"] = {str(y): r(uv[y], 2) for y in (1844, 1870, 1913, 1938, 1946, 1979, 1990, 2008, 2016)}
    numbers["uk 1870-1913 mean min max"] = [r(uv.loc[1870:1913].mean(), 2), r(uv.loc[1870:1913].min(), 2), r(uv.loc[1870:1913].max(), 2)]
    numbers["uk lowest postwar, highest"] = [int(uv.loc[1940:1960].idxmin()), r(uv.loc[1940:1960].min(), 2), int(uv.loc[1960:1990].idxmax()), r(uv.loc[1960:1990].max(), 2)]
    uchanges = uk[["Velocity", "Bank Rate"]].diff().dropna()
    numbers["uk corr levels 1870-2016, changes"] = [r(uk.loc[1870:, "Velocity"].corr(uk.loc[1870:, "Bank Rate"]), 3), r(uchanges.loc[1871:, "Velocity"].corr(uchanges.loc[1871:, "Bank Rate"]), 3)]
    for first, last in [(1870, 1913), (1914, 1979), (1980, 2016)]:
        part = uk.loc[first:last]
        numbers[f"uk corr levels {first}-{last}"] = r(part["Velocity"].corr(part["Bank Rate"]), 3)

    gmd = Economics(start_date="1960-01-01", end_date="2025-12-31")
    velocity = gmd.get_money_supply(measure="M2", method="velocity", rounding=30)
    velocity.index = velocity.index.astype(str).str[:4].astype(int)
    velocity["United States"] = pd.Series(us["Velocity"]).reindex(velocity.index)
    rows = {}
    for country in velocity.columns:
        s = velocity[country].loc[1965:2025]
        s = s[s > 0].dropna()
        if s.empty or s.index[0] > 1965 or s.index[-1] < 2020:
            continue
        # an unbroken series: every year present and no yearly jump of more than 30%, the mark of a new definition
        if len(s) != s.index[-1] - s.index[0] + 1 or (np.log(s).diff().abs() > np.log(1.3)).any():
            continue
        rows[country] = {"Start": s.loc[1965:1969].mean(), "End": s.iloc[-5:].mean(), "Last": int(s.index[-1])}
    table = pd.DataFrame(rows).T
    table["Change"] = table["End"] / table["Start"] - 1
    table = table.sort_values("Change")
    numbers["countries"] = len(table)
    numbers["countries fell"] = int((table["Change"] < 0).sum())
    numbers["countries median change"] = r(table["Change"].median())
    numbers["countries at least halved"] = int((table["Change"] <= -0.5).sum())
    numbers["countries last year"] = table["Last"].value_counts().sort_index().to_dict()
    numbers["countries"] = {k: {"start": r(x["Start"], 2), "end": r(x["End"], 2), "change": r(x["Change"]), "last": int(x["Last"])} for k, x in table.iterrows()}
    hb = table.sort_values("Change", ascending=False)
    out["vom-uk"] = {
        "type": "tabs",
        "title": "Velocity of money over the long run",
        "tabs": [
            {
                "label": "Britain, 1844 to 2016",
                "type": "line",
                "title": "Velocity of money and Bank Rate in Britain",
                "subtitle": "Nominal GDP over broad money (left) and the yearly average Bank Rate (right), 1844 to 2016",
                "x": [str(i) for i in uk.index],
                "series": [
                    {"name": "Velocity of broad money", "data": [r(x, 3) for x in uk["Velocity"]]},
                    {"name": "Bank Rate", "data": [r(x) for x in uk["Bank Rate"]], "axis": 1},
                ],
                "format": "ratio",
                "format2": "percent",
                "markers": [{"x": "1914", "label": "First World War"}, {"x": "1946", "label": "Postwar low"}, {"x": "1980", "label": "Bank Rate peak"}],
            },
            {
                "label": "21 countries, 1965 to 2025",
                "type": "hbar",
                "title": "Change in the velocity of M2 in 21 countries",
                "subtitle": "Average velocity of the last five years with data (to 2020 or later) against 1965 to 1969",
                "x": [SHORT.get(k, k) for k in hb.index],
                "series": [{"name": "Change in velocity", "data": [r(x) for x in hb["Change"]]}],
                "format": "percent",
            },
        ],
        "note": [
            "The British series divides nominal GDP by broad money as the Bank of England's millennium dataset builds it from historical sources, which ends in 2016. Velocity moved with Bank Rate within long periods (correlation {:.2f} from 1870 to 1913, {:.2f} from 1914 to 1979 and {:.2f} from 1980 to 2016), but not over the whole span, because the level of velocity shifted from one era to the next.".format(
                numbers["uk corr levels 1870-1913"], numbers["uk corr levels 1914-1979"], numbers["uk corr levels 1980-2016"]),
            "The 21 countries are all those in the Global Macro Database with an unbroken M2 series from 1965 to 2020 or later: every year present and no yearly jump in velocity of more than 30%, which leaves out currency reforms and new definitions of money. The US uses the December M2 moved back a year.",
        ],
        "source": BOE,
    }

    # 5. M1 against M2: the redefinition of May 2020
    numbers["m1 velocity 2018 2019 2020 2021 2024"] = [r(us.loc[y, "Velocity M1"], 2) for y in (2018, 2019, 2020, 2021, 2024)]
    numbers["m1 2019 2020 trillions"] = [r(us.loc[2019, "M1"] / 1e6, 2), r(us.loc[2020, "M1"] / 1e6, 2), r(us.loc[2021, "M1"] / 1e6, 2)]
    numbers["m1 velocity peak"] = [int(us["Velocity M1"].idxmax()), r(us["Velocity M1"].max(), 2)]
    out["vom-m1"] = {
        "type": "line",
        "title": "Velocity of M1 and M2 in the United States",
        "subtitle": "Nominal GDP over the money stock, times a year, 1959 to 2024",
        "x": [str(i) for i in us.index],
        "series": [
            {"name": "Velocity of M1", "data": [r(x, 3) for x in us["Velocity M1"]]},
            {"name": "Velocity of M2", "data": [r(x, 3) for x in us["Velocity"]]},
        ],
        "format": "ratio",
        "markers": [{"x": "2020", "label": "M1 redefined"}],
        "note": [
            "M1 is cash and checking deposits. From May 2020 the Federal Reserve counts savings deposits in M1 (announced on 17 December 2020, with the data revised back to May 2020), so its velocity fell to about that of M2. M1 here is the yearly average as the Global Macro Database holds it, $3.9 trillion in 2019, $12.8 trillion in 2020 and $19.4 trillion in 2021, so 2020 has eight months of the new definition.",
            "M2 is the December level moved back a year, as in the other charts.",
        ],
        "source": GMD,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(numbers, indent=1, default=str))


if __name__ == "__main__":
    main()

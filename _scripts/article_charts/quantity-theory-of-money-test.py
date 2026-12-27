"""The charts of /articles/quantity-theory-of-money-test.

Writes assets/data/article-charts/quantity-theory-of-money-test.json and nothing else. Everything comes through
the Finance Toolkit's Economics class: the Global Macro Database's yearly M2 money supply, consumer price index
and real GDP for every country it covers, 1960 to 2025.

Each country's averages run over its longest stretch of years from 1960 with all three series and no break in
the money series. A break is a year in which money growth and inflation plus real growth differ by more than a
factor of two while inflation stays below 172% (a log change of 1), the mark of a currency reform or a change
of definition rather than of an inflation (Brazil 1986, Turkey 1985 and 1986, Ecuador 2000 and 2001). A country
needs at least 30 years. The Global Macro Database dates the US M2 of each December to the year after (its 2021
value is the December 2020 level of the Federal Reserve's H.6 release), so the US series is moved back a year.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/quantity-theory-of-money-test.py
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

SLUG = "quantity-theory-of-money-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen), M2 money supply, consumer prices and real GDP; data to 31 December 2025"
US_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen), US M2 money supply, consumer prices and real GDP; data to 31 December 2025"
NAMED = [
    "United States", "Japan", "Germany", "Switzerland", "United Kingdom", "China", "South Korea", "India",
    "Brazil", "Argentina", "Turkey", "Chile", "Peru", "Israel", "Nicaragua", "Democratic Republic of the Congo",
]
HIGH = ["Brazil", "Argentina", "Nicaragua", "Peru", "Turkey", "Chile", "Democratic Republic of the Congo"]
PERIOD_NAMED = ["Chile", "Peru", "Turkey", "Mexico", "South Korea", "Ghana"]
SHORT = {"Democratic Republic of the Congo": "DR Congo", "United States": "US", "United Kingdom": "UK"}


def load():
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    money = economics.get_money_supply(measure="M2", rounding=30)
    prices = economics.get_consumer_price_index(period="yearly", rounding=30)
    output = economics.get_gross_domestic_product(inflation_adjusted=True, rounding=30)
    for frame in (money, prices, output):
        frame.index = frame.index.astype(str).str[:4].astype(int)
    money["United States"] = money["United States"].shift(-1)
    return money, prices, output


def stretches(money, prices, output, start=1960, end=2025, minimum=30):
    """Each country's longest run of years with money, prices and real GDP and no break in money."""
    found = {}
    for country in money.columns.intersection(prices.columns).intersection(output.columns):
        data = pd.concat([money[country], prices[country], output[country]], axis=1, keys=["m", "p", "y"])
        data = data.loc[start:end]
        data = data[(data > 0).all(axis=1)]
        growth = np.log(data).diff()
        gap = growth["m"] - growth["p"] - growth["y"]
        breaks = set(data.index[(gap.abs() > np.log(2)) & (growth["p"].abs() < 1)])
        best, current = [], []
        for year in data.index:
            if current and (year != current[-1] + 1 or year in breaks):
                best = max(best, current, key=len)
                current = []
            current.append(year)
        best = max(best, current, key=len)
        if best and best[-1] - best[0] >= minimum:
            found[country] = (best[0], best[-1], data.loc[best[0]:best[-1]])
    return found


def averages(found):
    """Average yearly money growth, real GDP growth, money growth beyond real growth and inflation."""
    rows = {}
    for country, (first, last, data) in found.items():
        years = last - first
        rate = lambda column: (data[column].iloc[-1] / data[column].iloc[0]) ** (1 / years) - 1
        money, output, inflation = rate("m"), rate("y"), rate("p")
        rows[country] = {
            "First": first, "Last": last, "Money": money, "Real GDP": output,
            "Excess": (1 + money) / (1 + output) - 1, "Inflation": inflation,
        }
    return pd.DataFrame(rows).T.astype(float)


def windows(found, length):
    """Money growth beyond real growth and inflation over back-to-back windows of a given number of years."""
    rows = []
    for country, (first, last, data) in found.items():
        for start in range(first, last - length + 1, length):
            stop = start + length
            rate = lambda column: (data[column][stop] / data[column][start]) ** (1 / length) - 1
            rows.append((country, start, (1 + rate("m")) / (1 + rate("y")) - 1, rate("p")))
    return pd.DataFrame(rows, columns=["Country", "Start", "Excess", "Inflation"])


def fit(table, x="Excess"):
    slope, intercept = np.polyfit(table[x], table["Inflation"], 1)
    return {
        "countries": len(table), "correlation": round(float(np.corrcoef(table[x], table["Inflation"])[0, 1]), 3),
        "slope": round(float(slope), 3), "intercept": round(float(intercept), 4),
        "median gap": round(float((table["Inflation"] - table[x]).median()), 4),
    }


def points(table, named):
    out = []
    for country, row in table.sort_values("Excess").iterrows():
        point = {"name": SHORT.get(country, country), "x": round(row["Excess"], 4), "y": round(row["Inflation"], 4)}
        if country not in named:
            point["label"] = False
        out.append(point)
    return out


def diagonal(top):
    return [[0, 0], [round(top, 2), round(top, 2)]]


def main():
    money, prices, output = load()
    found = stretches(money, prices, output)
    table = averages(found)
    low = table[table["Excess"] < 0.10]
    numbers = {"all": fit(table), "all, raw money growth": fit(table, "Money"), "below 10%": fit(low), "below 10%, raw money growth": fit(low, "Money")}
    numbers["last years"] = table["Last"].value_counts().sort_index().to_dict()
    groups = pd.cut(table["Excess"], [-1, 0.04, 0.06, 0.10, 0.20, 10])
    numbers["groups"] = table.groupby(groups, observed=True).agg(
        countries=("Excess", "size"), excess=("Excess", "median"), inflation=("Inflation", "median")
    ).round(4).reset_index().astype(str).values.tolist()
    numbers["named"] = table.loc[[c for c in NAMED if c in table.index]].round(4).to_dict("index")
    left_out = sorted(set(money.columns) - set(table.index))
    out = {}

    out["qtm-countries"] = {
        "type": "scatter",
        "title": "Money growth and inflation in 110 countries",
        "subtitle": "Average a year from 1960 or the first year with data to the last year, at least 30 years; line: inflation equal to money growth beyond real GDP growth",
        "xname": "Money growth beyond real GDP growth",
        "yname": "Inflation",
        "xformat": "percent",
        "yformat": "percent",
        "points": points(table, HIGH),
        "curve": diagonal(1.3),
        "height": 440,
        "note": [
            "Each point is one country. Money is M2; money growth beyond real GDP growth is (1 + growth of M2) / (1 + growth of real GDP) - 1, the inflation the quantity theory predicts if the velocity of money stays the same. Inflation is the average yearly rise of the consumer price index over the same years.",
            "Each country runs over its longest stretch of years with all three series and no break in the money series from a currency reform or a new definition; 66 of the 110 start in 1960, and most end between 2010 and 2025. Across the 110 countries the correlation is 0.995 and the slope 1.02.",
        ],
        "source": SOURCE,
    }

    low_named = ["United States", "Japan", "Germany", "Switzerland", "United Kingdom", "China", "France", "Netherlands", "Canada", "India", "Australia", "Thailand"]
    out["qtm-low"] = {
        "type": "scatter",
        "title": "Money growth and inflation in countries with slower money growth",
        "subtitle": "The 57 countries where money grew less than 10% a year faster than real GDP, average a year over at least 30 years from 1960; line: inflation equal to money growth beyond real GDP growth",
        "xname": "Money growth beyond real GDP growth",
        "yname": "Inflation",
        "xformat": "percent",
        "yformat": "percent",
        "points": points(low, low_named),
        "curve": diagonal(0.10),
        "height": 440,
        "note": [
            "The countries are split on money growth beyond real GDP growth, not on inflation, so the split itself does not flatten the relation. Among these 57 countries one point more of money growth beyond real growth went with {:.2f} points more inflation, and the correlation is {:.2f}.".format(numbers["below 10%"]["slope"], numbers["below 10%"]["correlation"]),
            "On money growth alone, without taking off real GDP growth, the correlation falls to {:.2f}: in this group much of the difference in money growth between countries was a difference in how fast the economy grew.".format(numbers["below 10%, raw money growth"]["correlation"]),
        ],
        "source": SOURCE,
    }

    lengths = [1, 5, 10, 20, 30]
    horizon = {"all": [], "low": []}
    for length in lengths:
        data = windows(found, length)
        horizon["all"].append(round(float(np.corrcoef(data["Excess"], data["Inflation"])[0, 1]), 3))
        part = data[data["Country"].isin(low.index)]
        horizon["low"].append(round(float(np.corrcoef(part["Excess"], part["Inflation"])[0, 1]), 3))
        numbers[f"windows {length}"] = {"all": len(data), "low": len(part), "slope low": round(float(np.polyfit(part["Excess"], part["Inflation"], 1)[0]), 3)}
    numbers["horizon"] = horizon
    out["qtm-horizon"] = {
        "type": "bar",
        "title": "Correlation of money growth and inflation by length of period",
        "subtitle": "Correlation across countries and back-to-back periods of money growth beyond real GDP growth with inflation, both as average a year, 1960 to 2025",
        "x": ["1 year", "5 years", "10 years", "20 years", "30 years"],
        "xname": "Length of each period",
        "series": [
            {"name": "All 110 countries", "data": horizon["all"]},
            {"name": "The 57 with slower money growth", "data": horizon["low"]},
        ],
        "format": "ratio",
        "note": [
            "A correlation of 1 means that money growth beyond real growth and inflation line up exactly, and 0 that they are unrelated. Each country's years are cut into back-to-back periods of the given length from its first year, and the correlation is taken across all those periods of all countries together.",
            "The slower-money group is the 57 countries where money grew less than 10% a year faster than real GDP over their whole stretch of years.",
        ],
        "source": SOURCE,
    }

    us = found["United States"][2]
    growth = us.pct_change()
    yearly = pd.DataFrame({
        "Money": growth["m"], "Real GDP": growth["y"], "Inflation": growth["p"],
        "Excess": (1 + growth["m"]) / (1 + growth["y"]) - 1,
    }).loc[1961:]
    ten = ((1 + yearly).rolling(10).apply(np.prod, raw=True) ** 0.1 - 1).dropna()
    decades = {}
    for first, last in [(1961, 1970), (1971, 1980), (1981, 1990), (1991, 2000), (2001, 2010), (2011, 2020), (2021, 2024)]:
        part = yearly.loc[first:last]
        decades[f"{first}-{last}"] = ((1 + part).prod() ** (1 / len(part)) - 1).round(4).to_dict()
    numbers["us decades"] = decades
    numbers["us yearly"] = yearly.loc[2017:].round(4).to_dict("index")
    numbers["us 2019-2021 money"] = round(float(us["m"][2021] / us["m"][2019] - 1), 4)
    numbers["us 2020-2023 prices"] = round(float(us["p"][2023] / us["p"][2020] - 1), 4)
    numbers["us 2021-2023 money"] = round(float(us["m"][2023] / us["m"][2021] - 1), 4)
    falls = yearly.index[yearly["Money"] < 0].tolist()
    numbers["us money falls"] = falls
    out["qtm-us"] = {
        "type": "tabs",
        "title": "US money growth and inflation",
        "tabs": [
            {
                "label": "Ten-year averages, 1970 to 2024",
                "type": "line",
                "title": "US money growth and inflation",
                "subtitle": "Average a year over the ten years to each year, 1970 to 2024",
                "x": [str(i) for i in ten.index],
                "series": [
                    {"name": "M2 growth beyond real GDP growth", "data": [round(v, 4) for v in ten["Excess"]]},
                    {"name": "Inflation", "data": [round(v, 4) for v in ten["Inflation"]]},
                ],
                "format": "percent",
                "markers": [{"x": "1979", "label": "Volcker"}, {"x": "2008", "label": "Financial crisis"}],
            },
            {
                "label": "Each year, 2015 to 2024",
                "type": "bar",
                "title": "US money growth and inflation",
                "subtitle": "Growth of M2 from December to December and average consumer price inflation, each year 2015 to 2024",
                "x": [str(i) for i in yearly.loc[2015:].index],
                "series": [
                    {"name": "M2 growth", "data": [round(v, 4) for v in yearly.loc[2015:, "Money"]]},
                    {"name": "Inflation", "data": [round(v, 4) for v in yearly.loc[2015:, "Inflation"]]},
                ],
                "format": "percent",
            },
        ],
        "note": [
            "M2 is the US money stock of the Federal Reserve's H.6 release as the Global Macro Database holds it, a December level; the database dates each December to the year after, so the series here is moved back a year and ends in December 2024. Inflation is the change in the yearly average consumer price index; real GDP is the yearly average.",
            "Money growth beyond real GDP growth is (1 + growth of M2) / (1 + growth of real GDP) - 1.",
        ],
        "source": US_SOURCE,
    }

    periods = {}
    tabs = []
    for first, last, label in [(1960, 1990, "1960 to 1990"), (1995, 2025, "1995 to 2025")]:
        part = averages(stretches(money, prices, output, first, last, 25))
        periods[label] = {"all": fit(part), "below 10%": fit(part[part["Excess"] < 0.10]), "above 20%": int((part["Excess"] > 0.20).sum())}
        tabs.append({
            "label": label,
            "type": "scatter",
            "title": "Money growth and inflation, " + label,
            "subtitle": f"Average a year, {first} to {last}, countries with at least 25 years of data; line: inflation equal to money growth beyond real GDP growth",
            "xname": "Money growth beyond real GDP growth",
            "yname": "Inflation",
            "xformat": "percent",
            "yformat": "percent",
            "points": points(part[part["Excess"] < 0.5], [c for c in PERIOD_NAMED if c in part.index and part.loc[c, "Excess"] > 0.15]),
            "curve": diagonal(0.5),
            "height": 440,
        })
    numbers["periods"] = periods
    out["qtm-periods"] = {
        "type": "tabs",
        "title": "Money growth and inflation before and after 1995",
        "tabs": tabs,
        "note": [
            "1960 to 1990 is the period McCandless and Weber studied; 1995 to 2025 starts the year their paper appeared. Each tab takes each country over its longest stretch of at least 25 years inside the period with no break in the money series. Points beyond 50% a year are left out so the rest can be read: {} in the first period and {} in the second.".format(
                *[int((averages(stretches(money, prices, output, a, b, 25))["Excess"] >= 0.5).sum()) for a, b in [(1960, 1990), (1995, 2025)]]
            ),
            "With every country included, one point more money growth beyond real growth went with {:.2f} points more inflation in the first period and {:.2f} in the second.".format(
                periods["1960 to 1990"]["all"]["slope"], periods["1995 to 2025"]["all"]["slope"]
            ),
        ],
        "source": SOURCE,
    }

    numbers["left out"] = left_out
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(numbers, indent=1, default=str))


if __name__ == "__main__":
    main()

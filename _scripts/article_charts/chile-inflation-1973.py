"""The charts of /articles/chile-inflation-1973.

Writes assets/data/article-charts/chile-inflation-1973.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module, the yearly ones
from the Global Macro Database and the monthly consumer prices from the Bank for International
Settlements.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/chile-inflation-1973.py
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

SLUG = "chile-inflation-1973"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
BIS = "Bank for International Settlements, consumer prices"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def yearly(series) -> pd.Series:
    series = series.astype(float)
    series.index = series.index.astype(str).str[:4]
    return series[~series.index.duplicated(keep="last")]


def monthly(series) -> pd.Series:
    series = series.astype(float)
    series.index = series.index.astype(str).str[:7]
    return series


def since(series: pd.Series, start: str, after: int) -> list:
    """The series from a starting year to `after` years later."""
    position = series.index.get_loc(start)
    return list(series.iloc[position : position + after + 1])


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    out = {}

    # 1. Money and prices, yearly, 1965 to 1980
    inflation = yearly(economics.get_inflation_rate(period="yearly")["Chile"]).loc["1960":"2025"]
    money = yearly(economics.get_money_supply(countries="Chile", measure="M1", growth=True)["Chile"])
    early = pd.DataFrame({"Inflation": inflation, "Money": money}).loc["1965":"1980"]
    if (early <= 0).any().any():
        raise ValueError("a log axis can't show a fall")
    out["cl7-money"] = {
        "type": "line",
        "title": "Money growth and inflation in Chile",
        "subtitle": "Growth of the money supply (M1) and of consumer prices per year, on a log scale, yearly, 1965 to 1980",
        "note": [
            f"M1 is cash plus current account deposits. It grew {money.loc['1971']:.0%} in 1971, while consumer prices rose {inflation.loc['1971']:.0%}, and {money.loc['1973']:.0%} in 1973.",
            "The yearly figure compares the average price level of one year with that of the year before.",
            "On a log scale every step up is the same multiple, so a rise from 20% to 40% looks as large as one from 200% to 400%.",
        ],
        "source": GMD,
        "x": list(early.index),
        "series": [
            {"name": "Money supply (M1)", "data": values(early["Money"])},
            {"name": "Consumer prices", "data": values(early["Inflation"])},
        ],
        "format": "percent",
        "log": True,
        "markers": markers(("1970", "Allende elected"), ("1973", "Coup")),
    }

    # 2. Twelve-month inflation, monthly, 1965 to 1985
    twelve = monthly(economics.get_inflation_rate(period="monthly")["Chile"])
    path = pd.DataFrame({"Inflation": twelve.loc["1965-01":"1985-12"]})
    if (path["Inflation"] <= 0).any():
        raise ValueError("a log axis can't show a fall")
    below = twelve.loc["1974-01":"1985-12"]
    first_below_ten = below[below < 0.10].index[0]
    peak = path["Inflation"].idxmax()
    out["cl7-monthly"] = {
        "type": "line",
        "title": "Twelve-month consumer price inflation in Chile",
        "subtitle": "Change in consumer prices on the same month a year earlier, on a log scale, monthly, January 1965 to December 1985",
        "note": [
            f"The twelve-month rate jumped from {twelve.loc['1973-09']:.0%} in September 1973 to {twelve.loc['1973-10']:.0%} in October, after the military government freed most controlled prices. It peaked at {path['Inflation'].max():.0%} in {pd.Period(peak, 'M').strftime('%B %Y')}, the highest since the data starts in 1965.",
            f"It first fell below 10% in {pd.Period(first_below_ten, 'M').strftime('%B %Y')}, and rose again to {twelve.loc['1983-06']:.0%} by June 1983 after the devaluation of June 1982.",
        ],
        "source": BIS,
        "x": list(path.index),
        "series": [{"name": "Inflation, twelve months", "data": values(path["Inflation"])}],
        "format": "percent",
        "log": True,
        "markers": markers(("1973-09", "Coup"), ("1975-04", "Shock programme"), ("1979-06", "Peso fixed"), ("1982-06", "Devaluation")),
    }

    # 3. Real GDP per person, 1970 = 100
    per_person = yearly(economics.get_real_gross_domestic_product_per_capita()["Chile"])
    output = pd.DataFrame({"Level": per_person / per_person.loc["1970"] * 100}).loc["1965":"1985"]
    out["cl7-output"] = {
        "type": "line",
        "title": "Real GDP per person in Chile",
        "subtitle": "GDP at constant prices divided by the population, 1970 = 100, yearly, 1965 to 1985",
        "note": [
            f"Output per person rose {per_person.loc['1971'] / per_person.loc['1970'] - 1:.0%} in 1971 and then fell for four years in a row. In 1975 alone it fell {1 - per_person.loc['1975'] / per_person.loc['1974']:.0%}.",
            f"It passed its level of 1971 again in {next(y for y in per_person.loc['1976':].index if per_person.loc[y] > per_person.loc['1971'])} and fell {1 - per_person.loc['1982'] / per_person.loc['1981']:.0%} again in 1982, the year of the banking crisis.",
        ],
        "source": GMD,
        "x": list(output.index),
        "series": [{"name": "Real GDP per person, 1970 = 100", "data": values(output["Level"], 1), "area": True}],
        "format": "number",
        "markers": markers(("1973", "Coup"), ("1975", "Shock programme")),
    }

    # 4. Then and now: the disinflation of the 1990s
    from_peak = pd.DataFrame(
        {"From 1974": since(inflation, "1974", 10), "From 1990": since(inflation, "1990", 10)},
        index=range(0, 11),
    )
    growth = pd.DataFrame(
        {
            "From 1974": [v / per_person.loc["1974"] * 100 for v in since(per_person, "1974", 10)],
            "From 1990": [v / per_person.loc["1990"] * 100 for v in since(per_person, "1990", 10)],
        },
        index=range(0, 11),
    )
    recent = pd.DataFrame({"Inflation": twelve.loc["1990-01":"2025-12"]})
    out["cl7-1990s"] = {
        "type": "tabs",
        "title": "Chile's two disinflations",
        "subtitle": "Consumer price inflation per year on a log scale and real GDP per person, by years from 1974 and 1990, to 1984 and 2000; twelve-month inflation, monthly, January 1990 to December 2025",
        "note": [
            f"Year 0 is the year disinflation started: 1974, when prices rose {inflation.loc['1974']:.0%}, and 1990, when they rose {inflation.loc['1990']:.0%}. Ten years later, in 1984 and 2000, inflation was {inflation.loc['1984']:.0%} and {inflation.loc['2000']:.1%}.",
            f"Real GDP per person is set to 100 in the starting year. Ten years after 1974 it was {growth['From 1974'].iloc[-1]:.0f}, ten years after 1990 it was {growth['From 1990'].iloc[-1]:.0f}.",
            f"From 1991 the central bank announced a lower target every year; since 1999 it has aimed at 3%, with a range of 2% to 4%. In December 2025 consumer prices were {twelve.loc['2025-12']:.1%} higher than a year before.",
        ],
        "source": f"{GMD} (yearly) and {BIS} (monthly)",
        "tabs": [
            tab(
                "Inflation",
                line(
                    "Consumer price inflation by years from the start",
                    from_peak,
                    {"From 1974": "1974 to 1984", "From 1990": "1990 to 2000"},
                    "percent",
                    log=True,
                    xname="Years from the start of the disinflation",
                ),
            ),
            tab(
                "Output per person",
                line(
                    "Real GDP per person by years from the start",
                    growth,
                    {"From 1974": "1974 to 1984", "From 1990": "1990 to 2000"},
                    "number",
                    1,
                    xname="Years from the start of the disinflation",
                ),
            ),
            tab(
                "1990 to 2025",
                line(
                    "Twelve-month consumer price inflation in Chile",
                    recent,
                    {"Inflation": "Inflation, twelve months"},
                    "percent",
                    markers=markers(("1991-01", "First target year"), ("1999-09", "3% target"), ("2022-08", "Peak of 2022")),
                ),
            ),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

"""The charts of /articles/gold-bloc-france-1930s.

Writes assets/data/article-charts/gold-bloc-france-1930s.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (the Global Macro Database's
yearly series by country), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gold-bloc-france-1930s.py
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

SLUG = "gold-bloc-france-1930s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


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


def yearly(frame):
    frame = frame.copy()
    frame.index = [int(str(i)[:4]) for i in frame.index]
    return frame.astype(float)


def charts() -> dict:
    economics = Economics(start_date="1920-01-01", end_date="2025-12-31")
    out = {}

    gdp = yearly(economics.get_gross_domestic_product(inflation_adjusted=True))
    prices = yearly(economics.get_consumer_price_index(period="yearly"))
    inflation = yearly(economics.get_inflation_rate(period="yearly"))
    unemployment = yearly(economics.get_unemployment_rate(period="yearly", gmdb_source=True))
    short_rate = yearly(economics.get_short_term_interest_rate(period="yearly"))
    rates = yearly(economics.get_exchange_rates(period="yearly"))
    exports = yearly(economics.get_exports())

    # 1. The franc in dollars and in pounds, and exports, 1926 to 1938, 1929 = 100
    # the database gives each currency per US dollar, so the franc in dollars is one over francs
    # per dollar and the franc in pounds is pounds per dollar over francs per dollar
    franc = pd.DataFrame(
        {
            "Dollars": 1 / rates["France"],
            "Pounds": rates["United Kingdom"] / rates["France"],
        }
    ).loc[1926:1938]
    franc = franc / franc.loc[1929] * 100
    trade = exports[["France", "United Kingdom"]].loc[1926:1938]
    trade = trade / trade.loc[1929] * 100
    out["gbf-franc"] = {
        "type": "tabs",
        "title": "The French franc and French exports",
        "subtitle": "Yearly, 1926 to 1938, 1929 = 100",
        "note": [
            "The value of the franc is the yearly average of what one franc bought in US dollars and in pounds, set to 100 in 1929. A rise means a dearer franc.",
            "Exports are in each country's own currency at the prices of the day, so the fall includes the fall in export prices as well as in the amounts sold.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Franc",
                line(
                    "Value of the French franc",
                    franc,
                    {"Dollars": "In US dollars", "Pounds": "In pounds"},
                    "number",
                    1,
                    markers=markers(("1931", "Britain leaves gold"), ("1933", "US leaves gold"), ("1936", "Franc devalued")),
                ),
            ),
            tab(
                "Exports",
                line(
                    "Exports of France and the United Kingdom",
                    trade,
                    {"France": "France, in francs", "United Kingdom": "United Kingdom, in pounds"},
                    "number",
                    1,
                    markers=markers(("1931", "Britain leaves gold"), ("1936", "Franc devalued")),
                ),
            ),
        ],
    }

    # 2. Consumer prices, 1929 = 100, and the short-term rate minus inflation, 1926 to 1938
    level = prices[["France", "United Kingdom"]].loc[1926:1938]
    level = level / level.loc[1929] * 100
    real_rate = (short_rate[["France", "United Kingdom"]] - inflation[["France", "United Kingdom"]]).loc[1926:1938]
    out["gbf-prices"] = {
        "type": "tabs",
        "title": "Consumer prices and the real interest rate in France and the United Kingdom",
        "subtitle": "Yearly, 1926 to 1938; consumer prices with 1929 = 100",
        "note": [
            "The real interest rate is the short-term interest rate of the year minus consumer price inflation of the same year. A borrower cares about the inflation still to come, so this is a rough measure, but in years when prices fall every year it is close to what borrowing cost.",
            "The Laval decrees of July 1935 cut public spending, the pay of civil servants among it, mostly by a tenth.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Prices",
                line(
                    "Consumer prices",
                    level,
                    {"France": "France", "United Kingdom": "United Kingdom"},
                    "number",
                    1,
                    markers=markers(("1935", "Laval decrees"), ("1936", "Franc devalued")),
                ),
            ),
            tab(
                "Real interest rate",
                line(
                    "Short-term interest rate minus inflation",
                    real_rate,
                    {"France": "France", "United Kingdom": "United Kingdom"},
                    "percent",
                    markers=markers(("1931", "Britain leaves gold"), ("1935", "Laval decrees")),
                ),
            ),
        ],
    }

    # 3. Real GDP, 1929 = 100, 1926 to 1938 and 1929 to 2025; unemployment, 1926 to 1938
    output = gdp[["France", "United Kingdom", "Belgium"]].loc[1926:1938]
    output = output / output.loc[1929] * 100
    long_run = gdp[["France", "United Kingdom"]].loc[1929:2025]
    long_run = long_run / long_run.loc[1929] * 100
    jobless = unemployment[["France", "United Kingdom"]].loc[1926:1938]
    out["gbf-output"] = {
        "type": "tabs",
        "title": "Real GDP and unemployment in France and the United Kingdom",
        "subtitle": "Yearly, 1926 to 1938 and 1929 to 2025; real GDP with 1929 = 100",
        "note": [
            "Real GDP before 1940 is a reconstruction by economic historians and the unemployment rates of the 1930s are estimates, made in different ways in each country, so compare their movement over the years more than their levels.",
            "Belgium left the gold bloc in March 1935, a year and a half before France. The long tab uses a log scale, so equal steps on the axis are equal rates of growth.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1926 to 1938",
                line(
                    "Real GDP",
                    output,
                    {"France": "France", "United Kingdom": "United Kingdom", "Belgium": "Belgium"},
                    "number",
                    1,
                    markers=markers(("1931", "Britain leaves gold"), ("1935", "Belgium leaves"), ("1936", "France leaves")),
                ),
            ),
            tab(
                "Unemployment",
                line(
                    "Unemployment rate",
                    jobless,
                    {"France": "France", "United Kingdom": "United Kingdom"},
                    "percent",
                    markers=markers(("1931", "Britain leaves gold"), ("1936", "France leaves")),
                ),
            ),
            tab(
                "1929 to 2025",
                line(
                    "Real GDP",
                    long_run,
                    {"France": "France", "United Kingdom": "United Kingdom"},
                    "number",
                    1,
                    log=True,
                    markers=markers(("1936", "France leaves gold"), ("1945", "End of the war")),
                ),
            ),
        ],
    }

    # 4. French consumer price inflation, 1920 to 1939
    french = pd.DataFrame({"France": inflation["France"], "United Kingdom": inflation["United Kingdom"]}).loc[1920:1939]
    out["gbf-inflation"] = {
        **line(
            "Consumer price inflation in France and the United Kingdom",
            french,
            {"France": "France", "United Kingdom": "United Kingdom"},
            "percent",
            kind="bar",
            markers=markers(("1926", "Franc crisis"), ("1936", "Popular Front")),
        ),
        "subtitle": "Change in consumer prices from the year before, yearly, 1920 to 1939",
        "note": [
            "Yearly averages: the devaluation of October 1936 and the wage rises of June that year show up mostly in 1937.",
        ],
        "source": GMD,
    }

    # 5. Then and now: Greece in the euro and Iceland with the krona, from 2007, next to France and the UK from 1929
    def window(series, start, length=9):
        part = series.loc[start : start + length - 1]
        part = part / part.loc[start] * 100
        part.index = [f"Year {i}" for i in range(len(part))]
        return part

    euro = pd.DataFrame({"a": window(gdp["Greece"], 2007), "b": window(gdp["Iceland"], 2007)})
    gold = pd.DataFrame({"a": window(gdp["France"], 1929), "b": window(gdp["United Kingdom"], 1929)})
    jobs = unemployment[["Greece", "Iceland"]].loc[2006:2015]
    out["gbf-greece"] = {
        "type": "tabs",
        "title": "Real GDP when a country keeps its fixed rate and when it lets go",
        "subtitle": "Yearly, by years from 2007 and from 1929 (year 0 = 100), nine years each; unemployment 2006 to 2015",
        "note": [
            "Year 0 is the last year before each slump: 2007 for Greece and Iceland, 1929 for France and the United Kingdom. Year 8 is 2015 and 1937.",
            "The Icelandic krona bought about half as many US dollars in 2009 as in 2007, while Greece kept the euro throughout.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Greece and Iceland",
                line(
                    "Real GDP of Greece and Iceland from 2007",
                    euro,
                    {"a": "Greece (euro)", "b": "Iceland (krona)"},
                    "number",
                    1,
                    xname="Years from 2007",
                ),
            ),
            tab(
                "France and the UK",
                line(
                    "Real GDP of France and the United Kingdom from 1929",
                    gold,
                    {"a": "France (gold)", "b": "United Kingdom (left gold in 1931)"},
                    "number",
                    1,
                    xname="Years from 1929",
                ),
            ),
            tab(
                "Unemployment",
                line(
                    "Unemployment rate in Greece and Iceland",
                    jobs,
                    {"Greece": "Greece", "Iceland": "Iceland"},
                    "percent",
                    markers=markers(("2008", "Krona falls"), ("2010", "First Greek bailout")),
                ),
            ),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

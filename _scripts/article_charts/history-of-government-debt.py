"""The charts of /articles/history-of-government-debt.

Writes assets/data/article-charts/history-of-government-debt.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/history-of-government-debt.py
"""

import json
import logging
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "history-of-government-debt"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD_SOURCE = "Global Macro Database"
UK, US = "United Kingdom", "United States"

# the first and the last year of the wars in which the United Kingdom borrowed most
WARS = {
    "War of the Spanish Succession": (1702, 1713),
    "War of the Austrian Succession": (1740, 1748),
    "Seven Years' War": (1756, 1763),
    "American War of Independence": (1775, 1783),
    "French Revolutionary and Napoleonic Wars": (1793, 1815),
    "First World War": (1914, 1918),
    "Second World War": (1939, 1945),
}


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=1, area=False, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def britain() -> pd.DataFrame:
    """The public debt, GDP and prices of the United Kingdom per year, 1700 to 2016."""
    economics = Economics(start_date="1086-01-01", end_date="2016-12-31")
    data = economics.get_millennium_of_macroeconomic_data(
        series=[
            "UK Public sector debt",
            "UK Public sector debt (as a % of nominal GDP: measure 1)",
            "Nominal UK GDP at market prices (£mn)",
            "GDP deflator at market prices",
        ]
    ).astype(float)
    data.index = data.index.astype(str)
    data.columns = ["Debt", "Debt to GDP", "Nominal GDP", "Deflator"]
    data = data.loc["1700":"2016"].copy()
    data["Real GDP"] = data["Nominal GDP"] / data["Deflator"]

    data["War"] = False
    for first, last in WARS.values():
        data.loc[str(first):str(last), "War"] = True
    change = data["Debt to GDP"].diff().fillna(0)
    data["War years"] = change.where(data["War"], 0).cumsum()
    data["Peace years"] = change.where(~data["War"], 0).cumsum()
    return data


def macro(end: str = "2024-12-31") -> dict:
    """Central government debt, GDP and prices of the United Kingdom and the United States per year."""
    economics = Economics(start_date="1780-01-01", end_date=end)
    countries = [UK, US]
    data = {
        "Debt to GDP": economics.get_government_debt_to_gdp_ratio(countries=countries, level="central"),
        "Debt": economics.get_government_debt(countries=countries, level="central"),
        "Nominal GDP": economics.get_gross_domestic_product(countries=countries),
        "Real GDP": economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True),
        "Deflator": economics.get_gross_domestic_product_deflator(countries=countries),
    }
    out = {}
    for country in countries:
        frame = pd.DataFrame({name: series[country] for name, series in data.items()}).astype(float)
        frame.index = frame.index.astype(str)
        out[country] = frame
    return out


def split(frame: pd.DataFrame, first: str, last: str) -> dict:
    """How the debt, output and prices changed between two years, and their shares of the change in the ratio in logs."""
    change = frame.loc[last, ["Debt", "Nominal GDP", "Real GDP", "Deflator"]] / frame.loc[first, ["Debt", "Nominal GDP", "Real GDP", "Deflator"]]
    fall = np.log(change["Nominal GDP"]) - np.log(change["Debt"])
    years = int(last) - int(first)
    return {
        "ratio": (round(frame.loc[first, "Debt to GDP"], 4), round(frame.loc[last, "Debt to GDP"], 4)),
        "times": change.round(3).to_dict(),
        "yearly": (change ** (1 / years) - 1).round(4).to_dict(),
        "share output": round(np.log(change["Real GDP"]) / fall, 3),
        "share prices": round(np.log(change["Deflator"]) / fall, 3),
        "share debt": round(-np.log(change["Debt"]) / fall, 3),
        "ratio without inflation": round(frame.loc[last, "Debt"] / (frame.loc[first, "Nominal GDP"] * change["Real GDP"]), 4),
    }


def charts() -> dict:
    uk = britain()
    gmd = macro()
    us = gmd[US].loc["1790":"2024"]
    out = {}

    out["dh-uk"] = {
        "type": "tabs",
        "title": "Public debt of the United Kingdom",
        "subtitle": "Public sector debt as a share of nominal GDP, yearly, 1700 to 2016; and the sum of the yearly changes in that share since 1700, in percentage points of GDP, for the 73 war years and the 243 other years",
        "note": [
            "War years are the calendar years of seven wars: the War of the Spanish Succession (1702 to 1713), the War of the Austrian Succession (1740 to 1748), the Seven Years' War (1756 to 1763), the American War of Independence (1775 to 1783), the French Revolutionary and Napoleonic Wars (1793 to 1815), the First World War (1914 to 1918) and the Second World War (1939 to 1945). Smaller wars, such as the Crimean War and the Boer War, count as peace.",
            "The debt is at face value and the ratio is the dataset's first measure. After each of the two longest wars the ratio went on rising in peacetime because prices fell, to 194% in 1822 and 186% in 1923.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Share of GDP", line("Public debt of the United Kingdom as a share of GDP", uk, {"Debt to GDP": "Debt to GDP"}, "percent", 4, area=True)),
            tab("War and peace", line("Change in the debt ratio of the United Kingdom in war years and in peace years", uk, {"War years": "War years", "Peace years": "Peace years"}, "percent", 4)),
        ],
    }

    index = uk[["Debt", "Nominal GDP", "Real GDP", "Deflator"]]
    index = index / index.loc["1700"] * 100
    out["dh-growth"] = {
        "type": "tabs",
        "title": "Debt, output and prices in the United Kingdom",
        "subtitle": "Public sector debt and nominal GDP, and nominal GDP split into output at constant prices and the GDP deflator, as an index with 1700 = 100 on a logarithmic scale, yearly, 1700 to 2016",
        "note": [
            "Output at constant prices is nominal GDP divided by the GDP deflator, so that it covers the same borders as the debt ratio. GDP before 1870 is reconstructed from output per sector.",
            "Between 1822 and 1913 the deflator fell 10.1%. Between 1946 and 1990 it became 20 times as high.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Debt and GDP", line("Public debt and nominal GDP of the United Kingdom", index, {"Nominal GDP": "Nominal GDP", "Debt": "Debt"}, "number", 1, log=True)),
            tab("Output and prices", line("Real GDP and the GDP deflator of the United Kingdom", index, {"Real GDP": "Real GDP", "Deflator": "GDP deflator"}, "number", 1, log=True)),
        ],
    }

    out["dh-us"] = {
        **line("Federal debt of the United States as a share of GDP", us, {"Debt to GDP": "Debt to GDP"}, "percent", 4, area=True),
        "subtitle": "Central government debt as a share of nominal GDP, yearly, 1790 to 2024",
        "note": [
            "The series is the central government debt of the Global Macro Database, which is the federal government without the states and municipalities. Its level differs from the debt held by the public in the US budget documents, which leaves out the debt held by federal trust funds.",
            "The federal budget year ended in June until 1976, so the last months of a war fall in the year after it: the ratio was highest in 1919 after the First World War and in 1946 after the Second.",
        ],
        "source": GMD_SOURCE,
    }

    both = pd.DataFrame({UK: gmd[UK]["Debt to GDP"], US: gmd[US]["Debt to GDP"]}).loc["1990":"2024"]
    # where it stands: the same series up to 2025, the latest year the data has (the United Kingdom's ends in 2024)
    latest = macro("2025-12-31")
    both_latest = pd.DataFrame({UK: latest[UK]["Debt to GDP"], US: latest[US]["Debt to GDP"]}).loc["1990":"2025"]
    # the two lines end close together, so the legend names them
    then_now_tabs = [
        tab("1990 to 2024", line("Central government debt as a share of GDP", both, {UK: UK, US: US}, "percent", 4, directLabels=False)),
        tab("1990 to 2025", line("Central government debt as a share of GDP", both_latest, {UK: UK, US: US}, "percent", 4, directLabels=False)),
    ]
    for country in (UK, US):
        later = gmd[country][["Debt", "Real GDP", "Deflator"]]
        later = (later / later.loc["2007"] * 100).loc["2007":"2024"]
        then_now_tabs.append(tab(country, line(f"Central government debt, real GDP and the GDP deflator of the {country}", later, {"Debt": "Debt", "Deflator": "GDP deflator", "Real GDP": "Real GDP"}, "number", 1)))
    out["dh-then-now"] = {
        "type": "tabs",
        "title": "Government debt of the United Kingdom and the United States",
        "subtitle": "Central government debt as a share of nominal GDP, yearly, 1990 to 2024 and 1990 to 2025 (the United Kingdom to 2024); and the debt, real GDP and the GDP deflator of each country as an index with 2007 = 100, yearly, 2007 to 2024",
        "note": [
            "Both lines are the central government debt of the Global Macro Database. For the United Kingdom its level is higher than the public sector debt of the Bank of England's dataset in the other charts, which was 36.7% of GDP in 2007 against 42.2% here.",
            "2007 is the last year before the banking crisis of 2008. The years to 2024 also hold the pandemic of 2020.",
            "In the 1990 to 2025 tab the line of the United Kingdom ends in 2024, the last year with central government debt in the data.",
        ],
        "source": GMD_SOURCE,
        "tabs": then_now_tabs,
    }
    return out


def stats() -> None:
    """The numbers of the article."""
    uk = britain()
    gmd = macro()
    ratio = uk["Debt to GDP"]
    print("UK", ratio.loc[["1700", "1822", "1913", "1923", "1946", "1990", "2007", "2016"]].round(4).to_dict(), "max", ratio.idxmax(), "min", ratio.idxmin(), ratio.min())
    for name, (first, last) in WARS.items():
        print(name, last - first + 1, round(ratio[str(first - 1)], 4), round(ratio[str(last)], 4), round(ratio[str(last)] - ratio[str(first - 1)], 4))
    print("war years", int(uk["War"].sum()), "of", len(uk) - 1, "war", round(uk["War years"].iloc[-1], 4), "peace", round(uk["Peace years"].iloc[-1], 4))
    print("peace line", uk["Peace years"].loc[["1792", "1913", "1938", "2007", "2016"]].round(4).to_dict(), "war line", uk["War years"].loc[["1815", "1918"]].round(4).to_dict())
    change = ratio.diff()
    print("rising years in war", int((change[uk["War"]] > 0).sum()), "in peace", int((change[~uk["War"]] > 0).sum()))
    print("peace gaps", {f"{a} to {b}": round(ratio[b] - ratio[a], 4) for a, b in [("1713", "1739"), ("1748", "1755"), ("1763", "1774"), ("1783", "1792"), ("1815", "1913"), ("1918", "1938"), ("1945", "2007"), ("1701", "1792")]})
    for first, last in [("1822", "1913"), ("1946", "1990"), ("1815", "1822"), ("1700", "1913"), ("1913", "2016")]:
        print("UK", first, last, split(uk, first, last))
    print("debt in pounds", uk["Debt"].loc[["1700", "1815", "1822", "1913", "1919", "1946", "1990"]].round(1).to_dict())
    us = gmd[US]["Debt to GDP"].loc["1790":"2024"]
    print("US", us.loc[["1790", "1811", "1816", "1834", "1835", "1860", "1866", "1869", "1916", "1919", "1929", "1939", "1940", "1946", "1974", "1993", "2001", "2007", "2024"]].round(4).to_dict(), "max", us.idxmax())
    for country in (UK, US):
        frame = gmd[country]
        print(country, split(frame, "2007", "2024"), "highest", frame["Debt to GDP"].loc["2007":"2024"].idxmax(), round(frame["Debt to GDP"].loc["2007":"2024"].max(), 4),
              "rising years", int((frame["Debt to GDP"].diff().loc["2008":"2024"] > 0).sum()), "1990", round(frame["Debt to GDP"]["1990"], 4))
    latest = macro("2025-12-31")
    print("2025", {country: round(latest[country]["Debt to GDP"].get("2025", float("nan")), 4) for country in (UK, US)})
    print("US", split(gmd[US], "1946", "1974"))


def main() -> None:
    if "--stats" in sys.argv:
        stats()
        return
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

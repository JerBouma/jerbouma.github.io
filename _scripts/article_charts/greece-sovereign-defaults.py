"""The charts of /articles/greece-sovereign-defaults.

Writes assets/data/article-charts/greece-sovereign-defaults.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/greece-sovereign-defaults.py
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

SLUG = "greece-sovereign-defaults"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"

# the first and last year of each default on foreign debt, from the data of Reinhart and Rogoff (2009)
SPELLS = [(1826, 1878), (1894, 1897), (1932, 1964), (2012, 2012)]
INDEPENDENCE = 1829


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


def years(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def default_years() -> pd.DataFrame:
    """Per year from independence to 2012: in default or not, the running count and the running share."""
    index = range(INDEPENDENCE, 2013)
    in_default = pd.Series([int(any(first <= year <= last for first, last in SPELLS)) for year in index], index=index)
    frame = pd.DataFrame({"In default": in_default, "Years in default": in_default.cumsum()})
    frame["Years since independence"] = range(1, len(frame) + 1)
    frame["Share"] = frame["Years in default"] / frame["Years since independence"]
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    economics = Economics(start_date="1800-01-01", end_date="2025-12-31")
    out = {}

    spells = default_years()
    out["gr-years"] = {
        "type": "tabs",
        "title": "Greece's years in default",
        "subtitle": "Years in default on foreign debt since independence in 1829: the running count against the years passed, and the count as a share of those years, yearly, 1829 to 2012",
        "note": [
            "The years in default on foreign debt are 1826 to 1878, 1894 to 1897, 1932 to 1964 and 2012, from the data of Reinhart and Rogoff. Their tables date the default of December 1893 in 1893, and their yearly data starts it in 1894.",
            "The count starts in 1829, the year Reinhart and Rogoff use for independence, when the default of 1826 was already three years old. Where the line of the years in default is flat, Greece was paying its creditors.",
        ],
        "source": "Reinhart and Rogoff, This Time Is Different (2009), data on external default, and own calculation",
        "tabs": [
            tab("Years in default", line("Greece's years in default against the years since independence", spells, {"Years since independence": "Years since 1829", "Years in default": "Years in default"}, "amount", 0)),
            tab("Share of years", line("Share of the years since independence that Greece spent in default", spells, {"Share": "Share of years in default"}, "percent", 4, area=True)),
        ],
    }

    fiscal = pd.DataFrame(
        {
            "Debt to GDP": economics.get_government_debt_to_gdp_ratio()["Greece"],
            "Balance": economics.get_government_deficit_to_gdp_ratio()["Greece"],
            "Revenue": economics.get_government_revenue_to_gdp_ratio()["Greece"],
            "Spending": economics.get_government_expenditure_to_gdp_ratio()["Greece"],
        }
    )
    fiscal = years(fiscal)
    early = fiscal.loc["1848":"1939"]
    out["gr-debt"] = {
        "type": "tabs",
        "title": "Government debt and budget of Greece",
        "subtitle": "Government debt as a share of GDP, yearly, 1848 to 1939; the budget balance and government revenue and spending as a share of GDP, yearly, 1880 to 1913",
        "note": [
            "The debt includes the unpaid loans of 1824, 1825 and 1833 with their arrears. GDP for the 19th century is a reconstruction, so read the ratio for its size and direction and not to the percentage point. The years 1914 to 1918 are missing.",
            "The database combines several historical sources, and the series has breaks where they meet: the fall of 1884 to 1886 and the jump of 1927 are in part changes of source.",
            "The spending of 1898 includes the war indemnity that Greece paid to the Ottoman Empire.",
        ],
        "source": GMD,
        "tabs": [
            tab("Debt to GDP", line("Government debt of Greece as a share of GDP", early, {"Debt to GDP": "Debt to GDP"}, "percent", 4, area=True)),
            tab("Budget balance", line("Budget balance of the Greek government as a share of GDP", fiscal.loc["1880":"1913"], {"Balance": "Budget balance"}, "percent", 4, kind="bar")),
            tab("Revenue and spending", line("Revenue and spending of the Greek government as a share of GDP", fiscal.loc["1880":"1913"], {"Spending": "Spending", "Revenue": "Revenue"}, "percent", 4)),
        ],
    }

    crises = years(economics.get_sovereign_debt_crisis()).loc["1800":"2012"]
    crises = crises.loc[:, crises.notna().all()]
    count = crises.sum().astype(int).sort_values(ascending=False, kind="stable")
    shown = count[(count >= 6) | (count.index == "Greece")]
    out["gr-countries"] = {
        "type": "hbar",
        "title": "Sovereign debt crises by country",
        "subtitle": "Number of sovereign debt crises that started between 1800 and 2012, for the countries with six or more and for Greece",
        "note": [
            "The database marks the first year of a sovereign debt crisis and not how long it lasts, and counts a new crisis only when the three years before it had none. It takes the dates from Laeven and Valencia from 1970 and from Reinhart and Rogoff before that, and follows 63 countries over the whole period from 1800 to 2012.",
            "For Greece it marks 1826, 1894, 1932 and 2012. The defaults of 1843 and 1860 fall inside the default that began in 1826 and are not counted separately.",
        ],
        "source": GMD,
        "x": list(shown.index),
        "series": [{"name": "Sovereign debt crises", "data": [int(v) for v in shown]}],
        "format": "amount",
        "highlight": list(shown.index).index("Greece"),
    }

    modern = fiscal.loc["2000":"2018"]
    debt = years(economics.get_government_debt()[["Greece"]])["Greece"].loc["2000":"2018"] / 1000
    gdp = years(economics.get_gross_domestic_product()[["Greece"]])["Greece"].loc["2000":"2018"] / 1000
    levels = pd.DataFrame({"Debt": debt, "GDP": gdp})
    yields = years(economics.get_long_term_interest_rate()[["Greece"]]).loc["2008-01":"2018-12"]
    out["gr-then-now"] = {
        "type": "tabs",
        "title": "Greece's debt around the restructuring of 2012",
        "subtitle": "Government debt as a share of GDP, yearly, 2000 to 2018 and 2000 to 2025; government debt and GDP in billions of euros, yearly, 2000 to 2018; the yield on 10-year government bonds, monthly, January 2008 to December 2018",
        "note": [
            "The debt is the gross debt of the general government at the end of the year. In 2012 private holders gave up about €107 billion, while the government borrowed from the euro area and the IMF to pay for the exchange and to recapitalise the banks, so the debt fell by less.",
            "The yield is the monthly average for bonds of about ten years. No yield is published for July 2015, when the Athens exchange was closed.",
        ],
        "source": GMD + "; OECD, long-term interest rates",
        "tabs": [
            tab("2000 to 2018", line("Government debt of Greece as a share of GDP", modern, {"Debt to GDP": "Debt to GDP"}, "percent", 4, area=True)),
            tab("2000 to 2025", line("Government debt of Greece as a share of GDP, 2000 to 2025", fiscal.loc["2000":"2025"], {"Debt to GDP": "Debt to GDP"}, "percent", 4, area=True)),
            tab("Debt and GDP", line("Government debt and GDP of Greece in billions of euros", levels, {"Debt": "Government debt", "GDP": "GDP"}, "number", 1)),
            tab("Bond yield", line("Yield on 10-year Greek government bonds", yields, {"Greece": "10-year yield"}, "percent", 4)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

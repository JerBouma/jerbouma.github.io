"""The charts of /articles/lebanon-collapse-2019.

Writes assets/data/article-charts/lebanon-collapse-2019.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (the Global Macro Database's
yearly series), which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/lebanon-collapse-2019.py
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

SLUG = "lebanon-collapse-2019"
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
    if extra.pop("area", False):
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def as_text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    economics = Economics(start_date="2000-01-01", end_date="2025-12-31")
    out = {}

    # 1. Current account balance and government debt of Lebanon, 2000 to 2019
    # (both stop in 2019: from 2020 they are converted at an official rate the pound no longer traded at)
    current = as_text(economics.get_current_account_balance_to_gdp_ratio(countries=["Lebanon"]))
    debt = as_text(economics.get_government_debt_to_gdp_ratio(countries=["Lebanon"]))
    out["lbc-deficit"] = {
        "type": "tabs",
        "title": "Lebanon's current account and government debt",
        "subtitle": "Both as a share of GDP, yearly, 2000 to 2019",
        "note": [
            "The current account is what the country earned abroad from exports, income and transfers minus what it spent abroad on imports and income paid out. A deficit of a fifth of GDP has to be paid for with money coming in from abroad, in Lebanon mostly deposits at its banks.",
            "Government debt is the gross debt of the general government at the end of each year, in pounds and in dollars, as a share of that year's GDP at the official exchange rate.",
        ],
        "source": GMD,
        "tabs": [
            tab("Current account", line("Current account balance", current.loc["2000":"2019"], {"Lebanon": "Current account balance"}, "percent", kind="bar")),
            tab("Government debt", line("Government debt", debt.loc["2000":"2019"], {"Lebanon": "Government debt"}, "percent", area=True)),
        ],
    }

    # 2. The official exchange rate, inflation and the purchasing power of the pound
    rate = as_text(economics.get_exchange_rates(countries=["Lebanon"], period="yearly"))
    inflation = as_text(economics.get_inflation_rate(countries=["Lebanon"], period="yearly"))
    later = Economics(start_date="2018-01-01", end_date="2025-12-31")
    power = as_text(later.get_purchasing_power(countries=["Lebanon"], period="yearly"))
    events = markers(("2019", "Banks close"), ("2020", "Default"))
    out["lbc-pound"] = {
        "type": "tabs",
        "title": "The Lebanese pound and prices",
        "subtitle": "Official pounds per US dollar, yearly change in consumer prices and what 100 pounds of 2018 bought",
        "note": [
            "The exchange rate is the official rate, the yearly average. It stayed at 1,507.5 pounds per dollar until 2022 while the pound traded far lower in the street; the official rate moved to 15,000 in February 2023 and was 89,500, close to the market rate, through 2024 and 2025. The scale is logarithmic.",
            "Inflation is the change in the average level of consumer prices over each year, against the year before; 100% means prices doubled in a year. Purchasing power is what 100 pounds bought in each year at the average prices of 2018.",
        ],
        "source": GMD,
        "tabs": [
            tab("Pounds per dollar", line("Official pounds per US dollar", rate.loc["2015":"2025"], {"Lebanon": "Pounds per dollar"}, "number", 1, log=True, markers=events)),
            tab("Inflation, 2015 to 2023", line("Inflation", inflation.loc["2015":"2023"], {"Lebanon": "Inflation"}, "percent", kind="bar", markers=events)),
            tab("Inflation, 2015 to 2025", line("Inflation", inflation.loc["2015":"2025"], {"Lebanon": "Inflation"}, "percent", kind="bar", markers=events)),
            tab("Purchasing power", line("What 100 pounds of 2018 bought", power.loc["2018":"2025"], {"Lebanon": "Purchasing power"}, "number", 1, markers=events)),
        ],
    }

    # 3. Real GDP of Lebanon, 2018 = 100
    gdp = as_text(economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Lebanon"]))
    output = gdp / gdp.loc["2018"] * 100
    yearly = markers(("2019", "Banks close"), ("2020", "Default, port blast"), ("2024", "War"))
    out["lbc-gdp"] = {
        **line("Real GDP of Lebanon", output.loc["2010":"2024"], {"Lebanon": "Real GDP"}, "number", 1, markers=yearly),
        "subtitle": "Total output at constant prices, yearly, 2010 to 2024, 2018 = 100",
        "note": [
            "Real GDP is the total output of the economy at constant prices, not output per person. The data runs to 2024.",
            "The fall of 2024 includes the war between Israel and Hezbollah from September to November 2024.",
        ],
        "source": GMD,
    }

    # 4. Lebanon from 2019 and Sri Lanka from 2022, by years from the start of the crisis
    both = as_text(economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Lebanon", "Sri Lanka"]))
    prices = as_text(economics.get_inflation_rate(countries=["Lebanon", "Sri Lanka"], period="yearly"))
    lebanon = both.loc["2018":"2022", "Lebanon"] / both.loc["2018", "Lebanon"] * 100
    sri_lanka = both.loc["2021":"2025", "Sri Lanka"] / both.loc["2021", "Sri Lanka"] * 100
    side = pd.DataFrame(index=[str(y) for y in range(5)])
    side["Lebanon"] = pd.Series(lebanon.values, index=[str(y) for y in range(len(lebanon))])
    side["Sri Lanka"] = pd.Series(sri_lanka.values, index=[str(y) for y in range(len(sri_lanka))])
    lebanon_prices = prices.loc["2018":"2022", "Lebanon"]
    sri_lanka_prices = prices.loc["2021":"2025", "Sri Lanka"]
    rates = pd.DataFrame(index=side.index)
    rates["Lebanon"] = pd.Series(lebanon_prices.values, index=[str(y) for y in range(len(lebanon_prices))])
    rates["Sri Lanka"] = pd.Series(sri_lanka_prices.values, index=[str(y) for y in range(len(sri_lanka_prices))])
    names = {"Lebanon": "Lebanon from 2018", "Sri Lanka": "Sri Lanka from 2021"}
    out["lbc-srilanka"] = {
        "type": "tabs",
        "title": "Real GDP and inflation in Lebanon and Sri Lanka",
        "subtitle": "Yearly, by years from the year before the crisis: Lebanon 2018 to 2022, Sri Lanka 2021 to 2025",
        "note": [
            "Year 0 is the last year before the crisis: 2018 for Lebanon, whose banks closed in October 2019 and which defaulted in March 2020, and 2021 for Sri Lanka, which stopped paying its foreign debt in April 2022.",
            "Real GDP is total output at constant prices with year 0 = 100. Inflation is the change in consumer prices over each year.",
        ],
        "source": GMD,
        "tabs": [
            tab("Real GDP", {**line("Real GDP, year 0 = 100", side, names, "number", 1), "xname": "Years from the year before the crisis"}),
            tab("Inflation", {**line("Inflation", rates, names, "percent"), "xname": "Years from the year before the crisis"}),
        ],
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

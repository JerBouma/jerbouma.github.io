"""The charts of /articles/sri-lanka-default-2022.

Writes assets/data/article-charts/sri-lanka-default-2022.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: reserves from the World Bank,
the daily rupee from the BIS, monthly consumer prices from the BIS and real GDP from the
Global Macro Database. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sri-lanka-default-2022.py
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

SLUG = "sri-lanka-default-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

WORLD_BANK = "World Bank, World Development Indicators (from the IMF's International Financial Statistics)"
BIS_FX = "Bank for International Settlements, US dollar exchange rates (daily)"
BIS_CPI = "Bank for International Settlements, consumer prices"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"

# months in which the BIS series of Sri Lanka's consumer prices falls far below the
# published rates (a break in the series), left out of the chart
BREAK = pd.period_range("2024-09", "2025-08", freq="M").astype(str)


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
    out = {}

    # 1. Foreign reserves of Sri Lanka, 2015 to 2024
    economics = Economics(start_date="2015-01-01", end_date="2025-12-31")
    reserves = as_text(economics.get_foreign_exchange_reserves(countries=["Sri Lanka"])) / 1000
    cover = as_text(economics.get_reserves_import_cover(countries=["Sri Lanka"]))
    yearly = markers(("2020", "Pandemic"), ("2022", "Default"))
    out["sld-reserves"] = {
        "type": "tabs",
        "title": "Sri Lanka's foreign reserves",
        "subtitle": "Total reserves including gold at the end of each year, 2015 to 2024",
        "note": [
            "Total reserves are the foreign currency, gold, special drawing rights and IMF position of the central bank at the end of each year, in billions of US dollars. The data runs to 2024.",
            "The total includes gold and a swap line with the People's Bank of China worth more than $1 billion that could not be used to pay debts in dollars. In May 2022 the finance minister told parliament that the reserves Sri Lanka could actually use were below $50 million.",
            "Months of imports is how many months of the year's imports of goods and services the reserves could have paid for.",
        ],
        "source": WORLD_BANK,
        "tabs": [
            tab("Billions of dollars", line("Total reserves, billions of US dollars", reserves.loc["2015":"2024"], {"Sri Lanka": "Total reserves"}, "number", 2, kind="bar", markers=yearly)),
            tab("Months of imports", line("Reserves in months of imports", cover.loc["2015":"2024"], {"Sri Lanka": "Months of imports"}, "number", 2, area=True, markers=yearly)),
        ],
    }

    # 2. Rupees per US dollar, daily
    rupee = economics.get_exchange_rates(countries=["Sri Lanka"], period="daily")
    rupee.index = pd.to_datetime(rupee.index.astype(str)).strftime("%Y-%m-%d")
    events = markers(("2022-03-07", "Rupee let go"), ("2022-04-12", "Payments stop"), ("2023-03-20", "IMF loan"))
    names = {"Sri Lanka": "Rupees per dollar"}
    out["sld-rupee"] = {
        "type": "tabs",
        "title": "Sri Lankan rupees per US dollar",
        "subtitle": "Daily, 2021 to 2023 and 2021 to 2025",
        "note": [
            "The price of one US dollar in rupees on each trading day: a higher line is a weaker rupee. From about 200 to about 360 rupees per dollar, the dollar's price rose by about 80% and the rupee lost about 45% of its value in dollars.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab("2021 to 2023", line("Rupees per US dollar", rupee.loc["2021-01-01":"2023-12-31"], names, "number", 2, markers=events)),
            tab("2021 to 2025", line("Rupees per US dollar", rupee.loc["2021-01-01":"2025-12-31"], names, "number", 2, markers=events)),
        ],
    }

    # 3. Inflation, monthly
    prices = Economics(start_date="2019-01-01", end_date="2025-12-31")
    inflation = as_text(prices.get_inflation_rate(countries=["Sri Lanka", "Ghana"], period="monthly"))
    sri_lanka = inflation[["Sri Lanka"]].copy()
    sri_lanka.loc[sri_lanka.index.isin(BREAK), "Sri Lanka"] = np.nan
    monthly = markers(("2021-04", "Fertiliser ban"), ("2022-03", "Rupee let go"), ("2023-03", "IMF loan"))
    names = {"Sri Lanka": "Inflation"}
    out["sld-inflation"] = {
        "type": "tabs",
        "title": "Inflation in Sri Lanka",
        "subtitle": "Change in consumer prices against the same month a year earlier, monthly, 2019 to 2023 and 2019 to 2025",
        "note": [
            "Inflation here is the change in consumer prices over the last twelve months, in the consumer price series the BIS collects for Sri Lanka. A yearly average of the same prices is lower, about 45% for 2022, because the peak came late in the year.",
            "From September 2024 to August 2025 the BIS series falls to between -6% and -10%, far below the published rates of the Colombo consumer price index, which were at their lowest -4.2% in February 2025. Those twelve months are left out of the longer tab.",
        ],
        "source": BIS_CPI,
        "tabs": [
            tab("2019 to 2023", line("Inflation", sri_lanka.loc["2019-01":"2023-12"], names, "percent", area=True, markers=monthly)),
            tab("2019 to 2025", line("Inflation", sri_lanka.loc["2019-01":"2025-12"], names, "percent", area=True, markers=monthly)),
        ],
    }

    # 4. Real GDP of Sri Lanka, 2021 = 100
    gdp = as_text(economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Sri Lanka", "Ghana"]))
    output = gdp / gdp.loc["2021"] * 100
    out["sld-gdp"] = {
        **line("Real GDP of Sri Lanka", output.loc["2015":"2025", ["Sri Lanka"]], {"Sri Lanka": "Real GDP"}, "number", 1, area=True, markers=markers(("2020", "Pandemic"), ("2022", "Default"), ("2023", "IMF loan"))),
        "subtitle": "Total output at constant prices, yearly, 2015 to 2025, 2021 = 100",
        "note": [
            "Real GDP is the total output of the economy at constant prices, not output per person. 2021, the last year before the default, is set to 100.",
        ],
        "source": GMD,
    }

    # 5. Sri Lanka from April 2022 and Ghana from December 2022, by months from the payment stop
    months = range(25)
    side = pd.DataFrame(index=[str(m) for m in months])
    side["Sri Lanka"] = inflation.loc["2022-04":"2024-04", "Sri Lanka"].values
    side["Ghana"] = inflation.loc["2022-12":"2024-12", "Ghana"].values
    years = pd.DataFrame(index=["0", "1", "2", "3"])
    years["Sri Lanka"] = (gdp.loc["2021":"2024", "Sri Lanka"] / gdp.loc["2021", "Sri Lanka"] * 100).values
    years["Ghana"] = (gdp.loc["2022":"2025", "Ghana"] / gdp.loc["2022", "Ghana"] * 100).values
    names = {"Sri Lanka": "Sri Lanka from April 2022", "Ghana": "Ghana from December 2022"}
    out["sld-ghana"] = {
        "type": "tabs",
        "title": "Sri Lanka and Ghana after they stopped paying",
        "subtitle": "Inflation by months from the payment stop, 24 months; real GDP by years, year 0 = 100",
        "note": [
            "Month 0 is the month each government stopped paying most of its foreign debt: April 2022 for Sri Lanka and December 2022 for Ghana. Inflation is the change in consumer prices against the same month a year earlier.",
            "For real GDP, year 0 is the last full year before the payment stop: 2021 for Sri Lanka and 2022 for Ghana, set to 100.",
        ],
        "source": f"{BIS_CPI}; {GMD}",
        "tabs": [
            tab("Inflation", {**line("Inflation", side, {"Sri Lanka": names["Sri Lanka"], "Ghana": names["Ghana"]}, "percent"), "xname": "Months from the payment stop"}),
            tab("Real GDP", {**line("Real GDP, year 0 = 100", years, {"Sri Lanka": "Sri Lanka from 2021", "Ghana": "Ghana from 2022"}, "number", 1), "xname": "Years from the year before the payment stop"}),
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

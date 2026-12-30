"""The charts of /articles/zambia-copper-slump-1975.

Writes assets/data/article-charts/zambia-copper-slump-1975.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the monthly copper price of the
World Bank's Pink Sheet, deflated with US consumer prices, and Zambia's exports, real GDP per
person and government debt from the Global Macro Database. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/zambia-copper-slump-1975.py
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

SLUG = "zambia-copper-slump-1975"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK = "World Bank, Commodity Price Data (The Pink Sheet), deflated with the US consumer price index"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    out = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    out.update(extra)
    return out


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def as_text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    out = {}

    # 1. The real copper price, monthly, 1970 to 1985 and 1970 to 2025
    economics = Economics(start_date="1970-01-01", end_date="2025-12-31")
    copper = as_text(economics.get_commodity_prices(commodity="Copper", deflate_with="United States"))
    slump = markers(("1974-04", "Peak"), ("1975-12", "A third of the peak"))
    out["zcs-copper"] = {
        "type": "tabs",
        "title": "Real price of copper",
        "subtitle": "US dollars per tonne in prices of December 2025, monthly average, 1970 to 1985 and 1970 to 2025",
        "note": [
            "The World Bank's copper price is the London Metal Exchange grade A price, in US dollars per tonne. It is turned into prices of December 2025 with the US consumer price index.",
            "In April 1974 copper cost about $20,500 a tonne in money of December 2025. By December 1975 it was about $6,700, a third of that. In December 2025 it was $11,785, the highest monthly average up to then in dollars of the day, and about 40% below the peak of 1974 after inflation.",
        ],
        "source": PINK,
        "tabs": [
            tab("1970 to 1985", chart("Real price of copper", copper.loc["1970-01":"1985-12"], {"Copper": "Copper"}, "number", 0, markers=slump)),
            tab("1970 to 2025", chart("Real price of copper", copper.loc["1970-01":"2025-12"], {"Copper": "Copper"}, "number", 0, markers=markers(("1974-04", "Peak"), ("2011-02", "Peak of 2011")))),
        ],
    }

    # 2. Zambia's exports: US dollars and share of GDP, yearly, 1964 to 1985
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    exports = as_text(economics.get_exports(countries=["Zambia"], usd=True)).loc["1970":"1985"] / 1000
    share = as_text(economics.get_exports_to_gdp_ratio(countries=["Zambia"])).loc["1970":"1985"]
    events = markers(("1970", "Mines nationalised"), ("1975", "Copper slump"))
    out["zcs-exports"] = {
        "type": "tabs",
        "title": "Exports of Zambia",
        "subtitle": "Exports of goods and services in billions of US dollars of the day and as a share of GDP, yearly, 1970 to 1985",
        "note": [
            "Exports are in US dollars of each year, not adjusted for inflation. In 1974 they were $1.84 billion and in 1975 $1.12 billion, 39% less.",
            "Copper made up most of Zambia's exports through these years, so exports rose and fell with the copper price.",
        ],
        "source": GMD,
        "tabs": [
            tab("US dollars", chart("Exports of Zambia", exports, {"Zambia": "Exports, billions of US dollars"}, "number", 2, kind="bar", markers=events)),
            tab("Share of GDP", chart("Exports of Zambia as a share of GDP", share, {"Zambia": "Exports to GDP"}, "percent", markers=events)),
        ],
    }

    # 3. Real GDP per person, 1974 = 100, 1964 to 2000 and 1964 to 2025
    per_person = as_text(economics.get_real_gross_domestic_product_per_capita(countries=["Zambia"]))
    per_person = per_person / per_person.loc["1974"] * 100
    out["zcs-income"] = {
        "type": "tabs",
        "title": "Real GDP per person in Zambia",
        "subtitle": "Output per person at constant prices, 1974 = 100, yearly, 1964 to 2000 and 1964 to 2025",
        "note": [
            "Real GDP per person is output at constant prices divided by the population. Zambia's population grew by about 3% a year in these decades, so output per person fell even in years when total output was flat.",
            "Output per person was at its lowest in 1994, about 40% below 1974. It first rose above the level of 1974 again in 2013.",
        ],
        "source": GMD,
        "tabs": [
            tab("1964 to 2000", chart("Real GDP per person", per_person.loc["1964":"2000"], {"Zambia": "Real GDP per person"}, "number", 1, markers=markers(("1974", "Copper peak"), ("1994", "Low")))),
            tab("1964 to 2025", chart("Real GDP per person", per_person.loc["1964":"2025"], {"Zambia": "Real GDP per person"}, "number", 1, markers=markers(("1974", "Copper peak"), ("2013", "Back to 1974")))),
        ],
    }

    # 4. Government debt, share of GDP, 1970 to 1995
    debt = as_text(economics.get_government_debt_to_gdp_ratio(countries=["Zambia"])).loc["1970":"1995"]
    out["zcs-debt"] = {
        **chart(
            "Government debt of Zambia",
            debt,
            {"Zambia": "Government debt to GDP"},
            "percent",
            markers=markers(("1976", "IMF loan"), ("1987", "IMF loans stop")),
            area=True,
        ),
        "subtitle": "Government debt as a share of GDP, yearly, 1970 to 1995",
        "note": [
            "Government debt is gross government debt as a share of nominal GDP, in the Global Macro Database's combined series with the widest coverage. A ratio can rise because debt grows or because GDP shrinks: part of the jump of 1975 is GDP measured in money falling with the copper price.",
            "Debt was about half of GDP in 1974 and about equal to GDP by 1977. The jump of 1986 came in the year the kwacha lost more than half its value against the dollar, which raised debt owed in dollars when counted in kwacha.",
        ],
        "source": GMD,
    }

    # 5. Then and Now: the copper peak of February 2011 next to April 1974
    economics = Economics(start_date="1970-01-01", end_date="2025-12-31")
    copper = as_text(economics.get_commodity_prices(commodity="Copper", deflate_with="United States"))["Copper"]

    def from_month(month, length=61):
        part = copper.loc[month:].iloc[:length]
        return pd.Series((part / part.iloc[0] * 100).to_numpy(), index=range(length))

    prices = pd.DataFrame({"1974": from_month("1974-04"), "2011": from_month("2011-02")})
    prices.index = [str(i) for i in prices.index]

    debt = as_text(economics.get_government_debt_to_gdp_ratio(countries=["Zambia"]))["Zambia"]

    def from_year(year, length=13):
        return pd.Series(debt.loc[str(year) : str(year + length - 1)].to_numpy(), index=range(length))

    both = pd.DataFrame({"1974": from_year(1974), "2011": from_year(2011)})
    both.index = [str(i) for i in both.index]
    out["zcs-then"] = {
        "type": "tabs",
        "title": "Two copper slumps in Zambia",
        "subtitle": "Real copper price by months from the peak (peak = 100), April 1974 and February 2011, and Zambia's government debt to GDP by years from the peak year, 1974 to 1986 and 2011 to 2023",
        "note": [
            "Month 0 is April 1974 and February 2011, the peaks of two copper booms. The 1974 price fell to a third of its peak within 20 months, the 2011 price to about 42% of its peak by January 2016, after almost five years.",
            "Zambia's government debt went from 52% of GDP in 1974 to 264% in 1986, and from 21% in 2011 to 140% in 2020, the year Zambia stopped paying on its dollar bonds.",
        ],
        "source": "World Bank, Commodity Price Data (The Pink Sheet); Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)",
        "tabs": [
            tab(
                "Copper price",
                chart(
                    "Real copper price from the peak",
                    prices,
                    {"1974": "From April 1974", "2011": "From February 2011"},
                    "number",
                    1,
                    xname="Months from the peak",
                ),
            ),
            tab(
                "Government debt",
                chart(
                    "Government debt to GDP from the peak year",
                    both,
                    {"1974": "1974 to 1986", "2011": "2011 to 2023"},
                    "percent",
                    xname="Years from the peak year",
                    markers=markers(("9", "Default of 2020"),),
                ),
            ),
        ],
    }

    return out


if __name__ == "__main__":
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")

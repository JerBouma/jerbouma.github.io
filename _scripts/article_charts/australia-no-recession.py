"""The charts of /articles/australia-no-recession.

Writes assets/data/article-charts/australia-no-recession.json and nothing else.
No key needed: quarterly GDP growth and the monthly unemployment rate come from the OECD, yearly
GDP and GDP per person from the Global Macro Database and the commodity prices from the World
Bank's Pink Sheet, all through the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/australia-no-recession.py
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

SLUG = "australia-no-recession"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

OECD_GDP = "OECD, Quarterly national accounts"
OECD_LFS = "OECD, Monthly unemployment rates"
GMD = "Global Macro Database"
WB = "World Bank, Commodity Price Data (The Pink Sheet)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def month(label: str) -> str:
    return pd.Period(label[:7], "M").strftime("%B %Y")


def quarter(label: str) -> str:
    names = {"1": "first", "2": "second", "3": "third", "4": "fourth"}
    return f"the {names[label[-1]]} quarter of {label[:4]}"


def charts() -> dict:
    economics = Economics(start_date="1959-01-01", end_date="2025-12-31")
    out = {}

    # 1. Quarterly real GDP growth, 1980 to 2021 and 1980 to 2025
    growth = economics.get_gross_domestic_product_growth(countries=["Australia"])["Australia"].dropna().astype(float)
    growth.index = growth.index.astype(str)
    run = growth.loc["1991Q3":"2019Q4"]
    falls = run[run < 0]
    level = (1 + growth).cumprod()
    grew = level.loc["2019Q4"] / level.loc["1991Q2"]
    growth_marks = markers(("1991Q1", "1991 recession"), ("2000Q4", "GST"), ("2008Q4", "Global crisis"), ("2020Q2", "Pandemic"))

    def growth_chart(start, end):
        part = growth.loc[start:end]
        return {
            "type": "bar",
            "title": "Quarterly real GDP growth of Australia",
            "x": list(part.index),
            "series": [{"name": "Real GDP growth on the quarter before", "data": values(part)}],
            "format": "percent",
            "markers": growth_marks,
        }

    out["anr-growth"] = {
        "type": "tabs",
        "title": "Quarterly real GDP growth of Australia",
        "subtitle": "Change in real GDP on the quarter before, seasonally adjusted, 1980 to 2021 and 1980 to 2025",
        "note": [
            f"From the third quarter of 1991 to the fourth quarter of 2019 the economy shrank in {len(falls)} of {len(run)} quarters, never two in a row. The largest of those falls was {abs(falls.min()):.1%}, in {quarter(falls.idxmin())}. Over the whole run real GDP grew {grew:.1f} times.",
            f"The last recession before it was in {quarter('1991Q1')} and {quarter('1991Q2')} ({growth.loc['1991Q1']:.1%} and {growth.loc['1991Q2']:.1%}). The fall of {abs(growth.loc['2020Q2']):.1%} in {quarter('2020Q2')} is the largest since the quarterly data starts in 1960.",
            "Two quarters of falling output in a row is a rule of thumb for a recession, not an official definition. Australia has no committee that dates its recessions.",
        ],
        "source": OECD_GDP,
        "tabs": [
            tab("1980 to 2021", growth_chart("1980Q1", "2021Q4")),
            tab("1980 to 2025", growth_chart("1980Q1", "2025Q4")),
        ],
    }

    # 2. The unemployment rate, monthly, 1978 to 2025
    unemployment = economics.get_unemployment_rate(countries=["Australia"], period="monthly")["Australia"].dropna().astype(float)
    unemployment.index = unemployment.index.astype(str)
    jobs = unemployment.loc["1978-02":"2025-12"]
    nineties = jobs.loc["1990-01":"1994-12"]
    boom = jobs.loc["1995-01":"2019-12"]
    out["anr-jobs"] = {
        "type": "line",
        "title": "Unemployment rate of Australia",
        "subtitle": "Share of the labour force without a job and looking for one, seasonally adjusted, monthly, February 1978 to December 2025",
        "note": [
            f"Unemployment peaked at {nineties.max():.1%} in {month(nineties.idxmax())}, more than a year after output had started to grow again. Its lowest point before the pandemic was {boom.min():.1%}, in {month(boom.idxmin())}.",
            f"It rose to {jobs.loc["2020-01":"2020-12"].max():.1%} in {month(jobs.loc["2020-01":"2020-12"].idxmax())}, fell to {jobs.loc["2021-01":].min():.1%} in {month(jobs.loc["2021-01":].idxmin())} and was {jobs.loc['2025-12']:.1%} in December 2025.",
        ],
        "source": OECD_LFS,
        "x": list(jobs.index),
        "series": [{"name": "Unemployment rate", "data": values(jobs)}],
        "format": "percent",
        "area": True,
        "markers": markers(("1990-11", "Had to have"), ("2008-09", "Lehman"), ("2020-03", "Pandemic")),
    }

    # 3. Iron ore and Australian coal in US dollars of December 2025, monthly, 1990 to 2021 and to 2025
    prices = economics.get_commodity_prices(commodity=["Iron ore cfr spot", "Coal Australian"], deflate_with="United States")
    prices.index = prices.index.astype(str)
    prices = prices.loc["1990-01":"2025-12"].astype(float)
    nominal = economics.get_commodity_prices(commodity=["Iron ore cfr spot", "Coal Australian"])
    nominal.index = nominal.index.astype(str)
    names = {"Iron ore cfr spot": "Iron ore ($ a tonne)", "Coal Australian": "Australian coal ($ a tonne)"}
    before = prices.loc["1992-01":"2002-12"].mean()
    after = prices.loc["2010-01":"2014-12"].mean()

    def price_chart(end):
        part = prices.loc[:end]
        return {
            "type": "line",
            "title": "Iron ore and Australian coal prices",
            "x": list(part.index),
            "series": [{"name": name, "data": values(part[column], 1)} for column, name in names.items()],
            "format": "number",
            "markers": markers(("2003-01", "China's boom"), ("2008-09", "Lehman"), ("2020-03", "Pandemic")),
        }

    out["anr-ore"] = {
        "type": "tabs",
        "title": "Iron ore and Australian coal prices",
        "subtitle": "Monthly average price in US dollars a tonne of December 2025 (deflated with US consumer prices), January 1990 to December 2021 and January 1990 to December 2025",
        "note": [
            f"In dollars of December 2025, iron ore averaged ${before['Iron ore cfr spot']:.0f} a tonne from 1992 to 2002 and ${after['Iron ore cfr spot']:.0f} from 2010 to 2014, about {after['Iron ore cfr spot'] / before['Iron ore cfr spot']:.0f} times as much. Australian coal went from ${before['Coal Australian']:.0f} to ${after['Coal Australian']:.0f}, about {after['Coal Australian'] / before['Coal Australian']:.0f} times.",
            f"In the dollars of each month, iron ore fell from ${nominal.loc['2008-09', 'Iron ore cfr spot']:.0f} a tonne in September 2008 to ${nominal.loc['2008-09':'2009-12', 'Iron ore cfr spot'].min():.0f} in {month(nominal.loc['2008-09':'2009-12', 'Iron ore cfr spot'].idxmin())}, and was back above ${nominal.loc['2010-04', 'Iron ore cfr spot']:.0f} in April 2010. In December 2025 it was ${nominal.loc['2025-12', 'Iron ore cfr spot']:.0f} and Australian coal ${nominal.loc['2025-12', 'Coal Australian']:.0f}.",
            "Iron ore is the price of ore with 62% iron delivered to China, coal the price of thermal coal shipped from Newcastle, New South Wales. Until the late 2000s most iron ore was sold under yearly contracts, so the older prices move in steps.",
        ],
        "source": WB,
        "tabs": [
            tab("1990 to 2021", price_chart("2021-12")),
            tab("1990 to 2025", price_chart("2025-12")),
        ],
    }

    # 4. Then and Now: yearly real GDP growth, in total and per person, 1992 to 2025
    total = economics.get_gross_domestic_product(countries=["Australia"], inflation_adjusted=True, growth=True)["Australia"]
    person = economics.get_real_gross_domestic_product_per_capita(countries=["Australia"], growth=True)["Australia"]
    people = economics.get_population_statistics(countries=["Australia"], growth=True)["Australia"]
    yearly = pd.DataFrame({"Total": total, "Person": person, "People": people}).astype(float)
    yearly.index = yearly.index.astype(str)
    yearly = yearly.loc["1992":"2025"]
    span = yearly.loc["1992":"2019"].mean()
    out["anr-person"] = {
        "type": "bar",
        "title": "Real GDP growth of Australia, in total and per person",
        "subtitle": "Change in real GDP and in real GDP per person on the year before, 1992 to 2025",
        "note": [
            f"From 1992 to 2019 real GDP grew {span['Total']:.1%} a year on average and real GDP per person {span['Person']:.1%}; the population grew {span['People']:.1%} a year.",
            f"In 2023 real GDP grew {yearly.loc['2023', 'Total']:.1%} and real GDP per person fell {abs(yearly.loc['2023', 'Person']):.1%}; in 2024 the figures were {yearly.loc['2024', 'Total']:.1%} and {yearly.loc['2024', 'Person']:.1%}, while the population grew {yearly.loc['2023', 'People']:.1%} and {yearly.loc['2024', 'People']:.1%}. In 2025 real GDP per person grew {yearly.loc['2025', 'Person']:.1%}.",
            "The yearly figures compare the whole year with the year before, so they differ a little from the quarterly growth of the first chart.",
        ],
        "source": GMD,
        "x": list(yearly.index),
        "series": [
            {"name": "Real GDP", "data": values(yearly["Total"])},
            {"name": "Real GDP per person", "data": values(yearly["Person"])},
        ],
        "format": "percent",
        "markers": markers(("2009", "Global crisis"), ("2020", "Pandemic"), ("2023", "Per person")),
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

"""The charts of /articles/uruguay-banking-crisis-2002.

Writes assets/data/article-charts/uruguay-banking-crisis-2002.json and nothing else.
No key needed: yearly GDP, inflation, unemployment, government debt and the crisis years come
from the Global Macro Database, foreign reserves from the World Bank and the daily exchange rate from the Bank for International
Settlements, all through the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/uruguay-banking-crisis-2002.py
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

SLUG = "uruguay-banking-crisis-2002"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS_FX = "Bank for International Settlements, US dollar exchange rates"
RESERVES = "World Bank, total reserves including gold (from the IMF's International Financial Statistics)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def as_text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    economics = Economics(start_date="1950-01-01", end_date="2025-12-31")
    countries = ["Uruguay", "Argentina"]
    out = {}

    # 1. Real GDP of Uruguay and Argentina, 1998 = 100, 1996 to 2007 and 1996 to 2025
    gdp = as_text(economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True))
    gdp = gdp.loc["1996":"2025"]
    rebased = gdp / gdp.loc["1998"] * 100
    person = as_text(economics.get_real_gross_domestic_product_per_capita(countries=["Uruguay"]))["Uruguay"]
    low = rebased["Uruguay"].loc["1998":"2004"].idxmin()
    back = next(year for year in rebased.index if year > "2002" and rebased.loc[year, "Uruguay"] >= 100)
    names = {"Uruguay": "Uruguay", "Argentina": "Argentina"}
    gdp_marks = markers(("1999", "Brazil devalues"), ("2002", "Bank run"))

    def gdp_chart(end):
        part = rebased.loc[:end]
        return {
            "type": "line",
            "title": "Real GDP of Uruguay and Argentina",
            "x": list(part.index),
            "series": [{"name": name, "data": values(part[column], 1)} for column, name in names.items()],
            "format": "number",
            "markers": gdp_marks,
        }

    out["uy2-gdp"] = {
        "type": "tabs",
        "title": "Real GDP of Uruguay and Argentina",
        "subtitle": "Gross domestic product after inflation, 1998 = 100, yearly, 1996 to 2007 and 1996 to 2025",
        "note": [
            f"Uruguay's real GDP fell in each year from 1999 to {low}, to {rebased.loc[low, 'Uruguay']:.0f} in {low} (1998 = 100), a fall of {100 - rebased.loc[low, 'Uruguay']:.0f}%. It was back above the level of 1998 in {back}. Argentina's fell to {rebased['Argentina'].loc['1998':'2004'].min():.0f} in {rebased['Argentina'].loc['1998':'2004'].idxmin()}.",
            f"In 2025 Uruguay's real GDP stood at {rebased.loc['2025', 'Uruguay']:.0f} and Argentina's at {rebased.loc['2025', 'Argentina']:.0f}. Uruguay's real GDP per person was {person.loc['2025'] / person.loc['1998'] - 1:.0%} above 1998, as its population grew only slowly.",
            "The figures for 2025 are early estimates and may be revised.",
        ],
        "source": GMD,
        "tabs": [
            tab("1996 to 2007", gdp_chart("2007")),
            tab("1996 to 2025", gdp_chart("2025")),
        ],
    }

    # 2. Foreign reserves in billions of dollars, 1995 to 2007 and 1995 to 2025
    reserves = as_text(economics.get_foreign_exchange_reserves(countries=["Uruguay"]))["Uruguay"].loc["1995":"2025"] / 1000

    def reserves_chart(end):
        part = reserves.loc[:end]
        return {
            "type": "bar",
            "title": "Foreign reserves of Uruguay",
            "x": list(part.index),
            "series": [{"name": "Reserves ($ billion)", "data": values(part, 2)}],
            "format": "number",
            "markers": markers(("2002", "Bank run")),
        }

    out["uy2-reserves"] = {
        "type": "tabs",
        "title": "Foreign reserves of Uruguay",
        "subtitle": "Total reserves including gold at the end of the year, billions of US dollars, 1995 to 2007 and 1995 to 2025",
        "note": [
            f"Reserves fell from ${reserves.loc['2001']:.1f} billion at the end of 2001 to ${reserves.loc['2002']:.1f} billion at the end of 2002, and were back at ${reserves.loc['2003']:.1f} billion a year later. They were ${reserves.loc['2025']:.1f} billion at the end of 2025.",
            "The figures are for the end of each year. In the IMF's account reserves were down to about $650 million in early August 2002, before the bank holiday ended.",
        ],
        "source": RESERVES,
        "tabs": [
            tab("1995 to 2007", reserves_chart("2007")),
            tab("1995 to 2025", reserves_chart("2025")),
        ],
    }

    # 3. Uruguayan pesos per dollar, daily 2001 to 2003, and month-end 2001 to 2025
    peso = as_text(economics.get_exchange_rates(countries=["Uruguay"], period="daily"))["Uruguay"].dropna()
    crisis = peso.loc["2001-01-01":"2003-12-31"]
    before_day = peso.loc[:"2002-06-19"].index[-1]
    before = peso.loc[before_day]
    peak = crisis.loc["2002-06-20":"2003-12-31"]
    long = peso.loc["2001-01-01":"2025-12-31"]
    long.index = pd.to_datetime(long.index)
    monthly = long.resample("ME").last()
    monthly.index = monthly.index.strftime("%Y-%m")
    last_day = peso.loc[:"2025-12-31"].index[-1]

    out["uy2-peso"] = {
        "type": "tabs",
        "title": "Uruguayan pesos per US dollar",
        "subtitle": "Pesos per dollar, daily from January 2001 to December 2003, and at the end of each month from January 2001 to December 2025",
        "note": [
            f"On {pd.Timestamp(before_day):%d %B %Y}, the last day with a rate before the float, a dollar cost {before:.2f} pesos. From 20 June 2002 the peso floated, and its weakest close of the crisis was {peak.max():.2f} pesos on {pd.Timestamp(peak.idxmax()):%d %B %Y}, {peak.max() / before - 1:.0%} more than before the float. At the end of 2003 a dollar cost {crisis.iloc[-1]:.2f} pesos, against {crisis.iloc[0]:.2f} at the start of 2001.",
            f"On {pd.Timestamp(last_day):%d %B %Y} a dollar cost {peso.loc[last_day]:.2f} pesos.",
            "Until June 2002 the peso was kept within a band against the dollar. From January 2002 the band was 12% wide and moved down at a pace of 33% a year.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab("2001 to 2003", {
                "type": "line",
                "title": "Uruguayan pesos per US dollar",
                "x": list(crisis.index),
                "series": [{"name": "Pesos per dollar", "data": values(crisis, 3)}],
                "format": "number",
                "markers": markers(("2001-12-03", "Corralito"), ("2002-06-20", "Float"), ("2002-07-30", "Bank holiday")),
            }),
            tab("2001 to 2025", {
                "type": "line",
                "title": "Uruguayan pesos per US dollar",
                "x": list(monthly.index),
                "series": [{"name": "Pesos per dollar", "data": values(monthly, 3)}],
                "format": "number",
                "markers": markers(("2002-06", "Float")),
            }),
        ],
    }

    # 4. Unemployment 1990 to 2010, and inflation with the banking crisis years, 1960 to 2025
    unemployment = as_text(economics.get_unemployment_rate(countries=["Uruguay"], period="yearly"))["Uruguay"].loc["1990":"2010"]
    inflation = as_text(economics.get_inflation_rate(countries=["Uruguay"], period="yearly"))["Uruguay"].loc["1960":"2025"]
    banking = as_text(economics.get_banking_crisis(countries=["Uruguay"]))["Uruguay"]
    crisis_years = [year for year, flag in banking.items() if flag == 1 and year >= "1960"]
    out["uy2-people"] = {
        "type": "tabs",
        "title": "Unemployment and inflation in Uruguay",
        "subtitle": "Unemployment rate, yearly, 1990 to 2010, and consumer price inflation, yearly, 1960 to 2025",
        "note": [
            f"Unemployment rose from {unemployment.loc['1998']:.1%} in 1998 to {unemployment.max():.1%} in {unemployment.idxmax()}, and was {unemployment.loc['2007']:.1%} in 2007.",
            f"Inflation fell from {inflation.loc['1990']:.0%} in 1990 to {inflation.loc['2001']:.1%} in 2001, rose to {inflation.loc['2002']:.1%} in 2002 and {inflation.loc['2003']:.1%} in 2003 as the cheaper peso raised import prices, and was {inflation.loc['2025']:.1%} in 2025. Banking crisis years since 1960: {', '.join(crisis_years)}.",
        ],
        "source": GMD,
        "tabs": [
            tab("Unemployment, 1990 to 2010", {
                "type": "line",
                "title": "Unemployment rate of Uruguay",
                "x": list(unemployment.index),
                "series": [{"name": "Unemployment rate", "data": values(unemployment)}],
                "format": "percent",
                "area": True,
                "markers": markers(("2002", "Bank run")),
            }),
            tab("Inflation, 1960 to 2025", {
                "type": "line",
                "title": "Consumer price inflation in Uruguay",
                "x": list(inflation.index),
                "series": [{"name": "Inflation", "data": values(inflation)}],
                "format": "percent",
                "area": True,
                "markers": markers(*[(year, "Banking crisis") for year in crisis_years]),
            }),
        ],
    }

    # 5. Government debt to GDP, 1995 to 2025
    debt = as_text(economics.get_government_debt_to_gdp_ratio(countries=["Uruguay"]))["Uruguay"].loc["1995":"2025"]
    out["uy2-debt"] = {
        "type": "line",
        "title": "Government debt of Uruguay",
        "subtitle": "General government debt as a share of GDP, yearly, 1995 to 2025",
        "note": [
            f"Debt rose from {debt.loc['2001']:.0%} of GDP in 2001 to {debt.loc['2002']:.0%} in 2002 and {debt.max():.0%} in {debt.idxmax()}. Most of it was in dollars, so the fall of the peso made it larger against an economy that earned in pesos. It was {debt.loc['2008']:.0%} in 2008 and {debt.loc['2025']:.0%} in 2025.",
        ],
        "source": GMD,
        "x": list(debt.index),
        "series": [{"name": "Government debt to GDP", "data": values(debt)}],
        "format": "percent",
        "area": True,
        "markers": markers(("2003", "Bond exchange")),
    }

    # 6. Then and Now: yearly real GDP growth of Uruguay and Argentina, 2014 to 2025
    growth = as_text(economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True, growth=True))
    growth = growth.loc["2014":"2025"]
    out["uy2-then"] = {
        "type": "bar",
        "title": "Real GDP growth of Uruguay and Argentina",
        "subtitle": "Change in real GDP on the year before, 2014 to 2025",
        "note": [
            f"In 2018 and 2019 Argentina's real GDP fell {abs(growth.loc['2018', 'Argentina']):.1%} and {abs(growth.loc['2019', 'Argentina']):.1%}; Uruguay's grew {growth.loc['2018', 'Uruguay']:.1%} and {growth.loc['2019', 'Uruguay']:.1%}. In 2020, the year of the pandemic, Uruguay's fell {abs(growth.loc['2020', 'Uruguay']):.1%} and Argentina's {abs(growth.loc['2020', 'Argentina']):.1%}.",
            f"In 2025 Uruguay's real GDP grew {growth.loc['2025', 'Uruguay']:.1%} and Argentina's {growth.loc['2025', 'Argentina']:.1%} (early estimates).",
        ],
        "source": GMD,
        "x": list(growth.index),
        "series": [{"name": name, "data": values(growth[column])} for column, name in names.items()],
        "format": "percent",
        "markers": markers(("2018", "Peso crisis"), ("2019", "Controls"), ("2020", "Pandemic")),
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

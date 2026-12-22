"""The charts of /articles/chile-banking-crisis-1982.

Writes assets/data/article-charts/chile-banking-crisis-1982.json and nothing else.
All series come from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/chile-banking-crisis-1982.py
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

SLUG = "chile-banking-crisis-1982"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
OECD = "OECD, exchange rates"
PINK = "World Bank, Commodity Price Data (Pink Sheet)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", area=False, **extra) -> dict:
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


def yearly(economics) -> pd.DataFrame:
    chile = ["Chile"]
    data = pd.DataFrame(
        {
            "Inflation": economics.get_inflation_rate(countries=chile, period="yearly")["Chile"],
            "Real exchange rate": economics.get_real_effective_exchange_rate(countries=chile)["Chile"],
            "Current account": economics.get_current_account_balance_to_gdp_ratio(countries=chile)["Chile"],
            "Debt to GDP": economics.get_government_debt_to_gdp_ratio(countries=chile)["Chile"],
            "Real GDP per person": economics.get_real_gross_domestic_product_per_capita(countries=chile)["Chile"],
            "Unemployment": economics.get_unemployment_rate(countries=chile, period="yearly")["Chile"],
            "Banking crisis": economics.get_banking_crisis(countries=chile)["Chile"],
        }
    ).astype(float)
    data.index = data.index.astype(str).astype(int)
    return data


def charts() -> dict:
    economics = Economics(start_date="1970-01-01", end_date="2025-12-31")
    data = yearly(economics)
    out = {}

    # 1. A fixed peso: inflation came down slowly and the peso became expensive
    setup = data.loc[1975:1990].copy()
    setup["Real exchange rate"] = setup["Real exchange rate"] / data["Real exchange rate"][1979] * 100
    marks = [{"x": "1979", "label": "Peso fixed at 39"}, {"x": "1982", "label": "Devaluation"}]
    out["cl82-setup"] = {
        "type": "tabs",
        "title": "Inflation and the real exchange rate of Chile",
        "subtitle": "Yearly, 1975 to 1990: change in consumer prices on a year earlier, and the real effective exchange rate (1979 = 100, higher is a more expensive peso)",
        "note": [
            "The real effective exchange rate is the peso against the currencies of Chile's trading partners, adjusted for the difference in inflation. When Chilean prices rise faster than foreign ones while the peso stays fixed, it goes up, and Chilean goods become dearer abroad.",
            "Inflation is the change in the yearly average of consumer prices. It was still 35.1% in 1980, the first full year of the fixed rate, and fell to 9.9% in 1982.",
        ],
        "source": GMD,
        "tabs": [
            tab("Inflation", line("Inflation in Chile", setup, {"Inflation": "Inflation"}, "percent", markers=marks)),
            tab("Real exchange rate", line("Real effective exchange rate of Chile", setup, {"Real exchange rate": "Real exchange rate"}, "number", 1, markers=marks)),
        ],
    }

    # 2. Borrowing abroad
    borrowing = data.loc[1975:1990]
    out["cl82-borrowing"] = line(
        "Current account balance of Chile",
        borrowing,
        {"Current account": "Current account balance"},
        "percent",
        kind="bar",
        subtitle="As a percentage of GDP, yearly, 1975 to 1990 (below zero is borrowing from abroad)",
        source=GMD,
        markers=[{"x": "1982", "label": "Devaluation"}],
        note=[
            "A current account deficit is what a country buys abroad and pays in interest and dividends, minus what it sells and earns there. It has to be covered by borrowing from abroad or by running down reserves.",
            "The deficit reached 13.5% of GDP in 1981. Most of the money came in as dollar loans from foreign banks to Chilean banks and companies, not to the government.",
        ],
    )

    # 3. Copper and the peso, monthly
    monthly = Economics(start_date="1975-01-01", end_date="2025-12-31")
    copper = monthly.get_commodity_prices(commodity="Copper", deflate_with="United States")["Copper"]
    copper.index = copper.index.astype(str)
    copper = copper.loc["1977-01":"1986-12"].to_frame("Copper")
    peso = monthly.get_exchange_rates(countries=["Chile"], period="monthly")["Chile"]
    peso.index = peso.index.astype(str)
    peso = peso.loc["1977-01":"1986-12"].to_frame("Peso")
    devaluation = [{"x": "1982-06", "label": "Devaluation"}]
    out["cl82-copper"] = {
        "type": "tabs",
        "title": "Copper price and the Chilean peso",
        "subtitle": "Monthly, 1977 to 1986: copper in US dollars per tonne of December 2025, and Chilean pesos per US dollar",
        "note": [
            "The copper price is the London Metal Exchange grade A price, deflated with US consumer prices to dollars of December 2025. In money of the time it fell from $2,601 a tonne in January 1980 to $1,441 in July 1982.",
            "The peso stayed at 39 to the dollar from July 1979 to May 1982. After the devaluation of June 1982 it was moved several times and set to slide every day, and by December 1986 a dollar cost about 200 pesos.",
        ],
        "source": f"{PINK}; {OECD}",
        "tabs": [
            tab("Copper", line("Copper price, in dollars of December 2025", copper, {"Copper": "Copper"}, "number", 0, markers=devaluation)),
            tab("Pesos per dollar", line("Chilean pesos per US dollar", peso, {"Peso": "Pesos per dollar"}, "number", 2, markers=devaluation)),
        ],
    }

    # 4. Government debt after the takeover of the banks
    debt = data.loc[1975:1992]
    out["cl82-debt"] = line(
        "Government debt of Chile",
        debt,
        {"Debt to GDP": "Government debt"},
        "percent",
        area=True,
        subtitle="As a percentage of GDP, at the end of each year, 1975 to 1992",
        source=GMD,
        markers=[{"x": "1983", "label": "Banks taken over"}],
        note=[
            "The debt rose most in 1983 to 1985, when the central bank and the state took on the bad loans and foreign debts of the banks, and when every fall of the peso made the debt in dollars larger in pesos.",
            "Government debt is the debt of the central government. The bad loans the central bank bought from the banks sat on the central bank's books and are not all in this series.",
        ],
    )

    # 5. Output, unemployment and where it stands
    output = data[["Real GDP per person", "Unemployment"]].copy()
    output["Real GDP per person"] = output["Real GDP per person"] / output["Real GDP per person"][1981] * 100
    crisis_marks = [{"x": "1982", "label": "Devaluation"}, {"x": "1983", "label": "Banks taken over"}]
    out["cl82-output"] = {
        "type": "tabs",
        "title": "Real GDP per person and unemployment in Chile",
        "subtitle": "Yearly: real GDP per person (1981 = 100), 1975 to 1990 and 1975 to 2025, and the unemployment rate, 1975 to 1990",
        "note": [
            "Unemployment is the official rate. It leaves out the people in the government's emergency work programmes of those years, who were paid a fraction of the minimum wage, so the share of people without a regular job was higher than the line shows.",
            "Real GDP per person fell 12.8% in 1982 and another 6.3% in 1983. It was back above the level of 1981 in 1989.",
        ],
        "source": GMD,
        "tabs": [
            tab("Output, 1975 to 1990", line("Real GDP per person in Chile", output.loc[1975:1990], {"Real GDP per person": "Real GDP per person"}, "number", 1, markers=crisis_marks)),
            tab("Unemployment", line("Unemployment rate in Chile", output.loc[1975:1990], {"Unemployment": "Unemployment"}, "percent", markers=crisis_marks)),
            tab("Output, 1975 to 2025", line("Real GDP per person in Chile", output.loc[1975:2025], {"Real GDP per person": "Real GDP per person"}, "number", 1, area=True, markers=[{"x": "1982", "label": "Crisis"}])),
        ],
    }

    # 6. Then and Now: Ireland took over its banks' debts too
    both = economics.get_government_debt_to_gdp_ratio(countries=["Chile", "Ireland"]).astype(float)
    both.index = both.index.astype(str).astype(int)
    years = range(0, 11)
    path = pd.DataFrame(
        {
            "Chile": [both["Chile"][1981 + y] for y in years],
            "Ireland": [both["Ireland"][2007 + y] for y in years],
        },
        index=[str(y) for y in years],
    )
    out["cl82-ireland"] = line(
        "Government debt of Chile and Ireland after their banking crises",
        path,
        {"Chile": "Chile from 1981", "Ireland": "Ireland from 2007"},
        "percent",
        subtitle="As a percentage of GDP, by years from the last year before the crisis: 1981 to 1991 for Chile and 2007 to 2017 for Ireland",
        xname="Years after the last year before the crisis",
        source=GMD,
        note=[
            "Ireland's government guaranteed the debts of its banks on 30 September 2008 and later put about €64 billion into them. Its debt went from 24.0% of GDP in 2007 to 118.9% in 2012.",
            "Irish GDP jumped by about a quarter in 2015 when large multinational companies moved assets to the country, so its debt ratio fell faster from then on than the debt itself did.",
        ],
    )
    return out


def main() -> None:
    result = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": result}, ensure_ascii=False, indent=1) + "\n")
    print(f"Wrote {len(result)} charts to {OUTPUT}")


if __name__ == "__main__":
    main()

"""The charts of /articles/mexico-devaluation-1976.

Writes assets/data/article-charts/mexico-devaluation-1976.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module, the daily exchange
rates and monthly consumer prices from the Bank for International Settlements, the yearly series
from the Global Macro Database and the reserves from the World Bank.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/mexico-devaluation-1976.py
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

SLUG = "mexico-devaluation-1976"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
BIS_FX = "Bank for International Settlements, US dollar exchange rates"
BIS_CPI = "Bank for International Settlements, consumer prices"
WB = "World Bank, World Development Indicators (from the IMF's International Financial Statistics)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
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


def month(label: str) -> str:
    return pd.Period(label[:7], "M").strftime("%B %Y")


def charts() -> dict:
    economics = Economics(start_date="1950-01-01", end_date="2025-12-31")
    out = {}

    # 1. Inflation in Mexico and the United States, yearly, 1955 to 1976
    inflation = economics.get_inflation_rate(period="yearly")
    inflation = pd.DataFrame({c: yearly(inflation[c]) for c in ["Mexico", "United States"]})
    peg = inflation.loc["1955":"1976"]
    calm = inflation.loc["1959":"1972"].mean()
    late = inflation.loc["1973":"1976"].mean()
    out["m76-prices"] = {
        "type": "line",
        "title": "Consumer price inflation in Mexico and the United States",
        "subtitle": "Change in the average level of consumer prices on the year before, yearly, 1955 to 1976",
        "note": [
            f"From 1959 to 1972 Mexican prices rose {calm['Mexico']:.1%} a year on average and American prices {calm['United States']:.1%}. From 1973 to 1976 the averages were {late['Mexico']:.1%} and {late['United States']:.1%}.",
            "The high Mexican figure of 1955 follows the devaluation of April 1954, when the peso was set at 12.50 per dollar.",
        ],
        "source": GMD,
        "x": list(peg.index),
        "series": [
            {"name": "Mexico", "data": values(peg["Mexico"])},
            {"name": "United States", "data": values(peg["United States"])},
        ],
        "format": "percent",
        "markers": markers(("1970", "Echeverría"), ("1973", "Oil shock")),
    }

    # 2. Government spending, government debt and reserves, 1965 to 1980
    spending = yearly(economics.get_government_expenditure_to_gdp_ratio(countries=["Mexico"])["Mexico"])
    debt = yearly(economics.get_government_debt_to_gdp_ratio(countries=["Mexico"])["Mexico"])
    reserves = yearly(economics.get_foreign_exchange_reserves(countries=["Mexico"])["Mexico"]) / 1000
    state = pd.DataFrame({"Spending": spending, "Debt": debt, "Reserves": reserves}).loc["1965":"1980"]
    events = markers(("1970", "Echeverría"), ("1976", "Float"))
    out["m76-spending"] = {
        "type": "tabs",
        "title": "Government spending, government debt and reserves of Mexico",
        "subtitle": "Spending and debt of the government as a share of GDP, total reserves in billions of US dollars, yearly, 1965 to 1980",
        "note": [
            f"Government spending was {state.loc['1970', 'Spending']:.0%} of GDP in 1970 and {state.loc['1975', 'Spending']:.0%} in 1975. Government debt rose from {state.loc['1970', 'Debt']:.0%} of GDP in 1970 to {state.loc['1976', 'Debt']:.0%} in 1976 and {state.loc['1977', 'Debt']:.0%} in 1977, when the fall of the peso raised the value of the dollar debt in pesos.",
            "These figures are for the central government. The deficits of the state companies, such as the oil company Pemex, come on top and are not in them.",
            f"Reserves are the stock at the end of each year, gold included: ${state.loc['1974', 'Reserves']:.1f} billion at the end of 1974 and ${state.loc['1976', 'Reserves']:.1f} billion at the end of 1976.",
        ],
        "source": f"{GMD} (spending and debt) and {WB} (reserves)",
        "tabs": [
            tab("Spending", line("Government spending as a share of GDP", state, {"Spending": "Government spending"}, "percent", area=True, markers=events)),
            tab("Debt", line("Government debt as a share of GDP", state, {"Debt": "Government debt"}, "percent", area=True, markers=events)),
            tab("Reserves", line("Total reserves of Mexico, billions of US dollars", state, {"Reserves": "Total reserves"}, "number", 2, area=True, markers=events)),
        ],
    }

    # 3. Pesos per dollar, daily 1974 to 1978 and monthly 1954 to 2025, in pesos of before 1993
    rates = economics.get_exchange_rates(period="daily", rounding=8)
    rates.index = rates.index.astype(str)
    peso = rates["Mexico"].dropna() * 1000
    short = pd.DataFrame({"Peso": peso.loc["1976-06-01":"1977-12-31"]})
    weakest = peso.loc["1976-01-01":"1976-12-31"]
    long_run = peso.copy()
    long_run.index = long_run.index.str[:7]
    long_run = pd.DataFrame({"Peso": long_run[~long_run.index.duplicated(keep="last")]}).loc["1954-04":"2025-12"]
    out["m76-peso"] = {
        "type": "tabs",
        "title": "Mexican pesos per US dollar",
        "subtitle": "Pesos of before 1993 per US dollar, daily, June 1976 to December 1977, and at the end of each month, April 1954 to December 2025 on a log scale",
        "note": [
            f"The rate was 12.50 from April 1954 to 31 August 1976. It was {peso.loc['1976-09-01']:.2f} on 1 September, {peso.loc['1976-10-27']:.2f} on 27 October after the second float and {weakest.max():.2f} at its weakest, on {pd.Timestamp(weakest.idxmax()).day} {pd.Timestamp(weakest.idxmax()).strftime('%B %Y')}. At the end of 1976 it was {peso.loc['1976-12-31']:.2f}, and at the end of 1977 {peso.loc['1977-12-30']:.2f}.",
            f"In January 1993 Mexico replaced 1,000 old pesos with one new peso. The chart shows every rate in old pesos, so the {peso.loc['2025-12-31'] / 1000:.2f} new pesos a dollar cost on 31 December 2025 show as {peso.loc['2025-12-31']:,.0f}.",
            "The data has four decimals in new pesos, so the rates of the 1970s are rounded to a tenth of an old peso.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "1976 to 1977",
                line(
                    "Mexican pesos per US dollar, daily",
                    short,
                    {"Peso": "Pesos per dollar"},
                    "number",
                    2,
                    markers=markers(("1976-08-31", "First float"), ("1976-10-27", "Second float"), ("1976-12-02", "New president")),
                ),
            ),
            tab(
                "1954 to 2025",
                line(
                    "Mexican pesos of before 1993 per US dollar, end of month",
                    long_run,
                    {"Peso": "Pesos per dollar"},
                    "number",
                    2,
                    log=True,
                    markers=markers(("1976-08", "1976"), ("1982-02", "1982"), ("1994-12", "1994")),
                ),
            ),
        ],
    }

    # 4. After the float: twelve-month inflation and the real exchange rate
    twelve = economics.get_inflation_rate(period="monthly")["Mexico"].dropna().astype(float)
    twelve.index = twelve.index.astype(str).str[:7]
    after = pd.DataFrame({"Inflation": twelve.loc["1970-01":"1985-12"]})
    peak = twelve.loc["1970-01":"1981-12"]
    real_rate = yearly(economics.get_real_effective_exchange_rate(countries=["Mexico"])["Mexico"])
    real_rate = pd.DataFrame({"Real": real_rate / real_rate.loc["1970"] * 100}).loc["1965":"1985"]
    out["m76-after"] = {
        "type": "tabs",
        "title": "Inflation and the real exchange rate of Mexico after the float",
        "subtitle": "Twelve-month consumer price inflation, monthly, January 1970 to December 1985; real effective exchange rate, 1970 = 100, yearly, 1965 to 1985",
        "note": [
            f"Twelve-month inflation was {twelve.loc['1976-08']:.0%} in August 1976 and peaked at {peak.max():.0%} in {month(peak.idxmax())}. It was {twelve.loc['1978-12']:.0%} in December 1978.",
            f"The real effective exchange rate weighs the peso against the currencies of Mexico's trading partners and corrects for the difference in inflation. A higher value means Mexican goods are more expensive for foreigners. It was {real_rate.loc['1975', 'Real']:.0f} in 1975, {real_rate.loc['1977', 'Real']:.0f} in 1977 and {real_rate.loc['1981', 'Real']:.0f} in 1981.",
        ],
        "source": f"{BIS_CPI} (inflation) and {GMD} (real exchange rate)",
        "tabs": [
            tab(
                "Inflation",
                line(
                    "Twelve-month consumer price inflation in Mexico",
                    after,
                    {"Inflation": "Inflation, twelve months"},
                    "percent",
                    markers=markers(("1976-08", "Float"), ("1982-02", "1982 devaluation")),
                ),
            ),
            tab(
                "Real exchange rate",
                line(
                    "Real effective exchange rate of the peso, 1970 = 100",
                    real_rate,
                    {"Real": "Real effective exchange rate"},
                    "number",
                    1,
                    markers=markers(("1976", "Float"), ("1982", "1982 devaluation")),
                ),
            ),
        ],
    }

    # 5. Then and now: the tenge float of 20 August 2015, 500 trading days from the last day of the old rate
    tenge = rates["Kazakhstan"].dropna().loc["2015-08-19":].iloc[:501]
    tenge = (tenge / tenge.iloc[0] * 100).reset_index(drop=True)
    pesos = peso.loc["1976-08-31":].iloc[:501]
    pesos = (pesos / pesos.iloc[0] * 100).reset_index(drop=True)
    paths = pd.DataFrame({"Peso": pesos, "Tenge": tenge})
    kz_inflation = yearly(economics.get_inflation_rate(period="yearly")["Kazakhstan"])
    years = pd.DataFrame(
        {
            "Mexico": list(inflation["Mexico"].loc["1975":"1978"]),
            "Kazakhstan": list(kz_inflation.loc["2014":"2017"]),
        },
        index=range(-1, 3),
    )
    out["m76-tenge"] = {
        "type": "tabs",
        "title": "The Mexican peso in 1976 and the Kazakh tenge in 2015 after their floats",
        "subtitle": "Local currency per US dollar, last day of the old rate = 100, first 500 trading days (31 August 1976 to 1978 and 19 August 2015 to 2017); yearly consumer price inflation, by years from the float",
        "note": [
            f"At their weakest the peso stood at {paths['Peso'].max():.0f} and the tenge at {paths['Tenge'].max():.0f}, after {paths['Peso'].idxmax()} and {paths['Tenge'].idxmax()} trading days. After 500 trading days they were at {paths['Peso'].iloc[-1]:.0f} and {paths['Tenge'].iloc[-1]:.0f}.",
            f"Year 0 is the year of the float. Mexican prices rose {years.loc[1, 'Mexico']:.0%} in 1977, Kazakh prices {years.loc[1, 'Kazakhstan']:.0%} in 2016.",
            "Kazakhstan had already cut the value of the tenge by about a sixth in February 2014, and it kept the tenge in a band against the dollar until August 2015.",
        ],
        "source": f"{BIS_FX} and {GMD} (inflation)",
        "tabs": [
            tab(
                "Currencies",
                line(
                    "Local currency per US dollar after the float, last day of the old rate = 100",
                    paths,
                    {"Peso": "Peso, 1976", "Tenge": "Tenge, 2015"},
                    "number",
                    1,
                    xname="Trading days after the last day of the old rate",
                ),
            ),
            tab(
                "Inflation",
                line(
                    "Consumer price inflation by years from the float",
                    years,
                    {"Mexico": "Mexico", "Kazakhstan": "Kazakhstan"},
                    "percent",
                    xname="Years from the float",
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

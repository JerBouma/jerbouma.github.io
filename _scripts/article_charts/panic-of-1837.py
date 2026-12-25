"""The charts of /articles/panic-of-1837.

Writes assets/data/article-charts/panic-of-1837.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (Global Macro Database and
the Bank of England's millennium dataset), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/panic-of-1837.py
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

SLUG = "panic-of-1837"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
COUNTRY = "United States"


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


def yearly(frame: pd.DataFrame) -> pd.Series:
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame[COUNTRY]


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def charts() -> dict:
    economics = Economics(start_date="1800-01-01", end_date="2025-12-31")
    out = {}

    current_account = yearly(economics.get_current_account_balance_to_gdp_ratio(countries=COUNTRY))
    imports = yearly(economics.get_imports(countries=COUNTRY))
    exports = yearly(economics.get_exports(countries=COUNTRY))
    inflation = yearly(economics.get_inflation_rate(countries=COUNTRY, period="yearly"))
    per_person = yearly(economics.get_real_gross_domestic_product_per_capita(countries=COUNTRY))

    millennium = economics.get_millennium_of_macroeconomic_data(series="Bank Rate")
    millennium.index = millennium.index.astype(str)
    bank_rate = millennium["Bank Rate"]

    # 1. The boom on borrowed money: the current account and trade, 1825 to 1846
    trade = pd.DataFrame(
        {"Current account": current_account, "Imports": imports, "Exports": exports}
    ).loc["1825":"1846"]
    boom_markers = markers(("1836", "Specie Circular"), ("1837", "Panic"))
    out["p37-borrowing"] = {
        "type": "tabs",
        "title": "America's borrowing abroad and its trade",
        "subtitle": "Current account balance as a share of GDP, and imports and exports in millions of dollars, yearly, 1825 to 1846",
        "note": [
            "A current account deficit is what a country spends abroad above what it earns there, and it has to be borrowed or paid in gold and silver. In the 1830s much of America's came from Britain, as purchases of state bonds and bank shares and as credit to the merchants who imported British goods.",
            "Imports and exports are in current dollars, so the fall after 1839 is partly a fall in prices.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Current account",
                line("Current account balance of the United States as a share of GDP", trade, {"Current account": "Current account"}, "percent", kind="bar", markers=boom_markers),
            ),
            tab(
                "Imports and exports",
                line("Imports and exports of the United States", trade, {"Imports": "Imports", "Exports": "Exports"}, "number", 1, markers=boom_markers),
            ),
        ],
    }

    # 2. Tighter credit from London: Bank Rate, 1830 to 1846
    rate = pd.DataFrame({"Bank Rate": bank_rate}).loc["1830":"1846"]
    out["p37-bank-rate"] = {
        **line(
            "Bank Rate of the Bank of England",
            rate,
            {"Bank Rate": "Bank Rate"},
            "percent",
            markers=markers(("1836", "Rate raised"), ("1837", "Panic"), ("1839", "Second crisis")),
        ),
        "subtitle": "At the end of each year, 1830 to 1846",
        "note": [
            "The rate at the end of each year. The Bank raised it in two steps in the summer of 1836, from 4% to 5%, after it had stayed at 4% for years, and in 1839 it went as high as 6%.",
        ],
        "source": BOE,
    }

    # 3. Falling prices: the US price level with 1837 = 100, 1830 to 1848 and 1830 to 2025
    prices = (1 + inflation.loc["1800":]).cumprod()
    level = pd.DataFrame({"Prices": prices / prices.loc["1837"] * 100})
    inflation_2025 = pd.DataFrame({"Inflation": inflation})
    out["p37-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in the United States",
        "subtitle": "Consumer price level, yearly, 1830 to 1848 and 1830 to 2025, 1837 = 100",
        "note": [
            "The price level is built from the database's yearly consumer price inflation, chained to 1837 = 100. For the 1830s and 1840s the index is a historical reconstruction, so read it for its direction and size, not to the decimal. The database repeats the price index of the year before in 1826, 1839 and 1929, so inflation in those years is zero by construction.",
            "The longer tab uses a log scale, on which equal steps are equal percentage changes. Consumer prices rose 2.7% in 2025, and the price level was about 34 times that of 1837.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1830 to 1848",
                line(
                    "Consumer prices in the United States",
                    level.loc["1830":"1848"],
                    {"Prices": "Consumer prices"},
                    "number",
                    1,
                    markers=markers(("1837", "Panic"), ("1839", "Second crisis"), ("1841", "States default")),
                ),
            ),
            tab(
                "1830 to 2025",
                line(
                    "Consumer prices in the United States",
                    level.loc["1830":"2025"],
                    {"Prices": "Consumer prices"},
                    "number",
                    1,
                    log=True,
                    min=50,
                    markers=markers(("1837", "Panic"), ("1929", "Great Depression")),
                ),
            ),
        ],
    }

    # 4. Output per person through the crises, 1836 = 100
    output = pd.DataFrame({"Output per person": per_person / per_person.loc["1836"] * 100}).loc["1830":"1850"]
    out["p37-output"] = {
        **line(
            "Real GDP per person in the United States",
            output,
            {"Output per person": "Real GDP per person"},
            "number",
            1,
            markers=markers(("1837", "Panic"), ("1839", "Second crisis"), ("1841", "States default")),
        ),
        "subtitle": "Real GDP per person, yearly, 1830 to 1850, 1836 = 100",
        "note": [
            "Real GDP per person is output after inflation divided by the population. For the 1830s and 1840s it is a historical reconstruction, so read it for its direction and size, not to the percentage point. The Global Macro Database marks 1837 and 1841 as years with a banking crisis in the United States.",
            "The population grew by about 3% a year in these decades. Total output, real GDP per person times the population, stood still in 1840 and grew in every other year, by about 11% between 1839 and 1843.",
        ],
        "source": GMD,
    }

    # 5. Then and Now: prices and output per person by years from 1839 and from 1929
    def from_start(series: pd.Series, start: int, years: int = 6) -> list:
        window = series.loc[str(start) : str(start + years)]
        return list(window / window.iloc[0] * 100)

    index = [str(i) for i in range(7)]
    then_prices = pd.DataFrame({"1839": from_start(prices, 1839), "1929": from_start(prices, 1929)}, index=index)
    then_output = pd.DataFrame({"1839": from_start(per_person, 1839), "1929": from_start(per_person, 1929)}, index=index)
    names = {"1839": "From 1839", "1929": "From 1929"}
    out["p37-then-now"] = {
        "type": "tabs",
        "title": "Prices and output per person after 1839 and after 1929",
        "subtitle": "Consumer price level and real GDP per person by years after 1839 and after 1929, start year = 100, six years each",
        "note": [
            "Year 0 is 1839, the year of the second suspension, and 1929, the year of the Wall Street crash. Both series are from the same database as the earlier charts: the price level chained from yearly consumer price inflation, and real GDP per person. The database carries the price index of 1838 into 1839 and that of 1928 into 1929, so the price level of year 0 is that of the year before in both cases.",
        ],
        "source": GMD,
        "tabs": [
            tab("Consumer prices", line("Consumer prices after 1839 and after 1929", then_prices, names, "number", 1, xname="Years after the start")),
            tab("Real GDP per person", line("Real GDP per person after 1839 and after 1929", then_output, names, "number", 1, xname="Years after the start")),
        ],
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

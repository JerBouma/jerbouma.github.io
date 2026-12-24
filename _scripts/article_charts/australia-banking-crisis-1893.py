"""The charts of /articles/australia-banking-crisis-1893.

Writes assets/data/article-charts/australia-banking-crisis-1893.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (Global Macro Database),
so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/australia-banking-crisis-1893.py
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

SLUG = "australia-banking-crisis-1893"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
COUNTRY = "Australia"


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
    economics = Economics(start_date="1860-01-01", end_date="2025-12-31")
    out = {}

    house_prices = yearly(economics.get_house_prices(countries=COUNTRY, gmdb_source=True))
    current_account = yearly(economics.get_current_account_balance_to_gdp_ratio(countries=COUNTRY))
    investment = yearly(economics.get_investment_to_gdp_ratio(countries=COUNTRY))
    per_person = yearly(economics.get_real_gross_domestic_product_per_capita(countries=COUNTRY))
    inflation = yearly(economics.get_inflation_rate(countries=COUNTRY, period="yearly"))

    # 1. The land boom and its end: house prices with 1889 = 100
    boom = pd.DataFrame({"House prices": house_prices / house_prices.loc["1889"] * 100}).loc["1870":"1905"]
    out["au93-land"] = {
        **line("House prices in Australia", boom, {"House prices": "House prices"}, "number", 1, area=True),
        "subtitle": "Index of house prices, yearly, 1870 to 1905, 1889 = 100",
        "note": [
            "Before 1970 the database takes the long-run house price index of Jordà, Schularick and Taylor, which for Australia is a historical reconstruction from sales and advertised prices, weighted towards Melbourne and Sydney. It is a yearly index in current prices.",
            "Land in and around Melbourne rose and fell much more than this national index. Prices of building blocks in the new suburbs, the heart of the boom, are not in it separately.",
        ],
        "source": GMD,
        "markers": markers(("1891", "Land banks fail"), ("1893", "Banks suspend")),
    }

    # 2. British money: the current account deficit and investment as shares of GDP
    capital = pd.DataFrame({"Current account": current_account, "Investment": investment}).loc["1875":"1900"]
    out["au93-capital"] = {
        "type": "tabs",
        "title": "Australia's borrowing abroad and its investment",
        "subtitle": "Current account balance and investment as a share of GDP, yearly, 1875 to 1900",
        "note": [
            "A current account deficit is what a country spends abroad above what it earns there, and it has to be borrowed. In the 1880s nearly all of Australia's came from Britain, as loans to the colonial governments for railways and as deposits and shares in Australian banks and land companies.",
            "Both series are reconstructions for the six colonies together, before they federated in 1901. Read them for their direction and size, not to the percentage point.",
        ],
        "source": GMD,
        "tabs": [
            tab("Current account", line("Current account balance of Australia as a share of GDP", capital, {"Current account": "Current account"}, "percent", kind="bar", markers=markers(("1890", "Baring crisis"), ("1893", "Banks suspend")))),
            tab("Investment", line("Investment in Australia as a share of GDP", capital, {"Investment": "Investment"}, "percent", area=True, markers=markers(("1890", "Baring crisis"), ("1893", "Banks suspend")))),
        ],
    }

    # 3. The depression: output per person and prices with 1889 = 100, and output per person to 2025
    prices = (1 + inflation.loc["1870":]).cumprod()
    depression = pd.DataFrame(
        {
            "Output per person": per_person / per_person.loc["1889"] * 100,
            "Prices": prices / prices.loc["1889"] * 100,
        }
    )
    out["au93-depression"] = {
        "type": "tabs",
        "title": "Real GDP per person and consumer prices in Australia",
        "subtitle": "Real GDP per person and the consumer price level, yearly, 1880 to 1915 and 1880 to 2025, 1889 = 100",
        "note": [
            "Real GDP per person is output after inflation divided by the population. The price level is built from the database's yearly consumer price inflation, chained to 1889 = 100. The database carries the price index of the year before forward in 1887, 1891, 1898, 1900, 1903 and 1910, so inflation in those years is zero by construction.",
            "Yearly estimates of Australian output in the 1890s differ on whether the largest fall came in 1892 or 1893, because some are built on years ending in June. All of them show a fall of about a fifth in output per person over the decade.",
            "The longer tab uses a log scale, on which equal steps are equal percentage changes.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1880 to 1915",
                line(
                    "Real GDP per person and consumer prices in Australia",
                    depression.loc["1880":"1915"],
                    {"Output per person": "Real GDP per person", "Prices": "Consumer prices"},
                    "number",
                    1,
                    markers=markers(("1893", "Banks suspend"), ("1895", "Drought")),
                ),
            ),
            tab(
                "1880 to 2025",
                line(
                    "Real GDP per person in Australia",
                    depression.loc["1880":"2025"],
                    {"Output per person": "Real GDP per person"},
                    "number",
                    1,
                    log=True,
                    min=50,
                    markers=markers(("1893", "Banks suspend"), ("1989", "Property bust")),
                ),
            ),
        ],
    }

    # 4. Then and Now: output per person by years from the peaks of 1889 and 1989
    def from_peak(peak: int, years: int = 15) -> list:
        window = per_person.loc[str(peak) : str(peak + years)]
        return list(window / window.iloc[0] * 100)

    then_now = pd.DataFrame({"1889": from_peak(1889), "1989": from_peak(1989)}, index=[str(i) for i in range(16)])
    out["au93-then-now"] = {
        **line(
            "Real GDP per person in Australia after the property busts of 1889 and 1989",
            then_now,
            {"1889": "From 1889", "1989": "From 1989"},
            "number",
            1,
            xname="Years after the peak",
        ),
        "subtitle": "Real GDP per person by years after the peak year, peak year = 100, 15 years after 1889 and after 1989",
        "note": [
            "Year 0 is 1889 for the land boom and 1989 for the commercial property boom of the late 1980s, the last year before output per person fell in each case.",
        ],
        "source": GMD,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

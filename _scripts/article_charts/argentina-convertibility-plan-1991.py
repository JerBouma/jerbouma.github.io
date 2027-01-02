"""The charts of /articles/argentina-convertibility-plan-1991.

Writes assets/data/article-charts/argentina-convertibility-plan-1991.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the monthly consumer price
index and the monthly price of a US dollar of the Bank for International Settlements, and the
yearly inflation rate, real GDP and unemployment rate of the Global Macro Database. None of
them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/argentina-convertibility-plan-1991.py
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

SLUG = "argentina-convertibility-plan-1991"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS = "Bank for International Settlements, consumer prices and US dollar exchange rates"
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


def months(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def years(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    out = {}

    # 1. The price of a dollar, January 1990 to December 1993
    economics = Economics(start_date="1990-01-01", end_date="1993-12-31", rounding=12)
    dollar = months(economics.get_exchange_rates(period="monthly")[["Argentina"]])
    out["cvp-dollar"] = {
        **chart(
            "Price of a US dollar in Argentina",
            dollar,
            {"Argentina": "Pesos per dollar"},
            "ratio",
            markers=markers(("1991-01", "Cavallo minister"), ("1991-04", "Convertibility law"), ("1992-01", "Peso replaces austral")),
        ),
        "subtitle": "Pesos per US dollar, monthly average, January 1990 to December 1993",
        "note": [
            "Before 1992 the currency was the austral. The series counts it in the pesos that replaced it on 1 January 1992, at 10,000 australes to the peso, so 0.17 pesos in January 1990 means about 1,700 australes.",
            "The rate is the official one. In 1990 the dollar on the street could cost more.",
        ],
        "source": BIS,
    }

    # 2. Inflation: the monthly rise in prices and the twelve-month rate
    economics = Economics(start_date="1989-01-01", end_date="2025-12-31", rounding=12)
    prices = months(economics.get_consumer_price_index(period="monthly")[["Argentina"]])
    monthly = prices.pct_change().loc["1990-01":"1994-12"]
    yearly_rate = months(economics.get_inflation_rate(countries=["Argentina"], period="monthly")[["Argentina"]])
    out["cvp-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in Argentina",
        "subtitle": "Rise in consumer prices on the month before, 1990 to 1994, and on the same month a year earlier, 1991 to 1994 (log scale) and 1991 to 2025",
        "note": [
            "The twelve-month rate compares each month's price level with the same month a year earlier. It falls more slowly than the monthly rate, because it still holds the rises of the past eleven months.",
            "The twelve-month rate went below 10% in August 1993, at 9.1%, and below 5% in April 1994.",
            "The index is that of Greater Buenos Aires until 2016 and of the whole country after that.",
        ],
        "source": BIS,
        "tabs": [
            tab(
                "Per month, 1990 to 1994",
                chart(
                    "Rise in prices on the month before",
                    monthly,
                    {"Argentina": "Monthly rise in prices"},
                    "percent",
                    kind="bar",
                    markers=markers(("1991-02", "Last burst"), ("1991-04", "Convertibility law")),
                ),
            ),
            tab(
                "Per year, 1991 to 1994",
                chart(
                    "Rise in prices on a year earlier",
                    yearly_rate.loc["1991-01":"1994-12"],
                    {"Argentina": "Twelve-month inflation"},
                    "percent",
                    log=True,
                    markers=markers(("1991-04", "Convertibility law"), ("1993-08", "Below 10%")),
                ),
            ),
            tab(
                "Per year, 1991 to 2025",
                chart(
                    "Rise in prices on a year earlier",
                    yearly_rate.loc["1991-01":"2025-12"],
                    {"Argentina": "Twelve-month inflation"},
                    "percent",
                    markers=markers(("1991-04", "Convertibility law"), ("2002-01", "Peg ends")),
                ),
            ),
        ],
    }

    # 3. Prices in dollars: Argentina against the United States, April 1991 = 100
    economics = Economics(start_date="1991-01-01", end_date="1994-12-31", rounding=12)
    prices = months(economics.get_consumer_price_index(period="monthly")[["Argentina", "United States"]])
    dollar = months(economics.get_exchange_rates(period="monthly")[["Argentina"]])
    in_dollars = pd.DataFrame({"Argentina": prices["Argentina"] / dollar["Argentina"], "United States": prices["United States"]}).loc["1991-04":"1994-12"]
    in_dollars = in_dollars / in_dollars.loc["1991-04"] * 100
    out["cvp-dollar-prices"] = {
        **chart(
            "Consumer prices in dollars",
            in_dollars,
            {"Argentina": "Argentina", "United States": "United States"},
            "number",
            1,
            markers=markers(("1992-01", "Peso replaces austral"),),
        ),
        "subtitle": "Consumer price index in US dollars, April 1991 = 100, monthly, April 1991 to December 1994",
        "note": [
            "Argentine prices are divided by the price of a dollar in pesos, so the line shows what the same Argentine basket cost in dollars. With the dollar fixed, it moves almost exactly with prices in pesos.",
            "By December 1994 Argentine prices in dollars were 47% above April 1991, against 11% for prices in the United States.",
        ],
        "source": BIS,
    }

    # 4. Real GDP and unemployment, 1985 to 1998
    economics = Economics(start_date="1980-01-01", end_date="2025-12-31")
    gdp = years(economics.get_gross_domestic_product(countries=["Argentina"], inflation_adjusted=True))
    gdp = (gdp / gdp.loc["1990"] * 100).loc["1985":"1998"]
    unemployment = years(economics.get_unemployment_rate(countries=["Argentina"], period="yearly")).loc["1985":"1998"]
    boom = markers(("1991", "Convertibility law"), ("1995", "Tequila crisis"))
    out["cvp-boom"] = {
        "type": "tabs",
        "title": "Output and jobs in Argentina",
        "subtitle": "Real GDP, 1990 = 100, and the unemployment rate, yearly, 1985 to 1998",
        "note": [
            "Real GDP is output at constant prices. Part of the rise after 1990 was a recovery: in 1990 output was about a tenth below its level of 1987.",
            "Unemployment is the yearly rate of the Global Macro Database, built on the household survey of the largest cities.",
        ],
        "source": GMD,
        "tabs": [
            tab("Real GDP", chart("Real GDP", gdp, {"Argentina": "Real GDP"}, "number", 1, markers=boom)),
            tab("Unemployment", chart("Unemployment rate", unemployment, {"Argentina": "Unemployment rate"}, "percent", kind="bar", markers=boom)),
        ],
    }

    # 5. Then and Now: Lithuania's currency board of 1994 next to Argentina's of 1991
    economics = Economics(start_date="1985-01-01", end_date="2005-12-31")
    inflation = years(economics.get_inflation_rate(countries=["Argentina", "Lithuania"], period="yearly"))

    def from_year(column, year, before=1, after=6):
        part = inflation[column].loc[str(year - before) : str(year + after)]
        return pd.Series(part.to_numpy(), index=range(-before, after + 1))

    both = pd.DataFrame({"Argentina": from_year("Argentina", 1991), "Lithuania": from_year("Lithuania", 1994)})
    both.index = [str(i) for i in both.index]
    out["cvp-lithuania"] = {
        **chart(
            "Inflation after a currency board",
            both,
            {"Argentina": "Argentina, from 1991", "Lithuania": "Lithuania, from 1994"},
            "percent",
            log=True,
            xname="Years from the year the board started",
            markers=markers(("0", "Board starts"),),
        ),
        "subtitle": "Yearly consumer price inflation by years from the start, Argentina 1990 to 1997 and Lithuania 1993 to 2000, log scale",
        "note": [
            "Year 0 is 1991 for Argentina, when the Convertibility law took effect in April, and 1994 for Lithuania, when the litas was tied to the dollar. Yearly inflation is the change in the average price level of a year on the year before.",
            "Argentina's yearly rate first went below 10% three years after the start, at 4.2% in 1994, after 10.6% in 1993. Lithuania's took four years: 10.3% in 1997 and 5.4% in 1998.",
        ],
        "source": GMD,
    }

    return out


if __name__ == "__main__":
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")

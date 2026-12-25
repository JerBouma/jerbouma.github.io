"""The charts of /articles/cyprus-bail-in-2013.

Writes assets/data/article-charts/cyprus-bail-in-2013.json and nothing else.
The macroeconomic series come from the Finance Toolkit's Economics module (the Global Macro
Database's yearly series and the OECD's monthly unemployment rate), which needs no key. The
share prices of 2013 and 2017 come from Toolkit.get_historical_data, which needs
FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cyprus-bail-in-2013.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "cyprus-bail-in-2013"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
PRICES = "Daily prices via FinancialModelingPrep"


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
    key = os.environ["FINANCIAL_MODELING_PREP_API_KEY"]
    out = {}

    # 1. Government debt of Cyprus and Ireland, 2005 to 2018 and to 2025
    debt = as_text(economics.get_government_debt_to_gdp_ratio(countries=["Cyprus", "Ireland"]))
    names = {"Cyprus": "Cyprus", "Ireland": "Ireland"}
    events = markers(("2008", "Lehman Brothers"), ("2013", "Cyprus bail-in"))
    out["cyb-debt"] = {
        "type": "tabs",
        "title": "Government debt of Cyprus and Ireland",
        "subtitle": "General government gross debt as a share of GDP, yearly",
        "note": [
            "Gross debt of the general government at the end of each year, against that year's GDP. In 2012 the Cypriot state put €1.8 billion into Laiki Bank, which is part of the rise that year.",
            "Ireland guaranteed its banks in September 2008 and recapitalised them with public money, which is most of its rise from 2008 to 2012.",
        ],
        "source": GMD,
        "tabs": [
            tab("2005 to 2018", line("Government debt", debt.loc["2005":"2018"], names, "percent", markers=events)),
            tab("2005 to 2025", line("Government debt", debt.loc["2005":"2025"], names, "percent", markers=events)),
        ],
    }

    # 2. European bank shares around the two deals of March 2013, 15 March 2013 = 100
    toolkit = Toolkit(["EUFN", "SAN"], api_key=key, start_date="2013-03-01", end_date="2013-04-30", benchmark_ticker=None)
    prices = as_text(toolkit.get_historical_data()["Adj Close"])
    prices = prices / prices.loc["2013-03-15"] * 100
    out["cyb-banks"] = {
        **line(
            "Shares of European banks and Banco Santander",
            prices,
            {"EUFN": "European banks", "SAN": "Banco Santander"},
            "number",
            1,
            markers=markers(("2013-03-18", "Levy agreed"), ("2013-03-25", "Second deal"), ("2013-03-28", "Banks reopen")),
        ),
        "subtitle": "Daily closing prices in US dollars, 1 March to 30 April 2013, 15 March 2013 = 100",
        "note": [
            "European banks is the iShares MSCI Europe Financials ETF (EUFN), which holds the shares of European banks and insurers; Banco Santander is its share listed in New York (SAN). Both are adjusted for dividends.",
            "The first deal was agreed in the early hours of Saturday 16 March, so the first trading day after it is Monday 18 March. The banks of Cyprus itself were closed from 16 to 28 March and its stock exchange too, so there are no Cypriot prices for these weeks.",
        ],
        "source": PRICES,
    }

    # 3. Real GDP (2008 = 100) and the unemployment rate of Cyprus, to 2018 and to 2025
    gdp = as_text(economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Cyprus"]))
    output = gdp / gdp.loc["2008"] * 100
    jobless = as_text(economics.get_unemployment_rate(countries=["Cyprus"], period="monthly"))
    yearly = markers(("2013", "Bail-in"))
    monthly = markers(("2013-03", "Bail-in"), ("2015-04", "Capital controls end"))
    out["cyb-economy"] = {
        "type": "tabs",
        "title": "Real GDP and unemployment in Cyprus",
        "subtitle": "Real GDP yearly, 2008 = 100, and the unemployment rate monthly",
        "note": [
            "Real GDP is the total output of the economy at constant prices, not output per person. It fell by about a ninth from 2011 to 2014.",
            "The unemployment rate is the OECD's monthly, seasonally adjusted rate. It had already risen from under 4% in 2008 to 15% in January 2013, before the bail-in.",
        ],
        "source": "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025) for real GDP; OECD for the unemployment rate",
        "tabs": [
            tab("Real GDP, 2008 to 2018", line("Real GDP of Cyprus", output.loc["2008":"2018"], {"Cyprus": "Real GDP"}, "number", 1, markers=yearly)),
            tab("Real GDP, 2008 to 2025", line("Real GDP of Cyprus", output.loc["2008":"2025"], {"Cyprus": "Real GDP"}, "number", 1, markers=yearly)),
            tab("Unemployment, 2008 to 2018", line("Unemployment rate of Cyprus", jobless.loc["2008-01":"2018-12"], {"Cyprus": "Unemployment rate"}, "percent", markers=monthly)),
            tab("Unemployment, 2008 to 2025", line("Unemployment rate of Cyprus", jobless.loc["2008-01":"2025-12"], {"Cyprus": "Unemployment rate"}, "percent", markers=monthly)),
        ],
    }

    # 4. Banco Santander and European banks around the resolution of Banco Popular, 6 June 2017 = 100
    toolkit = Toolkit(["SAN", "EUFN"], api_key=key, start_date="2017-05-01", end_date="2017-06-30", benchmark_ticker=None)
    prices = as_text(toolkit.get_historical_data()["Adj Close"])
    prices = prices / prices.loc["2017-06-06"] * 100
    out["cyb-popular"] = {
        **line(
            "Shares of Banco Santander and European banks",
            prices,
            {"SAN": "Banco Santander", "EUFN": "European banks"},
            "number",
            1,
            markers=markers(("2017-06-07", "Popular sold for €1")),
        ),
        "subtitle": "Daily closing prices in US dollars, 1 May to 30 June 2017, 6 June 2017 = 100",
        "note": [
            "Banco Popular's own shares were cancelled in the resolution and are not in the data, so the chart shows the buyer, Banco Santander (SAN, listed in New York), and the iShares MSCI Europe Financials ETF (EUFN). Both are adjusted for dividends.",
            "The window ends before Santander sold new shares in July 2017 to pay for Popular's losses.",
        ],
        "source": PRICES,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT.relative_to(OUTPUT.parent.parent.parent.parent)}: {', '.join(data['charts'])}")


if __name__ == "__main__":
    main()

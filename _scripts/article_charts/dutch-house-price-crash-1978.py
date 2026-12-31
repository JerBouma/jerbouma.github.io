"""The charts of /articles/dutch-house-price-crash-1978.

Writes assets/data/article-charts/dutch-house-price-crash-1978.json and nothing else. Dutch
house prices (OECD), long-term government bond yields (OECD) and inflation (Global Macro
Database) come from the Finance Toolkit's Economics module.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dutch-house-price-crash-1978.py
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

SLUG = "dutch-house-price-crash-1978"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

OECD = "OECD, Analytical house price indicators"
RATES = "OECD and Global Macro Database, long-term interest rates and inflation"
COUNTRY = "Netherlands"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, area=False, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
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


def from_peak(series: pd.Series, start: str, length: int) -> pd.Series:
    """The series from a quarter to some quarters after it, with that quarter at 100."""
    position = list(series.index).index(start)
    window = series.iloc[position : position + length + 1]
    return pd.Series((window / series.loc[start] * 100).values).reindex(range(length + 1))


def window(series: pd.Series, start: str, length: int) -> pd.Series:
    """The series from a quarter to some quarters after it, as it is."""
    position = list(series.index).index(start)
    return pd.Series(series.iloc[position : position + length + 1].values).reindex(range(length + 1))


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    out = {}

    real = economics.get_house_prices(countries=COUNTRY, quarterly=True, inflation_adjusted=True)[COUNTRY]
    nominal = economics.get_house_prices(countries=COUNTRY, quarterly=True)[COUNTRY]
    houses = pd.DataFrame({"Real": real, "Nominal": nominal})
    houses.index = houses.index.astype(str)

    # 1. Real house prices, 1970 to 1990
    boom = houses.loc["1970Q1":"1990Q4"]
    out["nhc-boom"] = line(
        "Dutch house prices after inflation",
        boom,
        {"Real": "Dutch house prices, real"},
        "number",
        1,
        area=True,
        subtitle="Index of house prices deflated by consumer prices, 2015 = 100, quarterly, 1970 to 1990",
        markers=[{"x": "1978Q2", "label": "Peak"}],
        note=[
            "The OECD index of Dutch house prices, divided by the deflator of household consumption, with 2015 at 100. It was 46.8 in the first quarter of 1975 and 80.3 at the peak in the second quarter of 1978, a rise of about 72% in three years and a quarter. In money prices rose by about 113% over the same quarters.",
        ],
        source=OECD,
    )

    # 2. Long-term yield and inflation, 1970 to 1990
    rate = economics.get_long_term_interest_rate(countries=COUNTRY, period="yearly", rounding=4)[COUNTRY]
    inflation = economics.get_inflation_rate(countries=COUNTRY, period="yearly")[COUNTRY]
    rate.index = rate.index.astype(str)
    inflation.index = inflation.index.astype(str)
    rates = pd.DataFrame({"Rate": rate, "Inflation": inflation}).loc["1970":"1990"]
    out["nhc-rates"] = line(
        "Dutch long-term interest rate and inflation",
        rates,
        {"Rate": "10-year government bond yield", "Inflation": "Inflation"},
        "percent",
        4,
        subtitle="Yearly averages, in percent, 1970 to 1990",
        markers=[{"x": "1978", "label": "Price peak"}, {"x": "1981", "label": "Top yield"}],
        note=[
            "The yield is the long-term interest rate for the Netherlands, the yield on 10-year government bonds, as a yearly average (OECD and Global Macro Database). Mortgage rates were higher, but moved with it. Inflation is the yearly change in consumer prices from the Global Macro Database.",
            "The gap between the two lines is a rough measure of the real interest rate. It was below zero in 1975, when inflation was 10.2% and the yield 8.3%, about 3.5 percentage points in 1978 and about 5 points from 1983 to 1985. The monthly yield peaked at 12.3% in September 1981.",
        ],
        source=RATES,
    )

    # 3. In money and after inflation from the 1978 peak
    peak = houses / houses.loc["1978Q2"] * 100
    peak_names = {"Nominal": "In money", "Real": "After inflation"}
    out["nhc-fall"] = {
        "type": "tabs",
        "title": "Dutch house prices from the 1978 peak",
        "subtitle": "OECD index of house prices, in money and deflated by consumer prices, second quarter of 1978 = 100, quarterly",
        "note": [
            "The same OECD index as in the first chart, in money (nominal) and deflated by the household consumption deflator, both set to 100 in the second quarter of 1978, the peak.",
            "In money, prices were about 33% below the peak at their low in the second quarter of 1982 and back above it in the second quarter of 1993. After inflation they were about 50% below the peak at their low in the first quarter of 1985 and back above it in the third quarter of 1998. In the fourth quarter of 2025 they were about twice the 1978 peak after inflation and about 6.4 times in money.",
        ],
        "source": OECD,
        "tabs": [
            tab(
                "1976 to 2000",
                line(
                    "Dutch house prices from the 1978 peak",
                    peak.loc["1976Q1":"2000Q4"],
                    peak_names,
                    "number",
                    1,
                    markers=[{"x": "1978Q2", "label": "Peak"}],
                ),
            ),
            tab(
                "1976 to 2025",
                line(
                    "Dutch house prices from the 1978 peak",
                    peak.loc["1976Q1":"2025Q4"],
                    peak_names,
                    "number",
                    1,
                    markers=[{"x": "1978Q2", "label": "Peak"}],
                ),
            ),
        ],
    }

    # 4. Then and Now: from the 2007 peak next to the 1978 peak, 72 quarters
    length = 72
    monthly = economics.get_long_term_interest_rate(countries=COUNTRY, period="quarterly", rounding=4)[COUNTRY]
    monthly.index = monthly.index.astype(str)
    from_1978 = pd.DataFrame(
        {
            "1978": from_peak(houses["Real"], "1978Q2", length),
            "2007": from_peak(houses["Real"], "2007Q4", length),
        }
    )
    yields = pd.DataFrame({"1978": window(monthly, "1978Q2", length), "2007": window(monthly, "2007Q4", length)})
    from_1978.index.name = yields.index.name = "Quarters from the peak"
    names = {"1978": "From 1978Q2", "2007": "From 2007Q4"}
    out["nhc-2008"] = {
        "type": "tabs",
        "title": "Dutch house prices after inflation from the 1978 and 2007 peaks",
        "subtitle": "By quarters from the peak, 72 quarters (to 1996Q2 and 2025Q4)",
        "note": [
            "House prices are the OECD index deflated by the household consumption deflator, each set to 100 in the quarter of its peak: the second quarter of 1978 and the fourth quarter of 2007. Both run for 72 quarters, which is up to the fourth quarter of 2025 for the later one.",
            "After 2007 real prices fell by about 26% to the first quarter of 2014 and were back above the peak in the second quarter of 2020, 50 quarters after it. After 1978 they fell by about half and took 81 quarters. The bond yield is the OECD's long-term interest rate, the quarterly average of the 10-year government bond yield.",
        ],
        "source": "OECD, Analytical house price indicators; OECD and Global Macro Database, long-term interest rates",
        "tabs": [
            tab(
                "House prices",
                line(
                    "Dutch house prices after inflation from the 1978 and 2007 peaks",
                    from_1978,
                    names,
                    "number",
                    1,
                    subtitle="Real house price index, quarter of the peak = 100, by quarters from the peak",
                ),
            ),
            tab(
                "Bond yields",
                line(
                    "Dutch 10-year government bond yield from the 1978 and 2007 peaks",
                    yields,
                    names,
                    "percent",
                    4,
                    subtitle="Quarterly average, in percent, by quarters from the house price peak",
                ),
            ),
        ],
    }
    return out


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1) + "\n")
    print(f"wrote {OUTPUT}")

"""The charts of /articles/uk-debt-after-napoleonic-wars.

Writes assets/data/article-charts/uk-debt-after-napoleonic-wars.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/uk-debt-after-napoleonic-wars.py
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

SLUG = "uk-debt-after-napoleonic-wars"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMDB = "Global Macro Database"

NAMES = {
    "UK Public sector debt": "Debt",
    "UK Public sector debt (as a % of nominal GDP: measure 1)": "Debt to GDP",
    "Central Government Gross Debt (Financial year end, market value £mn)": "Market value",
    "Nominal UK GDP at market prices (£mn)": "Nominal GDP",
    "GDP deflator at market prices": "Deflator",
    "Consumer price index": "Consumer prices",
    "Consols / long-term government bond yields": "Consol yield",
    "Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)": "Balance",
}


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=1, area=False, kind="line", **extra) -> dict:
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


def millennium() -> pd.DataFrame:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(series=list(NAMES))
    data.index = data.index.astype(str)
    data = data[list(NAMES)].rename(columns=NAMES)
    # output at constant prices, on the same borders as the nominal GDP behind the debt ratio
    data["Real GDP"] = data["Nominal GDP"] / data["Deflator"]
    # a consol is a perpetual bond, so its yield times its market price is the coupon paid on it
    data["Interest"] = data["Market value"] * data["Consol yield"] / data["Nominal GDP"]
    data["Before interest"] = data["Balance"] + data["Interest"]
    return data


def recent() -> pd.Series:
    """Government debt as a share of GDP in the Global Macro Database, from the last year of the millennium data."""
    economics = Economics(start_date="2016-01-01", end_date="2025-12-31")
    ratio = economics.get_government_debt_to_gdp_ratio(countries="United Kingdom")["United Kingdom"]
    ratio.index = ratio.index.astype(str)
    return ratio


def since_peak(series: pd.Series, peak: str, end: str, length: int) -> list:
    """The series from its peak year, padded with gaps to the same length."""
    part = list(series.loc[peak:end])
    return part + [np.nan] * (length - len(part))


def charts() -> dict:
    data = millennium()
    out = {}

    first = data.loc["1700":"1913"]
    out["nd-debt"] = {
        "type": "tabs",
        "title": "Public debt of the United Kingdom",
        "subtitle": "Public sector debt as a share of nominal GDP and in millions of pounds at face value, yearly, 1700 to 1913",
        "note": [
            "The share of GDP is the dataset's first measure, which divides the debt by the nominal GDP of the United Kingdom on its borders of the time. Its second measure differs before 1817, the year the British and Irish exchequers were merged, and puts 1816 at 214%.",
            "The debt is counted at face value. Much of the war borrowing was in 3% stock sold well below its face value, so the debt grew by more than the cash that was raised.",
            "GDP before 1870 is a reconstruction from output per sector, so the share of a single year is less certain than the path over decades.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Share of GDP", line("Public sector debt of the United Kingdom as a share of GDP", first, {"Debt to GDP": "Debt to GDP"}, "percent", 4, area=True)),
            tab("In pounds", line("Public sector debt of the United Kingdom in millions of pounds", first, {"Debt": "Debt (£ million)"}, "number", 1, area=True)),
        ],
    }

    budget = data.loc["1790":"1913"]
    out["nd-budget"] = {
        "type": "tabs",
        "title": "Budget balance of the United Kingdom",
        "subtitle": "Public sector net lending (+) or borrowing (-), the estimated interest on the debt and the balance before interest, as a share of nominal GDP, yearly, 1790 to 1913",
        "note": [
            "The interest charge is my estimate: the market value of the central government's debt times the consol yield. A consol is a perpetual bond, so its yield times its price is the coupon paid on it. For 1822 that gives £29.4 million.",
            "The balance before interest is net lending plus that interest charge, the primary balance in modern terms.",
            "The deficit of 1835 is the loan that paid the compensation to slave owners under the Slavery Abolition Act of 1833. Those of 1854 to 1856 and 1899 to 1902 are the Crimean and Boer wars.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Budget balance", line("Public sector net lending or borrowing of the United Kingdom", budget, {"Balance": "Budget balance"}, "percent", 4, kind="bar")),
            tab("Before interest", line("Interest on the debt and the budget balance before interest", budget, {"Before interest": "Balance before interest", "Interest": "Interest on the debt"}, "percent", 4)),
        ],
    }

    prices = (data[["Consumer prices"]] / data["Consumer prices"].loc["1815"] * 100).loc["1790":"1913"]
    out["nd-yields"] = {
        "type": "tabs",
        "title": "Consol yield and consumer prices in the United Kingdom",
        "subtitle": "Yield on consols, yearly average, and the consumer price index with 1815 = 100, 1790 to 1913",
        "note": [
            "Consols were perpetual government bonds: they paid a fixed coupon and had no redemption date, although the government could redeem them at face value. The yield is the coupon divided by the market price.",
            "The series follows the 3% consol until 1888, then the 2.75% consol and from 1903 the 2.5% consol, as the coupon was lowered.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Consol yield", line("Yield on consols", data.loc["1790":"1913"], {"Consol yield": "Consol yield"}, "percent", 4)),
            tab("Consumer prices", line("Consumer price index of the United Kingdom", prices, {"Consumer prices": "Consumer prices"}, "number", 1, area=True)),
        ],
    }

    growth = data[["Debt", "Nominal GDP", "Real GDP", "Deflator"]]
    growth = (growth / growth.loc["1822"] * 100).loc["1822":"1913"]
    out["nd-growth"] = {
        "type": "tabs",
        "title": "Debt, output and prices in the United Kingdom",
        "subtitle": "Public sector debt at face value and nominal GDP, and nominal GDP split into output at constant prices and the GDP deflator, as an index with 1822 = 100 on a logarithmic scale, yearly, 1822 to 1913",
        "note": [
            "1822 is the year in which the debt was largest against GDP, at 194%.",
            "Real GDP here is nominal GDP divided by the GDP deflator, so that it covers the same borders as the GDP behind the debt ratio.",
            "From 1815, the last year of the wars, to 1913 the debt fell 20.4% and nominal GDP grew 4.6 times.",
            "In logarithms, growth accounts for 89% of the fall in the debt ratio from 1822 to 1913 and repayment for 11%. Nominal GDP grew 1.9% a year and the consol yield averaged 3.1%.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Debt and GDP", line("Public sector debt and nominal GDP of the United Kingdom", growth, {"Nominal GDP": "Nominal GDP", "Debt": "Debt"}, "number", 1, log=True, min=50, max=1000)),
            tab("Output and prices", line("Real GDP and the GDP deflator of the United Kingdom", growth, {"Real GDP": "Real GDP", "Deflator": "GDP deflator"}, "number", 1, log=True, min=50, max=1000)),
        ],
    }

    length = 1913 - 1822 + 1
    years = pd.DataFrame(
        {
            "After 1822": since_peak(data["Debt to GDP"], "1822", "1913", length),
            "After 1946": since_peak(data["Debt to GDP"], "1946", "1990", length),
        },
        index=range(length),
    )
    later = data[["Debt", "Real GDP", "Deflator"]]
    later = (later / later.loc["1946"] * 100).loc["1946":"1990"]
    whole = pd.DataFrame(index=[str(year) for year in range(1946, 2026)])
    whole["Millennium"] = data["Debt to GDP"].loc["1946":"2016"]
    whole["Recent"] = recent()
    out["nd-then-now"] = {
        "type": "tabs",
        "title": "Public debt of the United Kingdom after two peaks",
        "subtitle": "Public sector debt as a share of GDP by years since the peak (1822 to 1913 and 1946 to 1990); debt, real GDP and the GDP deflator as an index with 1946 = 100 on a logarithmic scale; and the consol yield, yearly, 1946 to 1990; and the debt as a share of GDP by year, 1946 to 2025",
        "note": [
            "Year 0 is 1822 for the first line and 1946 for the second. The second line stops at year 44, which is 1990, the lowest value after 1946.",
            "Real GDP is nominal GDP divided by the GDP deflator.",
            "The tab for 1946 to 2025 has two series. The Bank of England's measure of public sector debt ends in 2016, and the Global Macro Database's government debt, gross debt on another definition, runs from 2016 to 2025. They are 0.5 percentage points apart in 2016 and further apart in some earlier years.",
        ],
        "source": f"{SOURCE}; {GMDB}",
        "tabs": [
            tab("Years since the peak", line("Public sector debt as a share of GDP, by years since the peak", years, {"After 1822": "After 1822", "After 1946": "After 1946"}, "percent", 4)),
            tab("Debt, output and prices", line("Public sector debt, real GDP and the GDP deflator of the United Kingdom", later, {"Deflator": "GDP deflator", "Debt": "Debt", "Real GDP": "Real GDP"}, "number", 1, log=True, min=50, max=5000)),
            tab("Consol yield", line("Yield on consols", data.loc["1946":"1990"], {"Consol yield": "Consol yield"}, "percent", 4)),
            tab("1946 to 2025", line("Debt of the United Kingdom as a share of GDP, 1946 to 2025", whole, {"Millennium": "Public sector debt (Bank of England)", "Recent": "Government debt (Global Macro Database)"}, "percent", 4)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

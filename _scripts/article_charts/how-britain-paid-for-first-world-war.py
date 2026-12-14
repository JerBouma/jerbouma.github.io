"""The charts of /articles/how-britain-paid-for-first-world-war.

Writes assets/data/article-charts/how-britain-paid-for-first-world-war.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/how-britain-paid-for-first-world-war.py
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

SLUG = "how-britain-paid-for-first-world-war"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMDB = "Global Macro Database"

NAMES = {
    "Public sector Total Managed Expenditure": "Spending (£mn)",
    "Public Sector Total Receipts": "Receipts (£mn)",
    "Public sector Total Managed Expenditure (as a % of nominal GDP)": "Spending",
    "Public Sector Total Receipts (as a % of nominal GDP)": "Receipts",
    "Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)": "Balance",
    "UK Public sector debt": "Debt",
    "UK Public sector debt (as a % of nominal GDP: measure 1)": "Debt to GDP",
    "Central Government Gross Debt (Financial year end, market value £mn)": "Market value",
    "Nominal UK GDP at market prices (£mn)": "Nominal GDP",
    "GDP deflator at market prices": "Deflator",
    "Consumer price index": "Consumer prices",
    "Consumer price inflation": "Inflation",
    "Broad Money": "Broad money",
    "Notes and coin in circulation": "Notes and coin",
    "Consols / long-term government bond yields": "Consol yield",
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
    return data


def by_war_year(data: pd.DataFrame, column: str, rebase: bool = False) -> pd.DataFrame:
    """A column over the eight years from the last year of peace, for both world wars."""
    first = data[column].loc["1913":"1920"]
    second = data[column].loc["1938":"1945"]
    if rebase:
        first, second = first / first.iloc[0] * 100, second / second.iloc[0] * 100
    return pd.DataFrame({"First": list(first), "Second": list(second)}, index=range(len(first)))


def recent() -> pd.Series:
    """Government debt as a share of GDP in the Global Macro Database, from the last year of the millennium data."""
    economics = Economics(start_date="2016-01-01", end_date="2025-12-31")
    ratio = economics.get_government_debt_to_gdp_ratio(countries="United Kingdom")["United Kingdom"]
    ratio.index = ratio.index.astype(str)
    return ratio


def charts() -> dict:
    data = millennium()
    out = {}

    budget = data.loc["1900":"1930"]
    out["ww1-budget"] = {
        "type": "tabs",
        "title": "Public spending and receipts of the United Kingdom",
        "subtitle": "Total managed expenditure and total receipts of the public sector, and net lending (+) or borrowing (-), as a share of nominal GDP, yearly, 1900 to 1930",
        "note": [
            "Spending is total managed expenditure and receipts are mostly taxes. Both are on a national accounts basis, so the loans that Britain made to its allies and dominions are not in the spending.",
            "The gap between the two lines is the budget balance on the second tab. The deficits of 1900 to 1902 are the Boer War.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Spending and receipts", line("Public spending and receipts of the United Kingdom as a share of GDP", budget, {"Spending": "Spending", "Receipts": "Receipts"}, "percent", 4)),
            tab("Budget balance", line("Public sector net lending or borrowing of the United Kingdom", budget, {"Balance": "Budget balance"}, "percent", 4, kind="bar")),
        ],
    }

    debt = data.loc["1900":"1938"]
    whole = pd.DataFrame(index=[str(year) for year in range(1900, 2026)])
    whole["Millennium"] = data["Debt to GDP"].loc["1900":"2016"]
    whole["Recent"] = recent()
    out["ww1-debt"] = {
        "type": "tabs",
        "title": "Public debt of the United Kingdom",
        "subtitle": "Public sector debt as a share of nominal GDP and in millions of pounds at face value, and the yield on consols, yearly, 1900 to 1938; and the debt as a share of GDP, 1900 to 2025",
        "note": [
            "The debt is counted at face value at the end of the calendar year and includes what Britain borrowed in the United States. The share of GDP is the dataset's first measure.",
            "Consols were perpetual government bonds with a fixed coupon of 2.5%. The yield is the coupon divided by the yearly average market price, and stands for the rate at which the government could borrow for the long term.",
            "The tab for 1900 to 2025 has two series. The Bank of England's measure of public sector debt ends in 2016, and the Global Macro Database's government debt, gross debt on another definition, runs from 2016 to 2025. They are 0.5 percentage points apart in 2016 and further apart in some earlier years.",
        ],
        "source": f"{SOURCE}; {GMDB}",
        "tabs": [
            tab("Share of GDP", line("Public sector debt of the United Kingdom as a share of GDP", debt, {"Debt to GDP": "Debt to GDP"}, "percent", 4, area=True)),
            tab("In pounds", line("Public sector debt of the United Kingdom in millions of pounds", debt, {"Debt": "Debt (£ million)"}, "number", 1, area=True)),
            tab("Consol yield", line("Yield on consols", debt, {"Consol yield": "Consol yield"}, "percent", 4)),
            tab("1900 to 2025", line("Debt of the United Kingdom as a share of GDP, 1900 to 2025", whole, {"Millennium": "Public sector debt (Bank of England)", "Recent": "Government debt (Global Macro Database)"}, "percent", 4)),
        ],
    }

    money = data[["Consumer prices", "Broad money", "Notes and coin"]]
    money = (money / money.loc["1913"] * 100).loc["1900":"1930"]
    out["ww1-prices"] = {
        "type": "tabs",
        "title": "Consumer prices and money in the United Kingdom",
        "subtitle": "Consumer price index, broad money and notes and coin in circulation as an index with 1913 = 100, and consumer price inflation, yearly, 1900 to 1930",
        "note": [
            "Broad money is notes and coin plus bank deposits. Notes and coin include the Treasury's currency notes of £1 and 10 shillings, which were issued from August 1914.",
            "Inflation is the change of the consumer price index on the year before.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Prices and money", line("Consumer prices, broad money and notes and coin in the United Kingdom", money, {"Notes and coin": "Notes and coin", "Consumer prices": "Consumer prices", "Broad money": "Broad money"}, "number", 1)),
            tab("Inflation", line("Consumer price inflation in the United Kingdom", data.loc["1900":"1930"], {"Inflation": "Inflation"}, "percent", 4, kind="bar")),
        ],
    }

    after = data[["Debt", "Nominal GDP", "Real GDP", "Deflator"]]
    after = (after / after.loc["1920"] * 100).loc["1920":"1938"]
    out["ww1-after"] = {
        "type": "tabs",
        "title": "Debt, output and prices in the United Kingdom after the war",
        "subtitle": "Public sector debt at face value, nominal GDP, real GDP and the GDP deflator as an index with 1920 = 100, 1920 to 1938; and the estimated interest on the debt as a share of nominal GDP, yearly, 1913 to 1938",
        "note": [
            "1920 is the first year after the war with a budget surplus and the year in which prices peaked.",
            "Real GDP here is nominal GDP divided by the GDP deflator, so that it covers the same borders as the GDP behind the debt ratio. Southern Ireland left the United Kingdom in 1922.",
            "The interest charge is my estimate: the market value of the central government's debt times the consol yield. It treats all debt as consols, which overstates the interest on Treasury bills and understates it on the 5% War Loan. For 1923 it gives £322 million.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Debt and GDP", line("Public sector debt and nominal GDP of the United Kingdom", after, {"Debt": "Debt", "Nominal GDP": "Nominal GDP"}, "number", 1)),
            tab("Output and prices", line("Real GDP and the GDP deflator of the United Kingdom", after, {"Real GDP": "Real GDP", "Deflator": "GDP deflator"}, "number", 1)),
            tab("Interest", line("Estimated interest on the public debt of the United Kingdom", data.loc["1913":"1938"], {"Interest": "Interest on the debt"}, "percent", 4, area=True)),
        ],
    }

    names = {"First": "First World War", "Second": "Second World War"}
    out["ww1-then-now"] = {
        "type": "tabs",
        "title": "The United Kingdom in two world wars",
        "subtitle": "Total receipts of the public sector as a share of nominal GDP, the consumer price index with the last year of peace = 100, and the yield on consols, by years since the last year of peace (1913 to 1920 and 1938 to 1945)",
        "note": [
            "Year 0 is 1913 for the First World War and 1938 for the Second, the last full years of peace. Year 7 is 1920 and 1945.",
            "Consumer prices in the Second World War were held down by rationing, price controls and subsidies on food, so the index understates the pressure on prices.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Receipts", line("Public sector receipts as a share of GDP, by years since the last year of peace", by_war_year(data, "Receipts"), names, "percent", 4, xname="Years since the last year of peace")),
            tab("Consumer prices", line("Consumer price index, by years since the last year of peace", by_war_year(data, "Consumer prices", rebase=True), names, "number", 1, xname="Years since the last year of peace")),
            tab("Consol yield", line("Yield on consols, by years since the last year of peace", by_war_year(data, "Consol yield"), names, "percent", 4, xname="Years since the last year of peace")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

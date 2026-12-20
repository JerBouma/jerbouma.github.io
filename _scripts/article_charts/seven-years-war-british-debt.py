"""The charts of /articles/seven-years-war-british-debt.

Writes assets/data/article-charts/seven-years-war-british-debt.json and nothing else.
All series come from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/seven-years-war-british-debt.py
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

SLUG = "seven-years-war-british-debt"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

MILLENNIUM = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD = "Global Macro Database"
DEBT = "UK Public sector debt"
DEBT_GDP = "UK Public sector debt (as a % of nominal GDP: measure 1)"
BORROWING = "Public Sector Net Lending(+)/Borrowing(-)"
YIELD = "Consols / long-term government bond yields"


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


def charts() -> dict:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(series=[DEBT, DEBT_GDP, BORROWING, YIELD])
    data.index = data.index.astype(str).astype(int)
    data = data.astype(float)

    century = Economics(start_date="1700-01-01", end_date="1800-12-31")
    budget = pd.DataFrame(
        {
            "Spending": century.get_government_expenditure(countries=["United Kingdom"])["United Kingdom"],
            "Revenue": century.get_government_revenue(countries=["United Kingdom"])["United Kingdom"],
            "Spending to GDP": century.get_government_expenditure_to_gdp_ratio(countries=["United Kingdom"])["United Kingdom"],
            "Revenue to GDP": century.get_government_revenue_to_gdp_ratio(countries=["United Kingdom"])["United Kingdom"],
        }
    ).astype(float)
    budget.index = budget.index.astype(str).astype(int)
    out = {}

    debt = data.loc[1740:1775]
    out["syw-debt"] = {
        "type": "tabs",
        "title": "Public debt of Great Britain",
        "subtitle": "At the end of each year, 1740 to 1775: in millions of pounds and as a share of nominal GDP",
        "note": [
            "The debt is counted at face value. On the dataset's second measure of GDP, which is smaller, the same debt is 77.4% of GDP in 1755 and 118.7% in 1763.",
            "GDP before 1870 is reconstructed from output per sector, so the ratio of a single year can be a few points off.",
        ],
        "source": MILLENNIUM,
        "tabs": [
            tab("Millions of pounds", line("Public debt", debt, {DEBT: "Public debt"}, "number", 1, area=True)),
            tab("Share of GDP", line("Public debt to GDP", debt, {DEBT_GDP: "Public debt"}, "percent", 4, area=True)),
        ],
    }

    war = budget.loc[1750:1770]
    out["syw-budget"] = {
        "type": "tabs",
        "title": "Government spending and revenue",
        "subtitle": "Great Britain, yearly, 1750 to 1770: in millions of pounds and as a share of GDP",
        "note": [
            "Revenue is what the government received in taxes and other income in the year, without the money it borrowed. Spending includes the interest on the debt.",
            "The gap between the two lines over 1756 to 1763 adds up to £56.4 million, close to the £56.6 million of borrowing that the Bank of England's dataset gives for the same years. Revenue paid for 57% of the spending of those years.",
            "Against the average spending of 1750 to 1754, the war cost an extra £78.1 million over 1756 to 1763, and the rise in revenue covered 18% of that.",
        ],
        "source": GMD,
        "tabs": [
            tab("Millions of pounds", line("Spending and revenue", war, {"Spending": "Spending", "Revenue": "Revenue"}, "number", 1)),
            tab("Share of GDP", line("Spending and revenue to GDP", war, {"Spending to GDP": "Spending", "Revenue to GDP": "Revenue"}, "percent", 4)),
        ],
    }

    rates = data.loc[1750:1770, [YIELD]]
    borrowed = (-data[BORROWING]).loc[1750:1770].to_frame("Borrowed")
    out["syw-yield"] = {
        "type": "tabs",
        "title": "Consol yield and yearly borrowing",
        "subtitle": "Great Britain, 1750 to 1770: yield on 3% government annuities and consols as the average of each year, and what the government borrowed in each year in millions of pounds",
        "note": [
            "The yield is that on the 3% perpetual annuities up to 1753 and on consols from 1756, as the average of the year. Within a year the price moved more than the average shows.",
            "The yearly borrowing is the dataset's public sector net borrowing with the sign turned around. A bar below zero is a year in which the government received more than it spent.",
        ],
        "source": MILLENNIUM,
        "tabs": [
            tab("Consol yield", line("Consol yield", rates, {YIELD: "Consol yield"}, "percent", 4)),
            tab("Borrowed per year", line("Borrowed per year", borrowed, {"Borrowed": "Borrowed in the year"}, "number", 1, kind="bar")),
        ],
    }

    burden = (data[DEBT] / budget["Revenue"]).loc[1750:1775].to_frame("Years")
    # up to 2025: the millennium data ends in 2016, after that both ratios to GDP from the Global Macro Database
    longer = Economics(start_date="1700-01-01", end_date="2016-12-31")
    revenue = longer.get_government_revenue(countries=["United Kingdom"])["United Kingdom"].astype(float)
    revenue.index = revenue.index.astype(str).astype(int)
    # the revenue of 1847 is less than half that of the years around it, so that year is left out
    revenue[1847] = np.nan
    recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
    debt_ratio = recent.get_government_debt_to_gdp_ratio(countries="United Kingdom")["United Kingdom"]
    revenue_ratio = recent.get_government_revenue_to_gdp_ratio(countries=["United Kingdom"])["United Kingdom"]
    debt_ratio.index = debt_ratio.index.astype(str).astype(int)
    revenue_ratio.index = revenue_ratio.index.astype(str).astype(int)
    to_2025 = pd.concat(
        [(data[DEBT] / revenue).loc[1750:2016], (debt_ratio / revenue_ratio).astype(float).loc[2017:2025]]
    ).to_frame("Years")
    out["syw-burden"] = {
        "type": "tabs",
        "title": "Public debt in years of government revenue",
        "subtitle": "Great Britain, then the United Kingdom: public debt at the end of the year divided by the government's revenue of that year, 1750 to 1775 and 1750 to 2025",
        "note": [
            "The debt is from the Bank of England's dataset and the revenue from the Global Macro Database. Both are in millions of pounds of the year itself. The Bank of England's dataset ends in 2016, so from 2017 the value is the Global Macro Database's debt to GDP divided by its revenue to GDP.",
            "A value of 10 means the debt was as large as ten years of everything the government received. The revenue of 1847 is less than half that of the years around it in the Global Macro Database, so that year is left out.",
        ],
        "source": f"{MILLENNIUM}; {GMD}",
        "tabs": [
            tab("1750 to 1775", line("Public debt in years of government revenue", burden, {"Years": "Debt divided by yearly revenue"}, "number", 1, area=True)),
            tab("1750 to 2025", line("Public debt in years of government revenue", to_2025, {"Years": "Debt divided by yearly revenue"}, "number", 1, area=True)),
        ],
    }

    years = list(range(9))
    index = pd.Index(years, name="Years since the last year of peace")
    two_wars = pd.DataFrame(
        {
            "From 1755": [data[DEBT][1755 + n] / data[DEBT][1755] * 100 for n in years],
            "From 1775": [data[DEBT][1775 + n] / data[DEBT][1775] * 100 for n in years],
        },
        index=index,
    )
    two_yields = pd.DataFrame(
        {
            "From 1755": [data[YIELD][1755 + n] for n in years],
            "From 1775": [data[YIELD][1775 + n] for n in years],
        },
        index=index,
    )
    names = {"From 1755": "1755 to 1763", "From 1775": "1775 to 1783"}
    out["syw-two-wars"] = {
        "type": "tabs",
        "title": "Public debt and consol yield in two wars",
        "subtitle": "Great Britain, by years since the last year of peace, 1755 to 1763 and 1775 to 1783: public debt with the last year of peace = 100, and the consol yield as the average of each year",
        "note": [
            "Year 0 is 1755 for the Seven Years' War and 1775 for the American war, and year 8 is the year of the peace, 1763 and 1783.",
            "The debt is counted at face value. In the American war much of it was sold well below 100, so the money raised was less than the face value added.",
        ],
        "source": MILLENNIUM,
        "tabs": [
            tab("Debt", line("Public debt", two_wars, names, "number", 1, xname="Years since the last year of peace", directLabels=False)),
            tab("Consol yield", line("Consol yield", two_yields, names, "percent", 4, xname="Years since the last year of peace", directLabels=False)),
        ],
    }
    return out


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")

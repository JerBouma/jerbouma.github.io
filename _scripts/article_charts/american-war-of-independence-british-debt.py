"""The charts of /articles/american-war-of-independence-british-debt.

Writes assets/data/article-charts/american-war-of-independence-british-debt.json and nothing else.
The millennium data and the Global Macro Database need no key; the OECD long-term rate is read
through the same Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/american-war-of-independence-british-debt.py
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

SLUG = "american-war-of-independence-british-debt"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

MILLENNIUM = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD = "Global Macro Database"
OECD = "OECD, long-term interest rates"
DEBT = "UK Public sector debt"
DEBT_GDP = "UK Public sector debt (as a % of nominal GDP: measure 1)"
BORROWING = "Public Sector Net Lending(+)/Borrowing(-)"
BORROWING_GDP = "Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)"
YIELD = "Consols / long-term government bond yields"

WAR_MARKS = [
    {"x": "1778", "label": "France joins"},
    {"x": "1781", "label": "Yorktown"},
    {"x": "1783", "label": "Peace"},
]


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
    data = economics.get_millennium_of_macroeconomic_data(series=[DEBT, DEBT_GDP, BORROWING, BORROWING_GDP, YIELD])
    data.index = data.index.astype(str).astype(int)
    data = data.astype(float)
    out = {}

    # borrowing with the sign turned around: a positive number is money borrowed
    borrowed = pd.DataFrame(
        {"Borrowed": -data[BORROWING], "Borrowed to GDP": -data[BORROWING_GDP]}
    ).loc[1770:1795]
    out["awi-borrowing"] = {
        "type": "tabs",
        "title": "What the British government borrowed each year",
        "subtitle": "Great Britain, 1770 to 1795: public sector net borrowing in millions of pounds and as a share of nominal GDP",
        "note": [
            "This is the dataset's public sector net lending with the sign turned around, so a bar above zero is money borrowed and a bar below zero a year in which revenue was larger than spending.",
            "The borrowing is the cash shortfall of the year. Over 1776 to 1783 it adds up to about £73 million, while the debt at face value grew by about £119 million. Loans sold below their face value, such as the loan of 1781, explain part of that gap; the two series are also built from different accounts.",
        ],
        "source": MILLENNIUM,
        "tabs": [
            tab("Millions of pounds", line("Borrowed per year", borrowed, {"Borrowed": "Borrowed in the year"}, "number", 1, kind="bar", markers=WAR_MARKS)),
            tab("Share of GDP", line("Borrowed per year to GDP", borrowed, {"Borrowed to GDP": "Borrowed in the year"}, "percent", 4, kind="bar", markers=WAR_MARKS)),
        ],
    }

    # the consol yield, and up to 2025: the millennium data ends in 2016, after that the OECD's
    # yearly long-term rate of the United Kingdom (a 10-year gilt)
    oecd = Economics(start_date="2016-01-01", end_date="2025-12-31")
    long_rate = oecd.get_long_term_interest_rate(period="yearly")["United Kingdom"].astype(float)
    long_rate.index = long_rate.index.year
    short = data.loc[1760:1800, [YIELD]].rename(columns={YIELD: "Yield"})
    to_2025 = pd.concat([data[YIELD].loc[1760:2016], long_rate.loc[2017:2025]]).to_frame("Yield")
    out["awi-yield"] = {
        "type": "tabs",
        "title": "Yield on British government debt",
        "subtitle": "Consols as the average of each year, 1760 to 1800, and long-term government bonds from 1760 to 2025",
        "note": [
            "In the eighteenth century the yield is that of the 3% consols, the price of which is £3 divided by the yield. A yield of 3.4% means a price of about £89 for £100 of face value, a yield of 5.3% a price of about £57. Later the series follows consols after their conversion of 1888 and, in recent decades, long-dated gilts.",
            "The Bank of England's dataset ends in 2016. From 2017 the line is the OECD's yearly average of the 10-year gilt yield, which was 4.6% in 2025 and 4.5% in December 2025. Part of the step from 2016 to 2017 comes from the change of series, not from the market.",
        ],
        "source": f"{MILLENNIUM}; {OECD}",
        "tabs": [
            tab("1760 to 1800", line("Consol yield", short, {"Yield": "Consol yield"}, "percent", 4, markers=WAR_MARKS[:1] + [WAR_MARKS[2], {"x": "1786", "label": "Sinking fund"}])),
            tab("1760 to 2025", line("Long-term government bond yield", to_2025, {"Yield": "Long-term yield"}, "percent", 4, markers=[{"x": "1781", "label": "Yorktown"}])),
        ],
    }

    debt = data.loc[1765:1800, [DEBT, DEBT_GDP]]
    out["awi-debt"] = {
        "type": "tabs",
        "title": "Public debt of Great Britain",
        "subtitle": "At the end of each year, 1765 to 1800: in millions of pounds and as a share of nominal GDP",
        "note": [
            "The debt is counted at face value, not at what lenders paid for it.",
            "GDP before 1870 is reconstructed from output per sector, so the ratio of a single year can be a few points off.",
        ],
        "source": MILLENNIUM,
        "tabs": [
            tab("Share of GDP", line("Public debt to GDP", debt, {DEBT_GDP: "Public debt"}, "percent", 4, area=True, markers=[WAR_MARKS[2], {"x": "1793", "label": "War with France"}])),
            tab("Millions of pounds", line("Public debt", debt, {DEBT: "Public debt"}, "number", 1, area=True, markers=[WAR_MARKS[2], {"x": "1793", "label": "War with France"}])),
        ],
    }

    century = Economics(start_date="1700-01-01", end_date="1800-12-31")
    budget = pd.DataFrame(
        {
            "Spending": century.get_government_expenditure(countries=["United Kingdom"])["United Kingdom"],
            "Revenue": century.get_government_revenue(countries=["United Kingdom"])["United Kingdom"],
        }
    ).astype(float)
    budget.index = budget.index.astype(str).astype(int)
    budget = budget.loc[1775:1795]
    out["awi-budget"] = {
        "type": "line",
        "title": "Government spending and revenue",
        "subtitle": "Great Britain, yearly, 1775 to 1795, in millions of pounds",
        "x": [str(year) for year in budget.index],
        "series": [
            {"name": "Spending", "data": values(budget["Spending"], 2)},
            {"name": "Revenue", "data": values(budget["Revenue"], 2)},
        ],
        "format": "number",
        "markers": [{"x": "1784", "label": "Pitt"}, {"x": "1786", "label": "Sinking fund"}, {"x": "1793", "label": "War with France"}],
        "note": [
            "Revenue is what the government received in taxes and other income, without the money it borrowed. Spending includes the interest on the debt.",
            "Revenue rose by about 45% between 1783 and 1791. Spending fell back to about two thirds of its level of 1784 by 1786 and stayed near that level until 1792.",
        ],
        "source": GMD,
    }

    years = list(range(16))
    index = pd.Index(years, name="Years since the peace")
    peaces = pd.DataFrame(
        {
            "From 1783": [data[YIELD][1783 + n] for n in years],
            "From 1918": [data[YIELD][1918 + n] for n in years],
        },
        index=index,
    )
    peaces.loc[peaces.index > 10, "From 1783"] = np.nan  # war with France again from 1793
    out["awi-two-peaces"] = {
        "type": "line",
        "title": "Consol yield after two wars",
        "subtitle": "Great Britain and the United Kingdom, by years since the peace, from 1783 to 1793 and from 1918 to 1933, average of each year",
        "x": [str(year) for year in index],
        "xname": "Years since the peace",
        "series": [
            {"name": "From 1783", "data": values(peaces["From 1783"])},
            {"name": "From 1918", "data": values(peaces["From 1918"])},
        ],
        "format": "percent",
        "directLabels": False,
        "markers": [{"x": "9", "label": "1792"}, {"x": "14", "label": "1932 conversion"}],
        "note": [
            "Year 0 is 1783, the peace with the United States and France, and 1918, the armistice. The line from 1783 stops in 1793, when Britain went to war with France again.",
            "Before the wars the yield was 3.4% in 1775 and 3.4% in 1913. It was back at that level in 1792, after nine years, and in 1933, after fifteen.",
        ],
        "source": MILLENNIUM,
    }
    return out


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")

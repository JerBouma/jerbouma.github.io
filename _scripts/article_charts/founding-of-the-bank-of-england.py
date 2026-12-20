"""The charts of /articles/founding-of-the-bank-of-england.

Writes assets/data/article-charts/founding-of-the-bank-of-england.json and nothing else.
All series come from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/founding-of-the-bank-of-england.py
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

SLUG = "founding-of-the-bank-of-england"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

MILLENNIUM = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD = "Global Macro Database"
DEBT = "UK Public sector debt"
DEBT_GDP = "UK Public sector debt (as a % of nominal GDP: measure 1)"
BORROWING = "Public Sector Net Lending(+)/Borrowing(-)"
YIELD = "Consols / long-term government bond yields"
BANK_RATE = "Bank Rate"
BALANCE = "Bank of England Balance sheet (% of nominal GDP)"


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
    data = economics.get_millennium_of_macroeconomic_data(
        series=[DEBT, DEBT_GDP, BORROWING, YIELD, BANK_RATE, BALANCE]
    )
    data.index = data.index.astype(str).astype(int)
    data = data.astype(float)
    out = {}

    debt = data.loc[1691:1720, [DEBT]]
    borrowed = (-data[BORROWING]).loc[1689:1720].to_frame("Borrowed")
    out["f94-debt"] = {
        "type": "tabs",
        "title": "Public debt and yearly borrowing",
        "subtitle": "England, millions of pounds: public debt at the end of each year, 1691 to 1720, and what the government borrowed in each year, 1689 to 1720",
        "note": [
            "The debt is counted at face value. The yearly borrowing is the dataset's public sector net borrowing with the sign turned around, so a bar above zero is a year in which the government spent more than it received.",
            "The two series do not add up exactly: the debt of 1712, for example, rises by more than that year's borrowing.",
            "The Bank's loan of £1.2 million was about 70% of what the government borrowed in 1694 and 7.5% of the £16.0 million it borrowed over the war, from 1689 to 1697. In 1696 alone it borrowed £3.5 million, about 5.2% of the nominal GDP of England.",
        ],
        "source": MILLENNIUM,
        "tabs": [
            tab("Debt", line("Public debt", debt, {DEBT: "Public debt"}, "number", 1, area=True)),
            tab("Borrowed per year", line("Borrowed per year", borrowed, {"Borrowed": "Borrowed in the year"}, "number", 1, kind="bar")),
        ],
    }

    rates = data.loc[1694:1760, [YIELD, BANK_RATE]]
    out["f94-yield"] = {
        **line("Long-term government yield and Bank Rate", rates, {YIELD: "Long-term government yield", BANK_RATE: "Bank Rate"}, "percent", 4),
        "subtitle": "England and Great Britain, 1694 to 1760: yield on long-term government loans as the average of each year, from 1703, and Bank Rate at the end of each year",
        "note": [
            "The yield is that on new long-term loans of the government from 1703 to 1726, on the 3% perpetual annuities from 1727 to 1753 and on consols from 1756. For 1703 to 1709 the dataset gives a flat 6%.",
            "Bank Rate is the rate at which the Bank of England discounted bills and lent, as it stood at the end of the year.",
            "The debt of 1713 was £49.3 million. At the 8.7% of 1711 its interest comes to £4.3 million a year, or 5.8% of GDP, and at 3% to £1.5 million, or 2.0%. That sum is mine and simplifies, because old loans kept their rate until they were converted.",
        ],
        "source": MILLENNIUM,
    }

    balance = data.loc[1701:1800, [BALANCE]]
    out["f94-balance"] = {
        **line("Balance sheet of the Bank of England", balance, {BALANCE: "Balance sheet"}, "percent", 4, area=True),
        "subtitle": "Total assets as a share of nominal GDP, 1701 to 1800",
        "note": [
            "The balance sheet is everything the Bank owned: its loans to the government, the bills it had discounted and its gold and silver. The other side is its capital, its notes and its deposits.",
            "GDP before 1870 is reconstructed from output per sector, so a single year can be a few points off. The level over a decade says more than one year.",
        ],
        "source": MILLENNIUM,
    }

    ratio = data.loc[1700:1800, [DEBT_GDP]]
    long_yield = data.loc[1703:1800, [YIELD]]
    recent = Economics(start_date="1960-01-01", end_date="2025-12-31")
    ten_year = recent.get_long_term_interest_rate(countries=["United Kingdom"], period="yearly", gmdb_source=True)
    ten_year.index = ten_year.index.astype(str).astype(int)
    to_2025 = pd.DataFrame({YIELD: data[YIELD].loc[1703:2016], "Ten-year": ten_year["United Kingdom"].astype(float).loc[1960:2025]}).loc[1703:2025]
    out["f94-century"] = {
        "type": "tabs",
        "title": "Public debt and the long-term yield",
        "note": [
            "The debt ratio is the dataset's first measure, on the nominal GDP of the United Kingdom within its borders of the time. On the second measure, with a smaller GDP, the same debt is 22.4% in 1700 and 161.4% in 1785.",
            "The debt is counted at face value. Much of it was sold below 100 during wars, so the money raised was less than the face value added.",
            "The long series of the millennium dataset ends in 2016. From 1960 to 2025 the third tab adds the long-term interest rate of the United Kingdom in the Global Macro Database, a gilt of a shorter maturity. The two differ by up to about two percentage points in a year (1.2% against 2.0% in 2016), so they are shown side by side and not joined. That rate peaked at 14.7% in 1974 and fell to 0.3% in 2020.",
        ],
        "source": f"{MILLENNIUM}; {GMD} (long-term rate from 1960)",
        "tabs": [
            tab("Debt to GDP", line("Public debt to GDP", ratio, {DEBT_GDP: "Public debt"}, "percent", 4, area=True, subtitle="Great Britain, 1700 to 1800: public debt as a share of nominal GDP")),
            tab("Long-term yield", line("Long-term government yield", long_yield, {YIELD: "Long-term government yield"}, "percent", 4, subtitle="Great Britain, 1703 to 1800: yield on long-term government loans and consols as the average of each year")),
            tab("Yield, 1703 to 2025", line("Long-term government yield", to_2025, {YIELD: "Long-term government yield", "Ten-year": "Long-term interest rate"}, "percent", 4, subtitle="Great Britain and the United Kingdom, yearly: yield on long-term government loans and consols, 1703 to 2016, and the long-term interest rate, 1960 to 2025")),
        ],
    }

    bank_rate = data.loc[1694:2016, [BANK_RATE]]
    out["f94-bankrate"] = {
        **line("Bank Rate", bank_rate, {BANK_RATE: "Bank Rate"}, "percent", 4, area=True),
        "subtitle": "Bank of England, rate at the end of each year, 1694 to 2016",
        "note": [
            "One value per year hides the changes within a year, and after 1822 there were often several. The count of years with a change is therefore a count of years in which the rate ended at another level than twelve months before.",
            "The name and the way of lending changed over three centuries. The dataset joins the Bank's discount rate, Minimum Lending Rate and the later official rates into one series.",
            "The rate was 5% at the end of every year from 1719 to 1821, and between 1695 and 1821 it ended a year at a new level only four times. From 1822 to 1913 it ended at another level in 64 of the 92 years, between 2% and 8%.",
        ],
        "source": MILLENNIUM,
    }

    europe = Economics(start_date="1790-01-01", end_date="1830-12-31")
    french = europe.get_long_term_interest_rate(countries=["France"], period="yearly", gmdb_source=True)
    french.index = french.index.astype(str).astype(int)
    both = pd.DataFrame({"France": french["France"].astype(float), "Britain": data[YIELD]}).loc[1798:1830]
    out["f94-france"] = {
        **line("Long-term government yield in France and Britain", both, {"France": "France", "Britain": "Britain"}, "percent", 4, directLabels=False),
        "subtitle": "Yearly, 1798 to 1830: yield on French government rentes and on British consols",
        "note": [
            "The French series starts in 1798, the year after two thirds of the French debt was paid off in paper that lost its value. It is a yield on the third that was left.",
            "The two series come from different datasets. The British one is a yearly average, and the French one is the yearly figure of the Global Macro Database.",
        ],
        "source": f"{GMD} (France); {MILLENNIUM} (Britain)",
    }
    return out


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")

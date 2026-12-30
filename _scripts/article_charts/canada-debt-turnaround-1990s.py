"""The charts of /articles/canada-debt-turnaround-1990s.

Writes assets/data/article-charts/canada-debt-turnaround-1990s.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the budget balance, revenue,
spending and government debt of the Global Macro Database (yearly), the interest the
government pays against its revenue (quarterly) and the 10-year government bond yields of
the OECD (monthly). No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/canada-debt-turnaround-1990s.py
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

SLUG = "canada-debt-turnaround-1990s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database, government finances"
OECD = "OECD, long-term interest rates"
INTEREST = "Statistics Canada, government finance statistics via the Global Macro Database"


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


def yearly(frame):
    frame = frame.astype(float)
    frame.index = [str(i)[:4] for i in frame.index]
    return frame


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    # 1. Budget balance, % of GDP, 1965 to 2000, and interest against revenue, quarterly
    balance = yearly(economics.get_government_deficit_to_gdp_ratio(countries="Canada"))["Canada"]
    interest = economics.get_government_interest_expenditure_to_revenue_ratio(countries="Canada")["Canada"].astype(float)
    interest.index = [str(i) for i in interest.index]
    out["cdt-balance"] = {
        "type": "tabs",
        "title": "Government budget balance and interest costs of Canada",
        "subtitle": "Budget balance, % of GDP, yearly, 1965 to 2000; interest paid, % of government revenue, quarterly, 1990 to 2005",
        "note": [
            "The budget balance is revenue minus spending of all levels of government together (federal, provinces, local governments and the pension plans), as a share of GDP; a negative value is a deficit. Calendar years, while the federal budget runs from April to March.",
            "Interest is the interest all levels of government paid on their debt, as a share of their revenue, over the past four quarters. It was about 22% in 1995 and about 16% in 2000.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Budget balance",
                line(
                    "Government budget balance of Canada",
                    balance.loc["1965":"2000"].to_frame("balance"),
                    {"balance": "Budget balance"},
                    "percent",
                    kind="bar",
                    markers=markers(("1975", "Deficits begin"), ("1995", "Martin budget")),
                ),
            ),
            tab(
                "Interest",
                line(
                    "Interest paid by the governments of Canada, share of revenue",
                    interest.loc["1990Q4":"2005Q4"].to_frame("interest"),
                    {"interest": "Interest"},
                    "percent",
                    markers=markers(("1995Q1", "Martin budget")),
                ),
            ),
        ],
    }

    # 2. 10-year yield, Canada minus the United States, monthly
    yields = economics.get_long_term_interest_rate(countries=["Canada", "United States"], period="monthly").astype(float)
    yields.index = [str(i)[:7] for i in yields.index]
    gap = (yields["Canada"] - yields["United States"]).to_frame("gap")
    events = (("1994-12", "Peso falls"), ("1995-02", "Martin budget"), ("1995-10", "Quebec vote"))
    out["cdt-yield"] = {
        "type": "tabs",
        "title": "10-year government bond yield of Canada minus that of the United States",
        "subtitle": "Percentage points, monthly average, January 1990 to December 2000, and January 1990 to December 2025",
        "note": [
            "A positive gap means Canada paid more than the United States to borrow for ten years. Both are monthly averages of daily yields on 10-year government bonds.",
            "The gap was about 1.6 points in January 1995 and Canada first paid less than the United States in November 1996. In December 2025 Canada paid 3.39% and the United States 4.14%, a gap of about -0.75 points.",
        ],
        "source": OECD,
        "tabs": [
            tab(
                "1990 to 2000",
                line(
                    "Canadian minus US 10-year yield",
                    gap.loc["1990-01":"2000-12"],
                    {"gap": "Canada minus United States"},
                    "percent",
                    kind="bar",
                    markers=markers(*events),
                ),
            ),
            tab(
                "1990 to 2025",
                line(
                    "Canadian minus US 10-year yield",
                    gap.loc["1990-01":"2025-12"],
                    {"gap": "Canada minus United States"},
                    "percent",
                    kind="bar",
                    markers=markers(("1995-02", "Martin budget"), ("2008-09", "Lehman")),
                ),
            ),
        ],
    }

    # 3. Revenue and spending, % of GDP, 1985 to 2007
    revenue = yearly(economics.get_government_revenue_to_gdp_ratio(countries="Canada"))["Canada"]
    spending = yearly(economics.get_government_expenditure_to_gdp_ratio(countries="Canada"))["Canada"]
    fiscal = pd.DataFrame({"revenue": revenue, "spending": spending}).loc["1985":"2007"]
    out["cdt-spend"] = {
        **line(
            "Government revenue and spending of Canada",
            fiscal,
            {"spending": "Spending", "revenue": "Revenue"},
            "percent",
            markers=markers(("1995", "Martin budget"), ("1997", "Surplus")),
        ),
        "subtitle": "% of GDP, yearly, 1985 to 2007, all levels of government",
        "note": [
            "Revenue and spending of the federal government, the provinces, local governments and the pension plans together. Spending includes the interest on the debt.",
            "Spending fell from about 52% of GDP in 1992 to about 41% in 2000. Revenue stayed between about 42% and 44% over the same years.",
        ],
        "source": GMD,
    }

    # 4. Federal government debt, % of GDP, 1970 to 2008 and 1970 to 2024
    debt = yearly(economics.get_government_debt_to_gdp_ratio(countries="Canada", level="central"))["Canada"].dropna()
    out["cdt-debt"] = {
        "type": "tabs",
        "title": "Federal government debt of Canada",
        "subtitle": "% of GDP, yearly, 1970 to 2008, and 1970 to 2024",
        "note": [
            "Gross debt of the central (federal) government as a share of nominal GDP, calendar years. The provinces borrow on their own and are not included.",
            "The ratio peaked at about 65% of GDP in 1996 and fell to about 30% in 2007. In dollars the debt fell by about a sixth over those years, from about $556 billion to about $472 billion. It was about 61% in 2020, in the pandemic, and about 52% in 2024, the last year in the data.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1970 to 2008",
                line(
                    "Federal government debt of Canada",
                    debt.loc["1970":"2008"].to_frame("debt"),
                    {"debt": "Federal debt"},
                    "percent",
                    area=True,
                    markers=markers(("1995", "Martin budget"), ("2007", "Low point")),
                ),
            ),
            tab(
                "1970 to 2024",
                line(
                    "Federal government debt of Canada",
                    debt.loc["1970":"2024"].to_frame("debt"),
                    {"debt": "Federal debt"},
                    "percent",
                    area=True,
                    markers=markers(("1995", "Martin budget"), ("2020", "Pandemic")),
                ),
            ),
        ],
    }

    # 5. Then and Now: Jamaica from its peak in 2012 next to Canada from 1996, central government debt
    both = yearly(economics.get_government_debt_to_gdp_ratio(countries=["Canada", "Jamaica"], level="central"))
    canada = both["Canada"].loc["1996":"2008"].reset_index(drop=True)
    jamaica = both["Jamaica"].loc["2012":"2024"].reset_index(drop=True)
    peaks = pd.DataFrame({"canada": canada, "jamaica": jamaica})
    peaks.index = [f"Year {i}" for i in peaks.index]
    out["cdt-jamaica"] = {
        **line(
            "Central government debt of Jamaica and Canada from their peaks",
            peaks,
            {"jamaica": "Jamaica (2012 to 2024)", "canada": "Canada (1996 to 2008)"},
            "percent",
            markers=markers(("Year 1", "Jamaica IMF programme")),
        ),
        "subtitle": "% of GDP, by years from the peak: Jamaica from 2012, Canada from 1996, 12 years",
        "note": [
            "Gross debt of the central government as a share of nominal GDP. Year 0 is the peak year of each country's ratio: 1996 for Canada and 2012 for Jamaica.",
            "Jamaica's ratio fell from about 147% in 2012 to about 70% in 2024, Canada's from about 65% in 1996 to about 30% in 2007; both lost a little over half in eleven or twelve years.",
        ],
        "source": GMD,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")
    for key, chart in data["charts"].items():
        print(key)


if __name__ == "__main__":
    main()

"""The charts of /articles/italy-bond-crisis-2011.

Writes assets/data/article-charts/italy-bond-crisis-2011.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the OECD's 10-year government
bond yields (monthly), the ECB policy rate from the Bank for International Settlements (daily),
real GDP and government debt from the Global Macro Database (yearly) and Eurostat's monthly
unemployment rates. No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/italy-bond-crisis-2011.py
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

SLUG = "italy-bond-crisis-2011"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

OECD = "OECD, long-term interest rates"
BIS = "OECD, long-term interest rates; Bank for International Settlements, central bank policy rates"
GMD = "Global Macro Database, national accounts and government finances"
JOBS = "Global Macro Database, real GDP; Eurostat, unemployment rates"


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


def monthly(frame):
    frame = frame.astype(float)
    frame.index = [str(i)[:7] for i in frame.index]
    return frame


def yearly(frame):
    frame = frame.astype(float)
    frame.index = [str(i)[:4] for i in frame.index]
    return frame


def charts() -> dict:
    economics = Economics(start_date="1995-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    yields = monthly(
        economics.get_long_term_interest_rate(countries=["Germany", "Italy", "Spain", "France"], period="monthly")
    )
    gap = yields[["Italy", "Spain"]].sub(yields["Germany"], axis=0)

    # 1. Ten-year yields of Italy and Germany, 2008 to 2014 and 2008 to 2025
    out["ibc-yields"] = {
        "type": "tabs",
        "title": "Ten-year government bond yields of Italy and Germany",
        "subtitle": "% a year, monthly average, January 2008 to December 2014, and January 2008 to December 2025",
        "note": [
            "Monthly averages of daily yields on 10-year government bonds. On single days the Italian yield went higher than the monthly average: it closed above 7% on 9 November 2011.",
            "Italy's yield averaged 7.06% in November 2011, 5.18 percentage points above Germany's 1.87%, the widest gap since the euro started in 1999. In December 2025 Italy paid 3.55%, Germany 2.81% and France 3.55%.",
        ],
        "source": OECD,
        "tabs": [
            tab(
                "2008 to 2014",
                line(
                    "Ten-year government bond yields",
                    yields.loc["2008-01":"2014-12", ["Italy", "Germany"]],
                    {"Italy": "Italy", "Germany": "Germany"},
                    "percent",
                    markers=markers(("2011-11", "Monti"), ("2012-07", "Draghi speech")),
                ),
            ),
            tab(
                "2008 to 2025",
                line(
                    "Ten-year government bond yields",
                    yields.loc["2008-01":"2025-12", ["Italy", "Germany"]],
                    {"Italy": "Italy", "Germany": "Germany"},
                    "percent",
                    markers=markers(("2011-11", "Monti"), ("2018-10", "Budget dispute")),
                ),
            ),
        ],
    }

    # 2. Real GDP 2000 = 100 and government debt to GDP
    gdp = yearly(economics.get_gross_domestic_product(countries=["Italy", "Germany", "France"], inflation_adjusted=True))
    gdp = gdp.loc["2000":"2011"] / gdp.loc["2000"] * 100
    debt = yearly(economics.get_government_debt_to_gdp_ratio(countries=["Italy", "Germany"])).loc["1995":"2011"]
    out["ibc-growth"] = {
        "type": "tabs",
        "title": "Real GDP and government debt of Italy, Germany and France",
        "subtitle": "Real GDP, 2000 = 100, yearly, 2000 to 2011; general government debt, % of GDP, yearly, 1995 to 2011",
        "note": [
            "Real GDP is GDP at constant prices, set to 100 in 2000. In 2011 Italy's was 103.6, Germany's 113.1 and France's 116.8.",
            "Debt is the gross debt of all levels of government as a share of nominal GDP. Italy's was about 119% of GDP in both 1995 and 2011, and its budget before interest was in a surplus of about 1% of GDP in 2011.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Real GDP",
                line(
                    "Real GDP of Italy, Germany and France",
                    gdp,
                    {"France": "France", "Germany": "Germany", "Italy": "Italy"},
                    "number",
                    digits=1,
                    markers=markers(("2008", "Financial crisis")),
                ),
            ),
            tab(
                "Government debt",
                line(
                    "Government debt of Italy and Germany",
                    debt,
                    {"Italy": "Italy", "Germany": "Germany"},
                    "percent",
                    markers=markers(("1999", "Euro")),
                ),
            ),
        ],
    }

    # 3. The ECB policy rate (end of month, from daily data) and the Italian yield, 2010 to 2013
    policy = economics.get_central_bank_policy_rate(countries="Euro Area", period="daily")["Euro Area"].astype(float)
    policy.index = pd.to_datetime([str(i) for i in policy.index])
    policy = policy.resample("ME").last()
    policy.index = [str(i)[:7] for i in policy.index]
    ecb = pd.DataFrame({"italy": yields["Italy"], "ecb": policy}).loc["2010-01":"2013-12"]
    out["ibc-ecb"] = {
        "type": "line",
        "title": "Italian ten-year yield and the ECB's policy rate",
        "subtitle": "% a year, monthly, January 2010 to December 2013",
        "x": list(ecb.index),
        "series": [
            {"name": "Italian 10-year yield", "data": values(ecb["italy"])},
            {"name": "ECB policy rate", "data": values(ecb["ecb"])},
        ],
        "format": "percent",
        "markers": markers(("2011-04", "ECB raises"), ("2011-08", "ECB buys"), ("2011-11", "Draghi cuts")),
        "note": [
            "The yield is the monthly average; the policy rate is the ECB's main refinancing rate at the end of each month, as it took effect: 1.25% from 13 April 2011, 1.5% from 13 July, back to 1.25% from 9 November and 1% from 14 December.",
            "The Italian yield averaged 7.06% in November 2011, 5.05% in March 2012 and 6.00% in July 2012.",
        ],
        "source": BIS,
    }

    # 4. Real GDP 2007 = 100 to 2025 and monthly unemployment
    gdp_long = yearly(economics.get_gross_domestic_product(countries=["Italy", "Germany"], inflation_adjusted=True))
    gdp_long = gdp_long.loc["2007":"2025"] / gdp_long.loc["2007"] * 100
    unemployment = monthly(economics.get_unemployment_rate(countries=["Italy", "Germany"], period="monthly"))
    unemployment = unemployment.loc["2008-01":"2016-12"]
    out["ibc-cost"] = {
        "type": "tabs",
        "title": "Real GDP and unemployment in Italy and Germany",
        "subtitle": "Unemployment, % of the labour force, monthly, January 2008 to December 2016; real GDP, 2007 = 100, yearly, 2007 to 2025",
        "note": [
            "Unemployment is the harmonised monthly rate, seasonally adjusted. Italy's rose from 8.5% in July 2011 to 13.1% in November 2014, its highest in the data; it was 5.7% in December 2025.",
            "Real GDP is GDP at constant prices, set to 100 in 2007. Italy's fell to 91.1 in 2013 and first rose above its 2007 level in 2023 (100.6); in 2025 it was 101.9.",
        ],
        "source": JOBS,
        "tabs": [
            tab(
                "Unemployment",
                line(
                    "Unemployment rate",
                    unemployment,
                    {"Italy": "Italy", "Germany": "Germany"},
                    "percent",
                    markers=markers(("2011-11", "Monti"), ("2012-07", "Draghi speech")),
                ),
            ),
            tab(
                "Real GDP",
                line(
                    "Real GDP of Italy and Germany",
                    gdp_long,
                    {"Germany": "Germany", "Italy": "Italy"},
                    "number",
                    digits=1,
                    markers=markers(("2011", "Crisis"), ("2020", "Pandemic")),
                ),
            ),
        ],
    }

    # 5. Then and Now: the gap with Germany in 2018 next to 2011, by months from the start
    months = [f"Month {i}" for i in range(25)]
    from_2011 = gap["Italy"].loc["2011-05":"2013-05"].reset_index(drop=True)
    from_2018 = gap["Italy"].loc["2018-04":"2020-04"].reset_index(drop=True)
    episodes = pd.DataFrame({"y2011": from_2011.values, "y2018": from_2018.values}, index=months)
    gaps_2018 = gap.loc["2017-01":"2019-12"]
    out["ibc-2018"] = {
        "type": "tabs",
        "title": "Italian ten-year yield minus the German yield, 2011 and 2018",
        "subtitle": "Percentage points, monthly average, by months from April 2018 and May 2011, 24 months; and Italy and Spain, 2017 to 2019",
        "note": [
            "The gap is the Italian (or Spanish) 10-year yield minus the German one, both monthly averages. Month 0 is the last calm month before each rise: May 2011 (1.70 points) and April 2018 (1.29 points).",
            "The 2011 gap peaked at 5.18 points in November 2011, six months in; the 2018 gap at 3.08 points in November 2018, seven months in. Spain's gap went from 0.74 points in April 2018 to 1.27 in November 2018, against 2.26 points in May 2011 to 4.32 in November 2011.",
        ],
        "source": OECD,
        "tabs": [
            tab(
                "Italy, 2011 and 2018",
                line(
                    "Italian minus German 10-year yield, by months from the start",
                    episodes,
                    {"y2011": "From May 2011", "y2018": "From April 2018"},
                    "percent",
                ),
            ),
            tab(
                "Italy and Spain, 2017 to 2019",
                line(
                    "Ten-year yield minus the German yield",
                    gaps_2018,
                    {"Italy": "Italy", "Spain": "Spain"},
                    "percent",
                    markers=markers(("2018-06", "New government"), ("2018-10", "Budget rejected"), ("2018-12", "Deal")),
                ),
            ),
        ],
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()

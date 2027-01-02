"""The charts of /articles/portugal-bailout-2011.

Writes assets/data/article-charts/italy-bond-crisis-2011.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the OECD's 10-year government
bond yields (monthly), real GDP, the current account and government debt from the Global Macro
Database (yearly) and Eurostat's monthly unemployment rates. No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/portugal-bailout-2011.py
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

SLUG = "portugal-bailout-2011"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

OECD = "OECD, long-term interest rates"
GMD = "Global Macro Database, national accounts and balance of payments"
DEBT = "Global Macro Database, government finances"
JOBS = "Eurostat, unemployment rates; Global Macro Database, real GDP"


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


def pct(value) -> str:
    return f"{value * 100:.1f}%"


def charts() -> dict:
    economics = Economics(start_date="1995-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    # 1. Current account balance as a share of GDP, 1995 to 2014
    current = yearly(economics.get_current_account_balance_to_gdp_ratio(countries=["Portugal", "Germany", "Spain"]))
    current = current.loc["1995":"2014"]
    deficit_2000s = current.loc["2000":"2010", "Portugal"].mean()
    out["pt11-current"] = {
        "type": "bar",
        "title": "Current account balance of Portugal and Germany",
        "subtitle": "% of GDP, yearly, 1995 to 2014",
        "x": list(current.index),
        "series": [
            {"name": "Portugal", "data": values(current["Portugal"])},
            {"name": "Germany", "data": values(current["Germany"])},
        ],
        "format": "percent",
        "markers": markers(("1999", "Euro"), ("2011", "Rescue")),
        "note": [
            "The current account is what a country earns from the rest of the world (exports, income from abroad) minus what it pays out (imports, income paid abroad). A deficit has to be financed by borrowing from abroad or by selling assets to foreigners.",
            f"Portugal's deficit averaged {pct(-deficit_2000s)} of GDP a year from 2000 to 2010 and was largest in 2008 ({pct(-current.loc['2008', 'Portugal'])}). It turned into a surplus of {pct(current.loc['2013', 'Portugal'])} in 2013.",
        ],
        "source": GMD,
    }

    # 2. Ten-year yields of Portugal, Ireland and Germany, 2009 to 2014, and Portugal and Germany to 2025
    yields = monthly(economics.get_long_term_interest_rate(countries=["Portugal", "Germany", "Ireland", "Spain", "Italy", "France"], period="monthly"))
    gap = yields.drop(columns="Germany").sub(yields["Germany"], axis=0)
    peak = yields["Portugal"].loc["2009":"2014"].idxmax()
    last = yields.loc["2025-12"]
    out["pt11-yields"] = {
        "type": "tabs",
        "title": "Ten-year government bond yields of Portugal, Ireland and Germany",
        "subtitle": "% a year, monthly average, January 2009 to December 2014, and January 2009 to December 2025",
        "note": [
            "Monthly averages of the yield on 10-year government bonds in the market, where investors trade bonds that were issued before. From May 2011 to early 2013 the Portuguese government borrowed from the rescue programme and hardly sold long-term bonds, so the yield shows what investors asked, not what the government paid.",
            f"Portugal's yield was {pct(yields.loc['2011-03', 'Portugal'])} in March 2011, {pct(yields.loc['2011-04', 'Portugal'])} in April, when it asked for help, and {pct(yields.loc[peak, 'Portugal'])} in {pd.Timestamp(peak).strftime('%B %Y')}, {gap.loc[peak, 'Portugal'] * 100:.1f} percentage points above Germany's. Ireland's peaked at {pct(yields.loc['2011-07', 'Ireland'])} in July 2011.",
            f"In December 2025 Portugal's yield was {pct(last['Portugal'])}, against {pct(last['Germany'])} in Germany, {pct(last['Spain'])} in Spain, {pct(last['France'])} in France and {pct(last['Italy'])} in Italy.",
        ],
        "source": OECD,
        "tabs": [
            tab(
                "2009 to 2014",
                line(
                    "Ten-year government bond yields",
                    yields.loc["2009-01":"2014-12"],
                    {"Portugal": "Portugal", "Ireland": "Ireland", "Germany": "Germany"},
                    "percent",
                    markers=markers(("2011-04", "Request"), ("2012-07", "Draghi speech"), ("2014-05", "Exit")),
                ),
            ),
            tab(
                "2009 to 2025",
                line(
                    "Ten-year government bond yields",
                    yields.loc["2009-01":"2025-12"],
                    {"Portugal": "Portugal", "Germany": "Germany"},
                    "percent",
                    markers=markers(("2011-04", "Request"), ("2014-05", "Exit"), ("2020-03", "Pandemic")),
                ),
            ),
        ],
    }

    # 3. Unemployment (monthly) and real GDP (2000 = 100)
    unemployment = monthly(economics.get_unemployment_rate(countries=["Portugal", "Euro Area"], period="monthly"))
    unemployment = unemployment.loc["2008-01":"2016-12"]
    high = unemployment["Portugal"].idxmax()
    gdp = yearly(economics.get_gross_domestic_product(countries=["Portugal", "Germany", "Spain"], inflation_adjusted=True))
    gdp = gdp.loc["2000":"2016"] / gdp.loc["2000"] * 100
    out["pt11-cost"] = {
        "type": "tabs",
        "title": "Unemployment and real GDP in Portugal",
        "subtitle": "Unemployment, % of the labour force, monthly, January 2008 to December 2016; real GDP, 2000 = 100, yearly, 2000 to 2016",
        "note": [
            f"Unemployment is the harmonised monthly rate, seasonally adjusted. Portugal's rose from {pct(unemployment.loc['2011-05', 'Portugal'])} in May 2011 to {pct(unemployment.loc[high, 'Portugal'])} in {pd.Timestamp(high).strftime('%B %Y')}, its highest in the data, against {pct(unemployment.loc[high, 'Euro Area'])} for the euro area.",
            f"Real GDP is GDP at constant prices, set to 100 in 2000. Portugal's was {gdp.loc['2010', 'Portugal']:.1f} in 2010 and {gdp.loc['2013', 'Portugal']:.1f} in 2013, against {gdp.loc['2013', 'Germany']:.1f} for Germany and {gdp.loc['2013', 'Spain']:.1f} for Spain.",
        ],
        "source": JOBS,
        "tabs": [
            tab(
                "Unemployment",
                line(
                    "Unemployment rate",
                    unemployment,
                    {"Portugal": "Portugal", "Euro Area": "Euro area"},
                    "percent",
                    markers=markers(("2011-05", "Rescue"), ("2014-05", "Exit")),
                ),
            ),
            tab(
                "Real GDP",
                line(
                    "Real GDP of Portugal, Spain and Germany",
                    gdp,
                    {"Portugal": "Portugal", "Spain": "Spain", "Germany": "Germany"},
                    "number",
                    digits=1,
                    markers=markers(("2011", "Rescue"), ("2014", "Exit")),
                ),
            ),
        ],
    }

    # 4. Government debt as a share of GDP, 2000 to 2016 and 2000 to 2025
    debt = yearly(economics.get_government_debt_to_gdp_ratio(countries=["Portugal", "Germany"])).loc["2000":"2025"]
    out["pt11-debt"] = {
        "type": "tabs",
        "title": "Government debt of Portugal and Germany",
        "subtitle": "General government gross debt, % of GDP, yearly, 2000 to 2016, and 2000 to 2025",
        "note": [
            "Debt is the gross debt of all levels of government as a share of nominal GDP. The value for 2025 is the database's estimate, made before the year's final accounts.",
            f"Portugal's debt was {pct(debt.loc['2000', 'Portugal'])} of GDP in 2000, {pct(debt.loc['2010', 'Portugal'])} in 2010 and {pct(debt.loc['2014', 'Portugal'])} in 2014, the year the programme ended. It reached {pct(debt.loc['2020', 'Portugal'])} in 2020 and was {pct(debt.loc['2025', 'Portugal'])} in 2025.",
        ],
        "source": DEBT,
        "tabs": [
            tab(
                "2000 to 2016",
                line(
                    "Government debt",
                    debt.loc["2000":"2016"],
                    {"Portugal": "Portugal", "Germany": "Germany"},
                    "percent",
                    markers=markers(("2011", "Rescue"), ("2014", "Exit")),
                ),
            ),
            tab(
                "2000 to 2025",
                line(
                    "Government debt",
                    debt,
                    {"Portugal": "Portugal", "Germany": "Germany"},
                    "percent",
                    markers=markers(("2011", "Rescue"), ("2014", "Exit"), ("2020", "Pandemic")),
                ),
            ),
        ],
    }

    # 5. Then and Now: the gap with Germany by months from December 2009 and December 2019
    months = [f"Month {i}" for i in range(37)]
    from_2009 = gap["Portugal"].loc["2009-12":"2012-12"].reset_index(drop=True)
    from_2019 = gap["Portugal"].loc["2019-12":"2022-12"].reset_index(drop=True)
    episodes = pd.DataFrame({"y2009": from_2009.values, "y2019": from_2019.values}, index=months)
    peak_2009 = from_2009.idxmax()
    peak_2019 = from_2019.idxmax()
    out["pt11-2020"] = {
        "type": "line",
        "title": "Portuguese ten-year yield minus the German yield, 2010 and 2020",
        "subtitle": "Percentage points, monthly average, by months from December 2009 and December 2019, 36 months",
        "x": months,
        "series": [
            {"name": "From December 2009", "data": values(episodes["y2009"])},
            {"name": "From December 2019", "data": values(episodes["y2019"])},
        ],
        "format": "percent",
        "note": [
            f"The gap is the Portuguese 10-year yield minus the German one, both monthly averages. Month 0 is December 2009 ({from_2009.iloc[0] * 100:.2f} points) and December 2019 ({from_2019.iloc[0] * 100:.2f} points).",
            f"From December 2009 the gap peaked at {from_2009.max() * 100:.1f} points after {peak_2009} months (January 2012). From December 2019 it peaked at {from_2019.max() * 100:.2f} points after {peak_2019} months (April 2020) and was {from_2019.iloc[12] * 100:.2f} points a year in. Portugal's government debt was {pct(debt.loc['2020', 'Portugal'])} of GDP in 2020, against {pct(debt.loc['2011', 'Portugal'])} in 2011.",
        ],
        "source": OECD,
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()

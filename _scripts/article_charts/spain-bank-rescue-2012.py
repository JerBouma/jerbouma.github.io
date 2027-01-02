"""The charts of /articles/spain-bank-rescue-2012.

Writes assets/data/article-charts/spain-bank-rescue-2012.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the OECD's house price indicators
(quarterly) and 10-year government bond yields (monthly), the BIS's total credit to the private
non-financial sector (quarterly) and Eurostat's monthly unemployment rates. No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/spain-bank-rescue-2012.py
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

SLUG = "spain-bank-rescue-2012"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

HOUSES = "OECD, analytical house price indicators"
CREDIT = "Bank for International Settlements, total credit to the non-financial sector"
OECD = "OECD, long-term interest rates"
JOBS = "Eurostat, unemployment rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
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


def as_str(frame):
    frame = frame.astype(float)
    frame.index = [str(i) for i in frame.index]
    return frame


def pct(value) -> str:
    return f"{value * 100:.1f}%"


def charts() -> dict:
    economics = Economics(start_date="1995-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    # 1. House prices of Spain, nominal and after inflation, 1995 = 100
    nominal = as_str(economics.get_house_prices(countries=["Spain", "Germany"], quarterly=True))
    real = as_str(economics.get_house_prices(countries=["Spain", "Germany"], quarterly=True, inflation_adjusted=True))
    houses = pd.DataFrame({"nominal": nominal["Spain"], "real": real["Spain"]}).loc["1995Q1":"2025Q4"]
    houses = houses / houses.loc["1995Q1":"1995Q4"].mean() * 100
    peak_real = houses["real"].loc[:"2012Q4"].idxmax()
    trough_real = houses["real"].loc[peak_real:"2016Q4"].idxmin()
    peak_nominal = houses["nominal"].loc[:"2012Q4"].idxmax()
    trough_nominal = houses["nominal"].loc[peak_nominal:"2016Q4"].idxmin()
    after = houses["nominal"].loc[trough_nominal:]
    regained = after[after >= houses.loc[peak_nominal, "nominal"]].index[0]
    names = {"nominal": "In euros", "real": "After inflation"}
    out["sbr-houses"] = {
        "type": "tabs",
        "title": "House prices in Spain",
        "subtitle": "Index, average of 1995 = 100, quarterly, 1995 to 2014, and 1995 to 2025",
        "note": [
            "The OECD's house price index for Spain, in euros and after inflation (deflated with consumer prices), set to 100 at the average of 1995.",
            f"In euros prices peaked in {peak_nominal} at {houses.loc[peak_nominal, 'nominal']:.0f}, fell {abs(houses.loc[trough_nominal, 'nominal'] / houses.loc[peak_nominal, 'nominal'] - 1) * 100:.0f}% to {trough_nominal} and were above the peak again in {regained}. After inflation they peaked in {peak_real} at {houses.loc[peak_real, 'real']:.0f} and fell {abs(houses.loc[trough_real, 'real'] / houses.loc[peak_real, 'real'] - 1) * 100:.0f}% to {trough_real}.",
            f"In the fourth quarter of 2025 the index was {houses.loc['2025Q4', 'nominal']:.0f} in euros, {(houses.loc['2025Q4', 'nominal'] / houses.loc[peak_nominal, 'nominal'] - 1) * 100:.0f}% above the peak of {peak_nominal}, and {houses.loc['2025Q4', 'real']:.0f} after inflation, {abs(houses.loc['2025Q4', 'real'] / houses.loc[peak_real, 'real'] - 1) * 100:.0f}% below it.",
        ],
        "source": HOUSES,
        "tabs": [
            tab(
                "1995 to 2014",
                line("House prices in Spain", houses.loc["1995Q1":"2014Q4"], names, "number", digits=1,
                     markers=markers((peak_real, "Peak"), ("2012Q2", "Rescue"))),
            ),
            tab(
                "1995 to 2025",
                line("House prices in Spain", houses, names, "number", digits=1,
                     markers=markers((peak_real, "Peak"), ("2012Q2", "Rescue"))),
            ),
        ],
    }

    # 2. Credit to households and companies as a share of GDP, 1995 to 2016
    credit = as_str(economics.get_credit_to_gdp_ratio(countries=["Spain", "Euro Area"])).loc["1995Q1":"2016Q4"]
    credit_peak = credit["Spain"].idxmax()
    out["sbr-credit"] = line(
        "Credit to households and companies in Spain and the euro area",
        credit,
        {"Spain": "Spain", "Euro Area": "Euro area"},
        "percent",
        subtitle="Total credit to the private non-financial sector, % of GDP, quarterly, 1995 to 2016",
        markers=markers(("1999Q1", "Euro"), (peak_real, "House price peak"), ("2012Q2", "Rescue")),
        note=[
            "All loans and debt securities owed by households and non-financial companies, from banks, other lenders at home and abroad and bond holders, as a share of GDP. The euro area series starts in 1999.",
            f"Spain's ratio rose from {pct(credit.loc['1995Q1', 'Spain'])} in the first quarter of 1995 to {pct(credit.loc[peak_real, 'Spain'])} at the house price peak of {peak_real} and {pct(credit.loc[credit_peak, 'Spain'])} in {credit_peak}, its highest. The euro area's was {pct(credit.loc[credit_peak, 'Euro Area'])} in {credit_peak}. By the end of 2016 Spain's was {pct(credit.loc['2016Q4', 'Spain'])}.",
        ],
        source=CREDIT,
    )

    # 3. Ten-year government bond yields of Spain, Italy and Germany
    yields = as_str(economics.get_long_term_interest_rate(countries=["Spain", "Italy", "Germany"], period="monthly"))
    yields.index = [i[:7] for i in yields.index]
    yields = yields.loc["2010-01":"2025-12"]
    peak = yields["Spain"].loc[:"2014-12"].idxmax()
    gap = yields["Spain"] - yields["Germany"]
    last = yields.loc["2025-12"]
    out["sbr-yields"] = {
        "type": "tabs",
        "title": "Ten-year government bond yields of Spain, Italy and Germany",
        "subtitle": "% a year, monthly average, January 2010 to December 2014, and January 2010 to December 2025",
        "note": [
            "Monthly averages of the yield on 10-year government bonds in the market. Single days went higher: the monthly average hides the worst days of July 2012.",
            f"Spain's yield was {pct(yields.loc['2012-05', 'Spain'])} in May 2012, when Bankia asked for state aid, {pct(yields.loc['2012-06', 'Spain'])} in June, when Spain asked for European money for its banks, and {pct(yields.loc[peak, 'Spain'])} in {pd.Period(peak).strftime('%B %Y')}, {gap.loc[peak] * 100:.1f} percentage points above Germany's.",
            f"In December 2025 Spain's yield was {pct(last['Spain'])}, against {pct(last['Germany'])} in Germany and {pct(last['Italy'])} in Italy.",
        ],
        "source": OECD,
        "tabs": [
            tab(
                "2010 to 2014",
                line("Ten-year government bond yields", yields.loc["2010-01":"2014-12"],
                     {"Spain": "Spain", "Italy": "Italy", "Germany": "Germany"}, "percent",
                     markers=markers(("2012-05", "Bankia"), ("2012-07", "Draghi speech"), ("2013-12", "Exit"))),
            ),
            tab(
                "2010 to 2025",
                line("Ten-year government bond yields", yields,
                     {"Spain": "Spain", "Germany": "Germany"}, "percent",
                     markers=markers(("2012-06", "Request"), ("2013-12", "Exit"), ("2020-03", "Pandemic"))),
            ),
        ],
    }

    # 4. Unemployment in Spain and the euro area
    unemployment = as_str(economics.get_unemployment_rate(countries=["Spain", "Euro Area"], period="monthly"))
    unemployment.index = [i[:7] for i in unemployment.index]
    unemployment = unemployment.loc["2005-01":"2025-12"]
    low = unemployment["Spain"].loc[:"2008-12"].idxmin()
    high = unemployment["Spain"].loc[:"2016-12"].idxmax()
    names = {"Spain": "Spain", "Euro Area": "Euro area"}
    out["sbr-jobs"] = {
        "type": "tabs",
        "title": "Unemployment rate of Spain and the euro area",
        "subtitle": "% of the labour force, monthly, January 2005 to December 2016, and January 2005 to December 2025",
        "note": [
            f"The harmonised monthly unemployment rate, seasonally adjusted. Spain's was {pct(unemployment.loc[low, 'Spain'])} in {pd.Period(low).strftime('%B %Y')}, its lowest, and {pct(unemployment.loc[high, 'Spain'])} in {pd.Period(high).strftime('%B %Y')}, its highest, against {pct(unemployment.loc[high, 'Euro Area'])} for the euro area.",
            f"In December 2025 it was {pct(unemployment.loc['2025-12', 'Spain'])}, against {pct(unemployment.loc['2025-12', 'Euro Area'])} for the euro area.",
        ],
        "source": JOBS,
        "tabs": [
            tab(
                "2005 to 2016",
                line("Unemployment rate", unemployment.loc["2005-01":"2016-12"], names, "percent",
                     markers=markers(("2007-09", "House price peak"), ("2012-06", "Request"))),
            ),
            tab(
                "2005 to 2025",
                line("Unemployment rate", unemployment, names, "percent",
                     markers=markers(("2007-09", "House price peak"), ("2012-06", "Request"), ("2020-03", "Pandemic"))),
            ),
        ],
    }

    # 5. Then and Now: house prices in euros by quarters from the peaks of Spain and Germany
    spain_peak = nominal["Spain"].loc[:"2012Q4"].idxmax()
    germany_peak = nominal["Germany"].loc["2019Q1":].idxmax()
    spain = nominal["Spain"].loc[spain_peak:].iloc[:29].reset_index(drop=True)
    germany = nominal["Germany"].loc[germany_peak:"2025Q4"].reset_index(drop=True)
    spain = spain / spain.iloc[0] * 100
    germany = germany / germany.iloc[0] * 100
    quarters = [f"Quarter {i}" for i in range(len(spain))]
    episodes = pd.DataFrame({"spain": spain.values, "germany": germany.reindex(range(len(spain))).values}, index=quarters)
    g_low = germany.idxmin()
    s_low = spain.idxmin()
    real_germany = real["Germany"].loc[germany_peak:"2025Q4"]
    unemp = as_str(economics.get_unemployment_rate(countries=["Germany"], period="monthly"))["Germany"]
    unemp.index = [i[:7] for i in unemp.index]
    out["sbr-germany"] = {
        "type": "line",
        "title": "House prices in Spain and Germany after their peaks",
        "subtitle": f"Index in euros, peak quarter = 100, by quarters from the peaks of {spain_peak} and {germany_peak}",
        "x": quarters,
        "series": [
            {"name": f"Spain from {spain_peak}", "data": values(episodes["spain"], 1)},
            {"name": f"Germany from {germany_peak}", "data": values(episodes["germany"], 1)},
        ],
        "format": "number",
        "note": [
            f"The OECD's nominal house price indices, set to 100 in the quarter of each country's peak. Germany's runs to the fourth quarter of 2025, {len(germany) - 1} quarters after its peak.",
            f"After eight quarters Spain's index was {episodes['spain'].iloc[8]:.0f} and Germany's {episodes['germany'].iloc[8]:.0f}. Germany's lowest was {germany.min():.1f} after {g_low} quarters and it was {germany.iloc[-1]:.1f} at the end of 2025. Spain's kept falling to {spain.min():.1f} after {s_low} quarters ({spain_peak} to 2013Q4).",
            f"After inflation Germany's prices fell further, {abs(real_germany.min() / real['Germany'].loc[germany_peak] - 1) * 100:.0f}% from the peak quarter to {real_germany.idxmin()}. German unemployment was {pct(unemp.loc['2022-06'])} in June 2022 and {pct(unemp.loc['2025-12'])} in December 2025.",
        ],
        "source": HOUSES,
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()

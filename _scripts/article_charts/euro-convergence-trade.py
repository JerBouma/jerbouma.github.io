"""The charts of /articles/euro-convergence-trade.

Writes assets/data/article-charts/euro-convergence-trade.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (OECD long-term interest
rates, Jordà-Schularick-Taylor bond returns, BIS exchange rates, Global Macro Database
government debt), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/euro-convergence-trade.py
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

SLUG = "euro-convergence-trade"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

OECD = "OECD, long-term interest rates"
JST = "Jordà-Schularick-Taylor Macrohistory Database (bond returns); Bank for International Settlements (exchange rates); OECD, long-term interest rates (yields)"
GMD_OECD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025); OECD, long-term interest rates"

SCATTER_COUNTRIES = [
    "Italy", "Spain", "Greece", "Portugal", "Ireland",
    "France", "Netherlands", "Belgium", "Austria", "Finland",
]


LABELS_2006 = {
    "Finland": {"label": False},
    "Spain": {"pos": "left"},
    "Netherlands": {"pos": "top"},
    "France": {"pos": "bottom"},
    "Austria": {"pos": "top"},
}


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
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


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1993-01-01", end_date="2025-12-31")
    yields = economics.get_long_term_interest_rate(period="monthly")
    gap = yields.sub(yields["Germany"], axis=0)
    yields.index = yields.index.astype(str)
    gap.index = gap.index.astype(str)

    # 1. What the trade paid: bond returns in D-marks, end of 1994 = 100, and the yields
    returns = Economics(start_date="1993-01-01", end_date="1998-12-31").get_long_run_asset_returns(
        asset_class="bonds", countries=["Italy", "Spain", "Germany"], accept_licence=True
    )
    returns.index = returns.index.astype(str).astype(int)
    fx = Economics(start_date="1994-01-01", end_date="1998-12-31").get_exchange_rates(
        countries=["Italy", "Spain", "Germany"], period="daily"
    )
    fx.index = pd.to_datetime(fx.index.astype(str))
    year_end = fx.groupby(fx.index.year).last()
    # the BIS shows the three currencies converted to euros: back to each currency per dollar
    year_end = year_end * {"Italy": 1936.27, "Spain": 166.386, "Germany": 1.95583}
    # lire and pesetas per D-mark at the end of each year
    per_mark = year_end[["Italy", "Spain"]].div(year_end["Germany"], axis=0)
    in_marks = pd.DataFrame(index=range(1994, 1999), columns=["Italy", "Spain", "Germany"], dtype=float)
    in_marks.loc[1994] = 100.0
    for year in range(1995, 1999):
        for country in ["Italy", "Spain", "Germany"]:
            growth = 1 + returns.loc[year, country]
            if country != "Germany":
                growth *= per_mark.loc[year - 1, country] / per_mark.loc[year, country]
            in_marks.loc[year, country] = in_marks.loc[year - 1, country] * growth
    out["ect-return"] = {
        "type": "tabs",
        "title": "What Italian, Spanish and German government bonds paid in D-marks",
        "subtitle": "Total return of long-term government bonds in D-marks, end of 1994 = 100, yearly, 1994 to 1998, and ten-year yields, monthly, 1993 to 1998",
        "note": [
            "The return counts the coupons and the change in the bond price, in each country's own currency, and then the change of the lira and the peseta against the D-mark over each year. 100 D-marks put in Italian bonds at the end of 1994 were worth about 238 marks at the end of 1998, against 149 in German bonds.",
            "Italy's ten-year yield averaged 13.4% in March 1995 and 4.0% in December 1998.",
        ],
        "source": JST,
        "tabs": [
            tab(
                "Value in D-marks",
                line(
                    "What Italian, Spanish and German government bonds paid in D-marks",
                    in_marks,
                    {"Italy": "Italy", "Spain": "Spain", "Germany": "Germany"},
                    "number",
                    1,
                ),
            ),
            tab(
                "Ten-year yields",
                line(
                    "Ten-year government bond yields",
                    yields.loc["1993-01":"1998-12"],
                    {"Italy": "Italy", "Spain": "Spain", "Germany": "Germany"},
                    "percent",
                    markers=markers(("1995-12", "Madrid summit"), ("1998-05", "Eleven chosen")),
                ),
            ),
        ],
    }

    # 2. Greece catches up, June 1997 to December 2002
    greece = gap.loc["1997-06":"2002-12", ["Greece", "Italy"]]
    out["ect-greece"] = {
        **line(
            "Ten-year yield gap of Greece and Italy with Germany",
            greece,
            {"Greece": "Greece", "Italy": "Italy"},
            "percent",
            markers=markers(("1998-03", "Drachma enters ERM"), ("2000-06", "Feira decision"), ("2001-01", "Greece joins")),
        ),
        "subtitle": "Ten-year yield minus the German one, in percentage points, monthly averages, June 1997 to December 2002",
        "note": [
            "The OECD's Greek series starts in June 1997. The gap was 6.0 points in February 1998, 0.55 points in January 2001 and 0.39 points in December 2001.",
        ],
        "source": OECD,
    }

    # 3. Debt against the yield gap, 2006 and 2011
    debt = Economics(start_date="2000-01-01", end_date="2012-12-31").get_government_debt_to_gdp_ratio(
        countries=SCATTER_COUNTRIES
    )
    debt.index = debt.index.astype(str)

    def scatter(year, label):
        average_gap = gap.loc[f"{year}-01":f"{year}-12", SCATTER_COUNTRIES].mean()
        points = []
        for country in SCATTER_COUNTRIES:
            point = {"name": country, "x": round(float(debt.loc[str(year), country]), 4), "y": round(float(average_gap[country]), 4)}
            # in 2006 the low-debt countries sit on top of each other: keep their names apart
            if year == 2006:
                point.update(LABELS_2006.get(country, {}))
            points.append(point)
        return {
            "type": "scatter",
            "label": label,
            "title": "Government debt and the yield gap with Germany",
            "xname": "Government debt, % of GDP",
            "yname": "Gap with Germany",
            "xformat": "percent",
            "yformat": "percent",
            "highlight": SCATTER_COUNTRIES.index("Greece"),
            "points": points,
        }

    out["ect-debt"] = {
        "type": "tabs",
        "title": "Government debt and the yield gap with Germany",
        "subtitle": "General government debt as a share of GDP, and the average gap of the ten-year yield with Germany in percentage points, ten euro countries, 2006 and 2011",
        "note": [
            "The debt ratios are the figures as revised later, not the ones investors had in front of them at the time. In 2006 Greece's debt was 105% of GDP and its average gap with Germany 0.31 points; Spain's debt was 39% and its gap 0.02 points.",
        ],
        "source": GMD_OECD,
        "tabs": [scatter(2006, "2006"), scatter(2011, "2011")],
    }

    # 4. The gap came back: Italy, Spain and Greece, 1993 to 2012 and 1993 to 2025
    names = {"Italy": "Italy", "Spain": "Spain", "Greece": "Greece"}
    out["ect-gap"] = {
        "type": "tabs",
        "title": "Ten-year yield gap of Italy, Spain and Greece with Germany",
        "subtitle": "Ten-year yield minus the German one, in percentage points, monthly averages, January 1993 to December 2012 and to December 2025",
        "note": [
            "The Greek series starts in June 1997 and has no value for July 2015, when the Greek banks were closed. The Greek gap peaked at 27.4 points in February 2012, the month before the bond exchange.",
            "In December 2025 the gaps were 0.74 points for Italy, 0.46 for Spain and 0.63 for Greece; France's was 0.74.",
        ],
        "source": OECD,
        "tabs": [
            tab(
                "1993 to 2012",
                line(
                    "Ten-year yield gap of Italy, Spain and Greece with Germany",
                    gap.loc["1993-01":"2012-12"],
                    names,
                    "percent",
                    markers=markers(("1999-01", "Euro"), ("2009-10", "Greek deficit revised"), ("2012-07", "Whatever it takes")),
                ),
            ),
            tab(
                "1993 to 2025",
                line(
                    "Ten-year yield gap of Italy, Spain and Greece with Germany",
                    gap.loc["1993-01":"2025-12"],
                    names,
                    "percent",
                    markers=markers(("1999-01", "Euro"), ("2009-10", "Greek deficit revised"), ("2012-07", "Whatever it takes")),
                ),
            ),
        ],
    }

    # 5. Then and Now: Croatia, 2015 to 2025
    croatia = gap.loc["2015-01":"2025-12", ["Croatia", "Italy"]]
    debt_2025 = Economics(start_date="2025-01-01", end_date="2025-12-31").get_government_debt_to_gdp_ratio(
        countries=["Croatia", "Italy"]
    )
    debt_2025.index = debt_2025.index.astype(str)
    debt_2025 = debt_2025.loc["2025"]
    out["ect-croatia"] = {
        **line(
            "Ten-year yield gap of Croatia and Italy with Germany",
            croatia,
            {"Croatia": "Croatia", "Italy": "Italy"},
            "percent",
            markers=markers(("2020-07", "Kuna enters ERM II"), ("2023-01", "Croatia joins")),
        ),
        "subtitle": "Ten-year yield minus the German one, in percentage points, monthly averages, January 2015 to December 2025",
        "note": [
            "Croatian government bonds trade far less than Italian ones, so the monthly gap jumps more. It was 3.9 points in July 2016, 0.89 in December 2019, 2.23 in July 2022 and 0.33 in December 2025.",
            f"Government debt in 2025 (Global Macro Database): {debt_2025['Croatia'] * 100:.0f}% of GDP in Croatia and {debt_2025['Italy'] * 100:.0f}% in Italy.",
        ],
        "source": GMD_OECD,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT} ({len(data['charts'])} charts)")


if __name__ == "__main__":
    main()

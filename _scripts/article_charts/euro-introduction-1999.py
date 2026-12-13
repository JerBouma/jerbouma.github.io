"""The charts of /articles/euro-introduction-1999.

Writes assets/data/article-charts/euro-introduction-1999.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/euro-introduction-1999.py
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

SLUG = "euro-introduction-1999"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
OECD_SOURCE = "OECD, long-term interest rates"
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def by_year(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = [int(str(year)) for year in frame.index]
    return frame


def line(title, frame, names, fmt, digits=4, area=False, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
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


def same(*countries) -> dict:
    return {country: country for country in countries}


def charts() -> dict:
    economics = Economics(start_date="1990-01-01", end_date="2012-12-31")
    out = {}

    yields = economics.get_long_term_interest_rate(countries=["Germany", "Italy", "Spain", "Portugal"], period="monthly", rounding=6)
    yields.index = yields.index.astype(str)
    gap = yields.sub(yields["Germany"], axis=0)

    # the same gaps up to December 2025, for the second tab of the last chart
    recent = Economics(start_date="1993-01-01", end_date="2025-12-31").get_long_term_interest_rate(
        countries=["Germany", "Italy", "Spain", "Portugal"], period="monthly", rounding=6)
    recent.index = recent.index.astype(str)
    long_gap = recent.sub(recent["Germany"], axis=0)

    before = slice("1993-01", "1999-12")
    out["euro-yields"] = {
        "type": "tabs",
        "title": "Ten-year government bond yields before the euro",
        "subtitle": "Yield on ten-year government bonds, and the gap with Germany in percentage points, monthly averages, January 1993 to December 1999",
        "note": [
            "Each month is the average of the daily yields on government bonds with about ten years to run, as the OECD collects them from national sources.",
            "The gap is a country's yield minus the German yield of the same month. Before 1999 the bonds were in different currencies, so the gap paid for the risk of a devaluation and of higher inflation as well as for the risk of default.",
        ],
        "source": OECD_SOURCE,
        "tabs": [
            tab("Yields", line("Ten-year government bond yields", yields.loc[before], same("Italy", "Spain", "Germany"), "percent", directLabels=False)),
            tab("Gap with Germany", line("Ten-year yield gap with Germany", gap.loc[before], same("Italy", "Spain"), "percent")),
        ],
    }

    fx = economics.get_exchange_rates(period="daily")
    euro = (1 / fx["Euro Area"]).dropna()
    euro.index = euro.index.astype(str)
    euro = euro.loc["1999-01-04":"2008-12-31"].to_frame("euro")
    out["euro-dollar"] = line(
        "US dollars per euro", euro, {"euro": "US dollars per euro"}, "price",
        subtitle="Daily, 4 January 1999 to 31 December 2008 (lower is a weaker euro)",
        note=[
            "The Bank for International Settlements publishes the rate as euros per US dollar. It is turned around here, so the line falls when the euro weakens.",
            "The first value, $1.1790 on 4 January 1999, is the first day the euro traded. The low is $0.8252 on 26 October 2000 and the high $1.5990 on 15 July 2008.",
        ],
        source=BIS_FX_SOURCE)

    countries = ["Germany", "Italy", "Spain", "Ireland"]
    prices = by_year(economics.get_consumer_price_index(countries=countries, period="yearly")).loc[1998:2007]
    prices = prices / prices.loc[1998] * 100
    inflation = by_year(economics.get_inflation_rate(countries=countries, period="yearly")).loc[1999:2007]
    policy = economics.get_central_bank_policy_rate(period="daily")["Euro Area"].dropna()
    policy = policy.groupby(policy.index.year).mean().loc[1999:2007]
    real = (-inflation).add(policy, axis=0)
    out["euro-prices"] = {
        "type": "tabs",
        "title": "Consumer prices and the real policy rate in the euro area",
        "subtitle": "Consumer price index (1998 = 100), yearly, 1998 to 2007; the ECB's policy rate minus each country's inflation, yearly, 1999 to 2007",
        "note": [
            "The policy rate is the ECB's main refinancing rate, averaged over the days of each year. Inflation is the change in the yearly average of consumer prices.",
            "The policy rate minus inflation is a rough real interest rate: what short-term money cost after the rise in a country's own prices. Borrowers paid more than the policy rate, so read the differences between countries and not the level.",
        ],
        "source": f"{GMDB_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("Consumer prices", line("Consumer prices", prices, same("Ireland", "Spain", "Italy", "Germany"), "number", 1)),
            tab("Policy rate minus inflation", line("The ECB's policy rate minus inflation", real, same("Germany", "Spain", "Ireland"), "percent")),
        ],
    }

    account = by_year(economics.get_current_account_balance_to_gdp_ratio(countries=["Germany", "Spain", "Portugal"]))
    out["euro-current-account"] = line(
        "Current account balance of Germany, Spain and Portugal", account.loc[1995:2007],
        same("Germany", "Spain", "Portugal"), "percent",
        subtitle="Current account balance as a percentage of GDP, yearly, 1995 to 2007",
        note=[
            "The current account is the balance of trade in goods and services plus net income and transfers from abroad. A deficit means that a country spends more than it earns and borrows the difference from other countries.",
        ],
        source=GMDB_SOURCE)

    after = slice("2007-01", "2012-12")
    out["euro-then-now"] = {
        "type": "tabs",
        "title": "Yield gaps and current accounts in the euro area debt crisis",
        "subtitle": "Ten-year yield gap with Germany in percentage points, monthly averages, January 2007 to December 2012 and, in the second tab, January 1993 to December 2025; current account balance as a percentage of GDP, yearly, 2007 to 2012",
        "note": [
            "The gap is a country's ten-year yield minus the German yield of the same month. From 1999 the bonds were all in euros, so the gap no longer paid for a devaluation of the lira, the peseta or the escudo.",
            "Greece is left out of the chart because its gap, 27.4 percentage points in February 2012, would flatten the other lines.",
        ],
        "source": f"{OECD_SOURCE}; {GMDB_SOURCE}",
        "tabs": [
            tab("Gap, 2007 to 2012", line("Ten-year yield gap with Germany, 2007 to 2012", gap.loc[after], same("Portugal", "Spain", "Italy"), "percent")),
            tab("Gap, 1993 to 2025", line("Ten-year yield gap with Germany, 1993 to 2025", long_gap, same("Portugal", "Spain", "Italy"), "percent", directLabels=False)),
            tab("Current account", line("Current account balance", account.loc[2007:2012], same("Germany", "Spain", "Portugal"), "percent")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

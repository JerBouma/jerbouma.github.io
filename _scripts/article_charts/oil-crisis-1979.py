"""The charts of /articles/oil-crisis-1979.

Writes assets/data/article-charts/oil-crisis-1979.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/oil-crisis-1979.py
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

SLUG = "oil-crisis-1979"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

CPI_SOURCE = "Bank for International Settlements, consumer prices (US Bureau of Labor Statistics)"
WB_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
OECD_SOURCE = "OECD, unemployment rates"
OIL = "Crude oil average"
COUNTRIES = ["United States", "United Kingdom", "Japan", "Germany"]


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def by_year(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = [int(str(year)) for year in frame.index]
    return frame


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


def same(*countries) -> dict:
    return {country: country for country in countries}


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2008-12-31")
    out = {}

    nominal = economics.get_commodity_prices(commodity=OIL)[OIL]
    nominal.index = nominal.index.astype(str)
    real = economics.get_commodity_prices(commodity=OIL, deflate_with="United States", rounding=2)[OIL]
    real.index = real.index.astype(str)

    # the same two series up to December 2025, with the real price in the same dollars of December 2008
    recent = Economics(start_date="1960-01-01", end_date="2025-12-31")
    recent_nominal = recent.get_commodity_prices(commodity=OIL)[OIL]
    recent_nominal.index = recent_nominal.index.astype(str)
    recent_real = recent.get_commodity_prices(commodity=OIL, deflate_with="United States", rounding=6)[OIL]
    recent_real.index = recent_real.index.astype(str)
    recent_real = recent_real / recent_real.loc["2008-12"] * recent_nominal.loc["2008-12"]

    out["o79-price"] = line(
        "Crude oil price", nominal.loc["1970-01":"1986-12"].to_frame("oil"), {"oil": "Crude oil"}, "price", 2,
        subtitle="US dollars per barrel, monthly average, January 1970 to December 1986",
        note=[
            "The price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude. Until 1978 it follows the prices the producers posted, which changed a few times a year, so the line moves in steps. From 1979 it follows the spot market.",
            "Prices are in dollars of the day and not adjusted for inflation.",
        ],
        source=WB_SOURCE)

    both = pd.DataFrame({"real": real, "nominal": nominal}).loc["1960-01":"2008-12"]
    both_recent = pd.DataFrame({"real": recent_real, "nominal": recent_nominal}).loc["1960-01":"2025-12"]
    names = {"real": "In dollars of December 2008", "nominal": "In dollars of the day"}
    out["o79-real"] = {
        "type": "tabs",
        "title": "Crude oil price in real terms",
        "subtitle": "US dollars per barrel, monthly average, deflated with US consumer prices, January 1960 to December 2008 and, in the second tab, to December 2025",
        "note": [
            "The real price is each month's price multiplied by the US consumer price index of December 2008 and divided by the index of that month. Both lines therefore meet in December 2008.",
            "The real price of November 1979, $113.01, was first passed in May 2008, at $118.98.",
            "The real price has a gap in October 2025, for which no US consumer price index was published.",
        ],
        "source": f"{WB_SOURCE}; {CPI_SOURCE}",
        "tabs": [
            tab("1960 to 2008", line("Crude oil price in real terms, 1960 to 2008", both, names, "price", 2, directLabels=False)),
            tab("1960 to 2025", line("Crude oil price in real terms, 1960 to 2025", both_recent, names, "price", 2, directLabels=False)),
        ],
    }

    inflation = by_year(economics.get_inflation_rate(countries=COUNTRIES, period="yearly")).loc[1970:1986]
    out["o79-inflation"] = line(
        "Consumer price inflation", inflation, same("United Kingdom", "United States", "Japan", "Germany"), "percent",
        subtitle="Change in the yearly average of consumer prices, 1970 to 1986",
        note=["Inflation is the change in the average consumer price index of a year on the year before. Germany is West Germany in these years."],
        source=GMDB_SOURCE)

    policy = economics.get_central_bank_policy_rate(period="daily")[COUNTRIES]
    policy = policy.groupby(policy.index.astype(str).str[:7]).mean()
    policy = policy.loc["1977-01":"1984-12"]
    unemployment = by_year(economics.get_unemployment_rate(countries=COUNTRIES, period="yearly")).loc[1977:1984]
    out["o79-rates"] = {
        "type": "tabs",
        "title": "Policy rates and unemployment after the oil shock",
        "subtitle": "Central bank policy rate, monthly average, January 1977 to December 1984; unemployment as a percentage of the labour force, yearly, 1977 to 1984",
        "note": [
            "The policy rate is the one the Bank for International Settlements records for each central bank, for the United States the federal funds rate. Each month is the average of the daily rates.",
            "From October 1979 to 1982 the Federal Reserve steered bank reserves and let the federal funds rate move, which is why the US line swings by several percentage points within months.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_SOURCE}",
        "tabs": [
            tab("Policy rates", line("Central bank policy rates", policy, same("United States", "United Kingdom", "Germany", "Japan"), "percent")),
            tab("Unemployment", line("Unemployment rates", unemployment, same("United Kingdom", "United States", "Germany", "Japan"), "percent")),
        ],
    }

    account = by_year(economics.get_current_account_balance_to_gdp_ratio(countries=["Japan", "Germany", "Saudi Arabia"]))
    out["o79-accounts"] = {
        "type": "tabs",
        "title": "Current account balances of oil importers and Saudi Arabia",
        "subtitle": "Current account balance as a percentage of GDP, yearly, 1977 to 1986",
        "note": [
            "The current account is the balance of trade in goods and services plus net income and transfers from abroad. A deficit means that a country spends more abroad than it earns there.",
            "Saudi Arabia is in its own tab because its balance moves by tens of percentage points of GDP, which would flatten the lines of Japan and Germany.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Japan and Germany", line("Current account balance of Japan and Germany", account.loc[1977:1986], same("Japan", "Germany"), "percent", directLabels=False)),
            tab("Saudi Arabia", line("Current account balance of Saudi Arabia", account.loc[1977:1986], same("Saudi Arabia"), "percent")),
        ],
    }

    def path(start, months=36):
        after = nominal.loc[start:].iloc[: months + 1]
        return pd.Series((after / after.iloc[0] * 100).values)

    paths = pd.DataFrame({"1978": path("1978-10"), "1990": path("1990-07")})
    out["o79-then-now"] = {
        "type": "tabs",
        "title": "Crude oil price around Iraq's invasion of Kuwait",
        "subtitle": "US dollars per barrel, monthly average, January 1989 to December 1992; and the price in the 36 months after October 1978 and July 1990, starting month = 100",
        "note": [
            "October 1978 is the last month before the strikes in Iran's oil fields moved the price, and July 1990 the last month before Iraq invaded Kuwait on 2 August 1990.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("Price", line("Crude oil price", nominal.loc["1989-01":"1992-12"].to_frame("oil"), {"oil": "Crude oil"}, "price", 2)),
            tab("Against 1979", line("Crude oil price after October 1978 and July 1990", paths, {"1978": "From October 1978", "1990": "From July 1990"}, "number", 1, xname="Months after the starting month")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

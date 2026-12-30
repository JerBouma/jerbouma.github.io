"""The charts of /articles/showa-financial-crisis-1927.

Writes assets/data/article-charts/showa-financial-crisis-1927.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the yearly consumer price
inflation, real GDP, money supply and short-term interest rate of Japan and the banking crisis
years of every country in the Global Macro Database. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/showa-financial-crisis-1927.py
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

SLUG = "showa-financial-crisis-1927"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line (or bar) chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if extra.pop("area", False):
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def as_text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    inflation = as_text(economics.get_inflation_rate(countries=["Japan"], period="yearly"))["Japan"]
    gdp = as_text(economics.get_gross_domestic_product(countries=["Japan"], inflation_adjusted=True, gmdb_source=True))["Japan"]
    money = economics.get_money_supply(countries=["Japan"])
    money.columns = money.columns.get_level_values(0)
    money = as_text(money)
    short_rate = as_text(economics.get_short_term_interest_rate(countries=["Japan"], gmdb_source=True))["Japan"]
    crises = as_text(economics.get_banking_crisis()).fillna(0)

    # 1. Consumer prices, 1914 to 1932, 1920 = 100
    prices = (1 + inflation.loc["1914":"1932"]).cumprod()
    prices = (prices / prices.loc["1920"] * 100).to_frame("Prices")
    out["sho-prices"] = {
        **line(
            "Consumer prices in Japan",
            prices,
            {"Prices": "Consumer prices"},
            "number",
            1,
            area=True,
            markers=markers(("1920", "Post-war crash"), ("1923", "Kanto earthquake"), ("1927", "Bank panic")),
        ),
        "subtitle": "Price level built from yearly inflation, 1914 to 1932, 1920 = 100",
        "note": [
            "The level is built from the yearly consumer price inflation in the source: each year is the year before times one plus that year's inflation, with 1920, the year the war boom ended, set to 100.",
        ],
        "source": GMD,
    }

    # 2. Countries in a banking crisis, 1918 to 1935, Japan and Taiwan apart
    window = crises.loc["1918":"1935"]
    home = ["Japan", "Taiwan"]
    counts = pd.DataFrame(
        {
            "home": window[home].sum(axis=1),
            "others": window.drop(columns=home).sum(axis=1),
        }
    )
    japan = crises.loc["1870":"2025", ["Japan"]]
    out["sho-crises"] = {
        "type": "tabs",
        "title": "Banking crises",
        "subtitle": "Countries with a banking crisis year, 1918 to 1935, and Japan's crisis years, 1870 to 2025",
        "note": [
            "The database marks each year of each country as a banking crisis year or not. Taiwan was a Japanese colony in these years, and its crisis of 1927 is the run on the Bank of Taiwan and the banks around it.",
            "A yearly marker says nothing about how deep a crisis was or the month it began. After 2001 the database marks no banking crisis in Japan up to 2025.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "All countries, 1918 to 1935",
                line(
                    "Countries in a banking crisis",
                    counts,
                    {"home": "Japan and Taiwan", "others": "Other countries"},
                    "plain",
                    0,
                    kind="bar",
                    stack=True,
                    markers=markers(("1927", "Japan's panic"), ("1931", "Creditanstalt fails")),
                ),
            ),
            tab(
                "Japan, 1870 to 2025",
                line("Banking crisis years in Japan", japan, {"Japan": "Banking crisis year"}, "plain", 0, kind="bar"),
            ),
        ],
    }

    # 3. Cash and money, 1920 to 1932, 1926 = 100, and the short-term interest rate
    cash = money.loc["1920":"1932", ["M0", "M2"]]
    cash = cash / cash.loc["1926"] * 100
    rate = short_rate.loc["1920":"1932"].to_frame("Rate")
    rescue = markers(("1927", "Bank panic"))
    out["sho-money"] = {
        "type": "tabs",
        "title": "Money and interest rates in Japan",
        "subtitle": "Yearly, 1920 to 1932; money 1926 = 100, interest rate in % a year",
        "note": [
            "Base money (M0) is the notes and coins in circulation plus what the banks hold at the Bank of Japan. Broad money (M2) adds the deposits that people and firms hold at the banks.",
            "The interest rate is the source's yearly short-term rate for Japan, a market rate for loans of a few months.",
        ],
        "source": GMD,
        "tabs": [
            tab("Money", line("Money in Japan", cash, {"M0": "Base money", "M2": "Broad money"}, "number", 1, markers=rescue)),
            tab("Interest rate", line("Short-term interest rate", rate, {"Rate": "Short-term interest rate"}, "percent", area=True, markers=rescue)),
        ],
    }

    # 4. Real GDP, 1920 to 1932 (1926 = 100) and 1920 to 2025 (log axis)
    output = (gdp / gdp.loc["1926"] * 100).to_frame("GDP")
    out["sho-output"] = {
        "type": "tabs",
        "title": "Real GDP of Japan",
        "subtitle": "Total output at constant prices, yearly, 1920 to 1932 and 1920 to 2025, 1926 = 100",
        "note": [
            "Real GDP is total output at constant prices. The long tab has a log scale, on which the same growth rate gives the same slope, because output grew about 28 times from 1927 to 2025.",
            "Japan went back to the gold standard in January 1930, and the fall of that year belongs to the Showa Depression that followed, not to the bank panic of 1927.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1920 to 1932",
                line(
                    "Real GDP",
                    output.loc["1920":"1932"],
                    {"GDP": "Real GDP"},
                    "number",
                    1,
                    area=True,
                    markers=markers(("1923", "Kanto earthquake"), ("1927", "Bank panic"), ("1930", "Back on gold")),
                ),
            ),
            tab(
                "1920 to 2025",
                line("Real GDP", output.loc["1920":"2025"], {"GDP": "Real GDP"}, "number", 1, log=True, markers=markers(("1927", "Bank panic"), ("1997", "Bank failures"))),
            ),
        ],
    }

    # 5. Then and Now: real GDP and prices by years from 1927 and from 1997, crisis year = 100
    def path(start: int, series, level: bool) -> list:
        years = [str(start + k) for k in range(7)]
        if level:
            return list(series.loc[years] / series.loc[str(start)] * 100)
        growth = (1 + series.loc[years[1:]]).cumprod() * 100
        return [100.0] + list(growth)

    side_gdp = pd.DataFrame({"1927": path(1927, gdp, True), "1997": path(1997, gdp, True)}, index=range(7))
    side_prices = pd.DataFrame({"1927": path(1927, inflation, False), "1997": path(1997, inflation, False)}, index=range(7))
    names = {"1927": "From 1927", "1997": "From 1997"}
    out["sho-then"] = {
        "type": "tabs",
        "title": "Japan after its banking crises of 1927 and 1997",
        "subtitle": "Yearly, by years from the crisis year (year 0 = 100), 1927 to 1933 and 1997 to 2003",
        "note": [
            "Year 0 is the crisis year, 1927 or 1997. Prices are built from the yearly consumer price inflation in the source, with the crisis year at 100.",
            "Both paths run into other events: the return to gold of January 1930 after 1927, and the Asian financial crisis and the recession of 1998 after 1997. They show what came after each crisis, not the effect of the bank failures alone.",
        ],
        "source": GMD,
        "tabs": [
            tab("Real GDP", {**line("Real GDP", side_gdp, names, "number", 1), "xname": "Years from the crisis year"}),
            tab("Consumer prices", {**line("Consumer prices", side_prices, names, "number", 1), "xname": "Years from the crisis year"}),
        ],
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

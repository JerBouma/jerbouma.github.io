"""The charts of /articles/japan-dodge-line-1949.

Writes assets/data/article-charts/japan-dodge-line-1949.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (Global Macro Database),
so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/japan-dodge-line-1949.py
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

SLUG = "japan-dodge-line-1949"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
JAPAN = "Japan"
ISRAEL = "Israel"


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


def yearly(frame: pd.DataFrame, country: str = JAPAN) -> pd.Series:
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame[country]


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def charts() -> dict:
    economics = Economics(start_date="1930-01-01", end_date="2025-12-31")
    out = {}

    cpi = yearly(economics.get_consumer_price_index(countries=JAPAN, period="yearly"))
    inflation = yearly(economics.get_inflation_rate(countries=JAPAN, period="yearly"))
    yen = yearly(economics.get_exchange_rates(countries=JAPAN, period="yearly"))
    per_person = yearly(economics.get_real_gross_domestic_product_per_capita(countries=JAPAN))
    money = economics.get_money_supply(countries=JAPAN)
    cash = money["M0"][JAPAN]
    cash.index = cash.index.astype(str)

    israel_inflation = yearly(economics.get_inflation_rate(countries=ISRAEL, period="yearly"), ISRAEL)
    israel_cpi = yearly(economics.get_consumer_price_index(countries=ISRAEL, period="yearly"), ISRAEL)

    war_markers = markers(("1945", "Surrender"), ("1949", "Dodge Line"))

    # 1. Prices: the consumer price level with 1936 = 100, 1936 to 1956 and 1936 to 2025
    level = pd.DataFrame({"Prices": cpi / cpi.loc["1936"] * 100})
    out["jdl-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in Japan",
        "subtitle": "Consumer price level, yearly, 1936 = 100, on a log scale, 1936 to 1956 and 1936 to 2025",
        "note": [
            "On a log scale equal steps are equal percentage changes, so a tenfold rise from 100 to 1,000 takes as much room as one from 1,000 to 10,000.",
            "For the war and occupation years the index is a historical reconstruction, and in those years official prices and black-market prices differed widely, so read it for its size and not to the decimal. Consumer prices were about 100 times their 1944 level in 1949, rose 3.2% in 2025, and in 2025 were about nine times their level of 1949.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1936 to 1956",
                line("Consumer prices in Japan", level.loc["1936":"1956"], {"Prices": "Consumer prices"}, "number", 1, log=True, markers=war_markers),
            ),
            tab(
                "1936 to 2025",
                line(
                    "Consumer prices in Japan",
                    level.loc["1936":"2025"],
                    {"Prices": "Consumer prices"},
                    "number",
                    1,
                    log=True,
                    markers=markers(("1949", "Dodge Line"),),
                ),
            ),
        ],
    }

    # 2. Money and prices: the yearly change of base money (M0) and of consumer prices, 1947 to 1955
    printing = pd.DataFrame({"Cash": cash.pct_change(), "Prices": inflation}).loc["1947":"1955"]
    out["jdl-money"] = {
        **line(
            "Base money and consumer prices in Japan",
            printing,
            {"Cash": "Base money (M0)", "Prices": "Consumer prices"},
            "percent",
            kind="bar",
            markers=markers(("1949", "Dodge Line"),),
        ),
        "subtitle": "Change on the year before, 1947 to 1955",
        "note": [
            "Base money (M0) is the money the central bank creates: the banknotes in circulation and the deposits banks hold with it. In 1947 and 1948 the Reconstruction Finance Bank raised most of its money by selling bonds to the Bank of Japan.",
            "Base money grew 62% in 1948 and hardly at all in 1949. Prices fell 7% in 1950 and rose 18% in 1951, the first full year of the Korean War."
        ],
        "source": GMD,
    }

    # 3. The yen: yen per US dollar, 1940 to 1956 and 1940 to 2025
    dollar = pd.DataFrame({"Yen": yen})
    out["jdl-yen"] = {
        "type": "tabs",
        "title": "Yen per US dollar",
        "subtitle": "Average of the year, on a log scale, 1940 to 1956 and 1940 to 2025",
        "note": [
            "Before April 1949 Japan had no single exchange rate: exports and imports were in effect settled at a different rate for each product, and the yearly figures for 1945 to 1948 are an official rate of the time. The rate of 360 yen per dollar held from 25 April 1949 until August 1971.",
            "The database gives 361.1 for 1950 to 1952 and 360 from 1953, a difference in how the yearly figure was recorded. In 2025 a dollar cost about 150 yen on average.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1940 to 1956",
                line("Yen per US dollar", dollar.loc["1940":"1956"], {"Yen": "Yen per dollar"}, "number", 2, log=True, markers=war_markers),
            ),
            tab(
                "1940 to 2025",
                line(
                    "Yen per US dollar",
                    dollar.loc["1940":"2025"],
                    {"Yen": "Yen per dollar"},
                    "number",
                    2,
                    log=True,
                    markers=markers(("1949", "360 yen"), ("1971", "End of 360")),
                ),
            ),
        ],
    }

    # 4. Output: real GDP per person with 1936 = 100, 1935 to 1960
    output = pd.DataFrame({"GDP": per_person / per_person.loc["1936"] * 100}).loc["1935":"1960"]
    growth = pd.DataFrame({"Growth": per_person.pct_change()}).loc["1946":"1960"]
    out["jdl-output"] = {
        "type": "tabs",
        "title": "Real GDP per person in Japan",
        "subtitle": "Real GDP per person, 1936 = 100, 1935 to 1960, and its change per year, 1946 to 1960",
        "note": [
            "In 1946 real GDP per person was about half its level of 1941, the highest before the war's end. It passed that level again in 1956.",
            "Yearly figures can't show the slowdown within 1949 and early 1950, when firms cut jobs and many small firms went bankrupt. For the year as a whole output per person still grew about 3% in 1949.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Level",
                line(
                    "Real GDP per person in Japan",
                    output,
                    {"GDP": "Real GDP per person, 1936 = 100"},
                    "number",
                    1,
                    markers=markers(("1945", "Surrender"), ("1949", "Dodge Line")),
                ),
            ),
            tab(
                "Change per year",
                line(
                    "Real GDP per person in Japan, change per year",
                    growth,
                    {"Growth": "Real GDP per person"},
                    "percent",
                    kind="bar",
                    markers=markers(("1949", "Dodge Line"),),
                ),
            ),
        ],
    }

    # 5. Then and now: Japan from 1949 and Israel from 1985, by years from the year of the plan
    def from_plan(series: pd.Series, year: int, before: int = 2, after: int = 4) -> list:
        return list(series.loc[str(year - before) : str(year + after)])

    offsets = [str(n) for n in range(-2, 5)]
    rate = pd.DataFrame(
        {"Japan": from_plan(inflation, 1949), "Israel": from_plan(israel_inflation, 1985)}, index=offsets
    )
    japan_level = cpi / cpi.loc["1949"] * 100
    israel_level = israel_cpi / israel_cpi.loc["1985"] * 100
    price_level = pd.DataFrame(
        {"Japan": from_plan(japan_level, 1949), "Israel": from_plan(israel_level, 1985)}, index=offsets
    )
    names = {"Japan": "Japan, plan of 1949", "Israel": "Israel, plan of 1985"}
    plan_marker = markers(("0", "Plan"))
    out["jdl-then-now"] = {
        "type": "tabs",
        "title": "Inflation in Japan after 1949 and in Israel after 1985",
        "subtitle": "Change in consumer prices per year, and the consumer price level with the year of the plan = 100 on a log scale, from two years before to four years after the year of each plan",
        "note": [
            "Year 0 is the year of each plan: 1949 for Japan, when the Dodge Line was announced in March, and 1985 for Israel, when the Economic Stabilization Plan began on 1 July. A plan in the middle of the year shows only partly in that year's figure.",
            "Inflation in Israel was about 370% in 1984 and about 20% in 1987. In Japan it was about 80% in 1948 and prices fell 7% in 1950.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Inflation per year",
                line("Inflation in Japan and Israel by years from the plan", rate, names, "percent", kind="bar", xname="Years from the plan", markers=plan_marker),
            ),
            tab(
                "Price level",
                line("Consumer prices in Japan and Israel by years from the plan", price_level, names, "number", 1, log=True, xname="Years from the plan", markers=plan_marker),
            ),
        ],
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT.relative_to(OUTPUT.parent.parent.parent.parent)} with {len(data['charts'])} charts")


if __name__ == "__main__":
    main()

"""The charts of /articles/1918-flu-pandemic-economy.

Writes assets/data/article-charts/1918-flu-pandemic-economy.json and nothing else.
Shiller's data and the Global Macro Database come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/1918-flu-pandemic-economy.py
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

SLUG = "1918-flu-pandemic-economy"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SHILLER_SOURCE = "Robert Shiller, US stock market data (Irrational Exuberance)"
GMD_SOURCE = "Global Macro Database"

# the countries of the fourth chart, in the order of the legend
COUNTRIES = ["United States", "India", "Sweden", "Spain"]
# countries that stayed out of the First World War, plus India and the United States
RANKED = ["India", "Switzerland", "Sweden", "Netherlands", "Norway", "Denmark", "Spain", "United States"]


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def text_index(frame):
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

    # 1. share prices through the pandemic
    shiller = text_index(economics.get_shiller_stock_market_data()).astype(float)
    price = shiller["Price"]
    cpi = shiller["Consumer Price Index"]
    real = price / cpi * cpi["1916-01"]
    stocks = pd.DataFrame({"price": price, "real": real, "earnings": shiller["Earnings"]}).loc["1916-01":"1921-12"]
    out["flu-stocks"] = {
        "type": "tabs",
        "title": "Share prices in the United States",
        "subtitle": "S&P Composite index, monthly average of daily closing prices, January 1916 to December 1921; the same index in the prices of January 1916; and its earnings per share over the past twelve months",
        "note": [
            "Each point is the average of the daily closing prices of a month, so the fall and recovery within a month are not visible. Dividends are not included.",
            "The second tab divides the index by Shiller's consumer price index and sets the prices of January 1916 as the base. Consumer prices rose 59% between January 1916 and December 1918.",
            "Earnings are per share of the index over the previous twelve months. Shiller's file has them per year and fills the months in between on a straight line.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Share prices", chart("line", "S&P Composite", stocks, {"price": "S&P Composite"}, "number", 2)),
            tab("After inflation", chart("line", "S&P Composite in the prices of January 1916", stocks, {"real": "After inflation"}, "number", 2)),
            tab("Earnings", chart("line", "Earnings per share of the S&P Composite", stocks, {"earnings": "Earnings per share"}, "number", 2, area=True)),
        ],
    }

    # 2. output and unemployment of the United States
    gdp_all = text_index(economics.get_gross_domestic_product(countries=RANKED + ["United Kingdom"], inflation_adjusted=True, gmdb_source=True)).astype(float)
    growth_all = gdp_all.pct_change()
    unemployment = text_index(economics.get_unemployment_rate(countries=["United States"], gmdb_source=True))["United States"].astype(float)
    output = pd.DataFrame({"growth": growth_all["United States"], "unemployment": unemployment}).loc["1910":"1923"]
    out["flu-output"] = {
        "type": "tabs",
        "title": "Output and unemployment in the United States",
        "subtitle": "Change in real GDP on the year before, yearly, 1910 to 1923; and the unemployment rate as a share of the labour force",
        "note": [
            "Real GDP is the Global Macro Database's series in constant prices, which joins historical reconstructions to the modern national accounts. Estimates of American output for these years differ between reconstructions by several percentage points in single years.",
            "The figures are yearly. The pandemic's worst months, October and November 1918, fall in the same year as ten months of war production.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Real GDP growth", chart("bar", "Change in real GDP", output, {"growth": "Real GDP growth"}, "percent", 4)),
            tab("Unemployment", chart("line", "Unemployment rate", output, {"unemployment": "Unemployment rate"}, "percent", 4, area=True)),
        ],
    }

    # 3. consumer prices: the inflation of the war and the deflation of 1921
    inflation = cpi.pct_change(12)
    prices = pd.DataFrame({"inflation": inflation, "yield": shiller["Long Interest Rate"]}).loc["1914-01":"1922-12"]
    out["flu-prices"] = {
        "type": "line",
        "title": "Consumer price inflation in the United States",
        "subtitle": "Change in the consumer price index on the same month a year before, monthly, January 1914 to December 1922",
        "note": [
            "The consumer price index is the one in Shiller's file, which is the Bureau of Labor Statistics index from 1913.",
            "Inflation was 23.7% in June 1920 and prices were 15.8% lower in June 1921 than a year before.",
        ],
        "source": SHILLER_SOURCE,
        **{k: v for k, v in chart("line", "", prices, {"inflation": "Inflation"}, "percent", 4, area=True).items() if k in ("x", "series", "format", "area")},
    }

    # 4. output in other countries
    indexed = (gdp_all[COUNTRIES] / gdp_all.loc["1917", COUNTRIES] * 100).loc["1913":"1923"]
    ranked = growth_all.loc["1918", RANKED].sort_values()
    out["flu-countries"] = {
        "type": "tabs",
        "title": "Real GDP in four countries",
        "subtitle": "Real GDP, yearly, 1913 to 1923, 1917 = 100; and the change in real GDP in 1918 in India, six countries that stayed out of the war and the United States",
        "note": [
            "Real GDP is the Global Macro Database's series in constant prices of each country. For India it covers the territory of British India, and the figures before the 1950s are reconstructions.",
            "Sweden, Switzerland, the Netherlands, Norway, Denmark and Spain did not fight in the First World War, but the blockade and the submarine war cut their trade in 1917 and 1918. India's monsoon failed in 1918.",
            "Barro, Ursúa and Weng estimate that about 2.1% of the world's population died of the flu between 1918 and 1920, 0.5% in the United States and 5.2% in India, and that the pandemic lowered GDP per person in the typical country by 6%.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Real GDP", chart("line", "Real GDP, 1917 = 100", indexed, {c: c for c in COUNTRIES}, "number", 1)),
            tab("Change in 1918", {
                "type": "bar",
                "title": "Change in real GDP in 1918",
                "x": list(ranked.index),
                "series": [{"name": "Change in real GDP in 1918", "data": values(ranked, 4)}],
                "format": "percent",
            }),
        ],
    }

    # 5. then and now: the United States in 2020
    gdp_us = text_index(economics.get_gross_domestic_product(countries=["United States"], inflation_adjusted=True, gmdb_source=True))["United States"].astype(float)
    growth_us = gdp_us.pct_change()
    later = pd.DataFrame({"growth": growth_us, "unemployment": unemployment}).loc["2015":"2021"]
    # where it stands: the same yearly growth up to 2025
    latest = pd.DataFrame({"growth": growth_us}).loc["2015":"2025"]
    shares = pd.DataFrame({"price": price}).loc["2019-01":"2021-12"]
    out["flu-2020"] = {
        "type": "tabs",
        "title": "The United States in the pandemic of 2020",
        "subtitle": "Change in real GDP on the year before, yearly, 2015 to 2021 and 2015 to 2025; the unemployment rate, 2015 to 2021; and the S&P Composite, monthly average of daily closing prices, January 2019 to December 2021",
        "note": [
            "Real GDP and unemployment are the Global Macro Database's yearly series, the same ones as in the chart of 1910 to 1923. The unemployment rate of 2020 is the average of a year in which it went from 3.5% in February to 14.8% in April.",
            "Real GDP of 2025 was 15% larger than that of 2019, and the unemployment rate averaged 4.3% in 2025.",
            "The share index is the monthly average of daily closing prices in Shiller's file, so its fall of 19.1% between February and March 2020 is smaller than the fall between the highest and the lowest daily close.",
        ],
        "source": f"{GMD_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("Real GDP growth", chart("bar", "Change in real GDP, 2015 to 2021", later, {"growth": "Real GDP growth"}, "percent", 4)),
            tab("2015 to 2025", chart("bar", "Change in real GDP, 2015 to 2025", latest, {"growth": "Real GDP growth"}, "percent", 4)),
            tab("Unemployment", chart("line", "Unemployment rate", later, {"unemployment": "Unemployment rate"}, "percent", 4, area=True)),
            tab("Share prices", chart("line", "S&P Composite", shares, {"price": "S&P Composite"}, "number", 2)),
        ],
    }

    # the numbers the text uses
    population = text_index(economics.get_population_statistics(countries=["United States"], gmdb_source=True))["United States"].astype(float)
    wave = price.loc["1917-01":"1921-12"]
    facts = {
        "price": {m: price[m] for m in ("1916-11", "1917-12", "1918-08", "1918-09", "1918-10", "1918-11", "1918-12", "1919-03", "1919-07", "1920-12", "1921-08")},
        "Sep to Nov 1918": price["1918-11"] / price["1918-09"] - 1,
        "Aug to Nov 1918": price["1918-11"] / price["1918-08"] - 1,
        "Sep 1918 to Mar 1919": price["1919-03"] / price["1918-09"] - 1,
        "Nov 1916 to Dec 1917": price["1917-12"] / price["1916-11"] - 1,
        "Dec 1917 to Jul 1919": price["1919-07"] / price["1917-12"] - 1,
        "Sep 1918 to Jul 1919": price["1919-07"] / price["1918-09"] - 1,
        "Jul 1919 to Aug 1921": price["1921-08"] / price["1919-07"] - 1,
        "low and high 1917-1921": (wave.idxmin(), wave.min(), wave.idxmax(), wave.max()),
        "low 1918": (price.loc["1918-01":"1918-12"].idxmin(), price.loc["1918-01":"1918-12"].min()),
        "months in 1918 below September": [m for m in price.loc["1918-10":"1919-12"].index if price[m] < price["1918-09"]],
        "real": {m: round(real[m], 2) for m in ("1916-01", "1916-11", "1917-12", "1918-09", "1918-11", "1918-12", "1919-07", "1920-12", "1921-08")},
        "real Sep to Nov 1918": real["1918-11"] / real["1918-09"] - 1,
        "real Nov 1916 to Dec 1918": real["1918-12"] / real["1916-11"] - 1,
        "real Nov 1916 to Dec 1920": real["1920-12"] / real["1916-11"] - 1,
        "cpi Jan 1916 to Dec 1918": cpi["1918-12"] / cpi["1916-01"] - 1,
        "cpi Sep to Nov 1918": cpi["1918-11"] / cpi["1918-09"] - 1,
        "earnings": {m: shiller.loc[m, "Earnings"] for m in ("1916-12", "1917-12", "1918-12", "1919-12", "1920-12", "1921-12")},
        "earnings Dec 1918 on Dec 1916": shiller.loc["1918-12", "Earnings"] / shiller.loc["1916-12", "Earnings"] - 1,
        "dividend": {m: shiller.loc[m, "Dividend"] for m in ("1917-12", "1918-12", "1919-12")},
        "P/E": {m: round(price[m] / shiller.loc[m, "Earnings"], 1) for m in ("1918-09", "1918-11", "1919-07")},
        "long rate": {m: shiller.loc[m, "Long Interest Rate"] for m in ("1918-09", "1918-12", "1920-12")},
        "output": output.round(4).to_dict(),
        "growth average 1900-1917": growth_us.loc["1900":"1917"].mean(),
        "years 1871-1945 with faster growth than 1918": [y for y in growth_us.loc["1900":"1940"].index if growth_us[y] > growth_us["1918"]],
        "gdp 1921 on 1919": gdp_us["1921"] / gdp_us["1919"] - 1,
        "gdp 1919 on 1917": gdp_us["1919"] / gdp_us["1917"] - 1,
        "population": population.loc["1916":"1920"].round(3).to_dict(),
        "inflation": {m: round(inflation[m], 4) for m in ("1916-01", "1917-06", "1918-09", "1918-11", "1919-12", "1920-06", "1920-12", "1921-06", "1922-12")},
        "inflation peak and low": (inflation.loc["1914-01":"1922-12"].idxmax(), inflation.loc["1914-01":"1922-12"].max(), inflation.loc["1914-01":"1922-12"].idxmin(), inflation.loc["1914-01":"1922-12"].min()),
        "inflation average 1918 months": inflation.loc["1918-01":"1918-12"].mean(),
        "cpi Jun 1920 on Jan 1914": cpi["1920-06"] / cpi["1914-01"],
        "cpi Dec 1922 on Jun 1920": cpi["1922-12"] / cpi["1920-06"] - 1,
        "indexed": indexed.round(1).to_dict(),
        "growth 1918": growth_all.loc["1918"].round(4).to_dict(),
        "growth 1919": growth_all.loc["1919"].round(4).to_dict(),
        "India 1919 on 1917": gdp_all.loc["1919", "India"] / gdp_all.loc["1917", "India"] - 1,
        "India worst years 1900-1946": growth_all.loc["1901":"1946", "India"].sort_values().head(4).round(4).to_dict(),
        "Sweden 1920 on 1917": gdp_all.loc["1920", "Sweden"] / gdp_all.loc["1917", "Sweden"] - 1,
        "neutral average 1918": growth_all.loc["1918", ["Switzerland", "Sweden", "Netherlands", "Norway", "Denmark", "Spain"]].mean(),
        "neutral average 1917": growth_all.loc["1917", ["Switzerland", "Sweden", "Netherlands", "Norway", "Denmark", "Spain"]].mean(),
        "neutral average 1919": growth_all.loc["1919", ["Switzerland", "Sweden", "Netherlands", "Norway", "Denmark", "Spain"]].mean(),
        "later": later.round(4).to_dict(),
        "latest": latest.round(4).to_dict(),
        "gdp 2025 on 2019": gdp_us["2025"] / gdp_us["2019"] - 1,
        "unemployment 2025": unemployment["2025"],
        "S&P 2020": {m: round(price[m], 2) for m in ("2020-02", "2020-03", "2020-08", "2020-12", "2021-12")},
        "Feb to Mar 2020": price["2020-03"] / price["2020-02"] - 1,
        "first month above Feb 2020": [m for m in price.loc["2020-03":"2021-12"].index if price[m] > price["2020-02"]][0],
        "Dec 2021 on Feb 2020": price["2021-12"] / price["2020-02"] - 1,
        "earnings 2020": {m: shiller.loc[m, "Earnings"] for m in ("2019-12", "2020-12", "2021-12")},
        "counts": (len(stocks), len(output), len(prices), len(indexed), len(ranked), len(later), len(shares)),
    }
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

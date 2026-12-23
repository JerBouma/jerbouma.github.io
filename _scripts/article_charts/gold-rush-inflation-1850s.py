"""The charts of /articles/gold-rush-inflation-1850s.

Writes assets/data/article-charts/gold-rush-inflation-1850s.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gold-rush-inflation-1850s.py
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

SLUG = "gold-rush-inflation-1850s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data for the UK (v3.1)"
GMD = "Global Macro Database"

CALIFORNIA = {"x": "1848", "label": "California"}
AUSTRALIA = {"x": "1851", "label": "Australia"}
CRIMEA = {"x": "1854", "label": "Crimean War"}


def values(series, digits: int = 1) -> list:
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


def line(title, frame, names, fmt="number", digits=1, **extra) -> dict:
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def yearly(frame) -> pd.DataFrame:
    frame = frame.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def rebase(frame, first, last):
    return frame / frame.loc[str(first):str(last)].mean() * 100


def price_level(inflation):
    """A price level from yearly inflation rates, 1 in the year before the first rate."""
    return (1 + inflation).cumprod()


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1800-01-01", end_date="2025-12-31", rounding=None)

    boe = yearly(economics.get_millennium_of_macroeconomic_data())
    cpi = yearly(economics.get_consumer_price_index(period="yearly"))
    inflation = yearly(economics.get_inflation_rate(period="yearly"))

    # 1. Coin in circulation outside the Bank of England
    coin = boe["Coin in circulation outside the Bank of England"].loc["1840":"1870"]
    facts["coin_1851"] = coin.loc["1851"]
    facts["coin_1856"] = coin.loc["1856"]
    facts["coin_rise_1851_1856"] = coin.loc["1856"] / coin.loc["1851"] - 1
    out["gw-coin"] = line(
        "Coin in circulation in Britain",
        coin.to_frame("coin"),
        {"coin": "Coin outside the Bank of England"},
        digits=1,
        subtitle="Coin held outside the Bank of England, millions of pounds, 1840 to 1870",
        source=BOE,
        area=True,
        markers=[CALIFORNIA, AUSTRALIA],
        note=[
            "Coin held by the public and the banks, outside the Bank of England's own reserve. In these years it was mostly gold sovereigns, with some silver and copper coin.",
            "The world produced about 1.8 million ounces of gold a year in the 1840s and about 6.4 million in the 1850s (Canada Year Book 1939, from the Director of the United States Mint).",
        ],
    )

    # 2. British prices, 1815 to 1875, and the tab to 2025
    uk = boe[["Consumer price index", "Wholesale/producer price index"]]
    uk = rebase(uk, 1845, 1849).loc["1815":"1875"]
    for name, column in [("cpi", "Consumer price index"), ("wpi", "Wholesale/producer price index")]:
        series = uk[column]
        facts[f"{name}_1815_1819"] = series.loc["1815":"1819"].mean()
        facts[f"{name}_1849_1852"] = series.loc["1849":"1852"].mean()
        facts[f"{name}_1853_1857"] = series.loc["1853":"1857"].mean()
        facts[f"{name}_1858_1862"] = series.loc["1858":"1862"].mean()
        facts[f"{name}_1863_1869"] = series.loc["1863":"1869"].mean()
        facts[f"{name}_jevons_1845_50_to_1860_62"] = series.loc["1860":"1862"].mean() / series.loc["1845":"1850"].mean() - 1
        facts[f"{name}_rise_1849_52_to_1858_62"] = series.loc["1858":"1862"].mean() / series.loc["1849":"1852"].mean() - 1
    facts["cpi_fall_1815_19_to_1849_52"] = facts["cpi_1849_1852"] / facts["cpi_1815_1819"] - 1
    wages = boe["Real consumption wages"]
    facts["real_wage_1852_to_1854"] = wages.loc["1854"] / wages.loc["1852"] - 1
    facts["real_wage_1858_vs_1852"] = wages.loc["1858"] / wages.loc["1852"] - 1

    long = rebase(cpi[["United Kingdom", "United States"]], 1845, 1849).loc["1845":"2025"]
    facts["uk_cpi_2025_vs_1845_49"] = long.loc["2025", "United Kingdom"] / 100
    facts["us_cpi_2025_vs_1845_49"] = long.loc["2025", "United States"] / 100
    facts["uk_inflation_2025"] = inflation.loc["2025", "United Kingdom"]
    facts["us_inflation_2025"] = inflation.loc["2025", "United States"]

    out["gw-uk"] = {
        "type": "tabs",
        "title": "Prices in Britain and the United States",
        "source": BOE,
        "note": [
            "Wholesale prices are those of goods traded in bulk, such as grain, cotton, iron and coal. Consumer prices follow what a household bought, with food the largest part.",
            "The Crimean War of 1854 to 1856 and poor harvests pushed prices up in the same years as the new gold, so the peak of 1854 to 1857 overstates what the gold did on its own. The average of 1858 to 1862, after the war, is the fairer comparison.",
            "The tab from 1845 to 2025 uses the Global Macro Database for both countries, because the Bank of England's dataset ends in 2016. Its British index rises somewhat less in the 1850s than the Bank of England's. On its log scale an equal distance means an equal percentage change.",
        ],
        "tabs": [
            {
                **line(
                    "Prices in Britain",
                    uk,
                    {"Consumer price index": "Consumer prices", "Wholesale/producer price index": "Wholesale prices"},
                    subtitle="Price indices, average of 1845 to 1849 = 100, 1815 to 1875",
                    source=BOE,
                    markers=[AUSTRALIA, CRIMEA],
                ),
                "label": "1815 to 1875",
            },
            {
                **line(
                    "Consumer prices in Britain and the United States",
                    long,
                    {"United Kingdom": "Britain", "United States": "United States"},
                    subtitle="Consumer price index, average of 1845 to 1849 = 100, log scale, 1845 to 2025",
                    source=GMD,
                    log=True,
                    markers=[{"x": "1914", "label": "First World War"}, {"x": "1931", "label": "Britain leaves gold"}],
                ),
                "label": "1845 to 2025",
            },
        ],
    }

    # 3. America and Australia, against Britain
    abroad = pd.DataFrame(
        {
            "Australia": cpi["Australia"],
            "United States": price_level(inflation["United States"].loc["1801":]),
            "United Kingdom": boe["Consumer price index"],
        }
    )
    abroad = rebase(abroad, 1848, 1851).loc["1845":"1860"]
    facts["aus_1848_51_to_1855"] = abroad.loc["1855", "Australia"] / 100 - 1
    facts["aus_1852"] = abroad.loc["1852", "Australia"]
    facts["aus_1855"] = abroad.loc["1855", "Australia"]
    facts["aus_1855_vs_1852"] = abroad.loc["1855", "Australia"] / abroad.loc["1852", "Australia"] - 1
    facts["aus_1860"] = abroad.loc["1860", "Australia"]
    facts["us_1857_vs_1848_51"] = abroad.loc["1857", "United States"] / 100 - 1
    facts["us_1858_60_vs_1848_51"] = abroad.loc["1858":"1860", "United States"].mean() / 100 - 1
    facts["uk_1858_60_vs_1848_51"] = abroad.loc["1858":"1860", "United Kingdom"].mean() / 100 - 1
    out["gw-abroad"] = line(
        "Consumer prices in Australia, the United States and Britain",
        abroad,
        {"Australia": "Australia", "United States": "United States", "United Kingdom": "Britain"},
        subtitle="Consumer price index, average of 1848 to 1851 = 100, 1845 to 1860",
        source=f"{GMD}; {BOE}",
        markers=[CALIFORNIA, AUSTRALIA],
        note=[
            "Australia and the United States come from the Global Macro Database, Britain from the Bank of England. The American level is built from the database's yearly inflation rates.",
            "The early Australian index swings widely: it also jumped in 1846, before any gold was found, so single years should be read with care.",
            "The chart stops in 1860. In the Civil War that began in 1861 the Union paid with paper money that could not be turned into gold, and American prices doubled by 1865, which had nothing to do with the gold finds.",
        ],
    )

    # 4. Money, output and prices in Britain
    money = pd.DataFrame(
        {
            "coin": boe["Coin in circulation outside the Bank of England"],
            "real": boe["Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"],
            "deflator": boe["GDP deflator at market prices"],
            "nominal": boe["Nominal UK GDP at market prices (£mn)"],
        }
    )
    money = (money / money.loc["1851"] * 100).loc["1845":"1875"]
    for year in ["1856", "1860", "1870"]:
        facts[f"coin_{year}_idx"] = money.loc[year, "coin"]
        facts[f"real_{year}_idx"] = money.loc[year, "real"]
        facts[f"deflator_{year}_idx"] = money.loc[year, "deflator"]
        facts[f"nominal_{year}_idx"] = money.loc[year, "nominal"]
    out["gw-money"] = line(
        "Coin, output and prices in Britain",
        money,
        {"coin": "Coin", "real": "Real GDP", "deflator": "Prices"},
        subtitle="Indices, 1851 = 100, 1845 to 1875",
        source=BOE,
        markers=[AUSTRALIA],
        note=[
            "Coin is the coin held outside the Bank of England. Prices are the GDP deflator. Real GDP is output at constant prices, and the GDP deflator is the price of everything the economy produced, which rose less in the 1850s than consumer prices.",
            "GDP in pounds is real GDP times the deflator. By 1870 it was 85% above its level of 1851, against a rise of 116% in coin.",
        ],
    )

    # 5. Then and Now: the gold of the 1890s
    level = boe["Consumer price index"]
    years = range(0, 18)
    then = pd.DataFrame(
        {
            "1851": [level.loc[str(1851 + y)] / level.loc["1851"] * 100 for y in years],
            "1896": [level.loc[str(1896 + y)] / level.loc["1896"] * 100 for y in years],
        },
        index=[str(y) for y in years],
    )
    facts["uk_1851_to_1868"] = then.loc["17", "1851"] / 100 - 1
    facts["uk_1896_to_1913"] = then.loc["17", "1896"] / 100 - 1
    facts["uk_1851_to_1856"] = then.loc["5", "1851"] / 100 - 1
    facts["uk_1896_to_1901"] = then.loc["5", "1896"] / 100 - 1
    us = price_level(inflation["United States"].loc["1801":])
    facts["us_1896_to_1913"] = us.loc["1913"] / us.loc["1896"] - 1
    wholesale = boe["Wholesale/producer price index"]
    facts["wpi_1896_to_1913"] = wholesale.loc["1913"] / wholesale.loc["1896"] - 1
    out["gw-then"] = line(
        "Consumer prices in Britain after two waves of new gold",
        then,
        {"1851": "From 1851", "1896": "From 1896"},
        subtitle="Consumer price index, 100 in 1851 and in 1896, by years from then, to 1868 and 1913",
        source=BOE,
        xname="Years",
        note=[
            "Both lines start in a year of low prices: 1851, the year gold was found in Australia, and 1896, the low point of the long fall in prices after 1873. The second wave came from South Africa, where gold was found on the Witwatersrand in 1886, and from the Klondike in Canada in 1896.",
            "The world produced about 6.3 million ounces of gold in 1891 and 22.6 million in 1913 (Canada Year Book 1939, from the Director of the United States Mint).",
        ],
    )
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    for key, value in facts.items():
        print(f"{key}: {value:.4f}" if isinstance(value, float) else f"{key}: {value}")
    print(f"wrote {OUTPUT}")

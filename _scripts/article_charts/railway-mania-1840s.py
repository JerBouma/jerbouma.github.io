"""The charts of /articles/railway-mania-1840s.

Writes assets/data/article-charts/railway-mania-1840s.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module (the Bank of England's
millennium of data and, after 2016, the Global Macro Database).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/railway-mania-1840s.py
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

SLUG = "railway-mania-1840s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"

SHARES = "Share prices"
YIELD = "Consols / long-term government bond yields"
BANK_RATE = "Bank Rate"
INVESTMENT = "Real investment"
GDP = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"
CAPITAL = "Capital Services, whole economy"
PRICES = "Consumer price index"
IMPORTS = "Import volumes"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=1, area=False, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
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


def millennium() -> pd.DataFrame:
    """The yearly series of the United Kingdom used in the article, 1800 to 2016."""
    economics = Economics(start_date="1800-01-01", end_date="2016-12-31")
    columns = [SHARES, YIELD, BANK_RATE, INVESTMENT, GDP, CAPITAL, PRICES, IMPORTS]
    data = economics.get_millennium_of_macroeconomic_data(series=columns).astype(float)
    data.index = data.index.astype(str)
    data = data[columns].copy()
    data["Investment share"] = data[INVESTMENT] / data[GDP]
    return data


def investment_to_2025(uk: pd.DataFrame) -> pd.Series:
    """The investment share from 1830, carried from 2016 to 2025 with the yearly change in the
    Global Macro Database's fixed investment to GDP ratio of the United Kingdom."""
    recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
    ratio = recent.get_fixed_investment_to_gdp_ratio(countries="United Kingdom")["United Kingdom"].astype(float)
    ratio.index = ratio.index.astype(str)
    share = uk["Investment share"].loc["1830":"2016"]
    later = share.loc["2016"] * ratio.loc["2017":"2025"] / ratio.loc["2016"]
    return pd.concat([share, later])


def since(series: pd.Series, start: str, years: int, index: bool = True) -> list:
    """The series from a starting year, as an index with that year at 100 or as it is."""
    position = series.index.get_loc(start)
    part = series.iloc[position : position + years + 1]
    return list(part / series.loc[start] * 100 if index else part)


def charts() -> dict:
    uk = millennium()
    out = {}

    shares = pd.DataFrame({"Share prices": uk[SHARES] / uk[SHARES].loc["1842"] * 100})
    out["rm-shares"] = {
        "type": "tabs",
        "title": "Share prices in Britain",
        "subtitle": "Index of share prices, 1842 = 100, yearly, 1838 to 1855 and 1825 to 1870",
        "note": [
            "The index covers several hundred companies, weighted by their market value, at the end of each year. Railways were the largest group in it in the 1840s, next to banks, insurers, canals and gas companies, so railway shares alone rose and fell more than the line shows.",
            "It is a price index without dividends, and a share on which only part of the price had been paid is counted at the price of that part.",
            "Railway shares on their own peaked in August 1845. The broader index was higher still at the end of 1846, which is why the yearly line shows that year as the high.",
        ],
        "source": BOE,
        "tabs": [
            tab("1838 to 1855", line("Share prices in Britain", shares.loc["1838":"1855"], {"Share prices": "Share prices"}, "number", 1)),
            tab("1825 to 1870", line("Share prices in Britain", shares.loc["1825":"1870"], {"Share prices": "Share prices"}, "number", 1, area=True)),
        ],
    }

    investment = uk.loc["1830":"1870"]
    longer = pd.DataFrame({"Investment share": investment_to_2025(uk)})
    out["rm-investment"] = {
        "type": "tabs",
        "title": "Investment in Britain",
        "subtitle": "Fixed investment as a share of GDP, both in prices of 2013, and in millions of pounds of 2013, yearly, 1830 to 1870, and the share from 1830 to 2025",
        "note": [
            "The share divides two volume series in prices of 2013. Because the prices of buildings and machines have moved differently from other prices since then, the level is not the share of spending at the prices of the 1840s. The article uses how far it moved.",
            "The series covers all fixed investment, in railways and in everything else. Some years carry the same value as the year before (1832 and 1833, 1839 and 1840), which shows how coarse the estimates behind it are for these decades. Odlyzko puts spending on railways alone at about 7% of GDP in 1847, from the accounts of the companies.",
            "The dataset ends in 2016. From 2017 to 2025 the third tab carries the share forward with the yearly change in the fixed investment to GDP ratio of the United Kingdom in the Global Macro Database, which is measured at the prices of each year.",
        ],
        "source": f"{BOE}; Global Macro Database for 2017 to 2025",
        "tabs": [
            tab("Share of GDP", line("Investment in Britain as a share of GDP", investment, {"Investment share": "Investment to GDP"}, "percent", 4, area=True)),
            tab("In pounds of 2013", line("Real investment in Britain", investment, {INVESTMENT: "Real investment"}, "number", 0, area=True)),
            tab("1830 to 2025", line("Investment in Britain as a share of GDP, 1830 to 2025", longer, {"Investment share": "Investment to GDP"}, "percent", 4, area=True)),
        ],
    }

    crisis = uk.loc["1840":"1852"]
    level = (uk[[PRICES, IMPORTS]] / uk[[PRICES, IMPORTS]].loc["1845"] * 100).loc["1840":"1852"]
    out["rm-crisis"] = {
        "type": "tabs",
        "title": "Interest rates, prices and imports in Britain",
        "subtitle": "Bank Rate at the end of each year and the yield on Consols, and consumer prices and import volumes with 1845 = 100, yearly, 1840 to 1852",
        "note": [
            "Bank Rate is the rate at which the Bank of England lent, at the end of each year. Within 1847 it went from 3% in January to 8% on 25 October and was back at 5% in December, so the line misses the worst weeks. The average over 1847 in the same dataset is 5.2%.",
            "Consols are British government bonds without a redemption date, and their yield is the long-term rate at which the state borrowed.",
            "Consumer prices of this period lean heavily on bread and potatoes. The potato crop failed in 1845 and 1846 and the grain harvest of 1846 was poor.",
        ],
        "source": BOE,
        "tabs": [
            tab("Interest rates", line("Bank Rate and the yield on Consols", crisis, {BANK_RATE: "Bank Rate", YIELD: "Consol yield"}, "percent", 4)),
            tab("Prices and imports", line("Consumer prices and import volumes in Britain", level, {PRICES: "Consumer prices", IMPORTS: "Import volumes"}, "number", 1)),
        ],
    }

    stock = (uk[[CAPITAL, GDP]] / uk[[CAPITAL, GDP]].loc["1840"] * 100).loc["1830":"1870"]
    out["rm-capital"] = line(
        "Capital and GDP in Britain",
        stock,
        {CAPITAL: "Capital services", GDP: "Real GDP"},
        "number",
        1,
        subtitle="Capital services of the whole economy and real GDP, 1840 = 100, yearly, 1830 to 1870",
        note=[
            "Capital services measure how much the stock of buildings, machines and infrastructure adds to production in a year. Before 1850 the dataset has one estimate per decade and fills the years in between at a constant growth rate, so the line shows how much was added over the 1840s and not in which year.",
            "Real GDP is the estimate for the United Kingdom within its borders after 1922, at market prices.",
        ],
        source=BOE,
    )

    years = 10
    names = {"From 1842": "From 1842", "From 1861": "From 1861"}
    index = pd.DataFrame({name: since(uk[SHARES], name[-4:], years) for name in names}, index=range(years + 1))
    share = pd.DataFrame({name: since(uk["Investment share"], name[-4:], years, index=False) for name in names}, index=range(years + 1))
    out["rm-then-now"] = {
        "type": "tabs",
        "title": "Two railway booms in Britain",
        "subtitle": "Index of share prices with year 0 = 100, and fixed investment as a share of GDP in prices of 2013, by years since 1842 and since 1861, yearly, to 1852 and 1871",
        "note": [
            "Year 0 is 1842 for the first line and 1861 for the second, the last year before share prices started to rise for four years in a row.",
            "The investment share divides two volume series in prices of 2013 and covers all fixed investment, in railways and in everything else.",
        ],
        "source": BOE,
        "tabs": [
            tab("Share prices", line("Share prices in Britain, by years since the start", index, names, "number", 1, xname="Years since the start")),
            tab("Investment to GDP", line("Investment as a share of GDP, by years since the start", share, names, "percent", 4, xname="Years since the start")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

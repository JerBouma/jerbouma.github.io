"""The charts of /articles/great-recoinage-1696.

Writes assets/data/article-charts/great-recoinage-1696.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the Bank of England's
millennium of macroeconomic data and the World Bank's commodity prices, so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/great-recoinage-1696.py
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

SLUG = "great-recoinage-1696"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
WORLD_BANK = "World Bank, Commodity Price Data (Pink Sheet)"

COIN = "Coin in circulation outside the Bank of England"
GDP = "Nominal GDP of England at market prices"
REAL_GDP = "Real GDP of England at market prices"
BORROWING = "Public Sector Net Lending(+)/Borrowing(-)"
CPI = "Consumer price index"
WAGE = "Real consumption wages"
EARNINGS = "Earnings per head"
POPULATION = "Population (England)"

# a pound sterling held 1,860 grains of sterling silver (62 shillings from a troy pound of 5,760
# grains), and sterling is 92.5% silver: 1,860 * 0.925 / 480 grains per troy ounce
FINE_OUNCES_PER_POUND = 1860 * 0.925 / 480


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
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


def charts() -> dict:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(
        series=[COIN, GDP, REAL_GDP, BORROWING, CPI, WAGE, EARNINGS, POPULATION]
    )
    data.index = data.index.astype(str)
    data = data[[column for column in data.columns if "growth rate" not in column]]
    out = {}

    # 1. The war: government borrowing as a share of England's GDP
    borrowing = pd.DataFrame({"Borrowing": -data[BORROWING] / data[GDP]}).loc["1689":"1700"]
    print("borrowing share of GDP", borrowing["Borrowing"].round(3).to_dict())
    out["grc-war"] = line(
        "Government borrowing of England as a share of its GDP",
        borrowing,
        {"Borrowing": "Borrowing"},
        "percent",
        kind="bar",
        subtitle="Public sector borrowing in each year as a share of nominal GDP of England, 1689 to 1700",
        source=BOE,
        note=[
            "Borrowing is what the state spent beyond its revenue in each year, from the public finance series in the dataset, divided by nominal GDP of England. A negative value is a surplus.",
            "The Nine Years' War with France ran from 1689 to the peace of Ryswick in September 1697.",
        ],
        markers=markers(("1694", "Bank of England"), ("1697", "Peace")),
    )

    # 2. The coin: coin in circulation in millions of pounds and in shillings per head
    coin = pd.DataFrame(
        {
            "Coin": data[COIN],
            "Per head": data[COIN] * 1_000_000 / (data[POPULATION] * 1_000) * 20,
        }
    ).loc["1680":"1710"]
    fall = coin.loc["1697", "Coin"] / coin.loc["1695", "Coin"] - 1
    print("coin 1695, 1697, fall:", round(coin.loc["1695", "Coin"], 2), round(coin.loc["1697", "Coin"], 2), round(fall, 3))
    print("coin per head 1695, 1697:", round(coin.loc["1695", "Per head"], 1), round(coin.loc["1697", "Per head"], 1))
    coin_markers = markers(("1696", "Recoinage"))
    out["grc-coin"] = {
        "type": "tabs",
        "title": "Coin in circulation in England",
        "subtitle": "Face value of the gold and silver coin outside the Bank of England, 1680 to 1710",
        "note": [
            "The coin stock is Nuno Palma's estimate of the face value of all gold and silver coin in the country, built from what the mints struck and from counts in benchmark years. It counts a clipped shilling as a shilling, so it does not show how little silver the old coin held in 1695.",
            "Coin per head divides the coin stock by the population of England, in shillings, 20 of which made a pound.",
        ],
        "source": BOE,
        "tabs": [
            tab("Millions of pounds", line("Coin in circulation in England", coin, {"Coin": "Coin"}, "number", 2, markers=coin_markers, yname="Millions of pounds", area=True)),
            tab("Shillings per head", line("Coin in circulation per head in England", coin, {"Per head": "Per head"}, "number", 1, markers=coin_markers, yname="Shillings", area=True)),
        ],
    }

    # 3. Prices and pay: consumer prices, earnings and the real wage, average of 1680 to 1689 = 100
    index = data[[CPI, EARNINGS, WAGE]] / data[[CPI, EARNINGS, WAGE]].loc["1680":"1689"].mean() * 100
    index = index.loc["1680":"1710"]
    print("prices 1692, 1699:", round(index.loc["1692", CPI], 1), round(index.loc["1699", CPI], 1))
    print("prices avg 1693-1699:", round(index.loc["1693":"1699", CPI].mean(), 1))
    print("real wage 1692, 1699:", round(index.loc["1692", WAGE], 1), round(index.loc["1699", WAGE], 1), "change", round(index.loc["1699", WAGE] / index.loc["1692", WAGE] - 1, 3))
    print("real wage avg 1693-1699:", round(index.loc["1693":"1699", WAGE].mean(), 1), "avg 1701-1708", round(index.loc["1701":"1708", WAGE].mean(), 1))
    print("earnings 1692, 1699:", round(index.loc["1692", EARNINGS], 1), round(index.loc["1699", EARNINGS], 1))
    wage_markers = markers(("1693", "Bad harvests"), ("1696", "Recoinage"))
    out["grc-prices"] = line(
        "Consumer prices, earnings and real consumption wages in England",
        index,
        {CPI: "Consumer prices", EARNINGS: "Earnings per head", WAGE: "Real wage"},
        "number",
        1,
        subtitle="England, 1680 to 1710, average of 1680 to 1689 = 100",
        source=BOE,
        note=[
            "Consumer prices follow a basket of food, fuel and clothing, most of it food, so they move with the harvest. The real consumption wage is the day wage of a labourer divided by those prices: what a day of work bought.",
            "The rise in prices at the end of the chart came with the harvest of 1709, after the hard winter of that year.",
        ],
        markers=wage_markers,
    )

    # 4. Where it stands: the silver in one pound of the 1696 standard, priced in pounds
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    silver = economics.get_commodity_prices(commodity="Silver", currency="GBP")["Silver"]
    silver.index = silver.index.astype(str)
    in_one_pound = silver * FINE_OUNCES_PER_POUND
    print("fine ounces per pound:", round(FINE_OUNCES_PER_POUND, 3))
    print("silver Dec 2025 per ounce, in one pound:", round(silver.loc["2025-12"], 2), round(in_one_pound.loc["2025-12"], 1))
    print("in one pound Jan 1960, Dec 2024:", round(in_one_pound.iloc[0], 2), round(in_one_pound.loc["2024-12"], 1))
    out["grc-silver"] = line(
        "Price of the silver in one pound sterling of the 1696 standard",
        pd.DataFrame({"Silver": in_one_pound}),
        {"Silver": "Silver in one pound"},
        "number",
        2,
        subtitle="Pounds sterling, monthly average, January 1960 to December 2025",
        source=WORLD_BANK,
        note=[
            "Under the standard the recoinage restored, a pound sterling of silver coin held 1,860 grains of sterling silver, which is 92.5% silver, or about 3.6 troy ounces of pure silver. The line is that amount priced at the monthly average silver price, converted to pounds.",
            "British silver coins were cut to half silver in 1920 and made of cupronickel from 1947, so by 1960 no coin in circulation held the silver the line prices.",
        ],
        yname="Pounds",
        area=True,
    )

    # 5. Then and now: the coin around the recoinages of 1696 and 1774, the year before = 100
    years = range(-2, 6)
    then = data[COIN].loc["1693":"1700"].values / data.loc["1695", COIN] * 100
    later = data[COIN].loc["1771":"1778"].values / data.loc["1773", COIN] * 100
    gdp_then = data[REAL_GDP].loc["1693":"1700"].values / data.loc["1695", REAL_GDP] * 100
    gdp_later = data[REAL_GDP].loc["1771":"1778"].values / data.loc["1773", REAL_GDP] * 100
    labels = [f"{y:+d}" if y else "0" for y in years]
    coin_both = pd.DataFrame({"1696": then, "1774": later}, index=labels)
    gdp_both = pd.DataFrame({"1696": gdp_then, "1774": gdp_later}, index=labels)
    print("coin then", coin_both["1696"].round(1).tolist())
    print("coin 1774", coin_both["1774"].round(1).tolist())
    print("gdp then", gdp_both["1696"].round(1).tolist())
    print("gdp 1774", gdp_both["1774"].round(1).tolist())
    names = {"1696": "Recoinage of 1696", "1774": "Recoinage of 1774"}
    out["grc-then-now"] = {
        "type": "tabs",
        "title": "Coin in circulation and real GDP of England around the recoinages of 1696 and 1774",
        "subtitle": "By years from the recoinage, the year before it = 100: 1693 to 1700 and 1771 to 1778",
        "note": [
            "Year 0 is 1696 for the silver recoinage and 1774 for the gold recoinage, the years the Acts were passed. The base is the year before, 1695 and 1773.",
            "The coin stock counts coin at face value, gold and silver together. In the 1770s gold made up most of it.",
        ],
        "source": BOE,
        "tabs": [
            tab("Coin", line("Coin in circulation in England around the two recoinages", coin_both, names, "number", 1, xname="Years from the recoinage", markers=markers(("0", "Recoinage")))),
            tab("Real GDP", line("Real GDP of England around the two recoinages", gdp_both, names, "number", 1, xname="Years from the recoinage", markers=markers(("0", "Recoinage")))),
        ],
    }
    return out


def main() -> None:
    out = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

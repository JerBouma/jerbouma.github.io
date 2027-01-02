"""The charts of /articles/gold-reserve-act-1934.

Writes assets/data/article-charts/gold-reserve-act-1934.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: US inflation and the
exchange rates of the Global Macro Database (yearly), Robert Shiller's US stock market data
(monthly), the World Bank's gold price (monthly) and the koruna, the euro and Czech
inflation from the OECD (monthly). No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gold-reserve-act-1934.py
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

SLUG = "gold-reserve-act-1934"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
SHILLER = "Robert Shiller, US stock market data"
PINK = "World Bank, Commodity Price Data (The Pink Sheet)"
OECD = "Eurostat, HICP (inflation); OECD, exchange rates"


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


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def yearly(frame):
    frame = frame.astype(float)
    frame.index = [str(i)[:4] for i in frame.index]
    return frame


def monthly(frame):
    frame = frame.astype(float)
    frame.index = [str(i)[:7] for i in frame.index]
    return frame


def charts() -> dict:
    out = {}

    # 1. US inflation, yearly, 1920 to 1940 and 1920 to 2025
    economics = Economics(start_date="1920-01-01", end_date="2025-12-31", rounding=None)
    inflation = yearly(economics.get_inflation_rate(countries="United States", period="yearly"))["United States"]
    inflation = inflation.to_frame("inflation")
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    cpi = shiller["Consumer Price Index"].astype(float)
    prices = (cpi / cpi["1933-03"] * 100).loc["1932-01":"1935-12"].to_frame("prices")
    print("CPI Mar 1933 = 100:", prices.loc[["1932-01", "1933-04", "1933-08", "1933-10", "1934-01", "1934-12", "1935-12"], "prices"].round(1).to_dict())
    print("US inflation 1929-1937:", inflation.loc["1929":"1937", "inflation"].round(3).to_dict())
    print("US inflation 2025:", round(inflation.loc["2025", "inflation"], 4))
    out["gra-prices"] = {
        "type": "tabs",
        "title": "Consumer prices and inflation in the United States",
        "subtitle": "Consumer price index, monthly, January 1932 to December 1935, March 1933 = 100; inflation, change in consumer prices on the year before, yearly, 1920 to 2025",
        "note": [
            "The monthly index is the consumer price index in Shiller's data, rebased so that March 1933, the month of the bank holiday, is 100. It rose by about 5% from April to August 1933 and then hardly moved during the gold buying of the autumn.",
            "The yearly inflation rate is the change of a year's average price level on that of the year before. Prices fell in every year from 1930 to 1933 and rose by about 3.5% in 1934. In 2025, the last year in the data, they rose by 2.7%.",
        ],
        "source": f"{SHILLER} (monthly); {GMD} (yearly)",
        "tabs": [
            tab(
                "Prices, 1932 to 1935",
                line(
                    "Consumer prices in the United States",
                    prices,
                    {"prices": "Consumer prices"},
                    "number",
                    markers=markers(("1933-04", "Off gold"), ("1933-10", "Gold buying"), ("1934-01", "$35")),
                ),
            ),
            tab(
                "1920 to 2025",
                line(
                    "Inflation in the United States",
                    inflation.loc["1920":"2025"],
                    {"inflation": "Inflation"},
                    "percent",
                    kind="bar",
                    markers=markers(("1929", "Crash"), ("1934", "$35 an ounce"), ("1971", "Gold link ends")),
                ),
            ),
        ],
    }

    # 2. The price of a dollar in Swiss francs and pounds (1929 = 100), and the gold price from 1960
    rates = yearly(economics.get_exchange_rates(countries=["Switzerland", "United Kingdom"], period="yearly"))
    dollar = (rates / rates.loc["1929"] * 100).loc["1928":"1938"]
    print("Dollar abroad, 1929 = 100:\n", dollar.round(1).to_string())
    gold_economics = Economics(start_date="1960-01-01", end_date="2025-12-31", rounding=None)
    gold = monthly(gold_economics.get_commodity_prices(commodity="Gold"))["Gold"].to_frame("gold")
    print("Gold Dec 2025:", gold.loc["2025-12", "gold"], "times 35:", round(gold.loc["2025-12", "gold"] / 35, 1))
    out["gra-dollar"] = {
        "type": "tabs",
        "title": "The price of a US dollar in Swiss francs and pounds, and of gold in dollars",
        "subtitle": "Swiss francs and pounds per dollar, 1929 = 100, yearly average, 1928 to 1938; gold, US dollars per troy ounce, monthly average, January 1960 to December 2025 (log scale)",
        "note": [
            "Switzerland kept its franc on gold until September 1936, so the francs a dollar bought follow the dollar's own gold value: in 1934 a dollar bought about 60% of the francs of 1929, the same as $20.67 against $35. Britain had left gold in September 1931, which is why the pound moved first.",
            "The gold price is the monthly average of the London market price. The official price stayed at $35 an ounce until the end of 1971, while the market price left it after the London gold pool ended in March 1968. In December 2025 an ounce cost $4,309, about 120 times $35.",
        ],
        "source": f"{GMD} (exchange rates); {PINK} (gold)",
        "tabs": [
            tab(
                "Dollar abroad, 1928 to 1938",
                line(
                    "Price of a US dollar in Swiss francs and pounds",
                    dollar,
                    {"Switzerland": "Swiss francs per dollar", "United Kingdom": "Pounds per dollar"},
                    "number",
                    markers=markers(("1931", "Britain leaves gold"), ("1934", "$35 an ounce")),
                ),
            ),
            tab(
                "Gold, 1960 to 2025",
                line(
                    "Price of gold in US dollars",
                    gold.loc["1960-01":"2025-12"],
                    {"gold": "Gold, $ per ounce"},
                    "price",
                    digits=2,
                    log=True,
                    markers=markers(("1968-03", "Gold pool ends"), ("1971-08", "Gold link ends")),
                ),
            ),
        ],
    }

    # 3. The S&P Composite, monthly, 1932 to 1937, in dollars and after inflation
    p = shiller["Price"].astype(float)
    # after inflation, in dollars of December 2025
    r = p * cpi["2025-12"] / cpi
    shares = pd.DataFrame({"Price": p, "Real Price": r}).loc["1932-01":"1937-12"]
    print("Shares Mar 1933 -> Jul 1933:", round(p["1933-07"] / p["1933-03"] - 1, 3))
    print("Shares Feb 1934, first month above:", [m for m in p.loc["1934-03":"1937-12"].index if p[m] > p["1934-02"]][:1])
    print("Shares Mar 1933 -> Feb 1937:", round(p["1937-02"] / p["1933-03"], 2), "real", round(r["1937-02"] / r["1933-03"], 2))
    print("Shares Jul 1933 -> Oct 1933:", round(p["1933-10"] / p["1933-07"] - 1, 3))
    print("Shares Sep 1929 -> Feb 1937 nominal:", round(p["1937-02"] / p["1929-09"] - 1, 3))
    print("CPI Sep 1929 -> Apr 1933:", round(shiller.loc["1933-04", "Consumer Price Index"] / shiller.loc["1929-09", "Consumer Price Index"] - 1, 3))
    print("CPI Apr 1933 -> Feb 1934:", round(shiller.loc["1934-02", "Consumer Price Index"] / shiller.loc["1933-04", "Consumer Price Index"] - 1, 3))
    events = (("1933-04", "Off gold"), ("1933-10", "Gold buying"), ("1934-01", "$35"))
    out["gra-shares"] = {
        "type": "tabs",
        "title": "S&P Composite price index",
        "subtitle": "Monthly average, January 1932 to December 1937, in dollars and in dollars of December 2025",
        "note": [
            "Shiller's S&P Composite, the average of daily closing prices in each month, without dividends. The real index divides by the consumer price index and is in dollars of December 2025.",
            "From March to July 1933 the index rose by about 80%, fell back by about a sixth during the gold buying of the autumn and passed its level of February 1934 only in the summer of 1935. In February 1937 it was almost three times its level of March 1933, and after inflation about two and a half times.",
        ],
        "source": SHILLER,
        "tabs": [
            tab(
                "In dollars",
                line(
                    "S&P Composite price index",
                    shares,
                    {"Price": "S&P Composite"},
                    "price",
                    digits=2,
                    markers=markers(*events),
                ),
            ),
            tab(
                "After inflation",
                line(
                    "S&P Composite price index after inflation",
                    shares,
                    {"Real Price": "S&P Composite, dollars of December 2025"},
                    "price",
                    digits=1,
                    markers=markers(*events),
                ),
            ),
        ],
    }

    # 4. The Czech koruna floor: koruna per euro and Czech inflation, monthly, 2012 to 2018
    czech_economics = Economics(start_date="2012-01-01", end_date="2025-12-31", rounding=None)
    fx = monthly(czech_economics.get_exchange_rates(countries=["Czechia", "Euro Area"], period="monthly"))
    koruna = (fx["Czech Republic"] / fx["Euro Area"]).to_frame("koruna")
    czech_inflation = monthly(czech_economics.get_inflation_rate(countries="Czechia", period="monthly"))
    czech_inflation = czech_inflation.rename(columns={"Czech Republic": "inflation"})
    print("Koruna per euro Oct/Nov 2013:", koruna.loc["2013-10":"2013-12", "koruna"].round(2).to_dict())
    print("Koruna per euro Dec 2025:", round(koruna.loc["2025-12", "koruna"], 2))
    print("Czech inflation 2013-10..2017-03:", czech_inflation.loc["2013-10":"2017-03", "inflation"].round(3).tolist())
    print("Czech inflation Dec 2025:", czech_inflation.loc["2025-12", "inflation"])
    floor = (("2013-11", "Floor at 27"), ("2017-04", "Floor ends"))
    out["gra-czech"] = {
        "type": "tabs",
        "title": "Czech koruna per euro and Czech inflation",
        "subtitle": "Koruna per euro, monthly average, and change in consumer prices on a year earlier, January 2012 to December 2018",
        "note": [
            "The Czech National Bank kept the koruna at or above 27 per euro from 7 November 2013 to 6 April 2017. The koruna per euro is the OECD's koruna per dollar divided by its euro per dollar, monthly averages.",
            "Inflation is the change in the harmonised index of consumer prices (HICP) on the same month a year earlier. It was 1.0% in November 2013, stayed close to zero through 2014 and 2015 and reached 2% at the end of 2016.",
        ],
        "source": OECD,
        "tabs": [
            tab(
                "Inflation",
                line(
                    "Inflation in the Czech Republic",
                    czech_inflation.loc["2012-01":"2018-12"],
                    {"inflation": "Inflation"},
                    "percent",
                    kind="bar",
                    markers=markers(*floor),
                ),
            ),
            tab(
                "Koruna per euro",
                line(
                    "Czech koruna per euro",
                    koruna.loc["2012-01":"2018-12"],
                    {"koruna": "Koruna per euro"},
                    "number",
                    digits=2,
                    markers=markers(*floor),
                ),
            ),
        ],
    }
    return out


if __name__ == "__main__":
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print("wrote", OUTPUT)

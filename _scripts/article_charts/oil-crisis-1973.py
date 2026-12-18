"""The charts of /articles/oil-crisis-1973.

Writes assets/data/article-charts/oil-crisis-1973.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/oil-crisis-1973.py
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

SLUG = "oil-crisis-1973"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

WB_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
SHILLER_SOURCE = "Robert Shiller, US stock market data (Irrational Exuberance)"
OIL = "Crude oil average"
GAS = "Natural gas Europe"
FIRST = ["United States", "Japan", "Germany"]
SECOND = ["United Kingdom", "France", "Italy", "Canada"]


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


def same(countries) -> dict:
    return {country: country for country in countries}


def charts() -> dict:
    economics = Economics(start_date="1950-01-01", end_date="2023-12-31")
    out = {}

    commodities = economics.get_commodity_prices()
    commodities.index = commodities.index.astype(str)
    oil = commodities[OIL]
    gas = commodities[GAS]

    # the price up to December 2025, from a second instance so the other charts keep their data
    recent = Economics(start_date="1950-01-01", end_date="2025-12-31")
    long_prices = recent.get_commodity_prices()
    long_prices.index = long_prices.index.astype(str)
    long_oil = long_prices[OIL]

    embargo = [{"x": "1973-10", "label": "Embargo"}, {"x": "1974-03", "label": "Embargo lifted"}]
    out["o73-price"] = {
        "type": "tabs",
        "title": "Crude oil price",
        "subtitle": "US dollars per barrel, monthly average; January 1970 to December 1975 and January 1970 to December 2025 (log scale)",
        "note": [
            "The price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude. In these years it follows the prices the producers posted, which changed a few times a year, so the line moves in steps. It was $2.70 in September 1973, $4.10 after the first increase in October and $13.00 in January 1974, after the second.",
            "The Federal Reserve's history of the episode gives $2.90 a barrel before the embargo and $11.65 in January 1974 for the price the producers posted. The average of the three crudes plotted here differs from that by a few dimes to a dollar.",
            "Prices are in dollars of the day and not adjusted for inflation. Counted in dollars of December 2025 with the US consumer price index, the price was about $19 in September 1973 and $90 in January 1974, against $60.90 in December 2025.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("1970 to 1975", line("Crude oil price", oil.loc["1970-01":"1975-12"].to_frame("oil"), {"oil": "Crude oil"}, "price", 2, markers=embargo)),
            tab("1970 to 2025", line("Crude oil price", long_oil.loc["1970-01":"2025-12"].to_frame("oil"), {"oil": "Crude oil"}, "price", 2, log=True, markers=embargo[:1])),
        ],
    }

    inflation = by_year(economics.get_inflation_rate(countries=FIRST + SECOND, period="yearly")).loc[1965:1978]
    out["o73-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in the seven largest economies",
        "subtitle": "Change in the yearly average of consumer prices, 1965 to 1978",
        "note": ["Inflation is the change in the average consumer price index of a year on the year before. Germany is West Germany in these years."],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("United States, Japan and Germany", line("Consumer price inflation", inflation, same(FIRST), "percent")),
            tab("United Kingdom, France, Italy and Canada", line("Consumer price inflation", inflation, same(SECOND), "percent")),
        ],
    }

    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    stocks = pd.DataFrame({"nominal": shiller["Price"], "real": shiller["Price"] / shiller["Consumer Price Index"]})
    stocks = stocks / stocks.loc["1973-01"] * 100
    out["o73-stocks"] = {
        "type": "tabs",
        "title": "S&P 500 in real terms",
        "subtitle": "Monthly average of daily closes, January 1973 = 100, deflated with US consumer prices; January 1972 to December 1975 and January 1965 to December 1987",
        "note": [
            "Each month is the average of the index's daily closes, so the fall between two months is smaller than the fall between the highest and the lowest close. Dividends are not included.",
            "The real index is the index divided by the US consumer price index of the same month. With dividends reinvested, the real value of January 1973 was back in January 1985.",
            "Earnings per share were 35.8% higher in December 1974 than in January 1973. The price paid for them fell from 18.1 times earnings to 7.5 times, and US consumer prices rose 21.8% over those 23 months.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("1972 to 1975", line("S&P 500 in real terms and in dollars of the day", stocks.loc["1972-01":"1975-12"], {"real": "In real terms", "nominal": "In dollars of the day"}, "number", 1)),
            tab("1965 to 1987", line("S&P 500 in real terms", stocks.loc["1965-01":"1987-12"], {"real": "In real terms"}, "number", 1)),
        ],
    }

    output = by_year(economics.get_real_gross_domestic_product_per_capita(countries=FIRST + SECOND))
    output = (output / output.loc[1973] * 100).loc[1960:1985]
    out["o73-growth"] = {
        "type": "tabs",
        "title": "Real GDP per capita in the seven largest economies",
        "subtitle": "Real GDP per head in national currency, 1973 = 100, yearly, 1960 to 1985",
        "note": [
            "Real GDP per head is output after inflation divided by the population, in each country's own currency. Germany is West Germany in these years.",
            "Growth per head averaged 8.2% a year in Japan from 1961 to 1973 and 2.9% from 1974 to 1985. For the United States the two figures are 3.1% and 1.9%.",
            "US unemployment rose from 4.9% in 1973 to 8.5% in 1975 (OECD), and German unemployment from 1.0% to 4.0%.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("United States, Japan and Germany", line("Real GDP per capita", output, same(FIRST), "number", 1)),
            tab("United Kingdom, France, Italy and Canada", line("Real GDP per capita", output, same(SECOND), "number", 1)),
        ],
    }

    def path(series, start, months=31):
        after = series.loc[start:].iloc[: months + 1]
        return pd.Series((after / after.iloc[0] * 100).values)

    paths = pd.DataFrame({"oil": path(oil, "1973-09"), "gas": path(gas, "2021-05")})
    out["o73-then-now"] = {
        "type": "tabs",
        "title": "European natural gas price and the oil price of 1973",
        "subtitle": "Natural gas in Europe, US dollars per million British thermal units, monthly average, January 2019 to December 2023; and the price in the 31 months after September 1973 (oil) and May 2021 (gas), starting month = 100",
        "note": [
            "The gas price is the World Bank's European series, the price at the Dutch Title Transfer Facility.",
            "September 1973 is the last month before the embargo. May 2021 is the last month before the summer in which Russian pipeline deliveries to Europe began to fall. The gas line ends in December 2023, 31 months later.",
            "Gas cost $8.91 per million British thermal units in May 2021 and $70.04 in August 2022, and it fell 84% from that peak in the sixteen months after it. Inflation was 8.7% in Germany and 11.6% in the Netherlands in 2022, and 6.0% and 4.1% in 2023.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("Gas price", line("Natural gas price in Europe", gas.loc["2019-01":"2023-12"].to_frame("gas"), {"gas": "Natural gas, Europe"}, "price", 2)),
            tab("Against 1973", line("Oil after September 1973 and European gas after May 2021", paths, {"oil": "Oil from September 1973", "gas": "Gas from May 2021"}, "number", 1, xname="Months after the starting month")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

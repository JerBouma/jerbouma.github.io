"""The charts of /articles/panic-of-1873.

Writes assets/data/article-charts/panic-of-1873.json and nothing else.
Every series comes from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/panic-of-1873.py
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

SLUG = "panic-of-1873"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
SHILLER = "Robert Shiller, US stock market data (S&P Composite)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, area=False, kind="line", **extra) -> dict:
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


def years(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def months_from(series: pd.Series, month: str, count: int = 72) -> pd.Series:
    """The series from a month to some months after it, with that month at 100, by distance in months."""
    position = series.index.get_loc(month)
    window = series.iloc[position : position + count + 1]
    window = window / window.iloc[0] * 100
    window.index = range(count + 1)
    return window


def charts() -> dict:
    economics = Economics(start_date="1860-01-01", end_date="1900-12-31")
    out = {}

    shiller = years(economics.get_shiller_stock_market_data()).astype(float)
    base = "1873-08"
    stocks = shiller.loc["1871-01":"1880-12"]
    index = pd.DataFrame(
        {
            "Price": stocks["Price"] / stocks["Price"].loc[base] * 100,
            "Real total return": stocks["Real Total Return Price"] / stocks["Real Total Return Price"].loc[base] * 100,
            "Earnings": stocks["Earnings"] / stocks["Earnings"].loc[base] * 100,
            "Dividends": stocks["Dividend"] / stocks["Dividend"].loc[base] * 100,
        }
    )
    out["p73-stocks"] = {
        "type": "tabs",
        "title": "US share prices, earnings and dividends in the 1870s",
        "subtitle": "S&P Composite, monthly, January 1871 to December 1880, August 1873 = 100: the price, and the earnings and dividends of the last twelve months",
        "note": [
            "For the 1870s the S&P Composite is the index that the Cowles Commission built afterwards from the shares listed in New York, most of them railways. Each value is the average of a month, so the lowest day of the panic of September 1873 was lower than the monthly figures show.",
            "The New York Stock Exchange was closed from 20 to 29 September 1873. Earnings and dividends are yearly figures that the dataset spreads over the months.",
        ],
        "source": SHILLER,
        "tabs": [
            tab("Price", line("S&P Composite price", index, {"Price": "Price"}, "number", 1)),
            tab("Earnings and dividends", line("Earnings and dividends of the S&P Composite", index, {"Earnings": "Earnings", "Dividends": "Dividends"}, "number", 1)),
        ],
    }

    millennium = years(economics.get_millennium_of_macroeconomic_data()).astype(float)
    growth = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders (growth rate)"
    britain = pd.DataFrame(
        {
            "Bank Rate": millennium["Bank Rate (%, calendar year average)"],
            "Consols": millennium["Consols / long-term government bond yields"],
            "CPI": millennium["Consumer price index"],
            "Wholesale": millennium["Wholesale/producer price index"],
            "Unemployment": millennium["Unemployment rate"],
            "Growth": millennium[growth],
            "Shares": millennium["Share prices"],
            "Real wages": millennium["Real consumption wages"],
        }
    )
    rates = britain.loc["1865":"1880"]
    out["p73-bankrate"] = {
        "type": "tabs",
        "title": "Bank Rate and the consols yield",
        "subtitle": "United Kingdom, yearly, 1865 to 1880: the average of Bank Rate over the year, and the yield on consols",
        "note": [
            "These are yearly averages, so the 9% of November 1873 does not show as 9%. Bank Rate changed 24 times in 1873, between 3% and 9%, and its average over the year was 4.8%.",
            "Consols are British government bonds without a maturity date.",
        ],
        "source": BOE,
        "tabs": [
            tab("Bank Rate", line("Bank Rate, average over the year", rates, {"Bank Rate": "Bank Rate"}, "percent", kind="bar")),
            tab("Consols", line("Yield on consols", rates, {"Consols": "Consols"}, "percent")),
        ],
    }

    us_cpi = shiller["Consumer Price Index"].groupby(shiller.index.str[:4]).mean()
    prices = pd.DataFrame(
        {
            "United States": us_cpi / us_cpi.loc["1873"] * 100,
            "United Kingdom": britain["CPI"] / britain["CPI"].loc["1873"] * 100,
            "UK wholesale": britain["Wholesale"] / britain["Wholesale"].loc["1873"] * 100,
        }
    ).loc["1871":"1900"]
    # the second tab: American consumer prices from 1871 to 2025, from a second fetch so the other charts keep their period
    shiller_to_2025 = years(Economics(start_date="1860-01-01", end_date="2025-12-31").get_shiller_stock_market_data()).astype(float)
    us_cpi_to_2025 = shiller_to_2025["Consumer Price Index"].groupby(shiller_to_2025.index.str[:4]).mean()
    prices_to_2025 = pd.DataFrame({"United States": us_cpi_to_2025 / us_cpi_to_2025.loc["1873"] * 100}).loc["1871":"2025"]
    out["p73-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in the United States and the United Kingdom",
        "subtitle": "Consumer price indices, yearly, 1873 = 100: the United States and the United Kingdom from 1871 to 1900, and the United States from 1871 to 2025",
        "note": [
            "The American series is the consumer price index in Robert Shiller's dataset, which up to 1913 is the wholesale-based index of Warren and Pearson and from 1913 the consumer price index of the Bureau of Labor Statistics, averaged over the twelve months of each year. Before 1913 it moves more than a cost of living index would.",
            "The British series is the consumer price index of the Bank of England's millennium dataset, a reconstruction from several historical cost of living indices. It ends in 2016, so the longer tab shows the United States only, on a log scale. American prices first averaged more than in 1873 again in 1917.",
        ],
        "source": SHILLER + "; " + BOE,
        "tabs": [
            tab(
                "1871 to 1900",
                {
                    "type": "line",
                    "title": "Consumer prices, 1871 to 1900",
                    "x": list(prices.index),
                    "series": [
                        {"name": "United States", "data": values(prices["United States"], 1)},
                        {"name": "United Kingdom", "data": values(prices["United Kingdom"], 1)},
                    ],
                    "format": "number",
                },
            ),
            tab(
                "1871 to 2025",
                {**line("US consumer prices, 1871 to 2025", prices_to_2025, {"United States": "United States"}, "number", 1), "log": True},
            ),
        ],
    }

    per_head = years(economics.get_real_gross_domestic_product_per_capita()).astype(float)
    output = per_head.loc["1870":"1896", ["United States", "United Kingdom", "Germany"]]
    output = output / output.loc["1873"] * 100
    out["p73-output"] = {
        "type": "line",
        "title": "Real GDP per person after 1873",
        "subtitle": "United States, United Kingdom and Germany, yearly, 1870 to 1896, 1873 = 100",
        "note": [
            "Output of the 19th century is a reconstruction from the production of farms, mines, factories and railways, made long afterwards, and a single year can be off by a few percent. Read it for the direction over several years.",
        ],
        "source": GMD,
        "x": list(output.index),
        "series": [{"name": country, "data": values(output[country], 1)} for country in output.columns],
        "format": "number",
    }

    shiller_long = shiller
    compare_price = pd.DataFrame({"1873": months_from(shiller_long["Price"], "1873-08"), "1893": months_from(shiller_long["Price"], "1893-01")})
    compare_real = pd.DataFrame(
        {"1873": months_from(shiller_long["Real Total Return Price"], "1873-08"), "1893": months_from(shiller_long["Real Total Return Price"], "1893-01")}
    )
    out["p73-1893"] = {
        "type": "tabs",
        "title": "US shares after the panics of 1873 and 1893",
        "subtitle": "S&P Composite, monthly, by months from August 1873 and from January 1893 (month 0 = 100), to August 1879 and January 1899: the price, and the total return after inflation",
        "note": [
            "The horizontal axis counts months from the last month before each fall: 0 is August 1873 on one line and January 1893 on the other, and 72 is August 1879 and January 1899.",
            "The total return after inflation adds the dividends, reinvested each month, and divides by consumer prices. Each value is the average of a month.",
        ],
        "source": SHILLER,
        "tabs": [
            tab("Price", line("S&P Composite price", compare_price, {"1873": "1873", "1893": "1893"}, "number", 1, xname="Months from the month before the panic")),
            tab("Real total return", line("S&P Composite total return after inflation", compare_real, {"1873": "1873", "1893": "1893"}, "number", 1, xname="Months from the month before the panic")),
        ],
    }

    # the numbers used in the text
    p, cpi, rtr, rp = shiller["Price"], shiller["Consumer Price Index"], shiller["Real Total Return Price"], shiller["Real Price"]
    ern, div = shiller["Earnings"], shiller["Dividend"]
    low70 = p.loc["1873-08":"1880-12"].idxmin()
    low93 = p.loc["1893-01":"1898-12"].idxmin()
    b = britain
    o = per_head
    facts = {
        "price 1873-02, 1873-08, 1873-11": [p.loc["1873-02"], p.loc["1873-08"], p.loc["1873-11"]],
        "price high 1871-1873": (p.loc["1871":"1873"].idxmax(), p.loc["1871":"1873"].max()),
        "price nov 1873 vs aug": p.loc["1873-11"] / p.loc["1873-08"] - 1,
        "price sep 1873 vs aug": p.loc["1873-09"] / p.loc["1873-08"] - 1,
        "price feb 1874 vs aug 1873": p.loc["1874-02"] / p.loc["1873-08"] - 1,
        "low month 1870s": (low70, p.loc[low70]),
        "price low vs aug 1873": p.loc[low70] / p.loc["1873-08"] - 1,
        "price low vs feb 1873": p.loc[low70] / p.loc["1873-02"] - 1,
        "first month price >= aug 1873": next(m for m in p.loc[low70:].index if p.loc[m] >= p.loc["1873-08"]),
        "cpi low vs aug 1873": cpi.loc[low70] / cpi.loc["1873-08"] - 1,
        "real price low vs aug 1873": rp.loc[low70] / rp.loc["1873-08"] - 1,
        "real TR low vs aug 1873": rtr.loc[low70] / rtr.loc["1873-08"] - 1,
        "real TR min after aug 1873": (rtr.loc["1873-08":"1880-12"].idxmin(), rtr.loc["1873-08":"1880-12"].min() / rtr.loc["1873-08"] - 1),
        "real TR first month back above aug 1873 after low": next(m for m in rtr.loc[low70:].index if rtr.loc[m] >= rtr.loc["1873-08"]),
        "real TR 1879-08 vs 1873-08": rtr.loc["1879-08"] / rtr.loc["1873-08"] - 1,
        "price 1879-08 vs 1873-08": p.loc["1879-08"] / p.loc["1873-08"] - 1,
        "earnings 1873-12, min": (ern.loc["1873-12"], ern.loc["1873":"1880"].idxmin(), ern.loc["1873":"1880"].min()),
        "earnings min vs dec 1873": ern.loc["1873":"1880"].min() / ern.loc["1873-12"] - 1,
        "earnings min vs aug 1873": ern.loc["1873":"1880"].min() / ern.loc["1873-08"] - 1,
        "dividend 1873-12, min": (div.loc["1873-12"], div.loc["1873":"1880"].idxmin(), div.loc["1873":"1880"].min()),
        "dividend min vs dec 1873": div.loc["1873":"1880"].min() / div.loc["1873-12"] - 1,
        "dividend min vs aug 1873": div.loc["1873":"1880"].min() / div.loc["1873-08"] - 1,
        "P/E aug 1873, low month": (p.loc["1873-08"] / ern.loc["1873-08"], p.loc[low70] / ern.loc[low70]),
        "earnings at low vs aug 1873": ern.loc[low70] / ern.loc["1873-08"] - 1,
        "dividend yield at low": div.loc[low70] / p.loc[low70],
        "dividend yield aug 1873": div.loc["1873-08"] / p.loc["1873-08"],
        "long rate 1873-08, 1879-03": (shiller["Long Interest Rate"].loc["1873-08"], shiller["Long Interest Rate"].loc["1879-03"]),
        "bank rate avg": b["Bank Rate"].loc["1865":"1880"].round(4).to_dict(),
        "bank rate avg 1865-1880": b["Bank Rate"].loc["1865":"1880"].mean(),
        "consols": b["Consols"].loc["1870":"1880"].round(4).to_dict(),
        "uk growth": b["Growth"].loc["1870":"1880"].round(4).to_dict(),
        "uk unemployment": b["Unemployment"].loc["1870":"1880"].round(4).to_dict(),
        "uk shares vs 1873": (b["Shares"].loc["1870":"1880"] / b["Shares"].loc["1873"] - 1).round(4).to_dict(),
        "us cpi yearly (1873=100)": prices["United States"].round(1).to_dict(),
        "uk cpi yearly (1873=100)": prices["United Kingdom"].round(1).to_dict(),
        "us cpi low year": (prices["United States"].idxmin(), prices["United States"].min()),
        "uk cpi low year": (prices["United Kingdom"].idxmin(), prices["United Kingdom"].min()),
        "us cpi 1879 vs 1873": prices["United States"].loc["1879"] / 100 - 1,
        "us cpi 1896 vs 1873": prices["United States"].loc["1896"] / 100 - 1,
        "uk cpi 1896 vs 1873": prices["United Kingdom"].loc["1896"] / 100 - 1,
        "uk cpi 1879 vs 1873": prices["United Kingdom"].loc["1879"] / 100 - 1,
        "us cpi per year 1873-1896": (prices["United States"].loc["1896"] / 100) ** (1 / 23) - 1,
        "uk cpi per year 1873-1896": (prices["United Kingdom"].loc["1896"] / 100) ** (1 / 23) - 1,
        "years of falling us cpi 1874-1896": int((prices["United States"].loc["1873":"1896"].diff().dropna() < 0).sum()),
        "uk real wages 1896 vs 1873": b["Real wages"].loc["1896"] / b["Real wages"].loc["1873"] - 1,
        "output (1873=100)": output.round(1).to_dict(),
        "us output per year 1873-1896": (output["United States"].loc["1896"] / 100) ** (1 / 23) - 1,
        "uk output per year 1873-1896": (output["United Kingdom"].loc["1896"] / 100) ** (1 / 23) - 1,
        "de output per year 1873-1896": (output["Germany"].loc["1896"] / 100) ** (1 / 23) - 1,
        "us output per year 1873-1879": (output["United States"].loc["1879"] / 100) ** (1 / 6) - 1,
        "us output 1894 vs 1892": o["United States"].loc["1894"] / o["United States"].loc["1892"] - 1,
        "us output 1875 vs 1873": o["United States"].loc["1875"] / o["United States"].loc["1873"] - 1,
        "us output first year above 1892": next(y for y in o.loc["1893":].index if o["United States"].loc[y] > o["United States"].loc["1892"]),
        "crisis years by country 1870-1880": {c: list(years(economics.get_banking_crisis()).loc["1870":"1880"].index[years(economics.get_banking_crisis()).loc["1870":"1880", c] == 1]) for c in ["United States", "Austria", "Hungary", "Germany", "Italy", "Canada", "United Kingdom"]},
        "crises 1873-1874": years(economics.get_banking_crisis()).loc["1873":"1874"].sum().loc[lambda s: s > 0].to_dict(),
        "1893: price jan, low": (p.loc["1893-01"], low93, p.loc[low93]),
        "1893: aug 1893 vs jan": p.loc["1893-08"] / p.loc["1893-01"] - 1,
        "1893: low vs jan": p.loc[low93] / p.loc["1893-01"] - 1,
        "1893: first month price >= jan 1893": next(m for m in p.loc[low93:].index if p.loc[m] >= p.loc["1893-01"]),
        "1893: real TR min": (rtr.loc["1893-01":"1898-12"].idxmin(), rtr.loc["1893-01":"1898-12"].min() / rtr.loc["1893-01"] - 1),
        "1893: real TR 1899-01 vs 1893-01": rtr.loc["1899-01"] / rtr.loc["1893-01"] - 1,
        "1893: price 1899-01 vs 1893-01": p.loc["1899-01"] / p.loc["1893-01"] - 1,
        "1893: earnings min vs jan 1893": (ern.loc["1893":"1898"].idxmin(), ern.loc["1893":"1898"].min() / ern.loc["1893-01"] - 1),
        "1893: dividend min vs jan 1893": (div.loc["1893":"1899"].idxmin(), div.loc["1893":"1899"].min() / div.loc["1893-01"] - 1),
        "1893: cpi low vs jan 1893": (cpi.loc["1893":"1898"].idxmin(), cpi.loc["1893":"1898"].min() / cpi.loc["1893-01"] - 1),
        "us cpi 2025 (1873=100), first year back above 1873": (prices_to_2025["United States"].loc["2025"], next(y for y in prices_to_2025.loc["1874":].index if prices_to_2025["United States"].loc[y] >= 100)),
        "us cpi dec 2025 vs 1873 average": shiller_to_2025["Consumer Price Index"].loc["2025-12"] / us_cpi_to_2025.loc["1873"],
        "months 46 and 72": (compare_price.loc[[3, 46, 43, 72]].round(1).to_dict(), compare_real.loc[[3, 46, 43, 72]].round(1).to_dict()),
    }
    for name, value in facts.items():
        print(f"{name:44s} {value if not isinstance(value, float) else round(value, 4)}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

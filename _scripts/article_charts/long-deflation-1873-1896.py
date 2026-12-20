"""The charts of /articles/long-deflation-1873-1896.

Writes assets/data/article-charts/long-deflation-1873-1896.json and nothing else.
Every series comes from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/long-deflation-1873-1896.py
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

SLUG = "long-deflation-1873-1896"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
SHILLER = "Robert Shiller, U.S. Stock Markets 1871-Present and CAPE Ratio"

MILLENNIUM = {
    "Real GDP": "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders",
    "Population": "Population (GB+NI)",
    "Consumer prices": "Consumer price index",
    "Wholesale prices": "Wholesale/producer price index",
    "GDP deflator": "GDP deflator at market prices",
    "Earnings per head": "Earnings per head",
    "Real wage": "Real consumption wages",
    "Consol yield": "Consols / long-term government bond yields",
    "Bank Rate": "Bank Rate (%, calendar year average)",
    "Broad money": "Broad Money",
    "Nominal GDP": "Nominal UK GDP at market prices",
    "Unemployment": "Unemployment rate",
    "Labour share": "Labour share, whole economy excluding rents",
    "Share prices": "Share prices",
}

PERIODS = {"1850 to 1873": ("1850", "1873"), "1873 to 1896": ("1873", "1896"), "1896 to 1913": ("1896", "1913")}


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


def years(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def rebase(frame, base: str):
    return frame / frame.loc[base] * 100


def growth_a_year(series: pd.Series, start: str, end: str) -> float:
    return (series.loc[end] / series.loc[start]) ** (1 / (int(end) - int(start))) - 1


def around(series: pd.Series, year: int, before: int, after: int, last: int, base: bool = True) -> pd.Series:
    """The series by years from a year, up to `last` years after it, on an axis that runs to `after`."""
    window = series.loc[str(year - before) : str(year + last)]
    if base:
        window = window / series.loc[str(year)] * 100
    window.index = range(-before, last + 1)
    return window.reindex(range(-before, after + 1))


def charts() -> dict:
    economics = Economics(start_date="1840-01-01", end_date="2025-12-31")
    out = {}

    millennium = years(economics.get_millennium_of_macroeconomic_data()).astype(float)
    uk = pd.DataFrame({name: millennium[column] for name, column in MILLENNIUM.items()})

    inflation = years(economics.get_inflation_rate(period="yearly")).astype(float)
    per_head = years(economics.get_real_gross_domestic_product_per_capita()).astype(float)
    nominal = years(economics.get_gross_domestic_product()).astype(float)
    deflator = years(economics.get_gross_domestic_product_deflator()).astype(float)
    debt = years(economics.get_government_debt_to_gdp_ratio()).astype(float)

    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    shiller_prices = shiller["Consumer Price Index"].astype(float).groupby(shiller.index.str[:4]).mean()

    # 1. prices
    uk_prices = rebase(uk[["Consumer prices", "Wholesale prices"]], "1873").loc["1860":"1900"]
    us_level = (1 + inflation["United States"]).cumprod()
    us_prices = pd.DataFrame({"Consumer prices": us_level, "Shiller": shiller_prices})
    us_prices = rebase(us_prices, "1873").loc["1860":"1900"]
    uk_change = inflation.loc["1860":"2025", ["United Kingdom"]]
    out["ld-prices"] = {
        "type": "tabs",
        "title": "Prices in the United Kingdom and the United States",
        "subtitle": "Yearly, 1860 to 1900, 1873 = 100: consumer and wholesale prices in the United Kingdom, and two price indices for the United States; and the yearly change in British consumer prices, 1860 to 2025",
        "note": [
            "The American consumer price level is built from the yearly inflation rates of the Global Macro Database. Robert Shiller's index is the yearly average of his monthly series, which starts in 1871 and before 1913 follows the wholesale prices of Warren and Pearson.",
            "The American rise of 1861 to 1865 is the paper money of the Civil War. The dollar could not be exchanged for gold from 1862 until January 1879.",
            "The tab 1860 to 2025 is the yearly change in British consumer prices from the Global Macro Database, which puts the fall from 1873 to 1896 at 23.4%, against 23.5% in the Bank of England's index. The last year with a fall was 1933, 1934 was flat, and in 2025 prices rose 3.4%.",
        ],
        "source": f"{BOE}; {GMD}; {SHILLER}",
        "tabs": [
            tab("United Kingdom", line("Consumer and wholesale prices in the United Kingdom", uk_prices, {"Consumer prices": "Consumer prices", "Wholesale prices": "Wholesale prices"}, "number", 1)),
            tab("United States", line("Consumer prices in the United States, two indices", us_prices, {"Consumer prices": "Consumer prices", "Shiller": "Shiller's index"}, "number", 1)),
            tab("1860 to 2025", line("Yearly change in British consumer prices, 1860 to 2025", uk_change, {"United Kingdom": "Consumer prices"}, "percent", kind="bar")),
        ],
    }

    # 2. output
    us_real = nominal["United States"] / deflator["United States"]
    real = pd.DataFrame({"United Kingdom": uk["Real GDP"], "United States": us_real})
    real_level = rebase(real, "1873").loc["1860":"1900"]
    growth = pd.DataFrame({country: {label: growth_a_year(real[country], *span) for label, span in PERIODS.items()} for country in real.columns})
    head = pd.DataFrame({"United Kingdom": per_head["United Kingdom"], "United States": per_head["United States"]})
    growth_head = pd.DataFrame({country: {label: growth_a_year(head[country], *span) for label, span in PERIODS.items()} for country in head.columns})
    out["ld-output"] = {
        "type": "tabs",
        "title": "Real GDP of the United Kingdom and the United States",
        "subtitle": "Yearly, 1860 to 1900, 1873 = 100, and the average growth a year of real GDP and of real GDP per person in three periods, 1850 to 1913",
        "note": [
            "British real GDP is the Bank of England's estimate at market prices within the borders of after 1922. American real GDP is GDP in dollars divided by the GDP deflator of the Global Macro Database.",
            "Growth a year is the compound rate between the first and the last year of each period, so it depends on those two years. Both 1873 and 1913 were years of high activity.",
        ],
        "source": f"{BOE}; {GMD}",
        "tabs": [
            tab("Real GDP", line("Real GDP", real_level, {"United Kingdom": "United Kingdom", "United States": "United States"}, "number", 1)),
            tab("Growth a year", line("Average growth a year of real GDP", growth, {"United Kingdom": "United Kingdom", "United States": "United States"}, "percent", kind="bar")),
            tab("Growth per person", line("Average growth a year of real GDP per person", growth_head, {"United Kingdom": "United Kingdom", "United States": "United States"}, "percent", kind="bar")),
        ],
    }

    # 3. wages, labour share, unemployment
    pay = rebase(uk[["Earnings per head", "Consumer prices", "Real wage"]], "1873").loc["1860":"1900"]
    share = uk.loc["1860":"1900", ["Labour share"]]
    unemployment = uk.loc["1860":"1900", ["Unemployment"]]
    out["ld-wages"] = {
        "type": "tabs",
        "title": "Pay, prices and the share of labour in the United Kingdom",
        "subtitle": "Yearly, 1860 to 1900: earnings per head, consumer prices and the real consumption wage with 1873 = 100, the share of labour in income, and the unemployment rate",
        "note": [
            "Earnings per head are average money earnings of those in work. The real consumption wage is those earnings divided by consumer prices.",
            "The share of labour is the pay of employees and the labour income of the self-employed as a share of income, with rents left out. The unemployment rate before 1913 comes from trade union records, so it covers skilled men in a few industries.",
        ],
        "source": BOE,
        "tabs": [
            tab("Pay and prices", line("Earnings per head, consumer prices and the real wage", pay, {"Earnings per head": "Earnings per head", "Consumer prices": "Consumer prices", "Real wage": "Real wage"}, "number", 1)),
            tab("Share of labour", line("Share of labour in income", share, {"Labour share": "Share of labour"}, "percent")),
            tab("Unemployment", line("Unemployment rate", unemployment, {"Unemployment": "Unemployment rate"}, "percent")),
        ],
    }

    # 4. money and interest
    money = rebase(uk[["Broad money", "Nominal GDP", "Real GDP"]], "1873").loc["1860":"1900"]
    rates = uk.loc["1860":"1900", ["Consol yield", "Bank Rate"]]
    out["ld-money"] = {
        "type": "tabs",
        "title": "Money, output and interest rates in the United Kingdom",
        "subtitle": "Yearly, 1860 to 1900: broad money, GDP in pounds and real GDP with 1873 = 100, and the yield on consols next to Bank Rate",
        "note": [
            "Broad money is notes and coin held by the public plus bank deposits. GDP in pounds divided by real GDP gives the price of everything produced, so the gap between those two lines is the fall in prices.",
            "Bank Rate is the average over the calendar year. The consol yield is the yield on the government's perpetual bonds.",
        ],
        "source": BOE,
        "tabs": [
            tab("Money and output", line("Broad money, GDP in pounds and real GDP", money, {"Broad money": "Broad money", "Nominal GDP": "GDP in pounds", "Real GDP": "Real GDP"}, "number", 1)),
            tab("Interest rates", line("Consol yield and Bank Rate", rates, {"Consol yield": "Consol yield", "Bank Rate": "Bank Rate"}, "percent")),
        ],
    }

    # 5. then and now: Japan from 1998 to 2012
    uk_level = (1 + inflation["United Kingdom"]).cumprod()
    japan_level = (1 + inflation["Japan"]).cumprod()
    span = dict(before=3, after=23)
    compare_prices = pd.DataFrame({"UK": around(uk_level, 1873, last=23, **span), "Japan": around(japan_level, 1998, last=14, **span)})
    compare_output = pd.DataFrame({"UK": around(per_head["United Kingdom"], 1873, last=23, **span), "Japan": around(per_head["Japan"], 1998, last=14, **span)})
    compare_nominal = pd.DataFrame({"UK": around(nominal["United Kingdom"], 1873, last=23, **span), "Japan": around(nominal["Japan"], 1998, last=14, **span)})
    compare_debt = pd.DataFrame({"UK": around(debt["United Kingdom"], 1873, last=23, base=False, **span), "Japan": around(debt["Japan"], 1998, last=14, base=False, **span)})
    labels = {"UK": "United Kingdom from 1873", "Japan": "Japan from 1998"}
    xname = "Years from the highest price level"
    out["ld-japan"] = {
        "type": "tabs",
        "title": "The United Kingdom after 1873 and Japan after 1998",
        "subtitle": "Yearly, by years from the highest consumer price level (1873 and 1998), 1870 to 1896 and 1995 to 2012: consumer prices, real GDP per person and GDP in own currency with year 0 = 100, and government debt as a share of GDP",
        "note": [
            "The horizontal axis counts years from the year consumer prices were highest: 0 is 1873 on one line and 1998 on the other. The British line runs to year 23 (1896) and the Japanese line to year 14 (2012), the years consumer prices were lowest.",
            "The price level is built from the database's yearly inflation rates. Japanese consumer prices include the rise in the consumption tax of April 1997.",
        ],
        "source": GMD,
        "tabs": [
            tab("Consumer prices", line("Consumer price level", compare_prices, labels, "number", 1, xname=xname)),
            tab("Real GDP per person", line("Real GDP per person", compare_output, labels, "number", 1, xname=xname)),
            tab("GDP in money", line("GDP in own currency", compare_nominal, labels, "number", 1, xname=xname)),
            tab("Government debt", line("Government debt as a share of GDP", compare_debt, labels, "percent", xname=xname)),
        ],
    }

    # the numbers used in the text
    def change(series, start, end):
        return series.loc[end] / series.loc[start] - 1

    uk_head = uk["Real GDP"] / uk["Population"]
    facts = {
        "UK yearly change (GMD) 1860-2025: falling years after 1896, last fall, 2025": ([y for y in uk_change.index if uk_change.loc[y, "United Kingdom"] < 0 and y > "1896"], round(uk_change.loc["2025", "United Kingdom"], 4)),
        "UK yearly change (GMD) vs BoE 1861-1913 max abs gap": round((uk_change.loc["1861":"1913", "United Kingdom"] - uk["Consumer prices"].pct_change().loc["1861":"1913"]).abs().max(), 4),
        "UK 1873 -> 1896 total change": {name: round(change(uk[name], "1873", "1896"), 4) for name in ["Consumer prices", "Wholesale prices", "GDP deflator", "Earnings per head", "Real wage", "Broad money", "Nominal GDP", "Real GDP", "Population", "Share prices"]},
        "UK growth a year by period": {name: {label: round(growth_a_year(uk[name], *span_), 4) for label, span_ in PERIODS.items()} for name in ["Consumer prices", "Wholesale prices", "GDP deflator", "Earnings per head", "Real wage", "Broad money", "Nominal GDP", "Real GDP", "Population"]},
        "UK real GDP per head (BoE) growth a year": {label: round(growth_a_year(uk_head, *span_), 4) for label, span_ in PERIODS.items()},
        "UK consumer prices lowest 1873-1913": uk["Consumer prices"].loc["1873":"1913"].idxmin(),
        "UK wholesale prices lowest 1873-1913": uk["Wholesale prices"].loc["1873":"1913"].idxmin(),
        "UK years of falling consumer prices 1874-1896": int((uk["Consumer prices"].pct_change().loc["1874":"1896"] < 0).sum()),
        "UK largest yearly fall of consumer prices 1874-1896": (uk["Consumer prices"].pct_change().loc["1874":"1896"].idxmin(), round(uk["Consumer prices"].pct_change().loc["1874":"1896"].min(), 4)),
        "UK consumer prices 1913 vs 1873 / vs 1896": (round(change(uk["Consumer prices"], "1873", "1913"), 4), round(change(uk["Consumer prices"], "1896", "1913"), 4)),
        "UK consumer prices first year above 1873": next((y for y in uk["Consumer prices"].loc["1874":].index if uk["Consumer prices"].loc[y] > uk["Consumer prices"].loc["1873"]), None),
        "UK years of falling real GDP 1874-1896": [y for y in uk.loc["1874":"1896"].index if uk["Real GDP"].pct_change().loc[y] < 0],
        "UK real GDP yearly change in those years": uk["Real GDP"].pct_change().loc["1874":"1896"].round(4).to_dict(),
        "UK prices (1873=100)": uk_prices.round(1).to_dict(),
        "US prices (1873=100)": us_prices.round(1).to_dict(),
        "US 1873 -> 1896": {"consumer prices (GMD)": round(change(us_level, "1873", "1896"), 4), "Shiller index": round(change(shiller_prices, "1873", "1896"), 4), "deflator": round(change(deflator["United States"], "1873", "1896"), 4), "nominal GDP": round(change(nominal["United States"], "1873", "1896"), 4), "real GDP": round(change(us_real, "1873", "1896"), 4), "per head": round(change(per_head["United States"], "1873", "1896"), 4)},
        "US consumer prices lowest 1873-1913": (us_level.loc["1873":"1913"].idxmin(), shiller_prices.loc["1873":"1913"].idxmin()),
        "US years of falling consumer prices 1874-1896": int((inflation["United States"].loc["1874":"1896"] < 0).sum()),
        "real GDP (1873=100)": real_level.round(1).to_dict(),
        "growth a year": growth.round(4).to_dict(),
        "growth a year per person": growth_head.round(4).to_dict(),
        "per head 1873 -> 1896": {c: round(change(per_head[c], "1873", "1896"), 4) for c in ["United Kingdom", "United States", "Germany", "France"]},
        "pay (1873=100)": pay.round(1).to_dict(),
        "labour share": share["Labour share"].round(4).to_dict(),
        "labour share low / high 1860-1900": (share["Labour share"].idxmin(), share["Labour share"].idxmax()),
        "unemployment": unemployment["Unemployment"].round(4).to_dict(),
        "unemployment average 1851-1873, 1874-1896, 1897-1913": (round(uk["Unemployment"].loc["1851":"1873"].mean(), 4), round(uk["Unemployment"].loc["1874":"1896"].mean(), 4), round(uk["Unemployment"].loc["1897":"1913"].mean(), 4)),
        "unemployment highest 1874-1896": (uk["Unemployment"].loc["1874":"1896"].idxmax(), round(uk["Unemployment"].loc["1874":"1896"].max(), 4)),
        "years earnings per head fell 1874-1896": int((uk["Earnings per head"].pct_change().loc["1874":"1896"] < 0).sum()),
        "earnings per head low after 1873": (uk["Earnings per head"].loc["1873":"1896"].idxmin(), round(uk["Earnings per head"].loc["1873":"1896"].min() / uk["Earnings per head"].loc["1873"] - 1, 4)),
        "earnings first year above 1873": next(y for y in uk["Earnings per head"].loc["1874":].index if uk["Earnings per head"].loc[y] > uk["Earnings per head"].loc["1873"]),
        "money (1873=100)": money.round(1).to_dict(),
        "velocity change a year (nominal GDP / broad money)": {label: round(growth_a_year(uk["Nominal GDP"] / uk["Broad money"], *span_), 4) for label, span_ in PERIODS.items()},
        "broad money to GDP 1873, 1896": (round(uk["Broad money"].loc["1873"] / uk["Nominal GDP"].loc["1873"], 4), round(uk["Broad money"].loc["1896"] / uk["Nominal GDP"].loc["1896"], 4)),
        "rates": rates.round(4).to_dict(),
        "consol yield 1873, 1896, low": (uk["Consol yield"].loc["1873"], uk["Consol yield"].loc["1896"], uk["Consol yield"].loc["1850":"1913"].idxmin(), uk["Consol yield"].loc["1850":"1913"].min()),
        "consol yield average 1874-1896 and consumer price change a year": (round(uk["Consol yield"].loc["1874":"1896"].mean(), 4), round(growth_a_year(uk["Consumer prices"], "1873", "1896"), 4)),
        "consol yield 1913": uk["Consol yield"].loc["1913"],
        "Bank Rate average 1851-1873, 1874-1896": (round(uk["Bank Rate"].loc["1851":"1873"].mean(), 4), round(uk["Bank Rate"].loc["1874":"1896"].mean(), 4)),
        "compare prices": compare_prices.round(1).to_dict(),
        "compare output": compare_output.round(1).to_dict(),
        "compare nominal": compare_nominal.round(1).to_dict(),
        "compare debt": compare_debt.round(4).to_dict(),
        "Japan consumer prices highest 1990-2012 / lowest 1998-2012": (japan_level.loc["1990":"2012"].idxmax(), japan_level.loc["1998":"2012"].idxmin()),
        "Japan 1998 -> 2012": {"consumer prices": round(change(japan_level, "1998", "2012"), 4), "deflator": round(change(deflator["Japan"], "1998", "2012"), 4), "nominal GDP": round(change(nominal["Japan"], "1998", "2012"), 4), "per head": round(change(per_head["Japan"], "1998", "2012"), 4)},
        "Japan years of falling consumer prices 1999-2012": int((inflation["Japan"].loc["1999":"2012"] < 0).sum()),
        "Japan a year 1998-2012": {"consumer prices": round(growth_a_year(japan_level, "1998", "2012"), 4), "per head": round(growth_a_year(per_head["Japan"], "1998", "2012"), 4)},
        "UK (GMD) 1873 -> 1887 and -> 1896": {"consumer prices": (round(change(uk_level, "1873", "1887"), 4), round(change(uk_level, "1873", "1896"), 4)), "per head": (round(change(per_head["United Kingdom"], "1873", "1887"), 4), round(change(per_head["United Kingdom"], "1873", "1896"), 4)), "nominal": (round(change(nominal["United Kingdom"], "1873", "1887"), 4), round(change(nominal["United Kingdom"], "1873", "1896"), 4))},
    }
    for name, value in facts.items():
        print(f"{name}\n    {value}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

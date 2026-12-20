"""The charts of /articles/panic-of-1819.

Writes assets/data/article-charts/panic-of-1819.json and nothing else.
Every series comes from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/panic-of-1819.py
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

SLUG = "panic-of-1819"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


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


def price_level(inflation: pd.Series, base: str) -> pd.Series:
    """A price index from yearly inflation rates, with the base year at 100."""
    level = (1 + inflation).cumprod()
    return level / level.loc[base] * 100


def around(series: pd.Series, year: int, before: int = 4, after: int = 8) -> pd.Series:
    """The series from some years before a year to some years after it, with that year at 100."""
    window = series.loc[str(year - before) : str(year + after)]
    window = window / series.loc[str(year)] * 100
    window.index = range(-before, after + 1)
    return window


def charts() -> dict:
    economics = Economics(start_date="1790-01-01", end_date="2025-12-31")
    out = {}

    inflation = years(economics.get_inflation_rate(period="yearly")).astype(float)
    us_prices_long = price_level(inflation["United States"], "1814")
    uk_prices_long = price_level(inflation["United Kingdom"], "1814")
    prices = pd.DataFrame({"United States": us_prices_long, "United Kingdom": uk_prices_long}).loc["1810":"1830"]
    us_inflation = inflation.loc["1810":"1830", ["United States"]]
    us_to_2025 = pd.DataFrame({"United States": us_prices_long}).loc["1810":"2025"]
    out["p19-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in the United States and the United Kingdom",
        "subtitle": "Yearly, 1810 to 1830: the consumer price level with 1814 = 100 and the yearly change of American consumer prices, and the American price level from 1810 to 2025 on a log scale",
        "note": [
            "The price level is built from the database's yearly inflation rates and set to 100 in 1814, the last year of the War of 1812 and the year American prices were highest.",
            "Consumer prices of these years are a reconstruction from a small number of goods, mostly food and fuel in a few cities. The database repeats the American price index of 1818 in 1819, so the zero of that year is a value carried forward and not a measurement.",
            "On the longest view the scale is logarithmic, so equal steps are equal percentage changes. American prices fell in 45 of the 85 years from 1815 to 1899 and in 2 of the 76 years from 1950 to 2025.",
        ],
        "source": GMD,
        "tabs": [
            tab("Price level", line("Consumer price level", prices, {"United States": "United States", "United Kingdom": "United Kingdom"}, "number", 1)),
            tab("Yearly change", line("Yearly change of American consumer prices", us_inflation, {"United States": "United States"}, "percent", kind="bar")),
            tab("1810 to 2025", line("American consumer price level, 1814 = 100", us_to_2025, {"United States": "United States"}, "number", 1, log=True)),
        ],
    }

    exports = years(economics.get_exports()).astype(float)["United States"]
    imports = years(economics.get_imports()).astype(float)["United States"]
    nominal = years(economics.get_gross_domestic_product()).astype(float)["United States"]
    trade = pd.DataFrame({"Exports": exports, "Imports": imports}).loc["1810":"1830"]
    trade_share = pd.DataFrame({"Exports": exports / nominal, "Imports": imports / nominal}).loc["1810":"1830"]
    out["p19-trade"] = {
        "type": "tabs",
        "title": "Exports and imports of the United States",
        "subtitle": "Goods, yearly, 1810 to 1830: in millions of dollars of each year, and as a share of GDP",
        "note": [
            "The values are in the dollars of each year, so they fall when prices fall, also when the same number of bales and barrels is shipped.",
            "The low values of 1813 and 1814 are the British blockade in the War of 1812. The share of GDP divides by an estimate of output made long afterwards, so read it for the size of the swing and not for the level.",
            "Rothbard's index of the prices of the export staples at Charleston, which is not in the dataset, stood at 169 in August 1818 and at 77 in June 1819.",
        ],
        "source": GMD,
        "tabs": [
            tab("Millions of dollars", line("Exports and imports in dollars", trade, {"Exports": "Exports", "Imports": "Imports"}, "number", 1)),
            tab("Share of GDP", line("Exports and imports as a share of GDP", trade_share, {"Exports": "Exports", "Imports": "Imports"}, "percent")),
        ],
    }

    per_head = years(economics.get_real_gross_domestic_product_per_capita()).astype(float)
    deflator = years(economics.get_gross_domestic_product_deflator()).astype(float)["United States"]
    population = years(economics.get_population_statistics()).astype(float)["United States"]
    output = per_head.loc["1810":"1830", ["United States", "United Kingdom"]]
    output = output / output.loc["1818"] * 100
    real = nominal / deflator
    split = pd.DataFrame({"GDP in dollars": nominal, "Prices": deflator, "Real GDP": real}).loc["1810":"1830"]
    split = split / split.loc["1814"] * 100
    out["p19-output"] = {
        "type": "tabs",
        "title": "Output of the United States around 1819",
        "subtitle": "Yearly, 1810 to 1830: real GDP per person in the United States and the United Kingdom with 1818 = 100, and American GDP in dollars split into prices and real GDP with 1814 = 100",
        "note": [
            "Output of the early 19th century is a reconstruction made long afterwards from what is known of farms, shipping and a few industries. A single year can be off by a few percent, so read it for the direction over several years.",
            "On the second tab prices are the GDP deflator, and real GDP is GDP in dollars divided by it.",
        ],
        "source": GMD,
        "tabs": [
            tab("Real GDP per person", line("Real GDP per person", output, {"United States": "United States", "United Kingdom": "United Kingdom"}, "number", 1)),
            tab("Dollars, prices and volume", line("American GDP in dollars, prices and real GDP", split, {"GDP in dollars": "GDP in dollars", "Prices": "Prices", "Real GDP": "Real GDP"}, "number", 1)),
        ],
    }

    crises = years(economics.get_banking_crisis()).astype(float)
    counted = crises.loc["1800":"1840"]
    count = pd.DataFrame({"Countries": counted.sum(axis=1)})

    us_per_head = per_head["United States"]
    compare_prices = pd.DataFrame({"1814": around(us_prices_long, 1814), "1920": around(us_prices_long, 1920)})
    compare_output = pd.DataFrame({"1814": around(us_per_head, 1814), "1920": around(us_per_head, 1920)})
    compare_exports = pd.DataFrame({"1814": around(exports / nominal * 100, 1814) * (exports / nominal).loc["1814"], "1920": around(exports / nominal * 100, 1920) * (exports / nominal).loc["1920"]}) / 100
    out["p19-1920"] = {
        "type": "tabs",
        "title": "The United States after the wars of 1812 and 1914",
        "subtitle": "Yearly, by years from the highest price level of each war (1814 and 1920), from 1810 to 1822 and from 1916 to 1928: consumer prices and real GDP per person with year 0 = 100, and exports as a share of GDP",
        "note": [
            "The horizontal axis counts years from the year consumer prices were highest: 0 is 1814 on one line and 1920 on the other, and 8 is 1822 and 1928.",
            "The price level is built from the database's yearly inflation rates. The exports of 1813 and 1814 were held down by the British blockade.",
        ],
        "source": GMD,
        "tabs": [
            tab("Consumer prices", line("Consumer price level", compare_prices, {"1814": "1814", "1920": "1920"}, "number", 1, xname="Years from the highest price level")),
            tab("Real GDP per person", line("Real GDP per person", compare_output, {"1814": "1814", "1920": "1920"}, "number", 1, xname="Years from the highest price level")),
            tab("Exports", line("Exports as a share of GDP", compare_exports, {"1814": "1814", "1920": "1920"}, "percent", xname="Years from the highest price level")),
        ],
    }

    # the numbers used in the text
    revenue = years(economics.get_government_revenue()).astype(float)["United States"]
    p, o, n, d = us_prices_long, us_per_head, nominal, deflator
    uk = per_head["United Kingdom"]
    facts = {
        "us inflation 1810-1830": inflation["United States"].loc["1810":"1830"].round(4).to_dict(),
        "us prices (1814=100)": prices["United States"].round(1).to_dict(),
        "uk prices (1814=100)": prices["United Kingdom"].round(1).to_dict(),
        "us price high 1800-1830": (p.loc["1800":"1830"].idxmax()),
        "us prices 1818 vs 1814": p.loc["1818"] / p.loc["1814"] - 1,
        "us prices 1821 vs 1814": p.loc["1821"] / p.loc["1814"] - 1,
        "us prices 1821 vs 1818": p.loc["1821"] / p.loc["1818"] - 1,
        "us prices 1824 vs 1814": p.loc["1824"] / p.loc["1814"] - 1,
        "us prices 1824 vs 1818": p.loc["1824"] / p.loc["1818"] - 1,
        "us prices low 1814-1840": (p.loc["1814":"1840"].idxmin(), p.loc["1814":"1840"].min() / 100 - 1),
        "us prices 1814 vs 1811": p.loc["1814"] / p.loc["1811"] - 1,
        "us prices 1821 vs 1811": p.loc["1821"] / p.loc["1811"] - 1,
        "uk prices 1822 vs 1814 / vs 1818": (uk_prices_long.loc["1822"] / uk_prices_long.loc["1814"] - 1, uk_prices_long.loc["1822"] / uk_prices_long.loc["1818"] - 1),
        "uk prices 1821 vs 1818": uk_prices_long.loc["1821"] / uk_prices_long.loc["1818"] - 1,
        "uk prices 1821 vs 1814": uk_prices_long.loc["1821"] / uk_prices_long.loc["1814"] - 1,
        "uk prices high": uk_prices_long.loc["1800":"1830"].idxmax(),
        "us prices first year above 1814": next(y for y in p.loc["1815":].index if p.loc[y] > 100),
        "us prices 2025 (1814=100)": p.loc["2025"],
        "us inflation 2025": inflation["United States"].loc["2025"],
        "us inflation gaps 1810-2025": int(inflation["United States"].loc["1810":"2025"].isna().sum()),
        "falling us years 1815-1899, 1950-2025": (int((inflation["United States"].loc["1815":"1899"] < 0).sum()), int((inflation["United States"].loc["1950":"2025"] < 0).sum())),
        "years of falling us prices 1815-1821": int((inflation["United States"].loc["1815":"1821"] < 0).sum()),
        "exports": exports.loc["1810":"1830"].round(1).to_dict(),
        "imports": imports.loc["1810":"1830"].round(1).to_dict(),
        "exports 1821 vs 1818 / vs 1817": (exports.loc["1821"] / exports.loc["1818"] - 1, exports.loc["1821"] / exports.loc["1817"] - 1),
        "exports 1819 vs 1818": exports.loc["1819"] / exports.loc["1818"] - 1,
        "imports 1821 vs 1818 / vs 1816": (imports.loc["1821"] / imports.loc["1818"] - 1, imports.loc["1821"] / imports.loc["1816"] - 1),
        "imports 1819 vs 1818": imports.loc["1819"] / imports.loc["1818"] - 1,
        "exports first year above 1818": next(y for y in exports.loc["1819":].index if exports.loc[y] > exports.loc["1818"]),
        "imports first year above 1818": next(y for y in imports.loc["1819":].index if imports.loc[y] > imports.loc["1818"]),
        "export share": trade_share["Exports"].round(4).to_dict(),
        "import share": trade_share["Imports"].round(4).to_dict(),
        "deficit 1815-1818 sum, 1819-1821 sum": ((imports - exports).loc["1815":"1818"].sum(), (imports - exports).loc["1819":"1821"].sum()),
        "trade gap by year": (imports - exports).loc["1814":"1823"].round(1).to_dict(),
        "revenue": revenue.loc["1814":"1823"].round(1).to_dict(),
        "output (1818=100)": output.round(1).to_dict(),
        "us output 1819 vs 1818": o.loc["1819"] / o.loc["1818"] - 1,
        "us output 1819 vs 1814": o.loc["1819"] / o.loc["1814"] - 1,
        "us output first year above 1818 / 1814": (next(y for y in o.loc["1819":].index if o.loc[y] > o.loc["1818"]), next(y for y in o.loc["1815":].index if o.loc[y] > o.loc["1814"])),
        "us output 1821 vs 1818": o.loc["1821"] / o.loc["1818"] - 1,
        "uk output 1819 vs 1818": uk.loc["1819"] / uk.loc["1818"] - 1,
        "uk output 1820 vs 1818": uk.loc["1820"] / uk.loc["1818"] - 1,
        "split (1814=100)": split.round(1).to_dict(),
        "gdp dollars 1820 vs 1814 / 1818": (n.loc["1820"] / n.loc["1814"] - 1, n.loc["1820"] / n.loc["1818"] - 1),
        "gdp dollars low": n.loc["1814":"1830"].idxmin(),
        "deflator 1820 vs 1814 / 1821 vs 1818": (d.loc["1820"] / d.loc["1814"] - 1, d.loc["1821"] / d.loc["1818"] - 1),
        "real gdp 1820 vs 1814 / 1818": (real.loc["1820"] / real.loc["1814"] - 1, real.loc["1820"] / real.loc["1818"] - 1),
        "real gdp 1819 vs 1818": real.loc["1819"] / real.loc["1818"] - 1,
        "population growth 1814-1820 per year": (population.loc["1820"] / population.loc["1814"]) ** (1 / 6) - 1,
        "gdp dollars first year above 1814": next(y for y in n.loc["1815":].index if n.loc[y] > n.loc["1814"]),
        "us crisis years": list(crises.index[crises["United States"] == 1]),
        "marked 1818-1821": {y: list(crises.columns[crises.loc[y] == 1]) for y in ["1818", "1819", "1820", "1821"]},
        "marked 1825": list(crises.columns[crises.loc["1825"] == 1]),
        "marked 1837": list(crises.columns[crises.loc["1837"] == 1]),
        "marked 1920, 1921": {y: list(crises.columns[crises.loc[y] == 1]) for y in ["1919", "1920", "1921", "1922"]},
        "countries per year": count["Countries"].astype(int).to_dict(),
        "countries covered in 1819": int(crises.loc["1819"].notna().sum()),
        "compare prices": compare_prices.round(1).to_dict(),
        "compare output": compare_output.round(1).to_dict(),
        "compare exports": compare_exports.round(4).to_dict(),
        "1920: prices 1922 vs 1920": p.loc["1922"] / p.loc["1920"] - 1,
        "1920: prices 1920 vs 1916": p.loc["1920"] / p.loc["1916"] - 1,
        "1920: prices 1928 vs 1920": p.loc["1928"] / p.loc["1920"] - 1,
        "1814: prices 1822 vs 1814": p.loc["1822"] / p.loc["1814"] - 1,
        "1920: output 1921 vs 1920 / vs 1919 / vs 1918": (o.loc["1921"] / o.loc["1920"] - 1, o.loc["1921"] / o.loc["1919"] - 1, o.loc["1921"] / o.loc["1918"] - 1),
        "1920: output first year above 1920 / 1918": (next(y for y in o.loc["1921":].index if o.loc[y] > o.loc["1920"]), next(y for y in o.loc["1919":].index if o.loc[y] > o.loc["1918"])),
        "1920: output 1923 vs 1920": o.loc["1923"] / o.loc["1920"] - 1,
        "1920: gdp dollars 1921 vs 1920, 1922 vs 1920": (n.loc["1921"] / n.loc["1920"] - 1, n.loc["1922"] / n.loc["1920"] - 1),
        "1920: exports 1922 vs 1920": exports.loc["1922"] / exports.loc["1920"] - 1,
        "1920: exports dollars 1916-1928": exports.loc["1916":"1928"].round(0).to_dict(),
        "1920: export share 1919,1920,1922": ((exports / n).loc[["1916", "1919", "1920", "1921", "1922", "1923"]].round(4).to_dict()),
        "1920: deflator 1922 vs 1920": d.loc["1922"] / d.loc["1920"] - 1,
        "charleston index 169 vs 138, 77 vs 169": (169 / 138 - 1, 77 / 169 - 1),
        "1814: output 1816 vs 1814, 1817 vs 1814": (o.loc["1816"] / o.loc["1814"] - 1, o.loc["1817"] / o.loc["1814"] - 1),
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

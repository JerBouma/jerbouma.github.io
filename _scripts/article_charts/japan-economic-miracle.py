"""The charts of /articles/japan-economic-miracle.

Writes assets/data/article-charts/japan-economic-miracle.json and nothing else.
The yearly series come from the Finance Toolkit's Economics module, which needs no key.
The Nikkei 225 comes from the Toolkit class and needs a FinancialModelingPrep key in
FINANCIAL_MODELING_PREP_KEY.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/japan-economic-miracle.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "japan-economic-miracle"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
LARGE = ["Japan", "United States", "Germany", "France", "United Kingdom", "Italy", "Canada"]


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
    return frame.astype(float)


def yearly_growth(series: pd.Series, start: int, end: int) -> float:
    """The compound yearly growth rate between two years."""
    return (series.loc[str(end)] / series.loc[str(start)]) ** (1 / (end - start)) - 1


def around(series: pd.Series, year: int, before: int = 18, after: int = 8) -> pd.Series:
    """The series from some years before a year to some years after it."""
    window = series.loc[str(year - before) : str(year + after)].copy()
    window.index = range(-before, after + 1)
    return window


def charts() -> dict:
    economics = Economics(start_date="1940-01-01", end_date="2025-12-31")
    out = {}

    nominal = years(economics.get_gross_domestic_product())
    deflator = years(economics.get_gross_domestic_product_deflator())
    per_head = years(economics.get_real_gross_domestic_product_per_capita())
    population = years(economics.get_population_statistics())
    real = nominal / deflator
    growth = real.pct_change()

    index = (real[["Japan", "Germany", "United States"]] / real[["Japan", "Germany", "United States"]].loc["1955"] * 100).loc["1950":"1990"]
    japan_growth = growth.loc["1950":"1990", ["Japan"]]
    japan_growth_to_2025 = growth.loc["1950":"2025", ["Japan"]]
    out["jem-growth"] = {
        "type": "tabs",
        "title": "Real GDP of Japan, West Germany and the United States",
        "subtitle": "Yearly, 1950 to 1990: real GDP with 1955 = 100, and the yearly growth of Japan's real GDP, 1950 to 1990 and 1950 to 2025",
        "note": [
            "Real GDP is GDP in the money of each year divided by the database's GDP deflator. Germany is West Germany for these years.",
            "The levels are set to 100 in 1955, so the chart compares how fast each economy grew and says nothing about its size. In dollars of 1955 Japan's output was 5.9% of that of the United States.",
        ],
        "source": GMD,
        "tabs": [
            tab("Real GDP", line("Real GDP", index, {"Japan": "Japan", "Germany": "West Germany", "United States": "United States"}, "number", 1)),
            tab("Japan's yearly growth", line("Yearly growth of Japan's real GDP", japan_growth, {"Japan": "Japan"}, "percent", kind="bar")),
            tab("1950 to 2025", line("Yearly growth of Japan's real GDP, 1950 to 2025", japan_growth_to_2025, {"Japan": "Japan"}, "percent", kind="bar")),
        ],
    }

    investment = years(economics.get_investment_to_gdp_ratio())
    exports = years(economics.get_exports_to_gdp_ratio())
    three = ["Japan", "Germany", "United States"]
    names = {"Japan": "Japan", "Germany": "West Germany", "United States": "United States"}
    out["jem-investment"] = {
        "type": "tabs",
        "title": "Investment and exports of Japan, West Germany and the United States",
        "subtitle": "Yearly, 1950 to 1990, as a share of GDP: investment, and exports of goods and services",
        "note": [
            "Investment is gross capital formation: machines, buildings, roads and houses, and the change in stocks. The database's ratio for Japan is a few points above the gross fixed capital formation in the national accounts, which leaves out stocks.",
            "Both are divided by GDP in the money of the same year, so a change in the price of exports or of capital goods moves the ratio as well.",
        ],
        "source": GMD,
        "tabs": [
            tab("Investment", line("Investment as a share of GDP", investment.loc["1950":"1990", three], names, "percent")),
            tab("Exports", line("Exports as a share of GDP", exports.loc["1950":"1990", three], names, "percent")),
        ],
    }

    inflation = years(economics.get_inflation_rate(period="yearly"))
    yen = years(economics.get_exchange_rates(period="yearly"))["Japan"]
    prices = inflation.loc["1955":"1990", ["Japan", "United States"]]
    yen_frame = pd.DataFrame({"Yen per dollar": yen}).loc["1955":"1990"]

    toolkit = Toolkit(
        ["^N225"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="1965-01-01",
        end_date="1980-12-31",
        benchmark_ticker=None,
    )
    daily = toolkit.get_historical_data(period="daily")["Close"].dropna().astype(float)
    monthly = toolkit.get_historical_data(period="monthly")["Close"].dropna().astype(float)
    nikkei = pd.DataFrame({"Nikkei 225": monthly})
    nikkei.index = nikkei.index.astype(str)
    out["jem-after"] = {
        "type": "tabs",
        "title": "Japan's prices, currency and share prices around 1973",
        "subtitle": "Consumer price inflation of Japan and the United States, yearly, 1955 to 1990; yen per dollar, yearly average, 1955 to 1990; Nikkei 225, end of month, January 1965 to December 1980",
        "note": [
            "The yen per dollar is the average of each year, so 1971 (348) and 1973 (271) mix the months before and after a change of regime. A lower line is a stronger yen.",
            "The Nikkei 225 is the price index in yen, without dividends and not corrected for inflation. The high and the low in the text are daily closes.",
        ],
        "source": "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025); Nikkei 225 via FinancialModelingPrep",
        "tabs": [
            tab("Inflation", line("Consumer price inflation", prices, {"Japan": "Japan", "United States": "United States"}, "percent")),
            tab("Yen per dollar", line("Yen per dollar", yen_frame, {"Yen per dollar": "Yen per dollar"}, "number", 1)),
            tab("Nikkei 225", line("Nikkei 225", nikkei, {"Nikkei 225": "Nikkei 225"}, "number", 0)),
        ],
    }

    compare_growth = pd.DataFrame({"Japan": around(growth["Japan"], 1973), "China": around(growth["China"], 2011)})
    compare_investment = pd.DataFrame({"Japan": around(investment["Japan"], 1973), "China": around(investment["China"], 2011)})
    compare_names = {"Japan": "Japan (year 0 is 1973)", "China": "China (year 0 is 2011)"}
    out["jem-china"] = {
        "type": "tabs",
        "title": "Japan around 1973 and China around 2011",
        "subtitle": "Yearly, by years from 1973 for Japan (1955 to 1981) and from 2011 for China (1993 to 2019): growth of real GDP, and investment as a share of GDP",
        "note": [
            "The horizontal axis counts years from the last year of fast growth: 0 is 1973 for Japan and 2011 for China, the year in which China's investment was the largest share of its GDP, and 8 is 1981 and 2019.",
            "China's official growth figures are smoother than those of other countries and have been questioned for some years, so read the Chinese line for its slope.",
        ],
        "source": GMD,
        "tabs": [
            tab("Real GDP growth", line("Growth of real GDP", compare_growth, compare_names, "percent", xname="Years from the last year of fast growth")),
            tab("Investment", line("Investment as a share of GDP", compare_investment, compare_names, "percent", xname="Years from the last year of fast growth")),
        ],
    }

    # the numbers used in the text
    dollars = years(economics.get_gross_domestic_product(usd=True))
    dollars_per_head = dollars / population
    j, jp = real["Japan"], per_head["Japan"]
    c = real["China"]
    ranking = {country: yearly_growth(real[country], 1955, 1973) for country in real.columns if pd.notna(real[country].loc["1955"]) and pd.notna(real[country].loc["1973"])}
    big = dollars.loc["1973"].dropna().sort_values(ascending=False).head(20).index
    facts = {
        "growth 1955-1973 large economies": {k: round(yearly_growth(real[k], 1955, 1973), 4) for k in LARGE},
        "growth 1973-1990 large economies": {k: round(yearly_growth(real[k], 1973, 1990), 4) for k in LARGE},
        "per head 1955-1973": {k: round(yearly_growth(per_head[k], 1955, 1973), 4) for k in LARGE},
        "per head 1973-1990": {k: round(yearly_growth(per_head[k], 1973, 1990), 4) for k in LARGE},
        "20 largest of 1973 in dollars, growth 1955-1973": {k: round(ranking.get(k, np.nan), 4) for k in big},
        "countries faster than japan 1955-1973": {k: round(v, 4) for k, v in ranking.items() if v > ranking["Japan"]},
        "japan real gdp 1973 / 1955": j.loc["1973"] / j.loc["1955"],
        "japan per head 1973 / 1955": jp.loc["1973"] / jp.loc["1955"],
        "germany, us real 1973/1955": (real["Germany"].loc["1973"] / real["Germany"].loc["1955"], real["United States"].loc["1973"] / real["United States"].loc["1955"]),
        "index 1973, 1990": index.loc[["1973", "1990"]].round(1).to_dict(),
        "japan growth by year": growth["Japan"].loc["1946":"1990"].round(4).to_dict(),
        "japan years >= 10% 1955-1973": [y for y in growth.loc["1955":"1973"].index if growth["Japan"].loc[y] >= 0.10],
        "japan lowest year 1955-1973": (growth["Japan"].loc["1955":"1973"].idxmin(), growth["Japan"].loc["1955":"1973"].min()),
        "japan highest year 1955-1973": (growth["Japan"].loc["1955":"1973"].idxmax(), growth["Japan"].loc["1955":"1973"].max()),
        "japan years of falling gdp 1947-1990": [y for y in growth.loc["1947":"1990"].index if growth["Japan"].loc[y] < 0],
        "japan highest year 1974-1990": (growth["Japan"].loc["1974":"1990"].idxmax(), growth["Japan"].loc["1974":"1990"].max()),
        "japan growth 1960-1970": yearly_growth(j, 1960, 1970),
        "japan real gdp 1967, 1968, 1970 / 1960": (j.loc["1967"] / j.loc["1960"], j.loc["1968"] / j.loc["1960"], j.loc["1970"] / j.loc["1960"]),
        "japan per head 1970 / 1960, yearly": (jp.loc["1970"] / jp.loc["1960"], yearly_growth(jp, 1960, 1970)),
        "japan real gdp 1990 / 1973": j.loc["1990"] / j.loc["1973"],
        "japan investment 1955, 1961, 1970, 1973, 1983": investment["Japan"].loc[["1955", "1961", "1970", "1973", "1983"]].round(4).to_dict(),
        "japan mean investment 1975-1990": investment["Japan"].loc["1975":"1990"].mean(),
        "japan growth 1950-1955, 1946-1955": (yearly_growth(j, 1950, 1955), yearly_growth(j, 1946, 1955)),
        "japan population growth 1955-1973": yearly_growth(population["Japan"], 1955, 1973),
        "japan population 1955, 1973": (population["Japan"].loc["1955"], population["Japan"].loc["1973"]),
        "dollars: japan vs us 1955, 1973, 1990": {y: dollars["Japan"].loc[y] / dollars["United States"].loc[y] for y in ["1955", "1973", "1990"]},
        "dollars: japan, germany 1966-1973": dollars.loc["1966":"1973", ["Japan", "Germany", "United Kingdom", "France"]].round(0).to_dict(),
        "dollars per head japan / us": {y: dollars_per_head["Japan"].loc[y] / dollars_per_head["United States"].loc[y] for y in ["1955", "1973", "1990"]},
        "dollars japan 1955, 1973": (dollars["Japan"].loc["1955"], dollars["Japan"].loc["1973"], dollars["United States"].loc["1955"], dollars["United States"].loc["1973"]),
        "investment share": investment.loc["1950":"1990", three].round(3).to_dict(),
        "investment share means 1955-1973": investment.loc["1955":"1973", three].mean().round(4).to_dict(),
        "investment share means 1974-1990": investment.loc["1974":"1990", three].mean().round(4).to_dict(),
        "japan investment high": (investment["Japan"].loc["1950":"1990"].idxmax(), investment["Japan"].loc["1950":"1990"].max()),
        "export share": exports.loc["1950":"1990", three].round(3).to_dict(),
        "export share means 1955-1973": exports.loc["1955":"1973", three].mean().round(4).to_dict(),
        "export share means 1974-1990": exports.loc["1974":"1990", three].mean().round(4).to_dict(),
        "japan export share min max 1955-1973": (exports["Japan"].loc["1955":"1973"].min(), exports["Japan"].loc["1955":"1973"].max()),
        "investment per point of growth japan 1956-1973, 1974-1990": (
            investment["Japan"].loc["1956":"1973"].mean() / growth["Japan"].loc["1956":"1973"].mean(),
            investment["Japan"].loc["1974":"1990"].mean() / growth["Japan"].loc["1974":"1990"].mean(),
        ),
        "mean growth japan 1956-1973, 1974-1990": (growth["Japan"].loc["1956":"1973"].mean(), growth["Japan"].loc["1974":"1990"].mean()),
        "mean investment japan 1956-1973, 1974-1990": (investment["Japan"].loc["1956":"1973"].mean(), investment["Japan"].loc["1974":"1990"].mean()),
        "investment per point of growth us, germany 1956-1973": (
            investment["United States"].loc["1956":"1973"].mean() / growth["United States"].loc["1956":"1973"].mean(),
            investment["Germany"].loc["1956":"1973"].mean() / growth["Germany"].loc["1956":"1973"].mean(),
        ),
        "inflation": prices.round(4).to_dict(),
        "japan mean inflation 1955-1972, 1975-1990": (inflation["Japan"].loc["1955":"1972"].mean(), inflation["Japan"].loc["1975":"1990"].mean()),
        "us mean inflation 1955-1972": inflation["United States"].loc["1955":"1972"].mean(),
        "yen": yen.loc["1950":"1990"].round(1).to_dict(),
        "nikkei first day": (str(daily.index[0]), daily.iloc[0]),
        "nikkei high to 1975": (str(daily.loc[:"1975"].idxmax()), daily.loc[:"1975"].max()),
        "nikkei low 1973-1975": (str(daily.loc["1973":"1975"].idxmin()), daily.loc["1973":"1975"].min()),
        "nikkei high / first": daily.loc[:"1975"].max() / daily.iloc[0],
        "nikkei low / high": daily.loc["1973":"1975"].min() / daily.loc[:"1975"].max() - 1,
        "nikkei first close above 1973 high": str(daily.loc["1973-02":][daily.loc["1973-02":] > daily.loc[:"1975"].max()].index[0]),
        "nikkei monthly jan 1965, dec 1972, jan 1973, sep 1973, oct 1974, dec 1980": monthly.loc[["1965-01", "1972-12", "1973-01", "1973-09", "1974-10", "1980-12"]].round(1).to_dict(),
        "nikkei year 1972": monthly.loc["1972-12"] / monthly.loc["1971-12"] - 1,
        "compare growth": compare_growth.round(4).to_dict(),
        "compare investment": compare_investment.round(4).to_dict(),
        "china growth 1993-2011, 2011-2019": (yearly_growth(c, 1993, 2011), yearly_growth(c, 2011, 2019)),
        "japan growth 1973-1981": yearly_growth(j, 1973, 1981),
        "china investment high": (investment["China"].loc["1980":"2019"].idxmax(), investment["China"].loc["1980":"2019"].max()),
        "china investment 1993, 2000, 2011, 2019": investment["China"].loc[["1993", "2000", "2011", "2019"]].round(4).to_dict(),
        "china mean investment 1994-2011, 2012-2019": (investment["China"].loc["1994":"2011"].mean(), investment["China"].loc["2012":"2019"].mean()),
        "china mean growth 1994-2011, 2012-2019": (growth["China"].loc["1994":"2011"].mean(), growth["China"].loc["2012":"2019"].mean()),
        "china investment per point of growth 1994-2011, 2012-2019": (
            investment["China"].loc["1994":"2011"].mean() / growth["China"].loc["1994":"2011"].mean(),
            investment["China"].loc["2012":"2019"].mean() / growth["China"].loc["2012":"2019"].mean(),
        ),
        "japan investment per point 1974-1981": investment["Japan"].loc["1974":"1981"].mean() / growth["Japan"].loc["1974":"1981"].mean(),
        "china lowest, highest growth 2012-2019": (growth["China"].loc["2012":"2019"].min(), growth["China"].loc["2012":"2019"].max()),
        "china growth 2011, 2012, 2019": growth["China"].loc[["2010", "2011", "2012", "2019"]].round(4).to_dict(),
        "china export share 2006, 2011, 2019": exports["China"].loc[["2006", "2011", "2019"]].round(4).to_dict(),
        "china years >= 9% 1993-2011": int((growth["China"].loc["1993":"2011"] >= 0.09).sum()),
        "japan growth 1990-2025, 2025": (yearly_growth(j, 1990, 2025), growth["Japan"].loc["2025"]),
        "japan years of falling gdp 1991-2025": [y for y in growth.loc["1991":"2025"].index if growth["Japan"].loc[y] < 0],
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

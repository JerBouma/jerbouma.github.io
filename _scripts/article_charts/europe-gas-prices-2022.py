"""The charts of /articles/europe-gas-prices-2022.

Writes assets/data/article-charts/europe-gas-prices-2022.json and nothing else.
The daily TTF price comes from Yahoo Finance and the World Bank, Eurostat and the BIS come
through the Finance Toolkit, all without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/europe-gas-prices-2022.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "europe-gas-prices-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

TTF_SOURCE = "ICE Endex Dutch TTF natural gas futures, daily settlement of the front-month contract, via Yahoo Finance"
WORLD_BANK_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
EUROSTAT_SOURCE = "Eurostat, Harmonised Index of Consumer Prices"
EUROSTAT_ACTIVITY_SOURCE = "Eurostat, quarterly national accounts, industrial producer and import prices, and unemployment"
BIS_CPI_SOURCE = "US Bureau of Labor Statistics consumer price index via the Bank for International Settlements"

# one barrel of oil holds about as much energy as 5.8 million British thermal units of gas
MMBTU_PER_BARREL = 5.8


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
    economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

    # 1. the Dutch TTF price by day
    toolkit = Toolkit(["TTF=F"], start_date="2017-10-01", end_date="2025-12-31", benchmark_ticker=None)
    history = text_index(toolkit.get_historical_data())
    ttf = history["Close"]
    ttf = (ttf["TTF=F"] if isinstance(ttf, pd.DataFrame) else ttf).dropna().astype(float)
    spike = pd.DataFrame({"ttf": ttf.loc["2021-01-04":"2023-12-29"]})
    long = pd.DataFrame({"ttf": ttf.loc["2018-01-02":"2023-12-29"]})
    out["gas-ttf"] = {
        "type": "tabs",
        "title": "Dutch TTF natural gas price",
        "subtitle": "Front-month TTF futures, daily settlement, euros per megawatt-hour, 4 January 2021 to 29 December 2023; and from 2 January 2018",
        "note": [
            "TTF, the Title Transfer Facility, is the Dutch trading point for gas and the reference price for north-west Europe. The front-month contract is gas for delivery in the next calendar month.",
            "A megawatt-hour of gas is about 3.4 million British thermal units, the unit of the American price.",
        ],
        "source": TTF_SOURCE,
        "tabs": [
            tab("2021 to 2023", chart("line", "TTF front-month price", spike, {"ttf": "TTF"}, "number", 2, area=True)),
            tab("2018 to 2023", chart("line", "TTF front-month price", long, {"ttf": "TTF"}, "number", 2, area=True)),
        ],
    }

    # 2. Europe, the United States and Japan
    commodities = text_index(economics.get_commodity_prices()).astype(float)
    gas = commodities[["Natural gas Europe", "Natural gas US", "Liquefied natural gas Japan"]]
    regions = gas.loc["2019-01":"2024-12"]
    ratio = pd.DataFrame({"ratio": gas["Natural gas Europe"] / gas["Natural gas US"]})
    out["gas-regions"] = {
        "type": "tabs",
        "title": "Natural gas prices in Europe, the United States and Japan",
        "subtitle": "Monthly average, US dollars per million British thermal units, January 2019 to December 2024; and the European price as a multiple of the American one",
        "note": [
            "Europe is the Dutch TTF price, the United States the spot price at Henry Hub in Louisiana and Japan the average price of liquefied natural gas at import, which follows long-term contracts tied to oil with a lag of several months.",
        ],
        "source": WORLD_BANK_SOURCE,
        "tabs": [
            tab("Prices", chart("line", "Natural gas prices", regions, {"Natural gas Europe": "Europe", "Natural gas US": "United States", "Liquefied natural gas Japan": "Japan (LNG)"}, "price", 2, directLabels=False)),
            tab("Europe against the United States", chart("line", "European gas price as a multiple of the American", ratio.loc["2019-01":"2024-12"], {"ratio": "Europe / United States"}, "multiple", 2, area=True)),
        ],
    }

    # 3. the real price since 1960 and the price against oil
    cpi = text_index(economics.get_consumer_price_index(countries=["United States"], period="monthly"))["United States"].astype(float)
    cpi = cpi.interpolate()  # eight months of 1960 and 1961 are missing in the source
    europe = gas["Natural gas Europe"]
    real = (europe / cpi * cpi.loc["2022-08"]).loc["1960-01":"2024-12"]
    real_frame = pd.DataFrame({"real": real, "nominal": europe.loc["1960-01":"2024-12"]})
    barrels = pd.DataFrame({"gas": europe * MMBTU_PER_BARREL, "brent": commodities["Crude oil Brent"]}).loc["2000-01":"2024-12"]
    out["gas-real"] = {
        "type": "tabs",
        "title": "European natural gas price since 1960",
        "subtitle": "Monthly average, US dollars per million British thermal units in prices of August 2022, January 1960 to December 2024; and the price per barrel of oil equivalent next to Brent crude oil, January 2000 to December 2024",
        "note": [
            "The real price divides the dollar price by the US consumer price index and multiplies it by the index of August 2022, so every month is in the dollars of that month. Eight months of 1960 and 1961 are missing in the index and filled in on a straight line.",
            "Before the TTF market existed the World Bank's European series was an average import price at the border, set by long-term contracts tied to oil. The level is comparable, the month-to-month movement before about 2010 is not.",
            "A barrel of oil holds about as much energy as 5.8 million British thermal units of gas, which is the factor used for the second tab.",
        ],
        "source": f"{WORLD_BANK_SOURCE}; {BIS_CPI_SOURCE}",
        "tabs": [
            tab("Real price", chart("line", "European gas price in dollars of August 2022", real_frame, {"real": "Real price"}, "price", 2, area=True)),
            tab("Against oil", chart("line", "European gas per barrel of oil equivalent and Brent", barrels, {"gas": "European gas", "brent": "Brent crude oil"}, "price", 1)),
        ],
    }
    significance = Econometrics(data=pd.DataFrame({"Real European gas price": real.loc[:"2022-08"]})).get_level_significance().T
    before = real.loc[:"2021-12"]

    # 4. consumer prices
    countries = ["Euro Area", "Netherlands", "Italy", "Germany", "Spain", "France"]
    inflation = {m: text_index(economics.get_inflation_rate(countries=countries, period="monthly", measure=m)).astype(float) for m in ("all", "energy", "core")}
    euro = pd.DataFrame({m: inflation[m]["Euro Area"] for m in inflation}).loc["2019-01":"2024-12"]
    energy = inflation["energy"].loc["2019-01":"2024-12"]
    out["gas-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in the euro area",
        "subtitle": "Harmonised index of consumer prices, change on the same month a year earlier, January 2019 to December 2024: all items, energy and all items less energy, food, alcohol and tobacco; and energy in five countries",
        "note": [
            "Energy is household energy and fuel: electricity, gas, heating oil and petrol. It was about a tenth of the euro area basket in these years.",
            "The Dutch index of these years recorded the price of new energy contracts, which most households did not pay because theirs was fixed for a year or longer, so it overstates the rise in 2022 and the fall in 2023.",
        ],
        "source": EUROSTAT_SOURCE,
        "tabs": [
            tab("Euro area", chart("line", "Euro area inflation", euro, {"energy": "Energy", "all": "All items", "core": "Core"}, "percent", 4, directLabels=False)),
            tab("Energy by country", chart("line", "Energy inflation by country", energy, {"Netherlands": "Netherlands", "Italy": "Italy", "Germany": "Germany", "Spain": "Spain", "France": "France"}, "percent", 4, directLabels=False)),
        ],
    }

    # 5. output, the terms of trade and unemployment
    growth = text_index(economics.get_gross_domestic_product_growth(countries=["Euro Area", "Germany", "Italy", "United States"])).astype(float)
    terms = text_index(economics.get_terms_of_trade(countries=["Euro Area", "Germany", "Italy"], period="monthly")).astype(float)
    terms = (terms / terms.loc["2021-01":"2021-06"].mean() * 100).loc["2019-01":"2023-12"]
    unemployment = text_index(economics.get_unemployment_rate(countries=["Euro Area", "Germany"], period="monthly")).astype(float)
    quarters = growth.loc["2021Q1":"2023Q4"]
    out["gas-winter"] = {
        "type": "tabs",
        "title": "Output, terms of trade and unemployment in the euro area",
        "subtitle": "Real GDP, change on the previous quarter, first quarter of 2021 to fourth quarter of 2023; terms of trade, monthly, January 2019 to December 2023, average of January to June 2021 = 100; and the unemployment rate, monthly, January 2019 to December 2023",
        "note": [
            "The terms of trade are export prices divided by import prices. A fall means a country has to export more to pay for the same imports.",
            "Quarterly growth is seasonally adjusted and not annualised, and it has been revised several times since the first estimates of 2022 and 2023.",
        ],
        "source": EUROSTAT_ACTIVITY_SOURCE,
        "tabs": [
            tab("GDP growth", chart("bar", "Real GDP growth on the previous quarter", quarters, {"Euro Area": "Euro area", "Germany": "Germany"}, "percent", 4)),
            tab("Terms of trade", chart("line", "Terms of trade", terms, {"Euro Area": "Euro area", "Germany": "Germany", "Italy": "Italy"}, "number", 1, directLabels=False)),
            tab("Unemployment", chart("line", "Unemployment rate", unemployment.loc["2019-01":"2023-12"], {"Euro Area": "Euro area", "Germany": "Germany"}, "percent", 4)),
        ],
    }

    # 6. then and now: the end of the transit through Ukraine on 1 January 2025
    later = pd.DataFrame({"ttf": ttf.loc["2024-01-02":"2025-12-31"]})
    out["gas-transit"] = {
        "type": "tabs",
        "title": "European gas price around the end of the transit through Ukraine",
        "subtitle": "Front-month TTF futures, daily settlement, euros per megawatt-hour, 2 January 2024 to 31 December 2025; and euro area energy inflation, change on the same month a year earlier, January 2024 to December 2025",
        "note": [
            "The contract under which Russian gas crossed Ukraine by pipeline ended on 1 January 2025.",
        ],
        "source": f"{TTF_SOURCE}; {EUROSTAT_SOURCE}",
        "tabs": [
            tab("TTF price", chart("line", "TTF front-month price", later, {"ttf": "TTF"}, "number", 2, area=True)),
            tab("Energy inflation", chart("line", "Euro area energy inflation", pd.DataFrame({"energy": inflation["energy"]["Euro Area"]}).loc["2024-01":"2025-12"], {"energy": "Energy"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    at = lambda s, d: round(float(s.loc[:d].iloc[-1]), 3)
    year = lambda s, y: s.loc[f"{y}-01-01":f"{y}-12-31"]
    us, japan = gas["Natural gas US"], gas["Liquefied natural gas Japan"]
    r = ratio["ratio"]
    moves = ttf.pct_change()
    facts = {
        "ttf first, last": (ttf.index[0], ttf.index[-1]),
        "ttf year averages": {y: (round(year(ttf, y).mean(), 2), round(year(ttf, y).min(), 2), year(ttf, y).idxmin(), round(year(ttf, y).max(), 2), year(ttf, y).idxmax()) for y in range(2018, 2026)},
        "ttf": {d: at(ttf, d) for d in ("2021-01-04", "2021-03-31", "2021-06-30", "2021-09-30", "2021-10-05", "2021-12-21", "2021-12-31", "2022-02-23", "2022-02-24", "2022-03-07", "2022-06-13", "2022-06-16", "2022-07-26", "2022-07-27", "2022-08-26", "2022-08-31", "2022-09-02", "2022-09-05", "2022-09-26", "2022-09-27", "2022-10-31", "2022-12-30", "2023-03-31", "2023-06-01", "2023-12-29")},
        "ttf peak over 2019 average": ttf.max() / year(ttf, 2019).mean(),
        "ttf peak over 4 Jan 2021": ttf.max() / at(ttf, "2021-01-04"),
        "ttf 21 Dec 2021 over 4 Jan 2021": at(ttf, "2021-12-21") / at(ttf, "2021-01-04"),
        "ttf 23 Feb 2022 over 2019 average": at(ttf, "2022-02-23") / year(ttf, 2019).mean(),
        "ttf 13 Jun to 26 Aug 2022": at(ttf, "2022-08-26") / at(ttf, "2022-06-13"),
        "ttf 24 Feb 2022 move": moves.loc["2022-02-24"],
        "ttf largest daily moves 2021-2023": moves.loc["2021-01-01":"2023-12-31"].abs().nlargest(6).round(4).to_dict(),
        "ttf signed largest": {d: round(moves[d], 4) for d in moves.loc["2021-01-01":"2023-12-31"].abs().nlargest(6).index},
        "ttf days above 100, 200, 300": {y: (int((year(ttf, y) > 100).sum()), int((year(ttf, y) > 200).sum()), int((year(ttf, y) > 300).sum()), len(year(ttf, y))) for y in (2021, 2022, 2023)},
        "ttf first close above 100": ttf[ttf > 100].index[0],
        "ttf last close above 100": ttf[ttf > 100].index[-1],
        "ttf from peak to": {d: round(at(ttf, d) / ttf.max() - 1, 4) for d in ("2022-10-31", "2022-12-30", "2023-03-31", "2023-06-01", "2023-12-29")},
        "ttf 2023 low": (year(ttf, 2023).idxmin(), year(ttf, 2023).min()),
        "ttf average daily abs move by year": {y: round(year(moves, y).abs().mean() * 100, 2) for y in range(2018, 2026)},
        "regions": {m: gas.loc[m].round(2).to_dict() for m in ("2019-06", "2020-05", "2021-01", "2021-06", "2021-09", "2021-12", "2022-02", "2022-03", "2022-08", "2022-09", "2022-12", "2023-03", "2023-06", "2023-12", "2024-12")},
        "region year averages": {y: gas.loc[f"{y}-01":f"{y}-12"].mean().round(2).to_dict() for y in range(2015, 2026)},
        "europe aug 2022 over 2019 avg, over jan 2021, over 2015-2019 avg": (europe["2022-08"] / europe.loc["2019-01":"2019-12"].mean(), europe["2022-08"] / europe["2021-01"], europe["2022-08"] / europe.loc["2015-01":"2019-12"].mean()),
        "us aug 2022 over 2019 avg": us["2022-08"] / us.loc["2019-01":"2019-12"].mean(),
        "us max 2019-2024": (us.loc["2019-01":"2024-12"].idxmax(), us.loc["2019-01":"2024-12"].max()),
        "japan max 2019-2024": (japan.loc["2019-01":"2024-12"].idxmax(), japan.loc["2019-01":"2024-12"].max()),
        "ratio": {m: round(r[m], 2) for m in ("2019-06", "2020-05", "2021-01", "2021-12", "2022-03", "2022-08", "2022-12", "2023-12", "2024-12")},
        "ratio averages 2010-2019, 2015-2019, 2019, 2022, 2023, 2024": [round(r.loc[a:b].mean(), 2) for a, b in (("2010-01", "2019-12"), ("2015-01", "2019-12"), ("2019-01", "2019-12"), ("2022-01", "2022-12"), ("2023-01", "2023-12"), ("2024-01", "2024-12"))],
        "ratio max": (r.loc["1960-01":"2024-12"].idxmax(), r.loc["1960-01":"2024-12"].max()),
        "ratio max before 2021": (r.loc["1960-01":"2020-12"].idxmax(), r.loc["1960-01":"2020-12"].max()),
        "europe minus japan first month above (2019+)": (gas["Natural gas Europe"] > japan).loc["2019-01":].loc[lambda s: s].index[:3].tolist(),
        "europe above japan months 2021-2023": (gas["Natural gas Europe"] > japan).loc["2021-01":"2023-12"].loc[lambda s: s].index.tolist(),
        "europe above japan before 2021": int((gas["Natural gas Europe"] > japan).loc["1977-01":"2020-12"].sum()),
        "significance": significance.to_dict(),
        "real aug 2022, mar 2022, dec 2021": (real["2022-08"], real["2022-03"], real["2021-12"]),
        "real max to 2021-08": (real.loc[:"2021-08"].idxmax(), real.loc[:"2021-08"].max()),
        "real max before 2021": (real.loc[:"2020-12"].idxmax(), real.loc[:"2020-12"].max(), europe[real.loc[:"2020-12"].idxmax()]),
        "real averages 1960-2020, 2000-2020, 2010-2019": (real.loc[:"2020-12"].mean(), real.loc["2000-01":"2020-12"].mean(), real.loc["2010-01":"2019-12"].mean()),
        "real aug 2022 over max before 2021": real["2022-08"] / real.loc[:"2020-12"].max(),
        "real months above earlier record (2021-2024)": real.loc["2021-01":"2024-12"][real.loc["2021-01":"2024-12"] > real.loc[:"2020-12"].max()].index.tolist(),
        "real dec 2023, dec 2024": (real["2023-12"], real["2024-12"]),
        "real 2024 average percentile in 1960-2020": float((before.loc[:"2020-12"] < real.loc["2024-01":"2024-12"].mean()).mean()),
        "boe": {m: barrels.loc[m].round(1).to_dict() for m in ("2019-06", "2021-01", "2021-12", "2022-03", "2022-08", "2023-06", "2024-12")},
        "boe ratio": {m: round(barrels.loc[m, "gas"] / barrels.loc[m, "brent"], 2) for m in ("2019-06", "2021-01", "2021-12", "2022-03", "2022-08", "2023-06", "2024-12")},
        "boe ratio avg 2000-2020, 2010-2019": ((barrels["gas"] / barrels["brent"]).loc["2000-01":"2020-12"].mean(), (barrels["gas"] / barrels["brent"]).loc["2010-01":"2019-12"].mean()),
        "boe first month gas above brent": (barrels["gas"] > barrels["brent"]).loc[lambda s: s].index[:3].tolist(),
        "boe months gas above brent": (int((barrels["gas"] > barrels["brent"]).loc["2000-01":"2020-12"].sum()), (barrels["gas"] > barrels["brent"]).loc["2021-01":"2024-12"].loc[lambda s: s].index.tolist()),
        "brent max 2022": (commodities["Crude oil Brent"].loc["2022-01":"2022-12"].idxmax(), commodities["Crude oil Brent"].loc["2022-01":"2022-12"].max()),
        "euro inflation": {m: euro.loc[m].round(4).to_dict() for m in ("2020-12", "2021-06", "2021-12", "2022-02", "2022-03", "2022-08", "2022-10", "2022-12", "2023-03", "2023-10", "2023-12", "2024-12")},
        "euro inflation max": {c: (euro[c].idxmax(), euro[c].max()) for c in euro.columns},
        "euro inflation max before 2021 (from 1997)": {m: (inflation[m]["Euro Area"].loc[:"2020-12"].idxmax(), inflation[m]["Euro Area"].loc[:"2020-12"].max(), inflation[m]["Euro Area"].dropna().index[0]) for m in inflation},
        "euro energy min 2023": (euro["energy"].loc["2023-01":"2023-12"].idxmin(), euro["energy"].loc["2023-01":"2023-12"].min()),
        "euro energy first negative": euro["energy"].loc["2022-01":][euro["energy"].loc["2022-01":] < 0].index[0],
        "euro all first below 3%": euro["all"].loc["2022-10":][euro["all"].loc["2022-10":] < 0.03].index[0],
        "euro core months above 5%": euro["core"][euro["core"] >= 0.05].index.tolist(),
        "euro headline minus core": {m: round(euro.loc[m, "all"] - euro.loc[m, "core"], 4) for m in ("2022-03", "2022-10", "2023-03", "2023-10")},
        "energy max by country": {c: (energy[c].idxmax(), round(energy[c].max(), 4)) for c in energy.columns},
        "energy min by country": {c: (energy[c].idxmin(), round(energy[c].min(), 4)) for c in energy.columns},
        "all max by country": {c: (inflation["all"][c].loc["2021-01":"2024-12"].idxmax(), round(inflation["all"][c].loc["2021-01":"2024-12"].max(), 4)) for c in countries},
        "energy 2022 average by country": energy.loc["2022-01":"2022-12"].mean().round(4).to_dict(),
        "growth": quarters.round(4).T.to_dict(),
        "growth euro 2022, 2023 sum": (quarters.loc["2022Q1":"2022Q4", "Euro Area"].add(1).prod() - 1, quarters.loc["2023Q1":"2023Q4", "Euro Area"].add(1).prod() - 1),
        "growth germany 2022Q4-2023Q4 cumulative": quarters.loc["2022Q4":"2023Q4", "Germany"].add(1).prod() - 1,
        "growth euro 2022Q4-2023Q4 cumulative": quarters.loc["2022Q4":"2023Q4", "Euro Area"].add(1).prod() - 1,
        "growth us 2022Q4-2023Q4 cumulative": quarters.loc["2022Q4":"2023Q4", "United States"].add(1).prod() - 1,
        "terms": {m: terms.loc[m].round(1).to_dict() for m in ("2019-12", "2020-12", "2021-06", "2021-12", "2022-03", "2022-08", "2022-12", "2023-06", "2023-12")},
        "terms min": {c: (terms[c].idxmin(), round(terms[c].min(), 1)) for c in terms.columns},
        "unemployment": {m: unemployment.loc[m].round(4).to_dict() for m in ("2021-01", "2021-12", "2022-08", "2022-12", "2023-03", "2023-06", "2023-12")},
        "unemployment euro min to 2023": (unemployment["Euro Area"].loc[:"2023-12"].idxmin(), unemployment["Euro Area"].loc[:"2023-12"].min(), unemployment["Euro Area"].dropna().index[0]),
        "later ttf": {d: at(ttf, d) for d in ("2024-01-02", "2024-02-23", "2024-06-28", "2024-09-30", "2024-12-30", "2024-12-31", "2025-01-02", "2025-01-31", "2025-02-10", "2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31")},
        "later ttf max, min 2025": (year(ttf, 2025).idxmax(), year(ttf, 2025).max(), year(ttf, 2025).idxmin(), year(ttf, 2025).min()),
        "later 31 Dec 2024 to 10 Feb 2025": at(ttf, "2025-02-10") / at(ttf, "2024-12-31") - 1,
        "later 10 Feb 2025 to 31 Dec 2025": at(ttf, "2025-12-31") / at(ttf, "2025-02-10") - 1,
        "later 31 Dec 2024 to 31 Dec 2025": at(ttf, "2025-12-31") / at(ttf, "2024-12-31") - 1,
        "later feb 2024 low to 10 feb 2025": at(ttf, "2025-02-10") / at(ttf, "2024-02-23") - 1,
        "later peak over 2019 average, over 2022 peak": (at(ttf, "2025-02-10") / year(ttf, 2019).mean(), at(ttf, "2025-02-10") / ttf.max()),
        "later energy inflation": inflation["energy"]["Euro Area"].loc["2024-01":"2025-12"].round(4).to_dict(),
        "later all inflation": inflation["all"]["Euro Area"].loc["2024-10":"2025-12"].round(4).to_dict(),
        "later regions 2025": gas.loc["2024-10":"2025-12"].round(2).T.to_dict(),
        "later ratio 2025": r.loc["2024-10":"2025-12"].round(2).to_dict(),
        "points": (len(spike), len(long), len(regions), len(real_frame), len(barrels), len(euro), len(quarters), len(terms), len(later)),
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

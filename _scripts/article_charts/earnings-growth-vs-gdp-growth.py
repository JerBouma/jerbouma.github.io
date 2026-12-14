"""The charts of /articles/earnings-growth-vs-gdp-growth.

Writes assets/data/article-charts/earnings-growth-vs-gdp-growth.json and nothing else. All data comes
from the Finance Toolkit.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/earnings-growth-vs-gdp-growth.py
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

SLUG = "earnings-growth-vs-gdp-growth"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SHILLER = "Robert Shiller, US stock market data"
GMD = "Global Macro Database"
BEA = "US Bureau of Economic Analysis"
END = "data to 31 December 2025"


def values(series, digits=4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": [{"name": c, "data": values(frame[c], digits)} for c in frame], **extra}


def by_year(frame):
    frame = frame.astype(float)
    frame.index = [int(str(i)[:4]) for i in frame.index]
    return frame


def growth(series, start, end):
    return (series[end] / series[start]) ** (1 / (end - start)) - 1


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8)
    shiller = economics.get_shiller_stock_market_data().astype(float)
    december = by_year(shiller[shiller.index.month == 12])
    us = "United States"
    nominal = by_year(economics.get_gross_domestic_product(us, gmdb_source=True))[us]
    real = by_year(economics.get_gross_domestic_product(us, inflation_adjusted=True))[us]
    people = by_year(economics.get_population_statistics(us))[us]
    profits = by_year(economics.get_corporate_profits(period="yearly"))["Profits After Tax"]
    prices = nominal / real
    yearly = pd.DataFrame({"Earnings per share": december["Earnings"] / prices, "GDP": real, "GDP per person": real / people})
    data = yearly.rolling(10).mean().dropna()
    facts["single years 1871-2025"] = {c: growth(yearly[c], 1871, 2025) for c in yearly}
    facts["single years nominal"] = {"eps": growth(december["Earnings"], 1871, 2025), "gdp": growth(nominal, 1871, 2025)}
    facts["eps 1871, 2025"] = [december["Earnings"][1871], december["Earnings"][2025]]
    wealth = december["Real Total Return Price"]
    facts["real total return 1871-2025"] = growth(wealth, 1871, 2025)
    facts["real total return 1880-2002, 2002-2025"] = [growth(wealth, 1880, 2002), growth(wealth, 2002, 2025)]

    # 1. the three series, each year the average of the past ten
    index = data / data.loc[1880] * 100
    facts["index 2025"] = index.loc[[2002, 2025]].to_dict("index")
    share = index["Earnings per share"] / index["GDP"]
    facts["eps against gdp"] = {"low": [int(share.idxmin()), share.min()], "2002": share[2002], "2025": share[2025]}
    out["egd-levels"] = {
        "type": "tabs", "title": "Earnings per share, GDP and GDP per person in the United States", "subtitle": "After inflation, average of the past ten years, 1871 to 1880 = 100", "source": f"{SHILLER}; {GMD}, {END}",
        "note": ["Earnings per share are those of the S&P Composite, the forerunner of the S&P 500 in the early years, over the twelve months to December. Each point is the average of ten years, because earnings almost disappear in some single years, such as 2008.",
                 "All series are corrected with the price index of GDP, so the difference in growth between them doesn't depend on how inflation is measured. The first tab has a log scale, on which the same slope means the same growth rate.",
                 "The second tab divides earnings per share by GDP and by GDP per person. A falling line means that earnings per share grew more slowly."],
        "tabs": [chart("line", "Levels", "Earnings per share, GDP and GDP per person, 1871 to 1880 = 100", index, "number", 1, log=True),
                 chart("line", "Relative", "Earnings per share relative to GDP and to GDP per person, 1871 to 1880 = 100", pd.DataFrame({"Against GDP": share * 100, "Against GDP per person": index["Earnings per share"] / index["GDP per person"] * 100}), "number", 1)],
    }

    # 2. growth up to the years known when the paper came out, and after it
    spans = {"1880 to 2002": (1880, 2002), "2002 to 2025": (2002, 2025), "1880 to 2025": (1880, 2025)}
    table = pd.DataFrame({name: {c: growth(data[c], *span) for c in data} for name, span in spans.items()}).T
    facts["growth"] = table.to_dict("index")
    # and every period of thirty, twenty and forty years
    tabs = [chart("bar", "Two periods", "Growth per year up to 2002 and after it", table)]
    for years in (30, 20, 40):
        rolling = ((data / data.shift(years)) ** (1 / years) - 1).dropna()[["Earnings per share", "GDP"]]
        ahead = rolling["Earnings per share"] > rolling["GDP"]
        facts[f"{years} years"] = {"count": len(rolling), "ahead": [int(i) for i in rolling.index[ahead]], "last": rolling.loc[2025].to_dict(), "average": rolling.mean().to_dict(), "at": rolling.loc[[1950, 1980, 2002, 2013, 2014]].to_dict("index")}
        tabs.append(chart("line", f"{years} years", f"Growth per year over the past {years} years", rolling))
    out["egd-growth"] = {
        "type": "tabs", "title": "Growth of earnings per share and GDP", "subtitle": "United States, per year after inflation, between ten-year averages", "source": f"{SHILLER}; {GMD}, {END}",
        "note": ["Growth runs from the average of the ten years up to the first year to the average of the ten years up to the last one. 1880 to 2002 therefore compares 1871 to 1880 with 1993 to 2002, and 2002 to 2025 compares 1993 to 2002 with 2016 to 2025. The split is at the last full year before the paper by Bernstein and Arnott came out, in September 2003.",
                 f"The other tabs show the growth over the past 30, 20 and 40 years, by the last year of the period. Earnings per share were ahead of GDP in {len(facts['30 years']['ahead'])} of the {facts['30 years']['count']} periods of thirty years, {len(facts['20 years']['ahead'])} of the {facts['20 years']['count']} of twenty years and {len(facts['40 years']['ahead'])} of the {facts['40 years']['count']} of forty years.",
                 "These periods overlap. There are fewer than five separate ones of thirty years, so this is a description of history and can't prove that the link has changed for good."],
        "tabs": tabs,
    }

    # 3. GDP growth + change in the profit share + earnings per share against all profits = growth of earnings per share
    total = pd.DataFrame({"eps": december["Earnings"], "gdp": nominal, "profits": profits}).loc[1947:]
    decade = total.rolling(10).mean().dropna()
    parts = {}
    for name, (a, b) in {"1956 to 2002": (1956, 2002), "2002 to 2025": (2002, 2025)}.items():
        g = np.log(decade.loc[b] / decade.loc[a]) / (b - a)
        inflation = np.log(prices.rolling(10).mean()[b] / prices.rolling(10).mean()[a]) / (b - a)
        parts[name] = {"GDP": g["gdp"] - inflation, "Profit share": g["profits"] - g["gdp"], "Per share": g["eps"] - g["profits"], "Earnings per share": g["eps"] - inflation}
    parts = pd.DataFrame(parts)
    facts["parts"] = parts.to_dict()
    part_share = economics.get_corporate_profits(share_of_income=True)["Profits After Tax"].astype(float)
    part_share.index = part_share.index.astype(str)
    facts["profit share"] = {"1951Q4-2001Q4": part_share.loc["1951Q4":"2001Q4"].mean(), "1993-2002": (decade["profits"] / decade["gdp"])[2002] * 1000, "2016-2025": (decade["profits"] / decade["gdp"])[2025] * 1000, "1947-1956": (decade["profits"] / decade["gdp"])[1956] * 1000, "2025Q4": part_share["2025Q4"]}
    other = by_year(economics.get_corporate_profits(period="yearly"))["Corporate Profits"].rolling(10).mean()
    facts["with profits before tax"] = {f"{a}-{b}": [np.log(other[b] / other[a]) / (b - a) - np.log(decade["gdp"][b] / decade["gdp"][a]) / (b - a), np.log(decade["eps"][b] / decade["eps"][a]) / (b - a) - np.log(other[b] / other[a]) / (b - a)] for a, b in ((1956, 2002), (2002, 2025))}
    facts["split 1990"] = {f"{a}-{b}": [np.log(decade[x][b] / decade[x][a]) / (b - a) - np.log(decade[y][b] / decade[y][a]) / (b - a) for x, y in (("profits", "gdp"), ("eps", "profits"))] for a, b in ((1956, 1990), (1990, 2025), (1956, 1985), (1985, 2025))}
    relative = decade["eps"] / decade["profits"]
    out["egd-parts"] = {
        "type": "tabs", "title": "Where the growth of earnings per share came from", "source": f"{SHILLER}; {GMD}; {BEA}, {END}",
        "note": ["The first three groups of bars add up to the last one. 'Profit share' is the growth of all profits minus that of GDP, and 'Per share' is the growth of earnings per share minus that of all profits. Growth rates are logarithmic so that they add up exactly, which makes them slightly lower than the compound rates in the other charts. Profits after tax start in 1947, so the first ten-year average is that of 1947 to 1956.",
                 "Profits are those of all US corporations after tax, from the national accounts, with the adjustments for inventories and depreciation.",
                 f"The per-share part holds more than new shares. It also moves when the largest companies do better or worse than the other ones, and when reported earnings differ from the national accounts, for example through write-downs. With profits before tax, the middle parts are {facts['with profits before tax']['1956-2002'][0] * 100:.1f} and {facts['with profits before tax']['1956-2002'][1] * 100:.1f} points up to 2002 and {facts['with profits before tax']['2002-2025'][0] * 100:.1f} and {facts['with profits before tax']['2002-2025'][1] * 100:.1f} points after it."],
        "tabs": [chart("bar", "The parts", "Contribution to the growth of earnings per share", parts, subtitle="United States, per year after inflation, between ten-year averages"),
                 chart("line", "Against profits", "Earnings per share relative to profits after tax, 1947 to 1956 = 100", (relative / relative[1956] * 100).to_frame("Earnings per share against profits"), "number", 1, subtitle="United States, average of the past ten years, 1947 to 1956 = 100")],
    }

    # 4. British share prices and GDP, from the Bank of England
    britain = Economics(start_date="1860-01-01", end_date="2016-12-31", rounding=8)
    names = ["Share prices", "Nominal UK GDP at market prices", "GDP deflator at market prices", "Population (GB+NI)"]
    uk = by_year(britain.get_millennium_of_macroeconomic_data(series=names))[names]
    uk = pd.DataFrame({"Share prices": uk[names[0]] / uk[names[2]], "GDP": uk[names[1]] / uk[names[2]], "GDP per person": uk[names[1]] / uk[names[2]] / uk[names[3]]}).rolling(10).mean().dropna().loc[1880:]
    uk_table = pd.DataFrame({name: {c: growth(uk[c], *span) for c in uk} for name, span in {"1880 to 2002": (1880, 2002), "2002 to 2016": (2002, 2016), "1880 to 2016": (1880, 2016)}.items()}).T
    facts["uk"] = uk_table.to_dict("index")
    out["egd-uk"] = {
        "type": "tabs", "title": "Share prices, GDP and GDP per person in the United Kingdom", "source": "Bank of England, A millennium of macroeconomic data (v3.1), data to 31 December 2016",
        "note": ["The dataset has no earnings per share, so this chart uses share prices, without dividends. Prices also move when investors pay more or less for the same earnings.",
                 "The dataset ends in 2016. All series are corrected with the price index of GDP. The chart starts in 1880 to match the United States. Between 1800 and 1880 British share prices grew faster than GDP, by 3.4% against 2.0% a year."],
        "tabs": [chart("line", "Levels", "Share prices, GDP and GDP per person, 1871 to 1880 = 100", uk / uk.loc[1880] * 100, "number", 1, log=True, subtitle="After inflation, average of the past ten years, 1871 to 1880 = 100, up to 2016"),
                 chart("bar", "Growth", "Growth per year, between ten-year averages", uk_table, subtitle="Per year after inflation, between ten-year averages")],
    }

    # 5. the choice of the first year
    starts = pd.DataFrame({start: {"Single years": growth(yearly["Earnings per share"], start, 2025), "Ten-year averages": growth(data["Earnings per share"], start, 2025), "GDP": growth(yearly["GDP"], start, 2025)} for start in range(1990, 2011)}).T
    facts["starts"] = starts.to_dict("index")
    steady = data["Earnings per share"][2025] * (decade["profits"] / decade["gdp"])[2002] / (decade["profits"] / decade["gdp"])[2025]
    facts["eps growth 2002-2025 with the old profit share"] = (steady / data["Earnings per share"][2002]) ** (1 / 23) - 1
    out["egd-starts"] = {
        "type": "line", "title": "Growth of earnings per share up to 2025 by first year", "subtitle": "United States, per year after inflation, by the first year of the period", "source": f"{SHILLER}; {GMD}, {END}",
        "note": ["'Single years' compares the earnings of the first year with those of 2025. 'Ten-year averages' compares the average of the ten years up to the first year with that of 2016 to 2025. GDP is measured between single years."],
        **{k: v for k, v in chart("line", "", "", starts).items() if k in ("x", "format", "series")},
    }
    return out, facts


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value if isinstance(value, (str, int)) else round(float(value), 4)


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for key, value in numbers.items():
        print(key, json.dumps(plain(value)))

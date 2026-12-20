"""The charts of /articles/recession-of-1937.

Writes assets/data/article-charts/recession-of-1937.json and nothing else.
The index closes need a FinancialModelingPrep key in the environment; every other series
comes through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/recession-of-1937.py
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

SLUG = "recession-of-1937"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

G17_SOURCE = "Federal Reserve, Industrial Production and Capacity Utilization (G.17)"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
INDEX_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via FinancialModelingPrep"
SHILLER_SOURCE = "Robert Shiller, US stock market data"
# closes that jump 6% to 10% and are back the next day: errors in the series
ERRORS = ["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"]


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def labelled(frame):
    """A frame or series with its dates as text, as floats."""
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def data() -> dict:
    """Everything the charts and the text use."""
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1927-12-30", end_date="1950-12-31", benchmark_ticker=None, progress_bar=False)
    sp500 = toolkit.get_historical_data()["Close"].astype(float)
    if isinstance(sp500, pd.DataFrame):
        sp500 = sp500.iloc[:, 0]
    sp500 = sp500.dropna()
    sp500.index = sp500.index.astype(str)
    sp500 = sp500.drop(ERRORS)

    economics = Economics(start_date="1900-01-01", end_date="2024-12-31")
    # industrial production up to December 2025, for where it stands
    production = labelled(Economics(start_date="1900-01-01", end_date="2025-12-31").get_industrial_production_index())["United States"]
    production.index = production.index.str[:7]
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    shiller = shiller[["Price", "Dividend", "Earnings", "Consumer Price Index"]].astype(float)

    us = ["United States"]
    real_gdp = labelled(economics.get_gross_domestic_product(countries=us, inflation_adjusted=True))["United States"]
    per_person = labelled(economics.get_real_gross_domestic_product_per_capita(countries=us))["United States"]
    unemployment = labelled(economics.get_unemployment_rate(countries=us, period="yearly", gmdb_source=True))["United States"]
    money = labelled(economics.get_money_supply(countries=us))
    money.columns = [column[0] for column in money.columns]
    budget = pd.DataFrame({
        "spending": labelled(economics.get_government_expenditure_to_gdp_ratio(countries=us, level="central"))["United States"],
        "revenue": labelled(economics.get_government_revenue_to_gdp_ratio(countries=us, level="central"))["United States"],
        "balance": labelled(economics.get_government_deficit_to_gdp_ratio(countries=us, level="central"))["United States"],
    })

    euro = Economics(start_date="2009-01-01", end_date="2014-12-31")
    area = ["Euro Area"]
    euro_rate = labelled(euro.get_central_bank_policy_rate(countries=area))["Euro Area"].dropna()
    euro_jobs = labelled(euro.get_unemployment_rate(countries=area, period="monthly"))["Euro Area"].dropna()
    euro_prices = labelled(euro.get_inflation_rate(countries=area, period="monthly"))["Euro Area"].dropna()
    euro_growth = labelled(euro.get_gross_domestic_product_growth(countries=area))["Euro Area"].dropna()
    return {
        "sp500": sp500, "production": production, "shiller": shiller, "real_gdp": real_gdp, "per_person": per_person,
        "unemployment": unemployment, "money": money, "budget": budget, "euro_rate": euro_rate, "euro_jobs": euro_jobs,
        "euro_prices": euro_prices, "euro_growth": euro_growth,
    }


def charts(d: dict) -> dict:
    out = {}

    # 1. output: monthly industrial production and yearly real GDP
    indexed = d["production"] / d["production"].loc["1937-05"] * 100
    production = indexed.loc["1933-01":"1941-12"].to_frame("production")
    long_run = indexed.loc["1933-01":"2025-12"].to_frame("production")
    gdp = pd.DataFrame({"total": d["real_gdp"], "per person": d["per_person"]}).loc["1929":"1941"]
    gdp = gdp / gdp.loc["1929"] * 100
    out["r37-output"] = {
        "type": "tabs",
        "title": "Output of the United States",
        "subtitle": "Industrial production, monthly, January 1933 to December 1941 and January 1933 to December 2025, with May 1937 at 100, and real GDP and real GDP per person, yearly, 1929 to 1941, with 1929 at 100",
        "note": [
            "Industrial production is the Federal Reserve's index of the output of manufacturing, mining and utilities, seasonally adjusted. It leaves out farming, construction and services, which is why it swings far more than GDP.",
            "The National Bureau of Economic Research dates the recession from a peak in May 1937 to a low in June 1938. The index was lowest in May 1938.",
            "Real GDP is a yearly estimate made afterwards, since national accounts did not exist in 1937. A yearly figure spreads a fall that ran from the middle of one year to the middle of the next over both years.",
            "The tab 1933 to 2025 has a logarithmic scale, so equal distances are equal percentage changes.",
        ],
        "source": f"{G17_SOURCE}; {GMDB_SOURCE}",
        "tabs": [
            tab("Industrial production", chart("line", "Industrial production, May 1937 = 100", production, {"production": "Industrial production"}, "number", 1)),
            tab("Real GDP", chart("line", "Real GDP and real GDP per person, 1929 = 100", gdp, {"total": "Real GDP", "per person": "Real GDP per person"}, "number", 1)),
            tab("1933 to 2025", chart("line", "Industrial production, May 1937 = 100, logarithmic scale", long_run, {"production": "Industrial production"}, "number", 1, log=True)),
        ],
    }

    # 2. shares: daily S&P 500, and monthly earnings and dividends per share
    index = d["sp500"].loc["1935-01-02":"1940-12-31"].to_frame("close")
    profits = d["shiller"].loc["1935-01":"1940-12", ["Earnings", "Dividend"]]
    out["r37-shares"] = {
        "type": "tabs",
        "title": "US share prices and company earnings",
        "subtitle": "S&P 500, daily closes, 2 January 1935 to 31 December 1940, and the earnings and dividends per share of the S&P Composite over the previous twelve months, monthly, January 1935 to December 1940",
        "note": [
            "The index is the series S&P Dow Jones Indices publishes as the history of the S&P 500. In the 1930s it held 90 shares. Its closing record of that decade was 18.67 on 10 March 1937 and its low after it 8.50 on 31 March 1938.",
            "Four closes that jump 6% to 10% and are back the next day are left out as errors in the series: 16 April, 16 May and 16 August 1935 and 10 October 1938.",
            "Earnings and dividends are those of the twelve months to each month, in dollars per share of the index, as Robert Shiller interpolates them from quarterly and yearly figures.",
        ],
        "source": f"{INDEX_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("S&P 500", chart("line", "S&P 500, daily close", index, {"close": "S&P 500"}, "ratio", 2)),
            tab("Earnings and dividends", chart("line", "Earnings and dividends per share, previous twelve months", profits, {"Earnings": "Earnings per share", "Dividend": "Dividends per share"}, "ratio", 3)),
        ],
    }

    # 3. jobs: the yearly unemployment rate
    jobs = d["unemployment"].loc["1929":"1942"].to_frame("rate")
    out["r37-jobs"] = chart(
        "line", "Unemployment rate of the United States", jobs, {"rate": "Unemployment rate"}, "percent", 4, area=True,
        subtitle="Unemployed as a share of the labour force, yearly average, 1929 to 1942",
        note=[
            "There was no monthly labour force survey before 1940. The rates for these years are estimates made afterwards from censuses and employment records, so they are less exact than later figures.",
            "People on the emergency work programmes of the government are counted as unemployed in this series. Counting them as employed gives lower rates for 1934 to 1941, with the same rise in 1938.",
        ],
        source=GMDB_SOURCE)

    # 4. policy: money growth, consumer prices and the federal budget
    growth = d["money"]["M2"].pct_change().loc["1930":"1941"].to_frame("M2")
    inflation = d["shiller"]["Consumer Price Index"].pct_change(12).loc["1934-01":"1940-12"].to_frame("inflation")
    budget = d["budget"].loc["1933":"1941"]
    out["r37-policy"] = {
        "type": "tabs",
        "title": "Money, prices and the federal budget of the United States",
        "subtitle": "Growth of the money supply M2, yearly, 1930 to 1941; consumer prices against twelve months earlier, monthly, January 1934 to December 1940; spending, revenue and balance of the federal government as a share of GDP, yearly, 1933 to 1941",
        "note": [
            "M2 is currency plus the deposits of the public at banks. The yearly figure for the 1930s is a reconstruction, and it grew 4.8% in 1937 and fell 0.1% in 1938 after 11.9% in 1936.",
            "Consumer prices are the monthly index of the Bureau of Labor Statistics in Shiller's data. The index of these years is published to one decimal, so a change over twelve months moves in steps of about 0.7 percentage points.",
            "The budget is that of the federal government alone, without the states and local governments, by fiscal year to June. A negative balance is a deficit.",
        ],
        "source": f"{GMDB_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("Money supply", chart("bar", "Money supply (M2), change on the year before", growth, {"M2": "M2 growth"}, "percent", 4)),
            tab("Consumer prices", chart("line", "Consumer prices, change on twelve months earlier", inflation, {"inflation": "Consumer prices"}, "percent", 4)),
            tab("Federal budget", chart("line", "Federal spending, revenue and balance, share of GDP", budget, {"spending": "Spending", "revenue": "Revenue", "balance": "Balance"}, "percent", 4)),
        ],
    }

    # 5. the euro area around the rate rises of 2011
    rate = d["euro_rate"].loc["2010-01-01":"2014-12-31"]
    rate = rate[rate.index.str[8:10].isin(["01", "15"]) | (rate.diff() != 0)].to_frame("rate")
    jobs_euro = d["euro_jobs"].loc["2010-01":"2014-12"].to_frame("rate")
    prices_euro = d["euro_prices"].loc["2010-01":"2014-12"].to_frame("inflation")
    level = (1 + d["euro_growth"]).cumprod()
    level = (level / level.loc["2011Q3"] * 100).loc["2010Q1":"2014Q4"].to_frame("gdp")
    out["r37-then-now"] = {
        "type": "tabs",
        "title": "The euro area around the rate rises of 2011",
        "subtitle": "Policy rate of the European Central Bank, 1 January 2010 to 31 December 2014; unemployment rate and consumer prices against twelve months earlier, monthly, January 2010 to December 2014; real GDP, quarterly, 2010 to 2014, with the third quarter of 2011 at 100",
        "note": [
            "The policy rate is the rate on the main refinancing operations, on the first and fifteenth day of each month and on each day it changed. It went to 1.25% on 13 April 2011 and to 1.50% on 13 July 2011, and was back at 1.00% on 14 December 2011.",
            "Real GDP is built from the quarterly growth rates, seasonally adjusted. It fell in each of the six quarters from the fourth quarter of 2011 to the first quarter of 2013.",
            "Consumer prices are the harmonised index of Eurostat for the euro area in its composition of each date, and the unemployment rate is seasonally adjusted.",
        ],
        "source": "Bank for International Settlements, central bank policy rates; Eurostat",
        "tabs": [
            tab("Policy rate", chart("line", "Policy rate of the European Central Bank", rate, {"rate": "Policy rate"}, "percent", 4, step="end")),
            tab("Unemployment", chart("line", "Unemployment rate of the euro area", jobs_euro, {"rate": "Unemployment rate"}, "percent", 4)),
            tab("Real GDP", chart("line", "Real GDP of the euro area, third quarter of 2011 = 100", level, {"gdp": "Real GDP"}, "number", 2)),
            tab("Consumer prices", chart("line", "Consumer prices of the euro area, change on twelve months earlier", prices_euro, {"inflation": "Consumer prices"}, "percent", 4)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts(data())}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

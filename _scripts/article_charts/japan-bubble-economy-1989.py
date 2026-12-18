"""The charts of /articles/japan-bubble-economy-1989.

Writes assets/data/article-charts/japan-bubble-economy-1989.json and nothing else.
The index closes need a FinancialModelingPrep key in the environment (the Toolkit reads the
SSE Composite from Yahoo Finance); the OECD, BIS and
Global Macro Database series come through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/japan-bubble-economy-1989.py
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

SLUG = "japan-bubble-economy-1989"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

NIKKEI_SOURCE = "Nikkei, daily closes of the Nikkei 225 via FinancialModelingPrep"
SP_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via FinancialModelingPrep"
SHANGHAI_SOURCE = "Shanghai Stock Exchange, daily closes of the SSE Composite via Yahoo Finance"
POLICY_SOURCE = "Bank for International Settlements, central bank policy rates"
GAP_SOURCE = "Bank for International Settlements, credit-to-GDP gaps"
OECD_SOURCE = "OECD, Analytical house price indicators"
GMD_SOURCE = "Global Macro Database, consumer price inflation"
PRICE_INDEX = "The indices are price indices: dividends are not counted."

PEAK = "1989-12-29"
BACK = "2024-02-22"
SHANGHAI_PEAK = "2007-10-16"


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


def month_ends(series: pd.Series) -> pd.Series:
    """The last value of each month, labelled by the month."""
    return series.groupby(series.index.str[:7]).last()


def monthly_path(closes: pd.Series, start: str, months: int) -> pd.Series:
    """The last close on or before the same day of each month after start, with start at 100."""
    dates = pd.to_datetime(closes.index)
    path = []
    for month in range(months + 1):
        day = pd.Timestamp(start) + pd.DateOffset(months=month)
        path.append(closes.iloc[dates.searchsorted(day, side="right") - 1])
    return pd.Series(path) / closes.loc[start] * 100


def charts() -> dict:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}

    toolkit = Toolkit(["^N225", "^GSPC", "000001.SS"], api_key=API_KEY, start_date="1984-01-01", end_date="2024-12-31", benchmark_ticker=None, progress_bar=False)
    closes = toolkit.get_historical_data()["Close"].astype(float)
    closes.index = closes.index.astype(str)
    nikkei = closes["^N225"].dropna()
    sp500 = closes["^GSPC"].dropna()
    shanghai = closes["000001.SS"].dropna()

    economics = Economics(start_date="1955-01-01", end_date="2024-12-31")
    policy = economics.get_central_bank_policy_rate(countries="Japan", period="daily")["Japan"].astype(float)
    policy.index = policy.index.astype(str)
    gap = economics.get_credit_to_gdp_gap(countries="Japan")["Japan"].astype(float)
    gap.index = gap.index.astype(str)
    inflation = economics.get_inflation_rate(countries="Japan", period="yearly")["Japan"].astype(float)
    inflation.index = inflation.index.astype(str)
    houses = economics.get_house_prices(countries="Japan", quarterly=True)["Japan"].astype(float)
    houses.index = houses.index.astype(str)
    real_houses = economics.get_house_prices(countries="Japan", quarterly=True, inflation_adjusted=True)["Japan"].astype(float)
    real_houses.index = real_houses.index.astype(str)
    to_income = economics.get_house_prices(countries="Japan", quarterly=True, measure="price_to_income")["Japan"].astype(float)
    to_income.index = to_income.index.astype(str)

    peak = nikkei.loc[PEAK]

    # 1. the rise: the index, the discount rate and the credit gap
    rise = nikkei.loc["1985-01-04":PEAK].to_frame("close")
    rate = month_ends(policy.loc["1985-01-01":"1991-12-31"]).to_frame("rate")
    credit = gap.loc["1980Q1":"1999Q4"].to_frame("gap")
    out["jpb-rise"] = {
        "type": "tabs",
        "title": "The Nikkei 225, the discount rate and credit in the 1980s",
        "subtitle": "Daily close of the Nikkei 225, 4 January 1985 to 29 December 1989, the Bank of Japan's official discount rate at the end of each month, 1985 to 1991, and the credit-to-GDP gap in percentage points of GDP, 1980 to 1999",
        "note": [
            "The Nikkei 225 closed at 12,666.95 on Friday 20 September 1985, the last close before the Plaza Accord of 22 September, and at 38,915.87 on 29 December 1989, the last session of the year. " + PRICE_INDEX,
            "The credit-to-GDP gap is how far credit to households and non-financial companies, as a share of GDP, lies above its long-term trend. The Bank for International Settlements estimates the trend with the quarters up to each point only.",
        ],
        "source": f"{NIKKEI_SOURCE}; {POLICY_SOURCE}; {GAP_SOURCE}",
        "tabs": [
            tab("Nikkei 225", chart("line", "Nikkei 225, daily close", rise, {"close": "Nikkei 225"}, "number", 2)),
            tab("Discount rate", chart("line", "Official discount rate of the Bank of Japan, end of month", rate, {"rate": "Official discount rate"}, "percent", 4)),
            tab("Credit gap", chart("line", "Credit-to-GDP gap of Japan", credit, {"gap": "Credit-to-GDP gap"}, "percent", 4, area=True)),
        ],
    }

    # 2. the fall: distance from the record and the change per calendar year
    below = (nikkei.loc[PEAK:"2024-12-30"] / peak - 1).to_frame("below")
    year_ends = nikkei.groupby(nikkei.index.str[:4]).last()
    per_year = year_ends.pct_change().loc["1985":"2024"].to_frame("change")
    out["jpb-fall"] = {
        "type": "tabs",
        "title": "The Nikkei 225 against its record of 1989",
        "subtitle": "Daily close of the Nikkei 225 against its close of 29 December 1989, to 30 December 2024, and its change per calendar year, 1985 to 2024",
        "note": [
            "The lowest close after the record was 7,054.98 on 10 March 2009, which is 81.9% below it. The index first closed above the record on 22 February 2024, at 39,098.68.",
            "On days when the Tokyo market was closed the series carries the previous close forward. " + PRICE_INDEX,
        ],
        "source": NIKKEI_SOURCE,
        "tabs": [
            tab("Below the record", chart("line", "Nikkei 225 against its close of 29 December 1989", below, {"below": "Distance from the record"}, "percent", 4, area=True)),
            tab("Per year", chart("bar", "Nikkei 225, change per calendar year", per_year, {"change": "Change in the year"}, "percent", 4)),
        ],
    }

    # 3. the long view: the index, next to the S&P 500, and after consumer prices
    level = month_ends(nikkei.loc["1985-01-01":"2024-12-31"]).to_frame("close")
    # where it stands: the same month-end closes with 2025 added from a separate fetch, so the
    # history up to 2024 stays exactly as above
    recent = Toolkit(["^N225"], api_key=API_KEY, start_date="2024-12-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    recent_closes = recent.get_historical_data()["Close"].dropna().astype(float)
    recent_closes.index = recent_closes.index.astype(str)
    level_2025 = pd.concat([level["close"], month_ends(recent_closes.loc["2025-01-01":"2025-12-31"])]).to_frame("close")
    both = pd.DataFrame({"nikkei": nikkei, "sp500": sp500}).ffill().loc[PEAK:"2024-12-31"]
    both = both / both.loc[PEAK] * 100
    both = pd.concat([both.loc[[PEAK]].rename(index={PEAK: "1989-12"}), month_ends(both.loc["1990-01-01":])])
    consumer_prices = (1 + inflation.loc["1990":"2024"]).cumprod()
    consumer_prices.loc["1989"] = 1.0
    consumer_prices = consumer_prices.sort_index()
    nominal = year_ends.loc["1989":"2024"] / peak * 100
    after_prices = pd.DataFrame({"nominal": nominal, "real": nominal / consumer_prices})
    out["jpb-long"] = {
        "type": "tabs",
        "title": "The Nikkei 225 from 1985 to 2025",
        "subtitle": "Close of the Nikkei 225 at the end of each month, January 1985 to December 2024, the Nikkei 225 and the S&P 500 with 29 December 1989 at 100 on a log scale, the Nikkei 225 at the end of each year before and after consumer prices, 1989 = 100, and the close at the end of each month from January 1985 to December 2025",
        "note": [
            "On 22 February 2024 the Nikkei 225 closed at 39,098.68, which is 0.5% above its 38,915.87 of 29 December 1989. The S&P 500 closed that day at 14.4 times its level of 29 December 1989.",
            "After consumer prices: the close at the end of each year divided by the level of Japanese consumer prices, built from the yearly inflation rates with 1989 at 1. Consumer prices were 24.1% higher in 2024 than in 1989.",
            "The Nikkei 225 closed 2025 at 50,339.48 on 30 December, 29.4% above its record of 29 December 1989.",
            "Each index is in its own currency. " + PRICE_INDEX,
        ],
        "source": f"{NIKKEI_SOURCE}; {SP_SOURCE}; {GMD_SOURCE}",
        "tabs": [
            tab("Nikkei 225", chart("line", "Nikkei 225, close at the end of the month", level, {"close": "Nikkei 225"}, "number", 2)),
            tab("Next to the S&P 500", chart("line", "Nikkei 225 and S&P 500, 29 December 1989 = 100", both, {"nikkei": "Nikkei 225", "sp500": "S&P 500"}, "number", 1, log=True)),
            tab("After consumer prices", chart("line", "Nikkei 225 at the end of the year, 1989 = 100", after_prices, {"nominal": "Nikkei 225", "real": "After consumer prices"}, "number", 1)),
            tab("1985 to 2025", chart("line", "Nikkei 225, close at the end of the month, 1985 to 2025", level_2025, {"close": "Nikkei 225"}, "number", 2)),
        ],
    }

    # 4. land and houses: the price index before and after consumer prices, and against incomes
    land = pd.DataFrame({"nominal": houses, "real": real_houses}).loc["1970Q1":"2024Q4"]
    income = to_income.loc["1970Q1":"2024Q4"].to_frame("ratio")
    out["jpb-land"] = {
        "type": "tabs",
        "title": "House prices in Japan",
        "subtitle": "House price index of Japan before and after consumer prices, and the ratio of house prices to disposable income per head, quarterly, first quarter of 1970 to fourth quarter of 2024, 2015 = 100",
        "note": [
            "The index before consumer prices stood at 174.7 in the first quarter of 1991, at 93.4 in the second quarter of 2009 and at 133.6 in the fourth quarter of 2024.",
            "Long series for Japan are a splice. The Bank for International Settlements documents its own as the price of residential land in urban areas up to the first quarter of 2008 and the price of all dwellings after it, so the years of the bubble measure land more than houses.",
            "After consumer prices: divided by the deflator of consumer spending from the national accounts. Both are national averages; land in the six largest cities rose and fell by far more.",
        ],
        "source": OECD_SOURCE,
        "tabs": [
            tab("Price index", chart("line", "House prices in Japan, 2015 = 100", land, {"nominal": "House prices", "real": "After consumer prices"}, "number", 1)),
            tab("Against incomes", chart("line", "House prices against disposable income per head, 2015 = 100", income, {"ratio": "Price to income"}, "number", 1)),
        ],
    }

    # 5. inflation and the policy rate
    prices = inflation.loc["1980":"2024"].to_frame("inflation")
    rates = month_ends(policy.loc["1985-01-01":"2024-12-31"])
    rates = rates.reindex(pd.period_range("1985-01", "2024-12", freq="M").astype(str)).to_frame("rate")
    out["jpb-inflation"] = {
        "type": "tabs",
        "title": "Inflation and the policy rate in Japan",
        "subtitle": "Change in consumer prices per year, 1980 to 2024, and the Bank of Japan's policy rate at the end of each month, January 1985 to December 2024",
        "note": [
            "Inflation is the change in the yearly average of consumer prices. The 1.7% of 1997 and the 2.8% of 2014 include increases in the consumption tax, in April of each year.",
            "The policy rate is the official discount rate until the 1990s and the target for the overnight call rate after it, as the Bank for International Settlements records it. The source has no value from March 1999 to July 2000.",
        ],
        "source": f"{GMD_SOURCE}; {POLICY_SOURCE}",
        "tabs": [
            tab("Inflation", chart("line", "Consumer price inflation in Japan", prices, {"inflation": "Inflation"}, "percent", 4, area=True)),
            tab("Policy rate", chart("line", "Policy rate of the Bank of Japan, end of month", rates, {"rate": "Policy rate"}, "percent", 4)),
        ],
    }

    # 6. Tokyo after December 1989 next to Shanghai after October 2007
    months = 206
    after = pd.DataFrame({"tokyo": monthly_path(nikkei, PEAK, months), "shanghai": monthly_path(shanghai, SHANGHAI_PEAK, months)})
    composite = shanghai.loc["2005-01-04":"2024-12-31"].to_frame("close")
    out["jpb-then-now"] = {
        "type": "tabs",
        "title": "Share prices after two records",
        "subtitle": "Nikkei 225 from 29 December 1989 and SSE Composite from 16 October 2007, monthly over the 206 months after each record, record = 100, and the daily close of the SSE Composite, 4 January 2005 to 31 December 2024",
        "note": [
            "Month 0 is the record close: 38,915.87 for the Nikkei 225 on 29 December 1989 and 6,092.06 for the SSE Composite on 16 October 2007. Each later point is the last close on or before the same day of the month, and month 206 is 16 December 2024 for Shanghai and 28 February 2007 for Tokyo.",
            "The SSE Composite closed at 3,351.76 on 31 December 2024, which is 45.0% below its record.",
            "Each index is in its own currency. " + PRICE_INDEX,
        ],
        "source": f"{NIKKEI_SOURCE}; {SHANGHAI_SOURCE}",
        "tabs": [
            tab("Tokyo and Shanghai", chart("line", "Share prices in the 206 months after each record", after, {"tokyo": "Nikkei 225 from December 1989", "shanghai": "SSE Composite from October 2007"}, "number", 1, xname="Months since the record")),
            tab("SSE Composite", chart("line", "SSE Composite, daily close", composite, {"close": "SSE Composite"}, "number", 2)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

"""The charts of /articles/russian-ruble-crisis-2014.

Writes assets/data/article-charts/russian-ruble-crisis-2014.json and nothing else.
Every series (BIS, World Bank, OECD, Global Macro Database) comes through the Finance Toolkit
without an API key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/russian-ruble-crisis-2014.py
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

SLUG = "russian-ruble-crisis-2014"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
WB_PINK_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
WB_RESERVES_SOURCE = "World Bank, total reserves including gold and total reserves in months of imports"
OECD_CPI_SOURCE = "OECD, consumer price indices"
OECD_SHARES_SOURCE = "OECD, Main Economic Indicators, share prices"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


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


def text_index(frame, country="Russia"):
    series = frame[country].dropna()
    series.index = series.index.astype(str)
    return series


def monthly_average(daily):
    series = daily.copy()
    series.index = pd.to_datetime(series.index)
    series = series.resample("ME").mean()
    series.index = series.index.strftime("%Y-%m")
    return series


def charts() -> dict:
    out = {}
    economics = Economics(start_date="2008-01-01", end_date="2022-12-31")

    # 1. roubles per dollar, 2014 to 2015 and around 16 December 2014
    rates = economics.get_exchange_rates(period="daily")
    rouble = text_index(rates)
    # the same series up to the end of 2025, for where the rouble stood a decade later
    to_2025 = text_index(Economics(start_date="2008-01-01", end_date="2025-12-31").get_exchange_rates(period="daily")).loc["2014-01-02":"2025-12-31"]
    out["rbl-rouble"] = {
        "type": "tabs",
        "title": "Russian roubles per US dollar",
        "subtitle": "Daily, 2 January 2014 to 31 December 2015, 2 January 2014 to 31 December 2025 and 3 November 2014 to 30 January 2015",
        "note": [
            "The rate is the number of roubles one dollar buys, so a higher line is a weaker rouble. There is one figure per day, so moves within a day are not in it.",
            "A dollar cost 32.87 roubles on 31 December 2013 and 73.00 on 16 December 2014. A rouble that bought 3.04 US cents at the start bought 1.37 cents on that day, 55.0% less.",
            "On 16 December 2014 the dollar rose 21.3% against the rouble. The largest rise on a single day from January 2008 to the end of 2013 had been 3.7%, in January 2009. On 22 December a dollar cost 54.78 roubles.",
            "After 2014 the strongest rouble was 49.17 per dollar, on 18 May 2015. On 31 December 2025 a dollar cost 78.23 roubles. From 28 February 2022 the rouble traded under capital controls.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("2014 to 2015", chart("line", "Roubles per US dollar", rouble.loc["2014-01-02":"2015-12-31"].to_frame("rouble"), {"rouble": "Roubles per dollar"}, "ratio", 4)),
            tab("2014 to 2025", chart("line", "Roubles per US dollar", to_2025.to_frame("rouble"), {"rouble": "Roubles per dollar"}, "ratio", 4)),
            tab("November 2014 to January 2015", chart("line", "Roubles per US dollar", rouble.loc["2014-11-03":"2015-01-30"].to_frame("rouble"), {"rouble": "Roubles per dollar"}, "ratio", 4)),
        ],
    }

    # 2. the oil price in dollars and in roubles
    commodities = economics.get_commodity_prices()
    commodities.index = commodities.index.astype(str)
    brent = commodities["Crude oil Brent"]
    monthly_rouble = monthly_average(rouble)
    barrel = pd.DataFrame({"dollars": brent, "roubles": brent * monthly_rouble}).loc["2012-01":"2016-12"]
    indexed = barrel.loc["2014-01":"2016-12"] / barrel.loc["2014-06"] * 100
    out["rbl-oil"] = {
        "type": "tabs",
        "title": "Price of a barrel of Brent in dollars and in roubles",
        "subtitle": "Monthly average, January 2014 to December 2016, June 2014 = 100; and roubles per barrel, January 2012 to December 2016",
        "note": [
            "Brent is the monthly average of the daily spot price in US dollars. The rouble price is that figure times the monthly average of the daily exchange rate.",
            "In January 2015 a barrel cost $48.10, 57.0% less than in June 2014, and 3,108 roubles, 19.2% less.",
        ],
        "source": f"{WB_PINK_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("June 2014 = 100", chart("line", "Brent in dollars and in roubles", indexed, {"dollars": "In dollars", "roubles": "In roubles"}, "number", 1)),
            tab("Roubles per barrel", chart("line", "Brent in roubles per barrel", barrel[["roubles"]], {"roubles": "Roubles per barrel"}, "number", 0)),
        ],
    }

    # 3. the reserves
    reserves = text_index(economics.get_foreign_exchange_reserves(countries="Russia")) * 1_000_000
    cover = text_index(economics.get_reserves_import_cover(countries="Russia"))
    out["rbl-reserves"] = {
        "type": "tabs",
        "title": "Foreign exchange reserves of Russia",
        "subtitle": "Total reserves including gold, US dollars, end of year, 2008 to 2018; and the same reserves in months of imports",
        "note": [
            "Reserves are the foreign assets the central bank can use at once: foreign currency, gold, special drawing rights and the reserve position at the IMF.",
            "Reserves in months of imports are the reserves at the end of the year divided by one month of that year's imports of goods and services. The figure rose in 2015 because imports fell faster than the reserves.",
        ],
        "source": WB_RESERVES_SOURCE,
        "tabs": [
            tab("US dollars", chart("bar", "Foreign exchange reserves of Russia", reserves.loc["2008":"2018"].to_frame("reserves"), {"reserves": "Reserves"}, "usd", 0)),
            tab("Months of imports", chart("bar", "Reserves of Russia in months of imports", cover.loc["2008":"2018"].to_frame("cover"), {"cover": "Months of imports"}, "number", 1)),
        ],
    }

    # 4. the key rate, and the key rate next to inflation
    policy = text_index(economics.get_central_bank_policy_rate(period="daily"))
    cpi = text_index(economics.get_consumer_price_index(countries="Russia"))
    inflation = cpi.pct_change(12)
    policy_month_end = policy.copy()
    policy_month_end.index = pd.to_datetime(policy_month_end.index)
    policy_month_end = policy_month_end.resample("ME").last()
    policy_month_end.index = policy_month_end.index.strftime("%Y-%m")
    rate_and_inflation = pd.DataFrame({"rate": policy_month_end, "inflation": inflation}).loc["2014-01":"2017-12"]
    out["rbl-rate"] = {
        "type": "tabs",
        "title": "Key rate of the Bank of Russia and consumer price inflation",
        "subtitle": "Key rate, daily, 1 January 2014 to 29 December 2017; and the key rate at the end of each month next to the change in consumer prices on a year before, January 2014 to December 2017",
        "note": [
            "The key rate is the rate of the Bank of Russia's one-week auctions, its main policy rate since 13 September 2013. It was 10.5% from 12 December 2014, 17% from 16 December 2014 and 15% from 2 February 2015.",
            "Inflation is the change in the consumer price index on the same month a year before. It was highest in March 2015, at 16.9%, and was 2.5% in December 2017.",
            "The rate stayed at 17% for 48 days and returned to 10.5% on 14 June 2016, 546 days after the increase.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_CPI_SOURCE}",
        "tabs": [
            tab("Key rate", chart("line", "Key rate of the Bank of Russia", policy.loc["2014-01-01":"2017-12-29"].to_frame("rate"), {"rate": "Key rate"}, "percent", 4)),
            tab("Key rate and inflation", chart("line", "Key rate and inflation", rate_and_inflation, {"rate": "Key rate", "inflation": "Inflation"}, "percent", 4)),
        ],
    }

    # 5. what it cost: output, share prices and the current account
    output = text_index(economics.get_real_gross_domestic_product_per_capita(countries="Russia"))
    growth = output.pct_change()
    shares = text_index(economics.get_share_prices(countries="Russia"))
    share_pair = pd.DataFrame({"roubles": shares, "dollars": shares / monthly_rouble}).loc["2014-01":"2016-12"]
    share_pair = share_pair / share_pair.loc["2014-06"] * 100
    current_account = text_index(economics.get_current_account_balance_to_gdp_ratio(countries="Russia"))
    yearly_inflation = text_index(economics.get_inflation_rate(countries="Russia", period="yearly"))
    out["rbl-after"] = {
        "type": "tabs",
        "title": "Output, share prices and the current account of Russia",
        "subtitle": "Change in real GDP per person, 2010 to 2018; share prices in roubles and in dollars, monthly, January 2014 to December 2016, June 2014 = 100; and current account balance as a percentage of GDP, 2010 to 2018",
        "note": [
            "Output is GDP per person at constant prices. The current account is what the country earns abroad minus what it spends there, and a positive figure is a surplus.",
            "The share price index is a monthly average in roubles and has no dividends in it. The dollar line is the same index divided by the monthly average of the exchange rate.",
        ],
        "source": f"{GMDB_SOURCE}; {OECD_SHARES_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("Output", chart("bar", "Change in real GDP per person in Russia", growth.loc["2010":"2018"].to_frame("growth"), {"growth": "Real GDP per person"}, "percent", 4)),
            tab("Share prices", chart("line", "Russian share prices in roubles and in dollars", share_pair, {"roubles": "In roubles", "dollars": "In dollars"}, "number", 1)),
            tab("Current account", chart("bar", "Current account balance of Russia, percentage of GDP", current_account.loc["2010":"2018"].to_frame("balance"), {"balance": "Current account balance"}, "percent", 4)),
        ],
    }

    # 6. then and now: the rouble and the key rate in 2022
    out["rbl-then-now"] = {
        "type": "tabs",
        "title": "Russian roubles per US dollar and the key rate of the Bank of Russia",
        "subtitle": "Daily, 3 January to 30 December 2022",
        "note": [
            "From 28 February 2022 the rouble traded under capital controls, so the rate of these months is not a price at which money could move freely in and out of the country.",
            "The key rate was 9.5% from 14 February 2022, 20% from 28 February, 17% from 11 April and 7.5% from 19 September.",
            "A dollar cost 80.11 roubles on 23 February 2022, the day before the invasion of Ukraine, and 120.38 on 11 March. On 8 April it was cheaper than on 23 February, and on 30 June it cost 51.16 roubles. The key rate was back at 9.5% on 14 June, 106 days after the increase.",
        ],
        "source": f"{BIS_FX_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("Roubles per dollar", chart("line", "Roubles per US dollar", rouble.loc["2022-01-03":"2022-12-30"].to_frame("rouble"), {"rouble": "Roubles per dollar"}, "ratio", 4)),
            tab("Key rate", chart("line", "Key rate of the Bank of Russia", policy.loc["2022-01-03":"2022-12-30"].to_frame("rate"), {"rate": "Key rate"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    change = rouble.pct_change()
    steps = policy[policy.diff() != 0]
    year_2014 = rouble.loc["2014-01-02":"2014-12-31"]
    year_2022 = rouble.loc["2022-01-03":"2022-12-30"]
    days_at_17 = policy.loc["2014-12-16":"2015-02-01"]
    facts = {
        "rouble 2025": (to_2025.index[-1], to_2025.iloc[-1], to_2025.loc["2025-12-01":].mean(), to_2025.loc["2023":].idxmax(), to_2025.loc["2023":].max(), to_2025.loc["2025-01":"2025-01-10"].iloc[0], 1 - rouble["2013-12-31"] / to_2025.iloc[-1], to_2025.loc["2015":].idxmax(), to_2025.loc["2015":].max()),
        "rouble days": {d: rouble[d] for d in ("2013-12-31", "2014-06-30", "2014-07-31", "2014-10-31", "2014-11-07", "2014-11-10", "2014-11-28", "2014-12-12", "2014-12-15", "2014-12-16", "2014-12-17", "2014-12-22", "2014-12-31", "2015-01-30", "2015-05-19", "2015-12-31")},
        "rouble low 2015 (strongest)": (rouble.loc["2015-01-02":"2015-12-31"].idxmin(), rouble.loc["2015-01-02":"2015-12-31"].min()),
        "rouble max 2014-2015": (rouble.loc["2014":"2015-12-31"].idxmax(), rouble.loc["2014":"2015-12-31"].max()),
        "value lost 31 Dec 2013 to 16 Dec 2014": 1 - rouble["2013-12-31"] / rouble["2014-12-16"],
        "value lost 30 Jun to 16 Dec 2014": 1 - rouble["2014-06-30"] / rouble["2014-12-16"],
        "value lost 31 Dec 2013 to 31 Dec 2014": 1 - rouble["2013-12-31"] / rouble["2014-12-31"],
        "value lost 31 Dec 2013 to 30 Jun 2014": 1 - rouble["2013-12-31"] / rouble["2014-06-30"],
        "cents": (100 / rouble["2013-12-31"], 100 / rouble["2014-12-16"], 100 / rouble["2014-12-31"]),
        "15 and 16 Dec moves": (change["2014-12-15"], change["2014-12-16"], change["2014-12-17"]),
        "value lost on 16 Dec": 1 - rouble["2014-12-15"] / rouble["2014-12-16"],
        "largest daily rises 2014": change.loc["2014-01-02":"2014-12-31"].nlargest(4).to_dict(),
        "largest daily rise 2000 to 2013": (change.loc[:"2013-12-31"].idxmax(), change.loc[:"2013-12-31"].max()),
        "rise 28 Nov to 16 Dec": rouble["2014-12-16"] / rouble["2014-11-28"] - 1,
        "22 Dec against 16 Dec": rouble["2014-12-22"] / rouble["2014-12-16"] - 1,
        "brent": {m: brent[m] for m in ("2014-06", "2014-09", "2014-11", "2014-12", "2015-01", "2015-05", "2016-01", "2016-12", "2021-12", "2022-02", "2022-03", "2022-06", "2022-12")},
        "brent falls Jun14 to Dec14, Jan15, Jan16": (brent["2014-12"] / brent["2014-06"] - 1, brent["2015-01"] / brent["2014-06"] - 1, brent["2016-01"] / brent["2014-06"] - 1),
        "monthly rouble": monthly_rouble.loc[["2014-06", "2014-12", "2015-01", "2016-01", "2016-12"]].round(2).to_dict(),
        "barrel in roubles": barrel["roubles"].loc[["2014-06", "2014-12", "2015-01", "2015-05", "2016-01", "2016-12"]].round(0).to_dict(),
        "indexed": indexed.loc[["2014-12", "2015-01", "2015-05", "2016-01", "2016-12"]].round(1).to_dict(),
        "indexed roubles min/max": (indexed["roubles"].idxmin(), indexed["roubles"].min(), indexed["roubles"].idxmax(), indexed["roubles"].max()),
        "barrel roubles 2012-2013 avg, min, max": (barrel["roubles"].loc["2012-01":"2013-12"].mean(), barrel["roubles"].loc["2012-01":"2013-12"].min(), barrel["roubles"].loc["2012-01":"2013-12"].max()),
        "barrel roubles avg Jul14-Dec16": barrel["roubles"].loc["2014-07":"2016-12"].mean(),
        "reserves bn": (reserves.loc["2008":"2018"] / 1e9).round(1).to_dict(),
        "reserves change 2013 to 2014, 2013 to 2015": (reserves["2014"] / reserves["2013"] - 1, reserves["2014"] - reserves["2013"], reserves["2015"] / reserves["2013"] - 1),
        "cover": cover.loc["2008":"2018"].round(1).to_dict(),
        "rate steps 2013-2017": steps.loc["2013-09-01":"2017-12-31"].to_dict(),
        "rate steps 2022": steps.loc["2022-01-01":"2022-12-31"].to_dict(),
        "rate before 2022": policy.loc["2022-01-03"],
        "days at 17": (days_at_17.index[0], days_at_17.index[-1], pd.Timestamp("2015-02-02") - pd.Timestamp("2014-12-16")),
        "inflation monthly": inflation.loc["2014-01":"2017-12"].round(4).to_dict(),
        "inflation peak": (inflation.loc["2014":"2017-12"].idxmax(), inflation.loc["2014":"2017-12"].max()),
        "rate minus inflation": (rate_and_inflation["rate"] - rate_and_inflation["inflation"]).round(4).to_dict(),
        "yearly inflation": yearly_inflation.loc["2012":"2018"].round(4).to_dict(),
        "growth": growth.loc["2010":"2018"].round(4).to_dict(),
        "output 2016 against 2014, 2018 against 2014": (output["2016"] / output["2014"] - 1, output["2018"] / output["2014"] - 1, output["2017"] / output["2014"] - 1),
        "share pair": share_pair.loc[["2014-12", "2015-01", "2015-02", "2016-01", "2016-12"]].round(1).to_dict(),
        "share pair min": (share_pair.idxmin().to_dict(), share_pair.min().round(1).to_dict()),
        "current account": current_account.loc["2010":"2018"].round(4).to_dict(),
        "debt ratio": text_index(economics.get_government_debt_to_gdp_ratio(countries="Russia")).loc["2012":"2018"].round(4).to_dict(),
        "2022 days": {d: rouble[d] for d in ("2022-01-03", "2022-02-18", "2022-02-23", "2022-02-25", "2022-02-28", "2022-03-11", "2022-04-08", "2022-06-30", "2022-09-30", "2022-12-30")},
        "2022 max, min": (year_2022.idxmax(), year_2022.max(), year_2022.idxmin(), year_2022.min()),
        "2022 value lost 23 Feb to 11 Mar": 1 - rouble["2022-02-23"] / rouble["2022-03-11"],
        "2022 value gained 23 Feb to 30 Jun": rouble["2022-02-23"] / rouble["2022-06-30"] - 1,
        "2022 first day back under 23 Feb level": year_2022.loc["2022-03-12":][year_2022.loc["2022-03-12":] < rouble["2022-02-23"]].index[0],
        "2014: first day back under 15 Dec level after 16 Dec": rouble.loc["2014-12-17":][rouble.loc["2014-12-17":] < rouble["2014-12-15"]].index[0],
        "2014 max, min": (year_2014.idxmax(), year_2014.max(), year_2014.idxmin(), year_2014.min()),
        "2015-2018: first day under 33": "never" if (rouble.loc["2015":"2022-12-30"] > 49).all() else rouble.loc["2015":"2022-12-30"].min(),
        "min rouble 2015 to 2022": (rouble.loc["2015-01-01":"2022-12-30"].idxmin(), rouble.loc["2015-01-01":"2022-12-30"].min()),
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

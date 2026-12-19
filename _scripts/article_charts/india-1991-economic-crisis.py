"""The charts of /articles/india-1991-economic-crisis.

Writes assets/data/article-charts/india-1991-economic-crisis.json and nothing else.
Every series (BIS, World Bank, Global Macro Database) comes through the Finance Toolkit
without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/india-1991-economic-crisis.py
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

SLUG = "india-1991-economic-crisis"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

INDIA = ["India"]
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
BIS_CPI_SOURCE = "Bank for International Settlements, consumer prices"
WB_RESERVES_SOURCE = "World Bank, total reserves (from the IMF's International Financial Statistics)"
WB_PINK_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
GMD_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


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


def india(frame) -> pd.Series:
    frame.index = frame.index.astype(str)
    return frame["India"].dropna()


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

    # 1. rupees per dollar, one quote per trading day
    rupee = india(economics.get_exchange_rates(period="daily"))
    summer = rupee.loc["1991-06-03":"1991-08-30"].to_frame("rupee")
    long_run = rupee.loc["1985-01-02":"2000-12-29"].to_frame("rupee")
    out["ind-rupee"] = {
        "type": "tabs",
        "title": "Rupees per US dollar",
        "subtitle": "Daily, 3 June to 30 August 1991 and 2 January 1985 to 29 December 2000, rupees per dollar",
        "note": [
            "A higher line is a weaker rupee: more rupees are needed for one dollar. A dollar cost 21.13 rupees on 28 June 1991, 23.09 on 1 July and 26.28 on 3 July.",
            "Until February 1992 the rate was set by the Reserve Bank of India. From March 1992 part of all foreign exchange was traded at a market rate, and from March 1993 there was one market rate. The series has a step on 3 March 1992 and on 1 March 1993.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("June to August 1991", chart("line", "Rupees per US dollar", summer, {"rupee": "Rupees per dollar"}, "number", 2)),
            tab("1985 to 2000", chart("line", "Rupees per US dollar", long_run, {"rupee": "Rupees per dollar"}, "number", 2)),
        ],
    }

    # 2. before the crisis: reserves, the current account, the budget and the oil price
    import_cover = india(economics.get_reserves_import_cover(countries=INDIA))
    reserves = india(economics.get_foreign_exchange_reserves(countries=INDIA)) / 1000
    current_account = india(economics.get_current_account_balance_to_gdp_ratio(countries=INDIA))
    deficit = india(economics.get_government_deficit_to_gdp_ratio(countries=INDIA))
    oil = economics.get_commodity_prices()
    oil.index = oil.index.astype(str)
    brent = oil["Crude oil Brent"].dropna()
    before = pd.DataFrame({"cover": import_cover, "ca": current_account, "deficit": deficit, "reserves": reserves}).loc["1980":"1991"]
    out["ind-before"] = {
        "type": "tabs",
        "title": "Reserves, current account and government balance of India, and the oil price",
        "subtitle": "India: total reserves at the end of each year in months of imports, 1980 to 1991; current account and government balance, share of GDP, yearly, 1980 to 1991; and Brent crude oil, monthly average, January 1990 to December 1991, US dollars per barrel",
        "note": [
            "Reserves are the total on the last day of the year, gold included, divided by the monthly imports of goods and services. The foreign currency a central bank can spend at once is less than that total.",
            "The current account is a country's balance with the rest of the world on trade and income. Below zero is a deficit, which has to be financed with money from abroad. The government balance is revenue minus spending; India's 1991 budget speech gives a deficit of more than 8% of GDP for the central government alone in the year to March 1991.",
            "The yearly figures are assigned to calendar years. India's own accounts run from April to March.",
        ],
        "source": f"{WB_RESERVES_SOURCE}; {GMD_SOURCE}; {WB_PINK_SOURCE}",
        "tabs": [
            tab("Months of imports", chart("line", "Reserves in months of imports", before, {"cover": "India"}, "number", 1)),
            tab("Current account", chart("bar", "Current account", before, {"ca": "India"}, "percent", 4)),
            tab("Government balance", chart("bar", "Government balance", before, {"deficit": "India"}, "percent", 4)),
            tab("Oil price", chart("line", "Brent crude oil", brent.loc["1990-01":"1991-12"].to_frame("brent"), {"brent": "Brent"}, "number", 1)),
        ],
    }

    # 3. the year of the crisis: prices, the Bank Rate, imports and the current account
    inflation = india(economics.get_inflation_rate(countries=INDIA, period="monthly"))
    policy = india(economics.get_central_bank_policy_rate(countries=INDIA))
    policy_monthly = policy.groupby(policy.index.str[:7]).last()
    prices = pd.DataFrame({"inflation": inflation, "policy": policy_monthly}).loc["1989-01":"1994-12"]
    imports_usd = india(economics.get_imports(countries=INDIA, usd=True)) / 1000
    exports_usd = india(economics.get_exports(countries=INDIA, usd=True)) / 1000
    trade_usd = pd.DataFrame({"imports": imports_usd, "exports": exports_usd}).loc["1985":"1995"]
    out["ind-crisis"] = {
        "type": "tabs",
        "title": "Inflation, Bank Rate, trade and current account of India",
        "subtitle": "Consumer prices, change on a year earlier, and the Reserve Bank of India's Bank Rate at the end of each month, January 1989 to December 1994; exports and imports of goods and services, billions of US dollars, yearly, 1985 to 1995; and current account, share of GDP, 1985 to 1995",
        "note": [
            "The Bank Rate is the rate at which the Reserve Bank of India lent to banks. It had been 10% since July 1981 and went to 11% on 4 July 1991 and to 12% on 9 October 1991.",
            "Exports and imports are yearly totals in dollars, assigned to calendar years.",
        ],
        "source": f"{BIS_CPI_SOURCE}; {BIS_RATE_SOURCE}; {GMD_SOURCE}",
        "tabs": [
            tab("Inflation and Bank Rate", chart("line", "Consumer price inflation and Bank Rate", prices, {"inflation": "Inflation", "policy": "Bank Rate"}, "percent", 4)),
            tab("Exports and imports", chart("line", "Exports and imports", trade_usd, {"imports": "Imports", "exports": "Exports"}, "number", 1)),
            tab("Current account", chart("bar", "Current account", current_account.loc["1985":"1995"].to_frame("ca"), {"ca": "India"}, "percent", 4)),
        ],
    }

    # 4. opening up: trade as a share of GDP and the reserves
    exports = india(economics.get_exports_to_gdp_ratio(countries=INDIA))
    imports = india(economics.get_imports_to_gdp_ratio(countries=INDIA))
    openness = pd.DataFrame({"exports": exports, "imports": imports})
    openness["trade"] = openness["exports"] + openness["imports"]
    buffers = pd.DataFrame({"cover": import_cover, "reserves": reserves})
    out["ind-trade"] = {
        "type": "tabs",
        "title": "Exports, imports and reserves of India",
        "subtitle": "Exports and imports of goods and services, share of GDP, yearly, 1980 to 2012; total reserves at the end of each year in months of imports and in billions of US dollars, 1980 to 2012",
        "note": [
            "Exports plus imports as a share of GDP is the usual measure of how open an economy is to trade. For India it was 16.4% in 1990, 27.4% in 2000 and 56.4% in 2012.",
            "Reserves are the total on the last day of the year, gold included.",
        ],
        "source": f"{GMD_SOURCE}; {WB_RESERVES_SOURCE}",
        "tabs": [
            tab("Share of GDP", chart("line", "Exports and imports", openness.loc["1980":"2012"], {"exports": "Exports", "imports": "Imports"}, "percent", 4)),
            tab("Months of imports", chart("line", "Reserves in months of imports", buffers.loc["1980":"2012"], {"cover": "India"}, "number", 1)),
            tab("Reserves in dollars", chart("line", "Total reserves", buffers.loc["1980":"2012"], {"reserves": "India"}, "number", 1)),
        ],
    }

    # 5. growth before and after
    real_gdp = india(economics.get_gross_domestic_product(countries=INDIA, inflation_adjusted=True))
    growth = real_gdp.pct_change()
    per_person = india(economics.get_real_gross_domestic_product_per_capita(countries=INDIA))
    per_person_level = per_person / per_person.loc["1990"] * 100
    investment = india(economics.get_investment_to_gdp_ratio(countries=INDIA))
    out["ind-growth"] = {
        "type": "tabs",
        "title": "Real GDP of India",
        "subtitle": "Change on the previous year, 1976 to 2010; and real GDP per person, yearly, 1975 to 2010, 1990 = 100, logarithmic scale",
        "note": [
            "Growth is the change of GDP at constant prices on the year before. It averaged 3.3% from 1976 to 1980, 5.7% from 1981 to 1990, 5.9% from 1992 to 2000 and 6.8% from 2001 to 2010.",
            "Single years are uncertain. The database assigns India's April-to-March accounts to calendar years and joins several sources, so its figure for one year can differ from the official one. I use averages over periods for that reason.",
            "On a logarithmic scale a straight line is a constant rate of growth.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Growth", chart("line", "Real GDP, change on the previous year", growth.loc["1976":"2010"].to_frame("growth"), {"growth": "India"}, "percent", 4)),
            tab("Output per person", chart("line", "Real GDP per person", per_person_level.loc["1975":"2010"].to_frame("level"), {"level": "India"}, "number", 1, log=True)),
        ],
    }

    # 6. then and now: the rupee after 22 May 2013
    def path(day_zero, after):
        """The dollar value of the rupee from day 0 to `after` trading days later, day 0 = 100."""
        position = list(rupee.index).index(day_zero)
        part = rupee.iloc[position : position + after + 1]
        return pd.Series((rupee.loc[day_zero] / part * 100).to_numpy(), index=range(0, len(part)))

    days_2013 = len(rupee.loc["2013-05-22":"2014-12-31"]) - 1
    paths = pd.DataFrame({"1991": path("1991-06-28", days_2013), "2013": path("2013-05-22", days_2013)})
    later = pd.DataFrame({"ca": current_account, "cover": import_cover, "reserves": reserves}).loc["2008":"2014"]
    # where it stands: the reserves in months of imports up to the end of 2025
    since_1980 = pd.DataFrame({"cover": import_cover, "reserves": reserves}).loc["1980":"2025"]
    out["ind-then-now"] = {
        "type": "tabs",
        "title": "Dollar value of the rupee after 28 June 1991 and after 22 May 2013",
        "subtitle": "Daily, from 28 June 1991 and from 22 May 2013 to 31 December 2014, by trading day, day 0 = 100; current account of India, share of GDP, yearly, 2008 to 2014; and total reserves at the end of each year in months of imports, 2008 to 2014 and 1980 to 2025",
        "note": [
            "The line is the number of dollars one rupee buys, with day 0 at 100. Day 0 is 28 June 1991, the last day before the first devaluation, and 22 May 2013. The line of 2013 ends on 31 December 2014 and the line of 1991 is cut at the same number of trading days.",
            "The lowest value of the line of 2013 is 80.6 on 28 August 2013, when a dollar cost 68.98 rupees against 55.57 on 22 May. The line of 1991 stands at 80.4 on 3 July 1991.",
            "Reserves are the total on the last day of the year, gold included, divided by the monthly imports of goods and services. They paid for 2.0 months of imports at the end of 1990, 5.9 at the end of 2012 and 7.9 at the end of 2025, when they came to $700.1 billion.",
        ],
        "source": f"{BIS_FX_SOURCE}; {GMD_SOURCE}; {WB_RESERVES_SOURCE}",
        "tabs": [
            tab("Rupee", chart("line", "Dollar value of the rupee", paths, {"1991": "From 28 June 1991", "2013": "From 22 May 2013"}, "number", 1, xname="Trading days from day 0")),
            tab("Current account", chart("bar", "Current account", later, {"ca": "India"}, "percent", 4)),
            tab("Months of imports, 2008 to 2014", chart("line", "Reserves in months of imports", later, {"cover": "India"}, "number", 1)),
            tab("1980 to 2025", chart("line", "Reserves in months of imports", since_1980, {"cover": "India"}, "number", 1)),
        ],
    }

    # the numbers the text uses
    change = rupee.pct_change()

    def average(series, start, end):
        return round(float(series.loc[start:end].mean()), 4)

    facts = {
        "rupee quotes": rupee.loc[["1985-01-02", "1990-12-31", "1991-06-28", "1991-07-01", "1991-07-02", "1991-07-03", "1991-12-31", "1992-03-02", "1992-03-03", "1993-02-26", "1993-03-01", "2000-12-29", "2013-05-22", "2013-08-28", "2013-12-31", "2014-12-31"]].to_dict(),
        "rupee value 3 July vs 28 June": round(rupee.loc["1991-06-28"] / rupee.loc["1991-07-03"] * 100, 1),
        "rupee value 1 July vs 28 June": round(rupee.loc["1991-06-28"] / rupee.loc["1991-07-01"] * 100, 1),
        "rupee value 3 July vs 2 July": round(rupee.loc["1991-07-02"] / rupee.loc["1991-07-03"] * 100, 1),
        "dollar rise 28 June to 3 July": round(rupee.loc["1991-07-03"] / rupee.loc["1991-06-28"] - 1, 4),
        "rupee value 2000 vs 1985": round(rupee.loc["1985-01-02"] / rupee.loc["2000-12-29"] * 100, 1),
        "rupee value 28 June 1991 vs 2 Jan 1985": round(rupee.loc["1985-01-02"] / rupee.loc["1991-06-28"] * 100, 1),
        "rupee value 28 June 1991 vs 2 Jan 1990": round(rupee.loc["1990-01-02"] / rupee.loc["1991-06-28"] * 100, 1),
        "largest daily rises of the dollar 1975-2014": change.nlargest(5).round(4).to_dict(),
        "rupee range Jul 1991-Feb 1992": (rupee.loc["1991-07-04":"1992-02-28"].min(), rupee.loc["1991-07-04":"1992-02-28"].max()),
        "import cover": import_cover.loc["1978":"2014"].round(2).to_dict(),
        "reserves $bn": reserves.loc["1978":"2014"].round(1).to_dict(),
        "current account": current_account.loc["1975":"2014"].round(4).to_dict(),
        "current account min 1975-1990": (current_account.loc["1975":"1990"].idxmin(), round(current_account.loc["1975":"1990"].min(), 4)),
        "current account avg 1985-1989": average(current_account, "1985", "1989"),
        "deficit": deficit.loc["1978":"1996"].round(4).to_dict(),
        "current account avg 1992-2000": average(current_account, "1992", "2000"),
        "deficit avg 1985-1990": average(deficit, "1985", "1990"),
        "deficit avg 1980-1984": average(deficit, "1980", "1984"),
        "brent": brent.loc["1990-06":"1991-03"].round(1).to_dict(),
        "inflation": inflation.loc["1990-06":"1993-06"].round(4).to_dict(),
        "inflation max 1989-1994": (inflation.loc["1989-01":"1994-12"].idxmax(), round(inflation.loc["1989-01":"1994-12"].max(), 4)),
        "inflation 2012-2014 max": (inflation.loc["2012-01":"2014-12"].idxmax(), round(inflation.loc["2012-01":"2014-12"].max(), 4)),
        "policy changes": policy[policy.diff() != 0].loc["1981":"1999"].to_dict(),
        "policy changes 2012-2014": policy[policy.diff() != 0].loc["2012":"2014"].to_dict(),
        "imports $bn": imports_usd.loc["1985":"1996"].round(1).to_dict(),
        "exports $bn": exports_usd.loc["1985":"1996"].round(1).to_dict(),
        "imports change": imports_usd.pct_change().loc["1988":"1996"].round(4).to_dict(),
        "exports change": exports_usd.pct_change().loc["1988":"1996"].round(4).to_dict(),
        "exports/gdp": exports.loc["1980":"2014"].round(4).to_dict(),
        "imports/gdp": imports.loc["1980":"2014"].round(4).to_dict(),
        "trade/gdp": openness["trade"].loc["1980":"2014"].round(4).to_dict(),
        "growth": growth.loc["1976":"2014"].round(4).to_dict(),
        "growth averages": {f"{a}-{b}": average(growth, a, b) for a, b in (("1976", "1980"), ("1981", "1990"), ("1992", "2000"), ("2001", "2010"), ("1992", "2010"), ("2012", "2014"))},
        "per person averages": {f"{a}-{b}": average(per_person.pct_change(), a, b) for a, b in (("1981", "1990"), ("1992", "2000"), ("2001", "2010"))},
        "per person level": per_person_level.loc[["1980", "1990", "2000", "2010"]].round(1).to_dict(),
        "investment": investment.loc["1988":"1996"].round(4).to_dict(),
        "2013 trading days": days_2013,
        "paths min": (paths.min().round(1).to_dict(), paths.idxmin().to_dict()),
        "paths end": paths.iloc[-1].round(1).to_dict(),
        "paths at day 3, 68, 100, 200": paths.loc[[1, 2, 3, 68, 100, 200]].round(1).to_dict(),
        "day of 28 Aug 2013": len(rupee.loc["2013-05-22":"2013-08-28"]) - 1,
        "import cover 2015-2025": import_cover.loc["2015":"2025"].round(2).to_dict(),
        "reserves $bn 2015-2025": reserves.loc["2015":"2025"].round(1).to_dict(),
        "1991 path end date": rupee.index[list(rupee.index).index("1991-06-28") + days_2013],
    }
    for name, fact in facts.items():
        print(name, fact)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

"""The charts of /articles/russia-1998-default.

Writes assets/data/article-charts/russia-1998-default.json and nothing else.
Every series (BIS, World Bank, OECD, Global Macro Database) comes through the Finance Toolkit
without an API key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/russia-1998-default.py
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

SLUG = "russia-1998-default"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
WB_PINK_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
WB_RESERVES_SOURCE = "World Bank, total reserves including gold (IMF International Financial Statistics)"
OECD_SOURCE = "OECD, Main Economic Indicators, share prices"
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


def yearly(frame, country="Russia"):
    series = frame[country].dropna()
    series.index = series.index.astype(str)
    return series


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1992-01-01", end_date="2016-12-31")

    # 1. roubles per dollar, in 1998, from 1995 to 1999 and, at the end of each month, from 1995 to 2025
    rates = Economics(start_date="1992-01-01", end_date="2025-12-31").get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    rouble_to_2025 = rates["Russia"].dropna().loc[:"2025-12-31"]
    rouble = rouble_to_2025.loc[:"2016-12-31"]
    month_end = rouble_to_2025.loc["1995-01-03":]
    month_end = month_end.groupby(month_end.index.str[:7]).last()
    out["ru-rouble"] = {
        "type": "tabs",
        "title": "Russian roubles per US dollar",
        "subtitle": "Daily, 5 January to 31 December 1998, and 3 January 1995 to 30 December 1999; last trading day of each month, January 1995 to December 2025",
        "note": [
            "The rate is the number of roubles one dollar buys, so a higher line is a weaker rouble. On 1 January 1998 Russia took three zeros off its currency; the years before are shown in the new roubles.",
            "A dollar cost 6.29 roubles on 14 August 1998 and 20.65 on 31 December. A rouble that bought 15.9 US cents in August bought 4.8 cents at the end of the year, 69.5% less.",
            "In the first weeks of September 1998 few dollars changed hands and the rate went from 20.83 on 8 September to 8.67 on 14 September and back to 16.38 on 18 September.",
            "The third tab shows the rate on the last trading day of each month. A dollar cost 32.87 roubles at the end of 2013, 120.38 on 11 March 2022, the highest daily rate in the series, and 78.23 on 31 December 2025.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("1998", chart("line", "Roubles per US dollar", rouble.loc["1998-01-05":"1998-12-31"].to_frame("rouble"), {"rouble": "Roubles per dollar"}, "ratio", 4)),
            tab("1995 to 1999", chart("line", "Roubles per US dollar", rouble.loc["1995-01-03":"1999-12-30"].to_frame("rouble"), {"rouble": "Roubles per dollar"}, "ratio", 4)),
            tab("1995 to 2025", chart("line", "Roubles per US dollar, end of month", month_end.to_frame("rouble"), {"rouble": "Roubles per dollar"}, "ratio", 4)),
        ],
    }

    # 2. oil, and the other things Russia sold abroad
    commodities = economics.get_commodity_prices()
    commodities.index = commodities.index.astype(str)
    brent = commodities["Crude oil Brent"]
    basket = commodities[["Crude oil Brent", "Natural gas Europe", "Nickel"]].loc["1997-01":"1999-12"]
    basket = basket / basket.loc["1997-01"] * 100
    out["ru-oil"] = {
        "type": "tabs",
        "title": "Prices of oil, natural gas and nickel",
        "subtitle": "Brent crude oil, US dollars per barrel, monthly average, January 1996 to December 1999; and Brent, European natural gas and nickel, January 1997 to December 1999, January 1997 = 100",
        "note": [
            "Brent is the monthly average of the daily spot price, in dollars of the time. It was $23.50 in January 1997 and $11.90 in August 1998, 49.4% lower.",
            "In the second tab each price is divided by its own level of January 1997. Natural gas is the average import price at the European border, which follows the oil price with a delay of some months.",
        ],
        "source": WB_PINK_SOURCE,
        "tabs": [
            tab("Brent", chart("line", "Brent crude oil, US dollars per barrel", brent.loc["1996-01":"1999-12"].to_frame("brent"), {"brent": "Brent"}, "number", 1)),
            tab("Oil, gas and nickel", chart("line", "Brent, European natural gas and nickel", basket, {"Crude oil Brent": "Brent", "Natural gas Europe": "Natural gas", "Nickel": "Nickel"}, "number", 1)),
        ],
    }

    # 3. the defence: the central bank's rate and share prices
    policy = economics.get_central_bank_policy_rate(period="daily")["Russia"].dropna()
    policy.index = policy.index.astype(str)
    shares = economics.get_share_prices(countries="Russia")["Russia"].dropna()
    shares.index = shares.index.astype(str)
    shares = shares.loc["1997-09":"1999-12"]
    shares = shares / shares.loc["1997-10"] * 100
    out["ru-defence"] = {
        "type": "tabs",
        "title": "Refinancing rate of the Bank of Russia and Russian share prices",
        "subtitle": "Refinancing rate, daily, 1 October 1997 to 31 December 1998; and share prices, monthly, September 1997 to December 1999, October 1997 = 100",
        "note": [
            "The refinancing rate is the rate at which the Bank of Russia lent to banks, as a yearly percentage. It was 21% from 6 October 1997, 150% from 27 May to 4 June 1998 and 60% from 24 July 1998.",
            "The share price index is a monthly average in roubles and has no dividends in it. It starts in September 1997. In August 1998 it stood at 24.3 against 100 in October 1997.",
            "The government's own borrowing cost rose with it: Kharas, Pinto and Ulatov (2001) record a yield on one-year treasury bills of 39.3% on 15 May 1998 and 144.9% on 14 August.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_SOURCE}",
        "tabs": [
            tab("Refinancing rate", chart("line", "Refinancing rate of the Bank of Russia", policy.loc["1997-10-01":"1998-12-31"].to_frame("rate"), {"rate": "Refinancing rate"}, "percent", 4)),
            tab("Share prices", chart("line", "Russian share prices", shares.to_frame("shares"), {"shares": "Share prices"}, "number", 1)),
        ],
    }

    # 4. the debt and the reserves
    debt_ratio = yearly(economics.get_government_debt_to_gdp_ratio(countries="Russia"))
    debt = yearly(economics.get_government_debt(countries="Russia"))
    gdp = yearly(economics.get_gross_domestic_product(countries="Russia"))
    reserves = yearly(economics.get_foreign_exchange_reserves(countries="Russia")) * 1_000_000
    out["ru-debt"] = {
        "type": "tabs",
        "title": "Government debt and foreign exchange reserves of Russia",
        "subtitle": "Gross government debt as a percentage of GDP, end of year, 1995 to 2003; and total reserves including gold, US dollars, end of year, 1993 to 2001",
        "note": [
            "Debt is the gross debt of the government in roubles and in foreign currency together, at the end of the year, divided by that year's GDP. The series doesn't split the debt by currency. Debt owed in dollars counts for more roubles when the rouble falls, without any new borrowing.",
            "Kharas, Pinto and Ulatov (2001) put the face value of the rouble bills and bonds covered by the restructuring of 17 August 1998 at some $44 billion at the exchange rate of just before, 30% of it held by foreigners.",
            "Reserves are the foreign assets the central bank can use at once: foreign currency, gold, special drawing rights and the reserve position at the IMF.",
        ],
        "source": f"{GMDB_SOURCE}; {WB_RESERVES_SOURCE}",
        "tabs": [
            tab("Debt", chart("bar", "Government debt of Russia, percentage of GDP", debt_ratio.loc["1995":"2003"].to_frame("debt"), {"debt": "Government debt"}, "percent", 4)),
            tab("Reserves", chart("bar", "Foreign exchange reserves of Russia", reserves.loc["1993":"2001"].to_frame("reserves"), {"reserves": "Reserves"}, "usd", 0)),
        ],
    }

    # 5. what came after: inflation, output and the current account
    inflation = yearly(economics.get_inflation_rate(countries="Russia", period="yearly"))
    output = yearly(economics.get_real_gross_domestic_product_per_capita(countries="Russia"))
    growth = output.pct_change()
    current_account = yearly(economics.get_current_account_balance_to_gdp_ratio(countries="Russia"))
    out["ru-after"] = {
        "type": "tabs",
        "title": "Inflation, output and the current account of Russia",
        "subtitle": "Consumer price inflation, yearly average; change in real GDP per person; and current account balance as a percentage of GDP, 1995 to 2003",
        "note": [
            "Inflation is the change in the yearly average of consumer prices, so the price rises of the autumn of 1998 show up mostly in the figure for 1999.",
            "Output is GDP per person at constant prices. The current account is what the country earns abroad minus what it spends there, and a positive figure is a surplus.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Inflation", chart("bar", "Consumer price inflation in Russia", inflation.loc["1995":"2003"].to_frame("inflation"), {"inflation": "Inflation"}, "percent", 4)),
            tab("Output", chart("bar", "Change in real GDP per person in Russia", growth.loc["1995":"2003"].to_frame("growth"), {"growth": "Real GDP per person"}, "percent", 4)),
            tab("Current account", chart("bar", "Current account balance of Russia, percentage of GDP", current_account.loc["1995":"2003"].to_frame("balance"), {"balance": "Current account balance"}, "percent", 4)),
        ],
    }

    # 6. then and now: the oil price fall of 2014 to 2016
    monthly_rouble = rouble.copy()
    monthly_rouble.index = pd.to_datetime(monthly_rouble.index)
    monthly_rouble = monthly_rouble.resample("ME").mean()
    monthly_rouble.index = monthly_rouble.index.strftime("%Y-%m")
    pair = pd.DataFrame({"brent": brent.loc["2014-01":"2016-12"], "rouble": (1 / monthly_rouble).loc["2014-01":"2016-12"]})
    pair = pair / pair.loc["2014-06"] * 100
    cover = yearly(economics.get_reserves_import_cover(countries="Russia"))
    out["ru-then-now"] = {
        "type": "tabs",
        "title": "Oil, the rouble, reserves and debt of Russia",
        "subtitle": "Brent and the dollar value of a rouble, monthly average, January 2014 to December 2016, June 2014 = 100; reserves in months of imports, end of year, 1994 to 2016; and government debt as a percentage of GDP, end of year, 1992 to 2016",
        "note": [
            "In the first tab the rouble line is the number of US cents a rouble buys, so a falling line is a weaker rouble. Both lines are monthly averages divided by their level of June 2014.",
            "Reserves in months of imports are the reserves at the end of the year divided by one month of that year's imports of goods and services.",
            "Brent averaged $111.90 a barrel in June 2014 and $30.80 in January 2016, 72.5% less. The Bank of Russia raised its rate to 17% on 16 December 2014.",
        ],
        "source": f"{WB_PINK_SOURCE}; {BIS_FX_SOURCE}; World Bank, total reserves in months of imports; {GMDB_SOURCE}",
        "tabs": [
            tab("Oil and the rouble", chart("line", "Brent and the dollar value of a rouble", pair, {"brent": "Brent", "rouble": "Rouble"}, "number", 1)),
            tab("Reserves", chart("bar", "Reserves of Russia in months of imports", cover.loc["1994":"2016"].to_frame("cover"), {"cover": "Months of imports"}, "number", 1)),
            tab("Debt", chart("bar", "Government debt of Russia, percentage of GDP", debt_ratio.loc["1992":"2016"].to_frame("debt"), {"debt": "Government debt"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    change = rouble.pct_change()
    crisis = economics.get_sovereign_debt_crisis(countries="Russia")
    crisis.index = crisis.index.astype(str)
    rate_steps = policy[policy.diff() != 0]
    facts = {
        "rouble days": {d: rouble[d] for d in ("1995-07-06", "1997-12-31", "1998-01-05", "1998-08-14", "1998-08-17", "1998-08-18", "1998-08-25", "1998-08-28", "1998-09-01", "1998-09-02", "1998-09-03", "1998-09-08", "1998-09-14", "1998-09-18", "1998-12-31", "1999-12-30")},
        "value lost 14 Aug to 31 Dec 1998": 1 - rouble["1998-08-14"] / rouble["1998-12-31"],
        "cents": (100 / rouble["1998-08-14"], 100 / rouble["1998-12-31"]),
        "dollar up": rouble["1998-12-31"] / rouble["1998-08-14"],
        "value lost to 8 Sep": 1 - rouble["1998-08-14"] / rouble["1998-09-08"],
        "value lost to end 1999": 1 - rouble["1998-08-14"] / rouble["1999-12-30"],
        "1998 before": rouble["1998-08-14"] / rouble["1997-12-31"] - 1,
        "largest daily move before 17 Aug 1998 in 1998": change.loc["1998-01-06":"1998-08-14"].abs().max(),
        "17 Aug move": change["1998-08-17"],
        "1998 max": (rouble.loc["1998-01-05":"1998-12-31"].idxmax(), rouble.loc["1998-01-05":"1998-12-31"].max()),
        "brent": {m: brent[m] for m in ("1996-12", "1997-01", "1997-10", "1997-12", "1998-06", "1998-08", "1998-12", "1999-02", "1999-12", "2014-06", "2016-01", "2016-12")},
        "brent falls": (brent["1998-08"] / brent["1997-01"] - 1, brent["1998-08"] / brent["1997-10"] - 1, brent["1998-12"] / brent["1997-01"] - 1, brent["2016-01"] / brent["2014-06"] - 1),
        "brent 1997 avg, 1998 avg": (brent.loc["1997-01":"1997-12"].mean(), brent.loc["1998-01":"1998-12"].mean()),
        "basket Aug 1998, low": (basket.loc["1998-08"].round(1).to_dict(), basket.min().round(1).to_dict(), basket.idxmin().to_dict()),
        "rate steps": rate_steps.loc["1997-06-01":"1999-12-31"].to_dict(),
        "rate steps 2014": rate_steps.loc["2014-01-01":"2016-12-31"].to_dict(),
        "shares": shares.round(1).to_dict(),
        "shares Oct 1997 to Aug 1998": shares["1998-08"] / shares["1997-10"] - 1,
        "debt ratio": debt_ratio.loc["1995":"2016"].round(4).to_dict(),
        "debt roubles 1997, 1998, times": (debt["1997"], debt["1998"], debt["1998"] / debt["1997"]),
        "gdp 1997, 1998, change": (gdp["1997"], gdp["1998"], gdp["1998"] / gdp["1997"] - 1),
        "reserves": (reserves.loc["1993":"2001"] / 1e9).round(2).to_dict(),
        "reserves 2013, 2014, 2016": (reserves["2013"] / 1e9, reserves["2014"] / 1e9, reserves["2016"] / 1e9, reserves["2016"] / reserves["2013"] - 1),
        "inflation": inflation.loc["1995":"2003"].round(4).to_dict(),
        "inflation 2014-2016": inflation.loc["2013":"2016"].round(4).to_dict(),
        "growth": growth.loc["1995":"2003"].round(4).to_dict(),
        "output 2000 against 1997": output["2000"] / output["1997"] - 1,
        "current account": current_account.loc["1995":"2003"].round(4).to_dict(),
        "pair": pair.loc[["2014-12", "2015-01", "2016-01", "2016-12"]].round(1).to_dict(),
        "pair min": (pair.idxmin().to_dict(), pair.min().round(1).to_dict()),
        "monthly rouble 2014-06, 2016-01, 2016-12": (monthly_rouble["2014-06"], monthly_rouble["2016-01"], monthly_rouble["2016-12"]),
        "cover": cover.loc["1994":"2016"].round(1).to_dict(),
        "rouble 2013, max, 2025": (rouble_to_2025["2013-12-31"], rouble_to_2025.idxmax(), rouble_to_2025.max(), rouble_to_2025["2025-12-31"], month_end.iloc[-1]),
        "sovereign debt crisis years": [y for y, v in crisis["Russia"].items() if v == 1],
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

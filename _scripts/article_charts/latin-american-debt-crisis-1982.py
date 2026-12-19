"""The charts of /articles/latin-american-debt-crisis-1982.

Writes assets/data/article-charts/latin-american-debt-crisis-1982.json and nothing else.
The Global Macro Database, the BIS, the OECD and the World Bank come through the Finance
Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/latin-american-debt-crisis-1982.py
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

SLUG = "latin-american-debt-crisis-1982"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD_SOURCE = "Global Macro Database"
BIS_FX_SOURCE = "Bank for International Settlements, bilateral exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
OECD_SOURCE = "OECD, short-term interest rates and consumer prices"
WORLD_BANK_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"

# the 18 Spanish- and Portuguese-speaking republics of Latin America, without Cuba
COUNTRIES = [
    "Mexico", "Guatemala", "Honduras", "El Salvador", "Nicaragua", "Costa Rica", "Panama",
    "Dominican Republic", "Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Ecuador",
    "Paraguay", "Peru", "Uruguay", "Venezuela",
]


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
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

    # 1. the defaults and the settlements, and the peso
    crisis = text_index(economics.get_sovereign_debt_crisis(countries=COUNTRIES)).astype(float)
    default_year, settlement_year = {}, {}
    for country in COUNTRIES:
        marked = [int(year) for year in crisis.index if crisis.loc[year, country] == 1]
        first = [year for year in marked if 1978 <= year <= 1983]
        last = [year for year in marked if 1984 <= year <= 1996]
        if first:
            default_year[country] = first[0]
            settlement_year[country] = last[-1]
    years = [str(year) for year in range(1975, 1997)]
    counts = pd.DataFrame(
        {
            "defaults": [sum(1 for y in default_year.values() if str(y) == year) for year in years],
            "settlements": [sum(1 for y in settlement_year.values() if str(y) == year) for year in years],
        },
        index=years,
    )
    length = pd.Series({c: settlement_year[c] - default_year[c] for c in default_year}).sort_values()

    fx = text_index(economics.get_exchange_rates(countries=["Mexico", "Brazil", "Colombia", "Chile", "Peru"], period="daily")).astype(float)
    # the BIS gives new pesos per dollar, the old peso of 1982 was a thousandth of it
    peso = (fx["Mexico"].dropna() * 1000).loc["1981-01-01":"1983-12-31"]
    out["lad-defaults"] = {
        "type": "tabs",
        "title": "Sovereign defaults in Latin America",
        "subtitle": "Number of governments among 18 Latin American countries that defaulted on their debt per year, and that settled it, 1975 to 1996; and Mexican pesos per US dollar, daily, 2 January 1981 to 30 December 1983",
        "note": [
            "The 18 countries are Mexico, the six of Central America, the Dominican Republic and the ten Spanish- and Portuguese-speaking countries of South America. The database marks a year in which a government defaulted or restructured its debt. For the 15 countries marked between 1978 and 1983 I count that year as the default and the last marked year up to 1996 as the settlement. Colombia, Guatemala and El Salvador are not marked in these years.",
            "The settlement years match the agreements that replaced the bank loans, for example Mexico in 1990, Argentina in 1993 and Brazil in 1994. Argentina is marked a third time, in 1989, which I leave out.",
            "The peso is the official rate the BIS records, in the pesos of the time. From September to December 1982 it shows the controlled rate of 70 per dollar, while pesos changed hands for more outside the banks.",
        ],
        "source": f"{GMD_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("Defaults and settlements", chart("bar", "Governments that defaulted and that settled", counts, {"defaults": "Defaults", "settlements": "Settlements"}, "plain", 0, stack=True)),
            tab("Peso per dollar", chart("line", "Mexican pesos per US dollar", pd.DataFrame({"peso": peso}), {"peso": "Pesos per dollar"}, "number", 1, area=True)),
        ],
    }

    # 2. the dollar interest rate and the export prices
    rate = text_index(economics.get_short_term_interest_rate(countries=["United States"]))["United States"].astype(float)
    cpi = text_index(economics.get_consumer_price_index(countries=["United States"]))["United States"].astype(float)
    us_inflation = cpi.pct_change(12)
    rates = pd.DataFrame({"rate": rate, "real": rate - us_inflation}).loc["1975-01":"1986-12"]
    commodities = text_index(economics.get_commodity_prices()).astype(float)
    exports = commodities[["Crude oil average", "Copper", "Coffee Arabica"]]
    exports = (exports / exports.loc["1980-01":"1980-12"].mean() * 100).loc["1975-01":"1986-12"]
    out["lad-rates"] = {
        "type": "tabs",
        "title": "Dollar interest rate and export prices",
        "subtitle": "US 3-month interest rate, monthly average, January 1975 to December 1986, and the same rate less consumer price inflation over the past twelve months; and the dollar prices of crude oil, copper and arabica coffee, average of 1980 = 100",
        "note": [
            "The loans were priced on the London interbank rate for dollars, which is not in these sources. The US 3-month rate moved closely with it.",
            "The rate after inflation subtracts the rise of US consumer prices over the previous twelve months. A borrower in Latin America paid with export earnings, so for them the fall of export prices in the second tab came on top of it.",
            "Commodity prices are monthly averages in current dollars. Crude oil is the average of Brent, Dubai and West Texas Intermediate.",
        ],
        "source": f"{OECD_SOURCE}; {WORLD_BANK_SOURCE}",
        "tabs": [
            tab("Dollar interest rate", chart("line", "US 3-month interest rate", rates, {"rate": "3-month rate", "real": "After inflation"}, "percent", 4)),
            tab("Export prices", chart("line", "Commodity prices, 1980 = 100", exports, {"Crude oil average": "Crude oil", "Copper": "Copper", "Coffee Arabica": "Coffee"}, "number", 1)),
        ],
    }

    # 3. government debt and the current account
    debt = text_index(economics.get_government_debt_to_gdp_ratio(countries=COUNTRIES)).astype(float)
    median_debt = pd.DataFrame({"median": debt.median(axis=1)}).loc["1975":"1996"]
    current = text_index(economics.get_current_account_balance_to_gdp_ratio(countries=COUNTRIES)).astype(float)
    out["lad-debt"] = {
        "type": "tabs",
        "title": "Government debt and the current account",
        "subtitle": "Government debt as a share of GDP, yearly, 1975 to 1996, median of 18 Latin American countries and three of them; and the current account balance as a share of GDP, 1979 to 1990",
        "note": [
            "Government debt is the database's consolidated series, which takes the widest definition of government it has for each country. It counts debt in pesos and in dollars together, so a devaluation raises the ratio without any new borrowing.",
            "The median is the middle of the 18 countries in each year. It keeps Nicaragua, where the ratio passed 1,900% in 1990, and Bolivia from deciding the figure.",
            "A current account surplus means a country earned more abroad than it spent there. Mexico's series starts in 1979.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Median of 18 countries", chart("line", "Government debt to GDP, median", median_debt, {"median": "Median of 18 countries"}, "percent", 4, area=True)),
            tab("Mexico, Argentina and Chile", chart("line", "Government debt to GDP", debt.loc["1975":"1996"], {"Mexico": "Mexico", "Argentina": "Argentina", "Chile": "Chile"}, "percent", 4)),
            tab("Current account", chart("line", "Current account balance to GDP", current.loc["1979":"1990"], {"Mexico": "Mexico", "Brazil": "Brazil", "Chile": "Chile"}, "percent", 4)),
        ],
    }

    # 4. income per person
    income = text_index(economics.get_real_gross_domestic_product_per_capita(countries=COUNTRIES)).astype(float)
    # Venezuela's series is in the bolívar after its redenominations and rounds to zero
    with_data = [c for c in COUNTRIES if c != "Venezuela"]
    indexed = income[with_data] / income.loc["1980", with_data] * 100
    median_income = pd.DataFrame({"median": indexed.median(axis=1)}).loc["1975":"2000"]
    # where it stands: the same series to the latest complete year
    long_income = pd.DataFrame({"median": indexed.median(axis=1), "Mexico": indexed["Mexico"]}).loc["1975":"2025"]
    out["lad-income"] = {
        "type": "tabs",
        "title": "Real GDP per person in Latin America",
        "subtitle": "Real GDP per person, yearly, 1975 to 2000, 1980 = 100, median of 17 Latin American countries, the three largest debtors, and Chile, Peru and Colombia; and the median and Mexico from 1975 to 2025",
        "note": [
            "Real GDP per person is the output of a country after inflation divided by its population, in its own currency. The database gives Venezuela in the bolívar after its redenominations, which leaves the older years too small to use, so the median is of 17 countries.",
            "The median is the middle country of each year and not always the same one. Colombia is the one country in the fourth tab that did not default.",
            "The second tab runs the same series to 2025, the latest year in the database. The figures of the last years are first estimates and may still be revised.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Median, 1975 to 2000", chart("line", "Real GDP per person, median, 1980 = 100", median_income, {"median": "Median of 17 countries"}, "number", 1)),
            tab("Median, 1975 to 2025", chart("line", "Real GDP per person, 1980 = 100", long_income, {"median": "Median of 17 countries", "Mexico": "Mexico"}, "number", 1)),
            tab("Mexico, Brazil and Argentina", chart("line", "Real GDP per person, 1980 = 100", indexed.loc["1975":"2000"], {"Mexico": "Mexico", "Brazil": "Brazil", "Argentina": "Argentina"}, "number", 1)),
            tab("Chile, Peru and Colombia", chart("line", "Real GDP per person, 1980 = 100", indexed.loc["1975":"2000"], {"Chile": "Chile", "Peru": "Peru", "Colombia": "Colombia"}, "number", 1)),
        ],
    }

    # 5. then and now: the dollar rate rises of 2022 and 2023
    policy = text_index(economics.get_central_bank_policy_rate(countries=["United States", "Brazil", "Mexico", "Chile", "Colombia", "Peru"], period="monthly")).astype(float)
    recent_fx = fx[["Mexico", "Brazil", "Colombia", "Chile", "Peru"]].ffill().loc["2021-12-31":"2023-12-29"]
    recent_fx = recent_fx / recent_fx.iloc[0] * 100
    recent_income = income[with_data] / income.loc["2019", with_data] * 100
    recent = pd.DataFrame({"median": recent_income.median(axis=1), "Mexico": recent_income["Mexico"], "Brazil": recent_income["Brazil"]}).loc["2015":"2023"]
    out["lad-2022"] = {
        "type": "tabs",
        "title": "Latin America in the dollar rate rises of 2022 and 2023",
        "subtitle": "Central bank policy rates of the United States, Brazil and Mexico, end of month, January 2019 to December 2023; pesos and reais per US dollar, daily, 31 December 2021 = 100, to 29 December 2023; and real GDP per person, yearly, 2015 to 2023, 2019 = 100",
        "note": [
            "The policy rate of the United States is the middle of the Federal Reserve's target range, which went from 0% to 0.25% before 17 March 2022 to 5.25% to 5.5% on 26 July 2023.",
            "In the second tab a line below 100 means that the currency bought more dollars than at the end of 2021.",
            "The median of real GDP per person is of the same 17 countries as in the chart of 1975 to 2000. The fall of 2020 is the pandemic.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {BIS_FX_SOURCE}; {GMD_SOURCE}",
        "tabs": [
            tab("Policy rates", chart("line", "Central bank policy rates", policy.loc["2019-01":"2023-12"], {"United States": "United States", "Brazil": "Brazil", "Mexico": "Mexico"}, "percent", 4)),
            tab("Currencies", chart("line", "Currency per US dollar, 31 December 2021 = 100", recent_fx, {"Mexico": "Mexican peso", "Brazil": "Brazilian real", "Colombia": "Colombian peso"}, "number", 1)),
            tab("Income per person", chart("line", "Real GDP per person, 2019 = 100", recent, {"median": "Median of 17 countries", "Mexico": "Mexico", "Brazil": "Brazil"}, "number", 1)),
        ],
    }

    # the numbers the text uses
    above = lambda s, level: [y for y in s.index if s[y] >= level]
    peso_all = fx["Mexico"].dropna() * 1000
    oil = commodities["Crude oil average"]
    facts = {
        "defaults": default_year,
        "settlements": settlement_year,
        "counts": counts.T.to_dict(),
        "defaults 1978-1983": len(default_year),
        "defaults 1981-1983": sum(1 for y in default_year.values() if 1981 <= y <= 1983),
        "defaults 1982 and 1983": sum(1 for y in default_year.values() if y in (1982, 1983)),
        "not marked": [c for c in COUNTRIES if c not in default_year],
        "years to settlement": length.to_dict(),
        "years to settlement median/mean/min/max": (length.median(), round(length.mean(), 1), length.min(), length.max()),
        "peso": {d: round(peso_all[d], 2) for d in ("1981-01-02", "1981-12-31", "1982-02-17", "1982-02-26", "1982-08-05", "1982-08-19", "1982-12-31", "1983-12-30") if d in peso_all.index},
        "peso around 12 Aug 1982": peso_all.loc["1982-08-02":"1982-09-03"].round(2).to_dict(),
        "peso around Feb 1982": peso_all.loc["1982-02-12":"1982-03-02"].round(2).to_dict(),
        "peso around Dec 1982": peso_all.loc["1982-12-15":"1982-12-24"].round(2).to_dict(),
        "peso end 1982 / end 1981": peso_all.loc[:"1982-12-31"].iloc[-1] / peso_all.loc[:"1981-12-31"].iloc[-1],
        "rate": {m: round(rate[m], 4) for m in ("1976-12", "1977-01", "1978-12", "1979-09", "1980-03", "1980-12", "1981-06", "1982-07", "1982-12")},
        "rate max": (rates["rate"].idxmax(), rates["rate"].max()),
        "rate low 1975-1978": (rates["rate"].loc["1975-01":"1978-12"].idxmin(), rates["rate"].loc["1975-01":"1978-12"].min()),
        "rate averages by year": {y: round(rate.loc[f"{y}-01":f"{y}-12"].mean(), 4) for y in range(1975, 1987)},
        "real rate averages by year": {y: round(rates["real"].loc[f"{y}-01":f"{y}-12"].mean(), 4) for y in range(1975, 1987)},
        "real max": (rates["real"].idxmax(), rates["real"].max()),
        "exports index yearly": {y: exports.loc[f"{y}-01":f"{y}-12"].mean().round(1).to_dict() for y in (1977, 1979, 1980, 1981, 1982, 1983, 1985, 1986)},
        "oil": {m: round(oil[m], 2) for m in ("1978-12", "1980-12", "1981-01", "1982-06", "1982-08", "1986-07")},
        "oil max 1975-1986": (oil.loc["1975-01":"1986-12"].idxmax(), oil.loc["1975-01":"1986-12"].max()),
        "copper 1980 to 1982 avg": commodities["Copper"].loc["1982-01":"1982-12"].mean() / commodities["Copper"].loc["1980-01":"1980-12"].mean() - 1,
        "coffee 1980 to 1982 avg": commodities["Coffee Arabica"].loc["1982-01":"1982-12"].mean() / commodities["Coffee Arabica"].loc["1980-01":"1980-12"].mean() - 1,
        "oil 1981 to 1982 avg": oil.loc["1982-01":"1982-12"].mean() / oil.loc["1981-01":"1981-12"].mean() - 1,
        "median debt": median_debt["median"].round(4).to_dict(),
        "median debt max": (median_debt["median"].idxmax(), median_debt["median"].max()),
        "countries above 50%": (debt.loc["1975":"1996"] > 0.5).sum(axis=1).to_dict(),
        "debt three": debt.loc["1978":"1996", ["Mexico", "Argentina", "Chile", "Brazil"]].round(3).T.to_dict(),
        "current account": current.loc["1979":"1990", ["Mexico", "Brazil", "Chile", "Argentina"]].round(4).T.to_dict(),
        "current account median": current.loc["1979":"1990"].median(axis=1).round(4).to_dict(),
        "countries with income data": len(with_data),
        "median income": median_income["median"].round(1).to_dict(),
        "median income low": (median_income["median"].loc["1980":"2000"].idxmin(), median_income["median"].loc["1980":"2000"].min()),
        "median first year at 100 after 1981": above(median_income["median"].loc["1982":"2000"], 100)[0],
        "countries below 1980 in 1990": sorted([c for c in with_data if indexed.loc["1990", c] < 100]),
        "countries below 1980 in 2000": sorted([c for c in with_data if indexed.loc["2000", c] < 100]),
        "income six": indexed.loc["1975":"2000", ["Mexico", "Brazil", "Argentina", "Chile", "Peru", "Colombia"]].round(1).T.to_dict(),
        "Mexico first year at 1981 level": [y for y in indexed.loc["1982":"2000"].index if indexed.loc[y, "Mexico"] >= indexed.loc["1981", "Mexico"]][:1],
        "Chile first year at 1981 level": [y for y in indexed.loc["1982":"2000"].index if indexed.loc[y, "Chile"] >= indexed.loc["1981", "Chile"]][:1],
        "Brazil first year at 1980 level": [y for y in indexed.loc["1981":"2000"].index if indexed.loc[y, "Brazil"] >= 100][:3],
        "Argentina first year at 1980 level": [y for y in indexed.loc["1981":"2000"].index if indexed.loc[y, "Argentina"] >= 100][:1],
        "policy": policy.loc[["2021-02", "2021-03", "2021-05", "2021-06", "2021-12", "2022-02", "2022-03", "2022-08", "2023-07", "2023-12"]].round(4).T.to_dict(),
        "policy max": policy.loc["2019-01":"2023-12"].max().to_dict(),
        "fx end 2023": recent_fx.iloc[-1].round(1).to_dict(),
        "fx high": {c: (recent_fx[c].idxmax(), round(recent_fx[c].max(), 1)) for c in recent_fx.columns},
        "recent income": recent.round(1).T.to_dict(),
        "long income": long_income.loc["1990":"2025"].round(1).T.to_dict(),
        "median first year at 1981 level": [y for y in long_income.index if y > "1981" and long_income.loc[y, "median"] >= long_income.loc["1981", "median"]][:1],
        "recent income 2023 below 2021": sorted([c for c in with_data if recent_income.loc["2023", c] < recent_income.loc["2021", c]]),
        "marked 2021-2023": {y: [c for c in COUNTRIES if crisis.loc[y, c] == 1] for y in ("2020", "2021", "2022", "2023")},
        "points": (len(counts), len(peso), len(rates), len(exports), len(median_debt), len(median_income), len(recent_fx)),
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

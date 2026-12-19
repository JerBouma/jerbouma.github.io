"""The charts of /articles/asian-financial-crisis-1997.

Writes assets/data/article-charts/asian-financial-crisis-1997.json and nothing else.
Every series (BIS, World Bank, Global Macro Database) comes through the Finance Toolkit
without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/asian-financial-crisis-1997.py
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

SLUG = "asian-financial-crisis-1997"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FIVE = ["Thailand", "Indonesia", "South Korea", "Malaysia", "Philippines"]
THREE = ["Thailand", "Indonesia", "South Korea"]
CURRENCY = {
    "Thailand": "Thai baht",
    "Indonesia": "Indonesian rupiah",
    "South Korea": "Korean won",
    "Malaysia": "Malaysian ringgit",
    "Philippines": "Philippine peso",
}
COUNTRY = {country: country for country in FIVE}
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_CREDIT_SOURCE = "Bank for International Settlements, credit to the non-financial sector"
WB_RESERVES_SOURCE = "World Bank, total reserves in months of imports (from the IMF's International Financial Statistics)"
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


def text_index(frame):
    frame.index = frame.index.astype(str)
    return frame


def pick(names, columns) -> dict:
    return {column: names[column] for column in columns}


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1985-01-01", end_date="2016-12-31")

    # the BIS quotes each currency per dollar, so its inverse is the dollar value of the currency
    rates = text_index(economics.get_exchange_rates(period="daily"))[FIVE]

    # 1. the dollar value of the five currencies with 1 July 1997, the last day of the baht's peg, at 100
    quotes = rates.loc["1996-01-02":"1998-12-31"].dropna(how="all").ffill()
    value = 1 / quotes
    value = value / value.loc["1997-07-01"] * 100
    six_months = value.loc["1997-07-01":"1997-12-31"]

    # where the currencies stand: the same dollar value at the end of each month up to December 2025
    recent = text_index(Economics(start_date="1996-01-01", end_date="2025-12-31").get_exchange_rates(period="daily"))[FIVE]
    long_value = 1 / recent.loc["1996-01-02":"2025-12-31"].dropna(how="all").ffill()
    long_value = long_value / long_value.loc["1997-07-01"] * 100
    monthly = long_value.groupby(long_value.index.str[:7]).last()
    out["afc-currencies"] = {
        "type": "tabs",
        "title": "Dollar value of five Asian currencies",
        "subtitle": "Daily, 2 January 1996 to 31 December 1998 and 1 July to 31 December 1997, and monthly to December 2025, 1 July 1997 = 100",
        "note": [
            "The line is the number of dollars one unit of the currency buys, with 1 July 1997 at 100. A value of 50 means that the currency buys half the dollars of that day.",
            "On 1 July 1997 a dollar cost 24.52 baht, 2,451 rupiah, 890.0 won, 2.5235 ringgit and 26.376 pesos. On 31 December 1997 the baht stood at 52.4, the rupiah at 52.7 and the won at 52.5.",
            "Days without a quote in one of the currencies carry the previous quote. The tab 1996 to 2025 shows the last trading day of each month.",
            "On 31 December 2025 a dollar cost 31.67 baht, 16,716 rupiah and 1,444 won, which puts the baht at 77.4, the won at 61.6 and the rupiah at 14.7.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("Baht, rupiah and won", chart("line", "Dollar value of the baht, the rupiah and the won", value, pick(CURRENCY, THREE), "number", 1)),
            tab("July to December 1997", chart("line", "Dollar value of the baht, the rupiah and the won", six_months, pick(CURRENCY, THREE), "number", 1)),
            tab("Ringgit and peso", chart("line", "Dollar value of the ringgit and the peso", value, pick(CURRENCY, ["Malaysia", "Philippines"]), "number", 1)),
            tab("1996 to 2025", chart("line", "Dollar value of the baht, the rupiah and the won, monthly, 1996 to 2025", monthly, pick(CURRENCY, THREE), "number", 1)),
        ],
    }

    # 2. before the float: the current account, credit and the reserves
    current_account = text_index(economics.get_current_account_balance_to_gdp_ratio(countries=FIVE))[FIVE]
    credit = text_index(economics.get_credit_to_gdp_ratio(countries=THREE))[THREE]
    import_cover = text_index(economics.get_reserves_import_cover(countries=FIVE))[FIVE]
    reserves = text_index(economics.get_foreign_exchange_reserves(countries=FIVE))[FIVE]
    investment = text_index(economics.get_investment_to_gdp_ratio(countries=FIVE))[FIVE]
    out["afc-before"] = {
        "type": "tabs",
        "title": "Current account, credit and reserves before the crisis",
        "subtitle": "Thailand, Indonesia and South Korea: current account, share of GDP, yearly, 1990 to 1997; credit to the private non-financial sector, share of GDP, quarterly, first quarter of 1990 to second quarter of 1997; and total reserves at the end of each year in months of imports, 1990 to 1997",
        "note": [
            "The current account is a country's balance with the rest of the world on trade and income. Below zero is a deficit, which has to be financed with money from abroad.",
            "Credit is what banks and other lenders, at home and abroad, have lent to companies and households, set against the GDP of the last four quarters. For Thailand it was 112.7% in the first quarter of 1990 and 220.5% in the second quarter of 1997.",
            "Reserves are the total on the last day of the year. Dollars that a central bank has already sold for later delivery are still counted, so the figure for Thailand at the end of 1996 overstates what was free to use in 1997.",
        ],
        "source": f"{GMD_SOURCE}; {BIS_CREDIT_SOURCE}; {WB_RESERVES_SOURCE}",
        "tabs": [
            tab("Current account", chart("line", "Current account", current_account.loc["1990":"1997"], pick(COUNTRY, THREE), "percent", 4)),
            tab("Credit", chart("line", "Credit to the private non-financial sector", credit.loc["1990Q1":"1997Q2"], pick(COUNTRY, THREE), "percent", 4)),
            tab("Months of imports", chart("line", "Reserves in months of imports", import_cover.loc["1990":"1997"], pick(COUNTRY, THREE), "number", 1)),
        ],
    }

    # 3. how the Global Macro Database dates the crises
    currency_crises = text_index(economics.get_currency_crisis())
    banking_crises = text_index(economics.get_banking_crisis())
    counts = pd.DataFrame(
        {
            "five": currency_crises[FIVE].sum(axis=1),
            "others": currency_crises.drop(columns=FIVE).sum(axis=1),
            "bank_five": banking_crises[FIVE].sum(axis=1),
            "bank_others": banking_crises.drop(columns=FIVE).sum(axis=1),
        }
    ).loc["1990":"2005"]
    out["afc-crises"] = {
        "type": "tabs",
        "title": "Countries in a currency crisis and in a banking crisis",
        "subtitle": "Number of countries with a crisis year, yearly, 1990 to 2005, with Thailand, Indonesia, South Korea, Malaysia and the Philippines counted apart",
        "note": [
            "The database marks each year as a crisis year or not, in the style of Reinhart and Rogoff, who count a currency crash when a currency loses 15% or more against the dollar over a year.",
            "All five currencies began to fall in 1997 and the database puts the currency crisis of each in 1998. It puts the banking crisis in 1997 for Thailand, South Korea, Malaysia and the Philippines and in 1998 for Indonesia.",
            "A yearly marker says nothing about the month a crisis began or how deep it was.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Currency crises", chart("bar", "Countries in a currency crisis", counts, {"five": "The five Asian countries", "others": "Other countries"}, "plain", 0, stack=True)),
            tab("Banking crises", chart("bar", "Countries in a banking crisis", counts, {"bank_five": "The five Asian countries", "bank_others": "Other countries"}, "plain", 0, stack=True)),
        ],
    }

    # 4. output: yearly growth and the level of real GDP
    real_gdp = text_index(economics.get_gross_domestic_product(countries=FIVE, inflation_adjusted=True))[FIVE]
    growth = real_gdp.pct_change()
    level = real_gdp / real_gdp.loc["1996"] * 100
    inflation = text_index(economics.get_inflation_rate(countries=FIVE, period="monthly"))[FIVE]
    out["afc-output"] = {
        "type": "tabs",
        "title": "Real GDP of five Asian countries",
        "subtitle": "Change on the previous year, 1996 to 1999; and the level of real GDP, yearly, 1996 to 2004, 1996 = 100",
        "note": [
            "Growth is the change of GDP at constant prices on the year before. In 1998 it was -13.1% in Indonesia, -7.6% in Thailand, -7.4% in Malaysia, -4.9% in South Korea and -0.5% in the Philippines.",
            "The level takes 1996, the last full year before the baht floated, as 100. Thailand's economy had already shrunk 2.8% in 1997.",
            "Consumer prices in Indonesia were 85.6% higher in September 1998 than a year before. In the other four countries inflation stayed below 11% from 1997 to 1999.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Thailand, Indonesia, Korea", chart("bar", "Real GDP, change on the previous year", growth.loc["1996":"1999"], pick(COUNTRY, THREE), "percent", 4)),
            tab("Malaysia, Philippines", chart("bar", "Real GDP, change on the previous year", growth.loc["1996":"1999"], pick(COUNTRY, ["Malaysia", "Philippines"]), "percent", 4)),
            tab("Level of output", chart("line", "Real GDP", level.loc["1996":"2004"], pick(COUNTRY, THREE), "number", 1)),
        ],
    }

    # 5. the adjustment: deficits become surpluses and investment falls
    out["afc-adjustment"] = {
        "type": "tabs",
        "title": "Current account, investment and reserves after the crisis",
        "subtitle": "Thailand, Indonesia and South Korea: current account, share of GDP, yearly, 1994 to 2001; investment, share of GDP, 1994 to 2001; and total reserves at the end of each year in months of imports, 1994 to 2001",
        "note": [
            "Investment is gross capital formation: what companies, households and the government spend on buildings, machines and stocks, as a share of GDP.",
            "A current account surplus as a share of GDP also rises when GDP in dollars falls, which it did in all three countries in 1998.",
        ],
        "source": f"{GMD_SOURCE}; {WB_RESERVES_SOURCE}",
        "tabs": [
            tab("Current account", chart("line", "Current account", current_account.loc["1994":"2001"], pick(COUNTRY, THREE), "percent", 4)),
            tab("Investment", chart("line", "Investment", investment.loc["1994":"2001"], pick(COUNTRY, THREE), "percent", 4)),
            tab("Months of imports", chart("line", "Reserves in months of imports", import_cover.loc["1994":"2001"], pick(COUNTRY, THREE), "number", 1)),
        ],
    }

    # 6. then and now: the dollar's rise of May 2013 to December 2015
    def path(series, day_zero, after):
        """The dollar value of a currency from day 0 to `after` trading days later, day 0 = 100."""
        series = series.dropna()
        position = list(series.index).index(day_zero)
        part = series.iloc[position : position + after + 1]
        return pd.Series((series.loc[day_zero] / part * 100).to_numpy(), index=range(0, len(part)))

    later = rates.loc["2013-05-22":"2015-12-31"]
    days_2013 = {country: len(later[country].dropna()) - 1 for country in FIVE}
    paths = {
        country: pd.DataFrame(
            {
                "1997": path(rates[country], "1997-07-01", days_2013[country]),
                "2013": path(rates[country], "2013-05-22", days_2013[country]),
            }
        )
        for country in ("Indonesia", "Thailand", "Malaysia")
    }
    out["afc-then-now"] = {
        "type": "tabs",
        "title": "Dollar value of the rupiah, the baht and the ringgit after 1 July 1997 and after 22 May 2013",
        "subtitle": "Daily, from 1 July 1997 and from 22 May 2013 to 31 December 2015, by trading day, day 0 = 100; and real GDP, change on the previous year, 2012 to 2015",
        "note": [
            "Day 0 is 1 July 1997, the last day of the baht's peg, and 22 May 2013. The line of 2013 ends on 31 December 2015 and the line of 1997 is cut at the same number of trading days.",
            "The lowest value of the line of 2013 is 66.2 for the rupiah on 24 September 2015, 67.9 for the ringgit on 29 September 2015 and 81.4 for the baht on 2 October 2015.",
        ],
        "source": f"{BIS_FX_SOURCE}; {GMD_SOURCE}",
        "tabs": [
            tab("Rupiah", chart("line", "Dollar value of the rupiah", paths["Indonesia"], {"1997": "From 1 July 1997", "2013": "From 22 May 2013"}, "number", 1, xname="Trading days from day 0")),
            tab("Ringgit", chart("line", "Dollar value of the ringgit", paths["Malaysia"], {"1997": "From 1 July 1997", "2013": "From 22 May 2013"}, "number", 1, xname="Trading days from day 0")),
            tab("Baht", chart("line", "Dollar value of the baht", paths["Thailand"], {"1997": "From 1 July 1997", "2013": "From 22 May 2013"}, "number", 1, xname="Trading days from day 0")),
            tab("GDP growth", chart("bar", "Real GDP, change on the previous year", growth.loc["2012":"2015"], pick(COUNTRY, ["Indonesia", "Malaysia", "Thailand"]), "percent", 4)),
        ],
    }

    # the numbers the text uses
    days = list(value.index)
    day_zero = days.index("1997-07-01")
    after = value.iloc[day_zero:]
    thresholds = {}
    for country in FIVE:
        thresholds[country] = {}
        for level_ in (90, 80, 70, 50):
            hit = after[country][after[country] <= level_]
            thresholds[country][level_] = (hit.index[0], days.index(hit.index[0]) - day_zero) if len(hit) else None
    change = rates.loc["1997-01-01":"1998-12-31"].pct_change()
    value_2013 = 1 / later.ffill()
    value_2013 = value_2013 / value_2013.loc["2013-05-22"] * 100
    facts = {
        "quotes": quotes.loc[["1997-06-30", "1997-07-01", "1997-07-02", "1997-10-31", "1997-12-31", "1998-01-12", "1998-06-17", "1998-09-01", "1998-09-02", "1998-12-31"]].round(4).T.to_dict(),
        "range 1996-01 to 1997-06-30": rates.loc["1996-01-01":"1997-06-30"].agg(["min", "max"]).to_dict(),
        "value": value.loc[["1997-07-02", "1997-08-29", "1997-10-31", "1997-11-28", "1997-12-31", "1998-06-30", "1998-12-31"]].round(1).T.to_dict(),
        "value low": {c: (value[c].idxmin(), round(value[c].min(), 1)) for c in FIVE},
        "value 2025-12-31": long_value.loc["2025-12-31"].round(1).to_dict(),
        "quotes 2025-12-31": recent.loc["2025-12-31"].round(4).to_dict(),
        "thresholds (day, trading days from 1 July 1997)": thresholds,
        "trading days 1 July to 31 Dec 1997": days.index("1997-12-31") - day_zero,
        "largest daily rises of the dollar": {c: change[c].nlargest(2).round(4).to_dict() for c in FIVE},
        "ringgit after Sept 1998": (rates["Malaysia"].loc["1998-09-02":"2005-07-20"].min(), rates["Malaysia"].loc["1998-09-02":"2005-07-20"].max()),
        "current account": current_account.loc["1990":"2001"].round(4).to_dict(),
        "current account avg 1990-96": current_account.loc["1990":"1996"].mean().round(4).to_dict(),
        "credit": credit.loc[["1990Q1", "1996Q4", "1997Q2", "1997Q4"]].round(4).to_dict(),
        "import cover": import_cover.loc["1990":"2001"].round(2).to_dict(),
        "reserves $m": reserves.loc["1995":"2001"].round(0).to_dict(),
        "investment": investment.loc["1994":"2001"].round(4).to_dict(),
        "investment avg 1990-96": investment.loc["1990":"1996"].mean().round(4).to_dict(),
        "growth": growth.loc["1990":"2004"].round(4).to_dict(),
        "growth avg 1990-96": growth.loc["1990":"1996"].mean().round(4).to_dict(),
        "level 1996=100": level.loc["1996":"2004"].round(1).to_dict(),
        "inflation max 1997-1999": {c: (inflation[c].loc["1997":"1999"].idxmax(), round(inflation[c].loc["1997":"1999"].max(), 4)) for c in FIVE},
        "crisis counts": counts.T.to_dict(),
        "countries with a record 1998": (int(currency_crises.loc["1998"].notna().sum()), int(banking_crises.loc["1998"].notna().sum())),
        "currency crisis years of the five": {c: list(currency_crises[c][currency_crises[c] == 1].loc["1990":"2005"].index) for c in FIVE},
        "banking crisis years of the five": {c: list(banking_crises[c][banking_crises[c] == 1].loc["1990":"2005"].index) for c in FIVE},
        "currency crises 1998": [c for c in currency_crises.columns if currency_crises.loc["1998", c] == 1],
        "2013 quotes": later.ffill().loc[["2013-05-22", "2015-12-31"]].round(4).T.to_dict(),
        "2013 value": value_2013.loc[["2013-12-31", "2014-12-31", "2015-12-31"]].round(1).T.to_dict(),
        "2013 value low": {c: (value_2013[c].idxmin(), round(value_2013[c].min(), 1)) for c in FIVE},
        "2013 trading days": days_2013,
        "paths end": {c: (paths[c].iloc[-1].round(1).to_dict(), paths[c].min().round(1).to_dict(), paths[c]["1997"].idxmin()) for c in paths},
        "growth 2012-2015": growth.loc["2012":"2015"].round(4).to_dict(),
        "growth avg 2013-2015": growth.loc["2013":"2015"].mean().round(4).to_dict(),
        "current account 2012-2015": current_account.loc["2012":"2015"].round(4).to_dict(),
        "import cover 2012-2015": import_cover.loc["2012":"2015"].round(2).to_dict(),
        "reserves 2012-2015 $m": reserves.loc["2012":"2015"].round(0).to_dict(),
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

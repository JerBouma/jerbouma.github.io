"""The charts of /articles/britain-leaves-gold-standard-1931.

Writes assets/data/article-charts/britain-leaves-gold-standard-1931.json and nothing else.
Every series (Bank of England, Global Macro Database, BIS, OECD) comes through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/britain-leaves-gold-standard-1931.py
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

SLUG = "britain-leaves-gold-standard-1931"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD_SOURCE = "Global Macro Database"
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
OECD_CPI_SOURCE = "OECD, consumer price indices"

# the fixed conversion rates of 1 January 1999, in which the older currencies are given
MARKS_PER_EURO = 1.95583
LIRE_PER_EURO = 1936.27

REAL_GDP = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"
LEFT_IN_1931 = ["United Kingdom", "Sweden", "Norway", "Denmark", "Finland"]
GOLD_BLOC = ["France", "Netherlands", "Belgium", "Switzerland"]

LIRA_LAST_DAY = "1992-09-11"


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


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

    millennium = economics.get_millennium_of_macroeconomic_data()
    millennium.index = millennium.index.astype(str)

    # 1. the pound in dollars and in French francs, which stayed on gold until 1936
    rates = economics.get_exchange_rates(period="yearly")
    rates.index = rates.index.astype(str)
    dollars = millennium["$/£ exchange rate"]
    # the database gives each currency per dollar, so francs per pound is the ratio of the two
    francs = rates["France"] / rates["United Kingdom"]
    pound = pd.DataFrame({"dollars": dollars, "francs": francs, "basket": millennium["Nominal ERI"]}).loc["1925":"1938"]
    indexed = pound / pound.loc["1930"] * 100
    # where it stands: dollars per pound up to the latest complete year, from the same yearly exchange rates
    recent = Economics(start_date="1900-01-01", end_date="2025-12-31").get_exchange_rates(period="yearly")
    recent.index = recent.index.astype(str)
    since_1925 = (1 / recent["United Kingdom"].astype(float)).loc["1925":"2025"].to_frame("dollars")
    out["gs31-pound"] = {
        "type": "tabs",
        "title": "The pound in dollars and in French francs",
        "subtitle": "US dollars per pound, yearly average, 1925 to 1938 and 1925 to 2025; the pound in dollars and in French francs, 1930 = 100; and the pound against a basket of currencies, 1930 = 100",
        "note": [
            "Each point is the average of a year. The pound left gold on 21 September 1931, so 1931 mixes almost nine months at $4.86 with three months of a floating rate, and 1932 is the first full year off gold.",
            "The franc line is francs per dollar divided by pounds per dollar in the Global Macro Database. France kept its gold parity until 1936, so until then the line is close to the price of the pound in gold. The dollar left gold in 1933.",
            "The basket is the Bank of England's index of the pound against the currencies of its trading partners.",
            "The tab from 1925 to 2025 is one over pounds per dollar in the Global Macro Database, which gives the same yearly averages as the Bank of England for 1925 to 1938.",
        ],
        "source": f"{BOE_SOURCE}; {GMD_SOURCE}, exchange rates",
        "tabs": [
            tab("1925 to 1938", chart("line", "US dollars per pound", pound, {"dollars": "Dollars per pound"}, "ratio", 3)),
            tab("1925 to 2025", chart("line", "US dollars per pound", since_1925, {"dollars": "Dollars per pound"}, "ratio", 3)),
            tab("In dollars and francs", chart("line", "The pound in dollars and in French francs", indexed, {"dollars": "In dollars", "francs": "In French francs"}, "number", 1)),
            tab("Basket", chart("line", "The pound against a basket of currencies", indexed, {"basket": "Pound against a basket"}, "number", 1)),
        ],
    }

    # 2. what staying on gold cost: Bank Rate after inflation, unemployment, exports and the current account
    strain = pd.DataFrame(
        {
            "rate": millennium["Bank Rate (%, calendar year average)"],
            "inflation": millennium["Consumer price inflation"],
            "unemployment": millennium["Unemployment rate"],
            "current": millennium["Current account (as a % of nominal GDP)"],
            "budget": millennium["Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)"],
        }
    ).astype(float)
    strain["real"] = strain["rate"] - strain["inflation"]
    exports = millennium[["Export volumes", "Import volumes"]].astype(float).loc["1925":"1938"]
    exports = exports / exports.loc["1929"] * 100
    before = strain.loc["1925":"1931"]
    out["gs31-strain"] = {
        "type": "tabs",
        "title": "Bank Rate, unemployment and the current account of the United Kingdom",
        "subtitle": "Bank Rate (average of the year), Bank Rate minus consumer price inflation and the unemployment rate, yearly, 1925 to 1931; and the current account balance as a share of GDP, yearly, 1925 to 1938",
        "note": [
            "Bank Rate minus inflation is the average of Bank Rate over the year minus the change in consumer prices in that year. Prices fell in every year from 1926 to 1931, so the rate after inflation is higher than Bank Rate itself.",
            "A current account below zero means the country paid more abroad for goods, services and interest than it received. Export volumes fell 30.7% between 1929 and 1931, and the current account went from a surplus of 2.0% of GDP in 1929 to a deficit of 2.5% in 1931.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Rate and unemployment", chart("line", "Bank Rate, Bank Rate minus inflation and unemployment", before, {"rate": "Bank Rate", "real": "Bank Rate minus inflation", "unemployment": "Unemployment rate"}, "percent", 4)),
            tab("Current account", chart("bar", "Current account balance, share of GDP", strain.loc["1925":"1938"], {"current": "Current account"}, "percent", 4)),
        ],
    }

    # 3. prices after the fall of the pound
    prices = millennium[["Consumer price index", "Import prices", "Wholesale/producer price index"]].astype(float).loc["1925":"1938"]
    prices = prices / prices.loc["1930"] * 100
    out["gs31-prices"] = {
        "type": "tabs",
        "title": "Consumer, import and wholesale prices in the United Kingdom",
        "subtitle": "Consumer prices, import prices in pounds and wholesale prices, yearly, 1925 to 1938, 1930 = 100; and the yearly change in consumer prices",
        "note": [
            "1930 is the last full year on gold. Import prices are in pounds, so they include the effect of the lower exchange rate.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Price levels", chart("line", "Consumer, import and wholesale prices", prices, {"Consumer price index": "Consumer prices", "Import prices": "Import prices", "Wholesale/producer price index": "Wholesale prices"}, "number", 1)),
            tab("Inflation", chart("bar", "Change in consumer prices", strain.loc["1925":"1938"], {"inflation": "Consumer price inflation"}, "percent", 4)),
        ],
    }

    # 4. cheap money: Bank Rate, the long yield, mortgages, and what was built with them
    money = millennium[["Bank Rate (%, calendar year average)", "Consols / long-term government bond yields", "Mortgage rates"]].astype(float).loc["1925":"1938"]
    built = millennium[["Real investment", "Broad Money"]].astype(float).loc["1925":"1938"]
    built = built / built.loc["1931"] * 100
    out["gs31-money"] = {
        "type": "tabs",
        "title": "Interest rates, investment and money in the United Kingdom",
        "subtitle": "Bank Rate (average of the year), the yield on consols and mortgage rates, yearly, 1925 to 1938; and real investment and broad money, 1931 = 100",
        "note": [
            "Bank Rate is the average over the year: 6% from 21 September 1931, six cuts between 18 February and 30 June 1932, and 2% from then until 24 August 1939. Consols are government bonds without a redemption date, the long-term rate of the time.",
            "Real investment is fixed investment at constant prices. Broad money is notes, coin and bank deposits.",
            "Bank Rate minus inflation was 8.3% in 1931 and 2.0% in 1934. Of that fall of 6.3 percentage points, 2.0 came from the lower Bank Rate and 4.3 from prices that stopped falling.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Interest rates", chart("line", "Bank Rate, consol yield and mortgage rates", money, {"Bank Rate (%, calendar year average)": "Bank Rate", "Consols / long-term government bond yields": "Consol yield", "Mortgage rates": "Mortgage rates"}, "percent", 4)),
            tab("Investment and money", chart("line", "Real investment and broad money", built, {"Real investment": "Real investment", "Broad Money": "Broad money"}, "number", 1)),
        ],
    }

    # 5. output by the year a country left gold
    gdp = economics.get_gross_domestic_product(inflation_adjusted=True)
    gdp.index = gdp.index.astype(str)
    countries = ["United States", *LEFT_IN_1931, *GOLD_BLOC]
    gdp = gdp[countries].astype(float).loc["1925":"1938"]
    gdp = gdp / gdp.loc["1929"] * 100
    groups = pd.DataFrame({"left": gdp[LEFT_IN_1931].mean(axis=1), "gold": gdp[GOLD_BLOC].mean(axis=1), "us": gdp["United States"]})
    unemployment = economics.get_unemployment_rate(countries=["United Kingdom", "United States"], period="yearly")
    unemployment.index = unemployment.index.astype(str)
    unemployment = unemployment.astype(float).loc["1925":"1938"]
    out["gs31-output"] = {
        "type": "tabs",
        "title": "Real GDP by the year a country left gold",
        "subtitle": "Real GDP of the United Kingdom, the United States and France, yearly, 1925 to 1938, 1929 = 100; the average of five countries that left gold in 1931 and of four that stayed until 1935 or 1936; and the unemployment rates of the United Kingdom and the United States",
        "note": [
            "The United Kingdom, Sweden, Norway and Denmark left gold in September 1931 and Finland in October. Belgium devalued in March 1935, and France, the Netherlands and Switzerland in 1936. The United States left in 1933.",
            "Each group line is the plain average of the countries' indices, so Finland counts as much as the United Kingdom. Yearly GDP before 1940 is a reconstruction by historians, and small differences between countries should not be read closely.",
        ],
        "source": f"{GMD_SOURCE}, real GDP and unemployment rates",
        "tabs": [
            tab("Three countries", chart("line", "Real GDP", gdp, {"United Kingdom": "United Kingdom (left 1931)", "United States": "United States (left 1933)", "France": "France (left 1936)"}, "number", 1)),
            tab("By year of leaving", chart("line", "Real GDP, average per group", groups, {"left": "Left gold in 1931", "us": "United States (1933)", "gold": "On gold until 1935 or 1936"}, "number", 1)),
            tab("Unemployment", chart("line", "Unemployment rate", unemployment, {"United Kingdom": "United Kingdom", "United States": "United States"}, "percent", 4)),
        ],
    }

    # 6. then and now: the lira after it left the Exchange Rate Mechanism on 17 September 1992
    later = Economics(start_date="1988-01-01", end_date="1997-12-31")
    daily = later.get_exchange_rates(period="daily")
    daily.index = daily.index.astype(str)
    # lire per D-mark, from each currency per dollar (the BIS gives both in euros before 1999)
    lira = ((daily["Italy"] * LIRE_PER_EURO) / (daily["Germany"] * MARKS_PER_EURO)).dropna().loc["1992-01-02":"1996-12-31"]
    value = (lira.loc[LIRA_LAST_DAY] / lira * 100).to_frame("lira")
    policy = later.get_central_bank_policy_rate(period="daily")
    policy.index = policy.index.astype(str)
    italian_rate = policy["Italy"].astype(float).ffill()
    index = later.get_consumer_price_index(countries="Italy", period="monthly", oecd_source=True)
    index.index = index.index.astype(str)
    inflation = index["Italy"].astype(float).pct_change(12)
    month_end_rate = italian_rate.groupby(italian_rate.index.str[:7]).last()
    italy = pd.DataFrame({"rate": month_end_rate, "inflation": inflation}).loc["1991-01":"1996-12"]
    current = later.get_current_account_balance_to_gdp_ratio(countries="Italy")
    current.index = current.index.astype(str)
    current = current.astype(float).loc["1988":"1996"]
    out["gs31-lira"] = {
        "type": "tabs",
        "title": "The Italian lira after it left the Exchange Rate Mechanism",
        "subtitle": "The lira in D-marks, daily, 2 January 1992 to 31 December 1996, 11 September 1992 = 100; the Banca d'Italia's policy rate at the end of each month and consumer price inflation on a year earlier, January 1991 to December 1996; and the current account balance as a share of GDP, yearly, 1988 to 1996",
        "note": [
            "The line is the number of D-marks one lira buys, so a falling line is a weaker lira. 11 September 1992 is the last trading day before the lira was devalued by 7% inside the mechanism. It left the mechanism on 17 September 1992 and rejoined on 25 November 1996 at 990 lire per D-mark.",
            "Inflation is the change of the OECD's monthly consumer price index for Italy on the same month a year earlier.",
        ],
        "source": f"{BIS_FX_SOURCE}; {BIS_RATE_SOURCE}; {OECD_CPI_SOURCE}; {GMD_SOURCE}, current account",
        "tabs": [
            tab("Lira", chart("line", "The lira in D-marks", value, {"lira": "Lira in D-marks"}, "number", 1)),
            tab("Rate and inflation", chart("line", "Policy rate and inflation", italy, {"rate": "Policy rate", "inflation": "Inflation"}, "percent", 4)),
            tab("Current account", chart("bar", "Current account balance, share of GDP", current, {"Italy": "Current account"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    m = millennium.astype(float)
    real_gdp = m[REAL_GDP]
    italy_gdp = later.get_gross_domestic_product(countries="Italy", inflation_adjusted=True)
    italy_gdp.index = italy_gdp.index.astype(str)
    facts = {
        "pound": pound.round(3).T.to_dict(),
        "dollars per pound since 1925": since_1925["dollars"].loc[["1938", "1949", "1950", "1967", "1968", "1985", "2007", "2016", "2024", "2025"]].round(3).to_dict(),
        "2025 against 1930": since_1925.loc["2025", "dollars"] / dollars["1930"] - 1,
        "indexed": indexed.round(1).T.to_dict(),
        "dollar change 1930-32, 1930-31": (dollars["1932"] / dollars["1930"] - 1, dollars["1931"] / dollars["1930"] - 1),
        "franc change 1930-32, 1930-35, 1930-38": (francs["1932"] / francs["1930"] - 1, francs["1935"] / francs["1930"] - 1, francs["1938"] / francs["1930"] - 1),
        "basket change 1930-32, 1930-35": (pound.loc["1932", "basket"] / pound.loc["1930", "basket"] - 1, pound.loc["1935", "basket"] / pound.loc["1930", "basket"] - 1),
        "strain": strain.loc["1924":"1938"].round(4).T.to_dict(),
        "real rate avg 1925-30": strain.loc["1925":"1930", "real"].mean(),
        "bank rate end of year": m.loc["1929":"1933", "Bank Rate"].to_dict(),
        "exports 1929=100": exports.round(1).T.to_dict(),
        "prices 1930=100": prices.round(1).T.to_dict(),
        "cpi change 1931-34, 1931-33, low": (prices.loc["1934", "Consumer price index"] / prices.loc["1931", "Consumer price index"] - 1, prices.loc["1933", "Consumer price index"] / prices.loc["1931", "Consumer price index"] - 1, prices["Consumer price index"].idxmin()),
        "import prices 1931-33": prices.loc["1933", "Import prices"] / prices.loc["1931", "Import prices"] - 1,
        "money": money.round(4).T.to_dict(),
        "built 1931=100": built.round(1).T.to_dict(),
        "investment 1932-38": m.loc["1938", "Real investment"] / m.loc["1932", "Real investment"] - 1,
        "real gdp growth": (real_gdp.pct_change().loc["1929":"1938"]).round(4).to_dict(),
        "gdp 1929=100": gdp.round(1).T.to_dict(),
        "groups": groups.round(1).T.to_dict(),
        "uk growth 1932-37 per year": (gdp.loc["1937", "United Kingdom"] / gdp.loc["1932", "United Kingdom"]) ** (1 / 5) - 1,
        "unemployment": unemployment.round(4).T.to_dict(),
        "lira days": {d: (round(lira[d], 1), round(value.loc[d, "lira"], 1)) for d in ("1992-01-02", LIRA_LAST_DAY, "1992-09-14", "1992-09-16", "1992-09-17", "1992-12-31", "1993-12-31", "1994-09-16", "1994-12-30", "1995-03-17", "1995-12-29", "1996-11-22", "1996-11-25", "1996-12-31")},
        "lira low": (value["lira"].idxmin(), value["lira"].min(), lira.max()),
        "italian rate changes": italian_rate.loc["1992-01-01":"1996-12-31"][italian_rate.loc["1992-01-01":"1996-12-31"].diff() != 0].to_dict(),
        "italy": italy.loc[["1992-08", "1992-09", "1992-12", "1993-09", "1993-12", "1994-06", "1994-09", "1994-12", "1995-06", "1995-11", "1995-12", "1996-12"]].round(4).T.to_dict(),
        "italy inflation max/min after exit": (italy.loc["1992-09":"1996-12", "inflation"].idxmax(), italy.loc["1992-09":"1996-12", "inflation"].max(), italy.loc["1992-09":"1994-12", "inflation"].idxmin(), italy.loc["1992-09":"1994-12", "inflation"].min(), italy.loc["1992-09":"1994-12", "inflation"].max()),
        "italy current account": current["Italy"].round(4).to_dict(),
        "italy real gdp growth": italy_gdp["Italy"].astype(float).pct_change().loc["1991":"1996"].round(4).to_dict(),
    }
    for name, value_ in facts.items():
        print(name, value_)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

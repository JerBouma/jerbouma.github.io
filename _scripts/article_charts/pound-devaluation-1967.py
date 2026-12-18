"""The charts of /articles/pound-devaluation-1967.

Writes assets/data/article-charts/pound-devaluation-1967.json and nothing else.
Every series (Bank of England, BIS, OECD, World Bank) comes through the Finance Toolkit
without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/pound-devaluation-1967.py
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

SLUG = "pound-devaluation-1967"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
OECD_CPI_SOURCE = "OECD, consumer price indices"
WB_SOURCE = "World Bank, total reserves including gold (from the IMF's International Financial Statistics)"

MARKS_PER_EURO = 1.95583

NOMINAL = "$/£ exchange rate"
REAL = "Real $/£ exchange rate"
CURRENT = "Current account (as a % of nominal GDP)"
TRADE = "Trade deficit (as a % of nominal GDP)"
CURRENT_POUNDS = "Current account"
IMPORT_PRICES = "Import prices"
EXPORT_PRICES = "Export prices"
IMPORT_VOLUMES = "Import volumes"
EXPORT_VOLUMES = "Export volumes"
PRICES = "Consumer price index"
UNEMPLOYMENT = "Unemployment rate"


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
    economics = Economics(start_date="1940-01-01", end_date="2025-12-31")

    millennium = economics.get_millennium_of_macroeconomic_data()
    millennium.index = millennium.index.astype(str)

    rates = economics.get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    # the BIS quotes pounds per dollar, so the price of a pound in dollars is its inverse
    pound = 1 / rates["United Kingdom"].dropna()
    # the BIS gives the D-mark before 1999 in euros at the fixed rate of 1.95583 D-marks per euro
    pound_in_marks = (pound * rates["Germany"] * MARKS_PER_EURO).dropna()

    # 1. the pound: the yearly rate from 1945, the daily rate under the two parities, and the weeks around
    yearly_rate = millennium.loc["1945":"1976", [NOMINAL]]
    daily_rate = pound.loc["1953-08-10":"1972-12-29"]
    around = pound.loc["1967-09-01":"1968-03-29"]
    # where the pound stands: the average of the daily rate in each month up to December 2025
    monthly_rate = pound.loc["1953-08-10":"2025-12-31"]
    monthly_rate = monthly_rate.groupby(monthly_rate.index.str[:7]).mean()
    out["p67-pound"] = {
        "type": "tabs",
        "title": "US dollars per pound",
        "subtitle": "Yearly, 1945 to 1976; daily, 10 August 1953 to 29 December 1972; daily, 1 September 1967 to 29 March 1968; and monthly average, August 1953 to December 2025",
        "note": [
            "The rate is the number of dollars one pound buys, so a falling line is a weaker pound. The yearly figure is the rate of the Bank of England's dataset for that year, which shows the cut of September 1949 partly in 1949 and fully in 1950.",
            "The daily series is the inverse of the pounds per dollar that the Bank for International Settlements publishes to four decimals, so it moves in steps of about 0.08 cents around $2.80. Its last quote at the old parity is $2.7816 on Friday 17 November 1967 and its first at the new one $2.4254 on Monday 20 November.",
            "The pound floated from 23 June 1972. The last tab is the average of the daily rate in each month, up to December 2025.",
        ],
        "source": f"{BOE_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("1945 to 1976, yearly", chart("line", "US dollars per pound, yearly", yearly_rate, {NOMINAL: "Dollars per pound"}, "ratio", 4)),
            tab("1953 to 1972, daily", chart("line", "US dollars per pound, daily", daily_rate.to_frame("pound"), {"pound": "Dollars per pound"}, "ratio", 4)),
            tab("Around the devaluation", chart("line", "US dollars per pound, daily", around.to_frame("pound"), {"pound": "Dollars per pound"}, "ratio", 4)),
            tab("1953 to 2025, monthly", chart("line", "US dollars per pound, monthly average", monthly_rate.to_frame("pound"), {"pound": "Dollars per pound"}, "ratio", 4)),
        ],
    }

    # 2. the rate before and after the difference in consumer prices, 1950 = 100
    real = millennium.loc["1948":"1972", [NOMINAL, REAL]]
    real_1950 = real / real.loc["1950"] * 100
    inflation = economics.get_inflation_rate(countries=["United Kingdom", "United States"], period="yearly")
    inflation.index = inflation.index.astype(str)
    # consumer prices of both countries with 1950 at 100, from the yearly inflation rates
    price_levels = (1 + inflation.loc["1951":"1972"]).cumprod() * 100
    price_levels.loc["1950"] = 100.0
    price_levels = price_levels.sort_index()
    out["p67-real"] = {
        "type": "tabs",
        "title": "The pound against the dollar before and after inflation",
        "subtitle": "Yearly nominal and real dollar rate of the pound, 1948 to 1972, 1950 = 100; and consumer prices in the United Kingdom and the United States, 1950 to 1972, 1950 = 100",
        "note": [
            "The real rate is the yearly dollar rate adjusted for the difference between British and American consumer prices. It rises when British prices rise faster than American prices at an unchanged exchange rate, which makes British goods dearer abroad.",
            "With 1950 at 100 the real rate is 134.7 in 1948, before the devaluation of September 1949, 139.3 in 1966 and 118.4 in 1968.",
            "The price levels of the second tab are built from the yearly inflation rates of the Global Macro Database.",
        ],
        "source": f"{BOE_SOURCE}; Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)",
        "tabs": [
            tab("Nominal and real rate", chart("line", "Dollars per pound, yearly", real_1950, {NOMINAL: "Nominal rate", REAL: "Real rate"}, "number", 1)),
            tab("Consumer prices", chart("line", "Consumer prices", price_levels, {"United Kingdom": "United Kingdom", "United States": "United States"}, "number", 1)),
        ],
    }

    # 3. the current account and the trade balance, and the reserves
    balances = millennium.loc["1950":"1972", [CURRENT, TRADE]]
    reserves = economics.get_foreign_exchange_reserves(countries="United Kingdom")
    reserves.index = reserves.index.astype(str)
    reserves = reserves["United Kingdom"]
    # the source is in millions of dollars
    reserves_window = reserves.loc["1960":"1972"] * 1_000_000
    out["p67-current"] = {
        "type": "tabs",
        "title": "Current account and reserves of the United Kingdom",
        "subtitle": "Current account and trade balance, share of GDP, yearly, 1950 to 1972; and total reserves including gold at the end of each year, US dollars, 1960 to 1972",
        "note": [
            "The current account is the balance of the country's trade in goods and services and its income from abroad. The trade balance is the part of it that covers goods and services. Below zero is a deficit.",
            "These are the figures as they were revised afterwards. The deficit of £800 million for 1964 that ministers quoted at the time also counted long-term investment abroad.",
            "Total reserves are the foreign currency, gold and the position in the IMF that the authorities hold at the end of the year. Money borrowed from other central banks is counted in them, so the reserves Britain owned outright were smaller.",
        ],
        "source": f"{BOE_SOURCE}; {WB_SOURCE}",
        "tabs": [
            tab("Current account", chart("bar", "Current account and trade balance", balances, {CURRENT: "Current account", TRADE: "Trade balance"}, "percent", 4)),
            tab("Reserves", chart("bar", "Total reserves including gold", reserves_window.to_frame("reserves"), {"reserves": "Reserves"}, "usd", 0)),
        ],
    }

    # 4. Bank Rate
    policy_rates = economics.get_central_bank_policy_rate(period="daily")
    policy_rates.index = policy_rates.index.astype(str)
    policy = policy_rates["United Kingdom"].dropna()
    policy_window = policy.loc["1957-01-01":"1972-06-30"]
    policy_1967 = policy.loc["1966-01-03":"1969-12-31"]
    out["p67-rate"] = {
        "type": "tabs",
        "title": "Bank Rate",
        "subtitle": "Bank Rate of the Bank of England, daily, 1 January 1957 to 30 June 1972 and 3 January 1966 to 31 December 1969",
        "note": [
            "Bank Rate was the rate at which the Bank of England lent to the discount houses of the London money market, and the rate that other short-term rates in London followed.",
            "The days are those on which the source shows the new rate. The increase to 8% was announced on Saturday 18 November 1967 and appears on Monday 20 November.",
        ],
        "source": BIS_RATE_SOURCE,
        "tabs": [
            tab("1957 to 1972", chart("line", "Bank Rate", policy_window.to_frame("rate"), {"rate": "Bank Rate"}, "percent", 4)),
            tab("1966 to 1969", chart("line", "Bank Rate", policy_1967.to_frame("rate"), {"rate": "Bank Rate"}, "percent", 4)),
        ],
    }

    # 5. after the devaluation: trade prices, trade volumes and consumer prices
    trade_prices = millennium.loc["1964":"1972", [IMPORT_PRICES, EXPORT_PRICES]]
    trade_prices = trade_prices / trade_prices.loc["1967"] * 100
    trade_volumes = millennium.loc["1964":"1972", [EXPORT_VOLUMES, IMPORT_VOLUMES]]
    trade_volumes = trade_volumes / trade_volumes.loc["1967"] * 100
    index = economics.get_consumer_price_index(countries="United Kingdom", period="monthly", oecd_source=True)
    index.index = index.index.astype(str)
    monthly = index["United Kingdom"].pct_change(12)
    monthly_window = monthly.loc["1966-01":"1972-12"]
    out["p67-after"] = {
        "type": "tabs",
        "title": "Trade and consumer prices of the United Kingdom after the devaluation",
        "subtitle": "Import and export prices and export and import volumes, yearly, 1964 to 1972, 1967 = 100; and the change of the consumer price index on the same month a year earlier, January 1966 to December 1972",
        "note": [
            "Import and export prices are in pounds, so a cheaper pound raises the import price directly. Volumes are exports and imports of goods and services at constant prices.",
            "The monthly line is the change of the OECD's monthly consumer price index for the United Kingdom over twelve months. It was 1.9% in November 1967 and 5.9% in December 1968.",
        ],
        "source": f"{BOE_SOURCE}; {OECD_CPI_SOURCE}",
        "tabs": [
            tab("Trade prices", chart("line", "Import and export prices", trade_prices, {IMPORT_PRICES: "Import prices", EXPORT_PRICES: "Export prices"}, "number", 1)),
            tab("Trade volumes", chart("line", "Export and import volumes", trade_volumes, {EXPORT_VOLUMES: "Export volumes", IMPORT_VOLUMES: "Import volumes"}, "number", 1)),
            tab("Consumer prices", chart("line", "Consumer prices, change on a year earlier", monthly_window.to_frame("uk"), {"uk": "United Kingdom"}, "percent", 4, area=True)),
        ],
    }

    # 6. then and now: the pound leaves the Exchange Rate Mechanism on 16 September 1992
    def path(series, last_day, before=60, after=320):
        """A daily series from `before` trading days before the last day at the old rate, that day = 100."""
        days = list(series.index)
        position = days.index(last_day)
        part = series.iloc[position - before : position + after + 1]
        return pd.Series((part / series.loc[last_day] * 100).to_numpy(), index=range(-before, after + 1))

    def months_around(series, month, before=12, after=36):
        """A monthly series from `before` months before the month of the devaluation to `after` months later."""
        months = list(series.index)
        position = months.index(month)
        part = series.iloc[position - before : position + after + 1]
        return pd.Series(part.to_numpy(), index=range(-before, after + 1))

    def rate_around(series, last_day, before=60, after=320):
        days = list(series.index)
        position = days.index(last_day)
        part = series.iloc[position - before : position + after + 1]
        return pd.Series(part.to_numpy(), index=range(-before, after + 1))

    # trading days of the exchange rate, with the policy rate of each of those days
    policy_on_trading_days = policy.reindex(pound.index.union(policy.index)).ffill().reindex(pound.index)
    falls = pd.DataFrame(
        {
            "1967": path(pound, "1967-11-17"),
            "1992": path(pound_in_marks, "1992-09-16"),
        }
    )
    inflation_paths = pd.DataFrame(
        {
            "1967": months_around(monthly, "1967-11"),
            "1992": months_around(monthly, "1992-09"),
        }
    )
    rate_paths = pd.DataFrame(
        {
            "1967": rate_around(policy_on_trading_days, "1967-11-17"),
            "1992": rate_around(policy_on_trading_days, "1992-09-16"),
        }
    )
    out["p67-then-now"] = {
        "type": "tabs",
        "title": "The pound, consumer prices and the Bank of England's rate after 1967 and 1992",
        "subtitle": "The pound in dollars around 17 November 1967 and in D-marks around 16 September 1992, from 60 trading days before to 320 after, last day at the old rate = 100; consumer price inflation from 12 months before to 36 months after; and the Bank of England's rate on the same trading days",
        "note": [
            "Day 0 is the last day at the old rate: Friday 17 November 1967 for the dollar parity of $2.80, and Wednesday 16 September 1992, the last day of the pound in the Exchange Rate Mechanism, where its central rate was 2.95 D-marks. Day 320 is 5 March 1969 and 16 December 1993.",
            "The D-mark rate is the dollar rate of the pound multiplied by D-marks per dollar. The Bank for International Settlements gives the D-mark before 1999 in euros at 1.95583 D-marks per euro.",
            "Month 0 of the second tab is November 1967 and September 1992, and month 36 is November 1970 and September 1995. Inflation is the change of the OECD's monthly consumer price index on a year earlier.",
        ],
        "source": f"{BIS_FX_SOURCE}; {BIS_RATE_SOURCE}; {OECD_CPI_SOURCE}",
        "tabs": [
            tab("Pound", chart("line", "The pound around the two devaluations", falls, {"1967": "1967, in dollars", "1992": "1992, in D-marks"}, "number", 1, xname="Trading days from the last day at the old rate")),
            tab("Consumer prices", chart("line", "Consumer prices, change on a year earlier", inflation_paths, {"1967": "From November 1967", "1992": "From September 1992"}, "percent", 4, xname="Months from the devaluation")),
            tab("Policy rate", chart("line", "Bank of England policy rate", rate_paths, {"1967": "1967", "1992": "1992"}, "percent", 4, xname="Trading days from the last day at the old rate")),
        ],
    }

    # the numbers the text uses
    days = list(pound.index)
    change = pound.pct_change()
    others = {}
    for country in ("Denmark", "Spain", "Germany", "France", "Netherlands", "Italy", "Switzerland", "Belgium", "Sweden", "Canada"):
        series = (1 / rates[country]).dropna()
        others[country] = round(series.loc["1967-11-24"] / series.loc["1967-11-17"] - 1, 4)
    old_band = pound.loc["1958-12-29":"1967-11-17"]
    new_band = pound.loc["1967-11-20":"1971-08-13"]
    marks92 = pound_in_marks.loc["1992-01-02":"1994-12-30"]
    dollars92 = pound.loc["1992-01-02":"1994-12-30"]
    facts = {
        "yearly rate": yearly_rate[NOMINAL].round(4).to_dict(),
        "pound days": {d: round(pound[d], 4) for d in ("1953-08-10", "1967-11-16", "1967-11-17", "1967-11-20", "1967-11-21", "1967-11-24", "1967-12-29", "1968-03-14", "1968-03-15", "1968-03-29", "1968-12-31", "1969-12-31", "1971-08-13", "1971-12-31", "1972-06-22", "1972-06-23", "1972-12-29") if d in pound.index},
        "fall on the day": (change["1967-11-20"], 2.40 / 2.80 - 1, 2.80 / 4.03 - 1),
        "old band 1958-67": (old_band.min(), old_band.idxmin(), old_band.max(), old_band.idxmax(), old_band.mean()),
        "new band 1967-71": (new_band.min(), new_band.idxmin(), new_band.max(), new_band.idxmax(), new_band.mean()),
        "1967 low before": (pound.loc["1967-01-01":"1967-11-17"].min(), pound.loc["1967-01-01":"1967-11-17"].idxmin()),
        "largest daily falls 1953-1972": change.loc[:"1972-12-29"].nsmallest(4).round(4).to_dict(),
        "others 17 to 24 Nov 1967": others,
        "real": real.round(2).T.to_dict(),
        "real 1950=100": real_1950.round(1).T.to_dict(),
        "real 1966 vs 1948, 1968 vs 1966, 1966 vs 1950": (real.loc["1966", REAL] / real.loc["1948", REAL] - 1, real.loc["1968", REAL] / real.loc["1966", REAL] - 1, real.loc["1966", REAL] / real.loc["1950", REAL] - 1, real.loc["1968", REAL] / real.loc["1948", REAL] - 1),
        "price levels": price_levels.loc[["1950", "1960", "1966", "1967", "1972"]].round(1).T.to_dict(),
        "yearly inflation avg 1951-67": inflation.loc["1951":"1967"].mean().round(4).to_dict(),
        "millennium cpi 1967/1950, 1966/1950": (millennium.loc["1967", PRICES] / millennium.loc["1950", PRICES] - 1, millennium.loc["1966", PRICES] / millennium.loc["1950", PRICES] - 1),
        "balances": balances.round(4).T.to_dict(),
        "current account £m": millennium.loc["1960":"1972", CURRENT_POUNDS].to_dict(),
        "deficit years 1950-67": [y for y in balances.loc["1950":"1967"].index if balances.loc[y, CURRENT] < 0],
        "avg current account 1950-67, 1960-67": (balances.loc["1950":"1967", CURRENT].mean(), balances.loc["1960":"1967", CURRENT].mean()),
        "reserves $m": reserves.loc["1960":"1972"].round(0).to_dict(),
        "policy changes 1957-1972": policy_window[policy_window.diff() != 0].to_dict(),
        "policy max before": (policy.loc[:"1967-11-17"].max(), policy.loc[:"1967-11-17"][policy.loc[:"1967-11-17"] == policy.loc[:"1967-11-17"].max()].index[[0, -1]].tolist(), policy.index[0]),
        "policy days at 7% first dates": policy[(policy.diff() != 0) & (policy == 0.07)].loc[:"1967"].index.tolist(),
        "policy 8% until": policy.loc["1967-11-20":][policy.loc["1967-11-20":] != 0.08].index[0],
        "trade prices 1967=100": trade_prices.round(1).T.to_dict(),
        "trade volumes 1967=100": trade_volumes.round(1).T.to_dict(),
        "monthly inflation": {d: round(monthly[d], 4) for d in ("1967-08", "1967-11", "1968-06", "1968-12", "1969-03", "1969-12", "1970-11", "1970-12", "1971-08", "1992-09", "1993-06", "1993-09", "1994-09", "1995-09")},
        "monthly inflation min/max 1967-70": (monthly.loc["1967-11":"1970-11"].idxmin(), monthly.loc["1967-11":"1970-11"].min(), monthly.loc["1967-11":"1970-11"].idxmax(), monthly.loc["1967-11":"1970-11"].max()),
        "monthly inflation min/max 1992-95": (monthly.loc["1992-09":"1995-09"].idxmin(), monthly.loc["1992-09":"1995-09"].min(), monthly.loc["1992-09":"1995-09"].idxmax(), monthly.loc["1992-09":"1995-09"].max()),
        "yearly millennium": millennium.loc[["1966", "1967", "1968", "1969", "1970", "1971", "1991", "1992", "1993", "1994", "1995"], [CURRENT, UNEMPLOYMENT, "Consumer price inflation", IMPORT_PRICES]].round(4).T.to_dict(),
        "import prices 1993/1992": millennium.loc["1993", IMPORT_PRICES] / millennium.loc["1992", IMPORT_PRICES] - 1,
        "pound in marks": {d: round(pound_in_marks[d], 4) for d in ("1992-09-15", "1992-09-16", "1992-09-17", "1992-09-18", "1992-10-05", "1992-12-31", "1993-02-25", "1993-12-14", "1993-12-31", "1994-12-30") if d in pound_in_marks.index},
        "pound in dollars 1992": {d: round(pound[d], 4) for d in ("1992-09-08", "1992-09-16", "1992-09-17", "1992-12-31", "1993-02-12", "1993-12-31") if d in pound.index},
        "marks low after": (pound_in_marks.loc["1992-09-16":"1993-12-14"].idxmin(), pound_in_marks.loc["1992-09-16":"1993-12-14"].min(), pound_in_marks.loc["1992-09-16":"1993-12-14"].min() / pound_in_marks["1992-09-16"] - 1),
        "dollars low after": (pound.loc["1992-09-16":"1993-12-14"].idxmin(), pound.loc["1992-09-16":"1993-12-14"].min(), pound.loc["1992-09-16":"1993-12-14"].min() / pound["1992-09-16"] - 1),
        "marks 1992 range": (marks92.idxmax(), marks92.max(), marks92.idxmin(), marks92.min()),
        "dollars 1992 range": (dollars92.idxmax(), dollars92.max(), dollars92.idxmin(), dollars92.min()),
        "falls path": falls.loc[[-60, -1, 0, 1, 5, 20, 60, 115, 120, 250, 320]].round(1).T.to_dict(),
        "falls path min": (falls.idxmin().to_dict(), falls.min().round(1).to_dict()),
        "path days": (days[days.index("1967-11-17") - 60], days[days.index("1967-11-17") + 320], days[days.index("1992-09-16") - 60], days[days.index("1992-09-16") + 320]),
        "inflation paths": inflation_paths.loc[[-12, 0, 6, 12, 13, 18, 24, 36]].round(4).T.to_dict(),
        "rate paths": rate_paths.loc[[-60, 0, 1, 2, 5, 30, 90, 320]].round(4).T.to_dict(),
        "policy changes 1992-1993": policy.loc["1992-01-01":"1994-12-31"][policy.loc["1992-01-01":"1994-12-31"].diff() != 0].to_dict(),
        "monthly rate 2025": monthly_rate.loc["2025-01":"2025-12"].round(4).to_dict(),
        "monthly rate low": (monthly_rate.idxmin(), round(monthly_rate.min(), 4)),
        "pound last day": (pound.index[-1], round(pound.iloc[-1], 4)),
        "pound 2025-12-31": round(pound.loc[:"2025-12-31"].iloc[-1], 4),
        "counts": (len(pound), len(policy), len(monthly)),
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

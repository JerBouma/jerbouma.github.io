"""The charts of /articles/imf-crisis-1976.

Writes assets/data/article-charts/imf-crisis-1976.json and nothing else.
Every series (Bank of England, BIS, OECD, Global Macro Database, World Bank) comes through the
Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/imf-crisis-1976.py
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

SLUG = "imf-crisis-1976"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
OECD_CPI_SOURCE = "OECD, consumer price indices"
OECD_YIELD_SOURCE = "OECD, long-term interest rates"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
WB_SOURCE = "World Bank, total reserves including gold (from the IMF's International Financial Statistics)"

MARKS_PER_EURO = 1.95583

BORROWING = "Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)"
CURRENT = "Current account (as a % of nominal GDP)"
SPENDING = "Public sector Total Managed Expenditure (as a % of nominal GDP)"
RECEIPTS = "Public Sector Total Receipts (as a % of nominal GDP)"
NOMINAL = "$/£ exchange rate"
REAL = "Real $/£ exchange rate"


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
    economics = Economics(start_date="1965-01-01", end_date="1990-12-31")

    # 1. inflation: the twelve-month change of the monthly index, and the yearly rate next to two others
    index = economics.get_consumer_price_index(countries="United Kingdom", period="monthly", oecd_source=True)
    index.index = index.index.astype(str)
    monthly = index["United Kingdom"].pct_change(12).loc["1970-01":"1982-12"]
    yearly = economics.get_inflation_rate(countries=["United Kingdom", "United States", "Germany"], period="yearly")
    yearly.index = yearly.index.astype(str)
    yearly = yearly.loc["1970":"1982"]
    out["imf-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in the United Kingdom",
        "subtitle": "Change of the consumer price index on the same month a year earlier, January 1970 to December 1982; and the yearly rate of the United Kingdom, the United States and Germany, 1970 to 1982",
        "note": [
            "The monthly line is the change of the OECD's monthly consumer price index for the United Kingdom over twelve months. Its highest value is 26.9% in August 1975.",
            "The yearly rate is the change of the average index of a year on that of the year before, which is why 1975 comes to 24.2% and not to the peak of the monthly line. Germany is West Germany.",
        ],
        "source": f"{OECD_CPI_SOURCE}; {GMDB_SOURCE}",
        "tabs": [
            tab("United Kingdom, monthly", chart("line", "Consumer prices, change on a year earlier", monthly.to_frame("uk"), {"uk": "United Kingdom"}, "percent", 4, area=True)),
            tab("Three countries, yearly", chart("line", "Consumer price inflation, yearly", yearly, {"United Kingdom": "United Kingdom", "United States": "United States", "Germany": "Germany"}, "percent", 4)),
        ],
    }

    # 2. the two deficits: what the public sector borrowed and what the country borrowed abroad
    millennium = economics.get_millennium_of_macroeconomic_data()
    millennium.index = millennium.index.astype(str)
    balances = millennium.loc["1970":"1982", [BORROWING, CURRENT]]
    budget = millennium.loc["1970":"1982", [SPENDING, RECEIPTS]]
    out["imf-deficits"] = {
        "type": "tabs",
        "title": "Public sector balance and current account of the United Kingdom",
        "subtitle": "Share of GDP, yearly, 1970 to 1982; in the second tab public spending and receipts",
        "note": [
            "The public sector balance is net lending (above zero) or net borrowing (below zero) of the whole public sector in a calendar year. The current account is the balance of the country's trade in goods and services and its income from abroad.",
            "The Treasury and the IMF worked with another measure, the public sector borrowing requirement of a financial year, which also counts lending to nationalised industries and was larger: the forecasts for it are the numbers in the letter of intent.",
            "Spending is total managed expenditure: everything the public sector spends, including benefits, investment and interest.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Balances", chart("bar", "Public sector balance and current account", balances, {BORROWING: "Public sector balance", CURRENT: "Current account"}, "percent", 4)),
            tab("Spending and receipts", chart("line", "Public spending and receipts", budget, {SPENDING: "Total managed expenditure", RECEIPTS: "Total receipts"}, "percent", 4)),
        ],
    }

    # 3. the pound: dollars per pound, daily, and the yearly rate before and after inflation
    rates = economics.get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    # the BIS quotes pounds per dollar, so the price of a pound in dollars is its inverse
    pound = 1 / rates["United Kingdom"].dropna()
    mark = rates["Germany"].dropna() * MARKS_PER_EURO
    pound_in_marks = (pound * mark).dropna()
    long_window = pound.loc["1972-01-03":"1980-12-31"]
    year_1976 = pound.loc["1975-12-31":"1977-12-30"]
    real = millennium.loc["1970":"1982", [NOMINAL, REAL]]
    real_1972 = real / real.loc["1972"] * 100
    # where the pound stands: the same daily series to the end of 2025, as month-end closes
    rates_2025 = Economics(start_date="1965-01-01", end_date="2025-12-31").get_exchange_rates(period="daily")
    rates_2025.index = pd.to_datetime(rates_2025.index.astype(str))
    pound_2025 = (1 / rates_2025["United Kingdom"].dropna()).loc["1972-01-03":"2025-12-31"]
    month_end = pound_2025.groupby(pound_2025.index.to_period("M")).last()
    month_end.index = month_end.index.astype(str)
    out["imf-pound"] = {
        "type": "tabs",
        "title": "US dollars per pound",
        "subtitle": "Daily, 3 January 1972 to 31 December 1980 and 31 December 1975 to 30 December 1977; the yearly rate before and after inflation, 1970 to 1982, 1972 = 100; and the close of each month, January 1972 to December 2025",
        "note": [
            "The rate is the number of dollars one pound buys, so a falling line is a weaker pound. The Bank for International Settlements publishes pounds per dollar to four decimals, and the line is its inverse.",
            "The pound floated from 23 June 1972. Its lowest close of the period is $1.5686 on 28 October 1976.",
            "The real rate of the third tab is the yearly average rate adjusted for the difference between British and American consumer prices. When it falls less than the nominal rate, the rest of the fall made up for higher inflation in Britain.",
            "The fourth tab shows the last close of each month up to December 2025. The pound closed 2025 at $1.3466, and its lowest daily close of the whole period is $1.0385 on 26 February 1985.",
        ],
        "source": f"{BIS_FX_SOURCE}; {BOE_SOURCE}",
        "tabs": [
            tab("1972 to 1980", chart("line", "US dollars per pound, daily", long_window.to_frame("pound"), {"pound": "Dollars per pound"}, "ratio", 4)),
            tab("1976 and 1977", chart("line", "US dollars per pound, daily", year_1976.to_frame("pound"), {"pound": "Dollars per pound"}, "ratio", 4)),
            tab("Before and after inflation", chart("line", "Dollars per pound, yearly average", real_1972, {NOMINAL: "Nominal rate", REAL: "Real rate"}, "number", 1)),
            tab("1972 to 2025", chart("line", "US dollars per pound, close of each month", month_end.to_frame("pound"), {"pound": "Dollars per pound"}, "ratio", 4)),
        ],
    }

    # 4. Minimum Lending Rate and the yield on government bonds
    policy_rates = economics.get_central_bank_policy_rate(period="daily")
    policy_rates.index = policy_rates.index.astype(str)
    policy = policy_rates["United Kingdom"].dropna()
    policy_window = policy.loc["1972-01-03":"1980-12-31"]
    bond = economics.get_long_term_interest_rate(countries="United Kingdom", period="monthly")
    bond.index = bond.index.astype(str)
    bond = bond["United Kingdom"]
    bond_window = bond.loc["1972-01":"1980-12"]
    out["imf-rate"] = {
        "type": "tabs",
        "title": "Bank of England lending rate and government bond yield",
        "subtitle": "Bank Rate and, from October 1972, Minimum Lending Rate, daily, 3 January 1972 to 31 December 1980; and the yield on long-term government bonds, monthly, January 1972 to December 1980",
        "note": [
            "Minimum Lending Rate replaced Bank Rate in October 1972. It was the rate at which the Bank of England lent to the discount houses, and until May 1978 it normally followed the Treasury bill rate of the weekly tender, which is why it moves in quarter points. The days are those on which the source shows the new rate.",
            "The rate reached 15% on 7 October 1976 and was 5% on 17 October 1977.",
            "The bond yield is the monthly average yield on long-term government bonds as the OECD publishes it.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_YIELD_SOURCE}",
        "tabs": [
            tab("Lending rate", chart("line", "Bank Rate and Minimum Lending Rate", policy_window.to_frame("rate"), {"rate": "Lending rate"}, "percent", 4)),
            tab("Bond yield", chart("line", "Yield on long-term government bonds", bond_window.to_frame("yield"), {"yield": "Bond yield"}, "percent", 4)),
        ],
    }

    # 5. the reserves, in dollars and in months of imports
    reserves = economics.get_foreign_exchange_reserves(countries="United Kingdom")
    reserves.index = reserves.index.astype(str)
    reserves = reserves["United Kingdom"]
    # the source is in millions of dollars
    reserves_window = reserves.loc["1970":"1982"] * 1_000_000
    cover = economics.get_reserves_import_cover(countries="United Kingdom")
    cover.index = cover.index.astype(str)
    cover = cover["United Kingdom"]
    cover_window = cover.loc["1970":"1982"]
    out["imf-reserves"] = {
        "type": "tabs",
        "title": "Reserves of the United Kingdom",
        "subtitle": "Total reserves including gold at the end of each year, US dollars, 1970 to 1982; and the same reserves in months of imports",
        "note": [
            "Total reserves are the foreign currency, gold, special drawing rights and the position in the IMF that the authorities hold at the end of the year. Money borrowed from the IMF or from other central banks is counted in them, so the figure of 1977 includes what Britain had drawn on the loan.",
            "Months of imports divides the reserves by the imports of goods and services of an average month of that year.",
            "Britain asked the IMF for $3.9 billion in September 1976. The Fund approved 3,360 million special drawing rights, its own unit, on 3 January 1977, and according to the Treasury 1,640 million had been drawn when the government said in October 1977 that it would not take up the next instalment.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("Reserves", chart("bar", "Total reserves including gold", reserves_window.to_frame("reserves"), {"reserves": "Reserves"}, "usd", 0)),
            tab("Months of imports", chart("bar", "Reserves in months of imports", cover_window.to_frame("cover"), {"cover": "Months of imports"}, "number", 2)),
        ],
    }

    # 6. then and now: the pound's fall to its low of 26 February 1985
    pound_1985 = pound.loc["1984-01-03":"1985-12-31"]
    policy_1985 = policy.loc["1984-01-03":"1985-12-31"]

    def path(series, low, before=250, after=250):
        days = list(series.index)
        position = days.index(low)
        part = series.iloc[position - before : position + after + 1]
        return pd.Series((part / part.iloc[0] * 100).to_numpy(), index=range(-before, after + 1))

    paths = pd.DataFrame({"1976": path(pound, "1976-10-28"), "1985": path(pound, "1985-02-26")})
    out["imf-then-now"] = {
        "type": "tabs",
        "title": "The pound and the Bank of England's rate in 1984 and 1985",
        "subtitle": "US dollars per pound and the Bank of England's policy rate, daily, 3 January 1984 to 31 December 1985; and the pound around its lows of 28 October 1976 and 26 February 1985, from 250 trading days before to 250 after, first day = 100",
        "note": [
            "Day 0 of the third tab is the lowest close: $1.5686 on 28 October 1976 and $1.0385 on 26 February 1985. Each line is the pound in dollars divided by its close 250 trading days earlier.",
            "The policy rate of 1984 and 1985 is the rate at which the Bank of England dealt in bills with the discount houses, as the Bank for International Settlements records it. Minimum Lending Rate had been suspended in August 1981 and was announced once more, at 12%, on 14 January 1985.",
        ],
        "source": f"{BIS_FX_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("Pound", chart("line", "US dollars per pound, daily", pound_1985.to_frame("pound"), {"pound": "Dollars per pound"}, "ratio", 4)),
            tab("Policy rate", chart("line", "Bank of England policy rate", policy_1985.to_frame("rate"), {"rate": "Policy rate"}, "percent", 4)),
            tab("Both falls", chart("line", "The pound around its lows of 1976 and 1985", paths, {"1976": "1976", "1985": "1985"}, "number", 1, xname="Trading days from the lowest close")),
        ],
    }

    # the numbers the text uses
    days = list(pound.index)
    change = pound.pct_change()
    low76 = pound.loc["1976-01-01":"1977-12-31"]
    marks76 = pound_in_marks.loc["1975-12-31":"1977-12-30"]
    marks85 = pound_in_marks.loc["1984-01-03":"1985-12-31"]
    facts = {
        "monthly inflation peak": (monthly.idxmax(), monthly.max()),
        "monthly inflation": {d: round(monthly[d], 4) for d in ("1973-12", "1974-12", "1975-08", "1975-12", "1976-07", "1976-09", "1976-12", "1977-06", "1977-12", "1978-06", "1978-12", "1979-12", "1980-05")},
        "monthly inflation low 1976-78": (monthly.loc["1976-01":"1978-12"].idxmin(), monthly.loc["1976-01":"1978-12"].min()),
        "monthly inflation 1976 low": (monthly.loc["1976-01":"1976-12"].idxmin(), monthly.loc["1976-01":"1976-12"].min()),
        "monthly inflation peak 1980": (monthly.loc["1979-01":"1982-12"].idxmax(), monthly.loc["1979-01":"1982-12"].max()),
        "months above 20%": (int((monthly > 0.20).sum()), monthly[monthly > 0.20].index[0], monthly[monthly > 0.20].index[-1]),
        "yearly inflation": yearly.round(4).T.to_dict(),
        "balances": balances.round(4).T.to_dict(),
        "budget": budget.round(4).T.to_dict(),
        "spending rise 1973-1975": budget.loc["1975", SPENDING] - budget.loc["1973", SPENDING],
        "pound": {d: round(pound[d], 4) for d in ("1972-01-03", "1972-06-22", "1972-06-23", "1973-12-31", "1974-12-31", "1975-12-31", "1976-03-04", "1976-03-05", "1976-03-08", "1976-06-03", "1976-06-04", "1976-06-08", "1976-09-27", "1976-09-28", "1976-09-29", "1976-10-22", "1976-10-25", "1976-10-28", "1976-12-14", "1976-12-15", "1976-12-31", "1977-01-04", "1977-07-27", "1977-12-30", "1978-12-29", "1979-12-31", "1980-12-31") if d in pound.index},
        "pound low": (low76.idxmin(), low76.min(), low76.min() / pound["1975-12-31"] - 1, low76.min() / pound["1976-03-04"] - 1),
        "pound first below 2": pound[pound < 2].index[0],
        "pound high 1972-80": (long_window.idxmax(), long_window.max(), long_window.loc["1977-01-01":].idxmax(), long_window.loc["1977-01-01":].max()),
        "pound June low": (pound.loc["1976-05-01":"1976-06-30"].idxmin(), pound.loc["1976-05-01":"1976-06-30"].min()),
        "pound 1976 falls": change.loc["1976-01-01":"1976-12-31"].nsmallest(5).round(4).to_dict(),
        "pound largest falls 1972-1980": change.loc["1972-06-23":"1980-12-31"].nsmallest(5).round(4).to_dict(),
        "pound 28 Sep": (change["1976-09-28"], pound["1976-09-28"] / pound["1976-09-24"] - 1 if "1976-09-24" in pound.index else None),
        "pound back above 1.70, 1.90, 2.00": tuple(pound.loc["1976-10-28":][pound.loc["1976-10-28":] >= level].index[0] for level in (1.70, 1.90, 2.00)),
        "pound 1977 change": pound["1977-12-30"] / pound["1976-10-28"] - 1,
        "pound in marks": {d: round(pound_in_marks[d], 4) for d in ("1975-12-31", "1976-10-28", "1977-12-30", "1984-01-03", "1984-07-02", "1985-02-26", "1985-12-31") if d in pound_in_marks.index},
        "pound in marks 1976 low": (marks76.idxmin(), marks76.min(), marks76.min() / pound_in_marks["1975-12-31"] - 1, pound_in_marks["1976-10-28"] / pound_in_marks["1975-12-31"] - 1),
        "pound in marks 1984-85": (marks85.idxmin(), marks85.min(), marks85.idxmax(), marks85.max(), pound_in_marks["1985-02-26"] / pound_in_marks["1984-02-27"] - 1 if "1984-02-27" in pound_in_marks.index else None),
        "nominal and real": real.round(4).T.to_dict(),
        "nominal and real, 1972 = 100": real_1972.round(1).T.to_dict(),
        "policy changes 1975-1978": policy.loc["1975-01-01":"1978-12-31"][policy.loc["1975-01-01":"1978-12-31"].diff() != 0].to_dict(),
        "policy max 1965-1978": (policy.loc[:"1978-12-31"].idxmax(), policy.loc[:"1978-12-31"].max(), policy.loc[:"1976-10-06"].max(), policy.loc[:"1976-10-06"].idxmax()),
        "policy first above 15": policy[policy > 0.15].index[0],
        "bond": {d: round(bond[d], 4) for d in ("1974-12", "1975-12", "1976-02", "1976-06", "1976-09", "1976-10", "1976-11", "1976-12", "1977-03", "1977-10", "1977-12", "1984-07", "1985-01", "1985-02", "1985-12")},
        "bond max 1972-80, min 1976-78": (bond_window.idxmax(), bond_window.max(), bond.loc["1976-01":"1976-12"].idxmax(), bond.loc["1976-01":"1976-12"].max(), bond.loc["1976-01":"1978-12"].idxmin(), bond.loc["1976-01":"1978-12"].min()),
        "reserves $m": reserves.loc["1968":"1988"].round(0).to_dict(),
        "reserves 1977/1976": reserves["1977"] / reserves["1976"],
        "cover": cover.loc["1970":"1988"].round(2).to_dict(),
        "pound 1984-85": {d: round(pound[d], 4) for d in ("1984-01-03", "1984-12-31", "1985-01-11", "1985-01-14", "1985-01-28", "1985-02-26", "1985-12-31") if d in pound.index},
        "pound 1985 low": (pound_1985.idxmin(), pound_1985.min(), pound_1985.min() / pound["1984-01-03"] - 1, pound["1985-12-31"] / pound_1985.min() - 1),
        "pound all-time low to 1990": (pound.idxmin(), pound.min()),
        "policy changes 1984-1985": policy_1985[policy_1985.diff() != 0].to_dict(),
        "paths": paths.loc[[-250, -125, -60, 0, 60, 125, 250]].round(1).to_dict(),
        "path days": (days[days.index("1976-10-28") - 250], days[days.index("1976-10-28") + 250], days[days.index("1985-02-26") - 250], days[days.index("1985-02-26") + 250]),
        "1976 and 1985 yearly": millennium.loc[["1975", "1976", "1977", "1978", "1984", "1985", "1986"], [BORROWING, CURRENT, SPENDING, "Consumer price inflation", "$ Oil prices"]].round(4).T.to_dict(),
        "gmdb inflation 1983-86": economics.get_inflation_rate(countries="United Kingdom", period="yearly").pipe(lambda f: f.set_axis(f.index.astype(str))).loc["1983":"1986"].round(4).to_dict(),
        "pound to 2025": (pound_2025.index[-1], round(pound_2025.iloc[-1], 4), pound_2025.idxmin(), round(pound_2025.min(), 4), len(month_end)),
        "counts": (len(pound), len(policy), len(monthly), len(bond_window)),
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

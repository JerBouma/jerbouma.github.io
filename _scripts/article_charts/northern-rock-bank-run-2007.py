"""The charts of /articles/northern-rock-bank-run-2007.

Writes assets/data/article-charts/northern-rock-bank-run-2007.json and nothing else.
The prices of the two US funds need a FinancialModelingPrep key in the environment; the other
series (OECD, BIS, Bank of England, Global Macro Database, Federal Reserve) come through the
Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/northern-rock-bank-run-2007.py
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

SLUG = "northern-rock-bank-run-2007"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

OECD_RATE_SOURCE = "OECD, short-term interest rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
OECD_HOUSE_SOURCE = "OECD, Analytical house price indicators"
BOE_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
FED_SOURCE = "Federal Reserve, H.4.1 release"
FUND_SOURCE = "Daily fund prices via FinancialModelingPrep"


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
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}
    economics = Economics(start_date="1800-01-01", end_date="2023-12-31")

    # 1. what banks paid each other for three months, against Bank Rate
    interbank = economics.get_short_term_interest_rate(period="monthly")["United Kingdom"].dropna()
    interbank.index = interbank.index.astype(str)
    policy = economics.get_central_bank_policy_rate(period="daily")
    bank_rate = policy["United Kingdom"].dropna()
    bank_rate.index = pd.to_datetime(bank_rate.index.astype(str))
    bank_rate_monthly = bank_rate.resample("ME").mean()
    bank_rate_monthly.index = bank_rate_monthly.index.strftime("%Y-%m")
    bank_rate.index = bank_rate.index.strftime("%Y-%m-%d")
    funding = pd.DataFrame({"interbank": interbank, "bank rate": bank_rate_monthly}).loc["2006-01":"2009-12"]
    funding["gap"] = funding["interbank"] - funding["bank rate"]

    # the same gap up to December 2025, where it stands
    later = Economics(start_date="2005-01-01", end_date="2025-12-31")
    interbank_long = later.get_short_term_interest_rate(period="monthly")["United Kingdom"].dropna()
    interbank_long.index = interbank_long.index.astype(str)
    bank_rate_long = later.get_central_bank_policy_rate(period="daily")["United Kingdom"].dropna()
    bank_rate_long.index = pd.to_datetime(bank_rate_long.index.astype(str))
    bank_rate_long = bank_rate_long.resample("ME").mean()
    bank_rate_long.index = bank_rate_long.index.strftime("%Y-%m")
    funding_long = pd.DataFrame({"interbank": interbank_long, "bank rate": bank_rate_long}).loc["2006-01":"2025-12"]
    funding_long["gap"] = funding_long["interbank"] - funding_long["bank rate"]
    out["nr-funding"] = {
        "type": "tabs",
        "title": "Three-month interbank rate and Bank Rate in the United Kingdom",
        "subtitle": "Monthly average, January 2006 to December 2009; the three-month interbank rate minus Bank Rate, in percentage points; and that gap from January 2006 to December 2025",
        "note": [
            "The interbank rate is the monthly average of the rate at which banks in London offered each other sterling for three months, without collateral. Bank Rate is the rate the Bank of England pays on the reserves banks hold with it, averaged over the days of each month.",
            "Part of the gap in an ordinary month is the expected path of Bank Rate over the next three months. Between January 2006 and June 2007 the gap averaged 0.25 percentage points while Bank Rate went up four times.",
            "In the third tab the gap runs to December 2025. Below zero, the interbank rate was under Bank Rate, which happens when lenders expect Bank Rate to fall within three months. The highest monthly gap after 2009 was 1.14 percentage points, in October 2022.",
        ],
        "source": f"{OECD_RATE_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("Rates", chart("line", "Three-month interbank rate and Bank Rate", funding, {"interbank": "Three-month interbank rate", "bank rate": "Bank Rate"}, "percent", 4, directLabels=False)),
            tab("Gap", chart("bar", "Three-month interbank rate minus Bank Rate", funding, {"gap": "Interbank rate minus Bank Rate"}, "percent", 4)),
            tab("2006 to 2025", chart("bar", "Three-month interbank rate minus Bank Rate, 2006 to 2025", funding_long, {"gap": "Interbank rate minus Bank Rate"}, "percent", 4)),
        ],
    }

    # 2. mortgage lending against the size of the economy
    boe = economics.get_millennium_of_macroeconomic_data(series=["Secured credit", "Nominal UK GDP at market prices (£mn)", "Broad Money", "Bank of England Balance sheet (% of nominal GDP)"])
    boe.index = boe.index.astype(str)
    secured = boe["Secured credit"]
    gdp = boe["Nominal UK GDP at market prices (£mn)"]
    money = boe["Broad Money"]
    lending = pd.DataFrame({"secured": secured / gdp, "level": secured / 1000}).loc["1987":"2012"]
    out["nr-lending"] = {
        "type": "tabs",
        "title": "Lending secured on homes in the United Kingdom",
        "subtitle": "Outstanding secured lending to households as a percentage of GDP, end of year, 1987 to 2012; and in billions of pounds",
        "note": [
            "Secured credit is what households owe on loans secured on their homes, to banks, building societies and other lenders together, at the end of the year. It includes the mortgages that lenders sold on to securitisation vehicles.",
            "The pound amounts are in the money of each year. Between 1997 and 2007 the amount went from £364 billion to £931 billion, 2.6 times as much, while GDP in pounds grew 63%.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Share of GDP", chart("line", "Secured lending to households, percentage of GDP", lending, {"secured": "Secured lending"}, "percent", 4, area=True)),
            tab("Pounds", chart("bar", "Secured lending to households, billions of pounds", lending, {"level": "Secured lending"}, "number", 1)),
        ],
    }

    # 3. house prices, in money and against incomes
    nominal = economics.get_house_prices(countries="United Kingdom", quarterly=True)["United Kingdom"].dropna()
    real = economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)["United Kingdom"].dropna()
    to_income = economics.get_house_prices(countries="United Kingdom", quarterly=True, measure="price_to_income")["United Kingdom"].dropna()
    for series in (nominal, real, to_income):
        series.index = series.index.astype(str)
    houses = pd.DataFrame({"nominal": nominal, "real": real}).loc["1995Q1":"2012Q4"]
    houses = houses / houses.loc["2007Q3"] * 100
    income = to_income.loc["1995Q1":"2012Q4"]
    income = income / income.loc["1995Q1":"2012Q4"].mean() * 100
    out["nr-houses"] = {
        "type": "tabs",
        "title": "House prices in the United Kingdom",
        "subtitle": "Quarterly, seasonally adjusted, first quarter of 1995 to fourth quarter of 2012, third quarter of 2007 = 100; and house prices against disposable income per person, average of 1995 to 2012 = 100",
        "note": [
            "The nominal index follows the prices paid for homes. The real index divides it by the deflator of consumer spending, so it shows prices after inflation. Both are set to 100 in the third quarter of 2007, the quarter of the run.",
            "The second tab divides the nominal index by disposable income per person. A value of 120 means homes cost 20% more against incomes than on average over the 18 years shown.",
        ],
        "source": OECD_HOUSE_SOURCE,
        "tabs": [
            tab("Prices", chart("line", "House prices, nominal and after inflation", houses, {"nominal": "Nominal", "real": "After inflation"}, "number", 1)),
            tab("Against incomes", chart("line", "House prices against disposable income per person", income.to_frame("ratio"), {"ratio": "Price to income"}, "number", 1)),
        ],
    }

    # 4. the response: Bank Rate, and the balance sheet of the Bank of England
    steps = bank_rate.loc["2007-01-02":"2009-12-31"]
    balance = boe["Bank of England Balance sheet (% of nominal GDP)"].loc["1990":"2016"]
    out["nr-response"] = {
        "type": "tabs",
        "title": "Bank Rate and the balance sheet of the Bank of England",
        "subtitle": "Bank Rate, daily, 2 January 2007 to 31 December 2009; and total assets of the Bank of England as a percentage of GDP, 1990 to 2016",
        "note": [
            "Bank Rate was 5.75% from 5 July 2007 and was first lowered on 6 December 2007, to 5.5%. It reached 0.5% on 5 March 2009.",
            "The balance sheet is the total of what the Bank of England holds and has lent, divided by GDP. It grows when the Bank lends to banks, and from March 2009 also when it bought government bonds. The figures for 1999 and 2000 are raised by the year-end of 1999.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {BOE_SOURCE}",
        "tabs": [
            tab("Bank Rate", chart("line", "Bank Rate", steps.to_frame("rate"), {"rate": "Bank Rate"}, "percent", 4)),
            tab("Balance sheet", chart("bar", "Total assets of the Bank of England, percentage of GDP", balance.to_frame("assets"), {"assets": "Total assets"}, "percent", 4)),
        ],
    }

    # 5. the years marked as a banking crisis since 1800, and the years in between
    crisis = economics.get_banking_crisis(countries="United Kingdom")["United Kingdom"].dropna()
    crisis.index = crisis.index.astype(str)
    crisis_years = [int(year) for year, flag in crisis.items() if flag == 1]
    gaps = pd.Series({str(year): year - before for before, year in zip(crisis_years[:-1], crisis_years[1:])})
    out["nr-crises"] = {
        "type": "bar",
        "title": "Years between banking crises in the United Kingdom",
        "subtitle": "Each year marked as a banking crisis from 1825 to 2008, and the number of years since the one before",
        "note": [
            "The Global Macro Database marks a year as a banking crisis in the manner of Reinhart and Rogoff: bank runs that lead to the closure, merger or public takeover of financial institutions, or large-scale government help for an important one.",
            "The record starts in 1800 and its first crisis year is 1811, so the first bar is 1825. The database dates the crisis of the Northern Rock years to 2008, the year the government took over the bank.",
        ],
        "source": GMDB_SOURCE,
        "x": list(gaps.index),
        "series": [{"name": "Years since the previous crisis", "data": [int(v) for v in gaps]}],
        "format": "amount",
    }

    # 6. then and now: US regional banks in March 2023
    toolkit = Toolkit(["KRE", "SPY"], api_key=API_KEY, start_date="2023-01-03", end_date="2023-06-30", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Adj Close"].dropna().astype(float)
    close.index = close.index.astype(str)
    funds = close.loc["2023-02-01":"2023-06-30"]
    funds = funds / funds.loc["2023-03-08"] * 100
    # the weekly balance sheet only comes back for a short date range
    recent = Economics(start_date="2022-01-01", end_date="2023-06-30")
    fed = recent.get_central_bank_balance_sheet(countries="United States")["United States"].dropna() * 1_000_000
    fed.index = [str(week).split("/")[0] for week in fed.index]
    fed.index = (pd.to_datetime(fed.index) + pd.Timedelta(days=4)).strftime("%Y-%m-%d")
    fed = fed.loc["2023-01-04":"2023-06-28"]
    us_rate = policy["United States"].dropna()
    us_rate.index = us_rate.index.astype(str)
    us_rate = us_rate.loc["2022-01-03":"2023-06-30"]
    out["nr-then-now"] = {
        "type": "tabs",
        "title": "US regional bank shares, the Federal Reserve's balance sheet and its policy rate",
        "subtitle": "Regional bank fund and S&P 500 fund with dividends, daily, 1 February to 30 June 2023, 8 March 2023 = 100; total assets of the Federal Reserve, weekly, 4 January to 28 June 2023; and the federal funds target, daily, 3 January 2022 to 30 June 2023",
        "note": [
            "The regional bank line is the SPDR S&P Regional Banking fund, which holds the shares of US regional banks in nearly equal weights. The other line is the SPDR S&P 500 fund. Both include dividends.",
            "The Federal Reserve's total assets are those of each Wednesday. They grow when banks borrow from it.",
            "The policy rate is the middle of the target range for the federal funds rate.",
        ],
        "source": f"{FUND_SOURCE}; {FED_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("Bank shares", chart("line", "US regional banks and the S&P 500", funds, {"KRE": "Regional banks", "SPY": "S&P 500"}, "number", 1)),
            tab("Federal Reserve", chart("line", "Total assets of the Federal Reserve", fed.to_frame("assets"), {"assets": "Total assets"}, "usd", 0)),
            tab("Policy rate", chart("line", "Federal funds target, middle of the range", us_rate.to_frame("rate"), {"rate": "Policy rate"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    uk_steps = bank_rate[bank_rate.diff() != 0]
    us_steps = us_rate[us_rate.diff() != 0]
    facts = {
        "funding": funding.round(4).to_dict("index"),
        "gap avg 2006-01 to 2007-06": funding["gap"].loc["2006-01":"2007-06"].mean(),
        "gap avg 2007-01 to 2007-07": funding["gap"].loc["2007-01":"2007-07"].mean(),
        "gap max": (funding["gap"].idxmax(), funding["gap"].max()),
        "gap max after 2009": (funding_long["gap"].loc["2010-01":].idxmax(), funding_long["gap"].loc["2010-01":].max()),
        "gap 2025-12": funding_long.loc["2025-12"].round(4).to_dict(),
        "gap 2006-2009 matches": bool((funding_long["gap"].loc["2006-01":"2009-12"].round(6) == funding["gap"].round(6)).all()),
        "gap first month below 0.25 after 2007-08": next((m for m, v in funding["gap"].loc["2007-09":].items() if v < 0.0025), None),
        "interbank max 2006-2009": (funding["interbank"].idxmax(), funding["interbank"].max()),
        "secured bn": (secured.loc["1987":"2012"] / 1000).round(1).to_dict(),
        "secured share": lending["secured"].round(4).to_dict(),
        "secured 2007/1997": secured["2007"] / secured["1997"],
        "gdp 2007/1997": gdp["2007"] / gdp["1997"] - 1,
        "broad money 2007/1997": money["2007"] / money["1997"],
        "secured growth per year 1997-2007": (secured["2007"] / secured["1997"]) ** 0.1 - 1,
        "houses": houses.round(1).to_dict("index"),
        "house nominal peak, trough": (houses["nominal"].idxmax(), houses["nominal"].max(), houses["nominal"].loc["2007Q4":].idxmin(), houses["nominal"].loc["2007Q4":].min()),
        "house fall peak to trough": houses["nominal"].loc["2007Q4":].min() / houses["nominal"].max() - 1,
        "house real peak, trough": (houses["real"].idxmax(), houses["real"].max(), houses["real"].loc["2007Q4":].idxmin(), houses["real"].loc["2007Q4":].min(), houses["real"].loc["2007Q4":].min() / houses["real"].max() - 1),
        "house 1997Q3 to 2007Q3": (nominal["2007Q3"] / nominal["1997Q3"], real["2007Q3"] / real["1997Q3"]),
        "house 2012Q4": houses.loc["2012Q4"].round(1).to_dict(),
        "nominal first quarter back above 2007Q4": next((q for q, v in nominal.loc["2008Q1":].items() if v >= nominal["2007Q4"]), None),
        "income": income.round(1).to_dict(),
        "income max": (income.idxmax(), income.max()),
        "uk steps": uk_steps.loc["2006-01-01":"2009-12-31"].to_dict(),
        "balance": balance.round(4).to_dict(),
        "crisis years": crisis_years,
        "crisis record": (crisis.index[0], crisis.index[-1]),
        "gaps": gaps.to_dict(),
        "gap avg 1811-1890": float(np.mean([v for y, v in gaps.items() if int(y) <= 1890])),
        "funds": funds.loc[["2023-02-01", "2023-03-08", "2023-03-09", "2023-03-10", "2023-03-13", "2023-03-17", "2023-03-31", "2023-05-04", "2023-06-30"]].round(1).to_dict("index"),
        "funds min": (funds.idxmin().to_dict(), funds.min().round(1).to_dict()),
        "fed bn": (fed / 1e9).round(1).to_dict(),
        "fed 8 to 22 March": (fed["2023-03-22"] - fed["2023-03-08"]) / 1e9,
        "fed 8 to 15 March": (fed["2023-03-15"] - fed["2023-03-08"]) / 1e9,
        "us steps": us_steps.to_dict(),
        "us rate ends": (us_rate.iloc[0], us_rate["2023-03-09"], us_rate.iloc[-1]),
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

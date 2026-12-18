"""The charts of /articles/lehman-brothers-2008-financial-crisis.

Writes assets/data/article-charts/lehman-brothers-2008-financial-crisis.json and nothing else.
The S&P 500 needs a FinancialModelingPrep key in the environment; the other series (OECD, BIS,
Federal Reserve, Global Macro Database) come through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/lehman-brothers-2008-financial-crisis.py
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

SLUG = "lehman-brothers-2008-financial-crisis"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

OECD_HOUSE_SOURCE = "OECD, Analytical house price indicators"
OECD_RATE_SOURCE = "OECD, short-term interest rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
FED_SOURCE = "Federal Reserve, H.4.1 release"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
INDEX_SOURCE = "S&P 500 daily closing prices via FinancialModelingPrep"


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


def wednesdays(weekly: pd.Series) -> pd.Series:
    """The Federal Reserve's weekly total assets, dated on the Wednesday they are measured, in dollars."""
    weekly = weekly.dropna() * 1_000_000
    weekly.index = [str(week).split("/")[0] for week in weekly.index]
    weekly.index = (pd.to_datetime(weekly.index) + pd.Timedelta(days=4)).strftime("%Y-%m-%d")
    return weekly


def charts() -> dict:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}
    economics = Economics(start_date="1800-01-01", end_date="2023-12-31")

    # 1. US house prices, in money, after inflation and against incomes
    nominal = economics.get_house_prices(countries="United States", quarterly=True)["United States"].dropna()
    real = economics.get_house_prices(countries="United States", quarterly=True, inflation_adjusted=True)["United States"].dropna()
    to_income = economics.get_house_prices(countries="United States", quarterly=True, measure="price_to_income")["United States"].dropna()
    for series in (nominal, real, to_income):
        series.index = series.index.astype(str)
    houses = pd.DataFrame({"nominal": nominal, "real": real}).loc["2000Q1":"2012Q4"]
    houses = houses / houses.loc["2007Q1"] * 100
    income = to_income.loc["2000Q1":"2012Q4"]
    income = income / income.mean() * 100
    out["lb-houses"] = {
        "type": "tabs",
        "title": "House prices in the United States",
        "subtitle": "Quarterly, seasonally adjusted, first quarter of 2000 to fourth quarter of 2012, first quarter of 2007 = 100; and house prices against disposable income per person, average of 2000 to 2012 = 100",
        "note": [
            "The nominal index follows the prices paid for homes. The real index divides it by the deflator of consumer spending, so it shows prices after inflation. Both are set to 100 in the first quarter of 2007, the highest quarter of the nominal index.",
            "The second tab divides the nominal index by disposable income per person. A value of 120 means homes cost 20% more against incomes than on average over the 13 years shown.",
            "This is a national index. Prices in the cities with the most building and the most subprime lending fell much further than the country as a whole.",
        ],
        "source": OECD_HOUSE_SOURCE,
        "tabs": [
            tab("Prices", chart("line", "House prices, nominal and after inflation", houses, {"nominal": "Nominal", "real": "After inflation"}, "number", 1)),
            tab("Against incomes", chart("line", "House prices against disposable income per person", income.to_frame("ratio"), {"ratio": "Price to income"}, "number", 1)),
        ],
    }

    # 2. what banks paid for three-month money, against the policy rate
    short = economics.get_short_term_interest_rate(period="monthly")
    short.index = short.index.astype(str)
    policy = economics.get_central_bank_policy_rate(period="daily")
    policy.index = pd.to_datetime(policy.index.astype(str))
    policy_monthly = policy.resample("ME").mean()
    policy_monthly.index = policy_monthly.index.strftime("%Y-%m")
    places = ["United States", "Euro Area", "United Kingdom"]
    gap_all = (short[places] - policy_monthly[places])
    gap = gap_all.loc["2006-01":"2009-12"]
    us = pd.DataFrame({"interbank": short["United States"], "policy": policy_monthly["United States"]}).loc["2006-01":"2009-12"]
    # the same gap up to December 2025, for where it stands
    recent = Economics(start_date="2005-01-01", end_date="2025-12-31")
    short_2025 = recent.get_short_term_interest_rate(period="monthly")
    short_2025.index = short_2025.index.astype(str)
    policy_2025 = recent.get_central_bank_policy_rate(period="daily")
    policy_2025.index = pd.to_datetime(policy_2025.index.astype(str))
    policy_2025 = policy_2025.resample("ME").mean()
    policy_2025.index = policy_2025.index.strftime("%Y-%m")
    gap_2025 = (short_2025[places] - policy_2025[places]).loc["2006-01":"2025-12"]
    out["lb-funding"] = {
        "type": "tabs",
        "title": "Three-month interbank rates and central bank policy rates",
        "subtitle": "United States, monthly average, January 2006 to December 2009; and the three-month interbank rate minus the policy rate in the United States, the euro area and the United Kingdom, in percentage points, 2006 to 2009 and January 2006 to December 2025",
        "note": [
            "The interbank rate is the monthly average of what banks paid to borrow for three months without collateral, as the OECD publishes it. The policy rate is the federal funds target, the European Central Bank's main refinancing rate and Bank Rate, averaged over the days of each month.",
            "Part of the gap in any month is the expected path of the policy rate over the next three months. In January 2008 the US gap was negative because the Federal Reserve cut by 1.25 percentage points within nine days and the monthly averages lag.",
            "From 16 December 2008 the federal funds target is a range of 0% to 0.25%, shown at its middle.",
            "The third tab runs the same gap to December 2025. In 2022 part of the gap came from central banks raising their rates quickly, since a three-month rate prices in the steps expected over those months. In December 2025 the US interbank rate was 3.74%, against 3.71% for the federal funds target averaged over the days of the month, with a cut to a range of 3.5% to 3.75% from 11 December.",
        ],
        "source": f"{OECD_RATE_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("United States", chart("line", "Three-month interbank rate and federal funds target", us, {"interbank": "Three-month interbank rate", "policy": "Federal funds target"}, "percent", 4, directLabels=False)),
            tab("Gap", chart("line", "Three-month interbank rate minus the policy rate", gap, {"United States": "United States", "Euro Area": "Euro area", "United Kingdom": "United Kingdom"}, "percent", 4)),
            tab("2006 to 2025", chart("line", "Three-month interbank rate minus the policy rate, 2006 to 2025", gap_2025, {"United States": "United States", "Euro Area": "Euro area", "United Kingdom": "United Kingdom"}, "percent", 4)),
        ],
    }

    # 3. the S&P 500: the fall from its high of 9 October 2007, and the days with a large move per year
    toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1927-12-30", end_date="2020-12-31", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Close"]
    if isinstance(close, pd.DataFrame):
        close = close["^GSPC"]
    close = close.dropna().astype(float).sort_index()
    close.index = close.index.astype(str)
    crisis_prices = close.loc["2007-10-09":"2013-03-28"]
    drawdown = crisis_prices / crisis_prices.iloc[0] - 1
    returns = close.pct_change().dropna()
    large = returns[returns.abs() >= 0.04]
    per_year = large.groupby(large.index.str[:4]).count().reindex([str(y) for y in range(1928, 2021)], fill_value=0)
    out["lb-stocks"] = {
        "type": "tabs",
        "title": "The S&P 500 after its high of October 2007",
        "subtitle": "Closing level against the close of 9 October 2007, daily, to 28 March 2013; and the number of trading days per year on which the index moved 4% or more, up or down, 1928 to 2020",
        "note": [
            "The first tab shows how far the index closed below its close of 9 October 2007 on each day. It is a price index, so dividends are left out. The series ends on 28 March 2013, the first close above the old high.",
            "The second tab counts the days on which the index closed 4% or more above or below the close of the day before. The S&P 500 had 90 companies until 1957 and about 500 after.",
        ],
        "source": INDEX_SOURCE,
        "tabs": [
            tab("Fall from the high", chart("line", "S&P 500 against its close of 9 October 2007", drawdown.to_frame("fall"), {"fall": "S&P 500"}, "percent", 4, area=True)),
            tab("Large daily moves", chart("bar", "Days with a move of 4% or more", per_year.to_frame("days"), {"days": "Days"}, "amount", 0)),
        ],
    }

    # 4. the response: policy rates, and the Federal Reserve's balance sheet
    rates = policy[places].loc["2007-01-02":"2009-12-31"].ffill()
    rates.index = rates.index.strftime("%Y-%m-%d")
    fed_all = wednesdays(economics.get_central_bank_balance_sheet(countries="United States")["United States"])
    fed = fed_all.loc["2008-01-02":"2009-12-30"]
    out["lb-response"] = {
        "type": "tabs",
        "title": "Central bank policy rates and the Federal Reserve's balance sheet",
        "subtitle": "Policy rates of the United States, the euro area and the United Kingdom, daily, 2 January 2007 to 31 December 2009; and total assets of the Federal Reserve, weekly, 2 January 2008 to 30 December 2009",
        "note": [
            "The US rate is the federal funds target, and from 16 December 2008 the middle of its range of 0% to 0.25%. The euro area rate is the main refinancing rate of the European Central Bank and the UK rate is Bank Rate.",
            "Each rate changes on the day the new rate took effect. The European Central Bank announced its cut of 8 October 2008 together with the others, and it applied from its operation of 15 October.",
            "The Federal Reserve's total assets are those of each Wednesday. They grow when it lends to banks, to other central banks and to its own lending programmes, and when it buys securities.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {FED_SOURCE}",
        "tabs": [
            tab("Policy rates", chart("line", "Central bank policy rates", rates, {"United States": "United States", "Euro Area": "Euro area", "United Kingdom": "United Kingdom"}, "percent", 4)),
            tab("Federal Reserve", chart("line", "Total assets of the Federal Reserve", fed.to_frame("assets"), {"assets": "Total assets"}, "usd", 0, area=True)),
        ],
    }

    # 5. how many countries had a banking crisis in each year
    crisis = economics.get_banking_crisis()
    crisis.index = crisis.index.astype(str)
    count = (crisis == 1).sum(axis=1)
    covered = crisis.notna().sum(axis=1)
    share = count / covered
    spread = pd.DataFrame({"count": count, "share": share}).loc["1870":"2023"]
    out["lb-crises"] = {
        "type": "tabs",
        "title": "Countries with a banking crisis",
        "subtitle": "Number of countries with a year marked as the start of a banking crisis, 1870 to 2023; and the same as a percentage of the countries in the database in that year",
        "note": [
            "The Global Macro Database marks the year in which a banking crisis starts, in the manner of Reinhart and Rogoff and of Laeven and Valencia: bank runs that lead to closures, mergers or public takeovers, or large-scale government help.",
            "The database follows 74 countries from 1870 to 1969 and about 160 from 1970. The second tab divides by the number of countries followed, which makes 1931 and 1914 the largest years.",
            "For the United States and Ireland the crisis is dated to 2007, so they are not among the 24 countries of 2008.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Countries", chart("bar", "Countries with a banking crisis starting in the year", spread, {"count": "Countries"}, "amount", 0)),
            tab("Share of countries", chart("bar", "Share of the countries in the database", spread, {"share": "Share of countries"}, "percent", 4)),
        ],
    }

    # 6. then and now: March 2020
    high_2007 = close.loc["2007-10-09":"2009-03-09"]
    high_2020 = close.loc["2020-02-19":"2020-12-31"]
    days = len(high_2020)
    path_2007 = (high_2007 / high_2007.iloc[0] - 1).reset_index(drop=True)
    path_2020 = (high_2020 / high_2020.iloc[0] - 1).reset_index(drop=True)
    paths = pd.DataFrame({"2007": path_2007, "2020": path_2020})
    fed_2020 = fed_all.loc["2020-01-01":"2020-12-30"]
    us_rate = policy["United States"].dropna()
    us_rate.index = us_rate.index.strftime("%Y-%m-%d")
    rate_2020 = us_rate.loc["2019-07-01":"2020-12-31"]
    out["lb-then-now"] = {
        "type": "tabs",
        "title": "The S&P 500 after two highs, and the Federal Reserve in 2020",
        "subtitle": f"S&P 500 against its closes of 9 October 2007 and 19 February 2020, by trading day after the high, to 9 March 2009 and to 31 December 2020; total assets of the Federal Reserve, weekly, 1 January to 30 December 2020; and the federal funds target, daily, 1 July 2019 to 31 December 2020",
        "note": [
            f"Day 0 is the high of each episode: 9 October 2007 and 19 February 2020. The 2007 line runs to its low of 9 March 2009, {len(high_2007) - 1} trading days later, and the 2020 line ends on 31 December 2020, after {days - 1} trading days.",
            "The index is a price index, without dividends.",
            "The policy rate is the middle of the target range for the federal funds rate. The Federal Reserve's total assets are those of each Wednesday.",
        ],
        "source": f"{INDEX_SOURCE}; {FED_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("S&P 500", chart("line", "S&P 500 against its high, by trading day", paths, {"2007": "After 9 October 2007", "2020": "After 19 February 2020"}, "percent", 4, xname="Trading days after the high")),
            tab("Federal Reserve", chart("line", "Total assets of the Federal Reserve", fed_2020.to_frame("assets"), {"assets": "Total assets"}, "usd", 0, area=True)),
            tab("Policy rate", chart("line", "Federal funds target, middle of the range", rate_2020.to_frame("rate"), {"rate": "Policy rate"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    steps = {place: {day: rate for day, rate in rates[place][rates[place].diff() != 0].items()} for place in places}
    full_2007 = close.loc["2007-10-09":"2013-03-28"]
    facts = {
        "houses 2007Q1=100": houses.round(1).to_dict("index"),
        "nominal peak/trough": (houses["nominal"].idxmax(), houses["nominal"].loc["2007Q1":].idxmin(), houses["nominal"].min() if False else houses["nominal"].loc["2007Q1":].min() / houses["nominal"].max() - 1),
        "real peak/trough": (houses["real"].idxmax(), houses["real"].loc["2006Q1":].idxmin(), houses["real"].loc["2006Q1":].min() / houses["real"].max() - 1),
        "nominal 2008Q3 vs peak": houses["nominal"]["2008Q3"] / houses["nominal"].max() - 1,
        "nominal 2000Q1 to 2007Q1": nominal["2007Q1"] / nominal["2000Q1"] - 1,
        "real 2000Q1 to 2006Q1": real["2006Q1"] / real["2000Q1"] - 1,
        "income": income.round(1).to_dict(),
        "income max": (income.idxmax(), income.max()),
        "us funding": us.round(4).to_dict("index"),
        "gap": gap.round(4).to_dict("index"),
        "gap avg 2006-01 to 2007-06": gap.loc["2006-01":"2007-06"].mean().round(5).to_dict(),
        "gap max": (gap.idxmax().to_dict(), gap.max().round(4).to_dict()),
        "us gap first month below 0.25 after 2008-10": next((m for m, v in gap["United States"].loc["2008-11":].items() if v < 0.0025), None),
        "sp high, low": (full_2007.idxmax(), full_2007.max(), full_2007.idxmin(), full_2007.min(), full_2007.min() / full_2007.iloc[0] - 1),
        "sp days": {d: (close[d], round(close[d] / close["2007-10-09"] - 1, 4), round(close[d] / close["2008-09-12"] - 1, 4)) for d in ["2008-09-12", "2008-09-15", "2008-09-29", "2008-10-10", "2008-11-20", "2008-12-31", "2009-03-09", "2013-03-28"]},
        "sp returns": returns.loc[["2008-09-15", "2008-09-17", "2008-09-29", "2008-10-09", "2008-10-13", "2008-10-15", "2008-10-28", "2008-12-01"]].round(4).to_dict(),
        "large days 2008 before/after 15 Sep": (int((large.loc["2008-01-01":"2008-09-12"]).count()), int(large.loc["2008-09-15":"2008-12-31"].count())),
        "large days per year (non-zero)": {y: int(v) for y, v in per_year.items() if v},
        "large days 1934-2007 total": int(per_year.loc["1934":"2007"].sum()),
        "large days 1950-2007 total": int(per_year.loc["1950":"2007"].sum()),
        "steps": steps,
        "fed bn": (fed / 1e9).round(0).to_dict(),
        "fed max": (fed.idxmax(), fed.max() / 1e9),
        "crisis count top": count.sort_values(ascending=False).head(8).to_dict(),
        "crisis share top": share.sort_values(ascending=False).head(6).round(4).to_dict(),
        "covered": covered.loc[["1870", "1931", "1969", "1970", "2008"]].to_dict(),
        "crisis 2007": [c for c in crisis.columns if crisis.loc["2007", c] == 1],
        "crisis 2008": [c for c in crisis.columns if crisis.loc["2008", c] == 1],
        "crisis 2001-2006 total": int(count.loc["2001":"2006"].sum()),
        "crisis 1999-2006 total": int(count.loc["1999":"2006"].sum()),
        "paths days": days,
        "lehman day number": list(high_2007.index).index("2008-09-12"),
        "paths min": (paths.idxmin().to_dict(), paths.min().round(4).to_dict()),
        "paths end": (paths["2007"].iloc[-1], paths["2020"].dropna().iloc[-1]),
        "2020 low, back": (high_2020.idxmin(), high_2020.min() / high_2020.iloc[0] - 1, next(d for d, v in high_2020.loc[high_2020.idxmin():].items() if v >= high_2020.iloc[0])),
        "2020 trading days to low / to back": (list(high_2020.index).index(high_2020.idxmin()), next(i for i, v in enumerate(high_2020) if i > 30 and v >= high_2020.iloc[0])),
        "2007 trading days to low / to back": (list(full_2007.index).index(full_2007.idxmin()), len(full_2007) - 1),
        "large days 2020": returns.loc["2020-01-01":"2020-12-31"][returns.loc["2020-01-01":"2020-12-31"].abs() >= 0.04].round(4).to_dict(),
        "fed 2020 bn": (fed_2020 / 1e9).round(0).to_dict(),
        "rate 2020 steps": rate_2020[rate_2020.diff() != 0].to_dict(),
        "gap 2020": gap_all["United States"].loc["2020-01":"2020-06"].round(4).to_dict(),
        "gap 2025-12": gap_2025.loc["2025-12"].round(4).to_dict(),
        "us 2025-12": (short_2025["United States"].loc["2025-12"], policy_2025["United States"].loc["2025-12"]),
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

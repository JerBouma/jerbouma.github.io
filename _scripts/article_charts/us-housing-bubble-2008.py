"""The charts of /articles/us-housing-bubble-2008.

Writes assets/data/article-charts/us-housing-bubble-2008.json and nothing else.
Every series (OECD, Bank for International Settlements, Freddie Mac, Census Bureau, Bureau of Labor
Statistics, FHFA) comes through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/us-housing-bubble-2008.py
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

SLUG = "us-housing-bubble-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
COUNTRY = "United States"

OECD_HOUSE_SOURCE = "OECD, Analytical house price indicators"
BIS_CREDIT_SOURCE = "Bank for International Settlements, total credit to the non-financial sector"
BIS_DSR_SOURCE = "Bank for International Settlements, debt service ratios"
MORTGAGE_SOURCE = "Freddie Mac, Primary Mortgage Market Survey"
POLICY_SOURCE = "Bank for International Settlements, central bank policy rates"
OECD_RATE_SOURCE = "OECD, long-term interest rates"
STARTS_SOURCE = "US Census Bureau, New Residential Construction"
LABOUR_SOURCE = "US Bureau of Labor Statistics, Current Population Survey"
NMDB_SOURCE = "Federal Housing Finance Agency, National Mortgage Database"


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
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def monthly_average(series):
    """The average of a weekly or daily series per calendar month, labelled 2006-07."""
    series = text_index(series)
    return series.groupby(series.index.str[:7]).mean()


def month_end(series):
    """The last value of a daily series in each calendar month, labelled 2006-07."""
    series = text_index(series)
    return series.groupby(series.index.str[:7]).last()


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1970-01-01", end_date="2024-12-31")

    # 1. house prices in money and after inflation
    nominal = text_index(economics.get_house_prices(countries=COUNTRY, quarterly=True))[COUNTRY]
    real = text_index(economics.get_house_prices(countries=COUNTRY, quarterly=True, inflation_adjusted=True))[COUNTRY]
    prices = pd.DataFrame({"nominal": nominal, "real": real}).loc["1975Q1":"2019Q4"]
    peak = prices["nominal"].loc[:"2012Q4"].idxmax()
    low = prices["nominal"].loc[peak:].idxmin()
    real_peak = prices["real"].loc[:"2012Q4"].idxmax()
    real_low = prices["real"].loc[real_peak:].idxmin()
    growth = prices["nominal"] / prices["nominal"].shift(4) - 1
    facts["prices"] = {
        "peak": peak,
        "low": low,
        "fall": prices["nominal"][low] / prices["nominal"][peak] - 1,
        "real_peak": real_peak,
        "real_low": real_low,
        "real_fall": prices["real"][real_low] / prices["real"][real_peak] - 1,
        "rise_1997Q1_to_peak": prices["nominal"][peak] / prices["nominal"]["1997Q1"] - 1,
        "real_rise_1997Q1_to_real_peak": prices["real"][real_peak] / prices["real"]["1997Q1"] - 1,
        "real_rise_1975Q1_to_1997Q1": prices["real"]["1997Q1"] / prices["real"]["1975Q1"] - 1,
        "low_equals_level_of": prices["nominal"].loc[:peak][prices["nominal"].loc[:peak] >= prices["nominal"][low]].index[0],
        "real_low_equals_level_of": prices["real"].loc[:real_peak][prices["real"].loc[:real_peak] >= prices["real"][real_low]].index[0],
        "nominal_back_above_peak": prices["nominal"].loc[low:][prices["nominal"].loc[low:] > prices["nominal"][peak]].index[0],
        "real_2019Q4_vs_peak": prices["real"]["2019Q4"] / prices["real"][real_peak] - 1,
        "fastest_year": (growth.loc["1997Q1":"2008Q4"].idxmax(), growth.loc["1997Q1":"2008Q4"].max()),
        "quarters_falling_over_a_year_1975_2006": int((growth.loc["1976Q1":"2006Q4"] < 0).sum()),
        "real_high_before_1997": (prices["real"].loc[:"1996Q4"].idxmax(), prices["real"].loc[:"1996Q4"].max() / prices["real"]["1997Q1"]),
    }
    rebased = prices / prices.loc[peak] * 100

    # the same index up to the fourth quarter of 2025, where it stands at the end of the data
    recent = Economics(start_date="1970-01-01", end_date="2025-12-31")
    nominal_2025 = text_index(recent.get_house_prices(countries=COUNTRY, quarterly=True))[COUNTRY]
    real_2025 = text_index(recent.get_house_prices(countries=COUNTRY, quarterly=True, inflation_adjusted=True))[COUNTRY]
    longer = pd.DataFrame({"nominal": nominal_2025, "real": real_2025}).loc["1975Q1":"2025Q4"]
    real_past_peak = longer["real"].loc[real_peak:]
    facts["where_it_stands"] = {
        "end": longer.index[-1],
        "nominal_vs_peak": longer["nominal"].iloc[-1] / longer["nominal"][peak] - 1,
        "real_vs_real_peak": longer["real"].iloc[-1] / longer["real"][real_peak] - 1,
        "real_back_above_peak": real_past_peak[real_past_peak > longer["real"][real_peak]].index[0],
    }
    longer = longer / longer.loc[peak] * 100
    names = {"nominal": "Nominal", "real": "After inflation"}
    out["hb-prices"] = {
        "type": "tabs",
        "title": "House prices in the United States",
        "subtitle": "Quarterly, seasonally adjusted, first quarter of 1975 to fourth quarter of 2019 and to fourth quarter of 2025, first quarter of 2007 = 100",
        "note": [
            "The nominal index follows the prices paid for homes. The real index divides it by the deflator of consumer spending, so it shows prices after inflation. Both are set to 100 in the first quarter of 2007, the quarter in which the nominal index was highest before the fall.",
            "The index is a national average of repeat sales of single-family homes with a conforming mortgage. Indices that weigh homes by value and include homes bought with subprime and jumbo loans, such as the S&P CoreLogic Case-Shiller index, rose further and fell further.",
            "Florida, Arizona, Nevada and California rose and fell far more than the national average, and much of the middle of the country hardly had a boom.",
        ],
        "source": OECD_HOUSE_SOURCE,
        "tabs": [
            tab("1975 to 2019", chart("line", "House prices, nominal and after inflation", rebased, names, "number", 1)),
            tab("1975 to 2025", chart("line", "House prices, nominal and after inflation", longer, names, "number", 1)),
        ],
    }

    # 2. prices against rents and incomes, and the rise split into rents and the ratio
    to_rent = text_index(economics.get_house_prices(countries=COUNTRY, quarterly=True, measure="price_to_rent"))[COUNTRY]
    to_income = text_index(economics.get_house_prices(countries=COUNTRY, quarterly=True, measure="price_to_income"))[COUNTRY]
    rents = text_index(economics.get_rent_prices(countries=COUNTRY, quarterly=True))[COUNTRY]
    ratios = pd.DataFrame({"rent": to_rent, "income": to_income}).loc["1975Q1":"2019Q4"]
    ratios = ratios / ratios.loc["1975Q1":"1999Q4"].mean() * 100
    split = pd.DataFrame({"prices": nominal, "rents": rents}).loc["1997Q1":"2012Q4"]
    split = split / split.loc["1997Q1"] * 100
    rent_peak = ratios["rent"].loc[:"2012Q4"].idxmax()
    income_peak = ratios["income"].loc["1990Q1":"2012Q4"].idxmax()
    facts["valuation"] = {
        "to_rent_peak": (rent_peak, ratios["rent"][rent_peak]),
        "to_rent_high_before_1997": (ratios["rent"].loc[:"1996Q4"].idxmax(), ratios["rent"].loc[:"1996Q4"].max()),
        "to_rent_low_before_1997": (ratios["rent"].loc[:"1996Q4"].idxmin(), ratios["rent"].loc[:"1996Q4"].min()),
        "to_rent_1997Q1": ratios["rent"]["1997Q1"],
        "to_rent_low_after": (ratios["rent"].loc[rent_peak:].idxmin(), ratios["rent"].loc[rent_peak:].min()),
        "to_rent_2019Q4": ratios["rent"]["2019Q4"],
        "to_income_peak": (income_peak, ratios["income"][income_peak]),
        "to_income_high_before_1997": (ratios["income"].loc[:"1996Q4"].idxmax(), ratios["income"].loc[:"1996Q4"].max()),
        "to_income_1997Q1": ratios["income"]["1997Q1"],
        "to_income_low_after": (ratios["income"].loc[income_peak:].idxmin(), ratios["income"].loc[income_peak:].min()),
        "prices_1997Q1_to_2006Q1": split["prices"]["2006Q1"] / 100 - 1,
        "rents_1997Q1_to_2006Q1": split["rents"]["2006Q1"] / 100 - 1,
        "ratio_1997Q1_to_2006Q1": to_rent["2006Q1"] / to_rent["1997Q1"] - 1,
        "prices_1997Q1_to_2007Q1": split["prices"]["2007Q1"] / 100 - 1,
        "rents_1997Q1_to_2007Q1": split["rents"]["2007Q1"] / 100 - 1,
        "rents_2007Q1_to_2011Q2": rents["2011Q2"] / rents["2007Q1"] - 1,
        "rents_per_year_1997_2007": (rents["2007Q1"] / rents["1997Q1"]) ** (1 / 10) - 1,
    }
    out["hb-valuation"] = {
        "type": "tabs",
        "title": "House prices against rents and incomes in the United States",
        "subtitle": "House prices divided by rents and by disposable income per person, quarterly, first quarter of 1975 to fourth quarter of 2019, average of 1975 to 1999 = 100; and nominal house prices and rents, first quarter of 1997 to fourth quarter of 2012, first quarter of 1997 = 100",
        "note": [
            "The price-to-rent ratio divides the house price index by the rent component of the consumer price index. The price-to-income ratio divides it by disposable income per person. Both are set to 100 at their average of 1975 to 1999, so a value of 130 means homes cost 30% more against rents or incomes than on average in those 25 years.",
            "A house price is the price-to-rent ratio times the rent, so the second tab splits the rise in prices into those two parts.",
        ],
        "source": OECD_HOUSE_SOURCE,
        "tabs": [
            tab("Against rents and incomes", chart("line", "House prices against rents and against incomes", ratios, {"rent": "Price to rent", "income": "Price to income"}, "number", 1)),
            tab("Prices and rents", chart("line", "Nominal house prices and rents", split, {"prices": "House prices", "rents": "Rents"}, "number", 1)),
        ],
    }

    # 3. what it cost to borrow: the mortgage rate, the Fed's rate and the ten-year yield
    mortgage = monthly_average(economics.get_mortgage_rate_30_year()[COUNTRY])
    policy = month_end(economics.get_central_bank_policy_rate(countries=COUNTRY)[COUNTRY])
    ten_year = text_index(economics.get_long_term_interest_rate(countries=COUNTRY, period="monthly"))[COUNTRY]
    rates = pd.DataFrame({"mortgage": mortgage, "policy": policy, "ten_year": ten_year})
    boom = rates.loc["2000-01":"2009-12"]
    long_run = rates[["mortgage"]].loc["1975-01":"2009-12"]
    facts["rates"] = {
        "mortgage_high_2000": (boom["mortgage"].loc[:"2001-12"].idxmax(), boom["mortgage"].loc[:"2001-12"].max()),
        "mortgage_low": (boom["mortgage"].loc[:"2007-12"].idxmin(), boom["mortgage"].loc[:"2007-12"].min()),
        "mortgage_2004_06": boom["mortgage"]["2004-06"],
        "mortgage_2006_06": boom["mortgage"]["2006-06"],
        "mortgage_high_2004_2007": (boom["mortgage"].loc["2004-06":"2007-12"].idxmax(), boom["mortgage"].loc["2004-06":"2007-12"].max()),
        "policy_2000_12": boom["policy"]["2000-12"],
        "policy_2003_06": boom["policy"]["2003-06"],
        "policy_2004_05": boom["policy"]["2004-05"],
        "policy_2006_06": boom["policy"]["2006-06"],
        "ten_year_2004_06": boom["ten_year"]["2004-06"],
        "ten_year_2006_06": boom["ten_year"]["2006-06"],
        "mortgage_avg_1975_1999": long_run["mortgage"].loc[:"1999-12"].mean(),
        "mortgage_avg_2003_2005": long_run["mortgage"].loc["2003-01":"2005-12"].mean(),
        "mortgage_peak": (long_run["mortgage"].idxmax(), long_run["mortgage"].max()),
        "lowest_since_start": (mortgage.loc[:"2003-06"].idxmin(), mortgage.index[0]),
    }
    out["hb-rates"] = {
        "type": "tabs",
        "title": "Mortgage rate, policy rate and ten-year yield in the United States",
        "subtitle": "Average rate on a new 30-year fixed mortgage and ten-year government bond yield, monthly averages, and the Federal Reserve's target for the federal funds rate at the end of the month, January 2000 to December 2009; and the mortgage rate from January 1975 to December 2009",
        "note": [
            "The mortgage rate is what lenders offered on a 30-year fixed-rate loan to a borrower with good credit and a 20% down payment, averaged over the weeks of each month. Subprime borrowers and borrowers with an adjustable rate paid different rates, and those are not in this series.",
            "At 5.23%, the low of June 2003, the same monthly payment on a 30-year loan carries a loan about 40% larger than at 8.52%, the rate of May 2000 (the standard annuity formula for 360 monthly payments).",
            "The policy rate is the Federal Reserve's target for the federal funds rate on the last day of the month. From 16 December 2008 the target is a range of 0% to 0.25%, shown at its midpoint.",
        ],
        "source": f"{MORTGAGE_SOURCE}; {POLICY_SOURCE}; {OECD_RATE_SOURCE}",
        "tabs": [
            tab("2000 to 2009", chart("line", "Mortgage rate, policy rate and ten-year yield", boom, {"mortgage": "30-year mortgage", "ten_year": "Ten-year yield", "policy": "Policy rate"}, "percent", 4)),
            tab("Mortgage rate since 1975", chart("line", "Rate on a new 30-year fixed mortgage", long_run, {"mortgage": "30-year mortgage"}, "percent", 4, area=True)),
        ],
    }

    # 4. what households owed, and what the debt cost them each year
    debt = text_index(economics.get_credit_to_gdp_ratio(countries=COUNTRY, borrowers="households"))[COUNTRY]
    service = text_index(economics.get_debt_service_ratio(countries=COUNTRY, borrowers="households"))[COUNTRY]
    owed = debt.loc["1975Q1":"2019Q4"]
    paid = service.loc["1999Q1":"2019Q4"]
    debt_peak = owed.idxmax()
    facts["debt"] = {
        "debt_1975Q1": owed["1975Q1"],
        "debt_1997Q1": owed["1997Q1"],
        "debt_2001Q1": owed["2001Q1"],
        "debt_2007Q1": owed["2007Q1"],
        "debt_peak": (debt_peak, owed[debt_peak], owed[owed == owed[debt_peak]].index.tolist()),
        "debt_2019Q4": owed["2019Q4"],
        "points_1975_1997": (owed["1997Q1"] - owed["1975Q1"]) * 100,
        "points_1997_peak": (owed[debt_peak] - owed["1997Q1"]) * 100,
        "service_1999Q1": paid["1999Q1"],
        "service_peak": (paid.idxmax(), paid.max(), paid[paid == paid.max()].index.tolist()),
        "service_2019Q4": paid["2019Q4"],
        "service_low": (paid.idxmin(), paid.min()),
    }
    out["hb-debt"] = {
        "type": "tabs",
        "title": "Household debt and debt service in the United States",
        "subtitle": "Loans and debt securities owed by households as a percentage of GDP, quarterly, first quarter of 1975 to fourth quarter of 2019; and interest and repayments as a percentage of household income, first quarter of 1999 to fourth quarter of 2019",
        "note": [
            "Household debt counts every loan a household owes, whoever the lender is: a bank, a mortgage company or the investors in a mortgage bond. Mortgages are the largest part of it.",
            "The debt service ratio is the interest and repayments households pay in a year as a share of their disposable income before interest. It rises with the amount borrowed and with the rate paid on it.",
        ],
        "source": f"{BIS_CREDIT_SOURCE}; {BIS_DSR_SOURCE}",
        "tabs": [
            tab("Debt", chart("line", "Household debt, percentage of GDP", owed.to_frame("debt"), {"debt": "Household debt"}, "percent", 4, area=True)),
            tab("Debt service", chart("line", "Household debt service, percentage of income", paid.to_frame("service"), {"service": "Debt service ratio"}, "percent", 4, area=True)),
        ],
    }

    # 5. the bust: building, jobs and output
    starts = text_index(economics.get_housing_starts()[COUNTRY])
    starts.index = starts.index.str[:7]
    unemployment = text_index(economics.get_unemployment_rate(countries=COUNTRY))[COUNTRY]
    growth_gdp = text_index(economics.get_gross_domestic_product_growth(countries=COUNTRY, year_over_year=True))[COUNTRY]
    building = starts.loc["1990-01":"2015-12"]
    jobs = unemployment.loc["2000-01":"2015-12"]
    yearly_starts = building.groupby(building.index.str[:4]).mean()
    facts["bust"] = {
        "starts_peak": (building.idxmax(), building.max()),
        "starts_low": (building.idxmin(), building.min()),
        "starts_fall": building.min() / building.max() - 1,
        "starts_avg_1990_1999": building.loc["1990-01":"1999-12"].mean(),
        "starts_avg_2005": yearly_starts["2005"],
        "starts_avg_2009": yearly_starts["2009"],
        "starts_avg_2015": yearly_starts["2015"],
        "starts_lowest_since": starts.loc[:"2009-03"].min(),
        "starts_first_month": starts.index[0],
        "unemployment_low": (jobs.loc["2005-01":"2008-12"].idxmin(), jobs.loc["2005-01":"2008-12"].min()),
        "unemployment_2007_03": jobs["2007-03"],
        "unemployment_high": (jobs.idxmax(), jobs.max()),
        "unemployment_back_at_5": jobs.loc["2009-10":][jobs.loc["2009-10":] <= 0.05].index[0],
        "gdp_low": (growth_gdp.loc["2007Q1":"2010Q4"].idxmin(), growth_gdp.loc["2007Q1":"2010Q4"].min()),
        "gdp_quarters_below_zero": growth_gdp.loc["2007Q1":"2010Q4"][growth_gdp.loc["2007Q1":"2010Q4"] < 0].index.tolist(),
    }
    out["hb-bust"] = {
        "type": "tabs",
        "title": "Housing starts and unemployment in the United States",
        "subtitle": "New privately owned homes started, thousands at a seasonally adjusted annual rate, monthly, January 1990 to December 2015; and the unemployed as a percentage of the labour force, seasonally adjusted, January 2000 to December 2015",
        "note": [
            "Housing starts count the homes on which building began in a month, multiplied to a yearly pace. A value of 2,000 means that a year at that month's pace would add 2 million homes.",
            "The unemployment rate counts people without work who are looking for it, as a share of everyone working or looking. People who stopped looking are not in it.",
        ],
        "source": f"{STARTS_SOURCE}; {LABOUR_SOURCE}",
        "tabs": [
            tab("Housing starts", chart("line", "Housing starts, thousands at an annual rate", building.to_frame("starts"), {"starts": "Housing starts"}, "number", 0, area=True)),
            tab("Unemployment", chart("line", "Unemployment rate", jobs.to_frame("rate"), {"rate": "Unemployment rate"}, "percent", 4, area=True)),
        ],
    }

    # 6. then and now: the rise of 2020 to 2022 and the mortgage rate of 2023
    later = pd.DataFrame({"nominal": nominal, "real": real}).loc["2015Q1":"2024Q4"]
    later = later / later.loc["2019Q4"] * 100
    ratio_later = (to_rent / to_rent.loc["1975Q1":"1999Q4"].mean() * 100).loc["2015Q1":"2024Q4"]
    outstanding = text_index(economics.get_outstanding_mortgage_rates())
    borrowing = pd.DataFrame({"new": outstanding["Market Rate"], "existing": outstanding["Average Rate"]}).loc["2015Q1":"2024Q4"]
    burden = pd.DataFrame({"debt": debt, "service": service}).loc["2015Q1":"2024Q4"]
    recent_mortgage = mortgage.loc["2019-01":"2024-12"]
    real_later = later["real"]
    real_high_2022 = real_later.loc["2022Q1":"2022Q4"].idxmax()
    facts["then_now"] = {
        "rise_2019Q4_to_2022Q2": later["nominal"]["2022Q2"] / 100 - 1,
        "real_rise_2019Q4_to_2022Q2": later["real"]["2022Q2"] / 100 - 1,
        "nominal_quarters_falling": later["nominal"].loc["2020Q1":][later["nominal"].loc["2020Q1":].diff() < 0].index.tolist(),
        "nominal_2022Q2_to_2022Q3": later["nominal"]["2022Q3"] / later["nominal"]["2022Q2"] - 1,
        "real_high_2022": real_high_2022,
        "real_low_after": (real_later.loc[real_high_2022:].idxmin(), real_later.loc[real_high_2022:].min() / real_later[real_high_2022] - 1),
        "nominal_2022Q2_to_2024Q4": later["nominal"]["2024Q4"] / later["nominal"]["2022Q2"] - 1,
        "real_2022Q2_to_2024Q4": later["real"]["2024Q4"] / later["real"]["2022Q2"] - 1,
        "to_rent_peak": (ratio_later.idxmax(), ratio_later.max()),
        "to_rent_2019Q4": ratio_later["2019Q4"],
        "to_rent_2024Q4": ratio_later["2024Q4"],
        "to_rent_2006Q1": ratios["rent"]["2006Q1"],
        "mortgage_low": (recent_mortgage.idxmin(), recent_mortgage.min()),
        "mortgage_high": (recent_mortgage.idxmax(), recent_mortgage.max()),
        "mortgage_2024_12": recent_mortgage["2024-12"],
        "policy_2022_02": policy["2022-02"],
        "policy_2023_07": policy["2023-07"],
        "existing_2021Q4": borrowing["existing"]["2021Q4"],
        "existing_2023Q4": borrowing["existing"]["2023Q4"],
        "existing_2024Q4": borrowing["existing"]["2024Q4"],
        "new_2023Q4": borrowing["new"]["2023Q4"],
        "gap_high": ((borrowing["new"] - borrowing["existing"]).idxmax(), (borrowing["new"] - borrowing["existing"]).max()),
        "share_below_4_2022Q1": outstanding["Below 3%"]["2022Q1"] + outstanding["3% to 4%"]["2022Q1"],
        "debt_2019Q4": burden["debt"]["2019Q4"],
        "debt_2022Q2": burden["debt"]["2022Q2"],
        "debt_2024Q4": burden["debt"]["2024Q4"],
        "service_2022Q2": burden["service"]["2022Q2"],
        "service_2024Q4": burden["service"]["2024Q4"],
        "service_high_2020_2024": (burden["service"].loc["2020Q1":].idxmax(), burden["service"].loc["2020Q1":].max()),
        "starts_avg_2020_2022": starts.loc["2020-01":"2022-12"].mean(),
        "starts_high_2020_2024": (starts.loc["2020-01":"2024-12"].idxmax(), starts.loc["2020-01":"2024-12"].max()),
        "unemployment_high_2022_2024": (unemployment.loc["2022-01":"2024-12"].idxmax(), unemployment.loc["2022-01":"2024-12"].max()),
    }
    out["hb-then-now"] = {
        "type": "tabs",
        "title": "House prices, mortgage rates and household debt in the United States",
        "subtitle": "Quarterly, first quarter of 2015 to fourth quarter of 2024: house prices with the fourth quarter of 2019 = 100; the rate on a new 30-year fixed mortgage and the average rate on all outstanding mortgages; and household debt as a percentage of GDP",
        "note": [
            "The rate on a new mortgage is the quarterly average of Freddie Mac's weekly survey. The rate on existing mortgages is the average contract rate of all mortgages outstanding at the end of the quarter, from the National Mortgage Database. Most American mortgages have a rate that is fixed for 30 years, so the second line moves slowly.",
            "Household debt counts every loan a household owes, whoever the lender is, as a share of GDP.",
        ],
        "source": f"{OECD_HOUSE_SOURCE}; {MORTGAGE_SOURCE}; {NMDB_SOURCE}; {BIS_CREDIT_SOURCE}",
        "tabs": [
            tab("Prices", chart("line", "House prices, nominal and after inflation", later, {"nominal": "Nominal", "real": "After inflation"}, "number", 1)),
            tab("Mortgage rates", chart("line", "Rate on a new mortgage and average rate on existing mortgages", borrowing, {"new": "New mortgage", "existing": "Existing mortgages"}, "percent", 4)),
            tab("Household debt", chart("line", "Household debt, percentage of GDP", burden[["debt"]], {"debt": "Household debt"}, "percent", 4, area=True)),
        ],
    }
    return out, facts


def main() -> None:
    built, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": built}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    for section, items in facts.items():
        print(f"[{section}]")
        for name, value in items.items():
            print(f"  {name}: {value}")


if __name__ == "__main__":
    main()

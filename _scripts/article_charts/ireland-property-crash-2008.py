"""The charts of /articles/ireland-property-crash-2008.

Writes assets/data/article-charts/ireland-property-crash-2008.json and nothing else.
Every series (OECD, Eurostat, Bank for International Settlements, Global Macro Database) comes through
the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ireland-property-crash-2008.py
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

SLUG = "ireland-property-crash-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

OECD_HOUSE_SOURCE = "OECD, Analytical house price indicators"
BIS_HOUSE_SOURCE = "Bank for International Settlements, residential property prices (National Bureau of Statistics of China, 70 cities)"
BIS_CREDIT_SOURCE = "Bank for International Settlements, total credit to the non-financial sector"
LABOUR_SOURCE = "Eurostat, unemployment by sex and age, monthly"
GDP_SOURCE = "Eurostat, quarterly national accounts"
OECD_RATE_SOURCE = "OECD, long-term interest rates"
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


def text_index(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
    three = ["Ireland", "Spain", "United States"]

    # 1. house prices: in money, after inflation, against incomes and next to Spain and the US
    nominal_all = text_index(economics.get_house_prices(countries=[*three, "China"], quarterly=True))
    real_all = text_index(economics.get_house_prices(countries=["Ireland", "China"], quarterly=True, inflation_adjusted=True))
    to_income = text_index(economics.get_house_prices(countries="Ireland", quarterly=True, measure="price_to_income"))["Ireland"]
    houses = pd.DataFrame({"nominal": nominal_all["Ireland"], "real": real_all["Ireland"]}).loc["1995Q1":"2016Q4"]
    peak_quarter = houses["nominal"].idxmax()
    houses = houses / houses.loc[peak_quarter] * 100
    # the same two indices up to the end of 2025, with the same 2007 peak at 100
    houses_2025 = pd.DataFrame({"nominal": nominal_all["Ireland"], "real": real_all["Ireland"]}).loc["1995Q1":"2025Q4"]
    houses_2025 = houses_2025 / houses_2025.loc[peak_quarter] * 100
    income = to_income.loc["1995Q1":"2016Q4"]
    income = income / income.mean() * 100
    countries = nominal_all[three].loc["1995Q1":"2016Q4"]
    countries = countries / countries.loc["1995Q1"] * 100
    out["ie-houses"] = {
        "type": "tabs",
        "title": "House prices in Ireland",
        "subtitle": "Quarterly, seasonally adjusted, first quarter of 1995 to fourth quarter of 2016 and, in the second tab, to fourth quarter of 2025, second quarter of 2007 = 100; house prices against disposable income per person, average of 1995 to 2016 = 100; and nominal house prices in Ireland, Spain and the United States, first quarter of 1995 = 100",
        "note": [
            "The nominal index follows the prices paid for homes. The real index divides it by the deflator of consumer spending, so it shows prices after inflation. Both are set to 100 in the second quarter of 2007, the quarter in which the nominal index was highest.",
            "In the last quarter of 2025 the nominal index stood at 123.2 and the real index at 94.9, both against the second quarter of 2007. The nominal index first passed its 2007 peak in the third quarter of 2022.",
            "The third tab divides the nominal index by disposable income per person. A value of 120 means homes cost 20% more against incomes than on average over the 22 years shown.",
            "The index is a national average. Prices in Dublin rose further and fell further than prices in the rest of the country.",
        ],
        "source": OECD_HOUSE_SOURCE,
        "tabs": [
            tab("Prices, 1995 to 2016", chart("line", "House prices, nominal and after inflation, 1995 to 2016", houses, {"nominal": "Nominal", "real": "After inflation"}, "number", 1)),
            tab("Prices, 1995 to 2025", chart("line", "House prices, nominal and after inflation, 1995 to 2025", houses_2025, {"nominal": "Nominal", "real": "After inflation"}, "number", 1)),
            tab("Against incomes", chart("line", "House prices against disposable income per person", income.to_frame("ratio"), {"ratio": "Price to income"}, "number", 1)),
            tab("Three countries", chart("line", "Nominal house prices in Ireland, Spain and the United States", countries, {"Ireland": "Ireland", "Spain": "Spain", "United States": "United States"}, "number", 1)),
        ],
    }

    # 2. how much of the economy went into buildings, machines and other fixed assets
    fixed = text_index(economics.get_fixed_investment_to_gdp_ratio(countries=["Ireland", "Spain", "Germany", "China"]))
    building = fixed[["Ireland", "Spain", "Germany"]].loc["1995":"2014"]
    out["ie-building"] = {
        "type": "line",
        "title": "Fixed investment in Ireland, Spain and Germany",
        "subtitle": "Gross fixed capital formation as a percentage of GDP, yearly, 1995 to 2014",
        "note": [
            "Fixed investment is what a country spends in a year on homes, other buildings, roads, machines and software. It is wider than construction, which made up most of the rise in Ireland and Spain.",
            "The series stops in 2014. From 2015 the Irish figures are raised by the patents and aircraft that multinational companies book in Ireland, and they no longer say much about building.",
        ],
        "source": GMDB_SOURCE,
        **{k: v for k, v in chart("line", "", building, {"Ireland": "Ireland", "Spain": "Spain", "Germany": "Germany"}, "percent", 4).items() if k in ("x", "series", "format")},
    }

    # 3. what households, and households and companies together, owed
    household = text_index(economics.get_credit_to_gdp_ratio(countries=three, borrowers="households")).loc["2002Q1":"2014Q4"]
    private = text_index(economics.get_credit_to_gdp_ratio(countries=[*three, "China"], borrowers="private"))
    private_three = private[three].loc["1995Q1":"2014Q4"]
    out["ie-credit"] = {
        "type": "tabs",
        "title": "Debt of households and companies in Ireland, Spain and the United States",
        "subtitle": "Loans and debt securities owed by households as a percentage of GDP, quarterly, first quarter of 2002 to fourth quarter of 2014; and by households and non-financial companies together, first quarter of 1995 to fourth quarter of 2014",
        "note": [
            "The figures count every loan and debt security a household or company owes, whoever the lender is: a bank at home, a bank abroad or a bond holder. Mortgages are most of household debt.",
            "The Irish household series starts in the first quarter of 2002. The ratio kept rising after 2007 because GDP fell faster than debt was paid off.",
            "The second tab includes the debt of the multinational companies based in Ireland, which is large against Irish GDP and has little to do with property. That is why the text uses the household figures.",
        ],
        "source": BIS_CREDIT_SOURCE,
        "tabs": [
            tab("Households", chart("line", "Household debt, percentage of GDP", household, {c: c for c in three}, "percent", 4)),
            tab("Households and companies", chart("line", "Debt of households and non-financial companies, percentage of GDP", private_three, {c: c for c in three}, "percent", 4)),
        ],
    }

    # 4. jobs and output
    unemployment = text_index(economics.get_unemployment_rate(countries=["Ireland", "Spain"]))
    jobs = unemployment[["Ireland"]].loc["2000-01":"2016-12"]
    growth = text_index(economics.get_gross_domestic_product_growth(countries="Ireland", year_over_year=True))["Ireland"].loc["2000Q1":"2014Q4"]
    out["ie-jobs"] = {
        "type": "tabs",
        "title": "Unemployment and economic growth in Ireland",
        "subtitle": "Unemployed as a percentage of the labour force, monthly, seasonally adjusted, January 2000 to December 2016; and real GDP against the same quarter a year earlier, first quarter of 2000 to fourth quarter of 2014",
        "note": [
            "The unemployment rate counts people without work who are looking for it, as a share of everyone working or looking. People who left Ireland or stopped looking are not in it, and both happened on a large scale after 2008.",
            "Growth is the change in GDP after inflation against the same quarter of the year before. Irish GDP includes the profits of multinational companies, so it moves more than incomes in Ireland do.",
        ],
        "source": f"{LABOUR_SOURCE}; {GDP_SOURCE}",
        "tabs": [
            tab("Unemployment", chart("line", "Unemployment rate", jobs, {"Ireland": "Unemployment rate"}, "percent", 4, area=True)),
            tab("Growth", chart("bar", "Real GDP against the same quarter a year earlier", growth.to_frame("growth"), {"growth": "Growth over a year"}, "percent", 4)),
        ],
    }

    # 5. the state: debt, the budget balance and what it paid to borrow
    debt = text_index(economics.get_government_debt_to_gdp_ratio(countries=["Ireland", "Spain", "China"]))
    balance = text_index(economics.get_government_deficit_to_gdp_ratio(countries=["Ireland", "Spain"]))
    yields = text_index(economics.get_long_term_interest_rate(countries=["Ireland", "Germany"])).loc["2007-01":"2014-12"]
    yields["gap"] = yields["Ireland"] - yields["Germany"]
    state = pd.DataFrame({"debt": debt["Ireland"], "balance": balance["Ireland"]}).loc["1995":"2014"]
    out["ie-debt"] = {
        "type": "tabs",
        "title": "Government debt, budget balance and bond yields of Ireland",
        "subtitle": "General government debt as a percentage of GDP, yearly, 1995 to 2014; budget balance as a percentage of GDP, 1995 to 2014; and ten-year government bond yields of Ireland and Germany, monthly average, January 2007 to December 2014",
        "note": [
            "Debt is the gross debt of the whole government at the end of the year. The balance is what the government received minus what it spent in the year, and a negative value is a deficit. The deficit of 2010 includes the money put into the banks that year.",
            "The yield is the monthly average of what investors asked on Irish and German government bonds with about ten years to run.",
            "The series stop in 2014, because from 2015 Irish GDP is raised by the assets that multinational companies moved to Ireland and the ratios fall for that reason alone.",
        ],
        "source": f"{GMDB_SOURCE}; {OECD_RATE_SOURCE}",
        "tabs": [
            tab("Debt", chart("bar", "General government debt, percentage of GDP", state, {"debt": "Government debt"}, "percent", 4)),
            tab("Budget balance", chart("bar", "Budget balance, percentage of GDP", state, {"balance": "Budget balance"}, "percent", 4)),
            tab("Bond yields", chart("line", "Ten-year government bond yields", yields, {"Ireland": "Ireland", "Germany": "Germany"}, "percent", 4)),
        ],
    }

    # 6. then and now: China from the price peak of 2021 to the end of 2024
    china = pd.DataFrame({"nominal": nominal_all["China"], "real": real_all["China"]}).loc["2015Q1":"2024Q4"]
    china_peak = china["nominal"].idxmax()
    china = china / china.loc[china_peak] * 100
    china_fixed = fixed[["China"]].loc["2000":"2024"]
    china_credit = pd.DataFrame({
        "households": text_index(economics.get_credit_to_gdp_ratio(countries="China", borrowers="households"))["China"],
        "private": private["China"],
    }).loc["2008Q1":"2024Q4"]
    out["ie-then-now"] = {
        "type": "tabs",
        "title": "House prices, fixed investment and debt in China",
        "subtitle": "Prices of newly built homes in 70 cities, nominal and after inflation, quarterly, first quarter of 2015 to fourth quarter of 2024, third quarter of 2021 = 100; gross fixed capital formation as a percentage of GDP, yearly, 2000 to 2024; and debt of households and of households and non-financial companies together as a percentage of GDP, quarterly, first quarter of 2008 to fourth quarter of 2024",
        "note": [
            "The price index follows newly built homes in 70 large and medium-sized cities, as published by the National Bureau of Statistics. It is an average of list prices of new homes, and prices of existing homes fell further in many cities.",
            "The real index is deflated with consumer prices. Both are set to 100 in the third quarter of 2021, the quarter in which the nominal index was highest.",
            "Debt counts every loan and debt security owed, whoever the lender is.",
        ],
        "source": f"{BIS_HOUSE_SOURCE}; {GMDB_SOURCE}; {BIS_CREDIT_SOURCE}",
        "tabs": [
            tab("House prices", chart("line", "Prices of newly built homes, nominal and after inflation", china, {"nominal": "Nominal", "real": "After inflation"}, "number", 1)),
            tab("Investment", chart("line", "Fixed investment, percentage of GDP", china_fixed, {"China": "Fixed investment"}, "percent", 4, area=True)),
            tab("Debt", chart("line", "Debt as a percentage of GDP", china_credit, {"households": "Households", "private": "Households and companies"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    nominal = nominal_all["Ireland"]
    real = real_all["Ireland"]
    trough = houses["nominal"].loc[peak_quarter:].idxmin()
    real_peak = houses["real"].idxmax()
    real_trough = houses["real"].loc[real_peak:].idxmin()
    ie_unemployment = unemployment["Ireland"]
    ie_private = private["Ireland"]
    spain_nom = nominal_all["Spain"].loc["1995Q1":"2016Q4"]
    us_nom = nominal_all["United States"].loc["1995Q1":"2016Q4"]
    crisis = text_index(economics.get_banking_crisis(countries=["Ireland", "China"]))
    current = text_index(economics.get_current_account_balance_to_gdp_ratio(countries=["Ireland", "China"]))
    gdp = text_index(economics.get_gross_domestic_product(countries="Ireland"))["Ireland"]
    population = text_index(economics.get_population_statistics(countries="Ireland"))["Ireland"]
    all_yields = text_index(economics.get_long_term_interest_rate(countries=["Ireland", "Germany"], period="monthly"))
    facts = {
        "house 13 quarters after the peak": nominal["2010Q3"] / nominal[peak_quarter] - 1,
        "nominal gdp 2012 against 2007": gdp["2012"] / gdp["2007"] - 1,
        "population 1995, 2007 (millions)": (population["1995"], population["2007"], population["2007"] / population["1995"] - 1),
        "ten-year yields 1995 and 1999": (all_yields.loc["1995-01":"1995-12"].mean().round(4).to_dict(), all_yields.loc["1999-01":"1999-12"].mean().round(4).to_dict()),
        "deficits 2008-2012": state["balance"].loc["2008":"2012"].sum(),
        "house peak, trough": (peak_quarter, trough, houses["nominal"].loc[trough], houses["nominal"].loc[trough] / 100 - 1),
        "house real peak, trough": (real_peak, real_trough, houses["real"].loc[real_trough] / houses["real"].loc[real_peak] - 1),
        "house 1995Q1 to peak (times)": (nominal[peak_quarter] / nominal["1995Q1"], real[real_peak] / real["1995Q1"]),
        "house 2016Q4 vs peak": houses.loc["2016Q4"].round(1).to_dict(),
        "house quarter the trough level was first reached on the way up": next(q for q, v in nominal.loc["1995Q1":].items() if v >= nominal[trough]),
        "largest 4-quarter fall": ((nominal / nominal.shift(4) - 1).loc["2007Q1":"2013Q4"].idxmin(), (nominal / nominal.shift(4) - 1).loc["2007Q1":"2013Q4"].min()),
        "rise per year 1995Q1-2007Q1": (nominal["2007Q1"] / nominal["1995Q1"]) ** (1 / 12) - 1,
        "income": income.iloc[::4].round(1).to_dict(),
        "income max, min": (income.idxmax(), income.max(), income.loc["2007Q1":].idxmin(), income.loc["2007Q1":].min(), income.loc["1995Q1"]),
        "countries at 2007Q2": countries.loc["2007Q2"].round(1).to_dict(),
        "countries max": {c: (countries[c].idxmax(), round(countries[c].max(), 1)) for c in three},
        "spain peak to trough": (spain_nom.idxmax(), spain_nom.loc[spain_nom.idxmax():].idxmin(), spain_nom.loc[spain_nom.idxmax():].min() / spain_nom.max() - 1),
        "us peak to trough": (us_nom.loc[:"2010Q4"].idxmax(), us_nom.loc["2006Q1":].idxmin(), us_nom.loc["2006Q1":].min() / us_nom.loc[:"2010Q4"].max() - 1),
        "building": building.round(4).to_dict("index"),
        "building max": {c: (building[c].idxmax(), round(building[c].max(), 4), building[c].idxmin(), round(building[c].min(), 4)) for c in building},
        "household": household.iloc[::2].round(3).to_dict("index"),
        "household max": {c: (household[c].idxmax(), round(household[c].max(), 3)) for c in three},
        "household ireland 2002Q1, 2007Q2, 2008Q3": (household["Ireland"]["2002Q1"], household["Ireland"]["2007Q2"], household["Ireland"]["2008Q3"]),
        "household spain, us 2002Q1 and 2007Q2": (household.loc["2002Q1"].to_dict(), household.loc["2007Q2"].to_dict()),
        "private ireland": (ie_private["1995Q1"], ie_private["2002Q1"], ie_private["2007Q2"], ie_private.loc["1995Q1":"2014Q4"].idxmax(), ie_private.loc["1995Q1":"2014Q4"].max()),
        "current account ireland": current["Ireland"].loc["2000":"2014"].round(4).to_dict(),
        "unemployment yearly avg": ie_unemployment.groupby(ie_unemployment.index.str[:4]).mean().loc["2000":"2016"].round(4).to_dict(),
        "unemployment 2000-2007 avg, min, max": (ie_unemployment.loc["2000-01":"2007-12"].mean(), ie_unemployment.loc["2000-01":"2007-12"].min(), ie_unemployment.loc["2000-01":"2007-12"].max()),
        "unemployment key months": ie_unemployment.loc[["2007-06", "2007-12", "2008-09", "2008-12", "2009-12", "2010-12", "2013-12", "2016-12"]].to_dict(),
        "unemployment max": (ie_unemployment.loc["2000-01":"2016-12"].idxmax(), ie_unemployment.loc["2000-01":"2016-12"].max(), [m for m, v in ie_unemployment.loc["2008-01":"2016-12"].items() if v == ie_unemployment.loc["2000-01":"2016-12"].max()]),
        "unemployment first month at or above 10%, last": ([m for m, v in ie_unemployment.loc["2008-01":"2016-12"].items() if v >= 0.10][0], [m for m, v in ie_unemployment.loc["2008-01":"2016-12"].items() if v >= 0.10][-1]),
        "spain unemployment max": (unemployment["Spain"].loc["2000-01":"2016-12"].idxmax(), unemployment["Spain"].loc["2000-01":"2016-12"].max()),
        "growth": growth.loc["2006Q1":"2014Q4"].to_dict(),
        "growth negative quarters": [q for q, v in growth.items() if v < 0],
        "growth min": (growth.idxmin(), growth.min()),
        "state": state.round(4).to_dict("index"),
        "debt min, max": (state["debt"].idxmin(), state["debt"].min(), state["debt"].idxmax(), state["debt"].max()),
        "spain debt": debt["Spain"].loc[["2007", "2012", "2014"]].to_dict(),
        "spain balance": balance["Spain"].loc["2006":"2012"].to_dict(),
        "balance sum 2008-2013": state["balance"].loc["2008":"2013"].sum(),
        "yields": yields.round(4).iloc[::3].to_dict("index"),
        "yield max": (yields["Ireland"].idxmax(), yields["Ireland"].max(), yields["Germany"][yields["Ireland"].idxmax()], yields["gap"].idxmax(), yields["gap"].max()),
        "yield key months": yields.loc[["2007-06", "2008-09", "2010-08", "2010-11", "2011-07", "2012-07", "2013-12", "2014-12"]].round(4).to_dict("index"),
        "yield gap avg 2007": yields["gap"].loc["2007-01":"2007-12"].mean(),
        "crisis years": {c: [y for y, f in crisis[c].items() if f == 1 and y >= "1990"] for c in crisis},
        "china peak": (china_peak, china["real"].idxmax()),
        "china": china.round(1).to_dict("index"),
        "china 2024Q4": (china.loc["2024Q4"].round(1).to_dict(), china.loc["2024Q4", "nominal"] / 100 - 1, china.loc["2024Q4", "real"] / china["real"].max() - 1),
        "china quarter of the 2024Q4 level on the way up": next(q for q, v in china["nominal"].items() if v >= china.loc["2024Q4", "nominal"]),
        "china rise 2015Q1 to peak": china.loc[china_peak, "nominal"] / china.loc["2015Q1", "nominal"] - 1,
        "china fixed": china_fixed["China"].round(4).to_dict(),
        "china credit": china_credit.iloc[::4].round(3).to_dict("index"),
        "china credit ends": (china_credit.loc["2008Q1"].to_dict(), china_credit.loc["2021Q3"].to_dict(), china_credit.loc["2024Q4"].to_dict(), china_credit["households"].idxmax(), china_credit["households"].max()),
        "china current account": current["China"].loc["2015":"2024"].round(4).to_dict(),
        "china debt": debt["China"].loc[["2021", "2024"]].to_dict(),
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

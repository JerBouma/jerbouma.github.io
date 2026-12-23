"""The charts of /articles/peru-hyperinflation-fujishock-1990.

Writes assets/data/article-charts/peru-hyperinflation-fujishock-1990.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/peru-hyperinflation-fujishock-1990.py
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

SLUG = "peru-hyperinflation-fujishock-1990"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
BIS_CPI = "Bank for International Settlements, consumer prices"
BIS_BOTH = "Bank for International Settlements, consumer prices and central bank policy rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def peru(frame) -> pd.Series:
    series = frame["Peru"].astype(float)
    series.index = series.index.astype(str)
    return series


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1975-01-01", end_date="2025-12-31", rounding=None)

    inflation = peru(economics.get_inflation_rate(period="yearly"))
    money = peru(economics.get_money_supply()["M0"])
    revenue = peru(economics.get_government_revenue_to_gdp_ratio())
    spending = peru(economics.get_government_expenditure_to_gdp_ratio())
    gdp_per_person = peru(economics.get_real_gross_domestic_product_per_capita())
    cpi = peru(economics.get_consumer_price_index(period="monthly"))
    policy_rate = peru(economics.get_central_bank_policy_rate(period="monthly"))

    # 1. inflation per year, 1980 to 1995 and 1980 to 2025
    years = inflation.loc["1980":"1995"]
    facts["inflation"] = {k: round(v, 4) for k, v in inflation.loc["1980":"2000"].items()}
    facts["first_single_digit"] = inflation.loc["1991":][inflation.loc["1991":] < 0.10].index[0]
    facts["inflation_2025"] = inflation.loc["2025"]
    facts["inflation_2002_2025_mean"] = inflation.loc["2002":"2025"].mean()
    facts["max_2002_2025"] = (inflation.loc["2002":"2025"].idxmax(), inflation.loc["2002":"2025"].max())
    out["pfs-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in Peru",
        "subtitle": "Change in the average price level on the year before, log scale, 1980 to 1995 and 1980 to 2025",
        "note": [
            "Each value compares the average price level of a year with that of the year before. A value of 100% means prices doubled in a year, and 7,357%, the figure for 1990, that they became about 75 times as high.",
            "On a log scale every step up is the same multiple, so years of 10% and of 1,000% both stay readable.",
        ],
        "source": GMD,
        "tabs": [
            tab("1980 to 1995", line("Consumer price inflation in Peru per year", pd.DataFrame({"Inflation": years}), {"Inflation": "Inflation"}, "percent", log=True,
                                     markers=[{"x": "1985", "label": "García takes office"}, {"x": "1990", "label": "Fujishock"}])),
            tab("1980 to 2025", line("Consumer price inflation in Peru per year", pd.DataFrame({"Inflation": inflation.loc["1980":"2025"]}), {"Inflation": "Inflation"}, "percent", log=True,
                                     markers=[{"x": "1990", "label": "Fujishock"}, {"x": "2002", "label": "Inflation target"}])),
        ],
    }

    # 2. base money and prices with 1985 = 100, and revenue and spending as a share of GDP
    level = (1 + inflation).cumprod()
    index = pd.DataFrame({"Money": money / money.loc["1985"] * 100, "Prices": level / level.loc["1985"] * 100}).loc["1985":"1993"]
    facts["money_growth"] = {k: round(v, 2) for k, v in money.pct_change().loc["1986":"1993"].items()}
    facts["money_1990_vs_1985"] = index.loc["1990", "Money"] / 100
    facts["prices_1990_vs_1985"] = index.loc["1990", "Prices"] / 100
    budget = pd.DataFrame({"Revenue": revenue, "Spending": spending}).loc["1980":"1995"]
    facts["revenue"] = {k: round(v, 3) for k, v in revenue.loc["1980":"1995"].items()}
    out["pfs-money"] = {
        "type": "tabs",
        "title": "Money, prices and the budget in Peru",
        "subtitle": "Base money and consumer prices, 1985 = 100, log scale, 1985 to 1993; government revenue and spending, share of GDP, 1980 to 1995",
        "note": [
            "Base money is notes and coins plus the deposits banks hold at the central bank, at the end of each year, in soles for the whole period. The price level is the yearly inflation rates multiplied together.",
            "Revenue and spending are those of the government in the database. Losses the central bank made on cheap dollars and credit for chosen sectors are not in them, so the budget gap the database records is smaller than the amount of money that was printed.",
        ],
        "source": GMD,
        "tabs": [
            tab("Money and prices", line("Base money and consumer prices in Peru", index, {"Money": "Base money, 1985 = 100", "Prices": "Consumer prices, 1985 = 100"}, "number", 0, log=True,
                                         markers=[{"x": "1988", "label": "1988"}, {"x": "1990", "label": "Fujishock"}])),
            tab("Revenue and spending", line("Government revenue and spending of Peru, share of GDP", budget, {"Revenue": "Revenue", "Spending": "Spending"}, "percent",
                                             markers=[{"x": "1985", "label": "García takes office"}, {"x": "1990", "label": "Fujishock"}])),
        ],
    }

    # 3. prices per month, 1988 to 1992
    monthly = cpi.pct_change().loc["1988-01":"1992-12"]
    facts["monthly"] = {k: round(v, 3) for k, v in monthly.items()}
    facts["aug_1990_times"] = 1 + monthly.loc["1990-08"]
    facts["over_50"] = list(monthly[monthly > 0.5].index)
    facts["mean_sep90_aug91"] = monthly.loc["1990-09":"1991-08"].mean()
    facts["mean_1991q4"] = monthly.loc["1991-10":"1991-12"].mean()
    facts["mean_1992"] = monthly.loc["1992-01":"1992-12"].mean()
    twelve = cpi.pct_change(12)
    facts["twelve_month_peak"] = (twelve.loc["1985":"1995"].idxmax(), twelve.loc["1985":"1995"].max())
    out["pfs-monthly"] = {
        "type": "line",
        "title": "Consumer prices in Peru per month",
        "subtitle": "Change in the consumer price index on the month before, log scale, January 1988 to December 1992",
        "note": [
            "Economists usually call it hyperinflation when prices rise by more than 50% in a month. Peru crossed that line in September 1988, July 1990 and August 1990; in most other months from late 1988 to mid-1990 prices rose by 20% to 50%.",
            "A rise of 397%, the figure for August 1990, means prices became about five times as high in one month.",
        ],
        "source": BIS_CPI,
        **{k: v for k, v in line("Consumer prices in Peru per month", pd.DataFrame({"Change": monthly}), {"Change": "Change on the month before"}, "percent", log=True,
                                 markers=[{"x": "1988-09", "label": "September 1988"}, {"x": "1990-08", "label": "Fujishock"}, {"x": "1991-07", "label": "Nuevo sol"}]).items() if k not in ("title",)},
    }

    # 4. real GDP per person with 1987 = 100, 1980 to 2010
    income = gdp_per_person / gdp_per_person.loc["1987"] * 100
    facts["income"] = {k: round(v, 1) for k, v in income.loc["1980":"2010"].items()}
    facts["income_back_above_1987"] = income.loc["1988":][income.loc["1988":] > 100].index[0]
    out["pfs-income"] = {
        "type": "line",
        "title": "Real GDP per person in Peru",
        "subtitle": "GDP at constant prices divided by the population, 1987 = 100, 1980 to 2010",
        "note": [
            "Yearly figures can't split 1990 into the months before and after the Fujishock, so part of that year's fall came before the programme.",
        ],
        "source": GMD,
        **{k: v for k, v in line("Real GDP per person in Peru", pd.DataFrame({"Income": income.loc["1980":"2010"]}), {"Income": "Real GDP per person, 1987 = 100"}, "number", 1,
                                 markers=[{"x": "1987", "label": "Peak"}, {"x": "1990", "label": "Fujishock"}, {"x": "2006", "label": "Back above 1987"}]).items() if k not in ("title",)},
    }

    # 5. then and now: 12-month inflation and the policy rate, 2019 to 2025
    now = pd.DataFrame({"Inflation": twelve, "Rate": policy_rate}).loc["2019-01":"2025-12"]
    facts["now_peak"] = (now["Inflation"].loc["2021":"2023"].idxmax(), now["Inflation"].loc["2021":"2023"].max())
    facts["rate_low"] = now["Rate"].loc["2021-01":"2021-07"].min()
    facts["rate_peak"] = (now["Rate"].idxmax(), now["Rate"].max())
    facts["first_rise"] = now["Rate"].loc["2021-01":"2021-12"][now["Rate"].loc["2021-01":"2021-12"].diff() > 0].index[0]
    facts["back_under_3"] = now["Inflation"].loc["2023-01":][now["Inflation"].loc["2023-01":] <= 0.03].index[0]
    facts["dec_2025"] = (now.loc["2025-12", "Inflation"], now.loc["2025-12", "Rate"])
    out["pfs-then-now"] = {
        "type": "line",
        "title": "Inflation and the policy rate in Peru",
        "subtitle": "Change in consumer prices on the same month a year before and the central bank's monthly policy rate, January 2019 to December 2025",
        "note": [
            "The Banco Central de Reserva del Perú aims for inflation of 2%, within a range of 1% to 3%. Inflation here is the change on the same month a year earlier.",
        ],
        "source": BIS_BOTH,
        **{k: v for k, v in line("Inflation and the policy rate in Peru", now, {"Inflation": "Inflation, 12 months", "Rate": "Policy rate"}, "percent",
                                 markers=[{"x": "2021-08", "label": "First rise"}, {"x": "2022-06", "label": "Inflation peak"}]).items() if k not in ("title",)},
    }
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, ensure_ascii=False, indent=1) + "\n")
    for key, value in facts.items():
        print(key, value)


if __name__ == "__main__":
    main()

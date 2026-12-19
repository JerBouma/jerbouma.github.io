"""The charts of /articles/panic-of-1907.

Writes assets/data/article-charts/panic-of-1907.json and nothing else.
Every series comes from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/panic-of-1907.py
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

SLUG = "panic-of-1907"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
SHILLER = "Robert Shiller, US stock market data (S&P Composite)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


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


def years(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def years_from(series: pd.Series, year: int) -> pd.Series:
    """The series from two years before a year to three years after it, with that year at 100."""
    window = series.loc[str(year - 2) : str(year + 3)]
    window = window / series.loc[str(year)] * 100
    window.index = range(-2, 4)
    return window


def charts() -> dict:
    economics = Economics(start_date="1850-01-01", end_date="1920-12-31")
    out = {}

    # 1. Share prices, earnings and dividends
    shiller = years(economics.get_shiller_stock_market_data()).astype(float)
    base = "1906-09"
    stocks = shiller.loc["1905-01":"1909-12"]
    index = pd.DataFrame(
        {
            "Price": stocks["Price"] / stocks["Price"].loc[base] * 100,
            "Earnings": stocks["Earnings"] / stocks["Earnings"].loc[base] * 100,
            "Dividends": stocks["Dividend"] / stocks["Dividend"].loc[base] * 100,
        }
    )
    out["p07-stocks"] = {
        "type": "tabs",
        "title": "US share prices, earnings and dividends around 1907",
        "subtitle": "S&P Composite, monthly, January 1905 to December 1909, September 1906 = 100: the price, and the earnings and dividends of the last twelve months",
        "note": [
            "For these years the S&P Composite is the index that the Cowles Commission built afterwards from the shares listed in New York. Each value is the average of a month, so the lowest day of October and November 1907 was lower than the monthly figures show.",
            "Earnings and dividends are yearly figures that the dataset spreads over the months.",
        ],
        "source": SHILLER,
        "tabs": [
            tab("Price", line("S&P Composite price", index, {"Price": "Price"}, "number", 1)),
            tab("Earnings and dividends", line("Earnings and dividends of the S&P Composite", index, {"Earnings": "Earnings", "Dividends": "Dividends"}, "number", 1)),
        ],
    }

    # 2. Short-term and long-term interest rates
    countries = ["United States", "United Kingdom", "Germany"]
    names = {country: country for country in countries}
    short = years(economics.get_short_term_interest_rate(countries=countries, period="yearly")).loc["1900":"1913"]
    long = years(economics.get_long_term_interest_rate(countries=countries, period="yearly")).loc["1900":"1913"]
    out["p07-rates"] = {
        "type": "tabs",
        "title": "Short-term and long-term interest rates",
        "subtitle": "United States, United Kingdom and Germany, yearly averages, 1900 to 1913",
        "note": [
            "The short-term rate is a money market or central bank rate, averaged over the year. For the United Kingdom it is Bank Rate, which stood at 7% from 7 November 1907 to 2 January 1908 and averaged 4.9% over 1907.",
            "The long-term rate is the yield on long government bonds.",
        ],
        "source": GMD,
        "tabs": [
            tab("Short-term", line("Short-term interest rates", short, names, "percent")),
            tab("Long-term", line("Long-term government bond yields", long, names, "percent")),
        ],
    }

    # 3. Countries in a banking crisis
    crises = years(economics.get_banking_crisis())
    count = pd.DataFrame({"Countries": crises.sum(axis=1)}).loc["1850":"1913"]
    out["p07-crises"] = {
        "type": "bar",
        "title": "Countries with a banking crisis",
        "subtitle": "Number of countries marked as in a banking crisis, yearly, 1850 to 1913",
        "note": [
            "A year is marked when the sources behind the database date runs on banks, failures or rescues across a country's banking system in it. The mark says nothing about how bad a crisis was.",
            "The eight countries of 1907 are Chile, Denmark, Egypt, Italy, Japan, the Netherlands, Sweden and the United States.",
        ],
        "source": GMD,
        "x": list(count.index),
        "series": [{"name": "Countries", "data": [int(v) for v in count["Countries"]]}],
        "format": "plain",
    }

    # 4. Output per person, cash and deposits
    per_person = years(economics.get_real_gross_domestic_product_per_capita())
    group = ["United States", "Canada", "United Kingdom", "Germany"]
    output = (per_person[group] / per_person[group].loc["1907"] * 100).loc["1900":"1913"]
    money = economics.get_money_supply(countries=["United States"])
    money.columns = [column[0] for column in money.columns]
    money = years(money)
    money["Deposits"] = money["M2"] - money["M0"]
    cash = (money[["M0", "Deposits"]] / money[["M0", "Deposits"]].loc["1907"] * 100).loc["1900":"1913"]
    recent = Economics(start_date="1900-01-01", end_date="2025-12-31")
    us_long = years(recent.get_real_gross_domestic_product_per_capita())["United States"].loc["1900":"2025"]
    since_1900 = pd.DataFrame({"United States": us_long / us_long.loc["1907"] * 100})
    out["p07-output"] = {
        "type": "tabs",
        "title": "Output per person, cash and deposits",
        "subtitle": "Yearly, 1900 to 1913, 1907 = 100: real GDP per person in four countries, and cash and deposits in the United States; the third tab runs American output per person to 2025",
        "note": [
            "Real GDP per person of these years is an estimate made long afterwards. Other reconstructions of American output put the fall of 1908 lower than the 12.6% shown here, so read it as the size of the shock and not to the decimal.",
            "Cash is M0, notes and coin including what banks hold in reserve. Deposits are M2 less M0.",
            "In the third tab, 2025 is the latest full year in the database. Between 1909 and 2025 only 1932, the worst year of the Great Depression, fell more than 1908, by 13.5%. In 2025 American output per person was 9.0 times its level of 1907.",
        ],
        "source": GMD,
        "tabs": [
            tab("Output per person", line("Real GDP per person", output, {country: country for country in group}, "number", 1)),
            tab("Cash and deposits", line("Cash and deposits in the United States", cash, {"M0": "Cash", "Deposits": "Deposits"}, "number", 1)),
            tab("1900 to 2025", line("Real GDP per person in the United States, 1900 to 2025", since_1900, {"United States": "United States"}, "number", 1)),
        ],
    }

    # 5. Then and now: 1907 and 1914
    deposits = pd.DataFrame({"1907": years_from(money["Deposits"], 1907), "1913": years_from(money["Deposits"], 1913)})
    production = pd.DataFrame(
        {"1907": years_from(per_person["United States"], 1907), "1913": years_from(per_person["United States"], 1913)}
    )
    legend = {"1907": "From 1907", "1913": "From 1913"}
    out["p07-1914"] = {
        "type": "tabs",
        "title": "Deposits and output per person after 1907 and after 1913",
        "subtitle": "United States, yearly, by years from 1907 and from 1913, that year = 100: deposits, and real GDP per person",
        "note": [
            "Year 0 is the last year before deposits were tested: 1907, with the panic in October, and 1913, the year before the war began in August 1914. Year 1 is 1908 and 1914.",
            "Deposits are M2 less M0. Real GDP per person is an estimate made long afterwards.",
        ],
        "source": GMD,
        "tabs": [
            tab("Deposits", line("Deposits", deposits, legend, "number", 1, xname="Years from 1907 and from 1913")),
            tab("Output per person", line("Real GDP per person", production, legend, "number", 1, xname="Years from 1907 and from 1913")),
        ],
    }

    # The numbers of the text
    price = shiller["Price"]
    changes = price.pct_change().loc["1871-02":"1913-12"]
    millennium = years(economics.get_millennium_of_macroeconomic_data()).astype(float)
    bank_rate = millennium["Bank Rate (%, calendar year average)"]
    us = per_person["United States"]
    us_short = years(economics.get_short_term_interest_rate(countries=["United States"], period="yearly"))["United States"]
    unemployment = years(economics.get_unemployment_rate(countries=["United States"], period="yearly"))["United States"]
    ratio = money["M2"] / money["M0"]
    real = shiller["Real Total Return Price"]
    facts = {
        "price Sep 1906 to Sep 1907": price["1907-09"] / price[base] - 1,
        "price Sep 1906 to Nov 1907": price["1907-11"] / price[base] - 1,
        "share of the fall before the run": (price[base] - price["1907-09"]) / (price[base] - price["1907-11"]),
        "price Feb to Mar 1907": changes["1907-03"],
        "price Sep to Oct 1907": changes["1907-10"],
        "largest monthly falls 1871-1913": changes.nsmallest(3).round(4).to_dict(),
        "price Sep to Nov 1907": price["1907-11"] / price["1907-09"] - 1,
        "price back at Sep 1906": price.loc["1907-11":].ge(price[base]).idxmax(),
        "real total return Nov 1907": real["1907-11"] / real[base] - 1,
        "real total return back": real.loc["1907-11":].ge(real[base]).idxmax(),
        "earnings Dec 1906 to Dec 1908": shiller["Earnings"]["1908-12"] / shiller["Earnings"]["1906-12"] - 1,
        "dividends Dec 1907 to Dec 1908": shiller["Dividend"]["1908-12"] / shiller["Dividend"]["1907-12"] - 1,
        "dividend yield Sep 1906 / Nov 1907": (shiller["Dividend"][base] / price[base], shiller["Dividend"]["1907-11"] / price["1907-11"]),
        "short rates 1904-1908": short.loc["1904":"1908"].round(4).to_dict(),
        "US short rate: highest year 1874-1913": us_short.loc["1874":"1913"].idxmax(),
        "Bank Rate average 1907, highest 1874-1913": (bank_rate["1907"], bank_rate.loc["1874":"1913"].idxmax()),
        "long rates 1905/1907": long.loc[["1905", "1907"]].round(4).to_dict(),
        "crisis countries 1907": list(crises.loc["1907"][crises.loc["1907"] > 0].index),
        "crisis counts, top years 1850-1913": count["Countries"].nlargest(4).to_dict(),
        "crisis countries 1914": list(crises.loc["1914"][crises.loc["1914"] > 0].index),
        "output 1908, 1909, 1913 vs 1907": output.loc[["1908", "1909", "1913"]].round(1).to_dict(),
        "US output: largest yearly falls 1871-1920": us.pct_change().loc["1871":"1920"].nsmallest(3).round(4).to_dict(),
        "US output back at 1907": us.loc["1908":].ge(us["1907"]).idxmax(),
        "US output 1873-75, 1892-94": (us["1875"] / us["1873"] - 1, us["1894"] / us["1892"] - 1),
        "unemployment 1907, 1908, 1913, 1914": unemployment.loc[["1907", "1908", "1913", "1914"]].to_dict(),
        "cash, deposits, M2 1907 to 1908": (money[["M0", "Deposits", "M2"]].loc["1908"] / money[["M0", "Deposits", "M2"]].loc["1907"] - 1).round(4).to_dict(),
        "money per dollar of cash 1907, 1908": (ratio["1907"], ratio["1908"]),
        "then and now, deposits": deposits.round(1).to_dict(),
        "then and now, output": production.round(1).to_dict(),
        "US output: largest yearly falls 1909-2025": us_long.pct_change().loc["1909":"2025"].nsmallest(3).round(4).to_dict(),
        "US output 2025 vs 1907": us_long["2025"] / us_long["1907"],
        "price Jul to Dec 1914": price["1914-12"] / price["1914-07"] - 1,
    }
    for name, value in facts.items():
        print(f"{name}: {value}")

    return out


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {OUTPUT}")

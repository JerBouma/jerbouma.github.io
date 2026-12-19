"""The charts of /articles/great-moderation.

Writes assets/data/article-charts/great-moderation.json and nothing else.
The OECD, BIS and Shiller series come through the Finance Toolkit without a key. The NBER
recession dates are read from FRED when FRED_API_KEY is set and from the NBER otherwise.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/great-moderation.py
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

SLUG = "great-moderation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

COUNTRIES = ["United States", "United Kingdom", "Canada", "Australia", "Japan"]

OECD_GDP_SOURCE = "OECD, Quarterly National Accounts"
ONS_GDP_SOURCE = "Office for National Statistics"
OECD_CPI_SOURCE = "OECD, consumer price indices"
NBER_SOURCE = "National Bureau of Economic Research, business cycle dates"
BIS_CREDIT_SOURCE = "Bank for International Settlements, credit to the non-financial sector"
SHILLER_SOURCE = "Robert Shiller, US stock market data (Irrational Exuberance)"

BEFORE = ("1950Q1", "1983Q4")
DURING = ("1984Q1", "2007Q4")
LATER = ("2010Q1", "2019Q4")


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


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

    # 1. quarterly growth of US real GDP and its standard deviation over twenty quarters
    growth = text_index(economics.get_gross_domestic_product_growth(countries=COUNTRIES))
    us = growth["United States"]
    rolling = growth.rolling(20).std()
    first = pd.DataFrame({"growth": us, "rolling": rolling["United States"]})
    out["gm-growth"] = {
        "type": "tabs",
        "title": "Growth of US real GDP per quarter",
        "subtitle": "Change of real GDP on the previous quarter, not annualised, first quarter of 1950 to fourth quarter of 2007; and the standard deviation of that change over the previous 20 quarters, fourth quarter of 1954 to fourth quarter of 2007",
        "note": [
            "Growth is the change of seasonally adjusted real GDP on the quarter before. It is not annualised: multiply by about four for the rate the Bureau of Economic Analysis headlines.",
            "The standard deviation is 1.2% over the 136 quarters from 1950 to 1983 and 0.5% over the 96 quarters from 1984 to 2007. Output rose or fell by more than 1.5% in a quarter 50 times in the first period and 10 times in the second. The second tab takes the standard deviation over a moving window of 20 quarters, so each point looks back five years: it was 1.3% at the end of 1984 and 0.4% at the end of 1988.",
            "These are the figures as revised up to 2024. The numbers published at the time differed somewhat.",
        ],
        "source": OECD_GDP_SOURCE,
        "tabs": [
            tab("Growth per quarter", chart("line", "Real GDP, change on the previous quarter", first.loc[BEFORE[0] : DURING[1]], {"growth": "Growth per quarter"}, "percent", 4, area=True)),
            tab("Standard deviation", chart("line", "Standard deviation of quarterly growth over 20 quarters", first.loc["1954Q4" : DURING[1]], {"rolling": "Standard deviation over 20 quarters"}, "percent", 4, area=True)),
        ],
    }

    # 2. recessions: growth on a year earlier and the months in recession per decade
    yearly = text_index(economics.get_gross_domestic_product_growth(countries=["United States"], year_over_year=True))["United States"]
    recession = economics.get_recession_indicator()
    recession.index = pd.PeriodIndex(recession.index, freq="M").astype(str)
    recession = recession["United States"]
    decades = {"1950s": ("1950-01", "1959-12"), "1960s": ("1960-01", "1969-12"), "1970s": ("1970-01", "1979-12"), "1980 to 1983": ("1980-01", "1983-12"), "1984 to 1989": ("1984-01", "1989-12"), "1990s": ("1990-01", "1999-12"), "2000 to 2007": ("2000-01", "2007-12")}
    share = pd.DataFrame({"share": {name: recession.loc[a:b].mean() for name, (a, b) in decades.items()}})
    out["gm-recessions"] = {
        "type": "tabs",
        "title": "US growth on a year earlier and time spent in recession",
        "subtitle": "Change of real GDP on the same quarter a year earlier, first quarter of 1950 to fourth quarter of 2007; and the share of months in a recession dated by the National Bureau of Economic Research, per period, 1950 to 2007",
        "note": [
            "A recession here is one dated by the Business Cycle Dating Committee of the National Bureau of Economic Research, from the month after a peak to the trough. It counts 77 of the 408 months from 1950 to 1983 and 16 of the 288 months from 1984 to 2007.",
            "The periods in the second tab are decades, with the 1980s and the 2000s cut at the start of 1984 and the end of 2007.",
            "The deepest point before 1984 was the first quarter of 1958, when output stood 2.9% below a year earlier; after 1984 it was the first quarter of 1991, 1.0% below. Leaving out the quarters that hold a recession month, the standard deviation of quarterly growth fell from 1.0% to 0.4%. Output rose by more than 2% in a quarter 24 times from 1950 to 1983 and not once from 1984 to 2007.",
        ],
        "source": f"{OECD_GDP_SOURCE}; {NBER_SOURCE}",
        "tabs": [
            tab("Growth on a year earlier", chart("line", "Real GDP, change on a year earlier", pd.DataFrame({"yearly": yearly}).loc[BEFORE[0] : DURING[1]], {"yearly": "Growth on a year earlier"}, "percent", 4, area=True)),
            tab("Months in recession", chart("bar", "Share of months in recession", share, {"share": "Share of months in recession"}, "percent", 4)),
        ],
    }

    # 3. inflation and its standard deviation over sixty months
    index = text_index(economics.get_consumer_price_index(countries=["United States", "United Kingdom", "Canada"], period="monthly", oecd_source=True))
    inflation = index.pct_change(12)
    inflation_rolling = inflation.rolling(60).std()
    third = pd.DataFrame({"inflation": inflation["United States"], "rolling": inflation_rolling["United States"]})
    out["gm-inflation"] = {
        "type": "tabs",
        "title": "US consumer price inflation",
        "subtitle": "Change of the consumer price index on the same month a year earlier, January 1956 to December 2007; and the standard deviation of that change over the previous 60 months, December 1960 to December 2007",
        "note": [
            "Inflation is the change of the OECD's monthly consumer price index for the United States over twelve months. The index starts in January 1955, so the first value is January 1956.",
            "Its standard deviation is 3.6 percentage points from January 1956 to December 1983 and 1.1 from January 1984 to December 2007. The average fell from 4.9% to 3.1%, the highest value from 14.8% in March 1980 to 6.3% in October 1990, and inflation was above 5% in 136 of 336 months before 1984 and in 13 of 288 after.",
            "The 10-year government bond yield in Robert Shiller's data, which the text mentions, was 11.7% in January 1984 and 4.1% in December 2007.",
        ],
        "source": f"{OECD_CPI_SOURCE}; {SHILLER_SOURCE} for the bond yield",
        "tabs": [
            tab("Inflation", chart("line", "Consumer prices, change on a year earlier", third.loc["1956-01":"2007-12"], {"inflation": "Inflation"}, "percent", 4, area=True)),
            tab("Standard deviation", chart("line", "Standard deviation of inflation over 60 months", third.loc["1960-12":"2007-12"], {"rolling": "Standard deviation over 60 months"}, "percent", 4, area=True)),
        ],
    }

    # 4. the same break in four other economies
    spread = pd.DataFrame({"before": growth.loc[: BEFORE[1]].std(), "during": growth.loc[DURING[0] : DURING[1]].std()}).loc[COUNTRIES]
    out["gm-countries"] = {
        "type": "tabs",
        "title": "Standard deviation of quarterly real GDP growth in five economies",
        "subtitle": "Standard deviation of the change of real GDP on the previous quarter, from the start of each series to the fourth quarter of 1983 and from the first quarter of 1984 to the fourth quarter of 2007; and over the previous 20 quarters, to the fourth quarter of 2007",
        "note": [
            "The first period starts where each quarterly series does: the second quarter of 1947 for the United States, 1955 for the United Kingdom, 1960 for Japan and Australia and 1961 for Canada. For the United States that gives 1.2%, the same as from 1950.",
            "Japan's quarterly growth averaged 1.7% before 1984 and 0.6% from 1984 to 2007, and it had 26 quarters of falling output in the second period against 5 in the first. Its swings became smaller around a much lower average.",
        ],
        "source": f"{OECD_GDP_SOURCE}; {ONS_GDP_SOURCE} for the United Kingdom",
        "tabs": [
            tab("Two periods", chart("bar", "Standard deviation of quarterly growth", spread, {"before": "To 1983", "during": "1984 to 2007"}, "percent", 4)),
            tab("Over 20 quarters", chart("line", "Standard deviation of quarterly growth over 20 quarters", rolling.loc["1966Q2" : DURING[1]], {"United Kingdom": "United Kingdom", "Australia": "Australia", "Canada": "Canada"}, "percent", 4)),
        ],
    }

    # 5. what did not calm down: share prices and household debt
    shiller = text_index(economics.get_shiller_stock_market_data())
    share_change = shiller["Price"].pct_change()
    share_rolling = pd.DataFrame({"rolling": share_change.rolling(60).std()})
    household = text_index(economics.get_credit_to_gdp_ratio(countries=["United States"], borrowers="households"))
    out["gm-markets"] = {
        "type": "tabs",
        "title": "US share price swings and household debt",
        "subtitle": "Standard deviation of the monthly change of the S&P Composite index over the previous 60 months, December 1954 to December 2007; and credit to households as a share of GDP, first quarter of 1950 to fourth quarter of 2007",
        "note": [
            "Shiller's index is the monthly average of daily closing prices, which smooths the changes: the fall of 19 October 1987 shows up spread over October and November. The standard deviation of the monthly change is 3.3% from January 1950 to December 1983 and 3.3% from January 1984 to December 2007, without dividends.",
            "Household debt is the credit to households and the non-profit institutions that serve them from all lenders, at market value, as a share of GDP. It was 23.6% in the first quarter of 1950, 48.4% in the fourth quarter of 1983 and 98.4% in the fourth quarter of 2007, the highest value of the series to 2024.",
            "The largest fall of the index from a high was 43.4% from January 1973 to December 1974 and 43.7% from August 2000 to February 2003, on monthly averages. The index stood at 9.9 times its ten-year average of real earnings in January 1984, 26.0 times in December 2007 and 30.3 times in December 2019.",
        ],
        "source": f"{SHILLER_SOURCE}; {BIS_CREDIT_SOURCE}",
        "tabs": [
            tab("Share price swings", chart("line", "Standard deviation of the monthly change of the S&P Composite over 60 months", share_rolling.loc["1954-12":"2007-12"], {"rolling": "Standard deviation over 60 months"}, "percent", 4, area=True)),
            tab("Household debt", chart("line", "Credit to households as a share of GDP", household.loc["1950Q1" : DURING[1]], {"United States": "Household debt to GDP"}, "percent", 4, area=True)),
        ],
    }

    # 6. then and now: the expansion of 2010 to 2019, the fall of 2020 and where it stood at the end of 2025
    recent = Economics(start_date="1940-01-01", end_date="2025-12-31")
    us_recent = text_index(recent.get_gross_domestic_product_growth(countries=["United States"]))["United States"]
    sixth = pd.DataFrame({"growth": us_recent, "rolling": us_recent.rolling(20).std()})
    out["gm-then-now"] = {
        "type": "tabs",
        "title": "Growth of US real GDP per quarter after 2007",
        "subtitle": "Change of real GDP on the previous quarter, not annualised, first quarter of 2008 to fourth quarter of 2025; and the standard deviation of that change over the previous 20 quarters, fourth quarter of 1954 to fourth quarter of 2025",
        "note": [
            "Real GDP fell 7.9% in the second quarter of 2020 and rose 7.8% in the third. Neither is annualised.",
            "Real GDP fell 2.2% in the fourth quarter of 2008, the largest fall since the first quarter of 1958 at the time. The standard deviation over 20 quarters was 0.4% from 2010 to 2019 and reached its lowest value of the whole series, 0.3%, in the fourth quarter of 2019.",
            "The two quarters of 2020 keep the standard deviation over 20 quarters at its highest of the whole series until the first quarter of 2025. Once they leave the window it falls back, to 0.5% in the fourth quarter of 2025.",
        ],
        "source": OECD_GDP_SOURCE,
        "tabs": [
            tab("Growth per quarter", chart("bar", "Real GDP, change on the previous quarter", sixth.loc["2008Q1":"2025Q4"], {"growth": "Growth per quarter"}, "percent", 4)),
            tab("Standard deviation", chart("line", "Standard deviation of quarterly growth over 20 quarters", sixth.loc["1954Q4":"2025Q4"], {"rolling": "Standard deviation over 20 quarters"}, "percent", 4, area=True)),
        ],
    }

    # the numbers the text uses
    recession_quarter = recession.groupby(pd.PeriodIndex(recession.index, freq="M").asfreq("Q").astype(str)).max()
    roll_us = rolling["United States"]
    price = shiller["Price"]

    def span(series, a, b):
        part = series.loc[a:b]
        return {"n": int(part.count()), "sd": round(part.std(), 5), "mean": round(part.mean(), 5), "min": (part.idxmin(), round(part.min(), 4)), "max": (part.idxmax(), round(part.max(), 4)), "below zero": int((part < 0).sum())}

    def drawdown(a, b):
        part = price.loc[a:b]
        fall = part / part.cummax() - 1
        return fall.idxmin(), round(fall.min(), 4), part.loc[: fall.idxmin()].idxmax()

    facts = {
        "us growth": {f"{a}-{b}": span(us, a, b) for a, b in (BEFORE, DURING, LATER, ("2008Q1", "2009Q4"), ("2020Q1", "2024Q4"), ("1947Q2", "1983Q4"), ("1984Q1", "2019Q4"))},
        "sd ratio": us.loc[DURING[0] : DURING[1]].std() / us.loc[BEFORE[0] : BEFORE[1]].std(),
        "variance ratio": (us.loc[DURING[0] : DURING[1]].std() / us.loc[BEFORE[0] : BEFORE[1]].std()) ** 2,
        "quarters above 1.5% in size": {f"{a}-{b}": int((us.loc[a:b].abs() > 0.015).sum()) for a, b in (BEFORE, DURING, LATER)},
        "expansion quarters": {f"{a}-{b}": {"n": int((recession_quarter.loc[a:b] == 0).sum()), "sd": round(us.loc[a:b][recession_quarter.loc[a:b] == 0].std(), 5), "mean": round(us.loc[a:b][recession_quarter.loc[a:b] == 0].mean(), 5), "recession quarters": int(recession_quarter.loc[a:b].sum()), "recession mean": round(us.loc[a:b][recession_quarter.loc[a:b] == 1].mean(), 5)} for a, b in (BEFORE, DURING, LATER)},
        "rolling us": {q: round(roll_us[q], 5) for q in ("1954Q4", "1958Q4", "1962Q4", "1966Q4", "1970Q4", "1975Q4", "1980Q4", "1982Q4", "1983Q4", "1984Q4", "1985Q4", "1986Q4", "1987Q4", "1988Q4", "1990Q4", "1995Q4", "2000Q4", "2005Q4", "2007Q4", "2009Q4", "2013Q4", "2019Q4", "2020Q2", "2020Q3", "2024Q4")},
        "rolling us low/high to 2007": (roll_us.loc[:"2007Q4"].idxmin(), roll_us.loc[:"2007Q4"].min(), roll_us.loc[:"1983Q4"].idxmin(), roll_us.loc[:"1983Q4"].min(), roll_us.loc["1984Q1":"2007Q4"].idxmax(), roll_us.loc["1984Q1":"2007Q4"].max(), roll_us.loc["1988Q4":"2007Q4"].max(), roll_us.loc["1988Q4":"2007Q4"].idxmax()),
        "rolling us low/high whole": (roll_us.idxmin(), roll_us.min(), roll_us.idxmax(), roll_us.max(), roll_us.loc[:"2019Q4"].max(), roll_us.loc[:"2019Q4"].idxmax()),
        "yoy": {f"{a}-{b}": span(yearly, a, b) for a, b in (BEFORE, DURING, LATER)},
        "recession months": {f"{a}-{b}": (int(recession.loc[a:b].sum()), len(recession.loc[a:b]), round(recession.loc[a:b].mean(), 4), list(recession.loc[a:b].index[recession.loc[a:b].diff() == 1]), list(recession.loc[a:b].index[recession.loc[a:b].diff() == -1])) for a, b in (("1950-01", "1983-12"), ("1984-01", "2007-12"), ("2008-01", "2009-12"), ("2010-01", "2019-12"), ("2020-01", "2024-12"))},
        "recession share per decade": share["share"].round(4).to_dict(),
        "months between recessions": "1982-12 to 1990-07 and 1991-04 to 2001-03",
        "us quarters 2007-2009": us.loc["2007Q4":"2009Q4"].to_dict(),
        "us quarters 2019-2021": us.loc["2019Q4":"2021Q4"].to_dict(),
        "largest falls whole series": us.nsmallest(6).to_dict(),
        "largest rises whole series": us.nlargest(4).to_dict(),
        "inflation": {c: {f"{a}:{b}": span(inflation[c], a, b) for a, b in (("1956-01", "1983-12"), ("1984-01", "2007-12"), ("2010-01", "2019-12"), ("2020-01", "2024-12"))} for c in ("United States", "United Kingdom", "Canada")},
        "inflation rolling us": {m: round(inflation_rolling.loc[m, "United States"], 4) for m in ("1960-12", "1965-12", "1970-12", "1975-12", "1980-12", "1983-12", "1986-12", "1990-12", "1995-12", "2000-12", "2007-12")},
        "inflation rolling us high/low": (inflation_rolling["United States"].loc[:"2007-12"].idxmax(), inflation_rolling["United States"].loc[:"2007-12"].max(), inflation_rolling["United States"].loc["1984-01":"2007-12"].idxmin(), inflation_rolling["United States"].loc["1984-01":"2007-12"].min(), inflation_rolling["United States"].loc["1988-12":"2007-12"].max()),
        "inflation months above 5%": {f"{a}:{b}": (int((inflation["United States"].loc[a:b] > 0.05).sum()), len(inflation["United States"].loc[a:b])) for a, b in (("1956-01", "1983-12"), ("1984-01", "2007-12"))},
        "countries": {c: {"start": growth[c].first_valid_index(), "before": span(growth[c], growth[c].first_valid_index(), "1983Q4"), "during": span(growth[c], *DURING), "later": span(growth[c], *LATER)} for c in COUNTRIES},
        "countries sd ratio": (spread["during"] / spread["before"]).round(4).to_dict(),
        "rolling others": {c: {q: round(rolling.loc[q, c], 5) for q in ("1966Q2", "1975Q4", "1983Q4", "1995Q4", "2007Q4")} for c in ("United Kingdom", "Australia", "Canada")},
        "shares": {f"{a}:{b}": {**span(share_change, a, b), "annualised": round(share_change.loc[a:b].std() * 12**0.5, 4), "drawdown": drawdown(a, b), "CAPE": (shiller.loc[a, "CAPE"], shiller.loc[b, "CAPE"]), "long rate": (shiller.loc[a, "Long Interest Rate"], shiller.loc[b, "Long Interest Rate"])} for a, b in (("1950-01", "1983-12"), ("1984-01", "2007-12"), ("2010-01", "2019-12"))},
        "shares rolling": {m: round(share_rolling.loc[m, "rolling"], 4) for m in ("1954-12", "1965-12", "1975-12", "1983-12", "1987-12", "1991-12", "1995-12", "2002-12", "2007-12")},
        "shares rolling low/high": (share_rolling["rolling"].loc["1954-12":"1983-12"].min(), share_rolling["rolling"].loc["1954-12":"1983-12"].max(), share_rolling["rolling"].loc["1984-01":"2007-12"].min(), share_rolling["rolling"].loc["1984-01":"2007-12"].idxmin(), share_rolling["rolling"].loc["1984-01":"2007-12"].max(), share_rolling["rolling"].loc["1984-01":"2007-12"].idxmax()),
        "household debt": {q: household.loc[q, "United States"] for q in ("1950Q1", "1960Q4", "1970Q4", "1983Q4", "1990Q4", "2000Q4", "2007Q4", "2019Q4", "2024Q4")},
        "household debt high": (household["United States"].idxmax(), household["United States"].max()),
        "counts": (len(first.loc[BEFORE[0] : DURING[1]]), len(first.loc["1954Q4" : DURING[1]]), len(third.loc["1956-01":"2007-12"]), len(share_rolling.loc["1954-12":"2007-12"]), len(first.loc["2008Q1":"2024Q4"])),
    }
    facts["recent"] = {"last quarters": us_recent.loc["2024Q1":].round(5).to_dict(), "rolling": sixth["rolling"].loc["2019Q4":].round(5).to_dict(), "sd 2021-2025": round(us_recent.loc["2021Q1":"2025Q4"].std(), 5), "falls": us_recent.nsmallest(3).round(4).to_dict(), "rises": us_recent.nlargest(3).round(4).to_dict(), "same as 2024 vintage": float((us_recent.loc[:"2024Q4"] - us).abs().max())}
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

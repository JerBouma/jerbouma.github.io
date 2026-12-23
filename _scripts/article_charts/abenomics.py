"""The charts of /articles/abenomics.

Writes assets/data/article-charts/abenomics.json and nothing else.
The Nikkei 225 needs a FinancialModelingPrep key in FINANCIAL_MODELING_PREP_API_KEY;
the other series come from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/abenomics.py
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

SLUG = "abenomics"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS = "Bank for International Settlements, US dollar exchange rates"
OECD = "OECD, consumer prices"
NIKKEI = "Nikkei Inc., Nikkei 225, daily closes via FinancialModelingPrep"

ELECTION_CALLED = "2012-11-14"
LAST_DAY_BEFORE = "2012-11-13"
QQE = "2013-04-04"
EXPANSION = "2014-10-31"
NEGATIVE_RATE = "2016-01-29"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", area=False, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def yearly(series) -> pd.Series:
    series = series.astype(float)
    series.index = series.index.astype(str).astype(int)
    return series


def daily_index(series) -> pd.Series:
    series = series.astype(float).dropna()
    series.index = pd.to_datetime(series.index.astype(str))
    return series


def charts() -> dict:
    economics = Economics(start_date="2005-01-01", end_date="2025-12-31")
    out = {}

    # 1. The yen, daily
    rates = economics.get_exchange_rates(period="daily")
    yen = daily_index(rates["Japan"])
    yen_marks = [
        {"x": ELECTION_CALLED, "label": "Election called"},
        {"x": QQE, "label": "Bond buying"},
        {"x": EXPANSION, "label": "More buying"},
        {"x": NEGATIVE_RATE, "label": "Negative rate"},
    ]
    short = yen.loc["2010-01-01":"2016-12-31"].to_frame("Yen")
    short.index = short.index.strftime("%Y-%m-%d")
    long = yen.loc["2010-01-01":"2025-12-31"].to_frame("Yen")
    long.index = long.index.strftime("%Y-%m-%d")
    before = yen[LAST_DAY_BEFORE]
    on_eve_of_qqe = yen.loc[:"2013-04-03"].iloc[-1]
    low = yen.loc["2012-11-14":"2016-12-31"].max()
    out["ab-yen"] = {
        "type": "tabs",
        "title": "Japanese yen per US dollar",
        "subtitle": "Daily, 2010 to 2016 and 2010 to 2025 (higher is a weaker yen)",
        "note": [
            f"On {pd.Timestamp(LAST_DAY_BEFORE):%-d %B %Y}, the day before the election was called, a dollar cost {before:.1f} yen. "
            f"On 3 April 2013, the day before the Bank of Japan's new bond buying, it cost {on_eve_of_qqe:.1f} yen, and at the weakest point of these years, "
            f"in June 2015, {low:.1f} yen. A yen then bought {1 - before / low:.0%} fewer dollars than in November 2012.",
            "The rate is the Bank for International Settlements' daily rate for each currency against the US dollar, from the central bank of each country.",
        ],
        "source": BIS,
        "tabs": [
            tab("2010 to 2016", line("Yen per US dollar", short, {"Yen": "Yen per dollar"}, "number", 2, markers=yen_marks)),
            tab("2010 to 2025", line("Yen per US dollar", long, {"Yen": "Yen per dollar"}, "number", 2, markers=[yen_marks[0]])),
        ],
    }

    # 2. The Nikkei 225, in yen and in dollars
    toolkit = Toolkit(
        ["^N225"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
        start_date="2010-01-01",
        end_date="2016-12-31",
        benchmark_ticker=None,
    )
    nikkei = daily_index(toolkit.get_historical_data()["Close"].squeeze())
    nikkei = nikkei[~nikkei.index.duplicated()]
    level = nikkei.loc["2010-01-01":"2016-12-31"].to_frame("Nikkei")
    level.index = level.index.strftime("%Y-%m-%d")
    both = pd.concat({"Yen": nikkei, "Rate": yen}, axis=1).dropna().loc[LAST_DAY_BEFORE:"2016-12-31"]
    both["In dollars"] = both["Yen"] / both["Rate"]
    rebased = pd.DataFrame(
        {
            "In yen": both["Yen"] / both["Yen"].iloc[0] * 100,
            "In dollars": both["In dollars"] / both["In dollars"].iloc[0] * 100,
        }
    )
    rebased.index = rebased.index.strftime("%Y-%m-%d")
    top = both["Yen"].idxmax()
    out["ab-shares"] = {
        "type": "tabs",
        "title": "Nikkei 225",
        "subtitle": f"Daily closes, 2010 to 2016, and in yen and in US dollars with {pd.Timestamp(LAST_DAY_BEFORE):%-d %B %Y} at 100, to December 2016",
        "note": [
            f"From {pd.Timestamp(LAST_DAY_BEFORE):%-d %B %Y} to its high of {top:%-d %B %Y} the index rose {both['Yen'][top] / both['Yen'].iloc[0] - 1:.0%} in yen "
            f"and {both['In dollars'][top] / both['In dollars'].iloc[0] - 1:.0%} in dollars. On 23 May 2013 it fell {1 - nikkei['2013-05-23'] / nikkei['2013-05-22']:.1%} in one day.",
            "The Nikkei 225 is a price index of 225 large companies listed in Tokyo, without dividends. In dollars is the index divided by the yen per dollar of the same day, on days when both are known.",
        ],
        "source": f"{NIKKEI}; {BIS}",
        "tabs": [
            tab("In yen", line("Nikkei 225", level, {"Nikkei": "Nikkei 225"}, "number", 0, markers=yen_marks[:3])),
            tab(
                "In yen and in dollars",
                line(
                    "Nikkei 225 in yen and in US dollars",
                    rebased,
                    {"In yen": "In yen", "In dollars": "In dollars"},
                    "number",
                    1,
                    markers=yen_marks[1:3],
                ),
            ),
        ],
    }

    # 3. Money and prices, yearly
    monetary_base = yearly(economics.get_money_supply()["M0"]["Japan"])
    prices = yearly(economics.get_consumer_price_index(period="yearly", rounding=8)["Japan"])
    inflation = yearly(economics.get_inflation_rate(period="yearly")["Japan"])
    money = pd.DataFrame(
        {
            "Monetary base": monetary_base / monetary_base[2012] * 100,
            "Consumer prices": prices / prices[2012] * 100,
        }
    ).loc[2010:2019]
    infl = inflation.to_frame("Inflation")
    out["ab-prices"] = {
        "type": "tabs",
        "title": "Monetary base, consumer prices and inflation in Japan",
        "subtitle": "Yearly: the monetary base and consumer prices with 2012 at 100, 2010 to 2019, and the change in consumer prices on the year before, 2008 to 2019 and 2008 to 2025",
        "note": [
            "The monetary base is the notes and coins in circulation plus the money banks hold at the Bank of Japan, at the end of each year. "
            f"It was {money['Monetary base'][2017] / 100:.1f} times its level of 2012 in 2017, while consumer prices were {money['Consumer prices'][2017] - 100:.1f}% higher.",
            f"The consumption tax went from 5% to 8% on 1 April 2014. The Bank of Japan estimated that it added 2.0 percentage points to inflation in the fiscal year from April 2014 to March 2015. It counted for nine months of calendar 2014, so roughly one and a half points of that year's {inflation[2014]:.1%} came from the tax.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Money and prices",
                line(
                    "Monetary base and consumer prices in Japan",
                    money,
                    {"Monetary base": "Monetary base", "Consumer prices": "Consumer prices"},
                    "number",
                    1,
                    markers=[{"x": "2013", "label": "Bond buying"}],
                ),
            ),
            tab(
                "Inflation 2008 to 2019",
                line("Inflation in Japan", infl.loc[2008:2019], {"Inflation": "Inflation"}, "percent", kind="bar", markers=[{"x": "2014", "label": "Tax rise"}]),
            ),
            tab(
                "Inflation 2008 to 2025",
                line("Inflation in Japan", infl.loc[2008:2025], {"Inflation": "Inflation"}, "percent", kind="bar", markers=[{"x": "2014", "label": "Tax rise"}]),
            ),
        ],
    }

    # 4. Jobs and growth, yearly
    jobs = pd.DataFrame(
        {
            "Unemployment": yearly(economics.get_unemployment_rate(period="yearly")["Japan"]),
            "Growth": yearly(economics.get_real_gross_domestic_product_per_capita()["Japan"]).pct_change(),
        }
    ).loc[2005:2019]
    out["ab-jobs"] = {
        "type": "tabs",
        "title": "Unemployment and growth of real GDP per person in Japan",
        "subtitle": "Yearly, 2005 to 2019: unemployment as a percentage of the labour force, and the growth of real GDP per person on the year before",
        "note": [
            f"Unemployment fell from {jobs['Unemployment'][2009]:.1%} in 2009 to {jobs['Unemployment'][2012]:.1%} in 2012, before the change of government, and to {jobs['Unemployment'][2019]:.1%} in 2019.",
            f"Real GDP per person grew {jobs['Growth'].loc[2013:2019].mean():.1%} a year on average from 2013 to 2019, with a dip in 2014, the year of the tax rise. Real GDP per person is the output of the economy after taking out the rise in prices, divided by the population, which shrank in these years.",
        ],
        "source": GMD,
        "tabs": [
            tab("Unemployment", line("Unemployment in Japan", jobs, {"Unemployment": "Unemployment"}, "percent", markers=[{"x": "2012", "label": "Abe elected"}])),
            tab("Growth per person", line("Growth of real GDP per person in Japan", jobs, {"Growth": "Growth per person"}, "percent", kind="bar", markers=[{"x": "2012", "label": "Abe elected"}])),
        ],
    }

    # 5. Then and Now: the euro in 2014 and 2015
    euro = daily_index(rates["Germany"])  # the BIS series for Germany is the euro from 1999
    euro_start = "2014-05-08"
    days = 750

    def trading_days(series, start) -> pd.Series:
        part = series.loc[start:].iloc[: days + 1]
        part = (1 / part) / (1 / part.iloc[0]) * 100  # dollars per unit of currency, start = 100
        part.index = range(len(part))
        return part

    currencies = pd.DataFrame(
        {
            "Yen": trading_days(yen, LAST_DAY_BEFORE),
            "Euro": trading_days(euro, euro_start),
        }
    )
    monthly = Economics(start_date="2012-01-01", end_date="2025-12-31")
    euro_inflation = monthly.get_inflation_rate(countries="Euro Area").iloc[:, 0].astype(float)
    euro_inflation.index = euro_inflation.index.astype(str)
    euro_inflation = euro_inflation.loc["2013-01":"2019-12"].to_frame("Inflation")
    out["ab-euro"] = {
        "type": "tabs",
        "title": "The yen and the euro against the dollar, and inflation in the euro area",
        "subtitle": f"What one yen and one euro bought in US dollars by trading days from {pd.Timestamp(LAST_DAY_BEFORE):%-d %B %Y} and from {pd.Timestamp(euro_start):%-d %B %Y}, start = 100, and euro area inflation, monthly, 2013 to 2019",
        "xname": "Trading days",
        "note": [
            f"Each currency starts on the last day before its central bank set out to weaken it: {pd.Timestamp(LAST_DAY_BEFORE):%-d %B %Y} for the yen, the day before Japan's election was called, "
            f"and {pd.Timestamp(euro_start):%-d %B %Y} for the euro, its high of that year and the day Mario Draghi said the European Central Bank was comfortable acting at its next meeting. "
            f"After {days} trading days, about three years, a yen bought {1 - currencies['Yen'].iloc[-1] / 100:.0%} fewer dollars and a euro {1 - currencies['Euro'].iloc[-1] / 100:.0%} fewer.",
            "Euro area inflation is the change in the harmonised index of consumer prices on the same month a year earlier.",
        ],
        "source": f"{BIS}; {OECD}",
        "tabs": [
            tab(
                "Yen and euro",
                line(
                    "Yen and euro in US dollars",
                    currencies,
                    {"Yen": "Yen from November 2012", "Euro": "Euro from May 2014"},
                    "number",
                    1,
                    xname="Trading days",
                ),
            ),
            tab(
                "Euro area inflation",
                line(
                    "Inflation in the euro area",
                    euro_inflation,
                    {"Inflation": "Inflation"},
                    "percent",
                    markers=[{"x": "2015-01", "label": "Bond buying announced"}],
                ),
            ),
        ],
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

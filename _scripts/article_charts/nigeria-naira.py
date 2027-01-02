"""The charts of /articles/nigeria-naira.

Writes assets/data/article-charts/nigeria-naira.json and nothing else.
The daily price of a US dollar in naira (USDNGN) and in Ethiopian birr (USDETB) comes from
FinancialModelingPrep through the Finance Toolkit's Toolkit class (needs
FINANCIAL_MODELING_PREP_API_KEY in the environment). The oil price (World Bank), Nigeria's
reserves (World Bank), the official yearly exchange rate (Global Macro Database) and monthly
inflation (IMF) come from the Toolkit's Economics module.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nigeria-naira.py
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

SLUG = "nigeria-naira"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FX = "Daily closing exchange rates via FinancialModelingPrep"
OIL = "World Bank, Commodity Price Data (Pink Sheet), Brent crude oil"
RESERVES = "World Bank, total reserves including gold (FI.RES.TOTL.CD)"
CPI = "International Monetary Fund, Consumer Price Index (National Bureau of Statistics of Nigeria)"
CPI_ET = "International Monetary Fund, Consumer Price Index (Ethiopian Statistics Service)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A chart of the named columns of frame (column: legend name)."""
    out = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    out.update(extra)
    return out


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def on_axis(series: pd.Series, date: str) -> str:
    """The first date of a daily series on or after date, as it appears on the chart's axis."""
    return series.loc[date:].index[0].strftime("%Y-%m-%d")


def days(series: pd.Series) -> pd.Series:
    series = series.copy()
    series.index = series.index.strftime("%Y-%m-%d")
    return series


def clean(close: pd.Series) -> pd.Series:
    """Drops the few closes that are clearly misprinted (such as 28.00 for 280), more than 20%
    away from the median of the five days around them."""
    ratio = close / close.rolling(5, center=True, min_periods=3).median()
    return close[ratio.between(0.85, 1.18)]


def dollar(ticker: str, start: str) -> pd.Series:
    """The price of one US dollar in the local currency, daily close, to 31 December 2025."""
    toolkit = Toolkit(
        [ticker],
        api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
        start_date=start,
        end_date="2025-12-31",
        benchmark_ticker=None,
        enforce_source="FinancialModelingPrep",
    )
    close = toolkit.get_historical_data()["Close"].dropna().squeeze()
    close.index = close.index.to_timestamp()
    return clean(close.sort_index().astype(float))


def monthly(frame: pd.DataFrame, column: str) -> pd.Series:
    series = frame[column].astype(float)
    series.index = series.index.astype(str)
    return series


def charts() -> dict:
    out = {}
    economics = Economics(start_date="2010-01-01", end_date="2025-12-31")
    naira = dollar("USDNGN", "2010-01-01")
    # from 5 to 11 June 2019 the feed shows the central bank's own rate (about 306) instead of the window's
    naira = naira.drop(naira.loc["2019-06-05":"2019-06-11"].index)
    birr = dollar("USDETB", "2023-01-01")

    inflation = monthly(economics.get_inflation_rate(countries="Nigeria", period="monthly"), "Nigeria")
    inflation_et = monthly(economics.get_inflation_rate(countries="Ethiopia", period="monthly"), "Ethiopia")
    brent = monthly(economics.get_commodity_prices(commodity="Crude oil Brent"), "Crude oil Brent")
    reserves = economics.get_foreign_exchange_reserves(countries="Nigeria")["Nigeria"].astype(float) / 1_000
    reserves.index = reserves.index.astype(str)
    official = economics.get_exchange_rates(countries="Nigeria", period="yearly")["Nigeria"].astype(float)
    official.index = official.index.astype(str)

    # 1. Oil and the dollars it brought in: Brent, monthly, 2012 to 2016, and reserves, 2010 to 2017
    oil = brent.loc["2012-01":"2016-12"].to_frame("Brent")
    held = reserves.loc["2010":"2017"].to_frame("Reserves")
    out["ngn-oil"] = {
        "type": "tabs",
        "title": "The oil price and Nigeria's reserves",
        "subtitle": "Brent crude oil, US dollars a barrel, monthly average, 2012 to 2016, and Nigeria's reserves at the end of each year, billions of US dollars, 2010 to 2017",
        "note": [
            f"Brent averaged ${brent.loc['2014-06']:.0f} a barrel in June 2014 and ${brent.loc['2016-01']:.0f} in January 2016, the low of the fall.",
            f"Reserves include gold and are the World Bank's figures at the end of each calendar year: ${reserves.loc['2012']:.0f} billion at the end of 2012 and ${reserves.loc['2016']:.0f} billion at the end of 2016.",
        ],
        "source": f"{OIL}; {RESERVES}",
        "tabs": [
            tab(
                "Oil price",
                chart(
                    "Brent crude oil",
                    oil,
                    {"Brent": "Brent crude oil"},
                    "number",
                    1,
                    markers=markers(("2014-11", "OPEC does not cut"), ("2016-06", "Float")),
                ),
            ),
            tab(
                "Reserves",
                chart(
                    "Foreign exchange reserves of Nigeria",
                    held,
                    {"Reserves": "Foreign exchange reserves"},
                    "billions",
                    1,
                    kind="bar",
                ),
            ),
        ],
    }

    # 2. The peg and the float of June 2016, daily, 2014 to 2018
    first = naira.loc["2014-01-01":"2018-12-31"]
    out["ngn-float"] = {
        **chart(
            "Price of one US dollar in naira",
            days(first).to_frame("Dollar"),
            {"Dollar": "Naira per US dollar"},
            "number",
            2,
            markers=markers((on_axis(first, "2016-06-20"), "Float"), (on_axis(first, "2017-04-24"), "Investors' window")),
        ),
        "subtitle": "Naira per US dollar, daily close, January 2014 to December 2018",
        "note": [
            f"A dollar cost {naira.loc[:'2016-06-17'].iloc[-1]:.0f} naira on 17 June 2016, the last trading day before the new interbank market opened, and {naira.loc['2016-06-22':].iloc[0]:.0f} two days after it did. From January to May 2017 it stayed between {naira.loc['2017-01':'2017-05'].min():.0f} and {naira.loc['2017-01':'2017-05'].max():.0f}.",
            "Until the middle of 2017 the series is the interbank rate. From the second half of 2017 it follows the rate of the investors' and exporters' window, which was a little weaker: the Global Macro Database puts the central bank's own rate at "
            f"{official.loc['2018']:.0f} naira on average in 2018, against {naira.loc['2018'].mean():.0f} in this series. The street rate is not in the data.",
            "A handful of days with a misprinted close (such as 28.00 instead of about 280) are left out.",
        ],
        "source": FX,
    }

    # 3. Several rates at once, 2017 to the unification: the naira and the oil price
    middle = naira.loc["2017-07-01":"2023-06-13"]
    weekly_middle = middle.groupby(middle.index.to_period("W-FRI")).tail(1)
    oil_middle = brent.loc["2017-07":"2023-05"].to_frame("Brent")
    out["ngn-rates"] = {
        "type": "tabs",
        "title": "The naira and the oil price before the unification",
        "subtitle": "Naira per US dollar, weekly close, July 2017 to 13 June 2023, and Brent crude oil, US dollars a barrel, monthly average, July 2017 to May 2023",
        "note": [
            f"The series follows the investors' and exporters' window, where a dollar cost {middle.loc['2019'].mean():.0f} naira on average in 2019 and {middle.loc['2023-05'].mean():.0f} in May 2023. The central bank's own rate was lower, and the street rate far higher; neither is in the data.",
            f"Brent averaged ${brent.loc['2020-04']:.0f} a barrel in April 2020 and ${brent.loc['2022-06']:.0f} in June 2022.",
            "From 5 to 11 June 2019 the data shows the central bank's own rate of about 306 instead of the window's, so that week is left out.",
        ],
        "source": f"{FX}; {OIL}",
        "tabs": [
            tab(
                "Naira",
                chart(
                    "Naira per US dollar",
                    days(weekly_middle).to_frame("Dollar"),
                    {"Dollar": "Naira per US dollar"},
                    "number",
                    2,
                    markers=markers((on_axis(weekly_middle, "2020-03-20"), "Pandemic"), (on_axis(weekly_middle, "2022-02-24"), "Invasion of Ukraine")),
                ),
            ),
            tab(
                "Oil price",
                chart(
                    "Brent crude oil",
                    oil_middle,
                    {"Brent": "Brent crude oil"},
                    "number",
                    1,
                    markers=markers(("2020-03", "Pandemic"), ("2022-02", "Invasion of Ukraine")),
                ),
            ),
        ],
    }

    # 4. The unification: the naira, inflation, and the naira from 2014 to 2025
    late = naira.loc["2023-01-01":"2024-12-31"]
    prices = inflation.loc["2022-01":"2025-12"].to_frame("Inflation")
    long = naira.loc["2014-01-01":"2025-12-31"]
    weekly = long.groupby(long.index.to_period("W-FRI")).tail(1)
    out["ngn-unify"] = {
        "type": "tabs",
        "title": "The naira and prices in Nigeria after the unification",
        "subtitle": "Naira per US dollar, daily close, 2023 and 2024; change in consumer prices on the same month a year earlier, monthly, January 2022 to December 2025; naira per US dollar, weekly close, 2014 to 2025",
        "note": [
            f"A dollar cost {naira.loc[:'2023-06-13'].iloc[-1]:.0f} naira on 13 June 2023, the day before the central bank merged its exchange rate windows, and {naira.loc[:'2023-06-30'].iloc[-1]:.0f} at the end of June. The series only shows the fall from 16 June. It cost {naira.loc[:'2024-01-26'].iloc[-1]:.0f} on 26 January 2024 and {naira.loc[:'2024-02-29'].iloc[-1]:,.0f} at the end of February 2024, and the highest close of 2024 was {naira.loc['2024'].max():,.0f}, on {naira.loc['2024'].idxmax():%-d %B %Y}.",
            f"Inflation was {inflation.loc['2023-05']:.1%} in May 2023 and {inflation.loc['2024-12']:.1%} in December 2024, the highest in the chart. From January 2025 the statistics office measures prices with a new index, with 2024 as its base year and a new basket of goods, so the fall to {inflation.loc['2025-01']:.1%} in January 2025 is mostly the new method.",
            f"On 31 December 2025 a dollar cost {naira.iloc[-1]:,.2f} naira, and inflation was {inflation.loc['2025-12']:.1%} in December 2025 on the new index.",
        ],
        "source": f"{FX}; {CPI}",
        "tabs": [
            tab(
                "Naira, 2023 and 2024",
                chart(
                    "Naira per US dollar",
                    days(late).to_frame("Dollar"),
                    {"Dollar": "Naira per US dollar"},
                    "number",
                    2,
                    markers=markers(
                        (on_axis(late, "2023-06-14"), "Unification"),
                        (on_axis(late, "2024-01-29"), "New closing rate"),
                    ),
                ),
            ),
            tab(
                "Inflation",
                chart(
                    "Consumer price inflation in Nigeria",
                    prices,
                    {"Inflation": "Inflation"},
                    "percent",
                    markers=markers(("2023-06", "Unification"), ("2025-01", "New index")),
                ),
            ),
            tab(
                "Naira, 2014 to 2025",
                chart(
                    "Naira per US dollar",
                    days(weekly).to_frame("Dollar"),
                    {"Dollar": "Naira per US dollar"},
                    "number",
                    2,
                    markers=markers((on_axis(weekly, "2016-06-20"), "Float"), (on_axis(weekly, "2023-06-14"), "Unification")),
                ),
            ),
        ],
    }

    # 5. Then and Now: Ethiopia's float of 29 July 2024 next to Nigeria's unification of 14 June 2023
    # value of the currency in dollars, 100 on the last day of the old rate, by trading days from the change
    length = 350
    ng_base = naira.loc[:"2023-06-13"].iloc[-1]
    et_base = birr.loc[:"2024-07-26"].iloc[-1]
    ng_after = (ng_base / naira.loc["2023-06-14":]).iloc[:length].to_numpy() * 100
    et_after = (et_base / birr.loc["2024-07-29":]).iloc[:length].to_numpy() * 100
    after = pd.DataFrame(
        {
            "Nigeria": np.r_[100, ng_after, [np.nan] * (length - len(ng_after))],
            "Ethiopia": np.r_[100, et_after, [np.nan] * (length - len(et_after))],
        },
        index=range(0, length + 1),
    )
    both = pd.DataFrame(
        {"Nigeria": inflation.loc["2022-01":"2025-12"], "Ethiopia": inflation_et.loc["2022-01":"2025-12"]}
    )
    out["ngn-then"] = {
        "type": "tabs",
        "title": "Nigeria's unification of 2023 and Ethiopia's float of 2024",
        "subtitle": "Value of the currency in US dollars by trading days from the change (100 = 13 June 2023 and 26 July 2024, the last days of the old rate), 350 days, and the change in consumer prices on a year earlier, monthly, January 2022 to December 2025",
        "note": [
            f"Day 0 is the last day of the old rate: 13 June 2023 for the naira ({ng_base:.0f} per dollar) and 26 July 2024 for the birr ({et_base:.1f} per dollar). After 100 trading days the naira was worth {after.loc[100, 'Nigeria']:.0f} and the birr {after.loc[100, 'Ethiopia']:.0f}; after 350 days {after.loc[350, 'Nigeria']:.0f} and {after.loc[350, 'Ethiopia']:.0f}. Trading days are the days with a closing price in the data.",
            f"Inflation in Ethiopia was {inflation_et.loc['2024-06']:.1%} in June 2024, the month before the float, {inflation_et.loc['2024-10']:.1%} in October 2024 and {inflation_et.loc['2025-12']:.1%} in December 2025. Nigeria's figures from January 2025 are on its new index.",
        ],
        "source": f"{FX}; {CPI}; {CPI_ET}",
        "tabs": [
            tab(
                "Currency after the change",
                chart(
                    "Value of the currency after the change",
                    after,
                    {"Nigeria": "Naira from June 2023", "Ethiopia": "Birr from July 2024"},
                    "number",
                    1,
                    xname="Trading days from the change",
                ),
            ),
            tab(
                "Inflation",
                chart(
                    "Consumer price inflation in Nigeria and Ethiopia",
                    both,
                    {"Nigeria": "Nigeria", "Ethiopia": "Ethiopia"},
                    "percent",
                    markers=markers(("2023-06", "Nigeria unifies"), ("2024-07", "Ethiopia floats")),
                ),
            ),
        ],
    }

    # numbers for the text
    value = lambda a, b: 1 - naira.loc[:a].iloc[-1] / naira.loc[:b].iloc[-1]
    print("naira mid-2014", naira.loc[:"2014-06-30"].iloc[-1], "end 2025", naira.iloc[-1], "lost", value("2014-06-30", "2025-12-31"))
    print("float 2016 lost to end 2016", value("2016-06-17", "2016-12-31"), "to 2016-06-22", value("2016-06-17", "2016-06-22"))
    print("unification lost to end June 2023", value("2023-06-13", "2023-06-30"), "to end 2023", value("2023-06-13", "2023-12-31"), "to end Feb 2024", value("2023-06-13", "2024-02-29"))
    print("jan 2024", value("2024-01-26", "2024-02-29"), "max", naira.loc["2024"].max(), naira.loc["2024"].idxmax())
    print("since unification to end 2025", value("2023-06-13", "2025-12-31"), "2025 change", naira.loc[:"2024-12-31"].iloc[-1], naira.iloc[-1])
    print("brent fall", brent.loc["2014-06"], brent.loc["2016-01"], 1 - brent.loc["2016-01"] / brent.loc["2014-06"])
    print("reserves", reserves.loc["2010":"2025"].round(1).to_dict())
    print("official yearly", official.loc["2014":"2025"].round(0).to_dict())
    print("inflation", inflation.loc[["2016-01", "2016-06", "2017-01", "2019-12", "2023-05", "2023-06", "2024-01", "2024-06", "2024-12", "2025-01", "2025-12"]].round(3).to_dict())
    print("inflation max", inflation.loc["2022-01":"2024-12"].max(), inflation.loc["2022-01":"2024-12"].idxmax(), "2016-17 max", inflation.loc["2016-01":"2017-12"].max(), inflation.loc["2016-01":"2017-12"].idxmax())
    print("ng day 350 date", naira.loc["2023-06-14":].index[349], "et day 350", birr.loc["2024-07-29":].index[349], "ng day 100", naira.loc["2023-06-14":].index[99])
    print("ethiopia", inflation_et.loc[["2023-12", "2024-06", "2024-07", "2024-10", "2024-12", "2025-06", "2025-12"]].round(3).to_dict())
    print("birr", et_base, birr.loc["2024-07-29":].iloc[:10].round(1).to_dict(), "end 2025", birr.iloc[-1], "lost", 1 - et_base / birr.iloc[-1])
    print(after.loc[[0, 5, 10, 20, 50, 100, 200, 300, 350]].round(1).to_string())
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT.relative_to(OUTPUT.parent.parent.parent.parent)}")
    for key, spec in data["charts"].items():
        print(key, "|", spec["note"] if "note" in spec else "")


if __name__ == "__main__":
    main()

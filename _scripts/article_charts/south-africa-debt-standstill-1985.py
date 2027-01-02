"""The charts of /articles/south-africa-debt-standstill-1985.

Writes assets/data/article-charts/south-africa-debt-standstill-1985.json and nothing else.
No key needed: the gold price and foreign reserves come from the World Bank, the daily exchange
rate from the Bank for International Settlements, and yearly GDP, output per person and the
current account from the Global Macro Database, all through the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/south-africa-debt-standstill-1985.py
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

SLUG = "south-africa-debt-standstill-1985"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS_FX = "Bank for International Settlements, US dollar exchange rates"
RESERVES = "World Bank, total reserves including gold (from the IMF's International Financial Statistics)"
COMMODITIES = "World Bank, Commodity Price Data (the Pink Sheet)"
COUNTRY = "South Africa"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def as_text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    out = {}

    # 1. Gold price, monthly, 1975 to 1990
    prices = economics.get_commodity_prices()
    gold = as_text(prices[["Gold"]])["Gold"].loc["1975-01":"1990-12"]
    peak_month = gold.loc["1979-01":"1981-12"].idxmax()
    out["sad-gold"] = {
        "type": "line",
        "title": "Gold price",
        "subtitle": "US dollars per troy ounce, monthly average, January 1975 to December 1990",
        "note": [
            f"Gold peaked at ${gold.loc[peak_month]:,.0f} an ounce in {pd.Timestamp(peak_month + "-01"):%B %Y} and averaged ${gold.loc['1985-01':'1985-12'].mean():,.0f} in 1985, {1 - gold.loc['1985-01':'1985-12'].mean() / gold.loc[peak_month]:.0%} lower.",
            "Gold was South Africa's largest export by far in these years, so its price set much of what the country earned abroad.",
        ],
        "source": COMMODITIES,
        "x": list(gold.index),
        "series": [{"name": "Gold ($ per ounce)", "data": values(gold, 0)}],
        "format": "number",
        "area": True,
        "markers": markers((peak_month, "Peak"), ("1985-09", "Standstill")),
    }

    # 2. Rand per dollar, daily July 1984 to December 1986, and month-end 1983 to 2025
    rand = as_text(economics.get_exchange_rates(countries=[COUNTRY], period="daily"))[COUNTRY].dropna()
    crisis = rand.loc["1984-07-01":"1986-12-31"]
    before_day = rand.loc[:"1985-07-19"].index[-1]
    worst_august = rand.loc["1985-08-01":"1985-08-31"]
    long = rand.loc["1983-01-01":"2025-12-31"]
    long.index = pd.to_datetime(long.index)
    monthly = long.resample("ME").last()
    monthly.index = monthly.index.strftime("%Y-%m")
    last_day = rand.loc[:"2025-12-31"].index[-1]
    fall = 1 - rand.loc[before_day] / worst_august.max()
    out["sad-rand"] = {
        "type": "tabs",
        "title": "South African rand per US dollar",
        "subtitle": "Rand per dollar, daily from July 1984 to December 1986, and at the end of each month from January 1983 to December 2025",
        "note": [
            f"On {pd.Timestamp(before_day):%d %B %Y}, the last trading day before the state of emergency, a dollar cost {rand.loc[before_day]:.2f} rand. On {pd.Timestamp(worst_august.idxmax()):%d %B %Y} it cost {worst_august.max():.2f}: in dollars the rand had lost {fall:.0%} of its value in under six weeks. The weakest close of the crisis came later, {rand.loc['1985-01-01':'1986-12-31'].max():.2f} on {pd.Timestamp(rand.loc['1985-01-01':'1986-12-31'].idxmax()):%d %B %Y}.",
            "The series has no rates from 28 August to 2 September 1985, when the foreign exchange market and the Johannesburg Stock Exchange were closed. From September 1985 to March 1995 foreign investors traded South African shares through a separate, cheaper financial rand; the series is the commercial rate at which trade and loans were paid.",
            f"At the start of 1983 a dollar cost {rand.loc['1983-01-01':].iloc[0]:.2f} rand. On {pd.Timestamp(last_day):%d %B %Y} it cost {rand.loc[last_day]:.2f}.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab("1984 to 1986", {
                "type": "line",
                "title": "South African rand per US dollar",
                "x": list(crisis.index),
                "series": [{"name": "Rand per dollar", "data": values(crisis, 4)}],
                "format": "number",
                "markers": markers(("1985-07-22", "Emergency"), ("1985-09-03", "Standstill")),
            }),
            tab("1983 to 2025", {
                "type": "line",
                "title": "South African rand per US dollar",
                "x": list(monthly.index),
                "series": [{"name": "Rand per dollar", "data": values(monthly, 4)}],
                "format": "number",
                "markers": markers(("1985-08", "Standstill"), ("1994-04", "First free election")),
            }),
        ],
    }

    # 3. Current account to GDP and foreign reserves, 1975 to 1995
    current = as_text(economics.get_current_account_balance_to_gdp_ratio(countries=[COUNTRY]))[COUNTRY].loc["1975":"1995"]
    reserves = as_text(economics.get_foreign_exchange_reserves(countries=[COUNTRY]))[COUNTRY].loc["1975":"1995"] / 1000
    debt_crisis = as_text(economics.get_sovereign_debt_crisis(countries=[COUNTRY]))[COUNTRY]
    crisis_years = [year for year, flag in debt_crisis.items() if flag == 1 and "1975" <= year <= "1995"]
    out["sad-payments"] = {
        "type": "tabs",
        "title": "South Africa's current account and foreign reserves",
        "subtitle": "Current account balance as a share of GDP, and total reserves including gold at the end of the year in billions of US dollars, yearly, 1975 to 1995",
        "note": [
            f"The current account went from a deficit of {abs(current.loc['1984']):.1%} of GDP in 1984 to a surplus of {current.loc['1985']:.1%} in 1985 and {current.loc['1987']:.1%} in 1987. It was in surplus every year from 1985 to 1993 and about in balance in 1994 ({current.loc["1994"]:.2%}), before going back into deficit in 1995.",
            f"Reserves were ${reserves.loc['1980']:.1f} billion at the end of 1980, ${reserves.loc['1984']:.1f} billion at the end of 1984 and ${reserves.loc['1985']:.1f} billion at the end of 1985, against about $14 billion of short-term foreign debt. They include gold, so part of their fall after 1980 is the lower gold price.",
            f"The Global Macro Database marks {' and '.join(crisis_years)} as years of a sovereign debt crisis in South Africa: the standstill of 1985 and the last of its follow-up arrangements.",
        ],
        "source": f"{GMD}; {RESERVES}",
        "tabs": [
            tab("Current account", {
                "type": "bar",
                "title": "Current account balance of South Africa",
                "x": list(current.index),
                "series": [{"name": "Current account to GDP", "data": values(current)}],
                "format": "percent",
                "markers": markers(("1985", "Standstill")),
            }),
            tab("Foreign reserves", {
                "type": "bar",
                "title": "Foreign reserves of South Africa",
                "x": list(reserves.index),
                "series": [{"name": "Reserves ($ billion)", "data": values(reserves, 2)}],
                "format": "number",
                "markers": markers(("1985", "Standstill")),
            }),
        ],
    }

    # 4. Real GDP per person, 1981 = 100, 1975 to 1995 and 1975 to 2025
    person = as_text(economics.get_real_gross_domestic_product_per_capita(countries=[COUNTRY]))[COUNTRY].loc["1975":"2025"]
    rebased = person / person.loc["1981"] * 100
    low = rebased.loc["1981":"2000"].idxmin()
    top = rebased.idxmax()
    inflation = as_text(economics.get_inflation_rate(countries=[COUNTRY], period="yearly"))[COUNTRY]

    def person_chart(end):
        part = rebased.loc[:end]
        return {
            "type": "line",
            "title": "Real GDP per person in South Africa",
            "x": list(part.index),
            "series": [{"name": "Real GDP per person", "data": values(part, 1)}],
            "format": "number",
            "markers": markers(("1985", "Standstill"), ("1994", "First free election")),
        }

    out["sad-person"] = {
        "type": "tabs",
        "title": "Real GDP per person in South Africa",
        "subtitle": "Gross domestic product per person after inflation, 1981 = 100, yearly, 1975 to 1995 and 1975 to 2025",
        "note": [
            f"Output per person peaked in 1981 and fell in most years after it, to {rebased.loc[low]:.0f} in {low} (1981 = 100). It was back above the level of 1981 in {next(y for y in rebased.index if y > low and rebased.loc[y] >= 100)}, reached {rebased.loc[top]:.0f} in {top} and was {rebased.loc['2025']:.0f} in 2025.",
            f"Consumer prices rose {inflation.loc['1986']:.0%} in 1986, as the weaker rand made imports dearer, against {inflation.loc['1984']:.0%} in 1984.",
            "The figures for 2025 are early estimates and may be revised.",
        ],
        "source": GMD,
        "tabs": [
            tab("1975 to 1995", person_chart("1995")),
            tab("1975 to 2025", person_chart("2025")),
        ],
    }

    # 5. Then and Now: value of the rand in dollars by trading days, 1985 and 2015
    value = 1 / rand
    days = 60
    starts = {"From 19 July 1985": "1985-07-19", "From 9 December 2015": "2015-12-09"}
    paths = {}
    for name, start in starts.items():
        path = value.loc[start:].iloc[: days + 1]
        paths[name] = (path / path.iloc[0] * 100).reset_index(drop=True)
    frame = pd.DataFrame(paths)
    low_85 = frame["From 19 July 1985"].min()
    low_15 = frame["From 9 December 2015"].min()
    reserves_2015 = as_text(economics.get_foreign_exchange_reserves(countries=[COUNTRY]))[COUNTRY].loc["2015"] / 1000
    out["sad-then"] = {
        "type": "line",
        "title": "Value of the rand in US dollars, 1985 and 2015",
        "subtitle": "Dollars per rand by trading days from 19 July 1985 and 9 December 2015, first day = 100, 60 trading days",
        "note": [
            f"In 1985 the rand's value in dollars fell to {low_85:.0f} (first day = 100) after {int(frame['From 19 July 1985'].idxmin())} trading days. After 9 December 2015 it fell to {frame['From 9 December 2015'].iloc[2]:.0f} in two trading days and its low in these 60 days was {low_15:.0f}, after {int(frame['From 9 December 2015'].idxmin())} days.",
            f"The rate of 9 December 2015 is from before the announcement, which came that evening. The 1985 path has a gap of four trading days while the markets were closed. Reserves were ${reserves_2015:.1f} billion at the end of 2015.",
        ],
        "source": BIS_FX,
        "x": [int(i) for i in frame.index],
        "series": [{"name": name, "data": values(frame[name], 1)} for name in frame.columns],
        "format": "number",
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

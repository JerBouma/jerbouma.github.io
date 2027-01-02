"""The charts of /articles/britain-lost-decade-of-pay.

Writes assets/data/article-charts/britain-lost-decade-of-pay.json and nothing else.
No key needed: pay is the Office for National Statistics' average weekly earnings (KAB9, read with
the Finance Toolkit's ONS reader), prices the Finance Toolkit's consumer price index of the United
Kingdom, output per hour the OECD's GDP per hour worked, and the long history the Bank of
England's millennium of macroeconomic data.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/britain-lost-decade-of-pay.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics
from financetoolkit.economics.sources import ons_model

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "britain-lost-decade-of-pay"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

# average weekly earnings of Great Britain, whole economy, total pay, seasonally adjusted (KAB9)
EARNINGS = "employmentandlabourmarket/peopleinwork/earningsandworkinghours/timeseries/kab9/lms"
ONS = "Office for National Statistics, average weekly earnings (KAB9)"
CPI = "Office for National Statistics, consumer price index (D7BT)"
BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
OECD = "OECD, GDP per hour worked"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def month_name(period) -> str:
    return pd.Period(period, "M").strftime("%B %Y")


def pay_and_prices():
    """Monthly average weekly earnings and consumer prices, January 2000 to December 2025."""
    earnings = ons_model.collect_ons_series(EARNINGS, "UK average weekly earnings")["United Kingdom"].astype(float)
    prices = Economics(start_date="1999-01-01", end_date="2025-12-31").get_consumer_price_index(
        countries="United Kingdom", period="monthly", rounding=6
    )["United Kingdom"].astype(float)
    frame = pd.DataFrame({"Pay": earnings, "Prices": prices}).dropna().loc["2000-01":"2025-12"]
    frame.index = frame.index.astype(str)
    return frame


def real_pay(frame) -> pd.Series:
    """Weekly pay divided by consumer prices, as a three-month average, March 2008 = 100."""
    real = (frame["Pay"] / frame["Prices"]).rolling(3).mean()
    return real / real.loc["2008-03"] * 100


def regained(series, peak) -> str:
    """The first month from which the series stays at or above its value at the peak."""
    after = series.loc[peak:]
    level = series.loc[peak]
    return next(m for m in after.index[1:] if (after.loc[m:] >= level).all())


def charts() -> dict:
    out = {}
    frame = pay_and_prices()
    real = real_pay(frame)

    # 1. Pay growth against inflation, yearly averages of the months
    yearly = frame.groupby(frame.index.str[:4]).mean()
    growth = yearly.pct_change().loc["2001":"2019"]
    behind = [year for year in growth.index if growth.loc[year, "Pay"] < growth.loc[year, "Prices"]]
    out["lwp-growth"] = {
        "type": "line",
        "title": "Pay and prices in Britain",
        "subtitle": "Yearly change in average weekly earnings and in consumer prices, 2001 to 2019",
        "note": [
            f"Pay rose {growth.loc['2001':'2007', 'Pay'].mean():.1%} a year on average from 2001 to 2007 and {growth.loc['2009':'2014', 'Pay'].mean():.1%} from 2009 to 2014. Prices rose faster than pay in "
            + ", ".join(behind[:-1]) + f" and {behind[-1]}.",
            "Each year is the average of its twelve months against the average of the year before. Earnings are total pay including bonuses, for Great Britain; prices are the consumer price index of the United Kingdom.",
        ],
        "source": "Office for National Statistics, average weekly earnings (KAB9) and consumer price index (D7BT)",
        "x": list(growth.index),
        "series": [
            {"name": "Pay", "data": values(growth["Pay"])},
            {"name": "Prices", "data": values(growth["Prices"])},
        ],
        "format": "percent",
        "markers": markers(("2008", "Financial crisis"), ("2011", "VAT to 20%")),
    }

    # 2. Real weekly pay, 2000 to 2019
    low = real.loc["2008":"2019"].idxmin()
    part = real.loc["2000-01":"2019-12"]
    out["lwp-real"] = {
        "type": "line",
        "title": "Real weekly pay in Britain",
        "subtitle": "Average weekly earnings divided by consumer prices, three-month average, March 2008 = 100, January 2000 to December 2019",
        "note": [
            f"Real pay was highest in March 2008 and lowest in {month_name(low)}, {100 - real.loc[low]:.1f}% lower. In December 2019 it was still {100 - real.loc['2019-12']:.1f}% below March 2008.",
            "Earnings are total pay including bonuses, seasonally adjusted. The Office for National Statistics deflates them with a price index that includes housing costs (CPIH), which gives slightly different figures.",
        ],
        "source": "Office for National Statistics, average weekly earnings (KAB9) and consumer price index (D7BT)",
        "x": list(part.index),
        "series": [{"name": "Real weekly pay", "data": values(part, 2)}],
        "format": "number",
        "markers": markers(("2008-09", "Lehman"), ("2010-06", "Pay freeze"), ("2011-01", "VAT rise")),
    }

    # 3. Output per hour and its trend before 2008
    productivity = Economics(start_date="1970-01-01", end_date="2025-12-31").get_labour_productivity(
        countries="United Kingdom"
    )["United Kingdom"].astype(float).dropna()
    productivity.index = productivity.index.year
    years = np.arange(1980, 2026)
    fit = np.polyfit(np.arange(1980, 2008), np.log(productivity.loc[1980:2007]), 1)
    trend = pd.Series(np.exp(np.polyval(fit, years)), index=years)

    def rate(start, end):
        return (productivity[end] / productivity[start]) ** (1 / (end - start)) - 1

    out["lwp-productivity"] = {
        "type": "line",
        "title": "Output per hour worked in the United Kingdom",
        "subtitle": "GDP per hour worked in US dollars at 2020 prices and purchasing power, 1980 to 2025, with the trend of 1980 to 2007",
        "note": [
            f"Output per hour grew {rate(1980, 2007):.1%} a year from 1980 to 2007 and {rate(2007, 2019):.1%} a year from 2007 to 2019. In 2019 it was {1 - productivity[2019] / trend[2019]:.0%} below the trend of 1980 to 2007, and in 2025 {1 - productivity[2025] / trend[2025]:.0%} below it.",
            "The trend is a straight line through the logarithm of output per hour from 1980 to 2007, carried forward.",
        ],
        "source": OECD,
        "x": [str(y) for y in years],
        "series": [
            {"name": "Output per hour", "data": values(productivity.reindex(years), 2)},
            {"name": "Trend of 1980 to 2007", "data": values(trend, 2), "dashed": True},
        ],
        "format": "number",
        "markers": markers(("2008", "Financial crisis")),
    }

    # 4. The longest spells below an earlier high, 1800 to 2025, yearly
    history = Economics(start_date="1700-01-01").get_millennium_of_macroeconomic_data(series="Real consumption wages")
    history.index = history.index.year
    wage = history["Real consumption wages"].astype(float).loc[1800:2016]
    ratio = yearly["Pay"] / yearly["Prices"]
    ratio.index = ratio.index.astype(int)
    wage = pd.concat([wage, wage[2016] * ratio.loc[2017:2025] / ratio[2016]])
    spells, peak, peak_year = [], wage.iloc[0], wage.index[0]
    for year, level in wage.iloc[1:].items():
        if level >= peak:
            if year - peak_year > 1:
                spells.append((peak_year, year, year - peak_year - 1, wage.loc[peak_year:year].min() / peak - 1))
            peak, peak_year = level, year
    spells = sorted(spells, key=lambda s: -s[2])[:6]
    names = [f"{a} to {b}" for a, b, _, _ in spells]
    out["lwp-spells"] = {
        "type": "hbar",
        "title": "The longest waits for real wages in Britain",
        "subtitle": "Years in a row in which the real consumption wage was below an earlier high, the six longest spells, 1800 to 2025",
        "note": [
            "Each bar counts the years between a high of the real wage and the first year it was higher again. The deepest fall within each: "
            + ", ".join(f"{a} to {b}, {-d:.0%}" for a, b, _, d in spells) + ".",
            "Yearly averages. The Bank of England's series ends in 2016 and is carried on with average weekly earnings divided by consumer prices. The year 2021 is lifted by the pandemic, when many of the lowest paid were out of work or on furlough, which raised the average of those still paid; on the monthly figures real pay only stayed above its level of March 2008 from July 2025.",
        ],
        "source": BOE + "; " + "Office for National Statistics, average weekly earnings (KAB9) and consumer price index (D7BT)",
        "x": names,
        "series": [{"name": "Years", "data": [s[2] for s in spells]}],
        "format": "count",
        "highlight": names.index("2007 to 2021"),
    }

    # 5. Then and now: the squeeze of 2022 next to 2008, and where real pay stands
    second_peak = real.loc["2021-01":"2022-06"].idxmax()
    months = 96

    def from_peak(peak):
        after = real.loc[peak:].iloc[: months + 1]
        return after / after.iloc[0] * 100

    first, second = from_peak("2008-03"), from_peak(second_peak)
    back_first, back_second = regained(real, "2008-03"), regained(real, second_peak)
    gap = lambda a, b: (pd.Period(b, "M") - pd.Period(a, "M")).n
    out["lwp-then-now"] = {
        "type": "tabs",
        "title": "Real weekly pay in Britain after 2008 and after 2022",
        "subtitle": "Average weekly earnings divided by consumer prices, three-month average, by months from each high (high = 100), and March 2008 = 100 from January 2000 to December 2025",
        "note": [
            f"The first high is March 2008 and the second {month_name(second_peak)}. After the first, real pay was lowest {100 - first.min():.1f}% below it, after {int(first.values.argmin())} months; after the second {100 - second.min():.1f}% below, after {int(second.values.argmin())} months. It stayed above the high of {month_name(second_peak)} from {month_name(back_second)}, {gap(second_peak, back_second)} months later, and above that of March 2008 from {month_name(back_first)}, {gap('2008-03', back_first)} months later.",
            f"In December 2025 real weekly pay was {real.loc['2025-12'] - 100:.1f}% above March 2008.",
        ],
        "source": "Office for National Statistics, average weekly earnings (KAB9) and consumer price index (D7BT)",
        "tabs": [
            {
                "type": "line",
                "label": "From each high",
                "title": "By months from the high, 96 months",
                "x": list(range(months + 1)),
                "xname": "Months from the high",
                "series": [
                    {"name": "From March 2008", "data": values(first, 2)},
                    {"name": f"From {month_name(second_peak)}", "data": values(second.reindex(second.index), 2) + [None] * (months + 1 - len(second))},
                ],
                "format": "number",
            },
            {
                "type": "line",
                "label": "2000 to 2025",
                "title": "March 2008 = 100, January 2000 to December 2025",
                "x": list(real.loc["2000-03":].index),
                "series": [{"name": "Real weekly pay", "data": values(real.loc["2000-03":], 2)}],
                "format": "number",
                "markers": markers(("2008-09", "Lehman"), ("2020-03", "Pandemic"), ("2022-02", "Ukraine invasion")),
            },
        ],
    }
    return out


if __name__ == "__main__":
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")
    for key, chart in data["charts"].items():
        print(key, "|", " ".join(chart["note"]) if isinstance(chart.get("note"), list) else "")

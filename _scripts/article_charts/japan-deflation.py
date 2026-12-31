"""The charts of /articles/japan-deflation.

Writes assets/data/article-charts/japan-deflation.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module (Statistics Bureau of
Japan consumer prices, Global Macro Database GDP deflator, OECD unit labour costs, Bank of Japan
overnight call rate, Ministry of Finance 10-year government bond yield).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/japan-deflation.py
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

SLUG = "japan-deflation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SBJ = "Statistics Bureau of Japan, consumer price index"
GMD = "Global Macro Database, GDP deflator"
OECD_ULC = "OECD, unit labour costs"
BOJ = "Bank of Japan, uncollateralized overnight call rate"
MOF = "Japan Ministry of Finance, 10-year government bond yield"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def yearly(series) -> pd.Series:
    series = series.astype(float)
    series.index = series.index.astype(str).str[:4]
    return series[~series.index.duplicated(keep="last")]


def month(label: str) -> str:
    return pd.Period(label[:7], "M").strftime("%B %Y")


def charts() -> dict:
    economics = Economics(start_date="1985-01-01", end_date="2025-12-31")
    out = {}

    # 1. Consumer prices, yearly average, 1997 = 100
    cpi = yearly(economics.get_consumer_price_index(countries=["Japan"], period="yearly")["Japan"])
    cpi_index = cpi / cpi.loc["1997"] * 100
    inflation = cpi.pct_change()
    falling = [year for year in map(str, range(1998, 2013)) if inflation.loc[year] < 0]
    above = cpi.loc["1999":][cpi.loc["1999":] > cpi.loc["1998"]].index[0]
    prices_marks = markers(("1998", "1998"), ("2001", "Mild deflation"), ("2012", "2012"))
    out["jdf-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in Japan",
        "subtitle": "Consumer price index, yearly average, 1997 = 100, 1990 to 2012 and 1990 to 2025",
        "note": [
            f"Prices were {1 - cpi.loc['2012'] / cpi.loc['1998']:.1%} lower in 2012 than in 1998. They fell on the year before in {len(falling)} of the {2012 - 1998 + 1} years from 1998 to 2012, by at most {-inflation.loc['1998':'2012'].min():.1%} (in {inflation.loc['1998':'2012'].idxmin()}), and rose by more than 1% only in 2008, the year of the oil price peak.",
            "The consumption tax went up from 3% to 5% in April 1997 and to 8% in April 2014, which lifted the price level in those years once.",
            f"The yearly average first passed its 1998 level again in {above}. Consumer prices rose {inflation.loc['2025']:.1%} in 2025 and were {cpi.loc['2025'] / cpi.loc['2012'] - 1:.0%} higher than in 2012.",
        ],
        "source": SBJ,
        "tabs": [
            tab("1990 to 2012", line("Consumer prices in Japan, 1997 = 100", pd.DataFrame({"CPI": cpi_index.loc["1990":"2012"]}), {"CPI": "Consumer prices"}, "number", 2, markers=prices_marks)),
            tab("1990 to 2025", line("Consumer prices in Japan, 1997 = 100", pd.DataFrame({"CPI": cpi_index.loc["1990":"2025"]}), {"CPI": "Consumer prices"}, "number", 2, markers=prices_marks + markers(("2013", "2% target")))),
        ],
    }

    # 2. The GDP deflator against consumer prices, 1997 = 100
    deflator = yearly(economics.get_gross_domestic_product_deflator(countries=["Japan"])["Japan"])
    deflator_index = deflator / deflator.loc["1997"] * 100
    both = pd.DataFrame({"Deflator": deflator_index, "CPI": cpi_index}).loc["1990":"2012"]
    back = deflator.loc["1998":][deflator.loc["1998":] > deflator.loc["1997"]].index[0]
    out["jdf-deflator"] = {
        "type": "line",
        "title": "The GDP deflator and consumer prices in Japan",
        "subtitle": "GDP deflator and consumer price index, yearly, 1997 = 100, 1990 to 2012",
        "note": [
            "The GDP deflator is the price of everything the economy produces: nominal GDP divided by real GDP. Unlike consumer prices it leaves out imports and takes in the prices of investment goods, exports and what the government buys.",
            f"The deflator was {100 - deflator_index.loc['2012']:.1f}% lower in 2012 than in 1997, consumer prices {100 - cpi_index.loc['2012']:.1f}%. The deflator first passed its 1997 level again in {back}.",
        ],
        "source": f"{GMD} and {SBJ}",
        "x": list(both.index),
        "series": [
            {"name": "GDP deflator", "data": values(both["Deflator"], 2)},
            {"name": "Consumer prices", "data": values(both["CPI"], 2)},
        ],
        "format": "number",
        "markers": markers(("2001", "Mild deflation"),),
    }

    # 3. Unit labour costs against consumer prices, yearly average of the quarters, 1997 = 100
    ulc = economics.get_unit_labour_costs(countries=["Japan"])["Japan"].astype(float)
    ulc.index = ulc.index.astype(str)
    ulc_year = ulc.groupby(ulc.index.str[:4]).mean()
    ulc_index = ulc_year / ulc_year.loc["1997"] * 100
    pay = pd.DataFrame({"ULC": ulc_index, "CPI": cpi_index})
    out["jdf-pay"] = {
        "type": "tabs",
        "title": "Unit labour costs and consumer prices in Japan",
        "subtitle": "Unit labour costs (average of the quarters) and the consumer price index, yearly, 1997 = 100, 1990 to 2012 and 1990 to 2025",
        "note": [
            "Unit labour costs are what employers pay their staff, wages, bonuses and social charges, for each unit of real output. They fall when pay falls or when output per worker rises faster than pay.",
            f"They were {100 - ulc_index.loc['2012']:.0f}% below 1997 in 2012 and {100 - ulc_index.loc['2025']:.0f}% below in 2025, having risen {ulc_year.loc['2025'] / ulc_year.loc['2012'] - 1:.0%} from 2012 to 2025.",
        ],
        "source": f"{OECD_ULC} and {SBJ}",
        "tabs": [
            tab("1990 to 2012", line("Unit labour costs and consumer prices in Japan, 1997 = 100", pay.loc["1990":"2012"], {"ULC": "Unit labour costs", "CPI": "Consumer prices"}, "number", 2, markers=markers(("1997", "1997")))),
            tab("1990 to 2025", line("Unit labour costs and consumer prices in Japan, 1997 = 100", pay.loc["1990":"2025"], {"ULC": "Unit labour costs", "CPI": "Consumer prices"}, "number", 2, markers=markers(("1997", "1997"), ("2013", "2% target")))),
        ],
    }

    # 4. The overnight call rate (from 1998) and the 10-year yield, monthly averages
    call = economics.get_overnight_rate(countries=["Japan"])["Japan"].dropna().astype(float)
    call.index = call.index.astype(str)
    call_month = call.groupby(call.index.str[:7]).mean()
    bond = economics.get_long_term_interest_rate(countries=["Japan"], period="monthly")["Japan"].dropna().astype(float)
    bond.index = bond.index.astype(str).str[:7]
    rates = pd.DataFrame({"Call": call_month, "Bond": bond}).sort_index()
    span12 = rates.loc["1995-01":"2012-12"]
    span25 = rates.loc["1995-01":"2025-12"]
    low_bond = bond.loc["1998-01":"2012-12"]
    rate_marks = markers(("1999-02", "Zero rate"), ("2001-03", "Quantitative easing"), ("2006-07", "Rate rise"))
    real_2002 = 0.0 - inflation.loc["2002"]
    out["jdf-rates"] = {
        "type": "tabs",
        "title": "Interest rates in Japan",
        "subtitle": "Overnight call rate (from January 1998) and 10-year government bond yield, average of each month, 1995 to 2012 and 1995 to 2025",
        "note": [
            f"The overnight call rate is the rate banks pay each other for a loan until the next day, the rate the Bank of Japan steers. It averaged {call_month.loc['2002-01':'2005-12'].mean():.2%} from 2002 to 2005: zero, apart from the last decimals. The series in the data starts in January 1998.",
            f"The 10-year yield averaged {low_bond.mean():.1%} from 1998 to 2012, with a low of {low_bond.min():.2%} in {month(low_bond.idxmin())}.",
            f"With consumer prices {-inflation.loc['2002']:.1%} lower in 2002 than in 2001, a call rate of zero still meant a real rate of about {real_2002:.1%}. In December 2025 the call rate averaged {call_month.loc['2025-12']:.2%} and the 10-year yield {bond.loc['2025-12']:.2%}.",
        ],
        "source": f"{BOJ} and {MOF}",
        "tabs": [
            tab("1995 to 2012", line("Interest rates in Japan, average of each month", span12, {"Call": "Overnight call rate", "Bond": "10-year yield"}, "percent", markers=rate_marks)),
            tab("1995 to 2025", line("Interest rates in Japan, average of each month", span25, {"Call": "Overnight call rate", "Bond": "10-year yield"}, "percent", markers=rate_marks + markers(("2024-03", "End of negative rate")))),
        ],
    }

    # 5. Then and now: the GDP deflator by years from the last year before it fell, Japan 1997, China 2022
    both_defl = economics.get_gross_domestic_product_deflator(countries=["Japan", "China"])
    japan = yearly(both_defl["Japan"])
    china = yearly(both_defl["China"])
    span = 15
    path_japan = (japan.loc["1997":"2012"] / japan.loc["1997"] * 100).reset_index(drop=True)
    path_china = (china.loc["2022":"2025"] / china.loc["2022"] * 100).reset_index(drop=True)
    then = pd.DataFrame({"Japan": path_japan, "China": path_china}, index=range(span + 1))
    china_inflation = yearly(economics.get_inflation_rate(countries=["China"], period="yearly")["China"])
    out["jdf-then"] = {
        "type": "line",
        "title": "The GDP deflator of Japan from 1997 and of China from 2022",
        "subtitle": "GDP deflator, last year before it fell = 100 (Japan 1997, China 2022), by years from that year, Japan to 2012 and China to 2025",
        "note": [
            f"Three years on, Japan's deflator stood at {path_japan.loc[3]:.1f} (2000) and China's at {path_china.loc[3]:.1f} (2025). Japan's went on to {path_japan.loc[span]:.1f} in 2012.",
            f"China's consumer prices rose {china_inflation.loc['2023']:.1%} in 2023 and {china_inflation.loc['2024']:.1%} in 2024 and changed by {china_inflation.loc['2025']:.1%} in 2025.",
        ],
        "source": GMD,
        "x": [str(year) for year in then.index],
        "xname": "Years from the last year before the fall",
        "series": [
            {"name": "Japan from 1997", "data": values(then["Japan"], 2)},
            {"name": "China from 2022", "data": values(then["China"], 2)},
        ],
        "format": "number",
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

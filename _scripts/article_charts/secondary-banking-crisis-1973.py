"""The charts of /articles/secondary-banking-crisis-1973.

Writes assets/data/article-charts/secondary-banking-crisis-1973.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/secondary-banking-crisis-1973.py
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

SLUG = "secondary-banking-crisis-1973"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data for the UK (v3.1)"
OECD_HOUSES = "OECD, Analytical house price indicators"
OECD_SHARES = "OECD, Main Economic Indicators, share prices"
BIS_RATE = "Bank for International Settlements, central bank policy rates"
BIS_CREDIT = "Bank for International Settlements, credit to the non-financial sector"


def values(series, digits: int = 1) -> list:
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


def line(title, frame, names, fmt="number", digits=1, **extra) -> dict:
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def as_text(frame):
    frame = frame.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31", rounding=None)

    boe = as_text(economics.get_millennium_of_macroeconomic_data(series=["Credit", "Broad Money"]))

    # 1. Bank credit and broad money, growth over each year
    growth = boe.pct_change().loc["1963":"1980"]
    for year in ["1970", "1971", "1972", "1973", "1974", "1975"]:
        facts[f"credit_growth_{year}"] = growth.loc[year, "Credit"]
        facts[f"money_growth_{year}"] = growth.loc[year, "Broad Money"]
    facts["credit_growth_1963_1970_avg"] = growth.loc["1963":"1970", "Credit"].mean()
    out["sec-credit"] = line(
        "Bank credit and broad money in the United Kingdom",
        growth,
        {"Credit": "Credit", "Broad Money": "Broad money"},
        fmt="percent",
        digits=4,
        subtitle="Growth over each year, 1963 to 1980",
        source=BOE,
        markers=[{"x": "1971", "label": "Credit controls lifted"}],
        note=[
            "Credit is lending to households and companies in the United Kingdom, at the end of each year. Broad money is the money held by households and companies, mostly deposits.",
            "Both are in pounds, before inflation. Consumer prices rose 9% in 1971 and 7% in 1972, so most of the growth of 1972 and 1973 was more lending, not higher prices.",
        ],
    )

    # 2. House prices, in money and after inflation
    nominal = as_text(economics.get_house_prices(countries="United Kingdom", quarterly=True))["United Kingdom"]
    real = as_text(economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True))["United Kingdom"]
    houses = pd.DataFrame({"nominal": nominal, "real": real})
    houses = houses / houses.loc["1970Q1":"1970Q4"].mean() * 100
    houses = houses.loc["1968Q2":"1978Q4"]
    facts["houses_nominal_1971Q4"] = houses.loc["1971Q4", "nominal"]
    facts["houses_nominal_1973Q4"] = houses.loc["1973Q4", "nominal"]
    facts["houses_nominal_rise_1971Q4_1973Q4"] = houses.loc["1973Q4", "nominal"] / houses.loc["1971Q4", "nominal"] - 1
    facts["houses_nominal_rise_1971Q1_1973Q4"] = houses.loc["1973Q4", "nominal"] / houses.loc["1971Q1", "nominal"] - 1
    facts["houses_nominal_rise_1973Q4_1977Q2"] = houses.loc["1977Q2", "nominal"] / houses.loc["1973Q4", "nominal"] - 1
    peak = houses.loc[:"1976Q4", "real"].idxmax()
    low = houses.loc[peak:, "real"].idxmin()
    facts["houses_real_peak"] = peak
    facts["houses_real_low"] = low
    facts["houses_real_fall"] = houses.loc[low, "real"] / houses.loc[peak, "real"] - 1
    out["sec-houses"] = line(
        "House prices in the United Kingdom",
        houses,
        {"nominal": "In money", "real": "After inflation"},
        subtitle="Index, average of 1970 = 100, quarterly, 1968 to 1978",
        source=OECD_HOUSES,
        markers=[{"x": "1971Q3", "label": "Credit controls lifted"}, {"x": "1973Q4", "label": "Lifeboat"}],
        note=[
            "Prices of homes. The fringe banks lent mostly on offices, shops and land for development, for which there is no index this far back. The Bank of England dated the peak of property values to the last quarter of 1973.",
            "After inflation means divided by the price index of consumer spending, as the OECD does.",
        ],
    )

    # 3. The policy rate, at the end of each month
    rate = economics.get_central_bank_policy_rate(countries="United Kingdom")["United Kingdom"]
    rate.index = pd.PeriodIndex(rate.index, freq="D").asfreq("M")
    rate = rate.groupby(level=0).last()
    rate.index = rate.index.astype(str)
    rate = rate.loc["1970-01":"1977-12"]
    facts["rate_1972_05"] = rate.loc["1972-05"]
    facts["rate_1973_06"] = rate.loc["1973-06"]
    facts["rate_1973_07"] = rate.loc["1973-07"]
    facts["rate_1973_11"] = rate.loc["1973-11"]
    facts["rate_max_1970_1977"] = rate.max()
    out["sec-rate"] = line(
        "Bank Rate and minimum lending rate",
        rate.to_frame("rate"),
        {"rate": "Policy rate"},
        fmt="percent",
        digits=4,
        subtitle="At the end of each month, 1970 to 1977",
        source=BIS_RATE,
        markers=[{"x": "1973-11", "label": "13%"}],
        note=[
            "Bank Rate until October 1972, then minimum lending rate, which was set each week at half a percentage point above the average rate on Treasury bills, unless the Bank of England chose another level, as it did in July and November 1973.",
        ],
    )

    # 4. Share prices
    shares = as_text(economics.get_share_prices(countries="United Kingdom", period="monthly"))["United Kingdom"]
    shares = shares / shares.loc["1972-08"] * 100
    shares = shares.loc["1970-01":"1977-12"]
    facts["shares_peak"] = shares.loc[:"1973-12"].idxmax()
    facts["shares_low"] = shares.idxmin()
    facts["shares_fall"] = shares.min() / 100 - 1
    facts["shares_1973_11"] = shares.loc["1973-11"]
    facts["shares_fall_1973_11_to_low"] = shares.min() / shares.loc["1973-11"] - 1
    facts["shares_1975_06_vs_low"] = shares.loc["1975-06"] / shares.min()
    facts["shares_1975_02_vs_low"] = shares.loc["1975-02"] / shares.min()
    facts["shares_back_to_peak"] = shares.loc["1975-01":][shares.loc["1975-01":] >= 100].index[0]
    out["sec-shares"] = line(
        "Share prices in the United Kingdom",
        shares.to_frame("shares"),
        {"shares": "Share prices"},
        subtitle="Index, August 1972 = 100, monthly average, 1970 to 1977",
        source=OECD_SHARES,
        area=True,
        markers=[{"x": "1973-12", "label": "Lifeboat"}, {"x": "1975-01", "label": "Burmah Oil"}],
        note=[
            "The OECD's index of British share prices, an average over each month. The lowest day came early in January 1975, so the fall measured from daily closes is somewhat larger.",
            "Prices only, before inflation and without dividends. Consumer prices rose 16% in 1974 and 23% in 1975.",
        ],
    )

    # 5. Then and Now: credit growth to 2000 and credit against GDP to 2025
    credit_growth = as_text(economics.get_millennium_of_macroeconomic_data(series="Credit"))["Credit"].pct_change()
    later = credit_growth.loc["1980":"2000"].to_frame("credit")
    for year in ["1986", "1987", "1988", "1989", "1990", "1991", "1992", "1993"]:
        facts[f"credit_growth_{year}"] = credit_growth.loc[year]
    ratio = as_text(economics.get_credit_to_gdp_ratio(countries="United Kingdom"))["United Kingdom"]
    ratio = ratio.loc["1963Q1":"2025Q4"]
    facts["ratio_1973Q4"] = ratio.loc["1973Q4"]
    facts["ratio_1990Q4"] = ratio.loc["1990Q4"]
    facts["ratio_peak"] = ratio.idxmax()
    facts["ratio_peak_value"] = ratio.max()
    facts["ratio_2024Q4"] = ratio.loc["2024Q4"]
    facts["ratio_2025Q4"] = ratio.loc["2025Q4"]
    out["sec-then"] = {
        "type": "tabs",
        "title": "Credit in the United Kingdom",
        "tabs": [
            {
                **line(
                    "Bank credit in the United Kingdom",
                    later,
                    {"credit": "Credit"},
                    fmt="percent",
                    digits=4,
                    subtitle="Growth over each year, 1980 to 2000",
                    source=BOE,
                    markers=[{"x": "1988", "label": "Peak of the boom"}, {"x": "1991", "label": "BCCI closed"}],
                    note=[
                        "Credit is lending to households and companies, at the end of each year, in pounds before inflation.",
                    ],
                ),
                "label": "1980 to 2000",
            },
            {
                **line(
                    "Credit against GDP in the United Kingdom",
                    ratio.to_frame("ratio"),
                    {"ratio": "Credit to GDP"},
                    fmt="percent",
                    digits=4,
                    subtitle="Credit to households and companies, % of GDP, quarterly, 1963 to 2025",
                    source=BIS_CREDIT,
                    area=True,
                    markers=[{"x": "1973Q4", "label": "Lifeboat"}, {"x": "1991Q3", "label": "BCCI"}, {"x": "2007Q3", "label": "Northern Rock"}],
                    note=[
                        "All credit to households and companies outside finance, from banks and from other lenders and bond markets, against GDP over the past four quarters.",
                    ],
                ),
                "label": "1963 to 2025",
            },
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    for key, value in facts.items():
        print(f"{key}: {value:.4f}" if isinstance(value, float) else f"{key}: {value}")
    print(f"wrote {OUTPUT}")

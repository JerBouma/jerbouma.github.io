"""The charts of /articles/commodity-seasonality.

Writes assets/data/article-charts/commodity-seasonality.json and nothing else.

Monthly commodity prices of the World Bank (the Pink Sheet), January 1960 to December 2025
(`Economics.get_commodity_prices`), and the daily prices of two exchange-traded funds that hold futures, the
Teucrium Corn Fund (CORN) and the United States Natural Gas Fund (UNG), from `Toolkit.get_historical_data`.

- Seasonal profile: the log price minus its centred 12-month moving average (2x12, the classical
  ratio-to-moving-average method, so a trend does not show up as a season), averaged per calendar month and
  turned back into a percentage above or below the trend.
- Whether the months differ by more than chance: a one-way analysis of variance of the monthly log price changes
  by calendar month.
- Spot against a fund: the change from the harvest (September-October average) to the next May-June average for
  maize and the CORN fund, and from March-April to the December-January average for US natural gas and the UNG
  fund. Both use monthly averages (the fund's of its daily adjusted closes), so they cover the same days.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/commodity-seasonality.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit import Economics, Toolkit  # noqa: E402

SLUG = "commodity-seasonality"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "World Bank, Commodity Price Data (The Pink Sheet), monthly averages; data to 31 December 2025"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def load():
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    prices = economics.get_commodity_prices(
        commodity=["Maize", "Wheat US HRW", "Soybeans", "Natural gas US", "Natural gas Europe", "Crude oil Brent", "Gold", "Copper"]
    ).astype(float)
    prices.index = prices.index.to_timestamp() if hasattr(prices.index, "to_timestamp") else pd.to_datetime(prices.index)
    return prices


def deviation(series):
    """Log price minus its centred 2x12 moving average."""
    log = np.log(series.dropna())
    trend = log.rolling(12, center=True).mean().rolling(2).mean().shift(-1)
    return (log - trend).dropna()


def profile(series, start, end, excluded_years=()):
    dev = deviation(series).loc[start:end]
    dev = dev[~dev.index.year.isin(excluded_years)]
    return np.exp(dev.groupby(dev.index.month).mean()) - 1


def anova(series, start, end):
    change = np.log(series.loc[start:end].dropna()).diff().dropna()
    groups = [g.to_numpy() for _, g in change.groupby(change.index.month)]
    return stats.f_oneway(*groups), change.std()


def rounded(values, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in values]


def swing(p):
    return float(p.max() - p.min())


def window_change(monthly, start_months, end_months, year, end_offset):
    """Average of end_months (in year + end_offset, December-January spanning the year end) over start_months."""
    def avg(months, base_year):
        values = []
        for m in months:
            y = base_year + (1 if (months == [12, 1] and m == 1) else 0)
            key = pd.Timestamp(year=y, month=m, day=1)
            if key not in monthly.index or pd.isna(monthly[key]):
                return np.nan
            values.append(monthly[key])
        return float(np.mean(values))

    low = avg(start_months, year)
    high = avg(end_months, year + end_offset)
    return high / low - 1 if low and not np.isnan(low) and not np.isnan(high) else np.nan


def held(series, start_months, end_months, first, last, end_offset):
    changes = pd.Series({y: window_change(series, start_months, end_months, y, end_offset) for y in range(first, last + 1)}).dropna()
    return int((changes > 0).sum()), len(changes), float(changes.mean())


def funds():
    toolkit = Toolkit(["CORN", "UNG"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="2007-04-01", end_date="2025-12-31", benchmark_ticker=None)
    daily = toolkit.get_historical_data(period="daily")["Adj Close"]
    daily.index = daily.index.to_timestamp() if hasattr(daily.index, "to_timestamp") else pd.to_datetime(daily.index)
    monthly = daily.groupby(daily.index.to_period("M")).mean()
    monthly.index = monthly.index.to_timestamp()
    return monthly


def main():
    prices = load()
    charts = {}
    facts = {}

    # 1. The harvest: maize, wheat and soybeans, 1960 to 2025
    grains = {"Maize": "Maize", "Wheat": "Wheat US HRW", "Soybeans": "Soybeans"}
    series = []
    for name, column in grains.items():
        p = profile(prices[column], "1960", "2025")
        series.append({"name": name, "data": rounded(p.values)})
        test, sd = anova(prices[column], "1960", "2025")
        facts[name] = {"swing": swing(p), "high": MONTHS[p.idxmax() - 1], "low": MONTHS[p.idxmin() - 1], "p": test.pvalue, "F": test.statistic, "sd": sd}
    facts["Maize held"] = held(prices["Maize"], [9, 10], [5, 6], 1960, 2024, 1)
    facts["Wheat held"] = held(prices["Wheat US HRW"], [6, 7], [12, 1], 1960, 2024, 0)
    facts["Soybeans held"] = held(prices["Soybeans"], [9, 10], [5, 6], 1960, 2024, 1)
    charts["cms-grains"] = {
        "type": "line",
        "title": "Seasonal pattern of US grain prices",
        "subtitle": "Average price in each calendar month above or below its 12-month trend, 1960 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": MONTHS,
        "series": series,
        "markers": [{"x": "Jul", "label": "Wheat harvest"}, {"x": "Oct", "label": "Maize and soybean harvest"}],
        "note": [
            "Each month's price is compared with a centred 12-month moving average of the price, so that a rising or falling trend does not show up as a season; the differences are averaged per calendar month. Maize is US no. 2 yellow and wheat US no. 2 hard red winter, both at the Gulf ports; the soybean series has changed its basis over the years and has been a US Gulf price since 2025.",
            "From one month to the next the three prices moved by about 6% in a typical month. Tested on the monthly changes, the differences between calendar months are too large to be chance for all three (analysis of variance, p-values of {:.4f} for maize, {:.3f} for wheat and {:.3f} for soybeans).".format(facts["Maize"]["p"], facts["Wheat"]["p"], facts["Soybeans"]["p"]),
        ],
    }

    # 2. The heating season: natural gas in the United States and Europe
    us = profile(prices["Natural gas US"], "1991", "2025")
    us_test, us_sd = anova(prices["Natural gas US"], "1991", "2025")
    eu_border = profile(prices["Natural gas Europe"], "1991-01", "2015-03")
    eu_hub = profile(prices["Natural gas Europe"], "2015-04", "2025-12")
    eu_hub_ex = profile(prices["Natural gas Europe"], "2015-04", "2025-12", excluded_years=(2021, 2022))
    hub_test, hub_sd = anova(prices["Natural gas Europe"], "2015-04", "2025-12")
    border_test, _ = anova(prices["Natural gas Europe"], "1991-01", "2015-03")
    facts["Gas US"] = {"swing": swing(us), "high": MONTHS[us.idxmax() - 1], "low": MONTHS[us.idxmin() - 1], "p": us_test.pvalue, "sd": us_sd, "held": held(prices["Natural gas US"], [3, 4], [12, 1], 1991, 2024, 0)}
    facts["Gas Europe border"] = {"swing": swing(eu_border), "p": border_test.pvalue}
    facts["Gas Europe hub"] = {"swing": swing(eu_hub), "high": MONTHS[eu_hub.idxmax() - 1], "low": MONTHS[eu_hub.idxmin() - 1], "p": hub_test.pvalue, "sd": hub_sd, "ex 2021-22": swing(eu_hub_ex)}
    facts["Gas Europe hub held"] = held(prices["Natural gas Europe"].loc["2015-04":], [4, 5], [12, 1], 2015, 2024, 0)
    charts["cms-gas"] = {
        "type": "tabs",
        "title": "Seasonal pattern of natural gas prices",
        "subtitle": "Average price in each calendar month above or below its 12-month trend",
        "source": SOURCE,
        "note": [
            "Europe is the World Bank's European gas price: an average import border price, mostly under long-term contracts linked to the price of oil, until March 2015 (with a spot price component from April 2010), and the Dutch TTF hub price from April 2015. The United States is the spot price at Henry Hub, Louisiana; before the late 1980s it was a regulated wellhead price that hardly moved within a year, so the series starts in 1991.",
            "Without 2021 and 2022, when the war in Ukraine and the cut in Russian supply drove European prices to records, the gap between the dearest and the cheapest month of the hub price is about {:.0%} instead of {:.0%}.".format(facts["Gas Europe hub"]["ex 2021-22"], facts["Gas Europe hub"]["swing"]),
            "Henry Hub moved by about {:.0%} in a typical month, against a gap of about {:.0%} between its dearest and cheapest month; tested on the monthly changes, the differences between calendar months could be chance (analysis of variance, p = {:.2f}). For the TTF price p = {:.3f}.".format(us_sd, facts["Gas US"]["swing"], us_test.pvalue, hub_test.pvalue),
        ],
        "tabs": [
            {
                "label": "Europe",
                "type": "line",
                "format": "percent",
                "x": MONTHS,
                "series": [
                    {"name": "Contract price, 1991-2015", "data": rounded(eu_border.values)},
                    {"name": "Hub price, 2015-2025", "data": rounded(eu_hub.values)},
                ],
            },
            {
                "label": "United States",
                "type": "line",
                "format": "percent",
                "x": MONTHS,
                "series": [{"name": "Henry Hub, 1991-2025", "data": rounded(us.values)}],
            },
        ],
    }

    # 3. No calendar: oil, gold and copper
    controls = {"Brent oil": ("Crude oil Brent", "1980"), "Gold": ("Gold", "1974"), "Copper": ("Copper", "1964")}
    series = []
    for name, (column, start) in controls.items():
        p = profile(prices[column], start, "2025")
        series.append({"name": name, "data": rounded(p.values)})
        test, sd = anova(prices[column], start, "2025")
        facts[name] = {"swing": swing(p), "p": test.pvalue, "sd": sd}
    charts["cms-controls"] = {
        "type": "line",
        "title": "Seasonal pattern of oil, gold and copper prices",
        "subtitle": "Average price in each calendar month above or below its 12-month trend; Brent from 1980, gold from 1974, copper from 1964, to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": MONTHS,
        "series": series,
        "note": [
            "Each series starts where its price moved from month to month: Brent after the posted prices of the 1970s, gold after the end of the fixed official price and the lifting of the US ban on owning it, copper after two years of fixed producer prices in the early 1960s.",
            "Tested on the monthly changes, the differences between calendar months could be chance for oil and gold (analysis of variance, p = {:.2f} and {:.2f}); for copper p = {:.3f}, from a spring rise before 1993 that faded after it.".format(facts["Brent oil"]["p"], facts["Gold"]["p"], facts["Copper"]["p"]),
        ],
    }

    # 4. Both halves: 1960 to 1992 and 1993 to 2025
    tabs = []
    for name, column in grains.items():
        first = profile(prices[column], "1960", "1992")
        second = profile(prices[column], "1993", "2025")
        facts[f"{name} halves"] = (swing(first), swing(second), anova(prices[column], "1960", "1992")[0].pvalue, anova(prices[column], "1993", "2025")[0].pvalue)
        tabs.append(
            {
                "label": name,
                "type": "line",
                "format": "percent",
                "x": MONTHS,
                "series": [{"name": "1960-1992", "data": rounded(first.values)}, {"name": "1993-2025", "data": rounded(second.values)}],
            }
        )
    charts["cms-halves"] = {
        "type": "tabs",
        "title": "Seasonal pattern of US grain prices in two periods",
        "subtitle": "Average price in each calendar month above or below its 12-month trend, 1960 to 1992 and 1993 to 2025",
        "source": SOURCE,
        "note": [
            "Tested on the monthly changes, the differences between calendar months are too large to be chance in both periods for maize (p = {:.3f} and {:.3f}) and in the first period for wheat and soybeans (p = {:.3f} and {:.3f}); in the second period they could be chance for wheat (p = {:.2f}) and soybeans (p = {:.2f}).".format(
                facts["Maize halves"][2], facts["Maize halves"][3], facts["Wheat halves"][2], facts["Soybeans halves"][2], facts["Wheat halves"][3], facts["Soybeans halves"][3]
            ),
        ],
        "tabs": tabs,
    }

    # 5. Spot against a fund that holds futures
    monthly = funds()
    tabs = []
    for label, etf, column, start_months, end_months, first, offset, what in [
        ("Maize", "CORN", "Maize", [9, 10], [5, 6], 2010, 1, "harvest to May-June"),
        ("Natural gas", "UNG", "Natural gas US", [3, 4], [12, 1], 2007, 0, "spring to winter"),
    ]:
        fund = monthly[etf].dropna()
        rows = []
        for year in range(first, 2025):
            a = window_change(fund, start_months, end_months, year, offset)
            b = window_change(prices[column], start_months, end_months, year, offset)
            if not (np.isnan(a) or np.isnan(b)):
                rows.append((year, b, a))
        frame = pd.DataFrame(rows, columns=["Year", "Spot", "Fund"]).set_index("Year")
        facts[f"{label} fund"] = {"years": (int(frame.index.min()), int(frame.index.max()), len(frame)), "spot mean": float(frame["Spot"].mean()), "fund mean": float(frame["Fund"].mean()), "spot up": int((frame["Spot"] > 0).sum()), "fund up": int((frame["Fund"] > 0).sum()), "spot median": float(frame["Spot"].median()), "fund median": float(frame["Fund"].median())}
        tabs.append(
            {
                "label": label,
                "type": "bar",
                "format": "percent",
                "x": [str(y) for y in frame.index],
                "series": [
                    {"name": "Spot price" if label == "Maize" else "Henry Hub spot price", "data": rounded(frame["Spot"].values)},
                    {"name": f"Fund holding futures ({etf})", "data": rounded(frame["Fund"].values)},
                ],
            }
        )
    charts["cms-fund"] = {
        "type": "tabs",
        "title": "Seasonal price change of the spot price and of a fund holding futures",
        "subtitle": "Maize: September-October average to the next May-June, harvests of 2010 to 2024; natural gas: March-April average to the December-January average, 2008 to 2024",
        "source": "World Bank, Commodity Price Data (The Pink Sheet); fund prices via FinancialModelingPrep; data to 31 December 2025",
        "note": [
            "The funds are the Teucrium Corn Fund (CORN, from June 2010) and the United States Natural Gas Fund (UNG, from April 2007), both holding exchange-traded futures and rolling them before delivery; their prices are adjusted for distributions and averaged over the trading days of each month, like the World Bank's monthly averages.",
            "Over these years the maize spot price rose by {:.0%} on average from the harvest to the next May-June, the CORN fund by {:.0%}. US gas rose by {:.0%} on average from spring to winter, while the UNG fund lost {:.0%}. With {} and {} years these averages are rough; the medians were {:.0%} against {:.0%} for maize and {:.0%} against {:.0%} for gas.".format(
                facts["Maize fund"]["spot mean"], facts["Maize fund"]["fund mean"], facts["Natural gas fund"]["spot mean"], -facts["Natural gas fund"]["fund mean"], facts["Maize fund"]["years"][2], facts["Natural gas fund"]["years"][2],
                facts["Maize fund"]["spot median"], facts["Maize fund"]["fund median"], facts["Natural gas fund"]["spot median"], facts["Natural gas fund"]["fund median"],
            ),
        ],
        "tabs": tabs,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    for key, value in facts.items():
        print(key, value)


if __name__ == "__main__":
    main()

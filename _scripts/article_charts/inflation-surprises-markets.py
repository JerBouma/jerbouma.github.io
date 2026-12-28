"""The charts of /articles/inflation-surprises-markets.

Writes assets/data/article-charts/inflation-surprises-markets.json and nothing else. Everything comes through the
Finance Toolkit: the US consumer price index as first published, with the day of each release (FRED's real-time
archive, point_in_time=True) and the economists' consensus for core CPI (economic calendar) through Economics;
daily Treasury yields (US Treasury via FinancialModelingPrep) through FixedIncome; daily S&P 500 prices
(FinancialModelingPrep) through Toolkit.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/inflation-surprises-markets.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "inflation-surprises-markets"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

CPI_SOURCE = "US Bureau of Labor Statistics, CPI as first published, via FRED (ALFRED)"
CONSENSUS_SOURCE = "Economists' consensus for core CPI via FinancialModelingPrep's economic calendar"
MARKET_SOURCE = "S&P 500 daily prices via FinancialModelingPrep; US Treasury daily par yields"
END = "data to 31 December 2025"

# a record whose core estimate is the headline estimate (-0.1%), left out
BAD_RECORDS = ["2014-11-20"]
GROUPS = ["Cooler than expected", "As expected", "Hotter than expected"]


def values(series, digits=6):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def daily_index(frame):
    frame = frame.copy()
    frame.index = pd.to_datetime(frame.index.astype(str))
    return frame


def load():
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31", point_in_time=True, api_key=KEY)
    cpi = daily_index(economics.get_consumer_price_index(countries="United States"))["United States"]
    inflation = daily_index(economics.get_inflation_rate(countries="United States"))["United States"]

    calendar = Economics(api_key=KEY).get_economic_calendar(
        start_date="2013-01-01", end_date="2025-12-31", countries="United States",
        events="Core Inflation Rate MoM", impact=["High", "Medium", "Low"])
    calendar.index = pd.to_datetime(calendar.index.astype(str)).normalize()
    calendar = calendar[calendar["Event"].str.startswith("Core Inflation Rate MoM")]
    surprise = ((calendar["Actual"] - calendar["Estimate"]) * 100).round(2).dropna()
    surprise = surprise.drop(pd.to_datetime(BAD_RECORDS), errors="ignore")

    toolkit = Toolkit(["^GSPC"], api_key=KEY, start_date="1959-01-02", end_date="2025-12-31", benchmark_ticker=None)
    prices = daily_index(toolkit.get_historical_data(period="daily"))["Adj Close"].astype(float)
    shares = prices.pct_change().loc["1960":"2025"]

    rates = daily_index(FixedIncome(start_date="1990-01-01", end_date="2025-12-31", api_key=KEY).get_treasury_rates())
    two = (rates["2 Year"].diff() * 10000).round(1)
    ten = (rates["10 Year"].diff() * 10000).round(1)

    days = pd.DataFrame({"shares": shares, "two": two.reindex(shares.index), "ten": ten.reindex(shares.index)})
    days["cpi"] = days.index.isin(cpi.index)

    releases = surprise.to_frame("surprise").join(days[["shares", "two", "ten"]], how="inner")
    # the inflation rate last published before the release day, known to everyone that morning
    releases["inflation"] = [inflation[inflation.index < day].iloc[-1] for day in releases.index]
    releases["high"] = releases["inflation"] > 0.03
    releases["group"] = np.select([releases["surprise"] < 0, releases["surprise"] > 0], [GROUPS[0], GROUPS[2]], GROUPS[1])
    return days, releases


def period_label(year):
    return "2020 to 2025" if year >= 2020 else f"{year // 10 * 10}s"


def chart_days(days):
    days = days.copy()
    days["period"] = [period_label(y) for y in days.index.year]
    order = ["1960s", "1970s", "1980s", "1990s", "2000s", "2010s", "2020 to 2025"]

    def tab(column, label, title, subtitle, fmt, digits):
        size = days.groupby(["period", "cpi"])[column].apply(lambda x: x.abs().mean()).unstack().reindex(order)
        return {
            "label": label, "type": "bar", "title": title, "subtitle": subtitle, "x": order,
            "series": [{"name": "CPI release days", "data": values(size[True], digits)},
                       {"name": "Other days", "data": values(size[False], digits)}],
            "format": fmt,
        }, size

    stocks, stock_size = tab("shares", "S&P 500", "Average daily move of the S&P 500 on CPI days and other days",
                             "Average size of the daily price change, up or down, 1960 to 2025", "percent", 5)
    yields, yield_size = tab("two", "2-year Treasury yield", "Average daily move of the 2-year Treasury yield on CPI days and other days",
                             "Average size of the daily change in basis points, up or down, 1990 to 2025", "number", 2)
    # daily Treasury yields start in 1990
    yields["x"] = order[3:]
    for series in yields["series"]:
        series["data"] = series["data"][3:]
    print("CPI days vs other days, S&P 500 (ratio):", (stock_size[True] / stock_size[False]).round(2).to_dict())
    print("CPI days vs other days, 2-year (ratio):", (yield_size[True] / yield_size[False]).round(2).to_dict())
    return {
        "type": "tabs",
        "title": "Average daily market move on CPI days and other days",
        "source": f"{CPI_SOURCE}; {MARKET_SOURCE}; {END}",
        "note": [
            "A CPI day is a trading day on which the Bureau of Labor Statistics published the consumer price index, at 8:30 in the morning New York time, before the stock market opens. The release dates are those of FRED's real-time archive: 784 releases on trading days from 1960 to 2025.",
            "The move is the absolute change from the previous close: the S&P 500 price index without dividends, and the 2-year Treasury par yield in basis points. Daily Treasury yields start in 1990.",
        ],
        "tabs": [yields, stocks],
    }


def group_table(releases, column, scale):
    table = releases.groupby(["high", "group"])[column].mean().unstack(0).reindex(GROUPS) * scale
    counts = releases.groupby(["high", "group"]).size().unstack(0).reindex(GROUPS)
    return table, counts


def chart_groups(releases, column, scale, fmt, digits, label, title, subtitle):
    table, counts = group_table(releases, column, scale)
    print(label, "average by group (low, high):", table.round(2).to_dict(), "counts", counts.to_dict())
    return {
        "label": label, "type": "bar", "title": title, "subtitle": subtitle, "x": ["Cooler", "As expected", "Hotter"],
        "series": [{"name": "Inflation 3% or lower", "data": values(table[False], digits)},
                   {"name": "Inflation above 3%", "data": values(table[True], digits)}],
        "format": fmt,
        # bars around zero: the direction of the move is the finding
        "cards": False,
    }


def chart_yields(releases):
    two = chart_groups(releases, "two", 1, "number", 1, "2-year yield", "Change in the 2-year Treasury yield on CPI days",
                       "Average change on the day, basis points, by core CPI against the consensus, April 2013 to October 2025")
    ten = chart_groups(releases, "ten", 1, "number", 1, "10-year yield", "Change in the 10-year Treasury yield on CPI days",
                       "Average change on the day, basis points, by core CPI against the consensus, April 2013 to October 2025")
    high = releases[releases["high"]]
    return {
        "type": "tabs",
        "title": "Change in Treasury yields on CPI days",
        "source": f"{CONSENSUS_SOURCE}; {CPI_SOURCE}; US Treasury daily par yields; {END}",
        "note": [
            "A release is hotter (cooler) than expected when the monthly change in core CPI, which leaves out food and energy, came in above (below) the economists' consensus. Both are rounded to a tenth of a point, so about a third of the releases were as expected.",
            f"The split uses the yearly inflation rate last published before the release, so it was known that morning. It was above 3% for the {len(high)} releases from June 2021 to July 2024 and at or below 3% for the {len(releases) - len(high)} others.",
            "The gap between hotter and cooler releases is too large to be chance with inflation above 3% (t-value 6.3 for the 2-year, 4.5 for the 10-year). With inflation at or below 3% it is borderline for the 2-year (t-value 2.0) and clearer for the 10-year (2.6). The December 2025 release has no monthly change: the October 2025 prices were not collected during the government shutdown.",
        ],
        "tabs": [two, ten],
    }


def chart_stocks(releases):
    tab = chart_groups(releases, "shares", 1, "percent", 5, "S&P 500", "Change in the S&P 500 on CPI days",
                       "Average price change on the day, by core CPI against the consensus, April 2013 to October 2025")
    tab.pop("label")
    tab["source"] = f"{CONSENSUS_SOURCE}; {CPI_SOURCE}; S&P 500 daily prices via FinancialModelingPrep; {END}"
    tab["note"] = [
        "The S&P 500 change is the price change from the previous close to the close of the release day, without dividends.",
        "With inflation at or below 3%, the gap between hotter and cooler releases could simply be chance (t-value 1.3). With inflation above 3% it is borderline (t-value -2.1) and rests on a few days of 2022: without that year the gap is 0.4 percentage points.",
    ]
    return tab


def chart_releases(releases):
    high = releases[releases["high"]]
    x = [d.strftime("%Y-%m") for d in high.index]
    series = []
    for name in [GROUPS[2], GROUPS[1], GROUPS[0]]:
        series.append({"name": {GROUPS[2]: "Hotter", GROUPS[1]: "As expected", GROUPS[0]: "Cooler"}[name], "data": values(high["shares"].where(high["group"] == name), 5)})
    series[0]["color"] = "#ef4444"
    series[1]["color"] = "#94a3b8"
    series[2]["color"] = "#38bdf8"
    return {
        "type": "bar",
        "stack": True,
        "title": "Change in the S&P 500 on each CPI day",
        "subtitle": "Price change on the release day, June 2021 to July 2024, the releases with inflation above 3%",
        "x": x,
        "series": series,
        "format": "percent",
        "markers": [{"x": "2022-09", "label": "September 2022"}],
        "source": f"{CONSENSUS_SOURCE}; S&P 500 daily prices via FinancialModelingPrep; {END}",
        "note": [
            "Colours follow core CPI against the consensus. On 13 September 2022 core prices rose 0.6% in August against 0.3% expected; on 10 November 2022 they rose 0.3% in October against 0.5% expected.",
        ],
    }


def checks(releases):
    high = releases[releases["high"]]

    def gap(frame, column, scale):
        hot = frame.loc[frame["group"] == GROUPS[2], column].mean() * scale
        cool = frame.loc[frame["group"] == GROUPS[0], column].mean() * scale
        return round(hot, 2), round(cool, 2), round(hot - cool, 2)

    print("high, S&P hot/cool/gap:", gap(high, "shares", 100))
    print("high without 2022:", gap(high.drop(high.loc["2022"].index), "shares", 100))
    print("high without 13 Sep and 10 Nov 2022:", gap(high.drop(pd.to_datetime(["2022-09-13", "2022-11-10"])), "shares", 100))
    print("high 2-year without 2022:", gap(high.drop(high.loc["2022"].index), "two", 1))
    print("low, S&P:", gap(releases[~releases["high"]], "shares", 100), "2-year:", gap(releases[~releases["high"]], "two", 1))
    print("high 2-year:", gap(high, "two", 1), "10-year:", gap(high, "ten", 1))
    print("releases:", len(releases), releases.index.min().date(), releases.index.max().date(), "high:", len(high))


def main():
    days, releases = load()
    charts = {
        "cpx-days": chart_days(days),
        "cpx-yields": chart_yields(releases),
        "cpx-stocks": chart_stocks(releases),
        "cpx-releases": chart_releases(releases),
    }
    checks(releases)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

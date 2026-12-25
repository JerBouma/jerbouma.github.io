"""The charts of /articles/mortgage-rate-spread.

Writes assets/data/article-charts/mortgage-rate-spread.json and nothing else. Everything comes through the
Finance Toolkit's Economics module: Freddie Mac's weekly 30-year fixed mortgage rate (Primary Mortgage Market
Survey, from April 1971), the OECD's monthly US long-term interest rate (the 10-year Treasury yield, monthly
average), the ICE BofA MOVE index of Treasury option volatility (from 2002, needs a FinancialModelingPrep key), and
through FixedIncome the Federal Reserve Board's fitted Treasury curve for the daily 5-year yield.

The spread is the monthly average of the weekly mortgage rate minus the monthly average 10-year yield. The swing
of the 10-year yield in a year is the standard deviation of its twelve monthly changes, in basis points.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/mortgage-rate-spread.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Economics, FixedIncome

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "mortgage-rate-spread"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Freddie Mac, Primary Mortgage Market Survey (30-year fixed rate), via FRED; OECD, Main Economic Indicators (US long-term interest rate); data to 31 December 2025"


def values(series, digits=6):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def monthly_spread(economics):
    weekly = economics.get_mortgage_rate_30_year()["United States"]
    mortgage = weekly.groupby(weekly.index.asfreq("M")).mean()
    treasury = economics.get_long_term_interest_rate(countries="United States", period="monthly")["United States"]
    treasury.index = pd.PeriodIndex(treasury.index.astype(str), freq="M")
    frame = pd.DataFrame({"Mortgage": mortgage, "Treasury": treasury}).dropna()
    frame["Spread"] = frame["Mortgage"] - frame["Treasury"]
    return frame


def charts():
    out, numbers = {}, {}
    economics = Economics(start_date="1971-01-01", end_date="2025-12-31")
    frame = monthly_spread(economics)
    spread = frame["Spread"]
    average = spread.mean()
    x = [str(p) for p in frame.index]
    numbers["average"] = average
    numbers["median"] = spread.median()
    numbers["december_2025"] = frame.iloc[-1].to_dict()
    yearly = spread.groupby(spread.index.year).mean()
    numbers["widest_years"] = yearly.nlargest(4).round(4).to_dict()
    numbers["narrowest_months"] = {str(k): round(v, 4) for k, v in spread.nsmallest(3).items()}

    # 1. the two rates and the gap between them
    markers = [
        {"x": "1979-10", "label": "Volcker"},
        {"x": "2022-03", "label": "Fed raises rates"},
    ]
    out["msp-rates"] = {
        "type": "tabs",
        "title": "US 30-year mortgage rate and the 10-year Treasury yield",
        "tabs": [
            {
                "label": "Both rates",
                "type": "line",
                "title": "US 30-year mortgage rate and the 10-year Treasury yield",
                "subtitle": "Monthly averages, April 1971 to December 2025, % a year",
                "x": x,
                "series": [
                    {"name": "30-year mortgage", "data": values(frame["Mortgage"])},
                    {"name": "10-year Treasury", "data": values(frame["Treasury"])},
                ],
                "format": "percent",
                "markers": markers,
                "source": SOURCE,
            },
            {
                "label": "The gap",
                "type": "line",
                "title": "Mortgage rate minus the 10-year Treasury yield",
                "subtitle": "Monthly averages, April 1971 to December 2025, percentage points",
                "x": x,
                "series": [
                    {"name": "Spread", "data": values(spread), "area": True},
                    {"name": "Average 1971 to 2025", "data": [round(float(average), 6)] * len(x)},
                ],
                "format": "percent",
                "markers": markers,
                "source": SOURCE,
            },
        ],
        "note": [
            "The mortgage rate is Freddie Mac's weekly average for a 30-year fixed-rate loan to a borrower with good credit and a 20% down payment, averaged by month. It leaves out the points and fees paid at the start.",
            "The 10-year yield is the monthly average of the constant-maturity yield, as published by the OECD. The spread averaged %.2f percentage points from April 1971 to December 2025." % (average * 100),
        ],
        "source": SOURCE,
    }

    # 2. the gap against how much the 10-year yield moved, by calendar year
    full = frame.loc["1972-01":]
    swing = frame["Treasury"].diff().loc["1972-01":].groupby(full.index.year).std() * 10000
    gap = full["Spread"].groupby(full.index.year).mean()
    numbers["yearly_correlation"] = gap.corr(swing)
    labelled = {1975, 1980, 1981, 1982, 1986, 1994, 2008, 2014, 2020, 2022, 2023, 2024, 2025}
    points = []
    for year in gap.index:
        point = {"name": str(year), "x": round(float(swing[year]), 2), "y": round(float(gap[year]), 6)}
        if year not in labelled:
            point["label"] = False
        points.append(point)
    out["msp-vol"] = {
        "type": "scatter",
        "title": "Mortgage spread and the swings of the 10-year yield",
        "subtitle": "One point per year, 1972 to 2025: the yearly average spread against the typical monthly move of the 10-year yield",
        "xname": "Typical monthly move of the 10-year yield (basis points)",
        "yname": "Average spread",
        "xformat": "number",
        "yformat": "percent",
        "highlight": [i for i, p in enumerate(points) if int(p["name"]) >= 2022],
        "points": points,
        "note": [
            "The typical monthly move is the standard deviation of the twelve monthly changes of the average 10-year yield in each year. The years from 2022 to 2025 are in orange.",
            "Over the 54 years the correlation between the two is %.2f." % numbers["yearly_correlation"],
        ],
        "source": SOURCE,
    }

    # the same by month: the gap in the calmest and the most volatile fifth of months
    rolling = frame["Treasury"].diff().rolling(12).std()
    months = pd.DataFrame({"Spread": spread, "Swing": rolling}).dropna()
    fifths = pd.qcut(months["Swing"], 5, labels=False)
    numbers["by_fifth"] = months.groupby(fifths)["Spread"].mean().round(4).tolist()
    for first, last in (("1972", "1997"), ("1998", "2025")):
        part = months.loc[first:last]
        numbers[f"by_fifth_{first}_{last}"] = part.groupby(pd.qcut(part["Swing"], 5, labels=False))["Spread"].mean().round(4).tolist()

    # the MOVE index from 2002, a second measure of the swings
    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
    if key:
        options = Economics(start_date="2002-01-01", end_date="2025-12-31", api_key=key)
        move = options.get_implied_volatility(markets="US Treasury Rates", period="monthly").iloc[:, 0]
        move.index = pd.PeriodIndex(move.index.astype(str), freq="M")
        joined = pd.DataFrame({"Spread": spread, "MOVE": move}).dropna()
        numbers["by_fifth_move"] = joined.groupby(pd.qcut(joined["MOVE"], 5, labels=False))["Spread"].mean().round(4).tolist()
        numbers["move_start"] = str(joined.index[0])

    # 3. wide gaps: how much narrower a year later, and the run from 2022
    threshold = spread.quantile(0.8)
    later = spread.shift(-12) - spread
    wide = spread > threshold
    numbers["wide_threshold"] = threshold
    numbers["wide_change_next_year"] = later[wide].mean()
    numbers["wide_share_narrower"] = (later[wide].dropna() < 0).mean()
    numbers["wide_count"] = int(later[wide].dropna().size)
    above = (spread > 0.02).astype(int)
    runs = (above.diff() != 0).cumsum()
    numbers["longest_runs_above_2"] = sorted(
        ((str(g.index[0]), str(g.index[-1]), len(g)) for _, g in spread.groupby(runs) if above.loc[g.index[0]] == 1),
        key=lambda r: -r[2],
    )[:3]
    numbers["swing_2025"] = swing[2025]
    numbers["swing_median"] = swing.median()
    numbers["yearly_correlation_without_1980_1982"] = gap.drop([1980, 1981, 1982]).corr(swing.drop([1980, 1981, 1982]))
    numbers["extreme_months"] = {
        month: (round(frame.loc[month, "Spread"], 4), round(frame["Treasury"].diff().loc[month], 4))
        for month in ("1980-04", "1981-11", "1984-05", "1975-08")
    }

    # the rise from the low of 2020 to the peak of 2023: Treasury part and spread part
    low, high = frame.loc["2020":"2021", "Mortgage"].idxmin(), frame.loc["2022":"2023", "Mortgage"].idxmax()
    numbers["rise"] = {
        "from": str(low),
        "to": str(high),
        "mortgage": frame.loc[high, "Mortgage"] - frame.loc[low, "Mortgage"],
        "treasury": frame.loc[high, "Treasury"] - frame.loc[low, "Treasury"],
        "spread": frame.loc[high, "Spread"] - frame.loc[low, "Spread"],
    }

    # 3. sensitivity: the spread over the 5-year yield, closer to how long a mortgage lasts
    fixedincome = FixedIncome(start_date="1971-01-01", end_date="2025-12-31")
    curve = fixedincome.get_federal_reserve_yield_curve(maturity_years=[5], period="daily")
    five_year = curve["5Y"].groupby(curve.index.asfreq("M")).mean()
    five = (frame["Mortgage"] - five_year).reindex(frame.index)
    above_five = (five > 0.02).astype(int)
    runs_five = (above_five.diff() != 0).cumsum()
    numbers["longest_runs_above_2_five"] = sorted(
        ((str(g.index[0]), str(g.index[-1]), len(g)) for _, g in five.groupby(runs_five) if above_five.loc[g.index[0]] == 1),
        key=lambda r: -r[2],
    )[:2]
    numbers["five_average"] = five.mean()
    numbers["five_2022_2025_above_average"] = five.loc["2022-01":].mean() - five.mean()
    numbers["ten_2022_2025_above_average"] = spread.loc["2022-01":].mean() - average
    numbers["five_2023"] = five.loc["2023"].mean()
    yearly_ten = spread.loc["1972-01":].groupby(spread.loc["1972-01":].index.year).mean()
    yearly_five = five.loc["1972-01":].groupby(five.loc["1972-01":].index.year).mean()
    out["msp-bench"] = {
        "type": "line",
        "title": "Mortgage rate over the 10-year and the 5-year Treasury yield",
        "subtitle": "Yearly averages of monthly figures, 1972 to 2025, percentage points",
        "x": [str(y) for y in yearly_ten.index],
        "series": [
            {"name": "Over the 10-year", "data": values(yearly_ten)},
            {"name": "Over the 5-year", "data": values(yearly_five)},
        ],
        "format": "percent",
        "note": [
            "The 5-year yield is the zero-coupon yield of the Federal Reserve Board's fitted Treasury curve (Gürkaynak, Sack and Wright), averaged per month from daily values. The 10-year yield is the OECD's monthly average of the constant-maturity yield.",
            "Freddie Mac moved its survey from a poll of lenders to the rates in loan applications on 17 November 2022. The spread over the 10-year was already 2.9 percentage points in October 2022, before the change.",
        ],
        "source": "Freddie Mac, Primary Mortgage Market Survey, via FRED; OECD, Main Economic Indicators; Federal Reserve Board, Treasury yield curve (Gürkaynak, Sack and Wright); data to 31 December 2025",
    }
    return out, numbers


def main():
    out, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":")) + "\n")
    for name, value in numbers.items():
        print(name, value)


if __name__ == "__main__":
    main()

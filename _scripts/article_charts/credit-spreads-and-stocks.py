"""The charts of /articles/credit-spreads-and-stocks.

Writes assets/data/article-charts/credit-spreads-and-stocks.json and nothing else. Everything comes through the
Finance Toolkit: the GZ credit spread of Gilchrist and Zakrajšek (Federal Reserve Board, monthly from 1973), Moody's
daily Baa yield and its spread over the 10-year Treasury (via FRED, from 1986) and German corporate bond spreads
(Deutsche Bundesbank) through FixedIncome; daily S&P 500 prices (FinancialModelingPrep) and DAX prices (Yahoo
Finance) through Toolkit.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/credit-spreads-and-stocks.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "credit-spreads-and-stocks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GZ_SOURCE = "Federal Reserve Board, GZ credit spread (Gilchrist and Zakrajšek); S&P 500 daily prices via FinancialModelingPrep; data to 31 December 2025"
BAA_SOURCE = "Moody's daily Baa corporate bond yield and 10-year Treasury yield via FRED; S&P 500 daily prices via FinancialModelingPrep; data to 31 December 2025"
DE_SOURCE = "Deutsche Bundesbank, yields of German corporate bonds and Bunds; DAX daily prices via Yahoo Finance; data to 31 December 2025"

LAGS = [-2, -1, 0, 1, 2]
LAG_LABELS = {
    "month": ["Shares two months earlier", "Shares one month earlier", "Shares the same month", "Shares one month later", "Shares two months later"],
    "week": ["Shares two weeks earlier", "Shares one week earlier", "Shares the same week", "Shares one week later", "Shares two weeks later"],
}


def values(series, digits=6):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def month_index(series):
    series = series.copy()
    series.index = pd.PeriodIndex(series.index.astype(str), freq="M").astype(str)
    return series


def load():
    fixedincome = FixedIncome(start_date="1950-01-01", end_date="2025-12-31")
    gz = month_index(fixedincome.get_excess_bond_premium()["GZ Credit Spread"])

    daily = fixedincome.get_moodys_corporate_bond_yields(period="daily")
    daily_spread = fixedincome.get_moodys_corporate_bond_yields(period="daily", spread=True)
    daily.index = pd.to_datetime(daily.index.astype(str))
    daily_spread.index = pd.to_datetime(daily_spread.index.astype(str))
    moodys = pd.DataFrame({"Baa yield": daily["Baa"], "Baa spread": daily_spread["Baa"]})
    moodys["Treasury"] = moodys["Baa yield"] - moodys["Baa spread"]

    germany = fixedincome.get_corporate_bond_yields(countries="Germany", spread=True)[("Germany", "All ratings")]
    germany = month_index(germany)

    shares = Toolkit(
        ["^GSPC"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1972-12-29", end_date="2025-12-31", benchmark_ticker=None
    )
    sp = shares.get_historical_data(period="daily")["Adj Close"]
    sp = (sp["^GSPC"] if isinstance(sp, pd.DataFrame) else sp).astype(float).dropna()
    sp.index = pd.to_datetime(sp.index.astype(str))

    dax_toolkit = Toolkit(["^GDAXI"], start_date="1987-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    dax = dax_toolkit.get_historical_data(period="daily")["Adj Close"]
    dax = (dax["^GDAXI"] if isinstance(dax, pd.DataFrame) else dax).astype(float).dropna()
    dax.index = pd.to_datetime(dax.index.astype(str))
    return gz, moodys, germany, sp, dax


def monthly_last(series):
    out = series.resample("ME").last()
    out.index = out.index.strftime("%Y-%m")
    return out


def monthly_mean(series):
    out = series.resample("ME").mean()
    out.index = out.index.strftime("%Y-%m")
    return out


def cross(spread_change, share_return):
    """Correlation of the spread change with the share return k periods later (negative k: earlier)."""
    frame = pd.DataFrame({"ds": spread_change, "r": share_return}).dropna()
    return [frame["ds"].corr(frame["r"].shift(-k)) for k in LAGS]


def charts():
    out, numbers = {}, {}
    gz, moodys, germany, sp, dax = load()

    sp_month = monthly_last(sp)
    sp_return = sp_month.pct_change()
    gz_change = gz.diff()
    us = pd.DataFrame({"ds": gz_change, "r": sp_return}).loc["1973-02":"2025-12"].dropna()

    # 1. spread level against share volatility, per year
    log_returns = np.log(sp).diff().loc["1973-01-01":"2025-12-31"]
    volatility = log_returns.groupby(log_returns.index.year).std() * np.sqrt(252)
    spread_year = gz.groupby(gz.index.str[:4]).mean()
    spread_year.index = spread_year.index.astype(int)
    yearly = pd.DataFrame({"vol": volatility, "spread": spread_year}).loc[1973:2025].dropna()
    numbers["yearly_corr"] = yearly["vol"].corr(yearly["spread"])
    numbers["yearly_corr_ex2008"] = yearly.drop([2008, 2009])["vol"].corr(yearly.drop([2008, 2009])["spread"])
    numbers["monthly_corr_level_vol"] = pd.DataFrame(
        {"s": gz, "v": log_returns.groupby(log_returns.index.strftime("%Y-%m")).std() * np.sqrt(252)}
    ).dropna().corr().iloc[0, 1]
    shown = {1974, 1987, 1990, 2002, 2008, 2009, 2011, 2017, 2020, 2022}
    points = []
    for year, row in yearly.iterrows():
        point = {"name": str(year), "x": round(float(row["vol"]), 4), "y": round(float(row["spread"]), 5)}
        if year not in shown:
            point["label"] = False
        points.append(point)
    out["cst-vol"] = {
        "type": "scatter",
        "title": "Credit spread of US companies against the volatility of the S&P 500",
        "subtitle": "One point per year, 1973 to 2025: yearly average GZ credit spread (percentage points) against the volatility of daily S&P 500 returns (annualised)",
        "xname": "S&P 500 volatility",
        "yname": "Credit spread",
        "xformat": "percent",
        "yformat": "percent",
        "highlight": [i for i, pt in enumerate(points) if pt["name"] == "2008"],
        "points": points,
        "note": [
            f"Volatility is the standard deviation of daily price returns in the calendar year, times the square root of 252. Over the 53 years the correlation between the two is {numbers['yearly_corr']:.2f}; without 2008 and 2009 it is {numbers['yearly_corr_ex2008']:.2f}.",
            "The GZ credit spread is the average spread of the senior unsecured bonds of a large sample of US non-financial companies, each over a synthetic Treasury bond with the same cash flows.",
        ],
        "source": GZ_SOURCE,
    }

    # 2. rolling five-year correlation of monthly changes, United States and Germany
    us_roll = us["ds"].rolling(60).corr(us["r"]).loc["1977-12":]
    dax_month = monthly_mean(dax)
    de = pd.DataFrame({"ds": germany.diff(), "r": dax_month.pct_change()}).loc["1988-02":"2025-12"].dropna()
    de_roll = de["ds"].rolling(60).corr(de["r"]).loc["1993-01":]
    numbers["us_roll"] = us_roll.iloc[::60].round(2).to_dict()
    numbers["us_roll_1990s_max"] = us_roll.loc["1985-01":"1998-12"].max()
    numbers["us_roll_2003_2025_mean"] = us_roll.loc["2003-01":"2025-12"].mean()
    numbers["de_roll_last"] = de_roll.iloc[-1]
    numbers["de_roll_1997"] = de_roll.loc["1997-12"]
    numbers["oct_1987"] = (us.loc["1987-10", "r"], us.loc["1987-10", "ds"])
    for a, b in [("1973", "1996"), ("1997", "2025")]:
        x = us.loc[f"{a}-01":f"{b}-12"]
        falls = x[x["r"] < -0.05]
        numbers[f"falls_{a}"] = (len(falls), int((falls["ds"] > 0).sum()), falls["ds"].mean())
        numbers[f"corr_{a}"] = x["ds"].corr(x["r"])
    for a, b in [("1988", "1998"), ("1999", "2025")]:
        x = de.loc[f"{a}-01":f"{b}-12"]
        falls = x[x["r"] < -0.05]
        numbers[f"de_falls_{a}"] = (len(falls), int((falls["ds"] > 0).sum()))
    calm = us.loc["1997-01":"2025-12"].drop(["2020-03"] + [m for m in us.loc["1997-01":"2025-12"].index if "2008-09" <= m <= "2009-03"])
    numbers["corr_1997_ex_crises"] = calm["ds"].corr(calm["r"])
    out["cst-roll"] = {
        "type": "tabs",
        "title": "Correlation of credit spread changes with share returns",
        "note": [
            "Each point is the correlation of the monthly change in the credit spread with the monthly share return over the five years to that month. A value of -1 would mean the spread always widened in proportion when shares fell; zero means no link.",
            f"Without the months of September 2008 to March 2009 and March 2020, the correlation from 1997 to 2025 is {numbers['corr_1997_ex_crises']:.2f}, against {numbers['corr_1997']:.2f} with them.",
            "The German spread is the Bundesbank's yield of corporate bonds outstanding minus the yield of Bunds, a monthly average, so the DAX is taken as a monthly average too.",
        ],
        "source": GZ_SOURCE,
        "tabs": [
            {
                "label": "United States, 1977 to 2025",
                "type": "line",
                "title": "Correlation of GZ credit spread changes with S&P 500 returns",
                "subtitle": "Monthly changes, rolling five-year window, December 1977 to December 2025",
                "x": list(us_roll.index),
                "series": [{"name": "Five-year correlation", "data": values(us_roll, 4)}],
                "markers": [{"x": "1987-10", "label": "1987 crash"}],
                "format": "ratio",
                "source": GZ_SOURCE,
            },
            {
                "label": "Germany, 1993 to 2025",
                "type": "line",
                "title": "Correlation of German corporate bond spread changes with DAX returns",
                "subtitle": "Monthly changes, rolling five-year window, January 1993 to December 2025",
                "x": list(de_roll.index),
                "series": [{"name": "Five-year correlation", "data": values(de_roll, 4)}],
                "format": "ratio",
                "source": DE_SOURCE,
            },
        ],
    }

    # 3. corporate and Treasury yields in months of a share fall of more than 5%
    month_end = moodys.join(sp.rename("SP"), how="inner").resample("ME").last()
    month_end.index = month_end.index.strftime("%Y-%m")
    changes = pd.DataFrame(
        {
            "r": month_end["SP"].pct_change(),
            "Baa yield": month_end["Baa yield"].diff(),
            "Treasury": month_end["Treasury"].diff(),
            "Baa spread": month_end["Baa spread"].diff(),
        }
    ).loc["1986-02":"2025-12"].dropna()
    eras = {"1986 to 1998": ("1986", "1998"), "1999 to 2025": ("1999", "2025")}
    split = {}
    for label, (a, b) in eras.items():
        x = changes.loc[f"{a}-01":f"{b}-12"]
        falls = x[x["r"] < -0.05]
        split[label] = falls[["Baa yield", "Treasury", "Baa spread"]].mean() * 100
        numbers[f"split_{a}"] = (len(falls), (falls[["Baa yield", "Treasury", "Baa spread"]].mean() * 1e4).round(0).to_dict())
        numbers[f"stock_treasury_corr_{a}"] = x["r"].corr(x["Treasury"])
    out["cst-split"] = {
        "type": "bar",
        "title": "Change in US bond yields in months the S&P 500 fell more than 5%",
        "subtitle": "Average change over the month, percentage points, month-end values, 1986 to 1998 and 1999 to 2025",
        "x": list(eras),
        "series": [
            {"name": "Baa corporate yield", "data": [round(float(split[e]["Baa yield"]) / 100, 6) for e in eras]},
            {"name": "10-year Treasury yield", "data": [round(float(split[e]["Treasury"]) / 100, 6) for e in eras]},
            {"name": "Spread", "data": [round(float(split[e]["Baa spread"]) / 100, 6) for e in eras]},
        ],
        "format": "percent",
        "note": [
            f"Months with an S&P 500 price fall of more than 5%: {numbers['split_1986'][0]} from 1986 to 1998 and {numbers['split_1999'][0]} from 1999 to 2025. The spread is Moody's Baa yield minus the 10-year Treasury yield, both at the last trading day of the month.",
            "The split at the end of 1998 follows the turn in the five-year correlation of the GZ credit spread with shares.",
        ],
        "source": BAA_SOURCE,
    }

    # 4. who moved first: the spread change against share returns earlier and later
    weekly = moodys.join(sp.rename("SP"), how="inner").resample("W-WED").last()
    weekly = pd.DataFrame({"ds": weekly["Baa spread"].diff(), "r": weekly["SP"].pct_change()}).loc["1986-01-08":"2025-12-31"].dropna()
    lead_us = cross(us["ds"], us["r"])
    lead_week = cross(weekly["ds"], weekly["r"])
    lead_de = cross(de["ds"], de["r"])
    numbers["lead_us"] = [round(v, 2) for v in lead_us]
    numbers["lead_week"] = [round(v, 2) for v in lead_week]
    numbers["lead_de"] = [round(v, 2) for v in lead_de]
    # how many standard errors each correlation is from zero (about the correlation times the square root of n)
    for name, frame in [("us", us), ("week", weekly), ("de", de)]:
        n = len(frame)
        numbers[f"lead_{name}_t"] = [round(v * np.sqrt(n), 1) for v in cross(frame["ds"], frame["r"])]
    for a, b in [("1973", "1999"), ("2000", "2009"), ("2010", "2025")]:
        numbers[f"lead_us_{a}"] = [round(v, 2) for v in cross(us.loc[f"{a}-01":f"{b}-12", "ds"], us.loc[f"{a}-01":f"{b}-12", "r"])]
    out["cst-lead"] = {
        "type": "tabs",
        "title": "Correlation of credit spread changes with share returns before and after",
        "note": [
            "Each bar is the correlation of the change in the spread in a month (or week) with the share return in the period named: two periods earlier to two periods later. A bar on the left side means shares moved first.",
            f"The bars for shares one period earlier are statistically significant in all three tabs; the bars for shares one period later are close to zero, a difference that could simply be chance. From 2010 to 2025 the GZ bar for shares one month earlier is {numbers['lead_us_2010'][1]:.2f}.",
            "Moody's Baa yields and the Bundesbank's yields are built from quoted prices of many bonds, which can follow the market with some delay, so part of the lag may come from how the series are measured.",
        ],
        "source": GZ_SOURCE,
        "tabs": [
            {
                "label": "United States, monthly",
                "type": "bar",
                "title": "Correlation of GZ credit spread changes with S&P 500 returns",
                "subtitle": "Monthly, February 1973 to December 2025",
                "x": LAG_LABELS["month"],
                "series": [{"name": "Correlation", "data": values(lead_us, 4)}],
                "format": "ratio",
                "source": GZ_SOURCE,
            },
            {
                "label": "United States, weekly",
                "type": "bar",
                "title": "Correlation of Baa spread changes with S&P 500 returns",
                "subtitle": "Weekly, Wednesday to Wednesday, January 1986 to December 2025",
                "x": LAG_LABELS["week"],
                "series": [{"name": "Correlation", "data": values(lead_week, 4)}],
                "format": "ratio",
                "source": BAA_SOURCE,
            },
            {
                "label": "Germany, monthly",
                "type": "bar",
                "title": "Correlation of German corporate bond spread changes with DAX returns",
                "subtitle": "Monthly averages, February 1988 to December 2025",
                "x": LAG_LABELS["month"],
                "series": [{"name": "Correlation", "data": values(lead_de, 4)}],
                "format": "ratio",
                "source": DE_SOURCE,
            },
        ],
    }

    # 5. 2007: the spread widened while shares went on to a record
    window = pd.DataFrame({"gz": gz, "sp": sp_month}).loc["2006-01":"2008-12"]
    numbers["gz_2007"] = window["gz"].loc["2007-05":"2007-11"].round(4).to_dict()
    numbers["sp_record"] = (sp.loc["2007"].idxmax().date().isoformat(), sp.loc["2007"].max())
    markers = [{"x": "2007-07", "label": "Spread widens"}, {"x": "2007-10", "label": "S&P 500 record"}]
    out["cst-2007"] = {
        "type": "tabs",
        "title": "GZ credit spread and the S&P 500, 2006 to 2008",
        "note": [
            "The GZ credit spread is a month-end value; the S&P 500 is the price index at the last trading day of each month, without dividends. Its highest close of 2007 came on 9 October.",
        ],
        "source": GZ_SOURCE,
        "tabs": [
            {
                "label": "Credit spread",
                "type": "line",
                "title": "GZ credit spread of US corporate bonds",
                "subtitle": "Monthly, January 2006 to December 2008, percentage points",
                "x": list(window.index),
                "series": [{"name": "GZ credit spread", "data": values(window["gz"], 4)}],
                "markers": markers,
                "format": "percent",
                "source": GZ_SOURCE,
            },
            {
                "label": "S&P 500",
                "type": "line",
                "title": "S&P 500 price index",
                "subtitle": "Last trading day of each month, January 2006 to December 2008",
                "x": list(window.index),
                "series": [{"name": "S&P 500", "data": values(window["sp"], 2)}],
                "markers": markers,
                "format": "price",
                "source": GZ_SOURCE,
            },
        ],
    }
    return out, numbers


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": result}, ensure_ascii=False, indent=1) + "\n")
    for key, value in numbers.items():
        print(key, value)

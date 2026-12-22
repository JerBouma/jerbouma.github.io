"""The charts of /articles/stock-market-and-unemployment.

Writes assets/data/article-charts/stock-market-and-unemployment.json and nothing else. Everything comes through the
Finance Toolkit:

- daily closes of the S&P 500 (^GSPC) via Yahoo Finance (`Toolkit.get_historical_data`);
- the US unemployment rate (monthly, from January 1955, `Economics.get_unemployment_rate`);
- US nonfarm payrolls (monthly, from 1939, `Economics.get_nonfarm_payrolls`);
- the NBER recession months (`Economics.get_recession_indicator`);
- Robert Shiller's US stock market data for the S&P 500 with dividends after inflation
  (`Economics.get_shiller_stock_market_data`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stock-market-and-unemployment.py

The stock market low of a recession is the lowest daily close of the S&P 500 from the first month of the recession to
24 months after its last month (or the month before the next recession). The unemployment peak is the first month at
the highest rate in the same window, and the payroll trough the first month at the lowest number of jobs.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "stock-market-and-unemployment"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US = "United States"
SPX_SOURCE = "S&P Dow Jones Indices, S&P 500 (daily closes) via Yahoo Finance"
BLS = "US Bureau of Labor Statistics"
NBER = "National Bureau of Economic Research, US business cycle dates"
END = "data to 31 December 2025"
PATHS = ["2007-09", "2020", "1990-91", "1981-82", "1973-75"]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def monthly(series):
    series = series.astype(float).copy()
    if not isinstance(series.index, pd.PeriodIndex):
        series.index = pd.PeriodIndex(series.index.astype(str), freq="M")
    return series.asfreq("M") if series.index.freqstr != "M" else series


def load():
    from financetoolkit import Economics, Toolkit

    economics = Economics(start_date="1939-01-01", end_date="2025-12-31")
    unemployment = monthly(economics.get_unemployment_rate(countries=US, period="monthly")[US])
    payrolls = monthly(economics.get_nonfarm_payrolls()[US])
    recession = monthly(economics.get_recession_indicator()[US])
    shiller = monthly(economics.get_shiller_stock_market_data()["Real Total Return Price"])
    toolkit = Toolkit(
        ["^GSPC"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="1946-01-02",
        end_date="2025-12-31",
        benchmark_ticker=None,
        progress_bar=False,
        enforce_source="YahooFinance",
    )
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    close = close[close.index.dayofweek < 5].dropna().astype(float)
    return unemployment, payrolls, recession, shiller, close


def label(first, last):
    """The NBER peak (the month before the first recession month) to the trough (the last recession month)."""
    a, b = (first - 1).year, last.year
    return str(a) if a == b else f"{a}-{str(b)[2:]}" if str(a)[:2] == str(b)[:2] else f"{a}-{b}"


def recessions(recession, close, unemployment, payrolls):
    months = recession.loc["1947-01":"2025-12"]
    starts = [m for m in months.index[1:] if months[m] == 1 and months[m - 1] == 0]
    lasts = [m for m in months.index[:-1] if months[m] == 1 and months[m + 1] == 0]
    rows = []
    for i, (first, last) in enumerate(zip(starts, lasts)):
        limit = min(last + 24, starts[i + 1] - 1) if i + 1 < len(starts) else last + 24
        window = close.loc[first.start_time : limit.end_time]
        low = window.idxmin()
        low_month = pd.Period(low, "M")
        row = {"name": label(first, last), "first": first, "last": last, "low": low, "low_month": low_month}
        jobs = payrolls.loc[first:limit]
        row["payroll_trough"] = jobs.idxmin()
        row["payroll_lead"] = (jobs.idxmin() - low_month).n
        if first >= unemployment.index[0]:
            rate = unemployment.loc[first:limit]
            peak = rate.idxmax()
            row.update({"peak": peak, "rate": rate[peak], "lead": (peak - low_month).n, "ties": int((rate == rate.max()).sum())})
            row["gain_at_peak"] = close.loc[: peak.end_time].iloc[-1] / close[low] - 1
            later = unemployment.loc[peak + 1 :]
            seen = later[later <= rate[peak] - 0.005].index[0]
            row.update({"seen": seen, "gain_when_seen": close.loc[: seen.end_time].iloc[-1] / close[low] - 1})
        rows.append(row)
    return pd.DataFrame(rows)


def bear_markets(close, threshold=0.20):
    """Falls of at least `threshold` from a record close, to the lowest close before the next record."""
    record, episodes, falling = close.cummax(), [], False
    peak, low_value, low_day = close.index[0], close.iloc[0], close.index[0]
    for day, value in close.items():
        if value == record[day]:
            if falling:
                episodes.append((peak, low_day))
            falling, peak, low_value, low_day = False, day, value, day
        else:
            if value < low_value:
                low_value, low_day = value, day
            falling = falling or value / record[day] - 1 <= -threshold
    if falling:
        episodes.append((peak, low_day))
    return episodes


def main():
    unemployment, payrolls, recession, shiller, close = load()
    table = recessions(recession, close, unemployment, payrolls)
    print(table.drop(columns=["first", "last"]).to_string())
    with_rate = table.dropna(subset=["lead"])
    print("median lead", with_rate["lead"].median(), "payrolls", table["payroll_lead"].median())
    print("median gain at peak", with_rate["gain_at_peak"].median(), "when seen", with_rate["gain_when_seen"].median())
    print("months from the last recession month to the low", [(row.low_month - row.last).n for row in table.itertuples()])
    charts = {}

    # 1. Months from the stock market low to the unemployment peak and to the payroll trough
    charts["sau-lead"] = {
        "type": "tabs",
        "title": "How long after the stock market low unemployment peaked",
        "tabs": [
            {
                "label": "Unemployment rate",
                "type": "bar",
                "title": "Months from the stock market low to the peak of the unemployment rate",
                "subtitle": "US recessions, 1957-58 to 2020; months from the lowest daily close of the S&P 500 to the highest unemployment rate",
                "source": f"{SPX_SOURCE}; {BLS}; {NBER}; {END}",
                "format": "number",
                "x": with_rate["name"].tolist(),
                "series": [{"name": "Months", "data": [int(v) for v in with_rate["lead"]]}],
                "note": [
                    "The stock market low is the lowest daily close of the S&P 500 from the first month of the recession to 24 months after its last month, or to the month before the next recession. The unemployment peak is the first month at the highest rate in the same window; in 1970 and 1982 the rate stayed at its high for two months.",
                    "The monthly unemployment rate starts in January 1955, so the recessions of 1948-49 and 1953-54 are only in the payrolls tab. The October 2025 rate was never published, because the household survey was not carried out during the federal government shutdown.",
                ],
            },
            {
                "label": "Payroll jobs",
                "type": "bar",
                "title": "Months from the stock market low to the lowest number of payroll jobs",
                "subtitle": "US recessions, 1948-49 to 2020; months from the lowest daily close of the S&P 500 to the lowest level of nonfarm payrolls",
                "source": f"{SPX_SOURCE}; {BLS}; {NBER}; {END}",
                "format": "number",
                "x": table["name"].tolist(),
                "series": [{"name": "Months", "data": [int(v) for v in table["payroll_lead"]]}],
                "note": [
                    "Nonfarm payrolls count the paid jobs in the US outside farming, from the survey of employers. The trough is the first month at the lowest number of jobs from the first month of the recession to 24 months after its last month.",
                ],
            },
        ],
    }

    # 2. The S&P 500 and the unemployment rate through five recessions
    tabs = []
    month_end = close.resample("ME").last()
    month_end.index = month_end.index.to_period("M")
    for name in PATHS:
        row = table[table["name"] == name].iloc[0]
        span = pd.period_range(row["first"] - 12, row["peak"] + 12, freq="M")
        print(name, "close at low", round(close[row["low"]], 1), "rate at low month", unemployment.get(row["low_month"]), "peak", row["peak"], row["rate"])
        tabs.append(
            {
                "label": name,
                "type": "line",
                "title": f"The S&P 500 and the unemployment rate, {name} recession",
                "subtitle": f"S&P 500 at the end of each month (left) and US unemployment rate (right), {span[0].strftime('%B %Y')} to {span[-1].strftime('%B %Y')}",
                "source": f"{SPX_SOURCE}; {BLS}; {END}",
                "format": "amount",
                "format2": "percent",
                "x": [str(m) for m in span],
                "series": [
                    {"name": "S&P 500", "data": [r(month_end.get(m), 2) for m in span]},
                    {"name": "Unemployment rate", "axis": 1, "data": [r(unemployment.get(m), 3) for m in span]},
                ],
                "bands": [{"from": str(row["first"]), "to": str(row["last"]), "label": "Recession"}],
                "markers": [{"x": str(row["low_month"]), "label": "Stock low"}, {"x": str(row["peak"]), "label": "Jobless peak"}],
            }
        )
    tabs[0]["note"] = [
        "The shaded months are the recession as dated by the NBER. The stock market low is the month of the lowest daily close; the line shows month-end closes, so it doesn't always reach that low.",
        f"Across the ten recessions since 1957 the S&P 500 stood a median {with_rate['gain_at_peak'].median():.0%} above its low in the month unemployment peaked, and {with_rate['gain_when_seen'].median():.0%} above it in the first month the rate was half a point below its peak.",
    ]
    charts["sau-paths"] = {"type": "tabs", "title": "The S&P 500 and the US unemployment rate through five recessions", "tabs": tabs}

    # 3. The next year's return after unemployment rose or fell
    ahead = shiller.shift(-13) / shiller.shift(-1) - 1
    change = (unemployment - unemployment.shift(12)).round(4)
    data = pd.DataFrame({"change": change, "ahead": ahead}).loc["1956-01":"2024-11"].dropna()
    groups = ["Fell by half a point or more", "Moved less than half a point", "Rose by half a point or more"]
    data["group"] = pd.cut(data["change"], [-1, -0.0051, 0.0049, 1], labels=groups)
    import statsmodels.api as sm

    tabs = []
    for start, end, name in [("1956-01", "1989-12", "1956 to 1989"), ("1990-01", "2024-11", "1990 to 2024")]:
        part = data.loc[start:end]
        means = part.groupby("group")["ahead"].mean()
        counts = part.groupby("group")["ahead"].count()
        rose = (part["group"] == groups[2]).astype(float)
        fit = sm.OLS(part["ahead"], sm.add_constant(rose)).fit(cov_type="HAC", cov_kwds={"maxlags": 12})
        print(name, means.round(4).to_dict(), counts.to_dict(), "all", round(part["ahead"].mean(), 4), "t", round(fit.tvalues.iloc[1], 2))
        tabs.append(
            {
                "label": name,
                "type": "bar",
                "title": "The S&P 500 in the year after unemployment rose or fell",
                "subtitle": f"Average return of the S&P 500 with dividends, after inflation, over the 12 months starting one month later, after the US unemployment rate fell or rose by half a percentage point or more over the previous 12 months, or moved less (flat), {name}",
                "source": f"Robert Shiller, US stock market data; {BLS}; {END}",
                "format": "percent",
                "cards": False,
                "x": ["Fell", "Flat", "Rose"],
                "series": [{"name": "Return over the next 12 months", "data": [r(v) for v in means]}],
                "note": [
                    f"Months from {pd.Period(start, 'M').strftime('%B %Y')} to {pd.Period(end, 'M').strftime('%B %Y')}: {counts.iloc[0]}, {counts.iloc[1]} and {counts.iloc[2]} months in the three groups; all months averaged {part['ahead'].mean():.1%}. The return starts a month after the change in unemployment, because each month's rate is published early in the next. Shiller's prices are monthly averages of daily closes.",
                    f"The gap between the months after a rise of half a point or more and all other months has a t-value of {fit.tvalues.iloc[1]:.1f}, with Newey-West standard errors over 12 lags, because the 12-month returns of neighbouring months overlap.",
                ],
            }
        )
    rose = (data["group"] == groups[2]).astype(float)
    fit = sm.OLS(data["ahead"], sm.add_constant(rose)).fit(cov_type="HAC", cov_kwds={"maxlags": 12})
    print("whole period", data.groupby("group")["ahead"].mean().round(4).to_dict(), "all", round(data["ahead"].mean(), 4), "t", round(fit.tvalues.iloc[1], 2))
    tabs[0]["note"].append(f"Over the whole period, January 1956 to November 2024, the months after a rise of half a point or more were followed by {data.loc[data['group'] == groups[2], 'ahead'].mean():.1%} against {data['ahead'].mean():.1%} for all months, a t-value of {fit.tvalues.iloc[1]:.1f}.")
    charts["sau-ahead"] = {"type": "tabs", "title": "The S&P 500 in the year after the US unemployment rate rose or fell", "tabs": tabs}

    # 4. Unemployment in every bear market since 1956
    rows = []
    for peak, low in bear_markets(close.loc["1955-01-01":]):
        first, bottom = pd.Period(peak, "M"), pd.Period(low, "M")
        rise = unemployment.loc[first : bottom + 12].max() - unemployment[first]
        near = recession.loc[first - 6 : bottom + 6].max() == 1
        name = str(peak.year) if peak.year == low.year else f"{peak.year}-{str(low.year)[2:]}"
        rows.append({"name": name, "fall": close[low] / close[peak] - 1, "rise": rise * 100, "recession": near})
    falls = pd.DataFrame(rows)
    print(falls.round(3).to_string())
    charts["sau-falls"] = {
        "type": "bar",
        "title": "The rise in US unemployment in each bear market",
        "subtitle": "Rise of the unemployment rate in percentage points, from the month of the S&P 500's record close to a year after its low, falls of 20% or more, 1956 to 2022",
        "source": f"{SPX_SOURCE}; {BLS}; {NBER}; {END}",
        "format": "number",
        "x": falls["name"].tolist(),
        "series": [{"name": "Rise in percentage points", "data": [r(v, 1) for v in falls["rise"]]}],
        "note": [
            "A bear market runs from a record close of the S&P 500 to the lowest close before the next record, with a fall of at least 20% on the way. The falls of 1961-62, 1966, 1987 and 2022 came with no NBER recession within six months of the record or the low.",
            "The rise is the highest unemployment rate from the month of the record to twelve months after the low, minus the rate in the month of the record.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

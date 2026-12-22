"""The charts of /articles/stocks-after-first-rate-cut.

Writes assets/data/article-charts/stocks-after-first-rate-cut.json and nothing else. Everything comes through the
Finance Toolkit:

- the US policy rate of the Bank for International Settlements (`Economics.get_central_bank_policy_rate`): the
  effective federal funds rate until the Federal Reserve's target begins in December 1985, the target from then on
  (the midpoint of the target range from December 2008);
- the NBER recession months (`Economics.get_recession_indicator`);
- the US unemployment rate (monthly, from January 1955, `Economics.get_unemployment_rate`);
- daily closes of the S&P 500 (^GSPC) via Yahoo Finance (`Toolkit.get_historical_data`);
- Robert Shiller's US stock market data for the S&P 500 with dividends after inflation
  (`Economics.get_shiller_stock_market_data`), for the check in real total return.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stocks-after-first-rate-cut.py

A first cut ends a rise in the policy rate that lasted at least six months:
- until November 1985, on the monthly average of the effective rate, a peak is the highest month before the rate falls
  by at least 0.75 percentage points, reached at least six months after the previous low (a turn of the same size);
  the first cut is the first trading day of the month after the peak;
- from December 1985, on the target, the first cut of a quarter point or more after a hike of a quarter point or more,
  at least six months after the hikes began; the day is the day the lower rate took effect.
The return runs from the close on that day, so the market's reaction on the day of an announcement is left out.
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

SLUG = "stocks-after-first-rate-cut"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US = "United States"
BIS = "Bank for International Settlements, central bank policy rates"
NBER = "National Bureau of Economic Research, US business cycle dates"
SPX = "S&P Dow Jones Indices, S&P 500 (daily closes) via Yahoo Finance"
BLS = "US Bureau of Labor Statistics"
END = "data to 31 December 2025"
GROUPS = {
    "none": "No recession in a year",
    "before": "Recession in a year",
    "during": "Cut in a recession",
}
COLORS = {"none": "#38bdf8", "before": "#f97316", "during": "#a78bfa"}


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def monthly(series):
    series = series.astype(float).copy()
    series.index = pd.PeriodIndex(series.index.astype(str), freq="M")
    return series


def load():
    from financetoolkit import Economics, Toolkit

    economics = Economics(start_date="1954-01-01", end_date="2025-12-31")
    rate = economics.get_central_bank_policy_rate(countries=US)[US].astype(float).dropna()
    rate.index = pd.to_datetime(rate.index.astype(str))
    recession = monthly(economics.get_recession_indicator()[US])
    unemployment = monthly(economics.get_unemployment_rate(countries=US, period="monthly")[US])
    shiller = monthly(economics.get_shiller_stock_market_data()["Real Total Return Price"])
    toolkit = Toolkit(
        ["^GSPC"], api_key=os.environ.get("FINANCIAL_MODELING_PREP_KEY", ""), start_date="1954-01-04",
        end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance",
    )
    close = toolkit.get_historical_data()["Close"].astype(float)
    close.index = pd.to_datetime(close.index.astype(str))
    close = close[close.index.dayofweek < 5].dropna()
    return rate, recession, unemployment, shiller, close


def turns(series, size):
    """Peaks and lows of a series that turns by at least `size` (a zigzag)."""
    points, direction, best, best_at = [("low", series.index[0], series.iloc[0])], 1, series.iloc[0], series.index[0]
    for at, value in series.items():
        if direction > 0:
            if value > best:
                best, best_at = value, at
            elif best - value >= size - 1e-9:
                points.append(("peak", best_at, best))
                direction, best, best_at = -1, value, at
        else:
            if value < best:
                best, best_at = value, at
            elif value - best >= size - 1e-9:
                points.append(("low", best_at, best))
                direction, best, best_at = 1, value, at
    return points


def first_cuts(rate, close):
    cuts = []
    average = rate.resample("ME").mean()
    average.index = average.index.to_period("M")
    low = None
    for kind, at, _ in turns(average.loc[:"1985-11"], 0.0075):
        if kind == "low":
            low = at
        elif (at - low).n >= 6:
            day = (at + 1).start_time
            cuts.append(close.index[close.index.searchsorted(day)])
    target = rate.loc["1985-12-19":]
    changes = target.diff().dropna()
    changes = changes[changes.abs() >= 0.0025 - 1e-9]
    last, hikes_began = -1, None
    for day, change in changes.items():
        if change > 0 and last < 0:
            hikes_began = day
        if change < 0 and last > 0 and (day - hikes_began).days >= 182:
            cuts.append(close.index[close.index.searchsorted(day)])
        last = np.sign(change)
    return cuts


def after(close, day, months):
    end = day + pd.DateOffset(months=months)
    if end > close.index[-1]:
        return np.nan
    return close.loc[:end].iloc[-1] / close.loc[day] - 1


def table(cuts, close, recession, unemployment, shiller):
    rows = []
    for day in cuts:
        month = pd.Period(day, "M")
        if recession.get(month, 0) == 1:
            group = "during"
        elif recession.loc[month : month + 12].max() == 1:
            group = "before"
        else:
            group = "none"
        # the rise in unemployment at the cut: the three-month average to two months before (the last month published
        # at the start of the cut's month) against its low of the year before
        known = unemployment.loc[: month - 2].rolling(3).mean()
        rise = known.iloc[-1] - known.iloc[-13:].min()
        real = shiller.get(month + 12, np.nan) / shiller[month] - 1 if month + 12 <= shiller.index[-1] else np.nan
        rows.append({
            "day": day, "group": group, "rise": rise,
            "r6": after(close, day, 6), "r12": after(close, day, 12), "r24": after(close, day, 24), "real12": real,
            "low12": (close.loc[day : day + pd.DateOffset(months=12)] / close.loc[day] - 1).min(),
        })
    return pd.DataFrame(rows)


def label(day):
    return day.strftime("%b %Y")


def main():
    rate, recession, unemployment, shiller, close = load()
    cuts = first_cuts(rate, close)
    data = table(cuts, close, recession, unemployment, shiller)
    pd.set_option("display.width", 200)
    print(data.assign(day=data["day"].dt.date).round(3).to_string())
    print(data.groupby("group")[["r6", "r12", "r24", "real12", "low12"]].agg(["mean", "count"]).round(3).to_string())
    print("higher after a year", data.groupby("group")["r12"].apply(lambda s: int((s > 0).sum())).to_dict())
    print("all cuts, 12 months", round(data["r12"].mean(), 4), "median", round(data["r12"].median(), 4))
    before = data[data["group"] == "before"]
    print("before without 2019", round(before[before["day"].dt.year != 2019]["r12"].mean(), 4),
          "without 2019 and 1973", round(before[~before["day"].dt.year.isin([2019, 1973])]["r12"].mean(), 4))
    late = data[data["day"] >= "1986-01-01"]
    print("from 1986", late.groupby("group")["r12"].agg(["mean", "count"]).round(3).to_dict())
    early = data[data["day"] < "1986-01-01"]
    print("before 1986", early.groupby("group")["r12"].agg(["mean", "count"]).round(3).to_dict())

    # any 12 months: from every trading day of 1957 to 2024
    days = close.loc["1957-01-01":"2024-12-31"].index
    ends = close.index.searchsorted(days + pd.DateOffset(months=12), side="right") - 1
    any12 = pd.Series(close.values[ends] / close.loc[days].values - 1, index=days)
    print("any 12 months 1957-2024", round(any12.mean(), 4), "median", round(any12.median(), 4))

    # the looser list: every turn of 0.75 points before 1986, every cut after a hike from then
    charts = {}

    # 1. The policy rate with the recessions
    average = rate.resample("ME").mean()
    average.index = average.index.to_period("M")
    average = average.loc["1954-07":"2025-12"]
    months = recession.loc["1954-07":"2025-12"]
    bands = []
    start = None
    for month, value in months.items():
        if value == 1 and start is None:
            start = month
        if value != 1 and start is not None:
            bands.append({"from": str(start), "to": str(month - 1)})
            start = None
    charts["frc-rate"] = {
        "type": "line",
        "title": "US policy rate and recessions",
        "subtitle": "Monthly average, NBER recessions shaded, July 1954 to December 2025",
        "source": f"{BIS}; {NBER}; {END}",
        "format": "percent",
        "x": [str(m) for m in average.index],
        "series": [{"name": "US policy rate", "data": [r(v) for v in average]}],
        "bands": bands,
        "markers": [{"x": str(pd.Period(d, "M")), "label": f"First cut, {d.year}"} for d in cuts if d.year in (1995, 2007)],
        "note": [
            "The policy rate is the effective federal funds rate until the Federal Reserve's target begins in the data in December 1985, and the target from then on; from December 2008 it is the midpoint of the target range. Before the mid-1980s the Fed did not announce a target, so the turns in that part are turns in the market rate.",
            f"A first cut ends a rise in the rate that lasted at least six months. That gives {len(cuts)} first cuts from 1957 to 2024. The shaded months are recessions as dated by the National Bureau of Economic Research.",
        ],
    }

    # 2. The return after each first cut
    def bars(key, months_label):
        series = []
        for group in ["none", "before", "during"]:
            values = [r(row[key]) if row["group"] == group else None for _, row in data.iterrows()]
            series.append({"name": GROUPS[group], "color": COLORS[group], "data": values})
        return {
            "type": "bar",
            "stack": True,
            "label": months_label,
            "title": "S&P 500 after each first cut",
            "subtitle": f"Price return over the {months_label.lower()} after each first cut, 1957 to 2024",
            "source": f"{SPX}; {BIS}; {NBER}; {END}",
            "format": "percent",
            "x": [label(d) for d in data["day"]],
            "series": series,
        }

    charts["frc-returns"] = {
        "type": "tabs",
        "title": "S&P 500 after each first cut",
        "source": f"{SPX}; {BIS}; {NBER}; {END}",
        "tabs": [bars("r12", "12 months"), bars("r24", "24 months")],
        "note": [
            "The return runs from the close on the day the lower rate took effect, so the move on the day of an announcement is left out. A first cut ends a rise in the policy rate that lasted at least six months.",
            "A cut counts as followed by a recession when the economy was not in recession in the month of the cut and a recession dated by the NBER began within the next 12 months. The June 1989 cut falls just outside: the recession began 14 months later, in August 1990. Those dates are set long after the fact, so at the time of the cut nobody knew which group it would fall into.",
            "The September 2024 cut has no 24-month return, because the data ends in December 2025. Returns are price returns without dividends and before inflation.",
        ],
    }

    # 3. The average path of each group
    steps = list(range(0, 25))
    series = []
    for group in ["none", "before", "during"]:
        rows = data[data["group"] == group]
        path = []
        for k in steps:
            values = [after(close, d, k) for d in rows["day"]]
            values = [v for v in values if not pd.isna(v)]
            path.append(r(100 * (1 + np.mean(values)), 2))
        series.append({"name": GROUPS[group], "color": COLORS[group], "data": path})
        print(group, "path at 12 and 24 months", path[12], path[24])
    charts["frc-paths"] = {
        "type": "line",
        "title": "Average path of the S&P 500 from the first cut",
        "subtitle": "Average of each group, day of the first cut = 100, 1957 to 2025",
        "source": f"{SPX}; {BIS}; {NBER}; {END}",
        "format": "number",
        "xname": "Months after the first cut",
        "x": [str(k) for k in steps],
        "series": series,
        "note": [
            "Each month the S&P 500 is set against its close on the day the lower rate took effect (100), and each line is the average of the cuts in its group.",
            f"Each line is the average of the cuts in its group: {int((data['group'] == 'none').sum())} with no recession within a year, {int((data['group'] == 'before').sum())} where a recession began after the cut and {int((data['group'] == 'during').sum())} made during a recession. The September 2024 cut adds to its line up to December 2025 only.",
        ],
    }

    # 4. What the unemployment rate showed at the cut
    order = list(data.index)
    charts["frc-unemployment"] = {
        "type": "scatter",
        "title": "Rise in unemployment at the first cut and the S&P 500 a year later",
        "subtitle": "Rise in the unemployment rate before each first cut and the next 12 months, 1957 to 2024",
        "source": f"{BLS}; {SPX}; {BIS}; {NBER}; {END}",
        "xname": "Rise in unemployment (percentage points)",
        "yname": "S&P 500 over the next 12 months",
        "xformat": "number",
        "yformat": "percent",
        "highlight": [i for i in order if data.loc[i, "group"] == "before"],
        "points": [
            # close together at no rise: the tooltip names these two
            {"name": label(row["day"]), "x": r(row["rise"] * 100, 2), "y": r(row["r12"]), **({"label": False} if row["day"].year in (1987, 1989) else {})}
            for _, row in data.iterrows() if not pd.isna(row["rise"])
        ],
        "note": [
            "Orange points are the cuts after which a recession began within a year. The rise in unemployment is the three-month average of the rate up to two months before the cut, the last month published when the cut was made, against its lowest three-month average of the twelve months before, in percentage points. A rise of half a point or more is the recession signal Claudia Sahm proposed in 2019. The rates are the revised figures, not those first published.", "The return is the S&P 500's price return over the 12 months from the close on the day the lower rate took effect."
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

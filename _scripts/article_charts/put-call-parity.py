"""The charts of /articles/put-call-parity.

Writes assets/data/article-charts/put-call-parity.json and nothing else. Cboe's S&P 500 BuyWrite Index (BXM, daily
from 22 March 2002) and S&P 500 PutWrite Index (PUT, daily from January 2007) are not in the Toolkit yet (requested
in .claude/automation/toolkit-gaps.md as `economics.get_cboe_strategy_index`); this script reads Cboe's own history
files for them. Everything else comes through the Finance Toolkit (`Toolkit.get_historical_data`, Yahoo Finance
enforced): the PUT index before 2007 (^PUT), the S&P 500 with dividends (^SP500TR), the S&P 500's daily open and close
(^GSPC) and the 13-week Treasury bill rate (^IRX).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/put-call-parity.py

A cycle runs from one monthly roll to the next: the last trading day on or before the third Friday of each month,
April 2002 to December 2025 (284 cycles). Daily gaps are measured in logs on the days both indices have a close.
"""

import io
import json
import logging
import os
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "put-call-parity"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
START, END = "2002-03-22", "2025-12-31"
CBOE = "Cboe, S&P 500 BuyWrite Index (BXM) and S&P 500 PutWrite Index (PUT)"
SOURCE = CBOE + "; S&P Dow Jones Indices, S&P 500 Total Return, via Yahoo Finance; data to 31 December 2025"
CBOE_URL = "https://cdn.cboe.com/api/global/us_indices/daily_prices/{}_History.csv"


def fetch(ticker, column="Close"):
    from financetoolkit import Toolkit

    toolkit = Toolkit([ticker], api_key=KEY, start_date="2002-01-02", end_date=END, benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data()
    prices.columns = [c[0] if isinstance(c, tuple) else c for c in prices.columns]
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices.sort_index().loc[:END, column]


def cboe(name):
    request = urllib.request.Request(CBOE_URL.format(name), headers={"User-Agent": "Mozilla/5.0"})
    data = pd.read_csv(io.BytesIO(urllib.request.urlopen(request).read()))
    data.index = pd.to_datetime(data["DATE"], format="%m/%d/%Y")
    return data[name].sort_index().loc[:END]


def roll_dates(index, first="2002-04", last="2025-12"):
    dates = []
    for month in pd.period_range(first, last, freq="M"):
        day = pd.Timestamp(month.year, month.month, 1)
        day += pd.Timedelta(days=(4 - day.weekday()) % 7 + 14)
        dates.append(index[index <= day][-1])
    return pd.DatetimeIndex(dates)


def t_value(x):
    x = pd.Series(x).dropna()
    return float(x.mean() / x.std() * np.sqrt(len(x)))


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def main():
    bxm = cboe("BXM")
    put_cboe = cboe("PUT").loc["2007-01-01":]
    put_yahoo = fetch("^PUT").loc[:"2006-12-31"]
    put = pd.concat([put_yahoo, put_cboe]).sort_index()
    total_return = fetch("^SP500TR")
    spx_open, spx_close = fetch("^GSPC", "Open"), fetch("^GSPC", "Close")
    bill = fetch("^IRX") / 100

    data = pd.concat({"BXM": bxm, "PUT": put, "SP": total_return}, axis=1, sort=True).loc[START:END].dropna()
    rolls = roll_dates(data.index)

    # growth of $1 from 22 March 2002, at month ends
    monthly = data.resample("ME").last()
    monthly.iloc[0] = data.iloc[0]
    growth = monthly / data.iloc[0]
    years = (data.index[-1] - data.index[0]).days / 365.25
    cagr = (data.iloc[-1] / data.iloc[0]) ** (1 / years) - 1

    # cycle returns, roll to roll
    cycles = data.loc[rolls].pct_change().dropna()
    gap = cycles["PUT"] - cycles["BXM"]
    stats = {
        "cycles": len(cycles),
        "corr": cycles["BXM"].corr(cycles["PUT"]),
        "within_1pt": (gap.abs() < 0.01).mean(),
        "within_half": (gap.abs() < 0.005).mean(),
        "median_abs_gap": gap.abs().median(),
        "gap_a_year": gap.mean() * 12,
        "gap_t": t_value(gap),
        "vol": (cycles.std() * np.sqrt(12)).to_dict(),
        "cagr": cagr.to_dict(),
        "growth": (data.iloc[-1] / data.iloc[0]).to_dict(),
    }

    # daily gap in logs, split into roll days and other days
    daily = np.log(data[["BXM", "PUT"]]).diff().dropna()
    daily_gap = daily["PUT"] - daily["BXM"]
    on_roll = daily_gap.index.isin(rolls)
    n_years = len(daily_gap) / 252
    split = {
        "all": daily_gap.sum() / n_years,
        "roll": daily_gap[on_roll].sum() / n_years,
        "other": daily_gap[~on_roll].sum() / n_years,
        "roll_days": int(on_roll.sum()),
        "roll_t": t_value(daily_gap[on_roll]),
        "other_t": t_value(daily_gap[~on_roll]),
    }
    for a, b in [("2002", "2006"), ("2007", "2012"), ("2013", "2025")]:
        part = daily_gap.loc[a:b]
        part_roll = part.index.isin(rolls)
        split[f"{a}-{b}"] = {"roll": part[part_roll].sum() / (len(part) / 252), "other": part[~part_roll].sum() / (len(part) / 252)}
    after_open = np.log(spx_close / spx_open)
    roll_gap = pd.concat([daily_gap[on_roll], after_open], axis=1, keys=["gap", "after_open"], sort=True).dropna()
    stale = spx_open.reindex(roll_gap.index) == spx_close.shift(1).reindex(roll_gap.index)
    split["stale_before_2007"], split["stale_from_2007"] = int(stale.loc[:"2006"].sum()), int(stale.loc["2007":].sum())
    roll_gap = roll_gap[~stale]  # stale opens
    split["fell_after_open"] = roll_gap.loc[roll_gap["after_open"] < 0, "gap"].mean()
    split["rose_after_open"] = roll_gap.loc[roll_gap["after_open"] >= 0, "gap"].mean()
    split["fell_n"] = int((roll_gap["after_open"] < 0).sum())
    split["rose_n"] = int((roll_gap["after_open"] >= 0).sum())
    beta = np.polyfit(roll_gap["after_open"], roll_gap["gap"], 1)
    split["slope_after_open"], split["const_after_open"] = beta[0], beta[1]

    cumulative = pd.DataFrame({
        "All days": daily_gap.cumsum(),
        "Roll days": daily_gap.where(on_roll, 0).cumsum(),
        "Other days": daily_gap.where(~on_roll, 0).cumsum(),
    })
    cumulative = np.exp(cumulative.resample("ME").last()) - 1

    # checks
    bill_at_roll = bill.reindex(data.index).ffill().loc[rolls].shift(1).reindex(gap.index)
    ordered = gap.sort_values()
    checks = {
        "All cycles, 2002 to 2025": gap.mean() * 12,
        "2002 to 2006": gap.loc["2002":"2006"].mean() * 12,
        "2007 to 2012": gap.loc["2007":"2012"].mean() * 12,
        "2013 to 2025": gap.loc["2013":"2025"].mean() * 12,
        "Without the 10 largest gaps either way": ordered.iloc[10:-10].mean() * 12,
        "Bill rate above 2%": gap[bill_at_roll > 0.02].mean() * 12,
        "Bill rate below 0.5%": gap[bill_at_roll < 0.005].mean() * 12,
    }
    check_t = {
        "2002 to 2006": t_value(gap.loc["2002":"2006"]),
        "2007 to 2012": t_value(gap.loc["2007":"2012"]),
        "2013 to 2025": t_value(gap.loc["2013":"2025"]),
        "ex10": t_value(ordered.iloc[:-10]),
        "trim": t_value(ordered.iloc[10:-10]),
        "high": t_value(gap[bill_at_roll > 0.02]),
        "low": t_value(gap[bill_at_roll < 0.005]),
        "n_high": int((bill_at_roll > 0.02).sum()),
        "n_low": int((bill_at_roll < 0.005).sum()),
        "diff_high_low_t": float((gap[bill_at_roll > 0.02].mean() - gap[bill_at_roll < 0.005].mean()) / np.sqrt(gap[bill_at_roll > 0.02].var() / (bill_at_roll > 0.02).sum() + gap[bill_at_roll < 0.005].var() / (bill_at_roll < 0.005).sum())),
    }
    yearly = (1 + cycles).groupby(cycles.index.year).prod() - 1

    report = {"stats": stats, "split": split, "checks": checks, "check_t": check_t, "yearly_gap": (yearly["PUT"] - yearly["BXM"]).round(4).to_dict(), "largest": {str(k.date()): v for k, v in gap.sort_values().iloc[[0, 1, 2, -3, -2, -1]].round(4).items()}}
    print(json.dumps(report, indent=1, default=str))

    pct = lambda x: f"{x * 100:.1f}%"
    charts = {
        "pcp-growth": {
            "type": "line",
            "title": "Growth of $1 in Cboe's covered call and put writing indices and in the S&P 500",
            "subtitle": "Value of $1 invested on 22 March 2002, at month ends, dividends, premiums and interest reinvested, 2002 to 2025",
            "source": SOURCE,
            "format": "number",
            "x": [d.strftime("%Y-%m") for d in growth.index],
            "series": [
                {"name": "S&P 500", "data": [r(v, 3) for v in growth["SP"]]},
                {"name": "Put writing", "data": [r(v, 3) for v in growth["PUT"]]},
                {"name": "Covered calls", "data": [r(v, 3) for v in growth["BXM"]]},
            ],
            "note": [
                "BXM holds the S&P 500 with dividends and sells a one-month call with the strike nearest at or above the index at each monthly expiry. PUT sells a one-month put with the strike nearest at or below the index and holds Treasury bills worth the strike, so it can always pay what the put may cost. Both are calculated by Cboe from traded option prices, without trading costs.",
                f"From 22 March 2002 to 31 December 2025 PUT returned {pct(cagr['PUT'])} a year, BXM {pct(cagr['BXM'])} and the S&P 500 with dividends {pct(cagr['SP'])}. Cboe's daily history of PUT starts in January 2007; the values before come from Yahoo Finance, which match Cboe's own published values to within about half a percent.",
            ],
        },
        "pcp-cycles": {
            "type": "bar",
            "title": "Return of Cboe's put writing index minus its covered call index, per monthly option cycle",
            "subtitle": "PUT minus BXM, percentage points, from one monthly expiry to the next, April 2002 to December 2025",
            "source": SOURCE,
            "format": "percent",
            "x": [d.strftime("%Y-%m") for d in gap.index],
            "series": [{"name": "PUT minus BXM", "data": [r(v, 5) for v in gap]}],
            "markers": [{"x": "2008-09", "label": "Lehman"}],
            "note": [
                f"A cycle runs from the last trading day on or before one monthly expiry, the third Friday, to the next: {len(gap)} cycles. In {round(stats['within_1pt'] * 100)}% of them the two returns were less than one percentage point apart, and in {round(stats['within_half'] * 100)}% less than half a point. The correlation of the cycle returns is {stats['corr']:.2f}.",
                f"Over all cycles PUT earned {stats['gap_a_year'] * 100:.1f} percentage points a year more than BXM (t-value {stats['gap_t']:.1f}).",
            ],
        },
        "pcp-roll": {
            "type": "line",
            "title": "Cumulative lead of Cboe's put writing index over its covered call index, on roll days and other days",
            "subtitle": "PUT against BXM, cumulative difference in daily returns, %, at month ends, 22 March 2002 to 31 December 2025",
            "source": SOURCE,
            "format": "percent",
            "x": [d.strftime("%Y-%m") for d in cumulative.index],
            "series": [
                {"name": "All days", "data": [r(v) for v in cumulative["All days"]]},
                {"name": "Roll days", "data": [r(v) for v in cumulative["Roll days"]]},
                {"name": "Other days", "data": [r(v) for v in cumulative["Other days"]]},
            ],
            "note": [
                f"Roll days are the {split['roll_days']} monthly expiry days, when both indices settle the old option and sell a new one. The lead is the sum of the daily differences in log returns, shown as a percentage. On roll days it came to {split['roll'] * 100:.1f} percentage points a year (t-value {split['roll_t']:.1f}), on all other days {split['other'] * 100:.1f} (t-value {split['other_t']:.1f}).",
                f"On roll days when the S&P 500 fell between the open and the close, PUT gained {split['fell_after_open'] * 100:.2f} percentage points on BXM on average ({split['fell_n']} days); when it rose, {split['rose_after_open'] * 100:.2f} ({split['rose_n']} days). Days with a stale opening price are left out.",
            ],
        },
        "pcp-checks": {
            "type": "hbar",
            "title": "Lead of Cboe's put writing index over its covered call index, by period and check",
            "subtitle": "PUT minus BXM, average per monthly cycle times 12, percentage points a year, 2002 to 2025",
            "source": SOURCE + "; 13-week Treasury bill rate via Yahoo Finance",
            "format": "percent",
            "x": list(checks),
            "series": [{"name": "Lead a year", "data": [r(v) for v in checks.values()]}],
            "note": [
                f"t-values: 2002 to 2006 {check_t['2002 to 2006']:.1f}, 2007 to 2012 {check_t['2007 to 2012']:.1f}, 2013 to 2025 {check_t['2013 to 2025']:.1f}; without the 10 largest gaps either way {check_t['trim']:.1f}. A t-value below about 2 means the lead could simply be chance.",
                f"The bill rate is the 13-week Treasury bill rate at the start of each cycle: above 2% in {check_t['n_high']} cycles and below 0.5% in {check_t['n_low']}. The difference between the two groups could simply be chance (t-value {check_t['diff_high_low_t']:.1f}).",
            ],
        },
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()

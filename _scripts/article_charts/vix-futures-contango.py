"""The charts of /articles/vix-futures-contango.

Writes assets/data/article-charts/vix-futures-contango.json and nothing else. Everything comes through the
Finance Toolkit: with `Toolkit.get_historical_data` (Yahoo Finance enforced) Cboe's Short VIX Futures Index
(^SHORTVOL, the daily inverse of a position in the first and second month VIX futures, from 20 December 2005), the
VIX (^VIX), the 3-month index (^VIX3M, from 17 July 2006), the S&P 500 with dividends (^SP500TR), the 13-week
Treasury bill yield (^IRX) and the funds VIXY (short-term VIX futures) and VIXM (mid-term VIX futures), both from
4 January 2011.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/vix-futures-contango.py

The long position: SHORTVOL moves by minus the daily return of the futures position, so the long position moves by
minus SHORTVOL's daily return, compounded from 30 December 2005. Against VIXY from 2011 that gives -48% a year
against the fund's -49% (the fund charges a fee).
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "vix-futures-contango"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
START, END = "2005-12-01", "2025-12-31"
BASE = "2005-12-30"
END_NOTE = "data to 31 December 2025"
CBOE = "Cboe, Short VIX Futures Index (SHORTVOL), VIX and VIX3M, via Yahoo Finance"
SPX = "S&P Dow Jones Indices, S&P 500 Total Return, via Yahoo Finance"


def fetch(tickers, start=START):
    from financetoolkit import Toolkit

    toolkit = Toolkit(tickers, api_key=KEY, start_date=start, end_date=END, benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data()["Adj Close"]
    if isinstance(prices, pd.Series):
        prices = prices.to_frame(tickers[0])
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices.sort_index().loc[:END]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def t_value(x):
    x = pd.Series(x).dropna()
    return float(sm.OLS(x.values, np.ones(len(x))).fit().tvalues[0])


def stats(monthly):
    growth = (1 + monthly).cumprod()
    years = len(monthly) / 12
    return {
        "return": float(growth.iloc[-1] ** (1 / years) - 1),
        "worst fall": float((growth / growth.cummax() - 1).min()),
        "volatility": float(monthly.std() * np.sqrt(12)),
    }


def main():
    prices = fetch(["^SHORTVOL", "^VIX", "^VIX3M", "^SP500TR", "^IRX"])
    funds = fetch(["VIXY", "VIXM"], start="2011-01-03").dropna()

    # the long position in the first two VIX futures, $10,000 at the end of 2005
    short = prices["^SHORTVOL"].dropna()
    long = (1 - short.pct_change().fillna(0)).cumprod()
    long = 10_000 * long.loc[BASE:] / long.loc[BASE]
    vix = prices["^VIX"].dropna()
    charts = {}

    weekly = long.resample("W-FRI").last().dropna()
    vix_weekly = vix.loc[BASE:].resample("W-FRI").last().dropna()
    yearly = long.resample("YE").last().pct_change().dropna()
    up_years = int((yearly > 0).sum())
    markers_long = [{"x": "2008-09-19", "label": "Lehman"}, {"x": "2020-03-20", "label": "Pandemic"}]
    charts["vfc-index"] = {
        "type": "tabs",
        "title": "A rolled position in VIX futures and the VIX",
        "tabs": [
            {
                "label": "The futures position",
                "type": "line",
                "title": "$10,000 in the first two VIX futures, rolled every day",
                "subtitle": "Weekly, US dollars, log scale, end of December 2005 to December 2025, before fees",
                "source": f"{CBOE}; {END_NOTE}",
                "format": "price",
                "log": True,
                "min": 0.01,
                "x": [d.strftime("%Y-%m-%d") for d in weekly.index],
                "series": [{"name": "Futures position", "data": [r(v, 4) for v in weekly]}],
                "markers": markers_long,
                "note": [
                    "The position holds the first and second month VIX futures and shifts a little from the first to the second every day, so that it always runs about a month ahead. It is the mirror image of Cboe's Short VIX Futures Index, which moves by minus the position's daily return.",
                    f"$10,000 at the end of 2005 was worth ${long.iloc[-1]:.2f} at the end of 2025, a fall of {(long.iloc[-1] / 10_000 - 1) * -100:.4f}%. The position rose in {up_years} of the {len(yearly)} calendar years: 2007, 2008, 2018 and 2020.",
                    "The index started in November 2019, and its values before then are calculated back. Against the VIXY fund, which holds the same futures, the rebuilt position lost 48% a year from January 2011 to December 2025 and the fund 49%, which charges a fee.",
                ],
            },
            {
                "label": "The VIX",
                "type": "line",
                "title": "The VIX, the S&P 500's implied volatility for the next 30 days",
                "subtitle": "Weekly closes, % a year, end of December 2005 to December 2025",
                "source": f"Cboe, VIX, via Yahoo Finance; {END_NOTE}",
                "format": "number",
                "x": [d.strftime("%Y-%m-%d") for d in vix_weekly.index],
                "series": [{"name": "VIX", "data": [r(v, 2) for v in vix_weekly]}],
                "markers": markers_long,
                "note": [f"The VIX closed at {vix.loc[BASE]:.1f} on 30 December 2005 and at {vix.iloc[-1]:.1f} on 31 December 2025."],
            },
        ],
    }

    # month by month: the position against the VIX, by the shape of the curve at the start of the month
    monthly = long.resample("ME").last().pct_change()
    vix_change = vix.resample("ME").last().pct_change()
    slope = (prices["^VIX3M"] / vix).dropna().resample("ME").last().shift(1)
    months = pd.DataFrame({"position": monthly, "vix": vix_change, "slope": slope}).dropna()
    flat = months[months["vix"].abs() < 0.05]
    bins = [0, 1.0, 1.05, 1.1, 1.15, 1.2, 10]
    labels = ["Below 1", "1.00+", "1.05+", "1.10+", "1.15+", "1.20+"]
    months["group"] = pd.cut(months["slope"], bins, labels=labels)
    groups = months.groupby("group", observed=True).agg(position=("position", "mean"), vix=("vix", "mean"), n=("position", "size"))
    fit = sm.OLS(months["position"], sm.add_constant(months["vix"])).fit()
    inverted = months[months["slope"] < 1]
    slope_note = [
        "The ratio of Cboe's 3-month implied volatility index to the VIX stands in for the slope of the futures curve: above 1 the curve slopes upward, below 1 it is inverted. Each group runs up to the next one (1.05+ is 1.05 to 1.10). Months per group: " + ", ".join(f"{k.replace(chr(10), ' ')} {int(v)}" for k, v in groups["n"].items()) + f", {len(months)} in all.",
        f"In the {len(flat)} months in which the VIX ended within 5% of where it started, the position lost {-flat['position'].mean() * 100:.1f}% on average and fell in {(flat['position'] < 0).mean() * 100:.0f}% of them.",
        f"In the {len(inverted)} months with an inverted curve the average gain of {inverted['position'].mean() * 100:.1f}% comes from a few crisis months (October 2008 {inverted['position'].get(pd.Timestamp('2008-10-31'), float('nan')) * 100:+.0f}%, March 2020 {inverted['position'].get(pd.Timestamp('2020-03-31'), float('nan')) * 100:+.0f}%); the median month lost {-inverted['position'].median() * 100:.1f}% and {(inverted['position'] < 0).mean() * 100:.0f}% of them lost.",
        f"A regression of the monthly return on the VIX change gives {fit.params['vix']:.2f} times the VIX change and {fit.params['const'] * 100:.1f}% a month on top (t-value {fit.tvalues['const']:.1f}); R-squared {fit.rsquared:.2f}.",
    ]
    charts["vfc-slope"] = {
        "type": "bar",
        "title": "Monthly return of the futures position and change in the VIX, by the slope of the curve",
        "subtitle": "Average per month, grouped by the 3-month index divided by the VIX at the start of the month, August 2006 to December 2025",
        "source": f"{CBOE}; {END_NOTE}",
        "format": "percent",
        "xname": "3-month index / VIX at the start of the month",
        "x": labels,
        "series": [
            {"name": "Futures position", "data": [r(v) for v in groups["position"]]},
            {"name": "VIX", "data": [r(v) for v in groups["vix"]]},
        ],
        "note": slope_note,
    }

    # crashes: the position and the S&P 500 in its worst months, and two crises
    spx = prices["^SP500TR"].dropna()
    spx_monthly = spx.resample("ME").last().pct_change()
    both = pd.DataFrame({"spx": spx_monthly, "position": monthly}).dropna()
    worst = both.nsmallest(20, "spx")
    tabs = []
    for label, start, peak_by, months_after in (("Autumn 2008", "2008-08-29", "2008-11-20", 15), ("Early 2020", "2020-02-19", "2020-03-18", 15)):
        end = pd.Timestamp(start) + pd.DateOffset(months=months_after)
        path = pd.DataFrame({"Futures position": long, "S&P 500": spx}).loc[start:end].dropna()
        path = 100 * path / path.iloc[0]
        peak_day = path["Futures position"].loc[:peak_by].idxmax()
        year_later = long.loc[peak_day:].iloc[252] / long.loc[start] - 1
        tabs.append({
            "label": label,
            "type": "line",
            "title": f"The futures position and the S&P 500, {label.lower()}",
            "subtitle": f"Daily, {pd.Timestamp(start).strftime('%-d %B %Y')} = 100, {months_after} months, S&P 500 with dividends",
            "source": f"{CBOE}; {SPX}; {END_NOTE}",
            "format": "number",
            "log": True,
            "x": [d.strftime("%Y-%m-%d") for d in path.index],
            "series": [{"name": k, "data": [r(v, 2) for v in path[k]]} for k in path],
            "note": [f"The position peaked on {peak_day.strftime('%-d %B %Y')}, {path['Futures position'].max() - 100:.0f}% above its start. A year after that peak it was {year_later * 100:.0f}% above the start. The peak is picked with hindsight."],
        })
    tabs[0]["markers"] = [{"x": "2008-09-15", "label": "Lehman"}]
    tabs[1]["markers"] = [{"x": "2020-03-11", "label": "WHO pandemic"}]
    tabs[0]["note"].append(f"In the 20 worst months of the S&P 500 from 2006 to 2025 (with dividends, {worst['spx'].mean() * 100:.1f}% on average) the futures position rose in {(worst['position'] > 0).sum()} and gained {worst['position'].mean() * 100:.0f}% on average.")
    charts["vfc-crash"] = {"type": "tabs", "title": "The futures position in two crises", "tabs": tabs}

    # as a hedge: 10% in the futures position against holding fewer shares
    bills = (prices["^IRX"].dropna().resample("ME").last().shift(1) / 100 / 12)
    mix = pd.DataFrame({"spx": spx_monthly, "position": monthly, "bills": bills}).dropna()
    mixes = {
        "S&P 500 alone": mix["spx"],
        "90% S&P 500,\n10% VIX futures": 0.9 * mix["spx"] + 0.1 * mix["position"],
        "70% S&P 500,\n30% bills": 0.7 * mix["spx"] + 0.3 * mix["bills"],
        "50% S&P 500,\n50% bills": 0.5 * mix["spx"] + 0.5 * mix["bills"],
    }
    table = {k: stats(v) for k, v in mixes.items()}
    charts["vfc-hedge"] = {
        "type": "tabs",
        "title": "The S&P 500 with VIX futures or Treasury bills beside it",
        "tabs": [
            {
                "label": "Return a year",
                "type": "bar",
                "title": "Average return a year",
                "subtitle": "Rebalanced every month, January 2006 to December 2025, S&P 500 with dividends, before costs",
                "source": f"{CBOE}; {SPX}; US Treasury, 13-week bill yield, via Yahoo Finance; {END_NOTE}",
                "format": "percent",
                "x": list(table),
                "series": [{"name": "Return a year", "data": [r(v["return"]) for v in table.values()]}],
            },
            {
                "label": "Worst fall",
                "type": "bar",
                "title": "Worst fall from a high",
                "subtitle": "Month-end values, rebalanced every month, January 2006 to December 2025, before costs",
                "source": f"{CBOE}; {SPX}; US Treasury, 13-week bill yield, via Yahoo Finance; {END_NOTE}",
                "format": "percent",
                "x": list(table),
                "series": [{"name": "Worst fall", "data": [r(v["worst fall"]) for v in table.values()]}],
            },
        ],
    }
    charts["vfc-hedge"]["tabs"][0]["note"] = [
        "Bills earn the 13-week Treasury bill yield at the end of the month before. Volatility a year: " + ", ".join(f"{k.replace(chr(10), ' ')} {v['volatility'] * 100:.1f}%" for k, v in table.items()) + ".",
    ]

    # mid-term against short-term futures, the two funds from 2011
    rebased = 10_000 * funds / funds.iloc[0]
    fund_weekly = rebased.resample("W-FRI").last().dropna()
    years = (funds.index[-1] - funds.index[0]).days / 365.25
    rates = (funds.iloc[-1] / funds.iloc[0]) ** (1 / years) - 1
    fund_months = funds.resample("ME").last().pct_change()
    fund_flat = fund_months[vix_change.reindex(fund_months.index).abs() < 0.05].mean()
    charts["vfc-mid"] = {
        "type": "line",
        "title": "Funds holding short-term and mid-term VIX futures",
        "subtitle": "$10,000 on 4 January 2011, weekly, US dollars, log scale, to December 2025, after fund fees",
        "source": f"ProShares, VIXY and VIXM, via Yahoo Finance; {END_NOTE}",
        "format": "price",
        "min": 0.1,
        "log": True,
        "x": [d.strftime("%Y-%m-%d") for d in fund_weekly.index],
        "series": [
            {"name": "Short-term (VIXY)", "data": [r(v, 4) for v in fund_weekly["VIXY"]]},
            {"name": "Mid-term (VIXM)", "data": [r(v, 4) for v in fund_weekly["VIXM"]]},
        ],
        "note": [
            "VIXY holds the first and second month VIX futures, VIXM the fourth to seventh month. Both roll a little every day.",
            f"From January 2011 to December 2025 VIXY lost {-rates['VIXY'] * 100:.0f}% a year and VIXM {-rates['VIXM'] * 100:.0f}%. In the months with the VIX within 5% of where it started, VIXY lost {-fund_flat['VIXY'] * 100:.1f}% on average and VIXM {-fund_flat['VIXM'] * 100:.1f}%.",
        ],
    }

    # the renderer reads the source line and the notes of a tabs chart from the chart itself
    for chart in charts.values():
        if chart["type"] != "tabs":
            continue
        notes, sources = [], []
        for tab in chart["tabs"]:
            for line in tab.pop("note", []):
                if line not in notes:
                    notes.append(line)
            source = tab.pop("source", None)
            if source and source not in sources:
                sources.append(source)
        chart["source"] = sources[0]
        if notes:
            chart["note"] = notes

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))

    # the numbers in the text
    print("end value", long.iloc[-1], "up years", up_years, len(yearly))
    print("VIX", vix.loc[BASE], vix.iloc[-1])
    print("flat months", len(flat), flat["position"].mean(), (flat["position"] < 0).mean())
    for a, b in (("2006", "2008"), ("2009", "2025"), ("2006", "2012"), ("2013", "2025")):
        g = flat.loc[a:b]
        print(" flat", a, b, len(g), round(g["position"].mean(), 4))
    print(groups.round(4))
    print("inverted", len(inverted), inverted["position"].median(), (inverted["position"] < 0).mean(), inverted["position"].drop(pd.Timestamp("2020-03-31"), errors="ignore").mean(), inverted["position"].nlargest(3).round(3).to_dict())
    print("upward share of days", ((prices["^VIX3M"] / vix).dropna() > 1).mean())
    print("worst 20", worst["spx"].mean(), worst["position"].mean(), (worst["position"] > 0).sum())
    for k, v in table.items():
        print(k.replace("\n", " "), {a: round(b, 4) for a, b in v.items()})
    print("funds", rates.round(4).to_dict(), fund_flat.round(4).to_dict())
    print(charts["vfc-crash"]["note"])


if __name__ == "__main__":
    main()

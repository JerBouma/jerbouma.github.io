"""The charts of /articles/vvix-volatility-of-volatility.

Writes assets/data/article-charts/vvix-volatility-of-volatility.json and nothing else. Everything comes through the
Finance Toolkit: with `Toolkit.get_historical_data` (Yahoo Finance enforced) Cboe's VVIX (^VVIX, from 3 January 2007
on Yahoo Finance), the VIX (^VIX) and the S&P 500 with dividends (^SP500TR).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/vvix-volatility-of-volatility.py

A jump in the VIX: on some close in the next 21 trading days the VIX stands at least 50% above that day's close.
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

SLUG = "vvix-volatility-of-volatility"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
START, END = "2006-12-01", "2025-12-31"
END_NOTE = "data to 31 December 2025"
CBOE = f"Cboe, VVIX and VIX, via Yahoo Finance; {END_NOTE}"
DAYS = 21
JUMP = 0.5
FIFTHS = ["Lowest", "Second", "Middle", "Fourth", "Highest"]


def fetch(tickers):
    from financetoolkit import Toolkit

    toolkit = Toolkit(tickers, api_key=KEY, start_date=START, end_date=END, benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data()["Adj Close"]
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices.sort_index().loc[:END]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def hac_t(frame, column, controls, lags=63):
    X = sm.add_constant(frame[[column] + controls])
    return float(sm.OLS(frame["jump"], X).fit(cov_type="HAC", cov_kwds={"maxlags": lags}).tvalues[column])


def main():
    prices = fetch(["^VVIX", "^VIX"])
    data = pd.DataFrame({"VVIX": prices["^VVIX"], "VIX": prices["^VIX"]}).dropna()
    vvix, vix = data["VVIX"], data["VIX"]
    charts = {}

    # 1. the two indices, weekly
    # the last trading day of each week, so the last point is 31 December 2025
    last_days = data.index.to_series().groupby(pd.Grouper(freq="W-FRI")).max().dropna()
    weekly = data.loc[last_days.values, ["VVIX", "VIX"]]
    yearly = data[["VVIX", "VIX"]].resample("YE").mean()
    autumn = data.loc["2008-09":"2008-12"]
    charts["vvx-levels"] = {
        "type": "line",
        "title": "The VVIX and the VIX",
        "subtitle": "Weekly closes, volatility in % a year, January 2007 to December 2025",
        "source": CBOE,
        "format": "number",
        "x": [d.strftime("%Y-%m-%d") for d in weekly.index],
        "series": [{"name": "VVIX", "data": [r(v, 2) for v in weekly["VVIX"]]}, {"name": "VIX", "data": [r(v, 2) for v in weekly["VIX"]]}],
        "markers": [
            {"x": "2008-10-24", "label": "Autumn 2008"},
            {"x": "2018-02-09", "label": "February 2018"},
            {"x": "2020-03-20", "label": "Pandemic"},
            {"x": "2024-08-09", "label": "August 2024"},
        ],
        "note": [
            "The VVIX is the volatility that 30-day options on the VIX price in for the VIX's 30-day forward value, calculated by Cboe with the same method as the VIX. Cboe introduced it in 2012 and calculated it back to 2006; Yahoo Finance has it from 3 January 2007.",
            f"From 2007 to 2025 the VVIX averaged {vvix.mean():.0f} and the VIX {vix.mean():.0f}. The VVIX's highest close was {vvix.max():.1f} on {vvix.idxmax().strftime('%-d %B %Y')}; in 2008 it peaked at {vvix.loc['2008'].max():.1f} on {vvix.loc['2008'].idxmax().strftime('%-d %B')}, while the VIX peaked at {vix.loc['2008'].max():.1f} on {vix.loc['2008'].idxmax().strftime('%-d %B')}.",
            f"Yearly averages of the VVIX: {yearly.loc['2008', 'VVIX'].iloc[0]:.0f} in 2008, {yearly.loc['2009', 'VVIX'].iloc[0]:.0f} in 2009, {yearly.loc['2017', 'VVIX'].iloc[0]:.0f} in 2017 and {yearly.loc['2020', 'VVIX'].iloc[0]:.0f} in 2020; of the VIX {yearly.loc['2008', 'VIX'].iloc[0]:.0f}, {yearly.loc['2009', 'VIX'].iloc[0]:.0f}, {yearly.loc['2017', 'VIX'].iloc[0]:.0f} and {yearly.loc['2020', 'VIX'].iloc[0]:.0f}.",
        ],
    }

    # 2. which moved first: correlation of daily changes at leads and lags
    dvv, dvx = np.log(vvix).diff(), np.log(vix).diff()
    lags = list(range(-5, 6))
    corr = [dvv.shift(-k).corr(dvx) for k in lags]  # k > 0: the VVIX move k days after the VIX move
    wvv = np.log(weekly["VVIX"]).diff()
    wvx = np.log(weekly["VIX"]).diff()
    week_before = wvv.shift(1).corr(wvx)
    labels = ["0" if k == 0 else f"{k:+d}" for k in lags]
    charts["vvx-lags"] = {
        "type": "bar",
        "title": "Correlation of daily changes in the VVIX with daily changes in the VIX",
        "subtitle": "Daily log changes, the VVIX's change from five days before to five days after the VIX's, January 2007 to December 2025",
        "source": CBOE,
        "format": "ratio",
        "xname": "Days of the VVIX change before (-) or after (+) the VIX change (0: same day)",
        "x": labels,
        "series": [{"name": "Correlation", "data": [r(v, 3) for v in corr]}],
        "note": [
            f"A correlation of 1 means the two always move together, 0 that they are unrelated. On the same day it was {corr[5]:.2f}; the VVIX's change on the day before the VIX's had a correlation of {corr[4]:.2f} with it, and on each of the five days before it was between {min(corr[:5]):.2f} and zero.",
            f"With weekly changes the result is the same: {wvv.corr(wvx):.2f} in the same week and {week_before:.2f} for the VVIX's change in the week before.",
        ],
    }

    # jumps in the VIX: the highest close of the next 21 trading days at least 50% above the day's close
    ahead = vix[::-1].rolling(DAYS).max()[::-1].shift(-1)
    data["rise"] = ahead / vix - 1
    data["jump"] = (data["rise"] >= JUMP).astype(float)
    data["lvvix"], data["lvix"] = np.log(vvix), np.log(vix)
    sample = data.iloc[:-DAYS].copy()
    base = sample["jump"].mean()
    sample["vvix_fifth"] = pd.qcut(sample["VVIX"], 5, labels=FIFTHS)
    by_vvix = sample.groupby("vvix_fifth", observed=True)["jump"].mean()
    calm = sample.drop(sample.loc["2008-09":"2009-06"].index).drop(sample.loc["2020-02":"2020-06"].index)
    calm_fifths = calm.groupby(pd.qcut(calm["VVIX"], 5, labels=FIFTHS), observed=True)["jump"].mean()

    # the ten largest jumps, at least 60 days apart, with the VVIX's average over the month before each
    pick, largest = sample.copy(), []
    for _ in range(10):
        day = pick["rise"].idxmax()
        at = data.index.get_loc(day)
        before = data["VVIX"].iloc[at - DAYS:at].mean()
        largest.append({"day": day, "rise": pick.loc[day, "rise"], "vix": vix.loc[day], "vvix_before": before})
        pick = pick.drop(pick.loc[day - pd.Timedelta(days=60):day + pd.Timedelta(days=60)].index)
    top_fifth = sample["VVIX"].quantile(0.8)
    median = sample["VVIX"].median()
    largest_sorted = sorted(largest, key=lambda j: j["vvix_before"])
    charts["vvx-alone"] = {
        "type": "tabs",
        "title": "Jumps in the VIX and the VVIX before them",
        "tabs": [
            {
                "label": "By the level of the VVIX",
                "type": "bar",
                "title": "Share of days followed by a jump in the VIX, by the level of the VVIX",
                "subtitle": f"Jump: the VIX at least 50% higher on a close within the next {DAYS} trading days; days grouped in fifths by the VVIX's close, January 2007 to December 2025",
                "source": CBOE,
                "format": "percent",
                "xname": "Fifth of days by the VVIX",
                "x": FIFTHS,
                "series": [{"name": "Followed by a jump", "data": [r(v) for v in by_vvix]}],
                "note": [
                    f"On {base * 100:.0f}% of all days a jump followed. The fifths run up to a VVIX of {sample['VVIX'].quantile(0.2):.0f}, {sample['VVIX'].quantile(0.4):.0f}, {sample['VVIX'].quantile(0.6):.0f} and {top_fifth:.0f}. Without the autumn of 2008 to mid-2009 and February to June 2020 the shares are " + ", ".join(f"{v * 100:.0f}%" for v in calm_fifths) + ".",
                    f"Taken alone, a higher VVIX made a jump no more likely: in a regression of the jump on the log of the VVIX, with errors that allow for the overlapping months, the t-value is {hac_t(sample, 'lvvix', []):.1f}.",
                ],
            },
            {
                "label": "Before the ten largest jumps",
                "type": "hbar",
                "title": "The VVIX in the month before the ten largest jumps in the VIX",
                "subtitle": f"Average close of the VVIX over the {DAYS} trading days before the jump began, 2007 to 2025",
                "source": CBOE,
                "format": "number",
                "x": [j["day"].strftime("%B %Y") for j in reversed(largest_sorted)],
                "series": [{"name": "VVIX, month before", "data": [r(j["vvix_before"], 1) for j in reversed(largest_sorted)]}],
                "note": [
                    f"The largest rise of the VIX within {DAYS} trading days from each day, with the ten largest at least 60 days apart: " + "; ".join(f"{j['day'].strftime('%-d %B %Y')}, from {j['vix']:.1f}, +{j['rise'] * 100:.0f}%" for j in sorted(largest, key=lambda j: -j["rise"])) + ".",
                    f"The VVIX's median close from 2007 to 2025 was {median:.0f} and the top fifth of days began at {top_fifth:.0f}. In the month before these jumps its average was above the median {sum(j['vvix_before'] > median for j in largest)} times and in the top fifth {['never', 'once', 'twice'][min(2, sum(j['vvix_before'] > top_fifth for j in largest))]} (March 2025). By chance about five and two would be expected.",
                ],
            },
        ],
    }

    # 4. at the same level of the VIX: the days with the higher and the lower half of the VVIX
    def paired(frame):
        frame = frame.copy()
        frame["vix_fifth"] = pd.qcut(frame["VIX"], 5, labels=FIFTHS)
        frame["higher"] = frame.groupby("vix_fifth", observed=True)["VVIX"].transform(lambda s: s > s.median())
        return frame.groupby(["vix_fifth", "higher"], observed=True)["jump"].mean().unstack()

    tabs, paired_notes = [], []
    for label, a, b in (("2007 to 2025", "2007", "2025"), ("From 2012", "2012", "2025")):
        table = paired(sample.loc[a:b])
        tabs.append({
            "label": label,
            "type": "bar",
            "title": "Share of days followed by a jump in the VIX, at the same level of the VIX",
            "subtitle": f"Days grouped in fifths by the VIX's close, and within each by the VVIX above or below the group's median, {a} to {b}",
            "source": CBOE,
            "format": "percent",
            "xname": "Fifth of days by the VIX",
            "x": FIFTHS,
            "series": [
                {"name": "Lower VVIX", "data": [r(v) for v in table[False]]},
                {"name": "Higher VVIX", "data": [r(v) for v in table[True]]},
            ],
        })
        paired_notes.append(f"{a} to {b}: a jump followed {table[False].mean() * 100:.0f}% of the days with the lower VVIX and {table[True].mean() * 100:.0f}% of those with the higher, averaged over the five groups.")
    early = paired(sample.loc["2007":"2011"])
    month_ends = sample.resample("ME").last().dropna()
    logit_t = {}
    for a, b in (("2007", "2025"), ("2012", "2025")):
        m = month_ends.loc[a:b]
        logit_t[a] = float(sm.Logit(m["jump"], sm.add_constant(m[["lvvix", "lvix"]])).fit(disp=0).tvalues["lvvix"])
    sample["relative"] = np.log(vvix / vvix.rolling(252).mean()).reindex(sample.index)
    relative = sample.dropna(subset=["relative"])
    relative_table = paired(relative.loc["2012":].assign(VVIX=relative.loc["2012":, "relative"]))
    charts["vvx-paired"] = {
        "type": "tabs",
        "title": "Jumps in the VIX after a higher or lower VVIX, at the same level of the VIX",
        "tabs": tabs,
        "source": CBOE,
        "note": paired_notes + [
            f"2007 to 2011, before Cboe published the VVIX: {early[False].mean() * 100:.0f}% and {early[True].mean() * 100:.0f}%. From 2012 with the VVIX against its own average of the year before: {relative_table[False].mean() * 100:.0f}% and {relative_table[True].mean() * 100:.0f}%.",
            f"In a regression of the jump on the logs of the VVIX and the VIX, with errors that allow for the overlapping months (63 lags), the t-value of the VVIX is {hac_t(sample, 'lvvix', ['lvix']):.1f} for 2007 to 2025, {hac_t(sample.loc['2007':'2011'], 'lvvix', ['lvix']):.1f} for 2007 to 2011 and {hac_t(sample.loc['2012':], 'lvvix', ['lvix']):.1f} from 2012. With only month-end days (a logit) it is {logit_t['2007']:.1f} and {logit_t['2012']:.1f}. With the VVIX against its own average of the year before instead of its level, {hac_t(relative, 'relative', ['lvix']):.1f} from 2008 and {hac_t(relative.loc['2012':], 'relative', ['lvix']):.1f} from 2012.",
        ],
    }

    # 5. where it misleads: the ratio of the VVIX to the VIX is mostly the VIX upside down
    sample["ratio"] = sample["VVIX"] / sample["VIX"]
    by_ratio = sample.groupby(pd.qcut(sample["ratio"], 5, labels=FIFTHS), observed=True)["jump"].mean()
    by_vix = sample.groupby(pd.qcut(sample["VIX"], 5, labels=FIFTHS), observed=True)["jump"].mean()
    ratio_corr = np.log(sample["ratio"]).corr(-np.log(sample["VIX"]))
    calm_vix = sample[sample["VIX"] < 20]
    nervous = calm_vix["VVIX"] >= top_fifth
    charts["vvx-ratio"] = {
        "type": "tabs",
        "title": "Jumps in the VIX by the VVIX-to-VIX ratio and by the VIX",
        "tabs": [
            {
                "label": "By the VVIX over the VIX",
                "type": "bar",
                "title": "Share of days followed by a jump in the VIX, by the VVIX divided by the VIX",
                "subtitle": f"Jump: the VIX at least 50% higher within {DAYS} trading days; days grouped in fifths by the ratio, January 2007 to December 2025",
                "source": CBOE,
                "format": "percent",
                "xname": "Fifth of days by the VVIX / VIX ratio",
                "x": FIFTHS,
                "series": [{"name": "Followed by a jump", "data": [r(v) for v in by_ratio]}],
            },
            {
                "label": "By the VIX alone",
                "type": "bar",
                "title": "Share of days followed by a jump in the VIX, by the VIX",
                "subtitle": f"Jump: the VIX at least 50% higher within {DAYS} trading days; days grouped in fifths by the VIX, from highest to lowest, January 2007 to December 2025",
                "source": CBOE,
                "format": "percent",
                "xname": "Fifth of days by the VIX, highest first",
                "x": ["Highest", "Fourth", "Middle", "Second", "Lowest"],
                "series": [{"name": "Followed by a jump", "data": [r(v) for v in by_vix[::-1]]}],
            },
        ],
        "source": CBOE,
        "note": [
            f"The log of the ratio and minus the log of the VIX have a correlation of {ratio_corr:.2f}: the ratio is high when the VIX is low. Its highest close was {sample['ratio'].max():.1f} on {sample['ratio'].idxmax().strftime('%-d %B %Y')}, with the VIX at {sample.loc[sample['ratio'].idxmax(), 'VIX']:.2f}.",
            f"Days with the VIX below 20 and the VVIX in its top fifth (above {top_fifth:.0f}), {int(nervous.sum())} of {len(calm_vix)}: a jump followed {calm_vix[nervous]['jump'].mean() * 100:.0f}% of them, against {calm_vix[~nervous]['jump'].mean() * 100:.0f}% of the other days with the VIX below 20.",
        ],
    }

    # the renderer reads the source line and the notes of a tabs chart from the chart itself
    for chart in charts.values():
        if chart["type"] != "tabs":
            continue
        notes = list(chart.get("note", []))
        for tab in chart["tabs"]:
            for line in tab.pop("note", []):
                if line not in notes:
                    notes.append(line)
            chart["source"] = tab.pop("source", chart.get("source"))
        if notes:
            chart["note"] = notes

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))

    for key, chart in charts.items():
        print(key)
        for line in chart.get("note", []):
            print("  ", line)
    print("by vvix", by_vvix.round(3).to_dict(), "base", round(base, 3))
    print("by ratio", by_ratio.round(3).to_dict())
    print("by vix", by_vix.round(3).to_dict())
    print("lags", [round(c, 3) for c in corr])


if __name__ == "__main__":
    main()

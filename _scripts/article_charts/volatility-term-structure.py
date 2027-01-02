"""The charts of /articles/volatility-term-structure.

Writes assets/data/article-charts/volatility-term-structure.json and nothing else. Everything comes through the
Finance Toolkit: Cboe's S&P 500 volatility indices with `Economics.get_implied_volatility(markets="US Equity")`
(the VIX from 1990, the 9-day index from 2011, the 6-month from 2008 and the 1-year from 2007) and, with
`Toolkit.get_historical_data` (Yahoo Finance enforced), the 3-month index ^VIX3M from 17 July 2006 (its values match
Cboe's own series to the cent on every day both have, from September 2009) and the S&P 500 (^GSPC).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/volatility-term-structure.py

The test: on each day the VIX (30 days) and the 3-month index (93 days, about three months) give the variance priced
for the second and third month, (3 x VIX3M^2 - VIX^2) / 2. It is set against what the VIX was when those months came,
the root of the average of VIX^2 21 and 42 trading days later. The 6-month check does the same with months two to six
and the VIX 21, 42, 63, 84 and 105 trading days later.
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

SLUG = "volatility-term-structure"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
END = "2025-12-31"
CBOE = "Cboe, VIX and S&P 500 volatility indices"
SOURCE = CBOE + "; data to 31 December 2025"
SOURCE_SPX = CBOE + "; S&P Dow Jones Indices, S&P 500, via Yahoo Finance; data to 31 December 2025"


def fetch(ticker, start):
    from financetoolkit import Toolkit

    toolkit = Toolkit([ticker], api_key=KEY, start_date=start, end_date=END, benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data()
    prices.columns = [c[0] if isinstance(c, tuple) else c for c in prices.columns]
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices.sort_index().loc[:END, "Close"].dropna()


def cboe():
    from financetoolkit import Economics

    economics = Economics(start_date="1990-01-01", end_date=END, api_key=KEY)
    data = economics.get_implied_volatility(markets="US Equity")["US Equity"] * 100
    data.index = pd.to_datetime(data.index.astype(str))
    return data.sort_index().loc[:END]


def t_value(x, lags):
    x = pd.Series(x).dropna()
    fit = sm.OLS(x.values, np.ones(len(x))).fit(cov_type="HAC", cov_kwds={"maxlags": lags})
    return float(fit.tvalues[0])


def r(x, digits=2):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def priced_and_came(short, long, months):
    """Volatility priced for months 2..months against the VIX when those months came."""
    both = pd.concat([short, long], axis=1, keys=["short", "long"], sort=True).dropna()
    var_short, var_long = both["short"] ** 2, both["long"] ** 2
    priced = np.sqrt(((months * var_long - var_short) / (months - 1)).clip(lower=0))
    came = np.sqrt(sum(var_short.shift(-21 * k) for k in range(1, months)) / (months - 1))
    return pd.DataFrame({"now": both["short"], "long": both["long"], "priced": priced, "came": came, "inverted": both["short"] > both["long"]}).dropna()


def groups(test, lags):
    out = {}
    for name, flag in (("up", False), ("inverted", True)):
        g = test[test["inverted"] == flag]
        gap = g["came"] - g["priced"]
        out[name] = {"days": len(g), "now": g["now"].mean(), "priced": g["priced"].mean(), "came": g["came"].mean(),
                     "gap": gap.mean(), "t": t_value(gap, lags), "share_below": float((gap < 0).mean())}
    return out


def main():
    iv = cboe()
    vix = iv["1M"].dropna()
    vix3m = fetch("^VIX3M", "2006-07-17")
    spx = fetch("^GSPC", "1990-01-02")

    # 1. the VIX since 1990 and how fast it went back to its average
    weekly = vix.resample("W-FRI").last().dropna()
    average = float(vix.mean())
    # after each first close above 30, the trading days until the VIX is halfway back to its average
    above = vix > 30
    crossings = vix.index[above & ~above.shift(1, fill_value=False)]
    halfway, back_by = [], None
    for day in crossings:
        if back_by is not None and day < back_by:
            continue
        target = average + (vix.loc[day] - average) / 2
        later = vix.loc[day:][vix.loc[day:] <= target]
        if len(later):
            halfway.append((day, vix.index.get_loc(later.index[0]) - vix.index.get_loc(day)))
            back_by = later.index[0]
    halfway = pd.Series(dict(halfway))
    half_median = float(halfway.median())
    half_lehman = int(halfway.loc["2008-09-01":"2008-12-31"].iloc[0])

    # 2. the curve: calm against stress (S&P 500 at least 10% below its high), and the 3-month minus 1-month gap
    curve = pd.concat([iv["9D"], iv["1M"], vix3m.rename("3M"), iv["6M"], iv["1Y"]], axis=1, sort=True).dropna().loc["2011-01-01":END]
    drawdown = spx / spx.cummax() - 1
    stress_curve = drawdown.reindex(curve.index).ffill() <= -0.10
    calm_avg, stress_avg = curve[~stress_curve].mean(), curve[stress_curve].mean()

    pair = pd.concat([vix, vix3m], axis=1, keys=["1M", "3M"], sort=True).dropna().loc["2006-07-17":END]
    inverted = pair["1M"] > pair["3M"]
    stress = drawdown.reindex(pair.index).ffill() <= -0.10
    gap_weekly = (pair["3M"] - pair["1M"]).resample("W-FRI").last().dropna()

    # 3. what the curve priced and what came
    test3 = priced_and_came(pair["1M"], pair["3M"], 3)
    test6 = priced_and_came(vix.loc["2008-01-01":], iv["6M"].dropna(), 6)
    all3, all6 = groups(test3, 63), groups(test6, 126)
    early, late = groups(test3.loc[:"2009-12-31"], 63), groups(test3.loc["2010-01-01":], 63)
    lehman = groups(test3.loc["2008-09-15":"2009-06-30"], 63)["inverted"]

    # inverted days in spells: a gap of more than ten trading days starts a new one
    flags = pd.Series(inverted.values, pair.index)
    numbers, spell = [], 0
    previous = None
    for i, (day, flag) in enumerate(flags.items()):
        if flag:
            if previous is None or i - previous > 10:
                spell += 1
            previous = i
        numbers.append(spell if flag else 0)
    spell_of = pd.Series(numbers, pair.index)
    inv3 = test3[test3["inverted"]].assign(spell=spell_of.reindex(test3[test3["inverted"]].index))
    by_spell = inv3.assign(gap=inv3["came"] - inv3["priced"]).groupby("spell").agg(days=("gap", "size"), gap=("gap", "mean"))
    spells = len(by_spell)
    spells_below = int((by_spell["gap"] < 0).sum())
    longest5 = float(by_spell["days"].nlargest(5).sum() / by_spell["days"].sum())

    covid = pair.loc["2020-03-16"]
    report = {
        "vix_average": average, "vix_max": float(vix.max()), "vix_max_day": str(vix.idxmax().date()), "spikes": len(halfway), "half_median": half_median, "half_lehman": half_lehman,
        "spells_below": spells_below, "longest5_share": longest5, "lehman": lehman,
        "days": len(pair), "upward_share": float(1 - inverted.mean()), "inverted_in_stress": float(inverted[stress].mean()),
        "inverted_in_calm": float(inverted[~stress].mean()), "stress_share_of_inverted": float(stress[inverted].mean()), "spells": spells,
        "covid_1m": float(covid["1M"]), "covid_3m": float(covid["3M"]), "test3": all3, "test6": all6, "2006_2009": early, "2010_2025": late,
        "calm_curve": calm_avg.round(2).to_dict(), "stress_curve": stress_avg.round(2).to_dict(),
    }
    print(json.dumps(report, indent=1, default=str))

    labels = {"9D": "9 days", "1M": "1 month", "3M": "3 months", "6M": "6 months", "1Y": "1 year"}

    def test_bars(g, label=None):
        spec = {
            "type": "bar",
            "format": "number",
            "x": ["Upward curve", "Inverted curve"],
            "series": [
                {"name": "VIX on the day", "data": [r(g["up"]["now"], 1), r(g["inverted"]["now"], 1)]},
                {"name": "Priced for the months ahead", "data": [r(g["up"]["priced"], 1), r(g["inverted"]["priced"], 1)]},
                {"name": "VIX when they came", "data": [r(g["up"]["came"], 1), r(g["inverted"]["came"], 1)]},
            ],
        }
        if label:
            spec["label"] = label
        return spec

    charts = {
        "vts-vix": {
            "type": "line",
            "title": "The VIX, the S&P 500's implied volatility for the next 30 days",
            "subtitle": "Weekly closes, % a year, January 1990 to December 2025, with its average over the whole period",
            "source": SOURCE,
            "format": "number",
            "x": [d.strftime("%Y-%m-%d") for d in weekly.index],
            "series": [
                {"name": "VIX", "data": [r(v) for v in weekly]},
                {"name": "Average", "data": [r(average)] * len(weekly)},
            ],
            "markers": [{"x": "1998-10-09", "label": "LTCM"}, {"x": "2008-10-24", "label": "Lehman"}, {"x": "2020-03-20", "label": "Pandemic"}],
            "note": [
                f"The VIX is calculated by Cboe from the prices of S&P 500 options that expire in about 30 days. It averaged {average:.1f} from 1990 to 2025, and its highest close was {vix.max():.1f} on 16 March 2020.",
                f"How fast it returned: after each of the {len(halfway)} times the VIX first closed above 30, I counted the trading days until it was halfway back to its average. The median was {half_median:.1f} trading days; after the close above 30 on 15 September 2008, the day Lehman Brothers filed for bankruptcy, it took {half_lehman}.",
            ],
        },
        "vts-curve": {
            "type": "tabs",
            "title": "The S&P 500's implied volatility by time to expiry",
            "source": SOURCE_SPX,
            "tabs": [
                {
                    "label": "Calm and stress",
                    "type": "line",
                    "subtitle": "Average implied volatility, % a year, by time to expiry, January 2011 to December 2025",
                    "format": "number",
                    "x": [labels[c] for c in curve.columns],
                    "series": [
                        {"name": "Calm markets", "data": [r(v) for v in calm_avg]},
                        {"name": "S&P 500 in a correction", "data": [r(v) for v in stress_avg]},
                    ],
                },
                {
                    "label": "Three months minus one",
                    "type": "line",
                    "area": True,
                    "subtitle": "3-month index (VIX3M) minus the VIX, percentage points, weekly closes, July 2006 to December 2025",
                    "format": "number",
                    "x": [d.strftime("%Y-%m-%d") for d in gap_weekly.index],
                    "series": [{"name": "VIX3M minus VIX", "data": [r(v) for v in gap_weekly]}],
                    "markers": [{"x": "2008-10-24", "label": "Lehman"}, {"x": "2011-08-12", "label": "US downgrade"}, {"x": "2020-03-20", "label": "Pandemic"}, {"x": "2025-04-11", "label": "Tariffs"}],
                },
            ],
            "note": [
                f"Cboe's indices of S&P 500 implied volatility for 9 days, 30 days (the VIX), 3 months (VIX3M), 6 months and 1 year. The averages cover the days all five have, January 2011 to December 2025; a stress day is one with the S&P 500 at least 10% below its highest close so far ({stress_curve.mean() * 100:.0f}% of those days).",
                f"From July 2006 to December 2025 the 3-month index stood above the VIX on {report['upward_share'] * 100:.0f}% of days. The curve was inverted on {report['inverted_in_stress'] * 100:.0f}% of stress days and {report['inverted_in_calm'] * 100:.0f}% of other days; the {int(inverted.sum())} inverted days fell in separate spells, and a gap of more than ten trading days starts a new one.",
            ],
        },
        "vts-test": {
            "type": "tabs",
            "title": "Implied volatility priced by the curve against the VIX that followed",
            "source": SOURCE,
            "tabs": [
                dict(test_bars(all3, "Three-month curve"), subtitle="Average, % a year, for the second and third month, by the shape of the curve on the day, July 2006 to December 2025"),
                dict(test_bars(all6, "Six-month curve"), subtitle="Average, % a year, for the second to sixth month, by the shape of the curve on the day, January 2008 to December 2025"),
            ],
            "note": [
                "Priced for the months ahead: the volatility the curve implies for the second and third month, from the VIX (30 days) and the 3-month index: the square root of (3 x VIX3M squared minus VIX squared) / 2. The VIX when they came is the square root of the average of the squared VIX one and two months (21 and 42 trading days) later. The six-month tab does the same for months two to six with the 6-month index.",
                f"Upward curve, three months: the VIX came in {abs(all3['up']['gap']):.1f} points below what was priced, on {all3['up']['share_below'] * 100:.0f}% of days (t-value {all3['up']['t']:.1f}, with standard errors that allow for the overlapping days). Inverted curve: {abs(all3['inverted']['gap']):.1f} points below (t-value {all3['inverted']['t']:.1f}). Six months: {abs(all6['up']['gap']):.1f} points below on an upward curve (t-value {all6['up']['t']:.1f}), {abs(all6['inverted']['gap']):.1f} on an inverted one (t-value {all6['inverted']['t']:.1f}). A t-value below about 2 means the gap could simply be chance.",
            ],
        },
        "vts-periods": {
            "type": "bar",
            "title": "Implied volatility priced by an inverted curve against the VIX that followed, by period",
            "subtitle": "Days with the VIX above the 3-month index, average, % a year, for the second and third month",
            "source": SOURCE,
            "format": "number",
            "x": ["July 2006 to 2009", "2010 to 2025"],
            "series": [
                {"name": "VIX on the day", "data": [r(early["inverted"]["now"], 1), r(late["inverted"]["now"], 1)]},
                {"name": "Priced for the months ahead", "data": [r(early["inverted"]["priced"], 1), r(late["inverted"]["priced"], 1)]},
                {"name": "VIX when they came", "data": [r(early["inverted"]["came"], 1), r(late["inverted"]["came"], 1)]},
            ],
            "note": [
                f"The {all3['inverted']['days']} inverted days with two months of data after them fell in {spells} spells (a gap of more than ten trading days starts a new one), and the five longest hold {longest5 * 100:.0f}% of the days. In {spells_below} of the {spells} spells the VIX came in below what was priced on average. From 15 September 2008 to June 2009, after Lehman's collapse, the curve priced {lehman['priced']:.1f} on {lehman['days']} inverted days and the VIX came in at {lehman['came']:.1f}.",
                f"Inverted days: {early['inverted']['days']} from July 2006 to December 2009 and {late['inverted']['days']} from 2010 to 2025. In the first period the VIX came in {early['inverted']['gap']:.1f} points above what was priced (t-value {early['inverted']['t']:.1f}), in the second {abs(late['inverted']['gap']):.1f} points below (t-value {late['inverted']['t']:.1f}).",
                f"On days with an upward curve the VIX came in below what was priced in both periods: {abs(early['up']['gap']):.1f} points to 2009 (t-value {early['up']['t']:.1f}) and {abs(late['up']['gap']):.1f} from 2010 (t-value {late['up']['t']:.1f}).",
            ],
        },
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()

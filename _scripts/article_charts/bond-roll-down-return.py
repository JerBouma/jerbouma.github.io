"""The charts of /articles/bond-roll-down-return.

Writes assets/data/article-charts/bond-roll-down-return.json and nothing else:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bond-roll-down-return.py

The carry and roll-down by maturity come from FixedIncome.get_carry_and_roll_down on the US Treasury zero-coupon curve
(bootstrapped from the Treasury's par yields, from 1990). The test over six decades uses the Federal Reserve Board's
zero-coupon curve (Gürkaynak, Sack and Wright, from June 1961) and, for Germany, the Bundesbank's zero-coupon curve
(from August 1997), both from the Finance Toolkit. For every month a five-year zero-coupon bond is bought, held for a
year and sold as a four-year bond:

    promised = P(4, t) / P(5, t) - (1 + z(1, t))        the return over a one-year bond if the curve stays put
    earned   = P(4, t + 12) / P(5, t) - (1 + z(1, t))   the return over a one-year bond that the next year gave

with P(m, t) = (1 + z(m, t)) ** -m. The promise splits into the carry, z(5) - z(1), and the roll-down, the rest.
"""

import json
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import FixedIncome

warnings.filterwarnings("ignore")

SLUG = "bond-roll-down-return"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
FED = "Federal Reserve Board, The U.S. Treasury Yield Curve: 1961 to the Present (Gürkaynak, Sack and Wright); data to 31 December 2025"
TREASURY = "US Department of the Treasury, Daily Treasury Par Yield Curve Rates; data to 31 December 2025"
BUNDESBANK = "Deutsche Bundesbank, zero-coupon yields of German government securities; data to 31 December 2025"


def r(value, digits=5):
    return None if value is None or pd.isna(value) else round(float(value), digits)


def promised_and_earned(curve, maturity=5):
    """Promised and earned one-year excess return of a zero-coupon bond, by month of purchase."""
    price = lambda m: (1 + curve[f"{m}Y"]) ** (-m)  # noqa: E731
    one_year = 1 + curve["1Y"]
    frame = pd.DataFrame(
        {
            "promised": price(maturity - 1) / price(maturity) - one_year,
            "earned": price(maturity - 1).shift(-12) / price(maturity) - one_year,
            "carry": curve[f"{maturity}Y"] - curve["1Y"],
        }
    ).dropna()
    frame["roll"] = frame["promised"] - frame["carry"]
    frame["move"] = frame["earned"] - frame["promised"]
    return frame


def slope(frame):
    model = sm.OLS(frame["earned"], sm.add_constant(frame["promised"])).fit(cov_type="HAC", cov_kwds={"maxlags": 12})
    return model.params.iloc[1], model.tvalues.iloc[1], (model.params.iloc[1] - 1) / model.bse.iloc[1], model.rsquared


def fifths(frame):
    groups = pd.qcut(frame["promised"], 5, labels=False)
    return frame.groupby(groups)[["promised", "earned"]].mean()


def halves(frame):
    steep = frame["promised"] > frame["promised"].median()
    return frame[steep][["promised", "earned"]].mean(), frame[~steep][["promised", "earned"]].mean()


def main():
    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")
    fixedincome = FixedIncome(start_date="1961-01-01", end_date="2025-12-31", rounding=None, api_key=key)

    # 1. carry and roll-down by maturity on three dates
    carry_roll = fixedincome.get_carry_and_roll_down(
        countries="United States", period="monthly", horizon="1Y", maturities="2Y,3Y,5Y,7Y,10Y"
    )["United States"]
    carry_roll.index = carry_roll.index.astype(str)
    labels = ["2 years", "3 years", "5 years", "7 years", "10 years"]
    tabs = []
    for month, label in [("2010-12", "December 2010"), ("2023-06", "June 2023"), ("2025-12", "December 2025")]:
        row = carry_roll.loc[month]
        tabs.append(
            {
                "label": label,
                "type": "bar",
                "stack": True,
                "format": "percent",
                "xname": "Maturity of the bond",
                "x": labels,
                "series": [
                    {"name": "Carry", "data": [r(row["Carry"][m]) for m in ["2Y", "3Y", "5Y", "7Y", "10Y"]]},
                    {"name": "Roll-down", "data": [r(row["Roll-Down"][m]) for m in ["2Y", "3Y", "5Y", "7Y", "10Y"]]},
                ],
            }
        )
        print(month, (row["Total"] * 100).round(2).to_dict())
    charts = {
        "rdn-curve": {
            "type": "tabs",
            "title": "Carry and roll-down of US Treasuries if the curve stays the same",
            "subtitle": "Return over a one-year Treasury in the next year, zero-coupon bonds, at the end of the month",
            "source": TREASURY,
            "tabs": tabs,
            "note": [
                "Carry: the bond's own zero-coupon yield minus the one-year yield. Roll-down: the price gain or loss when, a year later, the bond is priced at the yield of a maturity one year shorter on the same curve. Together they are the return over a one-year Treasury that an unchanged curve gives, the bond carry of Koijen, Moskowitz, Pedersen and Vrugt (2018).",
                "The zero-coupon curve is bootstrapped from the Treasury's par yields. The two-year bond's carry and roll-down are equal by construction over a one-year horizon.",
            ],
        }
    }

    # 2. promised and earned by month of purchase, five-year bond, Federal Reserve curve
    fed = fixedincome.get_federal_reserve_yield_curve(period="monthly")
    fed.index = fed.index.astype(str)
    five = promised_and_earned(fed, 5)
    ten = promised_and_earned(fed, 10)
    print("five", five.index[0], five.index[-1], len(five), (five.mean() * 100).round(2).to_dict())
    print("ten", ten.index[0], ten.index[-1], len(ten), (ten.mean() * 100).round(2).to_dict())
    b, t, t1, r2 = slope(five)
    print("slope five %.2f t %.2f t(1) %.2f R2 %.3f" % (b, t, t1, r2))
    b10, t10, t110, r210 = slope(ten)
    print("slope ten %.2f t %.2f t(1) %.2f" % (b10, t10, t110))
    print("5Y yield first/last", fed["5Y"].iloc[0], fed["5Y"].iloc[-1])
    print("share earned < 0 overall %.2f" % (five["earned"] < 0).mean())
    worst = five["earned"].idxmin()
    print("worst", worst, five.loc[worst].round(4).to_dict())
    charts["rdn-history"] = {
        "type": "line",
        "title": "What a five-year Treasury promised and earned over a one-year Treasury",
        "subtitle": "Return over the one-year zero-coupon yield in the year after purchase, by month of purchase, June 1961 to December 2024",
        "source": FED,
        "format": "percent",
        "directLabels": False,
        "x": list(five.index),
        "series": [
            {"name": "Promised by the curve", "data": [r(v) for v in five["promised"]]},
            {"name": "Earned", "data": [r(v) for v in five["earned"]]},
        ],
        "markers": [{"x": "1980-03", "label": "Volcker's tightening"}, {"x": "2008-09", "label": "Lehman Brothers"}],
        "note": [
            "A five-year zero-coupon Treasury is bought at the end of each month, held for a year and sold as a four-year bond. Promised: the return over a one-year Treasury if the curve stays the same (carry plus roll-down). Earned: what the curve a year later gave. The last purchase is December 2024, sold in December 2025.",
            "Averages: promised %.1f%%, earned %.1f%% a year. A regression of earned on promised gives a slope of %.2f (Newey-West t-value %.1f against zero, %.1f against one, 12 lags, R-squared %.2f). The purchases overlap by 11 months, so the 763 months hold about 64 independent years." % (five["promised"].mean() * 100, five["earned"].mean() * 100, b, t, t1, r2),
        ],
    }

    # 3. fifths of months by the promise: five-year, ten-year and Germany
    germany = fixedincome.get_zero_coupon_curve(countries="Germany", period="monthly")["Germany"]
    germany.index = germany.index.astype(str)
    germany = germany.dropna(subset=["1Y", "4Y", "5Y"])
    de = promised_and_earned(germany, 5)
    bg, tg, t1g, _ = slope(de)
    print("germany", de.index[0], de.index[-1], len(de), (de.mean() * 100).round(2).to_dict(), "slope %.2f t %.2f" % (bg, tg))
    names = ["Flattest", "Second", "Middle", "Fourth", "Steepest"]
    fifth_tabs = []
    for label, frame, sub in [
        ("Five-year bond", five, "five-year US Treasury, months of purchase June 1961 to December 2024"),
        ("Ten-year bond", ten, "ten-year US Treasury, months of purchase August 1971 to December 2024"),
        ("Germany", de, "five-year German government bond, months of purchase August 1997 to December 2024"),
    ]:
        f = fifths(frame)
        print(label, (f * 100).round(2).T.values.tolist())
        top = frame[pd.qcut(frame["promised"], 5, labels=False) == 4]
        print("  top fifth earned<0 share %.2f" % (top["earned"] < 0).mean(), "years", sorted(set(i[:4] for i in top.index)))
        fifth_tabs.append(
            {
                "label": label,
                "type": "bar",
                "format": "percent",
                "subtitle": "Average return over the one-year zero-coupon yield in the year after purchase, months sorted into fifths by the promise, " + sub,
                "x": names,
                "series": [
                    {"name": "Promised by the curve", "data": [r(v) for v in f["promised"]]},
                    {"name": "Earned", "data": [r(v) for v in f["earned"]]},
                ],
            }
        )
    charts["rdn-fifths"] = {
        "type": "tabs",
        "title": "Promised and earned return by steepness of the curve",
        "source": FED + "; " + BUNDESBANK,
        "tabs": fifth_tabs,
        "note": [
            "Each month of purchase is put in one of five equal groups by what the curve promised, from the flattest or most inverted curves to the steepest. The groups are cut on the whole period, so no investor at the time knew where the boundaries lay.",
            "Without the purchases of 1991 to 1993 or of 2008 to 2010 the steepest fifth of the five-year bond still earned about 4%% a year over a one-year Treasury. For Germany the slope of earned on promised is %.2f (Newey-West t-value %.1f)." % (bg, tg),
        ],
    }
    for drop in [("1991", "1993"), ("2008", "2010")]:
        rest = five.drop(five.loc[drop[0]:drop[1] + "-12"].index)
        print("drop", drop, (fifths(rest) * 100).round(2)["earned"].tolist())

    # 4. the decomposition by era, and steep against flat before and after Fama and Bliss (1987)
    eras = [("1961 to 1980", "1961", "1980-12"), ("1981 to 2024", "1981", "2024-12"), ("1961 to 2024", "1961", "2024-12")]
    parts = {k: [] for k in ["carry", "roll", "move", "promised", "earned"]}
    for _, start, end in eras:
        d = five.loc[start:end]
        for k in parts:
            parts[k].append(r(d[k].mean()))
        print(start, end, (d[["carry", "roll", "move", "earned"]].mean() * 100).round(2).to_dict())
    pub = {"steep": [], "flat": []}
    for start, end in [("1961", "1986-12"), ("1987", "2024-12")]:
        d = five.loc[start:end]
        steep, flat = halves(d)
        pub["steep"].append(r(steep["earned"]))
        pub["flat"].append(r(flat["earned"]))
        bb, tt, _, _ = slope(d)
        dec = d[[i.endswith("-12") for i in d.index]]
        mm = sm.OLS(dec["earned"], sm.add_constant(dec["promised"])).fit()
        print(start, end, "steep", (steep * 100).round(2).to_dict(), "flat", (flat * 100).round(2).to_dict(),
              "slope %.2f t %.2f | December only %.2f t %.2f n %d" % (bb, tt, mm.params.iloc[1], mm.tvalues.iloc[1], len(dec)))
    charts["rdn-eras"] = {
        "type": "tabs",
        "title": "Where the return of a five-year Treasury came from",
        "source": FED,
        "tabs": [
            {
                "label": "Rates rising, then falling",
                "type": "bar",
                "format": "percent",
                "subtitle": "Average return over the one-year zero-coupon yield in the year after purchase, five-year US Treasury, by months of purchase",
                "x": [e[0] for e in eras],
                "series": [
                    {"name": "Promised by the curve", "data": parts["promised"]},
                    {"name": "Earned", "data": parts["earned"]},
                ],
            },
            {
                "label": "Before and after 1987",
                "type": "bar",
                "format": "percent",
                "subtitle": "Average return over the one-year zero-coupon yield in the year after purchase, five-year US Treasury, months with a curve steeper and flatter than the period's median",
                "x": ["1961 to 1986", "1987 to 2024"],
                "series": [
                    {"name": "Steeper half", "data": pub["steep"]},
                    {"name": "Flatter half", "data": pub["flat"]},
                ],
            },
        ],
        "note": [
            "Promised: carry plus roll-down at purchase (1961 to 1980: carry %.1f%%, roll-down %.1f%%; 1981 to 2024: %.1f%% and %.1f%%). The gap between earned and promised is the change in the curve: the four-year yield a year later against the four-year yield at purchase (%.1f%% a year in 1961 to 1980, %.1f%% in 1981 to 2024)." % (parts["carry"][0] * 100, parts["roll"][0] * 100, parts["carry"][1] * 100, parts["roll"][1] * 100, parts["move"][0] * 100, parts["move"][1] * 100),
            "Before and after 1987: Fama and Bliss published their test of forward rates in 1987. Each period is split at its own median promise. The years run by month of purchase; the last bond is sold in December 2025.",
        ],
    }

    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

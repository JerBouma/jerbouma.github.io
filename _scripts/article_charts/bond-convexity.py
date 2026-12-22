"""The charts of /articles/bond-convexity.

Writes assets/data/article-charts/bond-convexity.json and nothing else. The yields are the zero-coupon US Treasury
curve of the Federal Reserve Board (Gurkaynak, Sack and Wright), read through the Finance Toolkit
(`FixedIncome.get_federal_reserve_yield_curve`, annually compounded, the last day of every month). Bond prices,
durations and convexities use the Toolkit's bond formulas (`financetoolkit.fixedincome.bonds.bond_model`).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bond-convexity.py

The 30-year point of the curve starts in November 1985, so every test with it runs from December 1985 to December
2025 (481 months). The 10-year point starts in August 1971.
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "bond-convexity"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Federal Reserve Board, The U.S. Treasury Yield Curve: 1961 to the Present (Gurkaynak, Sack and Wright); data to 31 December 2025"


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def load_curve():
    from financetoolkit import FixedIncome

    fixedincome = FixedIncome(start_date="1971-01-01", end_date="2025-12-31")
    curve = fixedincome.get_federal_reserve_yield_curve(period="monthly", rounding=8).astype(float)
    curve.index = curve.index.astype(str)
    return curve


def y_at(row, years):
    known = row.dropna()
    return float(np.interp(years, [int(name[:-1]) for name in known.index], known.to_numpy()))


def price(y, years):
    return (1 + y) ** -years


def zero_months(curve, years, start):
    """Monthly return of a zero-coupon bond with `years` left, bought at the end of every month and sold a month later."""
    months = [m for m in curve.index if m >= start]
    rows = []
    for a, b in zip(months[:-1], months[1:]):
        before, after = curve.loc[a], curve.loc[b]
        y0 = y_at(before, years)
        dy = y_at(after, years) - y0
        rows.append(
            {
                "month": b,
                "start": y0,
                "change": dy,
                "return": price(y_at(after, years - 1 / 12), years - 1 / 12) / price(y0, years) - 1,
                # the price change from the move in its own yield alone, and the two estimates of it
                "move": price(y0 + dy, years) / price(y0, years) - 1,
                "duration": -years / (1 + y0) * dy,
                "convexity": 0.5 * years * (years + 1) / (1 + y0) ** 2 * dy**2,
            }
        )
    return pd.DataFrame(rows).set_index("month")


def barbell(curve, short, long, mid, start):
    """A barbell of two zero-coupon bonds against a bullet with the same duration, rebalanced every month.

    The gap between the two is split into what an unchanged curve gives (yield and roll-down), what a parallel move
    of the bullet's yield adds (convexity, since the durations match) and the rest (the change in the curve's shape)."""
    weight = (long - mid) / (long - short)
    months = [m for m in curve.index if m >= start]
    rows = []
    for a, b in zip(months[:-1], months[1:]):
        before, after = curve.loc[a], curve.loc[b]
        shift = y_at(after, mid) - y_at(before, mid)

        def leg(years):
            y0, left = y_at(before, years), years - 1 / 12
            same = price(y_at(before, left), left) / price(y0, years) - 1
            parallel = price(y_at(before, left) + shift, left) / price(y0, years) - 1
            actual = price(y_at(after, left), left) / price(y0, years) - 1
            # the yield alone: a month of the bond's own yield, without the roll-down along the curve
            income = (1 + y0) ** (1 / 12) - 1
            return np.array([same, parallel, actual, income])

        bar = weight * leg(short) + (1 - weight) * leg(long)
        bul = leg(mid)
        rows.append(
            {
                "month": b,
                "barbell": bar[2],
                "bullet": bul[2],
                "carry": bar[0] - bul[0],
                "yield": bar[3] - bul[3],
                "roll-down": (bar[0] - bar[3]) - (bul[0] - bul[3]),
                "convexity": (bar[1] - bar[0]) - (bul[1] - bul[0]),
                "shape": (bar[2] - bar[1]) - (bul[2] - bul[1]),
                "yield gap": weight * y_at(before, short) + (1 - weight) * y_at(before, long) - y_at(before, mid),
            }
        )
    frame = pd.DataFrame(rows).set_index("month")
    frame["gap"] = frame["barbell"] - frame["bullet"]
    return frame


def summary(frame):
    n = len(frame) / 12
    grow = lambda s: (1 + s).prod() ** (1 / n) - 1  # noqa: E731
    return {
        "months": len(frame),
        "first": frame.index[0],
        "barbell": grow(frame["barbell"]),
        "bullet": grow(frame["bullet"]),
        "compounded gap": grow(frame["barbell"]) - grow(frame["bullet"]),
        "carry": frame["carry"].mean() * 12,
        "yield": frame["yield"].mean() * 12,
        "roll-down": frame["roll-down"].mean() * 12,
        "convexity": frame["convexity"].mean() * 12,
        "shape": frame["shape"].mean() * 12,
        "mean gap": frame["gap"].mean() * 12,
        "t": frame["gap"].mean() / frame["gap"].std() * np.sqrt(len(frame)),
        "yield gap": frame["yield gap"].mean(),
        "vol barbell": frame["barbell"].std() * np.sqrt(12),
        "vol bullet": frame["bullet"].std() * np.sqrt(12),
    }


def main():
    from financetoolkit.fixedincome.bonds import bond_model

    curve = load_curve()
    charts, stats = {}, {}

    # 1. Price against yield for a 30-year bond at a yield of 5%: the real price change and the duration estimate
    moves = np.round(np.arange(-3, 3.01, 0.25), 2)
    tabs = []
    for label, coupon, frequency in (("Zero-coupon bond", 0.0, 2), ("Bond with a 5% coupon", 0.05, 2)):
        base = bond_model.get_bond_price(100, coupon, 30, 0.05, frequency)
        modified = bond_model.get_modified_duration(100, coupon, 30, 0.05, frequency)
        real = [bond_model.get_bond_price(100, coupon, 30, 0.05 + m / 100, frequency) / base - 1 for m in moves]
        line = [-modified * m / 100 for m in moves]
        stats[label] = {
            "modified duration": modified,
            "convexity": bond_model.get_convexity(100, coupon, 30, 0.05, frequency),
            "-1 pt": real[list(moves).index(-1.0)],
            "+1 pt": real[list(moves).index(1.0)],
            "-2 pt": real[list(moves).index(-2.0)],
            "+2 pt": real[list(moves).index(2.0)],
        }
        tabs.append(
            {
                "label": label,
                "type": "line",
                "x": [f"{m:+.2f}".replace("+0.00", "0") for m in moves],
                "xname": "Change in yield (percentage points)",
                "format": "percent",
                "series": [
                    {"name": "Price change", "data": [r(v) for v in real]},
                    {"name": "Duration estimate", "data": [r(v) for v in line]},
                ],
            }
        )
    charts["cvx-curve"] = {
        "type": "tabs",
        "title": "Price change of a 30-year US Treasury bond for a change in its yield",
        "subtitle": "Price change in % for an immediate move in the yield, starting from a yield of 5%",
        "source": "Calculated with the standard bond price formula",
        "note": [
            "The duration estimate is the modified duration times the change in yield, a straight line. The zero-coupon bond has a modified duration of 29.3 and a convexity of 871, the bond with a 5% coupon 15.5 and 352.",
            "Both bonds are priced with yields compounded twice a year, the market convention for US Treasuries, and the coupon is paid twice a year.",
        ],
        "tabs": tabs,
    }

    # 2. Every month of the 30-year zero-coupon bond, December 1985 to December 2025
    z30 = zero_months(curve, 30, "1985-11")
    falls, rises = z30[z30["change"] <= -0.005], z30[z30["change"] >= 0.005]
    stats["30-year months"] = {
        "months": len(z30),
        "falls >= 0.5 pt": len(falls),
        "falls avg change": falls["change"].mean(),
        "falls avg move": falls["move"].mean(),
        "falls avg duration": falls["duration"].mean(),
        "rises >= 0.5 pt": len(rises),
        "rises avg change": rises["change"].mean(),
        "rises avg move": rises["move"].mean(),
        "rises avg duration": rises["duration"].mean(),
        "share explained by duration": 1 - (z30["move"] - z30["duration"]).var() / z30["move"].var(),
        "share explained with convexity": 1 - (z30["move"] - z30["duration"] - z30["convexity"]).var() / z30["move"].var(),
        "2008-11": z30.loc["2008-11", ["change", "return", "move", "duration"]].to_dict(),
        "2009-01": z30.loc["2009-01", ["change", "return", "move", "duration"]].to_dict(),
        "average yield": z30["start"].mean(),
    }
    points = []
    for month, row in z30.iterrows():
        points.append({"name": pd.Timestamp(month).strftime("%B %Y"), "x": r(row["change"] * 100, 3), "y": r(row["return"], 4)})
    highlight = [i for i, p in enumerate(points) if p["name"] in ("November 2008", "January 2009")]
    slope = 30 / (1 + z30["start"].mean())
    charts["cvx-months"] = {
        "type": "scatter",
        "title": "Monthly return of a 30-year zero-coupon US Treasury against the change in its yield",
        "subtitle": "Return in the month in %, change in the 30-year zero-coupon yield in percentage points, December 1985 to December 2025",
        "source": SOURCE,
        "xname": "Change in yield (points)",
        "yname": "Return",
        "xformat": "number",
        "yformat": "percent",
        "labels": False,
        "points": points,
        "highlight": highlight,
        "curve": [[x, r(-slope * x / 100)] for x in (-1.6, 1.0)],
        "note": [
            "Each point is one month: a zero-coupon bond with 30 years left, bought at the end of the month and sold a month later at the yield for 29 years and 11 months. The line is the duration estimate at the average yield of the period, 5.4%. November 2008 and January 2009 are in orange.",
            "In the 17 months in which the yield fell by half a point or more, the move in the yield raised the price by 23.7% on average, against 21.0% by duration alone. In the 13 months with a rise of that size it cut the price by 16.7%, against 18.4% by duration alone.",
        ],
    }

    # 3. Convexity gain per calendar year: half the convexity times the squared monthly change in yield, summed
    z10 = zero_months(curve, 10, "1985-11")
    years = sorted(set(m[:4] for m in z30.index))
    by_year = {
        "30-year": z30.groupby(z30.index.str[:4])["convexity"].sum(),
        "10-year": z10.groupby(z10.index.str[:4])["convexity"].sum(),
    }
    years = [y for y in years if y >= "1986"]
    z30_from_1990 = z30.loc["1990-01":]
    stats["convexity per year"] = {
        "30-year mean 1986-2025": by_year["30-year"].loc["1986":].mean(),
        "30-year median": by_year["30-year"].loc["1986":].median(),
        "30-year mean 1990-2025": z30_from_1990["convexity"].mean() * 12,
        "10-year mean": by_year["10-year"].loc["1986":].mean(),
        "largest": by_year["30-year"].loc["1986":].nlargest(6).to_dict(),
        "smallest": by_year["30-year"].loc["1986":].nsmallest(4).to_dict(),
        "yield move vol": z30["change"].std() * np.sqrt(12),
    }
    charts["cvx-years"] = {
        "type": "bar",
        "title": "Gain from convexity per year for zero-coupon US Treasuries",
        "subtitle": "Half the convexity times the squared monthly change in yield, summed per calendar year, in %, 1986 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": years,
        "series": [{"name": name, "data": [r(by_year[name].get(y)) for y in years]} for name in ("30-year", "10-year")],
        "note": [
            "The gain is the part of the price change that duration leaves out, measured month by month. It grows with the square of the move in yields, so a year of large moves counts far more than a calm one.",
            "The 30-year point of the curve starts in November 1985. In December 1987 and January 1988 the fitted 30-year yield fell more than twice as much as the 20-year yield, which makes 1987 and 1988 likely too high. The large moves of early 1986, when yields fell along the whole curve, look real.",
        ],
    }

    # 4. Forward rates: the one-year rate that the curve fixes for each year ahead, averaged over the months
    sample = curve.loc["1985-12":"2025-12"]
    forwards = {}
    for n in range(1, 30):
        forwards[n + 1] = (((1 + sample[f"{n + 1}Y"]) ** (n + 1) / (1 + sample[f"{n}Y"]) ** n) - 1).mean()
    zero = sample.mean()
    ten_twenty = (((1 + sample["20Y"]) ** 20 / (1 + sample["10Y"]) ** 10) ** (1 / 10) - 1)
    twenty_thirty = (((1 + sample["30Y"]) ** 30 / (1 + sample["20Y"]) ** 20) ** (1 / 10) - 1)
    stats["forwards"] = {
        "peak year": max(forwards, key=forwards.get),
        "peak": max(forwards.values()),
        "year 30": forwards[30],
        "10-20 avg": ten_twenty.mean(),
        "20-30 avg": twenty_thirty.mean(),
        "20-30 below 10-20 share": (twenty_thirty < ten_twenty).mean(),
        "zero 20Y": zero["20Y"],
        "zero 30Y": zero["30Y"],
        "30Y below 20Y share": (sample["30Y"] < sample["20Y"]).mean(),
    }
    x = list(range(2, 31))
    charts["cvx-forward"] = {
        "type": "line",
        "title": "Average zero-coupon yields and one-year forward rates of US Treasuries by maturity",
        "subtitle": "In %, average of the month-end curves from December 1985 to December 2025",
        "source": SOURCE,
        "format": "percent",
        "xname": "Years ahead",
        "x": [str(n) for n in x],
        "series": [
            {"name": "Zero-coupon yield", "data": [r(zero[f"{n}Y"]) for n in x]},
            {"name": "Forward rate", "data": [r(forwards[n]) for n in x]},
        ],
        "note": [
            "The forward rate for a year is the one-year rate that the curve fixes for that year: the gain from holding the zero-coupon bond of n years over that of n - 1 years. It is the average of 481 month-end curves.",
            "The forward rate for the years 20 to 30 was below that for the years 10 to 20 in 64% of the months, by 0.44 percentage points on average.",
        ],
    }

    # 5. Barbell (2-year and 30-year) against a bullet (10-year) with the same duration
    main_test = barbell(curve, 2, 30, 10, "1985-11")
    stats["barbell 2+30 vs 10"] = summary(main_test)
    stats["barbell 2+30 vs 10 from 1990"] = summary(main_test.loc["1990-01":])
    stats["barbell 1+10 vs 5"] = summary(barbell(curve, 1, 10, 5, "1971-08"))
    stats["barbell 2+20 vs 7"] = summary(barbell(curve, 2, 20, 7, "1981-07"))
    yearly = main_test.groupby(main_test.index.str[:4])[["carry", "convexity", "shape", "gap"]].apply(lambda f: (1 + f).prod() - 1)
    yearly = yearly.loc["1986":]
    stats["barbell years"] = {
        "years": len(yearly),
        "barbell ahead": int((yearly["gap"] > 0).sum()),
        "shape larger than convexity": int((yearly["shape"].abs() > yearly["convexity"].abs()).sum()),
        "best convexity years": yearly["convexity"].nlargest(4).to_dict(),
        "2008": yearly.loc["2008"].to_dict(),
        "2022": yearly.loc["2022"].to_dict(),
        "2009": yearly.loc["2009"].to_dict(),
    }
    wealth = pd.DataFrame({"Barbell": (1 + main_test["barbell"]).cumprod(), "Bullet": (1 + main_test["bullet"]).cumprod()})
    wealth = wealth[wealth.index.str.endswith("-12")].loc["1986-12":]
    start = pd.DataFrame({"Barbell": [1.0], "Bullet": [1.0]}, index=["1985-11"])
    wealth = pd.concat([start, wealth])
    stats["wealth end"] = wealth.iloc[-1].to_dict()
    yx = list(yearly.index)
    charts["cvx-barbell"] = {
        "type": "tabs",
        "title": "Barbell of 2-year and 30-year zero-coupon US Treasuries against a 10-year bullet with the same duration",
        "subtitle": "Monthly rebalanced, December 1985 to December 2025",
        "source": SOURCE,
        "note": [
            "The barbell holds 71% in a 2-year and 29% in a 30-year zero-coupon bond, which gives it the duration of the 10-year bullet at the start of every month. Its convexity is about two and a half times that of the bullet. No costs.",
            "Over the 40 years the barbell was a little less volatile than the bullet (8.8% against 9.7% a year), so part of the gap is less exposure to the fall in yields. The gap per month is too small and too noisy to rule out chance (t-value -1.1).",
            "Convexity is what the barbell gained over the bullet from the parallel move of the 10-year yield. Yield is a month of each bond's own yield, and roll-down the rest of what an unchanged curve would have given. The change in the shape of the curve is what is left.",
        ],
        "tabs": [
            {
                "label": "Growth of $1",
                "type": "line",
                "format": "number",
                "x": list(wealth.index.str[:4]),
                "series": [
                    {"name": "Barbell", "data": [r(v, 3) for v in wealth["Barbell"]]},
                    {"name": "Bullet", "data": [r(v, 3) for v in wealth["Bullet"]]},
                ],
            },
            {
                "label": "Gap per year",
                "type": "bar",
                "format": "percent",
                "x": yx,
                "series": [
                    {"name": "Barbell minus bullet", "data": [r(v) for v in yearly["gap"]]},
                    {"name": "From convexity", "data": [r(v) for v in yearly["convexity"]]},
                ],
            },
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")) + "\n")
    print(json.dumps(stats, indent=1, default=lambda v: round(float(v), 5)))


if __name__ == "__main__":
    main()

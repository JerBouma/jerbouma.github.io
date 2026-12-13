"""The charts of /articles/bond-duration-losses-2022.

Writes assets/data/article-charts/bond-duration-losses-2022.json and nothing else, and prints the
numbers the text uses.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bond-duration-losses-2022.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "bond-duration-losses-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SHILLER = "Robert Shiller, U.S. Stock Markets 1871-Present and CAPE Ratio, data to 31 December 2025"
BOND = (
    "The bond is a 10-year bond bought at par at the average yield of December, held for a year and sold at the average yield "
    "of the next December with nine years left. Coupons are paid twice a year. No costs or taxes."
)


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def one_year(start: float, end: float, years: int = 10) -> float:
    """The return on a bond bought at par at the yield `start` and sold a year later at the yield `end`."""
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, years - 1, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


def modified(level: float, years: int = 10) -> float:
    return bond_model.get_modified_duration(100, level, years, level, 2)


def charts():
    out, facts = {}, {}
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
    shiller.index = shiller.index.astype(str)
    december = shiller[shiller.index.str.endswith("-12")]
    december.index = december.index.str[:4]
    level, prices = december["Long Interest Rate"], december["Consumer Price Index"]

    years = pd.DataFrame({"start": level.shift(1), "end": level}).dropna()
    years["change"] = years["end"] - years["start"]
    years["duration"] = [modified(v) for v in years["start"]]
    years["return"] = [one_year(a, b) for a, b in zip(years["start"], years["end"])]
    years["income"] = years["start"]
    years["price"] = years["return"] - years["income"]
    years["real"] = (1 + years["return"]) / (prices / prices.shift(1)).loc[years.index] - 1
    years["rule"] = years["start"] - years["duration"] * years["change"]
    monthly = (shiller["Price"] + shiller["Dividend"] / 12) / shiller["Price"].shift(1)
    shares = (monthly.groupby(monthly.index.str[:4]).prod() - 1).loc["1872":]
    facts["years"] = {
        "n": len(years), "worst": years["return"].nsmallest(5).round(4).to_dict(), "real worst": years["real"].nsmallest(5).round(4).to_dict(),
        "negative": int((years["return"] < 0).sum()), "shares below": int((shares < years["return"]["2022"]).sum()), "shares worst": shares.nsmallest(3).round(3).to_dict(),
        "rule r2": years["rule"].corr(years["return"]) ** 2, "rule miss": (years["rule"] - years["return"]).abs().mean(), "average": years["return"].mean(),
    }
    labels = list(years.index)
    out["dur-years"] = {
        "type": "tabs", "title": "Yearly returns on a 10-year US government bond",
        "subtitle": "Total return per calendar year with coupons included, 1872 to 2025, before and after inflation",
        "note": [
            BOND,
            "Before 1953 the yield is that of long government bonds and is known once a year, with the months in between filled in on a straight line. That smooths the early years. For 2022 the yields of the last trading days give a loss of 16.2%, where the monthly averages give 14.9%.",
        ],
        "source": SHILLER,
        "tabs": [
            {"type": "bar", "label": "Before inflation", "title": "Return per year", "x": labels, "format": "percent", "cards": False, "series": [{"name": "10-year bond", "data": values(years["return"])}]},
            {"type": "bar", "label": "After inflation", "title": "Return per year after inflation", "x": labels, "format": "percent", "cards": False, "series": [{"name": "10-year bond after inflation", "data": values(years["real"])}]},
        ],
    }

    # 2. real Treasuries in 2022: duration alone, with convexity and what happened
    fixedincome = FixedIncome(start_date="2021-01-01", end_date="2025-12-31")
    bonds = fixedincome.get_taylor_price_change(date="2022-12-30", from_date="2021-12-31", rounding=8)
    duration = fixedincome.get_duration(date="2021-12-31", bonds=list(bonds.index), rounding=8)
    column = [c for c in duration.columns if "uration" in c][0]
    bonds["duration"] = duration[column].astype(float)
    numbers = bonds[["Coupon", "From Price", "Price", "Yield Change", "Price Change", "Realised Price Change", "duration"]].astype(float)
    numbers["maturity"] = bonds["Maturity"].astype(str)
    numbers = numbers.sort_values("maturity")
    numbers["alone"] = -numbers["duration"] * numbers["Yield Change"]
    facts["bonds"] = numbers.round(4).to_dict("index")
    last = numbers.iloc[-1]
    out["dur-bonds"] = {
        "type": "bar", "title": "Estimated and realised price changes of US Treasuries",
        "subtitle": "Change in price from 31 December 2021 to 30 December 2022, coupons not included, per Treasury by the year in which it is repaid",
        "x": [m[:4] for m in numbers["maturity"]], "xname": "Year of repayment", "format": "percent", "cards": False,
        "series": [
            {"name": "Duration", "data": values(numbers["alone"])},
            {"name": "With convexity", "data": values(numbers["Price Change"])},
            {"name": "Realised", "data": values(numbers["Realised Price Change"])},
        ],
        "note": [
            f"The modified durations at the start run from {numbers['duration'].iloc[0]:.1f} to {last['duration']:.1f}, and each bond has its own rise in yield, from {numbers['Yield Change'].max() * 100:.1f} points for the shortest to {numbers['Yield Change'].min() * 100:.1f} for the longest.",
            "The estimates hold the maturity still. In reality each bond was a year closer to its repayment by the end, which helped the short ones most. The 20- and 30-year bonds had little of that help, and the 30-year bond lost slightly more than the second estimate.",
        ],
        "source": "US Department of the Treasury, FedInvest prices, data of 31 December 2021 and 30 December 2022",
    }

    # 3. the years with the largest rise in the yield
    rises = years.nlargest(6, "change").sort_index()
    facts["rises"] = rises.round(4).to_dict("index")
    facts["swap"] = {"rise of 2022 from the yield of 1979": one_year(level["1979"], level["1979"] + years["change"]["2022"]),
                     "rise of 1980 from the yield of 2021": one_year(level["2021"], level["2021"] + years["change"]["1980"])}
    out["dur-rises"] = {
        "type": "bar", "title": "Income and price change in the six years with the largest rise in yields",
        "subtitle": "Parts of the calendar-year return on a 10-year US government bond, by year",
        "x": list(rises.index), "format": "percent", "cards": False, "stack": True,
        "series": [{"name": "Yield at the start", "data": values(rises["income"])}, {"name": "Change in price", "data": values(rises["price"])}],
        "note": [
            "The rise in the yield was " + ", ".join(f"{r['change'] * 100:.2f} points in {y}" for y, r in rises.iterrows()) + ". These are the six largest of the 154 years.",
            "The change in price includes a small amount earned on the first coupon of the year.",
        ],
        "source": SHILLER,
    }

    # 4. the rise in yields that takes away a year of income
    curve = pd.DataFrame({"duration": [modified(v) for v in level]}, index=level.index)
    curve["room"] = level / curve["duration"]
    facts["room"] = {y: [round(level[y], 4), round(curve["duration"][y], 2), round(curve["room"][y] * 100, 3)] for y in ("1940", "1979", "1981", "2000", "2011", "2012", "2019", "2020", "2021", "2022", "2025")}
    facts["room low high"] = [curve["room"].idxmin(), curve["room"].idxmax(), curve["room"].median() * 100, curve["duration"].idxmax(), curve["duration"].idxmin(), curve["room"].loc[:"2010"].idxmin(), curve["room"].loc[:"2010"].min() * 100]
    out["dur-room"] = {
        "type": "tabs", "title": "Rise in yields that takes away a year of income, and duration",
        "subtitle": "10-year US government bond bought at par in December, 1871 to 2025",
        "note": [
            "The rise is the yield divided by the modified duration. A rise of that size over a year brings the return to about zero. It leaves out convexity and the year that passes, so the true figure is slightly higher.",
            f"The middle value over all years is {curve['room'].median() * 100:.2f} percentage points.",
        ],
        "source": SHILLER,
        "tabs": [
            {"type": "line", "label": "Rise that takes away the income", "title": "Rise in the yield that takes away a year of income, percentage points", "x": list(curve.index), "format": "ratio", "series": [{"name": "Percentage points", "data": values(curve["room"] * 100, 3), "area": True}]},
            {"type": "line", "label": "Duration", "title": "Modified duration", "x": list(curve.index), "format": "number", "series": [{"name": "Modified duration", "data": values(curve["duration"], 2)}]},
        ],
    }

    # 5. other countries with at least fifty yearly returns by 2022
    world = FixedIncome(start_date="1950-01-01", end_date="2025-12-31").get_government_bond_yield(period="monthly", rounding=8).astype(float)
    world.index = world.index.astype(str)
    world = world[world.index.str.endswith("-12")].drop(columns=["Euro Area", "EA20"], errors="ignore")
    world.index = world.index.str[:4]
    rows = {}
    for country in world:
        y = world[country].dropna()
        pairs = [(str(int(k) - 1), k) for k in y.index if str(int(k) - 1) in y.index]
        r = pd.Series({k: one_year(y[a], y[k]) for a, k in pairs})
        if "2022" in r.index and len(r.loc[:"2022"]) >= 50:
            before = r.drop("2022")
            rows[country] = {"2022": r["2022"], "other": before.min(), "year": before.idxmin(), "first": r.index[0], "start": y["2021"], "change": y["2022"] - y["2021"]}
    world = pd.DataFrame(rows).T.sort_values("2022")
    facts["countries"] = world.to_dict("index")
    out["dur-countries"] = {
        "type": "bar", "title": "Yearly loss on 10-year government bonds by country",
        "subtitle": "Total return in 2022 and in the worst other calendar year, local currency, coupons included, twelve countries with at least fifty years of yields by 2022",
        "x": list(world.index), "format": "percent", "cards": False,
        "series": [{"name": "2022", "data": values(world["2022"])}, {"name": "Worst other year", "data": values(world["other"])}],
        "note": [
            "The worst other year is " + ", ".join(f"{r['year']} in {'the ' if c in ('Netherlands', 'United States', 'United Kingdom') else ''}{c}" for c, r in world.iterrows()) + ". The yields start between " + f"{int(world['first'].min()) - 1} and {int(world['first'].max()) - 1}.",
            "The same bond as for the United States: bought at par at the average yield of December and sold a year later with nine years left.",
        ],
        "source": "OECD, Long-term interest rates, data to 31 December 2025",
    }

    # 6. the same bond kept for one to ten years, against the yield at which it was bought
    zero = FixedIncome(start_date="1971-08-01", end_date="2025-12-31").get_federal_reserve_yield_curve(period="monthly", rounding=8).astype(float)
    zero.index = zero.index.astype(str)
    ends = list(zero.index)

    def discount(row: pd.Series, times: np.ndarray) -> np.ndarray:
        known = row.dropna()
        return (1 + np.interp(times, [int(c[:-1]) for c in known.index], known.to_numpy())) ** -times

    paths, coupons, macaulay = {}, {}, {}
    for i, month in enumerate(ends):
        times = np.arange(1, 21) / 2
        factor = discount(zero.loc[month], times)
        coupon = (1 - factor[-1]) / factor.sum()
        flows = np.full(20, coupon)
        flows[-1] += 1
        coupons[month], macaulay[month] = 2 * coupon, (flows * factor * times).sum()
        units, path = 1.0, {}
        for half in range(1, 21):
            if i + 6 * half >= len(ends):
                break
            left = np.arange(1, 21 - half) / 2
            later = discount(zero.loc[ends[i + 6 * half]], left) if len(left) else np.array([])
            price = coupon * later.sum() + later[-1] if len(left) else 1.0
            units *= 1 + coupon / price
            if half % 2 == 0:
                path[half // 2] = units * price
        paths[month] = path
    paths, coupons, macaulay = pd.DataFrame(paths).T, pd.Series(coupons), pd.Series(macaulay)
    bought = paths.loc[:"2015-12"]
    earned = pd.DataFrame({k: 2 * (bought[k] ** (1 / (2 * k)) - 1) for k in range(1, 11)})
    miss = earned.sub(coupons.loc[bought.index], axis=0)
    facts["hold"] = {"n": len(bought), "first": bought.index[0], "miss": miss.abs().mean().round(4).to_dict(), "worst": miss.abs().max().round(4).to_dict(), "macaulay": macaulay.loc[bought.index].agg(["mean", "min", "max"]).round(2).to_dict(),
                     "2021": [coupons["2021-12"], macaulay["2021-12"], paths.loc["2021-12"].dropna().round(4).to_dict()]}
    out["dur-hold"] = {
        "type": "bar", "title": "Difference between the yield at purchase and the return earned",
        "subtitle": f"Average absolute difference in percentage points a year, by years held, {len(bought)} monthly purchases of a 10-year Treasury, August 1971 to December 2015",
        "x": [f"{k}" for k in range(1, 11)], "xname": "Years held", "format": "number", "cards": False,
        "series": [{"name": "Percentage points a year", "data": values(miss.abs().mean() * 100, 2)}],
        "note": [
            "Each bond is bought at par. Its coupons go into more of the same bond, and it is sold after the number of years shown. Prices come from the zero-coupon curve of the Federal Reserve Board at the end of each month.",
            f"The average Macaulay duration at purchase is {macaulay.loc[bought.index].mean():.1f} years, between {macaulay.loc[bought.index].min():.1f} and {macaulay.loc[bought.index].max():.1f}. The purchases overlap, so the 533 hold only a handful of separate periods.",
        ],
        "source": "Federal Reserve Board, Gürkaynak-Sack-Wright nominal yield curve, data to 31 December 2025",
    }

    # checks for the section on where duration misleads
    rose = (prices["1981"] / prices["1971"]) ** 0.1 - 1
    earned_1971 = paths.loc["1971-12", 10] ** 0.1 - 1
    facts["bond of December 1971"] = [earned_1971, rose, (1 + earned_1971) / (1 + rose) - 1]
    treasury = FixedIncome(start_date="2021-12-01", end_date="2022-12-31").get_treasury_rates(rounding=8)
    treasury.index = treasury.index.astype(str)
    facts["shift"] = (treasury.loc["2022-12-30"] - treasury.loc["2021-12-31"]).astype(float).round(4).to_dict()
    facts["year end"] = {n: one_year(float(treasury.loc["2021-12-31", c]), float(treasury.loc["2022-12-30", c]), n) for n, c in ((2, "2 Year"), (10, "10 Year"), (30, "30 Year"))}
    tenors = {2: "2 Year", 3: "3 Year", 5: "5 Year", 7: "7 Year", 10: "10 Year", 20: "20 Year", 30: "30 Year"}
    a, b = (treasury.loc[day, list(tenors.values())].astype(float) for day in ("2021-12-31", "2022-12-30"))
    single = {k / 2: (one_year(np.interp(k / 2, list(tenors), a), np.interp(k / 2, list(tenors), b), k / 2), modified(np.interp(k / 2, list(tenors), a), k / 2)) for k in range(4, 61)}
    both = [(single[2][i] + single[30][i]) / 2 for i in (0, 1)]
    match = min(single, key=lambda n: abs(single[n][1] - both[1]))
    facts["two against one"] = {"2 and 30 years": both, "one bond": [match, *single[match]]}
    facts["repeat of 2022 from December 2025"] = one_year(level["2025"], level["2025"] + years["change"]["2022"])
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for key, fact in facts.items():
        print(key, json.dumps(fact, default=lambda v: v.item() if hasattr(v, "item") else str(v)))
    for key in data:
        print(key, data[key]["note"])

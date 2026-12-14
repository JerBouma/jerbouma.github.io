"""The charts of /articles/bond-market-crash-1994.

Writes assets/data/article-charts/bond-market-crash-1994.json and nothing else.
No key needed: the yields come from the US Treasury and the policy rate from the BIS,
both through the Finance Toolkit.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bond-market-crash-1994.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics, FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "bond-market-crash-1994"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

TREASURY_SOURCE = "US Department of the Treasury, daily par yield curve rates"
BIS_SOURCE = "Bank for International Settlements, central bank policy rates"

MATURITIES = {"3 Month": 0.25, "6 Month": 0.5, "1 Year": 1, "2 Year": 2, "3 Year": 3, "5 Year": 5, "7 Year": 7, "10 Year": 10, "20 Year": 20, "30 Year": 30}


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def total_return(yields, start, years, end) -> pd.Series:
    """The return, coupons included, on a bond bought at par on `start` with `years` to maturity."""
    coupon = yields.loc[start, f"{years} Year"]
    result = {}
    for day in yields.loc[start:end].index:
        elapsed = (pd.Timestamp(day) - pd.Timestamp(start)).days / 365.25
        remaining = years - elapsed
        curve = yields.loc[day, list(MATURITIES)].dropna()
        # the yield for the bond's remaining life, between the two nearest maturities of that day
        bond_yield = np.interp(remaining, [MATURITIES[name] for name in curve.index], curve.to_numpy(dtype=float))
        price = bond_model.get_bond_price(100, coupon, remaining, bond_yield, 2)
        accrued = bond_model.get_accrued_interest(100, coupon, remaining, 2)
        coupons_paid = int(elapsed * 2 + 1e-9) * coupon * 100 / 2
        result[day] = (price + accrued + coupons_paid) / 100 - 1
    return pd.Series(result)


def charts() -> dict:
    out = {}
    fixedincome = FixedIncome(start_date="1990-01-01", end_date="2022-12-31")
    yields = fixedincome.get_treasury_rates()
    yields.index = yields.index.astype(str)

    economics = Economics(start_date="1990-01-01", end_date="2022-12-31")
    policy = economics.get_central_bank_policy_rate(period="daily", rounding=5)["United States"].dropna()
    policy.index = policy.index.astype(str)
    policy = policy.reindex(yields.index).ffill()

    window = yields.loc["1993-01-01":"1995-12-31"]
    # the same yields to December 2025, the last reading of each month
    later = FixedIncome(start_date="1990-01-01", end_date="2025-12-31").get_treasury_rates()
    later.index = later.index.astype(str)
    later = later.loc["1993-01-01":"2025-12-31", ["2 Year", "10 Year", "30 Year"]]
    month_ends = later.groupby(later.index.str[:7]).last()
    names = {"30 Year": "30-year", "10 Year": "10-year", "2 Year": "2-year"}
    out["b94-yields"] = {
        "type": "tabs",
        "title": "US Treasury yields",
        "subtitle": "Par yields on US Treasury securities with 2, 10 and 30 years to maturity, daily, January 1993 to December 1995, and in the second tab at each month end to December 2025",
        "note": [
            "These are the Treasury's constant maturity rates: each day it fits a curve through the yields of the most recently issued securities and reads off the yield at fixed maturities. No single bond is followed.",
            "From 1993 to 1995 the 10-year yield was lowest on 15 October 1993, at 5.19%, and highest on 7 November 1994, at 8.05%.",
            "The second tab has one reading per month, so it misses highs and lows within a month. The 30-year line has a gap from 2002 to 2006, when the Treasury did not publish that maturity.",
        ],
        "source": TREASURY_SOURCE,
        "tabs": [
            tab("1993 to 1995", chart("line", "US Treasury yields, 1993 to 1995", window, names, "percent")),
            tab("1993 to 2025", chart("line", "US Treasury yields, 1993 to 2025", month_ends, names, "percent")),
        ],
    }

    ten = later["10 Year"].dropna()
    print("December 2025:", ten.iloc[-1], "lowest:", ten.min(), ten.idxmin(), "highest after 7 November 1994:", ten.loc["1994-11-08":].max())
    thirty = later["30 Year"]
    print("30-year missing:", thirty[thirty.isna()].index[[0, -1]].tolist())

    rates = pd.DataFrame({"policy": policy, "two": yields["2 Year"]}).loc["1993-01-01":"1995-12-31"]
    rates["gap"] = rates["two"] - rates["policy"]
    out["b94-policy"] = {
        "type": "tabs",
        "title": "Federal funds target and the 2-year Treasury yield",
        "subtitle": "Target for the federal funds rate and the par yield on 2-year US Treasury securities, daily, January 1993 to December 1995; the gap is the yield minus the target",
        "note": [
            "The 2-year yield is roughly the average policy rate that investors expect over the next two years, plus a premium for the risk of holding the note. A yield far above the target therefore means that more increases are priced in.",
            "The target is the federal funds rate target as the Bank for International Settlements records it. It was raised seven times between 4 February 1994 and 1 February 1995, from 3.00% to 6.00%. The gap between the two was 1.05 percentage points on average in 1993 and widest on 9 May 1994, at 2.51 points.",
        ],
        "source": f"{TREASURY_SOURCE}; {BIS_SOURCE}",
        "tabs": [
            tab("Rates", chart("line", "Federal funds target and 2-year yield", rates, {"two": "2-year yield", "policy": "Federal funds target"}, "percent")),
            tab("Gap", chart("line", "2-year yield minus the federal funds target", rates, {"gap": "2-year yield minus target"}, "percent", area=True)),
        ],
    }

    econometrics = Econometrics(data=yields[["10 Year"]].dropna(), changes="difference")
    moves = econometrics.get_move_significance()
    moves = pd.DataFrame({"change": moves["Return"]["10 Year"], "multiple": moves["Volatility Multiple"]["10 Year"]})
    moves.index = moves.index.astype(str)
    moves = moves.loc["1993-01-01":"1994-12-31"]
    out["b94-moves"] = {
        "type": "tabs",
        "title": "Daily changes in the 10-year Treasury yield",
        "subtitle": "Change in the 10-year par yield on the previous trading day, in percentage points, and the same change divided by the volatility of the 252 daily changes before it, January 1993 to December 1994",
        "note": [
            "A change of 0.10 percentage points is 10 basis points. The volatility is the standard deviation of the 252 daily changes before each day, so a day is measured against the year that preceded it.",
            "The Treasury's series has no yield for Good Friday, 1 April 1994, the day of the employment report, although bonds traded in a short session. The rise of 0.39 points on 4 April is therefore the change since 31 March. The yield rose by 0.10 points or more on 23 days in 1994 and on 8 days in 1993. The rise on 4 February 1994 was 0.13 points.",
        ],
        "source": TREASURY_SOURCE,
        "tabs": [
            tab("Daily change", chart("bar", "Daily change in the 10-year yield", moves, {"change": "Daily change"}, "percent")),
            tab("In units of volatility", chart("bar", "Daily change divided by its trailing volatility", moves, {"multiple": "Volatility multiple"}, "number", 2)),
        ],
    }

    returns = pd.DataFrame({years: total_return(yields, "1994-02-03", years, "1995-12-29") for years in (2, 10, 30)})
    out["b94-returns"] = chart(
        "line", "Return on Treasury bonds bought before the first increase", returns, {30: "30-year bond", 10: "10-year bond", 2: "2-year note"}, "percent",
        subtitle="Return with coupons on a US Treasury security bought at par on 3 February 1994, daily, to 29 December 1995",
        note=[
            "Each line follows one bond bought at par on 3 February 1994 with a coupon equal to that day's yield: 4.28% for the 2-year note, 5.81% for the 10-year and 6.31% for the 30-year bond. Coupons are paid twice a year and are added without reinvesting them.",
            "On each later day the bond is priced at the Treasury yield for its remaining life, read between the two nearest maturities of that day's curve. A real bond would trade at a slightly different yield. The largest loss was 15.9% for the 30-year bond, on 4 November 1994, and 9.9% for the 10-year bond and 1.8% for the 2-year note, both on 9 May 1994. They were back at their purchase value on 9 May 1995, 3 May 1995 and 29 July 1994.",
        ],
        source=TREASURY_SOURCE)

    days = list(yields.index)
    paths = {}
    for label, start in (("1994", "1994-02-03"), ("2022", "2022-03-15")):
        position = days.index(start)
        span = days[position : position + 200]
        paths[f"policy {label}"] = pd.Series((policy.loc[span] - policy.loc[start]).values)
        paths[f"yield {label}"] = pd.Series((yields.loc[span, "10 Year"] - yields.loc[start, "10 Year"]).values)
        paths[f"return {label}"] = pd.Series(total_return(yields, start, 10, span[-1]).values)
    paths = pd.DataFrame(paths)
    names = {"1994": "From 3 February 1994", "2022": "From 15 March 2022"}
    out["b94-then-now"] = {
        "type": "tabs",
        "title": "The first 199 trading days of two rounds of rate increases",
        "subtitle": "Change since the day before the first increase (3 February 1994 and 15 March 2022) in the federal funds target and the 10-year Treasury yield, in percentage points, and the return with coupons on a 10-year bond bought at par that day",
        "note": [
            "Day 0 is the last trading day before the first increase. Day 199 is 21 November 1994 and 30 December 2022.",
            "From December 2008 the target is a range of a quarter point and the Bank for International Settlements records its midpoint, so the 0.00% to 0.25% of March 2022 counts as 0.125%.",
            "The 10-year bond of 1994 had a coupon of 5.81% and the one of 2022 a coupon of 2.15%. On day 199 the target was up 2.50 percentage points in 1994 and 4.25 in 2022, the 10-year yield 2.22 and 1.73 points, and the bond had lost 9.5% and 11.7%.",
        ],
        "source": f"{TREASURY_SOURCE}; {BIS_SOURCE}",
        "tabs": [
            tab("Policy rate", chart("line", "Change in the federal funds target", paths, {f"policy {k}": v for k, v in names.items()}, "percent", xname="Trading days since the day before the first increase")),
            tab("10-year yield", chart("line", "Change in the 10-year Treasury yield", paths, {f"yield {k}": v for k, v in names.items()}, "percent", xname="Trading days since the day before the first increase")),
            tab("Bond return", chart("line", "Return on a 10-year bond bought at par", paths, {f"return {k}": v for k, v in names.items()}, "percent", xname="Trading days since the day before the first increase")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

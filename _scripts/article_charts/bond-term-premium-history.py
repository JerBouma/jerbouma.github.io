"""The charts of /articles/bond-term-premium-history.

Writes assets/data/article-charts/bond-term-premium-history.json and nothing else, and prints the
numbers the text uses. The yields before 1990 need a FRED API key in the environment.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bond-term-premium-history.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "bond-term-premium-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

START, FIRST, LAST = "1959-12", "1960-01", "2025-12"
YIELDS = "Federal Reserve Board, 10-year Treasury yield and 3-month Treasury bill rate (monthly averages), data to 31 December 2025"
MODELS = "Federal Reserve Bank of New York (Adrian-Crump-Moench) and Federal Reserve Board (Kim-Wright), data to 31 December 2025"
JST = "Jordà-Schularick-Taylor Macrohistory Database (R6), yearly total returns, 1870 to 2020"
BOND = (
    "The bond is a 10-year Treasury bought at par at the average yield of the month, held for one month and sold at the "
    "yield of the next month with 119 months left. The bill earns the 3-month rate of the month before. No costs or taxes."
)
ERAS = {
    "1960 to Sep 1981": ("1960-01", "1981-09"),
    "Oct 1981 to Jul 2020": ("1981-10", "2020-07"),
    "Aug 2020 to 2025": ("2020-08", "2025-12"),
    "1960 to 2025": ("1960-01", "2025-12"),
}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def per_year(returns: pd.Series) -> float:
    return float((1 + returns).prod() ** (12 / len(returns)) - 1)


def newey_west(x: pd.Series, y: pd.Series, lags: int) -> tuple:
    """Slope and its t-value with errors that allow for overlapping periods."""
    x, y = x - x.mean(), y - y.mean()
    slope = (x * y).sum() / (x**2).sum()
    u = (x * (y - slope * x)).to_numpy()
    spread = (u**2).sum() + sum(2 * (1 - k / (lags + 1)) * (u[k:] * u[:-k]).sum() for k in range(1, lags + 1))
    return slope, slope / (spread**0.5 / (x**2).sum())


def charts():
    out, facts = {}, {}
    economics = Economics(start_date="1953-04-01", end_date="2025-12-31")
    rates = economics.get_yield_curve_recession_probability(rounding=8).astype(float)
    rates.index = rates.index.astype(str)
    long, short = rates["10-Year Yield"], rates["3-Month Yield"]

    before = long.shift(1)
    left = (1 + long / 12) ** -119
    bond = (before / long) * (1 - left) + left + before / 12 - 1
    bill = short.shift(1) / 12
    carry = before / 12

    b, c = bond.loc[FIRST:LAST], bill.loc[FIRST:LAST]
    level = pd.DataFrame({"bond": (1 + b).cumprod(), "bill": (1 + c).cumprod()})
    level = pd.concat([pd.DataFrame({"bond": [1.0], "bill": [1.0]}, index=[START]), level])
    ratio = level["bond"] / level["bill"]
    behind = ratio / ratio.cummax() - 1
    peak = ratio.loc[:"1981-09"].idxmax()
    back = ratio.loc["1981-09":][ratio.loc["1981-09":] > ratio[peak]].index[0]
    wait = list(ratio.index).index(back) - list(ratio.index).index(peak)
    excess = b - c
    yearly = pd.DataFrame({"bond": (1 + b).groupby(b.index.str[:4]).prod() - 1, "bill": (1 + c).groupby(c.index.str[:4]).prod() - 1})
    facts["growth"] = {
        "final": level.iloc[-1].round(2).to_dict(), "bond": per_year(b), "bill": per_year(c), "ratio end": ratio.iloc[-1],
        "peak": peak, "back": back, "wait": wait, "low": [behind.idxmin(), behind.min()], "from 2020": [ratio.idxmax(), ratio.iloc[-1] / ratio.max() - 1],
        "vol": excess.std() * 12**0.5, "sharpe": excess.mean() * 12 / (excess.std() * 12**0.5), "t": excess.mean() / excess.std() * len(excess) ** 0.5,
        "years won": [int((yearly.bond > yearly.bill).sum()), len(yearly)],
        "in the wait": [per_year(bond.loc["1963-02":back]), per_year(bill.loc["1963-02":back])],
    }
    out["tp-growth"] = {
        "type": "tabs", "title": "10-year Treasuries against Treasury bills",
        "subtitle": "Value of one dollar of December 1959 with all income reinvested (log scale), and the value of the bonds divided by that of the bills, monthly to December 2025",
        "note": [
            BOND,
            f"The monthly difference has a volatility of {facts['growth']['vol']:.1%} a year and an average that is {facts['growth']['t']:.1f} standard errors above zero. Two is the usual minimum for calling it more than chance.",
            f"The bonds were further ahead of the bills in {peak} than in any month until {back}, {wait} months later. Monthly averages make the swings smaller than month-end prices would.",
        ],
        "source": YIELDS,
        "tabs": [
            {"type": "line", "label": "Growth of one dollar", "title": "Value of one dollar", "x": list(level.index), "format": "price", "log": True,
             "series": [{"name": "10-year Treasuries", "data": values(level["bond"], 2)}, {"name": "Treasury bills", "data": values(level["bill"], 2)}]},
            {"type": "line", "label": "Bonds divided by bills", "title": "Value of the bonds divided by the value of the bills", "x": list(ratio.index), "format": "ratio",
             "series": [{"name": "Bonds divided by bills", "data": values(ratio, 3), "area": True}]},
        ],
    }

    # 2. the gap per era, split into the yield above the bill and the change of the price
    parts = {}
    for name, (a, z) in ERAS.items():
        k = 12 / len(bond.loc[a:z])
        income = float(np.log1p(carry.loc[a:z]).sum() - np.log1p(bill.loc[a:z]).sum()) * k
        price = float(np.log1p(bond.loc[a:z]).sum() - np.log1p(carry.loc[a:z]).sum()) * k
        e = (bond - bill).loc[a:z]
        parts[name] = {"income": income, "price": price, "bond": per_year(bond.loc[a:z]), "bill": per_year(bill.loc[a:z]),
                       "yield before": before[a], "yield end": long[z], "t": e.mean() / e.std() * len(e) ** 0.5}
    parts = pd.DataFrame(parts).T
    facts["eras"] = parts.round(4).to_dict("index")
    out["tp-eras"] = {
        "type": "bar", "title": "Extra return of 10-year Treasuries over bills and where it came from",
        "subtitle": "Percentage points a year, January 1960 to December 2025, split into the yield above the bill rate and the change in the price of the bond",
        "x": list(parts.index), "format": "percent", "cards": False, "stack": True,
        "series": [{"name": "Yield above the bill rate", "data": values(parts["income"])}, {"name": "Change in price", "data": values(parts["price"])}],
        "note": [
            "Both parts are averages of logs, so that they add up. The change in price is what is left of the return after the yield at which the bond was bought. From October 1981 to July 2020 they add up to 4.3 points, against 4.6 when the returns are compounded.",
            f"The yield was {long[START]:.2%} in December 1959, {long['1981-09']:.2%} in September 1981, {long['2020-07']:.2%} in July 2020 and {long[LAST]:.2%} in December 2025. I chose the two turning points afterwards because they are the highest and the lowest month, so the three eras show what happened and can't serve as a test.",
        ],
        "source": YIELDS,
    }

    # 3. the yield at purchase against ten years of rolling bills
    months = [m for m in long.index if START <= m <= "2015-12"]
    position = {m: i for i, m in enumerate(bill.index)}
    rolled = pd.Series({m: 12 * ((1 + bill.iloc[position[m] + 1 : position[m] + 121]).prod() ** (1 / 120) - 1) for m in months})
    held = pd.DataFrame({"yield": long.loc[months], "bills": rolled})
    held["difference"] = held["yield"] - held["bills"]
    d = held["difference"]
    decade = d.groupby(d.index.str[:3]).mean()
    signs = (d > 0)
    facts["held"] = {"mean": d.mean(), "won": (d > 0).mean(), "n": len(d), "low": [d.idxmin(), d.min()], "high": [d.idxmax(), d.max()], "decades": decade.round(4).to_dict(),
                     "turns": signs[signs != signs.shift()].to_dict(), "high detail": held.loc[d.idxmax()].round(4).to_dict(), "low detail": held.loc[d.idxmin()].round(4).to_dict(), "from 2010": d.loc["2010-01":].mean(), "last": held.iloc[-1].round(4).to_dict()}
    out["tp-held"] = {
        "type": "tabs", "title": "10-year Treasuries held to the end against ten years of bills",
        "subtitle": "Yield per year at purchase and the average yearly return on rolling bills over the ten years after it, purchases from December 1959 to December 2015",
        "note": [
            "A bond held for its full ten years earns close to the yield at which it was bought, so this comparison leaves out the changes in price on the way. The last purchase is December 2015, as its ten years end in December 2025.",
            "The purchases overlap. Sixty-six years hold only six separate periods of ten years.",
        ],
        "source": YIELDS,
        "tabs": [
            {"type": "line", "label": "Yield and bills", "directLabels": False, "title": "Yield at purchase and the bills over the next ten years", "x": months, "format": "percent",
             "series": [{"name": "Yield at purchase", "data": values(held["yield"])}, {"name": "Bills, next ten years", "data": values(held["bills"])}]},
            {"type": "line", "label": "Difference", "title": "Yield at purchase minus the bills over the next ten years", "x": months, "format": "percent",
             "series": [{"name": "Bond minus bills", "data": values(d), "area": True}]},
        ],
    }

    # 4. a flat and a steep curve: the next twelve months
    ahead = {m: (1 + bond.iloc[position[m] + 1 : position[m] + 13]).prod() - (1 + bill.iloc[position[m] + 1 : position[m] + 13]).prod() for m in long.index if START <= m <= "2024-12"}
    curve = pd.DataFrame({"spread": (long - short).loc[START:"2024-12"], "next": pd.Series(ahead)})
    names = ["Below 0", "0 to 1 point", "1 to 2 points", "Above 2 points"]
    curve["group"] = pd.cut(curve["spread"], [-1, 0, 0.01, 0.02, 1], labels=names)
    spans = {"1960 to 2025": (START, "2024-12"), "To 1991": (START, "1990-12"), "From 1992": ("1991-12", "2024-12")}
    tabs, facts["curve"] = [], {}
    for label, (a, z) in spans.items():
        part = curve.loc[a:z]
        grouped = part.groupby("group", observed=False)["next"]
        facts["curve"][label] = {"mean": grouped.mean().round(4).to_dict(), "n": grouped.size().to_dict(), "won": grouped.apply(lambda v: (v > 0).mean()).round(2).to_dict(),
                                 "slope,t": newey_west(part["spread"], part["next"], 18), "r2": part["spread"].corr(part["next"]) ** 2}
        tabs.append({"type": "bar", "label": label, "title": f"Bonds minus bills over the next 12 months, {label[0].lower() + label[1:]}", "x": names, "format": "percent", "cards": False,
                     "series": [{"name": "Bonds minus bills", "data": values(grouped.mean())}]})
    s = facts["curve"]
    out["tp-curve"] = {
        "type": "tabs", "title": "Extra return of 10-year Treasuries by slope of the yield curve",
        "subtitle": "Average return over bills in the next 12 months, by the 10-year yield minus the 3-month bill at the start, December 1959 to December 2025",
        "note": [
            f"The bars rest on {', '.join(str(n) for n in s['1960 to 2025']['n'].values())} starting months from left to right. The 12-month periods overlap.",
            f"In a regression each extra point of slope went with {s['1960 to 2025']['slope,t'][0]:.1f} points of extra return (t-value {s['1960 to 2025']['slope,t'][1]:.1f}), {s['To 1991']['slope,t'][0]:.1f} points until 1991 ({s['To 1991']['slope,t'][1]:.1f}) and {s['From 1992']['slope,t'][0]:.1f} points from 1992 ({s['From 1992']['slope,t'][1]:.1f}), with errors that allow for the overlap. The slope explains {s['1960 to 2025']['r2']:.0%} of the differences.",
            "The second tab has the 12-month periods that end by December 1991, the year the paper of Campbell and Shiller was published, and the third those that start after it.",
        ],
        "source": YIELDS, "tabs": tabs,
    }

    # 5. the two model estimates
    fixedincome = FixedIncome(start_date="1961-06-01", end_date="2025-12-31")
    acm = fixedincome.get_term_premium(period="monthly", maturity_years=[10], rounding=8)["Term Premium"]["10Y"].astype(float)
    kim = fixedincome.get_term_premium(method="kim_wright", period="monthly", maturity_years=[10], rounding=8)["Term Premium"]["10Y"].astype(float)
    acm.index, kim.index = acm.index.astype(str), kim.index.astype(str)
    model = pd.DataFrame({"acm": acm, "kim": kim, "held": d})
    both, since = model.dropna(subset=["acm", "kim"]), model.dropna()
    gap = (both["acm"] - both["kim"]).abs()
    early = model.dropna(subset=["acm", "held"])
    facts["models"] = {"acm mean": acm.mean(), "high": [acm.idxmax(), acm.max()], "low": [acm.idxmin(), acm.min()], "gap": gap.mean(), "gap max": [gap.idxmax(), both.loc[gap.idxmax(), ["acm", "kim"]].round(4).to_dict()],
                       "opposite sign": ((both.acm > 0) != (both.kim > 0)).mean(), "dec 2025": model.loc[LAST].round(4).to_dict(), "held from 1961": early.mean().round(4).to_dict(), "r2": early.acm.corr(early.held) ** 2,
                       "since 1990": since.mean().round(4).to_dict(), "r2 since 1990": [since.acm.corr(since.held) ** 2, since.kim.corr(since.held) ** 2],
                       "decades": acm.groupby(acm.index.str[:3]).mean().round(4).to_dict(), "below zero": [(acm < 0).sum(), acm[acm < 0].index[acm[acm < 0].index > "2000"][0]]}
    out["tp-models"] = {
        "type": "tabs", "title": "Model estimates of the 10-year term premium",
        "subtitle": "Part of the 10-year Treasury yield that pays for the risk of holding it, month ends from June 1961 to December 2025, and the difference that buyers until December 2015 later earned over bills",
        "note": [
            f"The estimates are furthest apart in October 2008, with {both.loc['2008-10', 'acm']:.1%} in the New York Fed's model and {both.loc['2008-10', 'kim']:.1%} in the Board's. In December 2025 they were {both.loc[LAST, 'acm']:.1%} and {both.loc[LAST, 'kim']:.1%}.",
            f"The New York Fed's estimate goes with {facts['models']['r2']:.0%} of the differences in what buyers earned from 1961, and {facts['models']['r2 since 1990'][0]:.0%} from 1990, where the Board's estimate has {facts['models']['r2 since 1990'][1]:.0%}. The estimates are made with the data of the whole period, which buyers at the time didn't have.",
        ],
        "source": MODELS,
        "tabs": [
            {"type": "line", "label": "Two models", "directLabels": False, "title": "Estimated 10-year term premium", "x": list(acm.index), "format": "percent",
             "series": [{"name": "New York Fed", "data": values(acm)}, {"name": "Federal Reserve Board", "data": values(kim.reindex(acm.index))}]},
            {"type": "line", "label": "Estimate and outcome", "directLabels": False, "title": "Estimate and what the bond later earned over bills", "x": list(early.index), "format": "percent",
             "series": [{"name": "New York Fed", "data": values(early["acm"])}, {"name": "Earned over ten years", "data": values(early["held"])}]},
        ],
    }

    # 6. sixteen countries
    history = Economics(start_date="1870-01-01", end_date="2020-12-31")
    bonds = history.get_long_run_asset_returns(asset_class="bonds", accept_licence=True, rounding=8).astype(float)
    bills = history.get_long_run_asset_returns(asset_class="bills", accept_licence=True, rounding=8).astype(float)
    bonds.index, bills.index = bonds.index.astype(str), bills.index.astype(str)

    def gaps(a: str, z: str) -> pd.Series:
        known = bonds.notna() & bills.notna()
        x, y = bonds.where(known).loc[a:z], bills.where(known).loc[a:z]
        return (1 + x).prod() ** (1 / x.count()) - (1 + y).prod() ** (1 / y.count())

    tabs, facts["countries"] = [], {}
    for label, a, z in (("1870 to 2020", "1870", "2020"), ("1960 to 1981", "1960", "1981"), ("1982 to 2020", "1982", "2020")):
        g = gaps(a, z).sort_values(ascending=False)
        facts["countries"][label] = {"median": g.median(), "above zero": int((g > 0).sum()), "all": g.round(4).to_dict()}
        tabs.append({"type": "hbar", "label": label, "title": f"Bonds minus bills per year, {label}", "x": list(g.index), "format": "percent", "highlight": list(g.index).index("United States"),
                     "series": [{"name": "Bonds minus bills", "data": values(g)}]})
    count = (bonds.notna() & bills.notna()).sum()
    facts["countries"]["years"] = [int(count.min()), int(count.max())]
    out["tp-countries"] = {
        "type": "tabs", "title": "Long government bonds against bills in sixteen countries",
        "subtitle": "Return per year of long government bonds minus the return per year of short-term bills, in local currency, 1870 to 2020",
        "note": [
            f"The data ends in 2020. Each country has between {count.min()} and {count.max()} years with a return for both, as war years and closed markets are missing, among them the German hyperinflation. That flatters the bonds.",
            "The maturity of the bonds is about ten years in most countries and differs over time. For some countries and years the bill rate is a money market or deposit rate.",
        ],
        "source": JST, "tabs": tabs,
    }

    # the checks on the headline: other starting years, and a shorter bond
    facts["checks"] = {f"{a} to {z}": [per_year(bond.loc[a:z]) - per_year(bill.loc[a:z]), before[a], long[z]] for a, z in
                       (("1953-05", LAST), (FIRST, "1990-12"), ("1991-01", LAST), ("1970-01", LAST), ("1981-10", LAST), ("2000-01", LAST), (FIRST, "2020-07"), ("1982-01", "2020-12"))}
    ends = {a: per_year(bond.loc[a:LAST]) - per_year(bill.loc[a:LAST]) for a in [f"{y}-01" for y in range(1960, 2006)]}
    facts["starts"] = {"low": min(ends.items(), key=lambda v: v[1]), "high": max(ends.items(), key=lambda v: v[1])}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for key, fact in facts.items():
        print(key, json.dumps(fact, default=lambda v: v.item() if hasattr(v, "item") else str(v)))

"""The charts of /articles/forward-premium-puzzle.

Writes assets/data/article-charts/forward-premium-puzzle.json and nothing else. The BIS exchange rates and policy rates
and the OECD interbank rates and bond yields come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/forward-premium-puzzle.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "forward-premium-puzzle"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

US = "United States"
NAMES = {
    "Japan": "Japanese yen", "Switzerland": "Swiss franc", "Germany": "Mark and euro", "Canada": "Canadian dollar", "Sweden": "Swedish krona",
    "Norway": "Norwegian krone", "United Kingdom": "Pound", "Australia": "Australian dollar", "New Zealand": "New Zealand dollar",
}
NINE = list(NAMES)
OTHERS = ["Brazil", "Chile", "Colombia", "Czech Republic", "Hungary", "Iceland", "India", "Indonesia", "Israel", "Mexico", "Philippines", "Poland",
          "South Africa", "South Korea", "Turkey"]
FIRST, SPLIT, LAST = "1979-12", "1989-12", "2025-12"
SHORT = "Bank for International Settlements, exchange rates and policy rates; OECD, three-month interbank rates; data to 31 December 2025"


def r(value, digits: int = 4) -> float:
    return round(float(value), digits)


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def month(m: str, shift: int) -> str:
    return str(pd.Period(m, freq="M") + shift)


def pairs(rates: pd.DataFrame, value: pd.DataFrame, currencies: list, months: int, base: str = US) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Extra interest against the base country, and how much the currency fell per year in the months after, both in logs."""
    gap = np.log1p(rates[currencies]).sub(np.log1p(rates[base]), axis=0)
    relative = value[currencies].sub(value[base], axis=0)
    return gap, -(relative.shift(-months) - relative) * 12 / months


def slope(gap: pd.DataFrame, fall: pd.DataFrame, start: str, end: str, months: int = 3) -> dict:
    """One slope with a constant per currency; the error allows for overlap and for shocks that hit all currencies."""
    x, y = gap.loc[start:end], fall.loc[start:end]
    known = x.notna() & y.notna()
    x, y = x.where(known), y.where(known)
    x, y = x - x.mean(), y - y.mean()
    size = (x**2).sum().sum()
    b = (x * y).sum().sum() / size
    score = (x * (y - b * x)).sum(axis=1).to_numpy()
    lags = 8 if months == 3 else int(months * 1.5)
    spread = (score**2).sum() + 2 * sum((1 - k / (lags + 1)) * (score[k:] * score[:-k]).sum() for k in range(1, min(lags, len(score) - 1) + 1))
    return {"slope": b, "error": spread**0.5 / size, "r2": x.stack().corr(y.stack()) ** 2, "n": int(known.sum().sum())}


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1973-01-01", end_date="2025-12-31")
    fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
    policy = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
    interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6).astype(float)
    bonds = economics.get_long_term_interest_rate(period="monthly", rounding=6).astype(float)
    for data in (fx, policy, interbank, bonds):
        data.index = data.index.astype(str)
    fx, policy = (d.ffill().groupby(d.index.str[:7]).last() for d in (fx.where(fx > 0), policy))
    policy["Germany"] = policy["Germany"].where(policy.index < "1999-01", policy["Euro Area"])
    rates = policy.copy()
    for c in [*NINE, US]:
        rates[c] = interbank[c].reindex(rates.index).fillna(policy[c])
    value = -np.log(fx)
    value[US] = 0.0

    # 1. the path the interest gap implied and the path the currency took
    tabs, facts["paths"] = [], {}
    for c, label in (("Germany", "Mark and euro"), ("Japan", "Yen"), ("New Zealand", "New Zealand dollar")):
        gap = (np.log1p(rates[c]) - np.log1p(rates[US])).shift(1).loc["1980-01":LAST] / 12
        path = pd.DataFrame({"implied": 100 * np.exp(-pd.concat([pd.Series({FIRST: 0.0}), gap]).cumsum()), "actual": 100 * np.exp(value[c].loc[FIRST:LAST] - value[c][FIRST])})
        facts["paths"][c] = {m: path.loc[m].round(0).to_dict() for m in ("1980-12", "1985-02", "1989-12", "1994-12", "2007-12", LAST)} | {"low": path["actual"][:"1989-12"].idxmin()}
        tabs.append({"type": "line", "label": label, "title": f"{label}: value in US dollars", "x": list(path.index), "format": "number",
                     "series": [{"name": "Actual", "data": values(path["actual"], 1)}, {"name": "Implied by interest", "data": values(path["implied"], 1)}]})
    facts["1981"] = {"US": r(rates[US]["1980-12"]), "Germany": r(rates["Germany"]["1980-12"]), "implied dollar": r(1.0 * (1 + rates["Germany"]["1980-12"]) / (1 + rates[US]["1980-12"]) - 1),
                     "dollar in marks": r(fx["Germany"]["1981-12"] / fx["Germany"]["1980-12"] - 1), "from": r(fx["Germany"]["1980-12"], 2), "to": r(fx["Germany"]["1981-12"], 2)}
    out["uip-paths"] = {
        "type": "tabs", "title": "Three currencies and the path implied by interest rates",
        "subtitle": "Value in US dollars, December 1979 = 100, month ends to December 2025",
        "note": ["The implied path starts at 100 in December 1979 and moves each month by the gap between the US and the foreign short-term interest rate at the end of the month before. It is what the currency had to do for both countries to pay the same in dollars.",
                 "The German series uses the mark until 1998 and the euro since, at the fixed conversion rate. Three-month interbank rates are used where the OECD has them, and policy rates before that: to March 2002 for Japan."],
        "source": SHORT, "tabs": tabs,
    }

    # 2. the slope per currency
    gap, fall = pairs(rates, value, NINE, 3)
    end = month(LAST, -3)
    periods = {"1980 to 2025": (FIRST, end), "The 1980s": (FIRST, month(SPLIT, -1)), "Since 1990": (SPLIT, end)}
    facts["slopes"], tabs = {}, []
    for label, (a, b) in periods.items():
        each = {c: slope(gap[[c]], fall[[c]], a, b) for c in NINE}
        facts["slopes"][label] = {k: r(v, 3) for k, v in slope(gap, fall, a, b).items()} | {"each": {c: r(v["slope"], 2) for c, v in each.items()}}
        tabs.append({"type": "bar", "label": label, "title": f"Slope per currency, {label[0].lower() + label[1:]}", "x": [NAMES[c] for c in NINE], "format": "ratio", "cards": False,
                     "series": [{"name": "Slope", "data": values([each[c]["slope"] for c in NINE], 2)}]})
    out["uip-slopes"] = {
        "type": "tabs", "title": "Fall of a currency per point of extra interest",
        "subtitle": "Percentage points against the US dollar over three months, per year, December 1979 to December 2025; the theory predicts 1",
        "note": ["Each bar is the slope of a regression of the fall of the currency over the next three months on its interest rate minus the US rate. A value of 1 means that the fall cancels the extra interest. A negative value means that the currency tended to rise when its interest rate was high compared with its own average gap.",
                 f"With one slope for all nine currencies and a constant for each, the estimate is {facts['slopes']['1980 to 2025']['slope']:.2f} with a standard error of {facts['slopes']['1980 to 2025']['error']:.2f} and an R² of {facts['slopes']['1980 to 2025']['r2']:.1%}, on {facts['slopes']['1980 to 2025']['n']:,.0f} monthly observations that overlap by two months. Since 1990 the estimate is {round(facts['slopes']['Since 1990']['slope'], 2) + 0.0:.2f} with a standard error of {facts['slopes']['Since 1990']['error']:.2f}."],
        "source": SHORT, "tabs": tabs,
    }

    # 3. the slope over time and with other base currencies
    rolling = {month(m, 3): slope(gap, fall, month(m, -119), m)["slope"] for m in gap.loc[month(FIRST, 119):end].index}
    rolling = pd.Series(rolling)
    facts["rolling"] = {"low": [rolling.idxmin(), r(rolling.min(), 2)], "high": [rolling.idxmax(), r(rolling.max(), 2)], "share above zero": r((rolling > 0).mean(), 2), "within 0.5 of 1": r(((rolling - 1).abs() < 0.5).mean(), 2),
                        "first": [rolling.index[0], r(rolling.iloc[0], 2)], "last": [rolling.index[-1], r(rolling.iloc[-1], 2)]}
    bases = [US, "United Kingdom", "Switzerland", "Germany", "Japan"]
    by_base = {}
    for base in bases:
        x, y = pairs(rates, value, [c for c in [*NINE, US] if c != base], 3, base)
        by_base[base] = {label: slope(x, y, a, b) for label, (a, b) in periods.items()}
    facts["bases"] = {b: {k: [r(v["slope"], 2), r(v["error"], 2)] for k, v in d.items()} for b, d in by_base.items()}
    out["uip-time"] = {
        "type": "tabs", "title": "The slope over time and against other currencies",
        "subtitle": "One slope for nine currencies, three-month changes, December 1979 to December 2025; the theory predicts 1",
        "note": ["The first tab repeats the regression for every period of 120 starting months. The date is the end of the period. All nine currencies share one slope and have their own constant.",
                 "The second tab measures the other nine currencies against the dollar, the pound, the Swiss franc, the mark (the euro since 1999) and the yen in turn, with the interest rate of that country."],
        "source": SHORT,
        "tabs": [
            {"type": "line", "label": "Ten-year periods", "title": "Slope over the ten years before", "x": list(rolling.index), "format": "ratio", "series": [{"name": "Slope", "data": values(rolling, 2)}]},
            {"type": "bar", "label": "Other base currencies", "title": "Slope by base currency", "x": ["US dollar", "Pound", "Swiss franc", "Mark and euro", "Yen"], "format": "ratio", "cards": False,
             "series": [{"name": label, "data": values([by_base[b][label]["slope"] for b in bases], 2)} for label in ("1980 to 2025", "Since 1990")]},
        ],
    }

    # 4. longer horizons, and the forecast errors
    horizons = {"3 months": (3, rates), "1 year": (12, rates), "5 years": (60, bonds), "10 years": (120, bonds)}
    table, facts["horizons"], facts["errors"] = {}, {}, {}
    for label, (months, source) in horizons.items():
        x, y = pairs(source, value, NINE, months)
        stop = month(LAST, -months)
        table[label] = {name: slope(x, y, a, stop, months) for name, a in (("Since 1980", FIRST), ("Since 1990", SPLIT))}
        facts["horizons"][label] = {k: [r(v["slope"], 2), r(v["error"], 2), r(v["r2"], 3)] for k, v in table[label].items()}
        a, b = x.loc[FIRST:stop], y.loc[FIRST:stop]
        known = a.notna() & b.notna()
        a, b = a.where(known).stack() * months / 12, b.where(known).stack() * months / 12
        facts["errors"][label] = {"interest": r(((b - a) ** 2).mean() ** 0.5), "no change": r((b**2).mean() ** 0.5), "right direction": r((a * b > 0).mean(), 3), "n": len(a)}
    out["uip-horizons"] = {
        "type": "bar", "title": "The slope by horizon",
        "subtitle": "Nine currencies against the US dollar, changes that end by December 2025; the theory predicts 1",
        "x": list(table), "format": "ratio", "cards": False,
        "series": [{"name": name, "data": values([table[h][name]["slope"] for h in table], 2)} for name in ("Since 1980", "Since 1990")],
        "note": ["The first two horizons use three-month interest rates and the last two the yield on government bonds of about ten years. A five-year bond would fit the third horizon better. The first changes start at the end of December 1979 and of December 1989.",
                 "Bond yields start later for some countries: in January 1985 for Norway, December 1986 for Sweden and January 1989 for Japan.",
                 f"The standard errors for ten years are {table['10 years']['Since 1980']['error']:.2f} and {table['10 years']['Since 1990']['error']:.2f}. They are too small, as 46 years hold only four separate periods of ten years."],
        "source": "Bank for International Settlements, exchange rates and policy rates; OECD, three-month interbank rates and long-term government bond yields; data to 31 December 2025",
    }

    # 5. averages over 26 years, with 15 more currencies
    everyone = NINE + OTHERS
    x, y = pairs(rates, value, everyone, 3)
    x, y = x.loc["1999-12":end], y.loc["1999-12":end]
    x = x.where(y.notna())
    y = y.where(x.notna())
    average = pd.DataFrame({"gap": x.mean(), "change": -y.mean()}).sort_values("gap")

    def line(t: pd.DataFrame) -> dict:
        return {"slope": r(-np.polyfit(t["gap"], t["change"], 1)[0], 2), "r2": r(t["gap"].corr(t["change"]) ** 2, 2), "n": len(t)}

    both = pd.DataFrame({"gap": x.stack(), "fall": y.stack()}).dropna()
    groups = both.groupby(pd.cut(both["gap"], [-1, 0, 0.03, 10]), observed=False)
    early, late = x.loc[:"2012-05"].mean(), y.loc["2012-06":].mean()
    facts["averages"] = {"all": line(average), "without Turkey": line(average.drop("Turkey")), "without Turkey and Brazil": line(average.drop(["Turkey", "Brazil"])), "nine": line(average.loc[NINE]),
                         "first half gap, second half fall": [r(np.polyfit(early, late, 1)[0], 2), r(early.corr(late) ** 2, 2)], "table": average.round(4).to_dict("index"),
                         "groups": {str(k): [r(v["gap"]), r(v["fall"]), int(n)] for (k, v), n in zip(groups.mean().iterrows(), groups.size())}}
    short = {"Germany": "Euro area", "Czech Republic": "Czechia"}
    # only the points with room for a label get one; the tooltip names the others
    named = {"Turkey": "right", "Brazil": "right", "South Africa": "right", "Switzerland": "right", "Japan": "bottom", "Czech Republic": "right", "Germany": "left", "Chile": "bottom", "New Zealand": "top", "Poland": "right", "Colombia": "left"}
    out["uip-averages"] = {
        "type": "scatter", "title": "Interest gap and change of 24 currencies",
        "subtitle": "Averages per year against the US dollar, December 1999 to December 2025 (Turkey from 2002, Indonesia from 2005)",
        "xname": "Interest rate above the US rate", "yname": "Change against the dollar", "xformat": "percent", "yformat": "percent",
        "points": [{"name": short.get(c, c), "x": r(v["gap"]), "y": r(v["change"])} | ({"pos": named[c]} if c in named else {"label": False}) for c, v in average.iterrows()],
        "note": ["Both axes are averages of monthly observations in logs, times one year. If the fall had cancelled the interest, a country with 5% extra interest would be at -5%.",
                 "The nine major currencies use three-month interbank rates and the others the policy rate of their central bank. Argentina and Russia are left out, as foreign investors couldn't trade at the published rates for years.",
                 f"A straight line through the 24 points has an R² of {facts['averages']['all']['r2']:.0%}, and of {facts['averages']['without Turkey']['r2']:.0%} without Turkey."],
        "source": SHORT,
    }

    # sensitivity: other rates, other starts, periods that don't overlap
    x2, y2 = pairs(policy, value, NINE, 3)
    facts["checks"] = {"policy rates": [r(v, 2) for v in list(slope(x2, y2, FIRST, end).values())[:2]], "from 1973": [r(v, 2) for v in list(slope(gap, fall, "1973-12", end).values())[:2]],
                       "quarters": [r(slope(gap.iloc[k::3], fall.iloc[k::3], FIRST, end)["slope"], 2) for k in range(3)],
                       "1990-2007": r(slope(gap, fall, SPLIT, "2007-09")["slope"], 2), "2007-2025": [r(v, 2) for v in list(slope(gap, fall, "2007-12", end).values())[:2]],
                       "without currency constants": r(np.polyfit(gap.loc[FIRST:end].stack(), fall.loc[FIRST:end].stack(), 1)[0], 2)}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for key, fact in facts.items():
        print(key, json.dumps(fact, default=str))

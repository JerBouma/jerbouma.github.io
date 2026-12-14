"""The charts of /articles/four-percent-rule.

Writes assets/data/article-charts/four-percent-rule.json and nothing else. Shiller's data and the
Macrohistory Database come through the Finance Toolkit without a key; the Macrohistory Database needs
its non-commercial licence accepted.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/four-percent-rule.py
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

SLUG = "four-percent-rule"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to 31 December 2025"
SOURCE_JST = "Jordà-Schularick-Taylor Macrohistory Database (release 6), CC BY-NC-SA 4.0, data to 2020"
RULES = (
    "The plan takes its first withdrawal on the first day and one every twelve months after that, 30 in total, each "
    "raised or lowered with consumer prices. The portfolio is brought back to its mix once a year. No costs or taxes."
)
BOND = (
    "Shares are Shiller's real total return price of the S&P Composite index. The bond is a ten-year US government "
    "bond bought at par at the yield of the month, held for one month and sold at the next month's yield."
)


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def bond_index(rate: pd.Series, prices: pd.Series, years: int = 10) -> np.ndarray:
    """Real value of a par bond of a fixed maturity, rolled every month."""
    before, left = rate.shift(1), 12 * years - 1
    discount = (1 + rate / 12) ** -left
    monthly = (before / rate) * (1 - discount) + discount + before / 12 - 1
    return ((1 + monthly.fillna(0)).cumprod() / prices).to_numpy()


def growth(shares, bonds, weight=0.5, years=30) -> np.ndarray:
    """Real yearly growth of the mix, one row per starting month and one column per year."""
    starts = np.arange(len(shares) - 12 * years)
    return np.column_stack([
        weight * shares[starts + 12 * (k + 1)] / shares[starts + 12 * k]
        + (1 - weight) * bonds[starts + 12 * (k + 1)] / bonds[starts + 12 * k]
        for k in range(years)
    ])


def highest_rate(paths: np.ndarray) -> np.ndarray:
    """Highest first withdrawal, as a share of the start value, that lasts every year."""
    earlier = np.column_stack([np.ones(len(paths)), np.cumprod(paths, axis=1)[:, :-1]])
    return 1 / (1 / earlier).sum(axis=1)


def balance(path, rate=0.04) -> list:
    left, out = 1.0, [1.0]
    for g in path:
        left = max(left - rate, 0) * g
        out.append(left)
    return out


def r_squared(y, x) -> float:
    return float(np.corrcoef(y, x)[0, 1] ** 2)


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
    shiller.index = shiller.index.astype(str)
    months = list(shiller.index)
    prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
    shares, bonds = shiller["Real Total Return Price"].to_numpy(), bond_index(rate, prices)
    cpi = prices.to_numpy()

    paths = growth(shares, bonds)
    highest = pd.Series(highest_rate(paths), index=months[: len(paths)])

    def describe(series) -> dict:
        return {"starts": len(series), "lowest": round(float(series.min()), 4), "from": series.idxmin(),
                "median": round(float(series.median()), 4), "4% held": round(float((series >= 0.04).mean()), 4)}

    facts["50/50"] = describe(highest) | {"highest": (round(float(highest.max()), 4), highest.idxmax())}
    failed = highest[highest < 0.04]
    facts["failed starts"] = (len(failed), failed.index[0], failed.index[-1], failed.index.str[:4].value_counts().sort_index().to_dict())
    lasted = {}
    for start in failed.index:
        left, count = 1.0, 0
        for g in paths[months.index(start)]:
            if left < 0.04:
                break
            left, count = (left - 0.04) * g, count + 1
        lasted[start] = count
    facts["withdrawals paid in failed starts"] = (min(lasted.values()), [s for s in lasted if lasted[s] == min(lasted.values())], lasted["1965-05"])
    end = np.array([balance(p)[-1] for p in paths])
    facts["end value of a 4% plan"] = {"median": round(float(np.median(end)), 3), "above start": round(float((end >= 1).mean()), 4), "double": round(float((end >= 2).mean()), 4)}

    # 1. the highest rate that lasted 30 years
    out["fpr-rate"] = {
        "type": "line",
        "title": "Highest first withdrawal that lasted 30 years, US portfolio of half shares and half bonds",
        "subtitle": "First yearly withdrawal as a share of the starting value, raised with inflation after that, by starting month, January 1871 to December 1995 (plans ending January 1901 to December 2025)",
        "x": list(highest.index),
        "series": [{"name": "Highest rate that lasted", "data": values(highest)}, {"name": "4%", "data": [0.04] * len(highest)}],
        "format": "percent",
        "min": 0,
        "note": [RULES, BOND, "Below the 4% line, a plan that started with 4% ran out of money within 30 years."],
        "source": SOURCE,
    }

    # 2. three plans at 4%
    plans, dollars = {}, {}
    for start in ("1929-09", "1965-05", "2000-01"):
        i = months.index(start)
        years = min(30, (len(shares) - 1 - i) // 12)
        path = [0.5 * shares[i + 12 * (k + 1)] / shares[i + 12 * k] + 0.5 * bonds[i + 12 * (k + 1)] / bonds[i + 12 * k] for k in range(years)]
        plans[start] = [100 * v for v in balance(path)]
        dollars[start] = [4 * cpi[i + 12 * k] / cpi[i] if i + 12 * k < len(cpi) else np.nan for k in range(30)]
        fact = {"balance": [round(v, 1) for v in plans[start]], "withdrawal": [round(float(v), 2) for v in dollars[start]],
                "shares after ten years": round(float(shares[i + 120] / shares[i]) - 1, 4), "bonds after ten years": round(float(bonds[i + 120] / bonds[i]) - 1, 4),
                "prices after 15 years": round(float(cpi[i + 180] / cpi[i]), 3)}
        if years == 30:
            fact |= {"rate": round(float(highest[start]), 4), "30-year return": round(float(np.prod(path) ** (1 / 30) - 1), 4),
                     "rate, returns reversed": round(float(highest_rate(np.array([path[::-1]]))[0]), 4)}
        facts[start] = fact
    log_paths = np.log(paths)
    facts["explained"] = {"first ten years": round(r_squared(highest, log_paths[:, :10].mean(axis=1)), 3),
                          "last twenty years": round(r_squared(highest, log_paths[:, 10:].mean(axis=1)), 3),
                          "thirty years": round(r_squared(highest, log_paths.mean(axis=1)), 3)}
    names = {"1929-09": "September 1929", "1965-05": "May 1965", "2000-01": "January 2000"}
    x = [str(k) for k in range(31)]

    def plan_panel(label, title, data):
        return {"type": "line", "label": label, "title": title, "x": x[: max(len(v) for v in data.values())], "xname": "Years after the start",
                "series": [{"name": names[s], "data": values(data[s], 2) + [None] * (max(len(v) for v in data.values()) - len(data[s]))} for s in data],
                "format": "price", "min": 0}

    out["fpr-plans"] = {
        "type": "tabs",
        "title": "A 4% plan started in September 1929, May 1965 and January 2000",
        "subtitle": "Plan that starts with $100, half in US shares and half in ten-year bonds, and withdraws $4 a year plus inflation, to December 2025",
        "note": [RULES, BOND, "The balance is in dollars of the starting month and measured just before each yearly withdrawal. The withdrawal is in dollars of the year in which it is paid. The plan from January 2000 runs to January 2025."],
        "source": SOURCE,
        "tabs": [plan_panel("Balance", "Balance after inflation", plans), plan_panel("Withdrawal", "Yearly withdrawal in dollars of the day", dollars)],
    }

    # 3. the mix and the rate
    rates = [0.03, 0.035, 0.04, 0.045, 0.05, 0.055, 0.06, 0.065, 0.07]
    mixes = {w: pd.Series(highest_rate(growth(shares, bonds, w)), index=highest.index) for w in (0, 0.25, 0.5, 0.6, 0.75, 1)}
    held = {w: [float((mixes[w] >= r).mean()) for r in rates] for w in mixes}
    facts["by mix"] = {w: describe(mixes[w]) | {"held": dict(zip(rates, np.round(held[w], 3)))} for w in mixes}
    out["fpr-mix"] = {
        "type": "line",
        "title": "Share of 30-year plans that lasted, by first withdrawal and share in equities",
        "subtitle": "Share of 1,500 starting months, January 1871 to December 1995, in which the money lasted 30 years, US shares and ten-year bonds",
        "x": [f"{r * 100:.1f}%" for r in rates],
        "xname": "First withdrawal",
        "series": [{"name": f"{int(w * 100)}% shares", "data": values(held[w])} for w in (0.25, 0.5, 0.75)],
        "format": "percent",
        "min": 0,
        "note": [RULES, BOND],
        "source": SOURCE,
    }

    # 4. sixteen markets
    frames = {}
    for asset in ("equity", "bonds"):
        frames[asset] = economics.get_long_run_asset_returns(asset_class=asset, real=True, accept_licence=True).astype(float)
        frames[asset].index = [int(str(year)[:4]) for year in frames[asset].index]
    result, pooled = {}, []
    for country in frames["equity"].columns:
        mixed = 1 + (frames["equity"][country] + frames["bonds"][country]) / 2
        windows = {y: mixed.reindex(range(y, y + 30)).to_numpy() for y in mixed.index if y + 29 <= 2020}
        windows = {y: v for y, v in windows.items() if not np.isnan(v).any()}
        series = pd.Series(highest_rate(np.array(list(windows.values()))), index=list(windows))
        recent = series[series.index >= 1946]
        result[country] = describe(series) | {"held since 1946": round(float((recent >= 0.04).mean()), 3), "lowest since 1946": round(float(recent.min()), 4)}
        pooled.append(series)
    markets, pooled = pd.DataFrame(result).T, pd.concat(pooled)
    facts["markets"] = markets.to_dict("index")
    facts["markets pooled"] = {"starts": len(pooled), "4% held": round(float((pooled >= 0.04).mean()), 4), "3% held": round(float((pooled >= 0.03).mean()), 4),
                               "since 1946": round(float((pooled[pooled.index >= 1946] >= 0.04).mean()), 4)}

    def market_panel(label, title, column):
        ordered = markets[column].astype(float).sort_values(ascending=False)
        return {"type": "hbar", "label": label, "title": title, "x": list(ordered.index), "series": [{"name": label, "data": values(ordered)}],
                "format": "percent", "highlight": list(ordered.index).index("United States")}

    out["fpr-markets"] = {
        "type": "tabs",
        "title": "Withdrawals over 30 years in 16 markets, half shares and half government bonds",
        "subtitle": "30-year plans by starting year, domestic shares and government bonds, withdrawals raised with domestic inflation, from the start of each series (1871 to 1916) to plans that end in 2020",
        "note": [
            "The plan takes its first withdrawal at the start of the first year, 30 in total, and is brought back to half shares and half bonds every year. Returns are after each country's consumer prices.",
            "Only starting years with returns in all 30 years count. Periods in which a market was closed or a series has a gap drop out, among them years around both world wars, so the worst outcomes are probably missing.",
        ],
        "source": SOURCE_JST,
        "tabs": [market_panel("4% held", "Share of starting years in which a 4% plan lasted 30 years", "4% held"),
                 market_panel("Lowest rate", "Highest first withdrawal that lasted from the worst starting year", "lowest")],
    }

    # where it misleads, and what helps
    facts["after a yearly cost"] = {fee: describe(pd.Series(highest_rate(paths * (1 - fee)), index=highest.index)) for fee in (0.005, 0.01)}
    facts["other bond maturities"] = {t: describe(pd.Series(highest_rate(growth(shares, bond_index(rate, prices, t))), index=highest.index)) for t in (2, 5, 20)}
    for years in (25, 35, 40):
        longer = growth(shares, bonds, years=years)
        facts[f"{years} years"] = describe(pd.Series(highest_rate(longer), index=months[: len(longer)]))
    facts["without starts in 1964 to 1969"] = describe(highest[~highest.index.str[:4].isin([str(y) for y in range(1964, 1970)])])
    facts["January starts"] = describe(highest[highest.index.str.endswith("-01")])
    cape = shiller["CAPE"].reindex(highest.index).dropna()
    fifth = pd.qcut(cape, 5, labels=False)
    facts["by CAPE fifth"] = {f"{cape[fifth == k].min():.1f} to {cape[fifth == k].max():.1f}": describe(highest[fifth[fifth == k].index]) for k in range(5)}
    facts["CAPE"] = {"explained by 1/CAPE": round(r_squared(highest[cape.index], 1 / cape), 3), "lowest CAPE of a failed start": round(float(cape[failed.index].min()), 1),
                     "starts 1992-1995": (round(float(cape.loc["1992-01":"1995-12"].min()), 1), round(float(cape.loc["1992-01":"1995-12"].max()), 1), round(float(highest.loc["1992-01":"1995-12"].min()), 4))}
    real_end, kept = [], []
    for i in range(len(paths)):
        left, spend, fine = 1.0, 0.04, True
        for k in range(30):
            if left < spend - 1e-12:
                fine = False
                break
            left = (left - spend) * paths[i, k]
            inflation = cpi[i + 12 * (k + 1)] / cpi[i + 12 * k]
            if paths[i, k] * inflation < 1 and inflation > 1 and k < 29:
                spend /= inflation
        kept.append(fine)
        real_end.append(spend)
    facts["no raise after a losing year"] = {"held": float(np.mean(kept)), "median last withdrawal": round(float(np.median(real_end)), 4), "lowest": round(float(min(real_end)), 4),
                                             "May 1965": round(float(real_end[months.index("1965-05")]), 4)}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

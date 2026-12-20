"""The charts of /articles/sequence-of-returns-risk.

Writes assets/data/article-charts/sequence-of-returns-risk.json and nothing else. Shiller's data and the
Macrohistory Database come through the Finance Toolkit without a key; the Macrohistory Database needs
its non-commercial licence accepted.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sequence-of-returns-risk.py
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

SLUG = "sequence-of-returns-risk"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to 31 December 2025"
SOURCE_JST = "Jordà-Schularick-Taylor Macrohistory Database (release 6), CC BY-NC-SA 4.0, data to 2020"
RULES = (
    "The plan holds half US shares and half ten-year government bonds, brought back to that mix once a year. It takes "
    "its first withdrawal on the first day and one every twelve months after that, 30 in total, each the same amount "
    "after inflation. It runs out when the balance can't pay a withdrawal in full. No costs or taxes."
)
BOND = (
    "Shares are Shiller's real total return price of the S&P Composite index. The bond is a ten-year US government "
    "bond bought at par at the yield of the month, held for one month and sold at the next month's yield."
)
SMOOTH = (
    "The same return every year is the 30-year compounded return of that starting month's own path, earned evenly. "
    "Without withdrawals it ends at exactly the same value as the real path."
)
SEED, SHUFFLES = 1, 1000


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


def run(paths: np.ndarray, rate: float) -> tuple[np.ndarray, np.ndarray]:
    """End balance and whether each plan ran out, withdrawals at the start of each year."""
    left, ran_out = np.ones(len(paths)), np.zeros(len(paths), dtype=bool)
    for k in range(paths.shape[1]):
        ran_out |= left < rate - 1e-12
        left = np.maximum(left - rate, 0) * paths[:, k]
    return left, ran_out


def smooth(paths: np.ndarray) -> np.ndarray:
    """The same paths with their compounded return earned evenly every year."""
    even = np.exp(np.log(paths).mean(axis=1))
    return np.repeat(even[:, None], paths.shape[1], axis=1)


def balance(path, rate=0.04) -> list:
    left, out = 1.0, [1.0]
    for g in path:
        left = max(left - rate, 0) * g
        out.append(left)
    return out


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
    shiller.index = shiller.index.astype(str)
    months = list(shiller.index)
    prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
    shares, bonds = shiller["Real Total Return Price"].to_numpy(), bond_index(rate, prices)

    paths = growth(shares, bonds)
    starts = pd.Index(months[: len(paths)])
    even = np.exp(np.log(paths).mean(axis=1)) - 1
    end, ran_out = run(paths, 0.04)
    end_even, ran_out_even = run(smooth(paths), 0.04)
    facts["starts"] = (len(paths), starts[0], starts[-1])
    facts["4%"] = {"ran out": int(ran_out.sum()), "share": round(float(ran_out.mean()), 4), "first": starts[ran_out][0], "last": starts[ran_out][-1],
                   "same return every year ran out": int(ran_out_even.sum()),
                   "ended below the even path": round(float((end < end_even).mean()), 3),
                   "median end": round(float(np.median(end)), 3), "median end, even": round(float(np.median(end_even)), 3)}

    # 1. two retirements with the same return
    pair = ("1923-08", "1969-01")
    names = {"1923-08": "August 1923", "1969-01": "January 1969"}
    x = [str(k) for k in range(31)]
    with_w, without = {}, {}
    for start in pair:
        i = months.index(start)
        path = paths[i]
        with_w[start] = [100 * v for v in balance(path)]
        without[start] = [100 * v for v in balance(path, 0)]
        left, count = 1.0, 0
        for g in path:
            if left < 0.04 - 1e-12:
                break
            left, count = (left - 0.04) * g, count + 1
        facts[start] = {"return per year": round(float(even[i]), 4), "end with 4%": round(float(end[i]), 3), "end without": round(float(np.prod(path)), 3),
                        "end with 4%, same return every year": round(float(end_even[i]), 3), "withdrawals paid": count,
                        "balance after 10 years": round(with_w[start][10], 1), "CAPE": round(float(shiller["CAPE"].iloc[i]), 1)}

    def pair_panel(label, title, data):
        return {"type": "line", "label": label, "title": title, "x": x, "xname": "Years after retiring",
                "series": [{"name": names[s], "data": values(data[s], 1)} for s in pair], "format": "price", "min": 0,
                "markers": [{"x": "6", "label": "1929 crash"}, {"x": "4", "label": "1973 oil shock"}]}

    out["sor-pair"] = {
        "type": "tabs",
        "title": "Two US retirements with the same return, with and without withdrawals",
        "subtitle": "Balance of a plan that starts with $100, half US shares and half ten-year bonds, in dollars of the starting month, plans starting in August 1923 and January 1969",
        "note": [RULES, BOND,
                 "Both paths earned about 5.5% a year after inflation over their 30 years. The balance is measured just before each yearly withdrawal. The 1929 crash fell in the seventh year of the 1923 plan, the 1973 oil shock in the fifth year of the 1969 plan."],
        "source": SOURCE,
        "tabs": [pair_panel("Taking $4 a year", "Balance when $4 a year plus inflation is taken out", with_w),
                 pair_panel("Taking nothing", "Balance when nothing is taken out", without)],
    }

    # 2. the order against the average, by withdrawal rate
    rates = [0.03, 0.035, 0.04, 0.045, 0.05, 0.055, 0.06, 0.065]
    real = [float(run(paths, r)[1].mean()) for r in rates]
    flat = [float(run(smooth(paths), r)[1].mean()) for r in rates]
    facts["by rate"] = {r: {"history": round(a, 3), "same return every year": round(b, 3)} for r, a, b in zip(rates, real, flat)}
    out["sor-rates"] = {
        "type": "line",
        "title": "Share of 30-year US plans that ran out of money, by first withdrawal",
        "subtitle": "Share of 1,500 starting months, January 1871 to December 1995, half US shares and half ten-year bonds, withdrawals raised with inflation",
        "x": [f"{r * 100:.1f}%" for r in rates],
        "xname": "Yearly withdrawal as a share of the starting value",
        "series": [{"name": "Returns in their real order", "data": values(real)}, {"name": "Same return every year", "data": values(flat)}],
        "format": "percent",
        "min": 0,
        "note": [RULES, SMOOTH, "At 6.5% the even path ran out more often than history: there the order of the real years helped more plans than it hurt."],
        "source": SOURCE,
    }

    # 3. the same years shuffled
    rng = np.random.default_rng(SEED)
    shuffled = np.zeros(len(paths))
    for _ in range(SHUFFLES):
        order = rng.permuted(np.tile(np.arange(30), (len(paths), 1)), axis=1)
        shuffled += run(np.take_along_axis(paths, order, axis=1), 0.04)[1]
    shuffled /= SHUFFLES
    decade = pd.Series(starts.str[:3] + "0s", index=starts)
    by_decade = pd.DataFrame({"history": ran_out, "shuffled": shuffled, "return": even}, index=starts).groupby(decade.values).mean()
    facts["shuffled"] = {"history": round(float(ran_out.mean()), 4), "shuffled": round(float(shuffled.mean()), 4),
                         "by decade": by_decade.round(3).to_dict("index")}
    out["sor-decades"] = {
        "type": "bar",
        "title": "Share of 4% plans that ran out of money, real order and shuffled order, by decade of the start",
        "subtitle": "30-year US plans of half shares and half ten-year bonds, starting months January 1871 to December 1995, shuffled order averaged over 1,000 random orders of each plan's own 30 years",
        "x": list(by_decade.index),
        "series": [{"name": "Real order", "data": values(by_decade["history"])}, {"name": "Same years, shuffled", "data": values(by_decade["shuffled"])}],
        "format": "percent",
        "min": 0,
        "note": [RULES, "Each shuffle keeps the 30 yearly returns of a plan and puts them in a random order, so the plan's compounded return stays the same. It treats the years as independent of each other, which real markets were not.",
                 "The 1990s bar covers starting months from 1990 to 1995."],
        "source": SOURCE,
    }

    # 4. one bad year, by when it comes: a calculation
    jan = [i for i, m in enumerate(months) if m.endswith("-01")]
    yearly = pd.Series([0.5 * shares[b] / shares[a] + 0.5 * bonds[b] / bonds[a] - 1 for a, b in zip(jan[:-1], jan[1:])], index=[months[a][:4] for a in jan[:-1]])
    typical, worst = float(np.exp(np.log1p(yearly).mean())), float(1 + yearly.min())
    facts["calendar years"] = {"compounded": round(typical - 1, 4), "worst": (yearly.idxmin(), round(float(yearly.min()), 4)), "worst five": yearly.nsmallest(5).round(3).to_dict()}

    def income(path):
        saved = sum(np.prod(path[k:30]) for k in range(30))
        return saved / np.sum(1 / np.cumprod(np.r_[1, path[30:59]]))

    base = income(np.full(60, typical))
    cut = []
    for k in range(60):
        path = np.full(60, typical)
        path[k] = worst
        cut.append(income(path) / base - 1)
    labels = [f"{k - 30}" if k < 30 else f"+{k - 29}" for k in range(60)]
    facts["one bad year"] = {"first year of saving": round(cut[0], 3), "last year before retiring": round(cut[29], 3), "first year retired": round(cut[30], 3),
                             "tenth year retired": round(cut[39], 3), "last year of saving minus ten": round(cut[19], 3)}
    out["sor-zone"] = {
        "type": "line",
        "area": True,
        "title": "Cut in retirement income from one bad year, by when the year comes",
        "subtitle": "Calculation: 30 years of equal yearly savings, then 30 years of equal income, every year earning the 1871 to 2025 average of a US half shares and half bonds mix except one year with the loss of 1917",
        "x": labels,
        "xname": "Year of saving (−30 to −1) or of retirement (+1 to +30)",
        "series": [{"name": "Cut in yearly income", "data": values(cut)}],
        "format": "percent",
        "note": ["A calculation, not a historical path. Every year earns about 5.1% after inflation, the compounded calendar-year return of half US shares and half ten-year bonds from 1871 to 2025, except one year that loses about 24%, the worst calendar year of that mix, 1917.",
                 "Savings go in at the start of each of the 30 years before retirement. The income is the largest equal amount after inflation that the savings can pay at the start of each of the 30 years after it."],
        "source": SOURCE,
    }

    # 5. sixteen markets
    frames = {}
    for asset in ("equity", "bonds"):
        frames[asset] = economics.get_long_run_asset_returns(asset_class=asset, real=True, accept_licence=True, rounding=None).astype(float)
        frames[asset].index = [int(str(year)[:4]) for year in frames[asset].index]
    rows = []
    for country in frames["equity"].columns:
        mixed = (1 + (frames["equity"][country] + frames["bonds"][country]) / 2).loc[:2020]
        windows = np.array([mixed.reindex(range(y, y + 30)).to_numpy() for y in mixed.index if y + 29 <= 2020])
        windows = windows[~np.isnan(windows).any(axis=1)]
        a, b = run(windows, 0.04)[1], run(smooth(windows), 0.04)[1]
        rows.append({"country": country, "starts": len(windows), "history": a.mean(), "same return every year": b.mean(), "hurt": (a & ~b).sum(), "helped": (~a & b).sum()})
    markets = pd.DataFrame(rows).set_index("country").sort_values("history", ascending=False)
    total = markets["starts"].sum()
    facts["markets"] = {"starts": int(total), "history": round(float((markets["history"] * markets["starts"]).sum() / total), 3),
                        "same return every year": round(float((markets["same return every year"] * markets["starts"]).sum() / total), 3),
                        "order hurt": round(float(markets["hurt"].sum() / total), 3), "order helped": round(float(markets["helped"].sum() / total), 3),
                        "countries worse in real order": int((markets["history"] > markets["same return every year"]).sum()),
                        "table": markets.round(3).to_dict("index")}
    out["sor-markets"] = {
        "type": "bar",
        "title": "Share of 4% plans that ran out of money in 16 markets, real order and same return every year",
        "subtitle": "30-year plans by starting year, half domestic shares and half government bonds, withdrawals raised with domestic inflation, plans that end by 2020",
        "x": list(markets.index),
        "series": [{"name": "Real order", "data": values(markets["history"])}, {"name": "Same return every year", "data": values(markets["same return every year"])}],
        "format": "percent",
        "min": 0,
        "note": ["The plan takes its first withdrawal at the start of the first year, 30 in total, and is brought back to half shares and half bonds every year. Returns are after each country's consumer prices.",
                 "Only starting years with returns in all 30 years count. Periods in which a market was closed or a series has a gap drop out, among them years around both world wars, so the worst outcomes are probably missing."],
        "source": SOURCE_JST,
    }

    # where it misleads
    cape = shiller["CAPE"].reindex(starts).dropna()
    fifth = pd.qcut(cape, 5, labels=False)
    gap = pd.Series(end - end_even, index=starts)
    facts["by CAPE fifth"] = {f"{cape[fifth == k].min():.1f} to {cape[fifth == k].max():.1f}": {"ran out": round(float(ran_out[starts.isin(fifth[fifth == k].index)].mean()), 3),
                              "median gap to even path": round(float(gap[fifth[fifth == k].index].median()), 3)} for k in range(5)}
    for label, p in (("1% yearly cost", paths * 0.99), ("all shares", growth(shares, bonds, 1.0)), ("60% shares", growth(shares, bonds, 0.6))):
        facts[label] = {"history": round(float(run(p, 0.04)[1].mean()), 3), "same return every year": round(float(run(smooth(p), 0.04)[1].mean()), 3)}
    facts["independent 30-year periods"] = round(len(paths) / 360, 1)
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

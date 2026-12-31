"""The charts of /articles/target-date-glide-path.

Writes assets/data/article-charts/target-date-glide-path.json and nothing else. Shiller's data and the
Macrohistory Database come through the Finance Toolkit without a key; the Macrohistory Database needs
its non-commercial licence accepted.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/target-date-glide-path.py

The saver puts away $1,000 a year after inflation at the start of each of 40 years and retires at the end of the
40th. The glide path holds 90% in shares for the first 15 years and then lowers it in equal steps to 50% in the
last year (a typical target-date schedule from age 25 to 65). The steady mix holds the
same share in shares every year, chosen afterwards so that its median pot equals the glide path's. Both go back to
their target mix at the start of every year.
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

SLUG = "target-date-glide-path"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Robert Shiller, US stock market data (monthly), data to 31 December 2025"
SOURCE_JST = "Jordà-Schularick-Taylor Macrohistory Database (release 6), CC BY-NC-SA 4.0, data to 2020"
YEARS = 40
SAVING = 1000
RULES = (
    "The saver puts away $1,000 a year after inflation at the start of each of 40 years and retires at the end of the "
    "40th, so $40,000 goes in. Both portfolios go back to their target mix at the start of every year. No costs or taxes."
)
BOND = (
    "Shares are Shiller's real total return price of the S&P Composite index. The bond is a ten-year US government "
    "bond bought at par at the yield of the month, held for one month and sold at the next month's yield."
)


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def glide(kind: str = "target") -> np.ndarray:
    """Share in shares in each of the 40 years of saving."""
    year = np.arange(YEARS)
    if kind == "target":
        return np.where(year < 15, 0.9, 0.9 - (year - 14) * 0.4 / 25)
    return 0.9 - year * 0.6 / (YEARS - 1)


def bond_index(rate: pd.Series, prices: pd.Series, years: int = 10) -> np.ndarray:
    before, left = rate.shift(1), 12 * years - 1
    discount = (1 + rate / 12) ** -left
    monthly = (before / rate) * (1 - discount) + discount + before / 12 - 1
    return ((1 + monthly.fillna(0)).cumprod() / prices).to_numpy()


def pots(weights, stock_growth, bond_growth) -> np.ndarray:
    """Pot at retirement per $1 a year, one value per starting point; growth arrays are (starts, years)."""
    pot = np.zeros(len(stock_growth))
    for k in range(YEARS):
        pot = (pot + 1) * (weights[k] * stock_growth[:, k] + (1 - weights[k]) * bond_growth[:, k])
    return pot


def matched(weights, stock_growth, bond_growth):
    """The steady share in shares whose median pot comes closest to that of the glide path."""
    target = np.median(pots(weights, stock_growth, bond_growth))
    grid = np.round(np.arange(0.2, 1.0001, 0.005), 3)
    medians = np.array([np.median(pots(np.full(YEARS, w), stock_growth, bond_growth)) for w in grid])
    best = int(np.argmin(np.abs(medians - target)))
    return float(grid[best]), float(medians[best] / target)


def monthly_pot(weights, shares, bonds, start) -> np.ndarray:
    """Pot at every month end of the 40 years, rebalanced once a year."""
    out, pot = [], 0.0
    for k in range(YEARS):
        pot += 1
        in_shares, in_bonds = weights[k] * pot, (1 - weights[k]) * pot
        for m in range(12):
            i = start + 12 * k + m
            in_shares *= shares[i + 1] / shares[i]
            in_bonds *= bonds[i + 1] / bonds[i]
            out.append(in_shares + in_bonds)
        pot = in_shares + in_bonds
    return np.array(out)


def worst_fall(path, years=10) -> float:
    last = path[-12 * years:]
    return float((last / np.maximum.accumulate(last) - 1).min())


def charts():
    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
    shiller.index = shiller.index.astype(str)
    shares = shiller["Real Total Return Price"].to_numpy()
    bonds = bond_index(shiller["Long Interest Rate"], shiller["Consumer Price Index"])

    starts = np.arange(len(shares) - 12 * YEARS)
    stock_growth = np.column_stack([shares[starts + 12 * (k + 1)] / shares[starts + 12 * k] for k in range(YEARS)])
    bond_growth = np.column_stack([bonds[starts + 12 * (k + 1)] / bonds[starts + 12 * k] for k in range(YEARS)])
    retire = [str(pd.Period(shiller.index[i], "M") + 12 * YEARS) for i in starts]

    path = glide()
    steady_share, fit = matched(path, stock_growth, bond_growth)
    steady = np.full(YEARS, steady_share)
    average = np.full(YEARS, round(float(path.mean()), 3))
    glide_pot = pots(path, stock_growth, bond_growth) * SAVING
    steady_pot = pots(steady, stock_growth, bond_growth) * SAVING
    average_pot = pots(average, stock_growth, bond_growth) * SAVING
    reverse_pot = pots(path[::-1], stock_growth, bond_growth) * SAVING
    shares_pot = pots(np.ones(YEARS), stock_growth, bond_growth) * SAVING

    facts = {"starts": len(starts), "first retirement": retire[0], "last retirement": retire[-1],
             "steady share": steady_share, "median fit": round(fit, 4), "average share by year": float(average[0]),
             "independent 40-year periods": (len(shares) - 1) // (12 * YEARS)}
    out = {}

    # 1. the three schedules
    out["tdg-paths"] = {
        "type": "line",
        "title": "Share in shares over 40 years of saving",
        "subtitle": "Glide path, steady mix with the same median pot and the glide path reversed, % of the portfolio, by year of saving",
        "x": list(range(1, YEARS + 1)),
        "xname": "Year of saving",
        "series": [{"name": "Glide path", "data": values(path)},
                   {"name": f"Steady {steady_share:.0%}", "data": values(steady)},
                   {"name": "Reversed", "data": values(path[::-1])}],
        "format": "percent",
        "min": 0,
        "max": 1,
        "note": ["The glide path holds 90% in shares for 15 years and then lowers the share in equal steps to 50% in the 40th year, a typical target-date schedule for a saver from age 25 to 65. The rest is in ten-year US government bonds.",
                 f"The steady share of {steady_share:.0%} was chosen after the fact: of all steady mixes it gives the median pot closest to the glide path's over the {len(starts):,} US starting months. Averaged over the 40 years the glide path holds {path.mean():.0%} in shares, but because the pot is largest in the last years, it holds less than that in most of the money."],
        "source": SOURCE,
    }

    # 2. the range of outcomes
    quantiles = [0.1, 0.25, 0.5, 0.75, 0.9]
    labels = ["10th percentile", "25th percentile", "Median", "75th percentile", "90th percentile"]

    def q(pot):
        return values([np.quantile(pot, x) for x in quantiles], 0)

    out["tdg-range"] = {
        "type": "tabs",
        "title": "Real savings at retirement after 40 years of $1,000 a year",
        "tabs": [
            {"type": "bar", "label": "Same median",
             "subtitle": f"US, dollars after inflation, retirements from {pd.Period(retire[0]).strftime('%B %Y')} to December 2025, by percentile",
             "x": labels, "series": [{"name": "Glide path", "data": q(glide_pot)}, {"name": f"Steady {steady_share:.0%}", "data": q(steady_pot)}],
             "format": "usd", "min": 0},
            {"type": "bar", "label": "Same average by year, reversed",
             "subtitle": f"US, dollars after inflation, retirements from {pd.Period(retire[0]).strftime('%B %Y')} to December 2025, by percentile",
             "x": labels, "series": [{"name": "Glide path", "data": q(glide_pot)}, {"name": f"Steady {average[0]:.0%}", "data": q(average_pot)}, {"name": "Reversed", "data": q(reverse_pot)}],
             "format": "usd", "min": 0},
        ],
        "note": [RULES, BOND,
                 f"The 10th percentile is the pot that one in ten of the {len(starts):,} retirements (one per starting month) ended below. Starting months a month apart share almost all of their years, so the record holds only three separate 40-year periods."],
        "source": SOURCE,
    }
    out["tdg-range"]["note"].append(
        f"With less than $100,000 at retirement: {(glide_pot < 100000).mean():.0%} of glide path savers and {(steady_pot < 100000).mean():.0%} with the steady mix.")
    for name, pot in (("glide", glide_pot), ("steady", steady_pot), ("average", average_pot), ("reverse", reverse_pot), ("all shares", shares_pot)):
        facts[name] = {"p01": round(float(np.quantile(pot, 0.01))), "p05": round(float(np.quantile(pot, 0.05))), "p10": round(float(np.quantile(pot, 0.1))),
                       "median": round(float(np.median(pot))), "below 100k": round(float((pot < 100000).mean()), 3), "p90": round(float(np.quantile(pot, 0.9))), "min": round(float(pot.min())),
                       "min at retirement": retire[int(np.argmin(pot))]}

    # 3. the worst fall in the last ten years before retirement
    fall_glide = np.array([worst_fall(monthly_pot(path, shares, bonds, i)) for i in starts])
    fall_steady = np.array([worst_fall(monthly_pot(steady, shares, bonds, i)) for i in starts])
    fall_shares = np.array([worst_fall(monthly_pot(np.ones(YEARS), shares, bonds, i)) for i in starts])
    out["tdg-falls"] = {
        "type": "line",
        "title": "Largest fall in the savings during the last ten years before retirement",
        "subtitle": "US, % below the highest value reached in those ten years, after inflation, by month of retirement, 1911 to 2025",
        "x": retire,
        "series": [{"name": "Glide path", "data": values(fall_glide)}, {"name": f"Steady {steady_share:.0%}", "data": values(fall_steady)}],
        "format": "percent",
        "markers": [{"x": "1932-06", "label": "1932"}, {"x": "1974-12", "label": "1974"}, {"x": "2009-02", "label": "2009"}],
        "note": ["The fall is measured on the month-end value of the pot, after inflation, including the new savings that go in at the start of each year, which soften it a little.", RULES],
        "source": SOURCE,
    }
    facts["last ten years"] = {"median fall glide": round(float(np.median(fall_glide)), 3), "median fall steady": round(float(np.median(fall_steady)), 3),
                               "median fall all shares": round(float(np.median(fall_shares)), 3),
                               "worst glide": round(float(fall_glide.min()), 3), "worst steady": round(float(fall_steady.min()), 3),
                               "worst all shares": round(float(fall_shares.min()), 3),
                               "glide smaller fall": round(float((fall_glide > fall_steady).mean()), 3)}

    # 4. the glide path's lead by month of retirement
    lead = pd.Series(glide_pot / steady_pot - 1, index=retire)
    out["tdg-lead"] = {
        "type": "line",
        "title": "Savings at retirement with the glide path against the steady mix",
        "subtitle": f"US, % more (or less) than with a steady {steady_share:.0%} in shares, after inflation, by month of retirement, 1911 to 2025",
        "x": retire,
        "series": [{"name": "Glide path against steady mix", "data": values(lead)}],
        "area": True,
        "format": "percent",
        "markers": [{"x": "1929-09", "label": "1929"}, {"x": "1974-12", "label": "1974"}, {"x": "2008-12", "label": "2008"}, {"x": "2022-12", "label": "2022"}],
        "note": [RULES, BOND],
        "source": SOURCE,
    }
    facts["lead"] = {d: round(float(lead[d]), 3) for d in ("1920-12", "1929-09", "1932-06", "1974-12", "1982-07", "2000-03", "2008-12", "2009-02", "2022-12", "2025-12")}
    facts["lead"]["share ahead"] = round(float((lead > 0).mean()), 3)
    facts["lead"]["max"] = [lead.idxmax(), round(float(lead.max()), 3)]
    facts["lead"]["min"] = [lead.idxmin(), round(float(lead.min()), 3)]

    # where it misleads: the two halves of the record and a straight-line glide path
    halves = {}
    for label, first, last in (("retired 1911-1968", "1911-01", "1968-12"), ("retired 1969-2025", "1969-01", "2025-12")):
        inside = (lead.index >= first) & (lead.index <= last)
        halves[label] = {"glide p10": round(float(np.quantile(glide_pot[inside], 0.1))), "steady p10": round(float(np.quantile(steady_pot[inside], 0.1))),
                         "glide median": round(float(np.median(glide_pot[inside]))), "steady median": round(float(np.median(steady_pot[inside])))}
    facts["halves"] = halves
    line = glide("line")
    line_share, line_fit = matched(line, stock_growth, bond_growth)
    line_pot, line_steady = pots(line, stock_growth, bond_growth) * SAVING, pots(np.full(YEARS, line_share), stock_growth, bond_growth) * SAVING
    facts["straight line 90 to 30"] = {"steady share": line_share, "fit": round(line_fit, 4),
                                       "glide p10": round(float(np.quantile(line_pot, 0.1))), "steady p10": round(float(np.quantile(line_steady, 0.1))),
                                       "glide p90": round(float(np.quantile(line_pot, 0.9))), "steady p90": round(float(np.quantile(line_steady, 0.9)))}

    # 5. sixteen markets
    jst = Economics(start_date="1870-01-01", end_date="2020-12-31")
    equity = jst.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None).astype(float)
    govt = jst.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True, rounding=None).astype(float)
    equity.index = govt.index = [int(str(y)[:4]) for y in equity.index]
    rows = {}
    for country in equity.columns:
        windows = [(equity[country].reindex(range(y, y + YEARS)).to_numpy(), govt[country].reindex(range(y, y + YEARS)).to_numpy())
                   for y in equity.index if y + YEARS - 1 <= 2020]
        windows = [w for w in windows if not (np.isnan(w[0]).any() or np.isnan(w[1]).any())]
        sg, bg = 1 + np.array([w[0] for w in windows]), 1 + np.array([w[1] for w in windows])
        share, fit = matched(path, sg, bg)
        g_pot, s_pot, a_pot = pots(path, sg, bg), pots(np.full(YEARS, share), sg, bg), pots(np.ones(YEARS), sg, bg)
        rows[country] = {"windows": len(windows), "steady share": share, "fit": round(fit, 3),
                         "worst tenth": np.quantile(g_pot, 0.1) / np.quantile(s_pot, 0.1) - 1,
                         "best tenth": np.quantile(g_pot, 0.9) / np.quantile(s_pot, 0.9) - 1,
                         "all shares worst tenth": np.quantile(a_pot, 0.1) / np.quantile(g_pot, 0.1) - 1}
    markets = pd.DataFrame(rows).T
    usable = markets[(markets["fit"] - 1).abs() <= 0.01].sort_values("worst tenth", ascending=False)
    out["tdg-markets"] = {
        "type": "hbar",
        "title": "10th percentile of savings at retirement, glide path against a steady mix, in 15 markets",
        "subtitle": "% more (or less) than with the steady mix that has the same median pot, after domestic inflation, 40-year savers retiring by 2020",
        "x": list(usable.index),
        "series": [{"name": "Glide path against steady mix", "data": values(usable["worst tenth"].astype(float))}],
        "format": "percent",
        "highlight": list(usable.index).index("United States"),
        "note": ["Each market gets its own steady mix, the one whose median pot is closest to the glide path's in that market. Japan is left out: no steady mix came within 1% of its glide path's median.",
                 "Savers start in every calendar year with returns in all 40 years; periods in which a market was closed or a series has a gap drop out. Savings go in at the start of each year, and both portfolios go back to their target mix every year."],
        "source": SOURCE_JST,
    }
    facts["markets"] = markets.astype(float).round(3).to_dict(orient="index")
    facts["markets better"] = int((usable["worst tenth"] > 0).sum())
    facts["markets used"] = len(usable)
    facts["markets median"] = round(float(usable["worst tenth"].median()), 3)
    facts["markets all shares behind glide in worst tenth"] = int((markets["all shares worst tenth"] < 0).sum())
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

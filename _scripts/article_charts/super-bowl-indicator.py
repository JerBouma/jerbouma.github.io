"""The charts of /articles/super-bowl-indicator.

Writes assets/data/article-charts/super-bowl-indicator.json and nothing else. S&P 500 prices come through the
Finance Toolkit from Yahoo Finance, enforced because its history of the index goes back further than
FinancialModelingPrep's; Kenneth French's daily factors come through the Finance Toolkit as well. The Super Bowl
winners are written out below (Super Bowl I in January 1967 to LIX in February 2025).

The rule: a win by a team from the old NFL (the NFC, plus the Baltimore/Indianapolis Colts and Pittsburgh Steelers,
which moved to the AFC in 1970) says the S&P 500 rises that calendar year; a win by a team from the old AFL (the
rest of the AFC) says it falls. Leonard Koppett noticed the pattern in 1978, after the game of January 1978, so the
years he could see are 1967 to 1977. Thomas Krueger and William Kennedy published their test in 1990.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/super-bowl-indicator.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "super-bowl-indicator"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (year-end prices) via Yahoo Finance; Super Bowl results; data to 31 December 2025"
SOURCE_SIM = "S&P Dow Jones Indices, S&P 500 (year-end prices) via Yahoo Finance; 10,000 simulated coin tosses per year; data to 31 December 2025"
SOURCE_FRENCH_ONLY = "Kenneth French Data Library, Fama/French research factors (daily); Super Bowl results; data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily); S&P 500 via Yahoo Finance; Super Bowl results; data to 31 December 2025"
COST = 0.0025  # assumed cost per switch, out of the market at the end of February and back in at the end of December

# winner of each Super Bowl by the calendar year it was played in: N = old NFL (NFC, Colts and Steelers), A = old AFL
WINNERS = {
    1967: ("Packers", "N"), 1968: ("Packers", "N"), 1969: ("Jets", "A"), 1970: ("Chiefs", "A"),
    1971: ("Colts", "N*"), 1972: ("Cowboys", "N"), 1973: ("Dolphins", "A"), 1974: ("Dolphins", "A"),
    1975: ("Steelers", "N*"), 1976: ("Steelers", "N*"), 1977: ("Raiders", "A"), 1978: ("Cowboys", "N"),
    1979: ("Steelers", "N*"), 1980: ("Steelers", "N*"), 1981: ("Raiders", "A"), 1982: ("49ers", "N"),
    1983: ("Washington", "N"), 1984: ("Raiders", "A"), 1985: ("49ers", "N"), 1986: ("Bears", "N"),
    1987: ("Giants", "N"), 1988: ("Washington", "N"), 1989: ("49ers", "N"), 1990: ("49ers", "N"),
    1991: ("Giants", "N"), 1992: ("Washington", "N"), 1993: ("Cowboys", "N"), 1994: ("Cowboys", "N"),
    1995: ("49ers", "N"), 1996: ("Cowboys", "N"), 1997: ("Packers", "N"), 1998: ("Broncos", "A"),
    1999: ("Broncos", "A"), 2000: ("Rams", "N"), 2001: ("Ravens", "A"), 2002: ("Patriots", "A"),
    2003: ("Buccaneers", "N"), 2004: ("Patriots", "A"), 2005: ("Patriots", "A"), 2006: ("Steelers", "N*"),
    2007: ("Colts", "N*"), 2008: ("Giants", "N"), 2009: ("Steelers", "N*"), 2010: ("Saints", "N"),
    2011: ("Packers", "N"), 2012: ("Giants", "N"), 2013: ("Ravens", "A"), 2014: ("Seahawks", "N"),
    2015: ("Patriots", "A"), 2016: ("Broncos", "A"), 2017: ("Patriots", "A"), 2018: ("Eagles", "N"),
    2019: ("Patriots", "A"), 2020: ("Chiefs", "A"), 2021: ("Buccaneers", "N"), 2022: ("Rams", "N"),
    2023: ("Chiefs", "A"), 2024: ("Chiefs", "A"), 2025: ("Eagles", "N"),
}
PERIODS = {"1967 to 1977": (1967, 1977), "1978 to 2025": (1978, 2025), "1990 to 2025": (1990, 2025)}


def values(series, digits: int = 5) -> list:
    return [None if v is None or pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt="percent", **extra) -> dict:
    spec = {"type": kind, "title": title, "x": [str(label) for label in x], "series": series, "format": fmt}
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def per_year(returns) -> float:
    returns = pd.Series(returns)
    return (1 + returns).prod() ** (1 / len(returns)) - 1


def charts() -> dict:
    out = {}
    numbers = {}

    toolkit = Toolkit(["^GSPC"], start_date="1965-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    yearly = toolkit.get_historical_data(period="yearly")["Close"]
    yearly.index = yearly.index.year
    monthly = toolkit.get_historical_data(period="monthly")["Close"]

    years = pd.DataFrame(WINNERS, index=["Team", "League"]).T
    years.index = years.index.astype(int)
    years["Return"] = yearly.pct_change().loc[1967:2025]
    # from the end of February, after the game, to the end of December
    years["After the game"] = [monthly.loc[f"{y}-12"] / monthly.loc[f"{y}-02"] - 1 for y in years.index]
    years["Signal"] = years["League"].str.startswith("N")
    years["Strict"] = years["League"] == "N"
    years["Ravens as NFL"] = years["Signal"] | (years["Team"] == "Ravens")
    years["Up"] = years["Return"] > 0

    def score(x: pd.DataFrame, signal="Signal", outcome="Return") -> dict:
        up = x[outcome] > 0
        nfl, afl = x[outcome][x[signal]], x[outcome][~x[signal]]
        t = stats.ttest_ind(nfl, afl, equal_var=False).statistic if len(afl) > 1 and len(nfl) > 1 else np.nan
        return {
            "n": len(x), "right": int((x[signal] == up).sum()), "up": int(up.sum()),
            "nfl": nfl.mean(), "afl": afl.mean(), "n_nfl": len(nfl), "n_afl": len(afl), "t": t,
        }

    s = {label: score(years.loc[a:b]) for label, (a, b) in {**PERIODS, "1967 to 2025": (1967, 2025), "1967 to 1989": (1967, 1989)}.items()}
    numbers["score"] = s

    # --- every year: the S&P 500 and who won ---
    nfl_years = years["Return"].where(years["Signal"])
    afl_years = years["Return"].where(~years["Signal"])
    misses = years.index[years["Signal"] != years["Up"]]
    out["sbi-years"] = {
        "title": "The S&P 500 in each Super Bowl year",
        "subtitle": "Price change of the S&P 500 per calendar year by the league of the Super Bowl winner, 1967 to 2025",
        "note": [
            f"Old NFL means a team of the NFC or one of the original NFL teams that moved to the AFC in 1970 (the Colts and the Steelers); old AFL means the rest of the AFC. The rule says the market rises after an old-NFL win and falls after an old-AFL win.",
            f"From 1967 to 1977, the years Leonard Koppett could see when he noticed the pattern in 1978, the rule was right in {s['1967 to 1977']['right']} of {s['1967 to 1977']['n']} years. The one miss was 1970, when the S&P 500 rose {years.loc[1970, 'Return']:.1%} after a win by the Kansas City Chiefs.",
            "Published counts can differ from these, depending on the index used and on how teams are classified.",
        ],
        "source": SOURCE_SP,
        **chart(
            "bar",
            "The S&P 500 in each Super Bowl year",
            years.index,
            [
                {"name": "Old NFL team won", "data": values(nfl_years, 4)},
                {"name": "Old AFL team won", "data": values(afl_years, 4)},
            ],
            stack=True,
            markers=[{"x": "1978", "label": "Koppett"}, {"x": "1990", "label": "Krueger and Kennedy"}],
        ),
    }

    # --- the rule with and without the Colts and Steelers, against saying up every year ---
    def rule_tab(label, a, b):
        x = years.loc[a:b]
        n = len(x)
        return tab(
            label,
            chart(
                "bar",
                "Years called right",
                ["Rule with the Colts and Steelers as NFL", "Rule by conference only", "Saying 'up' every year"],
                [{"name": "Years called right", "data": values([(x["Signal"] == x["Up"]).mean(), (x["Strict"] == x["Up"]).mean(), x["Up"].mean()], 4)}],
            ),
        )

    strict = {label: score(years.loc[a:b], "Strict") for label, (a, b) in PERIODS.items()}
    numbers["strict"] = strict
    out["sbi-rules"] = {
        "type": "tabs",
        "title": "Years called right",
        "subtitle": "Share of years in which the Super Bowl rule called the sign of the S&P 500's calendar-year price change right, with and without the Colts and Steelers counted as NFL teams, against saying 'up' every year",
        "note": [
            f"1967 to 1977: {s['1967 to 1977']['right']} of 11 years right with the Colts and Steelers counted as NFL teams, {strict['1967 to 1977']['right']} of 11 by conference only, and the S&P 500 rose in {s['1967 to 1977']['up']} of 11. The Colts won in 1971 and the Steelers in 1975 and 1976, all years in which the index rose.",
            f"1978 to 2025: {s['1978 to 2025']['right']} of 48 with the Colts and Steelers, {strict['1978 to 2025']['right']} of 48 by conference only, and the index rose in {s['1978 to 2025']['up']} of 48.",
        ],
        "source": SOURCE_SP,
        "tabs": [rule_tab(label, a, b) for label, (a, b) in PERIODS.items() if label != "1990 to 2025"],
    }

    # --- the average year after each league won ---
    out["sbi-after"] = {
        "title": "The average year after each league won",
        "subtitle": "Average calendar-year price change of the S&P 500 after a Super Bowl win by an old-NFL team and by an old-AFL team, per period",
        "note": [
            f"1967 to 1977: {s['1967 to 1977']['nfl']:.1%} after {s['1967 to 1977']['n_nfl']} old-NFL wins and {s['1967 to 1977']['afl']:.1%} after {s['1967 to 1977']['n_afl']} old-AFL wins (t-value {s['1967 to 1977']['t']:.1f}). 1978 to 2025: {s['1978 to 2025']['nfl']:.1%} after {s['1978 to 2025']['n_nfl']} and {s['1978 to 2025']['afl']:.1%} after {s['1978 to 2025']['n_afl']} (t-value {s['1978 to 2025']['t']:.1f}). 1990 to 2025: {s['1990 to 2025']['nfl']:.1%} after {s['1990 to 2025']['n_nfl']} and {s['1990 to 2025']['afl']:.1%} after {s['1990 to 2025']['n_afl']} (t-value {s['1990 to 2025']['t']:.1f}).",
            f"Over all years from 1967 to 2025 the averages were {s['1967 to 2025']['nfl']:.1%} and {s['1967 to 2025']['afl']:.1%} (t-value {s['1967 to 2025']['t']:.1f}), a gap that comes from the years before 1978. The t-values allow for different variances in both groups; I call a gap too large to be chance from a t-value of 2.",
        ],
        "source": SOURCE_SP,
        **chart(
            "bar",
            "The average year after each league won",
            list(PERIODS),
            [
                {"name": "After an old-NFL win", "data": values([s[p]["nfl"] for p in PERIODS], 3)},
                {"name": "After an old-AFL win", "data": values([s[p]["afl"] for p in PERIODS], 3)},
            ],
        ),
    }

    # --- ten thousand coins: the best ones before 1978, and what they did afterwards ---
    rng = np.random.default_rng(1978)
    coins = rng.integers(0, 2, size=(10_000, len(years))).astype(bool)
    right = coins == years["Up"].to_numpy()
    early = right[:, years.index <= 1977].sum(axis=1)
    late = right[:, years.index >= 1978].sum(axis=1)
    lucky = early >= s["1967 to 1977"]["right"]
    counts_early = np.bincount(early, minlength=12)
    counts_late = np.bincount(late[lucky], minlength=49)
    numbers["coins"] = {
        "lucky": int(lucky.sum()), "late_mean": late[lucky].mean() / 48, "late_best": int(late[lucky].max()),
        "beat_always_up": int((late[lucky] >= s["1978 to 2025"]["up"]).sum()), "beat_rule": int((late[lucky] >= s["1978 to 2025"]["right"]).sum()),
    }
    out["sbi-coins"] = {
        "type": "tabs",
        "title": "Ten thousand coins as market forecasts",
        "subtitle": "Number of simulated coins by the years they called the S&P 500's calendar-year direction right: all 10,000 in 1967 to 1977, and the coins that called 10 or 11 of those years right, in 1978 to 2025",
        "note": [
            f"Each coin is tossed once a year, heads for up and tails for down. Of the 10,000 coins, {lucky.sum()} called 10 or 11 of the 11 years from 1967 to 1977 right, as many as the Super Bowl rule. From 1978 to 2025 those coins called on average {late[lucky].mean():.1f} of 48 years right, about half; the best one {late[lucky].max()}. The Super Bowl rule called {s['1978 to 2025']['right']}.",
            "With a fixed seed (1978) the simulation gives the same coins every time; another seed moves the counts by a few coins.",
        ],
        "source": SOURCE_SIM,
        "tabs": [
            tab("1967 to 1977, all coins", chart("bar", "Ten thousand coins as market forecasts", [f"{k} of 11" for k in range(12)], [{"name": "Coins", "data": [int(v) for v in counts_early]}], fmt="number")),
            tab(
                "1978 to 2025, the best coins",
                chart("bar", "Ten thousand coins as market forecasts", [f"{k}" for k in range(15, 36)], [{"name": "Coins", "data": [int(v) for v in counts_late[15:36]]}], fmt="number", xname="Years called right of 48"),
            ),
        ],
    }
    assert counts_late[:15].sum() == 0 and counts_late[36:].sum() == 0

    # --- trading on the game: bills from March to December after an old-AFL win ---
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
    month = factors.index.asfreq("M")
    market = (1 + factors["Mkt-RF"] + factors["RF"]).groupby(month).prod() - 1
    bills = (1 + factors["RF"]).groupby(month).prod() - 1
    rows = []
    for year in years.index:
        m, b = market.loc[str(year)].to_numpy(), bills.loc[str(year)].to_numpy()
        held = np.prod(1 + m) - 1
        if years.loc[year, "Signal"]:
            switched = after_costs = held
        else:
            switched = np.prod(1 + m[:2]) * np.prod(1 + b[2:]) - 1
            after_costs = (1 + switched) * (1 - 2 * COST) - 1
        rows.append((year, held, switched, after_costs))
    cash = pd.DataFrame(rows, columns=["Year", "Held", "Switched", "After costs"]).set_index("Year")
    numbers["cash"] = {label: {k: per_year(cash.loc[a:b, k]) for k in cash} for label, (a, b) in {"1967 to 1989": (1967, 1989), "1990 to 2025": (1990, 2025), "1967 to 2025": (1967, 2025)}.items()}
    growth = (1 + cash[["Held", "Switched"]]).cumprod()
    growth.loc[1966] = 1.0
    growth = growth.sort_index()
    c = numbers["cash"]
    out["sbi-cash"] = {
        "title": "Trading on the Super Bowl",
        "subtitle": "Growth of 1 dollar in the US stock market, held all year and with Treasury bills from March to December after an old-AFL win, end of 1966 to end of 2025, log scale",
        "note": [
            f"Per year, 1967 to 1989: {c['1967 to 1989']['Switched']:.1%} for the rule against {c['1967 to 1989']['Held']:.1%} held. 1990 to 2025: {c['1990 to 2025']['Switched']:.1%} against {c['1990 to 2025']['Held']:.1%}. 1967 to 2025: {c['1967 to 2025']['Switched']:.1%} against {c['1967 to 2025']['Held']:.1%}, or {c['1967 to 2025']['After costs']:.1%} for the rule with an assumed cost of 0.25% per switch, which is not a measured cost.",
            "The market is Kenneth French's value-weighted return of all US shares with dividends; bills are one-month Treasury bills. The rule stays in shares in January and February, because the game is played in late January or early February.",
        ],
        "source": SOURCE_FRENCH_ONLY,
        **chart(
            "line",
            "Trading on the Super Bowl",
            growth.index,
            [
                {"name": "Held all year", "data": values(growth["Held"], 3)},
                {"name": "Bills after an old-AFL win", "data": values(growth["Switched"], 3)},
            ],
            fmt="number",
            log=True,
            markers=[{"x": "1978", "label": "Koppett"}, {"x": "1990", "label": "Krueger and Kennedy"}],
        ),
    }

    # --- how the score moves with the choices behind it ---
    variants = {
        "Calendar year, price": ("Signal", "Return"),
        "After the game, price": ("Signal", "After the game"),
        "Calendar year, with dividends": ("Signal", "Total"),
        "Ravens counted as NFL": ("Ravens as NFL", "Return"),
    }
    years["Total"] = cash["Held"]
    checks = {label: {p: score(years.loc[a:b], sig, outcome) for p, (a, b) in PERIODS.items()} for label, (sig, outcome) in variants.items()}
    numbers["checks"] = checks
    out["sbi-checks"] = {
        "type": "tabs",
        "title": "The score under other choices",
        "subtitle": "Share of years the Super Bowl rule called right, by how the market's year is measured and how the Ravens are counted, against saying 'up' every year",
        "note": [
            "After the game means the S&P 500's price change from the end of February to the end of December, so the weeks before the game don't count. With dividends uses Kenneth French's US market return. The Ravens, AFC champions in 2001 and 2013, took over the Cleveland Browns' players in 1996, but the Browns' name and record stayed in Cleveland.",
            "; ".join(f"{label}: {v['1967 to 1977']['right']} of 11 in 1967 to 1977 (up {v['1967 to 1977']['up']}), {v['1978 to 2025']['right']} of 48 in 1978 to 2025 (up {v['1978 to 2025']['up']})" for label, v in checks.items()) + ".",
        ],
        "source": SOURCE_FRENCH,
        "tabs": [
            tab(
                p,
                chart(
                    "bar",
                    "The score under other choices",
                    list(variants),
                    [
                        {"name": "Super Bowl rule", "data": values([checks[label][p]["right"] / checks[label][p]["n"] for label in variants], 4)},
                        {"name": "Saying 'up' every year", "data": values([checks[label][p]["up"] / checks[label][p]["n"] for label in variants], 4)},
                    ],
                ),
            )
            for p in ["1967 to 1977", "1978 to 2025"]
        ],
    }

    print(json.dumps(numbers, indent=1, default=lambda v: round(float(v), 4)))
    print("misses", list(misses))
    return out


if __name__ == "__main__":
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False))
    print(f"wrote {OUTPUT}")

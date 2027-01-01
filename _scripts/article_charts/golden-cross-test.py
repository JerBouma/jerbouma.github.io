"""The charts of /articles/golden-cross-test.

Writes assets/data/article-charts/golden-cross-test.json and nothing else. The daily closes of the S&P 500, their
50-day and 200-day averages and the golden and death crosses come through the Finance Toolkit, the daily returns of
the US and three other stock markets and of Treasury bills from Kenneth French's factor files:

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/golden-cross-test.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "golden-cross-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END, SPLIT, COST = "1928-11-01", "2025-12-31", "1987-01-01", 0.001
SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via Yahoo Finance; Kenneth French Data Library, US stock market and Treasury bill returns, data to 31 December 2025"
INDEX_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via Yahoo Finance, data to 31 December 2025"
PERIOD = "November 1928 to December 2025"
BEFORE, AFTER = "1928 to 1986", "1987 to 2025"
HOLD, CROSS, DMA, MIX = "Held all the time", "Golden cross rule", "200-day rule", "Fixed mix"
REGIONS = {"Europe": "Europe", "Japan": "Japan", "Asia Pacific ex Japan": "Asia_Pacific_ex_Japan"}
PAIRS = ((5, 200), (20, 100), (20, 200), (50, 150), (50, 200), (50, 250), (100, 200), (100, 300))


def french(name: str) -> tuple[pd.Series, pd.Series]:
    data = obtain_fama_and_french_dataset(KEN_FRENCH_URL + name)
    data = data[~data.index.duplicated()].loc[:END]
    return data["Mkt-RF"] + data["RF"], data["RF"]


def position(state: pd.Series, days) -> pd.Series:
    """The state of a close, held from the next trading day (Saturdays before 1952 keep the last one)."""
    return state.reindex(days).ffill().shift(1)


def above(fast: pd.Series, slow: pd.Series) -> pd.Series:
    return (fast > slow).astype(float).where(slow.notna() & fast.notna())


def follow(held, market, bills, cost=COST) -> pd.Series:
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def days_per_year(returns) -> float:
    return len(returns) / (((returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1) / 365.25)


def yearly(returns) -> float:
    return (1 + returns).prod() ** (days_per_year(returns) / len(returns)) - 1


def largest_fall(returns) -> float:
    value = (1 + returns).cumprod()
    return float((value / np.maximum(value.cummax(), 1) - 1).min())


def t_gap(a, b) -> float:
    d = np.log1p(a) - np.log1p(b)
    return float(d.mean() / d.std() * len(d) ** 0.5)


def next_days(returns: pd.Series, days: int) -> pd.Series:
    """Compound return over the next `days` trading days, starting the day after."""
    log = np.log1p(returns)
    return np.expm1(log[::-1].rolling(days).sum()[::-1].shift(-1))


def chart(kind, label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def charts():
    out, facts = {}, {}
    toolkit = Toolkit(["^GSPC"], api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"], start_date="1927-12-30", end_date=END, enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    fast = toolkit.technicals.get_moving_average(window=50, close_column="Close").squeeze().reindex(close.index)
    slow = toolkit.technicals.get_moving_average(window=200, close_column="Close").squeeze().reindex(close.index)
    assert (slow - close.rolling(200).mean()).abs().max() < 0.001 and (fast - close.rolling(50).mean()).abs().max() < 0.001
    signals = toolkit.technicals.get_signals(close_column="Close")[("Moving Average Crossover", "^GSPC")].reindex(close.index)
    crosses = signals[signals.fillna(0) != 0]
    # the crosses of the Toolkit are the days the 50-day average moves to the other side of the 200-day one
    own = above(fast, slow).diff()
    assert crosses.equals(own[own.fillna(0) != 0].astype(crosses.dtype))
    crosses = crosses.loc[START:]
    all_market, all_bills = french("F-F_Research_Data_Factors_daily_CSV.zip")
    days = all_market.index
    market, bills = all_market.loc[START:END], all_bills.loc[START:END]
    held = position(above(fast, slow), days).loc[START:END]
    held_dma = position(above(close, slow), days).loc[START:END]
    assert not held.isna().any() and not held_dma.isna().any()
    rule, dma = follow(held, market, bills), follow(held_dma, market, bills)
    facts["crosses"] = {"golden": int((crosses == 1).sum()), "death": int((crosses == -1).sum()), "last": {str(k): int(v) for k, v in crosses.loc["2018":].items()}}

    # 1. early 2020 and the switches per year by decade
    window = pd.DataFrame({"S&P 500": close, "50-day average": fast, "200-day average": slow}).loc["2019-07-01":"2020-12-31"]
    window.index = [str(i) for i in window.index]
    low = close.loc["2020-02-01":"2020-06-30"].idxmin()
    death_2020 = crosses.loc["2020"][crosses.loc["2020"] == -1].index[0]
    golden_2020 = crosses.loc["2020"][crosses.loc["2020"] == 1].index[0]
    facts["2020"] = {"peak to low": float(close[low] / close.loc["2020-01-01":str(low)].max() - 1), "low": str(low), "death": str(death_2020), "golden": str(golden_2020),
                     "low to death": float(close[death_2020] / close[low] - 1), "death to golden": float(close[golden_2020] / close[death_2020] - 1)}
    decade = held.index.year // 10 * 10
    per_decade = pd.DataFrame({CROSS: held.diff().abs().fillna(0).groupby(decade).sum(), DMA: held_dma.diff().abs().fillna(0).groupby(decade).sum()})
    years = held.groupby(decade).size() / held.groupby(decade).apply(days_per_year)
    per_decade = per_decade.div(years, axis=0)
    per_decade.index = [f"{d}s" if d not in (1920, 2020) else ("1928 to 1929" if d == 1920 else "2020 to 2025") for d in per_decade.index]
    per_decade = per_decade.loc[[i for i in per_decade.index if i != "1928 to 1929"]]
    facts["switches"] = {"cross per year": float(held.diff().abs().sum() / (len(held) / days_per_year(held))), "dma per year": float(held_dma.diff().abs().sum() / (len(held_dma) / days_per_year(held_dma))),
                         "cross total": int(held.diff().abs().sum()), "dma total": int(held_dma.diff().abs().sum())}
    out["gc-crosses"] = {
        "type": "tabs", "title": "The S&P 500 and its 50-day and 200-day averages", "source": INDEX_SOURCE,
        "note": ["A golden cross is the day the 50-day average of the S&P 500's close rises above its 200-day average, and a death cross the day it falls below it. Both are simple averages of the closing prices of the past 50 and 200 trading days.",
                 f"From November 1928 to December 2025 the index had {facts['crosses']['golden']} golden crosses and {facts['crosses']['death']} death crosses. In 2020 the index reached its low on {pd.Period(low).strftime('%d %B').lstrip('0')}, the death cross came on {pd.Period(death_2020).strftime('%d %B').lstrip('0')} and the golden cross on {pd.Period(golden_2020).strftime('%d %B').lstrip('0')}.",
                 "The second tab counts the switches into and out of shares per year: for the golden cross rule a cross of the two averages, for the 200-day rule a close on the other side of the 200-day average. The first decade shown is the 1930s; the 14 months from November 1928 are left out."],
        "tabs": [chart("line", "2019 to 2020", "The S&P 500 and its 50-day and 200-day averages", window, "price", 2, subtitle="Daily close and simple moving averages of the past 50 and 200 closes, July 2019 to December 2020",
                       markers=[{"x": str(death_2020), "label": "Death cross"}, {"x": str(golden_2020), "label": "Golden cross"}]),
                 chart("bar", "Switches per year", "Switches per year of the golden cross rule and the 200-day rule", per_decade, "number", 2, subtitle="Average number of switches between shares and Treasury bills per year, by decade, November 1928 to December 2025")],
    }

    # 2. the next 12 months after a golden cross, any day and a death cross
    horizon = {}
    index = market.index
    on = lambda d: index[index.searchsorted(d)]
    after = {}
    for n in (126, 252):
        f = next_days(market, n)
        last = index[-n - 1]
        for name, (a, z) in {BEFORE: (START, "1986-12-31"), AFTER: (SPLIT, END), "all": (START, END)}.items():
            part = crosses.loc[a:z]
            g = [on(d) for d, s in part.items() if s == 1 and on(d) <= last]
            dd = [on(d) for d, s in part.items() if s == -1 and on(d) <= last]
            base = f.loc[a:z][f.loc[a:z].index <= last]
            dummies = pd.DataFrame({"g": base.index.isin(g), "d": base.index.isin(dd)}, index=base.index).astype(float)
            fit = sm.OLS(base.values, sm.add_constant(dummies).values).fit(cov_type="HAC", cov_kwds={"maxlags": n})
            after[(n, name)] = {"Golden cross": float(f[g].mean()), "Any day": float(base.mean()), "Death cross": float(f[dd].mean()), "n golden": len(g), "n death": len(dd),
                                "t golden": float(fit.tvalues[1]), "t death": float(fit.tvalues[2]), "golden up": float((f[g] > 0).mean()), "death up": float((f[dd] > 0).mean())}
    facts["after"] = {f"{n} {k}": v for (n, k), v in after.items()}
    bars = pd.DataFrame({name: {k: after[(252, name)][k] for k in ("Golden cross", "Any day", "Death cross")} for name in (BEFORE, AFTER)})
    out["gc-after"] = {
        **chart("bar", "", "The US stock market in the 12 months after a cross", bars, cards=False),
        "subtitle": "Average compound return with dividends over the next 252 trading days, crosses of the S&P 500's averages, 1928 to 1986 and 1987 to 2025",
        "source": SOURCE,
        "note": [f"The return is that of the whole US stock market with dividends, from the day after the cross until 252 trading days later, about a year. Windows run to 31 December 2025, so a cross counts only if a full year follows it. Up to 1986 there were {after[(252, BEFORE)]['n golden']} golden and {after[(252, BEFORE)]['n death']} death crosses; from 1987 {after[(252, AFTER)]['n golden']} and {after[(252, AFTER)]['n death']}.",
                 f"Because the windows overlap, the gaps against other days are tested with Newey-West standard errors (252 lags). Up to 1986 the gap after a golden cross has a t-value of {after[(252, BEFORE)]['t golden']:.1f} and after a death cross {after[(252, BEFORE)]['t death']:.1f}; from 1987 {after[(252, AFTER)]['t golden']:.1f} and {after[(252, AFTER)]['t death']:.1f}. None reaches 2, so each gap could be chance.",
                 f"Over six months the pattern is the same: from 1987 the market returned {after[(126, AFTER)]['Death cross']:.1%} on average after a death cross, against {after[(126, AFTER)]['Any day']:.1%} after any day."],
    }

    # 3. the value of 100 dollars and the fall from the peak
    share = held.mean()
    mix = share * market + (1 - share) * bills
    value = pd.DataFrame({HOLD: market, CROSS: rule, DMA: dma}).add(1).cumprod() * 100
    falls = value / value.cummax().clip(lower=100) - 1
    month = value.index.asfreq("M")
    parts = {"whole": (START, END), "before": (START, "1986-12-31"), "after": (SPLIT, END), "from 1940": ("1940-01-01", END)}
    facts["value"] = {}
    for name, (a, z) in parts.items():
        m, b, h, r, d = market[a:z], bills[a:z], held[a:z], rule[a:z], dma[a:z]
        x = h.mean() * m + (1 - h.mean()) * b
        facts["value"][name] = {"hold": yearly(m), "cross": yearly(r), "dma": yearly(d), "mix": yearly(x), "share": float(h.mean()),
                                "fall hold": largest_fall(m), "fall cross": largest_fall(r), "fall dma": largest_fall(d), "fall mix": largest_fall(x),
                                "vol hold": float(m.std() * days_per_year(m) ** 0.5), "vol cross": float(r.std() * days_per_year(r) ** 0.5),
                                "t cross-hold": t_gap(r, m), "t cross-mix": t_gap(r, x), "t cross-dma": t_gap(r, d)}
    for name, (a, z) in (("before", (START, "1986-12-31")), ("after", (SPLIT, END))):
        m, h = market[a:z], held[a:z]
        fit = sm.OLS(m.values, sm.add_constant(h.values)).fit(cov_type="HAC", cov_kwds={"maxlags": 5})
        facts["value"][name].update({"in": float(m[h == 1].mean() * 252), "out": float(m[h == 0].mean() * 252), "t in-out": float(fit.tvalues[1]),
                                     "vol in": float(m[h == 1].std() * 252 ** 0.5), "vol out": float(m[h == 0].std() * 252 ** 0.5)})
    w, v87 = facts["value"]["whole"], facts["value"]["after"]
    out["gc-value"] = {
        "type": "tabs", "title": "The golden cross rule against holding US shares", "source": SOURCE,
        "note": [f"The golden cross rule holds the US stock market from the day after a golden cross of the S&P 500 until the day after the next death cross, and one-month Treasury bills in between. The 200-day rule holds shares the day after a close above the 200-day average. Each switch costs {COST:.1%}. Returns include dividends and are before taxes and inflation.",
                 f"From November 1928 the golden cross rule earned {w['cross']:.1%} a year, holding {w['hold']:.1%} and the 200-day rule {w['dma']:.1%}. The rule held shares on {w['share']:.0%} of days; a fixed mix with that share in shares earned {w['mix']:.1%}. The gap with holding has a t-value of {w['t cross-hold']:.1f}.",
                 f"From 1987 the rule earned {v87['cross']:.1%} a year against {v87['hold']:.1%} for holding (t-value {v87['t cross-hold']:.1f}) and {v87['mix']:.1%} for a fixed mix with {v87['share']:.0%} in shares. Its largest fall from 1987 was {-v87['fall cross']:.0%}, against {-v87['fall hold']:.0%} for holding and {-v87['fall dma']:.0%} for the 200-day rule. From 1987 the daily returns of the market had a volatility of {v87['vol in']:.0%} a year on days the rule held shares and {v87['vol out']:.0%} on days it held bills.",
                 "The lines show the last day of each month. The largest falls in the text are between daily values."],
        "tabs": [chart("line", "Value of $100", "Value of $100", value.groupby(month).last(), "price", 2, subtitle=f"Dividends reinvested, logarithmic scale, end of month, {PERIOD}", log=True),
                 chart("line", "Fall from the peak", "Fall from the previous peak", falls.groupby(month).last(), subtitle=f"Share of the highest value before, end of month, {PERIOD}")],
    }

    # 4. the falls of more than 20%, and how far the market had fallen at each death cross
    depth = value[HOLD] / value[HOLD].cummax() - 1
    rows = {}
    for _, spell in depth.groupby((depth == 0).cumsum()):
        if spell.min() < -0.2:
            top, low_ = spell.index[0], spell.idxmin()
            rows[f"{top.year}" if top.year == low_.year else f"{top.year} to {low_.year}"] = {"Market": spell.min(), CROSS: value[CROSS][low_] / value[CROSS][top] - 1, DMA: value[DMA][low_] / value[DMA][top] - 1, "days": (low_ - top).n}
    bear = pd.DataFrame(rows).T
    events = list(crosses.items())
    out_spells, higher = [], 0
    for i, (d, s) in enumerate(events):
        if s == -1 and i + 1 < len(events):
            back = events[i + 1][0]
            higher += int(close[back] > close[d])
            out_spells.append(float(value[HOLD][on(back)] / value[HOLD][on(d)] - 1))
    from_high = [float(close[d] / close[:d].iloc[-252:].max() - 1) for d, s in events if s == -1]
    facts["falls"] = {"rows": bear.T.to_dict(), "long": bear[bear.days > 365][["Market", CROSS, DMA]].astype(float).mean().to_dict(), "n long": int((bear.days > 365).sum()),
                      "short": bear[bear.days <= 365][["Market", CROSS, DMA]].astype(float).mean().to_dict(), "n short": int((bear.days <= 365).sum()),
                      "bought back higher": higher, "death crosses with a golden cross after": len(out_spells), "median fall from 1y high": float(np.median(from_high)),
                      "market while out, median": float(np.median(out_spells))}
    out["gc-falls"] = {
        **chart("bar", "", "The US stock market and the two rules in falls of more than 20%", bear[["Market", CROSS, DMA]].astype(float)),
        "subtitle": f"Return with dividends from the market's peak to its low, {PERIOD}", "source": SOURCE,
        "note": ["Each period runs from the day the US stock market, dividends included, stood at a record to the lowest day before the next record. The names are the years of that record and that low.",
                 f"In the {facts['falls']['n long']} falls that took more than a year the market lost {-facts['falls']['long']['Market']:.0%} on average, the golden cross rule {-facts['falls']['long'][CROSS]:.0%} and the 200-day rule {-facts['falls']['long'][DMA]:.0%}. In the {facts['falls']['n short']} shorter falls the market lost {-facts['falls']['short']['Market']:.0%}, the golden cross rule {-facts['falls']['short'][CROSS]:.0%} and the 200-day rule {-facts['falls']['short'][DMA]:.0%}.",
                 f"At the median death cross the S&P 500 was {-facts['falls']['median fall from 1y high']:.0%} below its highest close of the year before. After {higher} of the {len(out_spells)} death crosses that were followed by a golden cross, the index was higher at the golden cross than at the death cross."],
    }

    # 5. other pairs of averages, the cost of a switch and other markets
    first = "1929-09-01"
    pairs = {}
    for s, l in PAIRS:
        h = position(above(close.rolling(s).mean(), close.rolling(l).mean()), days)
        pairs[f"{s} and {l} days"] = {name: yearly(follow(h[a:z], all_market[a:z], all_bills[a:z])) - yearly(all_market[a:z]) for name, (a, z) in {BEFORE: (first, "1986-12-31"), AFTER: (SPLIT, END)}.items()}
    pairs = pd.DataFrame(pairs).T
    costs = {f"{c:.1%}": {CROSS: yearly(follow(held, market, bills, c)) - yearly(market), DMA: yearly(follow(held_dma, market, bills, c)) - yearly(market)} for c in (0, 0.001, 0.002, 0.005, 0.01)}
    costs = pd.DataFrame(costs).T
    since = "1991-07-01"
    regions, rest = {}, {}
    for name in ("United States", *REGIONS):
        if name == "United States":
            m, b, h = market[since:], bills[since:], held[since:]
        else:
            total, b = french(f"{REGIONS[name]}_3_Factors_Daily_CSV.zip")
            level = (1 + total).cumprod()
            h, m, b = position(above(level.rolling(50).mean(), level.rolling(200).mean()), total.index)[since:], total[since:], b[since:]
        r = follow(h, m, b)
        regions[name] = {HOLD: yearly(m), CROSS: yearly(r), "Largest fall held": largest_fall(m), "Largest fall rule": largest_fall(r)}
        rest[name] = {"switches": int(h.diff().abs().sum())}
    regions = pd.DataFrame(regions).T
    stayed = held.copy()
    exit_ = held.loc["1929-09-01":"1932-12-31"]
    out_days = exit_[exit_ == 0].index
    stayed.loc[out_days[0]:out_days[-1]] = 1
    price = close.pct_change().reindex(days).fillna(0).loc[START:END]
    facts["checks"] = {"pairs": pairs.T.to_dict(), "costs": costs.T.to_dict(), "regions": regions.T.to_dict(), "region switches": rest,
                       "depression exit": [str(out_days[0]), str(out_days[-1]), float((1 + market[out_days[0]:out_days[-1]]).prod() - 1)],
                       "without that exit": yearly(follow(stayed, market, bills)) - yearly(market), "fall without that exit": largest_fall(follow(stayed, market, bills)),
                       "price only": {"hold": yearly(price), "cross": yearly(follow(held, price, bills)), "hold 1987": yearly(price[SPLIT:]), "cross 1987": yearly(follow(held[SPLIT:], price[SPLIT:], bills[SPLIT:]))}}
    out["gc-checks"] = {
        "type": "tabs", "title": "The golden cross rule with other averages, costs and markets", "source": "S&P Dow Jones Indices, daily closes of the S&P 500 via Yahoo Finance; Kenneth French Data Library, data to 31 December 2025",
        "note": ["In the first two tabs each bar is a rule's compound return per year minus holding the US stock market, with dividends and one-month Treasury bills as cash. The first tab starts in September 1929, when the longest average (300 days) has a value, so every pair of averages is tested over the same days.",
                 f"Without its exit from {pd.Period(out_days[0]).strftime('%B %Y')} to {pd.Period(out_days[-1]).strftime('%B %Y')}, when the market lost {-facts['checks']['depression exit'][2]:.0%}, the golden cross rule would have been {-facts['checks']['without that exit'] * 100:.1f} percentage points a year behind holding from 1928, with a largest fall of {-facts['checks']['fall without that exit']:.0%}.",
                 "In the third tab each market is in US dollars with dividends, from July 1991, and the averages are those of its own value. Each switch costs 0.1%."],
        "tabs": [chart("bar", "Other averages", "Each rule minus holding, eight pairs of averages", pairs, subtitle="Difference in compound return per year after 0.1% a switch, September 1929 to 1986 and 1987 to 2025"),
                 chart("bar", "Cost of a switch", "Each rule minus holding, by the cost of a switch", costs, subtitle=f"Difference in compound return per year, {PERIOD}"),
                 chart("bar", "Other markets", "Return of the rule and of holding shares in four markets", regions[[HOLD, CROSS]], subtitle="Compound return per year in US dollars with dividends, July 1991 to December 2025"),
                 chart("bar", "Largest falls", "Largest fall of the rule and of holding shares in four markets", regions[["Largest fall held", "Largest fall rule"]].rename(columns={"Largest fall held": HOLD, "Largest fall rule": CROSS}), subtitle="Largest fall from a previous peak in US dollars, July 1991 to December 2025")],
    }
    return out, facts


if __name__ == "__main__":
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

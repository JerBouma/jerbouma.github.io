"""The charts of /articles/rsi-strategy-test.

Writes assets/data/article-charts/rsi-strategy-test.json and nothing else. The daily closes of the S&P 500
and four other indices and their Relative Strength Index come through the Finance Toolkit, the daily
returns of the US stock market and of Treasury bills from Kenneth French's factor file:

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/rsi-strategy-test.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "rsi-strategy-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END, SPLIT, COST = "1928-03-01", "2025-12-31", "1979-01-01", 0.001
SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via Yahoo Finance; Kenneth French Data Library, US stock market and Treasury bill returns, data to 31 December 2025"
PERIOD = "March 1928 to December 2025"
HOLD, RULE, MIX = "Held all the time", "RSI rule", "Fixed mix"
BEFORE, AFTER = "1928 to 1978", "1979 to 2025"
OTHERS = {"^N225": "Nikkei 225", "^FTSE": "FTSE 100", "^GDAXI": "DAX", "^HSI": "Hang Seng", "^GSPC": "S&P 500"}


def french(name: str) -> tuple[pd.Series, pd.Series]:
    data = obtain_fama_and_french_dataset(KEN_FRENCH_URL + name)
    data = data[~data.index.duplicated()].loc[:END]
    return data["Mkt-RF"] + data["RF"], data["RF"]


def position(rsi, days, low=30, high=70) -> pd.Series:
    """1 from the day after a close below `low` until the day after a close above `high`, else 0."""
    state = pd.Series(np.where(rsi < low, 1.0, np.where(rsi > high, 0.0, np.nan)), rsi.index).ffill().fillna(0)
    return state.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=COST) -> pd.Series:
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def days_per_year(returns) -> float:
    return len(returns) / (((returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1) / 365.25)


def yearly(returns) -> float:
    return (1 + returns).prod() ** (days_per_year(returns) / len(returns)) - 1


def measures(returns, bills) -> dict:
    value, excess, n = (1 + returns).cumprod(), returns - bills, days_per_year(returns) ** 0.5
    return {"return": yearly(returns), "volatility": returns.std() * n, "sharpe": excess.mean() / excess.std() * n,
            "largest fall": (value / np.maximum(value.cummax(), 1) - 1).min()}


def t_gap(a, b) -> float:
    """t-value of the mean daily difference between two return series."""
    d = np.log1p(a) - np.log1p(b)
    return float(d.mean() / d.std() * len(d) ** 0.5)


def ahead(returns, days=20) -> pd.Series:
    """Compound return over the next `days` trading days, from the close of each day."""
    return np.expm1(np.log1p(returns).rolling(days).sum().shift(-days))


def first_signals(rsi, calm=20) -> pd.Series:
    """The first close below 30 after at least `calm` closes at or above 30."""
    below = rsi < 30
    return below & (~below).shift(1).rolling(calm).sum().eq(calm)


def chart(kind, label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def charts():
    out, facts = {}, {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    toolkit = Toolkit(["^GSPC"], api_key=key, start_date="1927-12-30", end_date=END, enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    rsi = toolkit.technicals.get_relative_strength_index(window=14, close_column="Close").squeeze().reindex(close.index)
    all_market, all_bills = french("F-F_Research_Data_Factors_daily_CSV.zip")
    held = position(rsi, all_market.index).loc[START:END]
    market, bills = all_market.loc[START:END], all_bills.loc[START:END]
    assert not held.isna().any() and not market.isna().any()
    rule = follow(held, market, bills)
    share = held.mean()
    mix = share * market + (1 - share) * bills
    switches = held.diff().abs().fillna(0)

    # 1. the rule against holding and the fixed mix
    value = pd.DataFrame({HOLD: market, RULE: rule, MIX: mix}).add(1).cumprod() * 100
    falls = value / value.cummax().clip(lower=100) - 1
    month = value.index.asfreq("M")
    parts = {"all": (START, END), "before": (START, "1978-12-31"), "after": (SPLIT, END), "from 1940": ("1940-01-01", END)}
    facts["value"] = {"share": share, "switches": int(switches.sum()), "end value": value.iloc[-1].to_dict()}
    for name, (a, z) in parts.items():
        s = held[a:z].mean()
        m = s * market[a:z] + (1 - s) * bills[a:z]
        facts["value"][name] = {"share": s, "hold": measures(market[a:z], bills[a:z]), "rule": measures(rule[a:z], bills[a:z]), "mix": measures(m, bills[a:z]),
                                "t rule-mix": t_gap(rule[a:z], m), "gross": yearly(follow(held[a:z], market[a:z], bills[a:z], 0))}
    runs = held.groupby((held.diff().fillna(0) != 0).cumsum())
    outs = pd.DataFrame([(str(k.index[0]), str(k.index[-1]), len(k), (1 + market[k.index]).prod() - 1) for _, k in runs if k.iloc[0] == 0], columns=["start", "end", "days", "market"])
    years = pd.DataFrame({"market": market.groupby(market.index.year).apply(lambda r: (1 + r).prod() - 1), "rule": rule.groupby(rule.index.year).apply(lambda r: (1 + r).prod() - 1), "in": held.groupby(held.index.year).mean(),
                          "days above 70": (rsi > 70).groupby(rsi.index.year).sum()})
    facts["value"]["stays out"] = {"n": len(outs), "median days": float(outs.days.median()), "market rose": float((outs.market > 0).mean()), "median market": float(outs.market.median()), "longest": outs.nlargest(4, "days").to_dict("records")}
    facts["value"]["years"] = years.loc[[1954, 1995, 2008, 2017, 2021]].to_dict("index")
    marker = [{"x": "1978-06", "label": "Wilder's book"}]
    out["rsr-value"] = {
        "type": "tabs", "title": "The RSI rule against holding US shares", "source": SOURCE,
        "note": [f"The rule buys the US stock market the day after the 14-day RSI of the S&P 500 closed below 30 and sells it for one-month Treasury bills the day after it closed above 70. In between it keeps what it has. Each switch costs {COST:.1%}. Returns include dividends and are before taxes and inflation.",
                 f"The fixed mix holds {share:.0%} shares and {1 - share:.0%} Treasury bills every day, the same average amount in shares as the rule, without costs.",
                 f"The rule's gap to the fixed mix has a t-value of {facts['value']['all']['t rule-mix']:.1f} over the whole period and {facts['value']['after']['t rule-mix']:.1f} from 1979.",
                 "The lines show the last day of each month. The largest falls in the text are between daily values."],
        "tabs": [chart("line", "Value of $100", "Value of $100", value.groupby(month).last(), "price", 2, subtitle=f"Dividends reinvested, logarithmic scale, end of month, {PERIOD}", log=True, markers=marker),
                 chart("line", "Fall from the peak", "Fall from the previous peak", falls.groupby(month).last(), subtitle=f"Share of the highest value before, end of month, {PERIOD}", markers=marker)],
    }

    # 2. the month after a reading above 70, in between and below 30
    signal = rsi.reindex(all_market.index)
    next_month, next_day = ahead(all_market), all_market.shift(-1)
    zones = {"Below 30": lambda r: r < 30, "30 to 70": lambda r: (r >= 30) & (r <= 70), "Above 70": lambda r: r > 70}
    spans = {BEFORE: (START, "1978-12-31"), AFTER: (SPLIT, "2025-11-28")}
    month_after, swing = {}, {}
    facts["after"] = {}
    for name, (a, z) in spans.items():
        r, f, d = signal[a:z], next_month[a:z], next_day[a:z]
        month_after[name] = {"Any day": f[r.notna()].mean(), **{k: f[rule_(r)].mean() for k, rule_ in zones.items()}}
        swing[name] = {"Any day": d[r.notna()].std() * days_per_year(d) ** 0.5, **{k: d[rule_(r)].std() * days_per_year(d) ** 0.5 for k, rule_ in zones.items()}}
        above = f[r > 70]
        facts["after"][name] = {"days": {k: int(rule_(r).sum()) for k, rule_ in zones.items()}, "rose above 70": float((above > 0).mean()), "rose any": float((f[r.notna()] > 0).mean()),
                                "t above-any": float((above.mean() - f[r.notna()].mean()) / (above.std() / len(above) ** 0.5))}
    month_after, swing = pd.DataFrame(month_after), pd.DataFrame(swing)
    facts["after"]["month"], facts["after"]["swing"] = month_after.to_dict(), swing.to_dict()
    out["rsr-after"] = {
        "type": "tabs", "title": "US shares after the RSI was above 70, in between or below 30", "source": SOURCE,
        "note": ["Each trading day is placed by the 14-day RSI of the S&P 500 at its close. The return is that of the US stock market with dividends over the next 20 trading days, about a month, averaged over all days in the zone.",
                 "Readings on days next to each other overlap, so a long stretch above 70 counts many times. Volatility is the standard deviation of the return on the next day, per year.",
                 f"The lead of the days above 70 over any day has a t-value of {facts['after'][BEFORE]['t above-any']:.1f} up to 1978 and {facts['after'][AFTER]['t above-any']:.1f} from 1979, before allowing for the overlap."],
        "tabs": [chart("bar", "Next month", "Return over the next 20 trading days", month_after, subtitle="Average compound return with dividends, March 1928 to December 1978 and January 1979 to December 2025"),
                 chart("bar", "Volatility", "Volatility on the next day", swing, subtitle="Standard deviation of daily returns, per year, March 1928 to December 1978 and January 1979 to December 2025")],
    }

    # 3. oversold: every day below 30 against the first close below 30
    first = first_signals(rsi).reindex(all_market.index, fill_value=False)
    per, facts["oversold"] = {}, {}
    for name, (a, z) in spans.items():
        r, f, s = signal[a:z], next_month[a:z], first[a:z]
        episodes = f[s]
        any_day = f[r.notna()].mean()
        per[name] = {"Any day": any_day, "Every day below 30": f[r < 30].mean(), "First close below 30": episodes.mean()}
        facts["oversold"][name] = {"signals": int(s.sum()), "rose": float((episodes > 0).mean()), "t first-any": float((episodes.mean() - any_day) / (episodes.std() / len(episodes) ** 0.5)),
                                   "worst": episodes.nsmallest(4).to_dict(), "best": episodes.nlargest(3).to_dict()}
    per = pd.DataFrame(per)
    below = (rsi < 30).loc[START:END]
    count = below.groupby(below.index.year).sum()
    top = count.nlargest(8)
    facts["oversold"]["per"] = per.to_dict()
    facts["oversold"]["busiest years"] = top.to_dict()
    after = below.loc[SPLIT:]
    facts["oversold"]["share of days in 1987, 2008-09, 2020"] = float(after[after.index.year.isin([1987, 2008, 2009, 2020])].sum() / after.sum())
    nxt = next_month[SPLIT:"2025-11-28"]
    crash = signal[SPLIT:"2025-11-28"].lt(30) & ~pd.Series(signal[SPLIT:"2025-11-28"].index.year.isin([1987, 2008, 2009, 2020]), signal[SPLIT:"2025-11-28"].index)
    facts["oversold"]["days below 30 without 1987, 2008-09, 2020"] = float(nxt[crash].mean())
    out["rsr-oversold"] = {
        "source": SOURCE,
        "note": ["A first close below 30 is one after at least 20 closes at or above 30, so a fall that keeps the RSI low for weeks counts once. Every day below 30 counts each such day.",
                 f"From 1979 the first closes below 30 are {facts['oversold'][AFTER]['signals']} signals and the days below 30 {int(after.sum())} days. The gap between the first closes and any day has a t-value of {facts['oversold'][BEFORE]['t first-any']:.1f} up to 1978 and {facts['oversold'][AFTER]['t first-any']:.1f} from 1979: the shortfall up to 1978 is unlikely to be chance, the gap from 1979 could be.",
                 "The return is that of the US stock market with dividends over the next 20 trading days."],
        **chart("bar", "", "Return over the next 20 trading days, per day and per signal", per), "subtitle": "Average compound return with dividends, March 1928 to December 1978 and January 1979 to December 2025", "cards": False,
    }

    # 4. the two-day RSI and the cost of trading
    rsi2 = toolkit.technicals.get_relative_strength_index(window=2, close_column="Close").squeeze().reindex(close.index)
    held2 = position(rsi2, all_market.index, 10, 90).loc[START:END]
    facts["two-day"] = {}
    for name, (a, z) in {"before": (START, "1978-12-31"), "after": (SPLIT, END), "1979-2007": (SPLIT, "2007-12-31"), "2008-2025": ("2008-01-01", END)}.items():
        h, m, b = held2[a:z], market[a:z], bills[a:z]
        s = h.mean()
        fixed = s * m + (1 - s) * b
        facts["two-day"][name] = {"share": s, "switches a year": float(h.diff().abs().sum() / (len(h) / days_per_year(h))), "gross": yearly(follow(h, m, b, 0)), "net": yearly(follow(h, m, b)),
                                  "mix": yearly(fixed), "hold": yearly(m), "sharpe gross": measures(follow(h, m, b, 0), b)["sharpe"], "sharpe net": measures(follow(h, m, b), b)["sharpe"], "sharpe hold": measures(m, b)["sharpe"]}
    h, m, b = held2[SPLIT:END], market[SPLIT:END], bills[SPLIT:END]
    s = h.mean()
    fixed = yearly(s * m + (1 - s) * b)
    costs = [step / 4000 for step in range(9)]
    by_cost = pd.DataFrame({f"{c:.3%}": {"Two-day RSI rule": yearly(follow(h, m, b, c)), f"Fixed mix, {s:.0%} in shares": fixed} for c in costs}).T
    lo, hi = 0.0, 0.01
    for _ in range(50):
        lo, hi = ((lo + hi) / 2, hi) if yearly(follow(h, m, b, (lo + hi) / 2)) > fixed else (lo, (lo + hi) / 2)
    facts["two-day"]["break-even vs mix"] = lo
    out["rsr-costs"] = {
        **chart("line", "", "Return of the two-day RSI rule by the cost of a switch", by_cost), "xname": "Cost per switch",
        "subtitle": "Compound return per year with dividends, January 1979 to December 2025", "source": SOURCE,
        "note": [f"The rule buys the US stock market the day after the 2-day RSI of the S&P 500 closed below 10 and sells it the day after it closed above 90. It switches about {facts['two-day']['after']['switches a year']:.0f} times a year and holds shares {s:.0%} of the time.",
                 f"The fixed mix holds {s:.0%} shares and the rest in Treasury bills, without costs. The rule and the mix come out equal at a cost of {lo:.2%} per switch.",
                 "The cost is the same in every year, which is a simplification."],
    }
    del out["rsr-costs"]["label"]
    del out["rsr-oversold"]["label"]

    # 5. other settings and other markets
    grid = {}
    for window in (9, 14, 25):
        other = rsi if window == 14 else toolkit.technicals.get_relative_strength_index(window=window, close_column="Close").squeeze().reindex(close.index)
        for low, high in ((20, 80), (25, 75), (30, 70), (35, 65)):
            h = position(other, all_market.index, low, high)
            row = {}
            for name, (a, z) in {BEFORE: (START, "1978-12-31"), AFTER: (SPLIT, END)}.items():
                hh, m, b = h[a:z], market[a:z], bills[a:z]
                row[name] = yearly(follow(hh, m, b)) - yearly(hh.mean() * m + (1 - hh.mean()) * b)
                row[name + " vs hold"] = yearly(follow(hh, m, b)) - yearly(m)
                row[name + " switches"] = int(hh.diff().abs().sum())
            grid[f"{window} days, {low}/{high}"] = row
    grid = pd.DataFrame(grid).T
    facts["grid"] = grid.to_dict("index")
    markets, facts["markets"] = {}, {}
    for ticker, name in OTHERS.items():
        one = Toolkit([ticker], api_key=key, start_date="1989-06-01", end_date=END, enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
        price = one.get_historical_data(period="daily")["Close"].squeeze().dropna()
        level = one.technicals.get_relative_strength_index(window=14, close_column="Close").squeeze().reindex(price.index)
        f = ahead(price.pct_change()).loc["1990-01-01":"2025-11-28"]
        r = level.loc[f.index]
        fs = first_signals(level).loc[f.index]
        markets[name] = {"Any day": f.mean(), "Above 70": f[r > 70].mean(), "First close below 30": f[fs].mean()}
        facts["markets"][name] = {"signals": int(fs.sum()), "days above 70": int((r > 70).sum())}
    markets = pd.DataFrame(markets).T
    facts["markets"]["table"] = markets.to_dict("index")
    out["rsr-checks"] = {
        "type": "tabs", "title": "The RSI with other settings and in other markets", "source": SOURCE.replace("the S&P 500", "the S&P 500, Nikkei 225, FTSE 100, DAX and Hang Seng"),
        "note": [f"In the first tab each version of the rule is compared with a fixed mix that holds the same average amount in shares, and each switch costs {COST:.1%}. The numbers are the rule's return minus the mix, in percentage points a year.",
                 "In the second tab the returns are of the price indices without dividends, in their own currency, over the next 20 trading days, from January 1990.",
                 "A first close below 30 is one after at least 20 closes at or above 30."],
        "tabs": [chart("bar", "Other settings", "Return of the rule minus a fixed mix, by window and levels", grid[[BEFORE, AFTER]], subtitle="Difference in compound return per year, percentage points, March 1928 to December 1978 and January 1979 to December 2025"),
                 chart("bar", "Other markets", "Return over the next 20 trading days in five markets", markets, subtitle="Average price return, own currency, January 1990 to December 2025")],
    }
    return out, facts


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value if isinstance(value, (str, int)) or value is None else round(float(value), 4)


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for key, entry in numbers.items():
        print(key, json.dumps(plain(entry)))

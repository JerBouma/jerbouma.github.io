"""The charts of /articles/200-day-moving-average.

Writes assets/data/article-charts/200-day-moving-average.json and nothing else. The daily closes of
the S&P 500 and their 200-day average come through the Finance Toolkit, the daily returns of the
stock markets and of Treasury bills from Kenneth French's factor files:

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/200-day-moving-average.py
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

SLUG = "200-day-moving-average"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END, COST = "1928-11-01", "2025-12-31", 0.001
SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via Yahoo Finance; Kenneth French Data Library, US stock market and Treasury bill returns, data to 31 December 2025"
PERIOD = "November 1928 to December 2025"
REGIONS = {"Europe": "Europe", "Japan": "Japan", "Asia Pacific ex Japan": "Asia_Pacific_ex_Japan"}
HOLD, RULE, MIX = "Held all the time", "200-day rule", "Fixed mix"


def french(name: str) -> tuple[pd.Series, pd.Series]:
    data = obtain_fama_and_french_dataset(KEN_FRENCH_URL + name)
    data = data[~data.index.duplicated()].loc[:END]
    return data["Mkt-RF"] + data["RF"], data["RF"]


def position(close, average, days) -> pd.Series:
    """1 the day after a close above the average and 0 the day after a close below it."""
    above = (close > average).astype(float).where(average.notna())
    return above.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=COST) -> pd.Series:
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def days_per_year(returns) -> float:
    return len(returns) / (((returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1) / 365.25)


def yearly(returns) -> float:
    return (1 + returns).prod() ** (days_per_year(returns) / len(returns)) - 1


def measures(returns, bills) -> dict:
    value, excess, n = (1 + returns).cumprod(), returns - bills, days_per_year(returns) ** 0.5
    return {"return": yearly(returns), "volatility": returns.std() * n, "sharpe": excess.mean() / excess.std() * n, "largest fall": (value / np.maximum(value.cummax(), 1) - 1).min(), "100": 100 * value.iloc[-1]}


def alpha(returns, market, bills) -> list[float]:
    """Return above what the same beta earned, per year, and its t-value."""
    x, y = market - bills, returns - bills
    beta, constant = np.polyfit(x, y, 1)
    rest = y - beta * x - constant
    return [beta, constant * days_per_year(returns), constant / (rest.std() / len(x) ** 0.5)]


def chart(kind, label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def charts():
    out, facts = {}, {}
    toolkit = Toolkit(["^GSPC"], api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"], start_date="1927-12-30", end_date=END, enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    average = toolkit.technicals.get_moving_average(window=200, close_column="Close").squeeze().reindex(close.index)
    own = close.rolling(200).mean()
    assert (average - own).abs().max() < 0.001 and average.first_valid_index() < pd.Period(START, "D")
    all_market, all_bills = french("F-F_Research_Data_Factors_daily_CSV.zip")
    held = position(close, average, all_market.index).loc[START:END]
    market, bills = all_market.loc[START:END], all_bills.loc[START:END]
    assert not held.isna().any() and not market.isna().any()
    rule, gross = follow(held, market, bills), follow(held, market, bills, 0)
    share = held.mean()
    mix = share * market + (1 - share) * bills
    switches = held.diff().abs().fillna(0)

    # 1. the value of 100 dollars and the fall from the peak
    value = pd.DataFrame({HOLD: market, RULE: rule, MIX: mix}).add(1).cumprod() * 100
    falls = value / value.cummax().clip(lower=100) - 1
    month = value.index.asfreq("M")
    facts["value"] = {"share": share, "switches": int(switches.sum()), **{n: measures(r, bills) for n, r in (("hold", market), ("rule", rule), ("gross", gross), ("mix", mix))},
                      "alpha": alpha(rule, market, bills), "peak dates": falls.idxmin().astype(str).to_dict(),
                      "t hold": float((lambda d: d.mean() / d.std() * len(d) ** 0.5)(np.log1p(rule) - np.log1p(market)))}
    out["dma-value"] = {
        "type": "tabs", "title": "The 200-day rule against holding US shares", "source": SOURCE,
        "note": [f"The rule holds the US stock market the day after the S&P 500 closed above its average of the past 200 closes, and one-month Treasury bills the day after it closed at or below it. Each switch costs {COST:.1%}. Returns include dividends and are before taxes and inflation.",
                 f"The fixed mix holds {share:.0%} shares and {1 - share:.0%} Treasury bills every day, the same average amount in shares as the rule, without costs.",
                 f"The lead of the rule over holding, {yearly(rule) - yearly(market):.1%} a year, has a t-value of {facts['value']['t hold']:.1f}, so it could be chance.",
                 "The lines show the last day of each month. The largest falls in the text are between daily values."],
        "tabs": [chart("line", "Value of $100", "Value of $100", value.groupby(month).last(), "price", 2, subtitle=f"Dividends reinvested, logarithmic scale, end of month, {PERIOD}", log=True),
                 chart("line", "Fall from the peak", "Fall from the previous peak", falls.groupby(month).last(), subtitle=f"Share of the highest value before, end of month, {PERIOD}")],
    }

    # 2. the falls of more than 20%
    depth = value[HOLD] / value[HOLD].cummax() - 1
    rows = {}
    for _, spell in depth.groupby((depth == 0).cumsum()):
        if spell.min() < -0.2:
            top, low = spell.index[0], spell.idxmin()
            rows[f"{top.year}" if top.year == low.year else f"{top.year} to {low.year}"] = {"Market": spell.min(), RULE: value[RULE][low] / value[RULE][top] - 1, "days": (low - top).n, "top": str(top), "low": str(low)}
    bear = pd.DataFrame(rows).T
    facts["falls"] = {"rows": bear.T.to_dict(), "average": bear[["Market", RULE]].astype(float).mean().to_dict(), "over a year": bear[bear.days > 365][["Market", RULE]].astype(float).mean().to_dict(), "shorter": bear[bear.days <= 365][["Market", RULE]].astype(float).mean().to_dict(), "n": [int((bear.days > 365).sum()), int((bear.days <= 365).sum())]}
    out["dma-falls"] = {
        **chart("bar", "", "The US stock market and the 200-day rule in falls of more than 20%", bear[["Market", RULE]].astype(float)),
        "subtitle": f"Return with dividends from the market's peak to its low, {PERIOD}", "source": SOURCE,
        "note": ["Each period runs from the day the US stock market, dividends included, stood at a record to the lowest day before the next record. The names are the years of that record and that low.",
                 f"The rule pays {COST:.1%} at each switch. Some falls are smaller than in the price index, because dividends are included."],
    }
    del out["dma-falls"]["label"]

    # 3. returns and volatility above and below the average
    parts = {"Up to 1986": (START, "1986-12-31"), "From 1987": ("1987-01-01", END)}
    mean, swing = {}, {}
    for name, (a, z) in parts.items():
        m, h, b = market[a:z], held[a:z] == 1, bills[a:z]
        n = days_per_year(m)
        mean[name] = {"Above the average": m[h].mean() * n, "Below the average": m[~h].mean() * n, "Treasury bills": b.mean() * n}
        swing[name] = {"Above the average": m[h].std() * n**0.5, "Below the average": m[~h].std() * n**0.5}
        gap = (m[h].mean() - m[~h].mean()) / (m[h].var() / h.sum() + m[~h].var() / (~h).sum()) ** 0.5
        facts[name] = {"t": gap, "in": h.mean(), "switches a year": switches[a:z].sum() / (len(m) / n), **{k: measures(r[a:z], b) for k, r in (("hold", market), ("rule", rule), ("gross", gross))}, "alpha": alpha(rule[a:z], m, b),
                       "mix": measures(h.mean() * m + (1 - h.mean()) * b, b)}
    mean, swing = pd.DataFrame(mean).T, pd.DataFrame(swing).T
    decades = {f"{a} to {z}": (str(a), str(z)) for a, z in [(1929, 1939), *[(d, d + 9) for d in range(1940, 2020, 10)], (2020, 2025)]}
    decade = pd.DataFrame({k: {HOLD: yearly(market[a:z]), RULE: yearly(rule[a:z])} for k, (a, z) in decades.items()}).T
    facts["states"] = {"mean": mean.T.to_dict(), "swing": swing.T.to_dict(), "decade": decade.T.to_dict()}
    out["dma-states"] = {
        "type": "tabs", "title": "US shares above and below the 200-day average", "source": SOURCE,
        "note": ["Each day counts as above or below by the close of the day before. The averages are daily returns times the number of trading days in a year, without compounding.",
                 f"The gap between the two average returns has a t-value of {facts['Up to 1986']['t']:.1f} up to 1986 and {facts['From 1987']['t']:.1f} from 1987.",
                 f"The first part starts in {START[:4]} and ends with the sample of Brock, Lakonishok and LeBaron. In the third tab the rule pays {COST:.1%} at each switch."],
        "tabs": [chart("bar", "Return", "Average return the day after a close above or below the average", mean, subtitle="Dividends included, per year, November 1928 to December 1986 and January 1987 to December 2025"),
                 chart("bar", "Volatility", "Volatility the day after a close above or below the average", swing, subtitle="Standard deviation of daily returns, per year, November 1928 to December 1986 and January 1987 to December 2025"),
                 chart("bar", "By decade", "Return of the rule and of holding shares by decade", decade, subtitle="Compound return per year with dividends, January 1929 to December 2025")],
    }

    # 4. the costs, and checking once a month
    month_end = close.groupby(close.index.asfreq("M")).tail(1).index
    monthly = position(close.loc[month_end], average.loc[month_end], all_market.index).loc[START:END]
    assert not monthly.isna().any()
    costs = [0, 0.0005, 0.001, 0.0015, 0.002, 0.0025, 0.003, 0.004, 0.005]
    by_cost = pd.DataFrame({f"{c:.2%}": {"Checked every day": yearly(follow(held, market, bills, c)), "Checked at month-end": yearly(follow(monthly, market, bills, c)), HOLD: yearly(market)} for c in costs}).T
    spells = [k.index for _, k in held.groupby((held.diff().fillna(0) != 0).cumsum()) if k.iloc[0] == 1]
    trades = pd.Series([(1 + market[i]).prod() * (1 - COST) ** 2 - 1 for i in spells])
    lo, hi = 0.0, 0.02
    for _ in range(50):
        lo, hi = ((lo + hi) / 2, hi) if yearly(follow(held, market, bills, (lo + hi) / 2)) > yearly(market) else (lo, (lo + hi) / 2)
    facts["costs"] = {"table": by_cost.T.to_dict(), "break-even": lo, "0.84%": yearly(follow(held, market, bills, 0.0084)), "trades": len(trades), "lost": (trades < 0).mean(), "median loss": trades[trades < 0].median(), "mean gain": trades[trades >= 0].mean(), "median days": float(np.median([len(i) for i in spells])),
                      "monthly": {"switches": int(monthly.diff().abs().sum()), **measures(follow(monthly, market, bills), bills)}, "monthly from 1987": measures(follow(monthly, market, bills)["1987":], bills["1987":]), "busiest years": switches.groupby(switches.index.year).sum().nlargest(3).to_dict()}
    out["dma-costs"] = {
        **chart("line", "", "Return of the 200-day rule by the cost of a switch", by_cost), "xname": "Cost per switch",
        "subtitle": f"Compound return per year with dividends, {PERIOD}", "source": SOURCE,
        "note": [f"A switch is one purchase or one sale of the whole portfolio. The daily rule switches {int(switches.sum())} times and the version that only looks at the last close of the month {int(monthly.diff().abs().sum())} times.",
                 f"The daily rule and holding come out equal at a cost of {lo:.2%} per switch.", "The cost is the same in every year, which is a simplification."],
    }
    del out["dma-costs"]["label"]

    # 5. other windows and other markets, and the one long exit of 1930
    first = "1929-05-01"
    windows = {}
    for w in (50, 100, 150, 200, 250, 300):
        h = position(close, close.rolling(w).mean(), all_market.index)
        windows[f"{w} days"] = {name: yearly(follow(h[a:z], all_market[a:z], all_bills[a:z])) - yearly(all_market[a:z]) for name, (a, z) in {"Up to 1986": (first, "1986-12-31"), "From 1987": parts["From 1987"]}.items()}
    windows = pd.DataFrame(windows).T
    regions, rest = {}, {}
    since = "1991-07-01"
    for name in ("United States", *REGIONS):
        if name == "United States":
            m, b, h = market[since:], bills[since:], held[since:]
        else:
            total, b = french(f"{REGIONS[name]}_3_Factors_Daily_CSV.zip")
            index = (1 + total).cumprod()
            h, m, b = position(index, index.rolling(200).mean(), total.index)[since:], total[since:], b[since:]
        r = follow(h, m, b)
        rest[name] = {"hold": measures(m, b), "rule": measures(r, b), "switches": int(h.diff().abs().sum()), "alpha": alpha(r, m, b)}
        regions[name] = {HOLD: yearly(m), RULE: yearly(r), "Largest fall held": rest[name]["hold"]["largest fall"], "Largest fall rule": rest[name]["rule"]["largest fall"]}
    regions = pd.DataFrame(regions).T
    runs = held.groupby((held.diff().fillna(0) != 0).cumsum())
    longest = max((k.index for _, k in runs if k.iloc[0] == 0), key=lambda i: -(1 + market[i]).prod())
    stayed = held.copy()
    stayed[longest] = 1
    facts["checks"] = {"windows": windows.T.to_dict(), "regions": rest, "exit": [str(longest[0]), str(longest[-1]), (1 + market[longest]).prod() - 1], "without that exit": yearly(follow(stayed, market, bills)),
                       "from 1940": [measures(market["1940":], bills["1940":]), measures(rule["1940":], bills["1940":])], "a day later": yearly(follow(held.shift(1).fillna(held), market, bills)), "band": None}
    band = pd.Series(np.where(close > average * 1.01, 1, np.where(close < average * 0.99, 0, np.nan)), close.index).ffill().reindex(all_market.index).ffill().shift(1).loc[START:END]
    facts["checks"]["band"] = {"switches": int(band.diff().abs().sum()), **measures(follow(band, market, bills), bills)}
    out["dma-checks"] = {
        "type": "tabs", "title": "The rule with other averages and in other markets", "source": SOURCE.replace("US stock market", "stock market"),
        "note": [f"Every switch costs {COST:.1%}. In the first tab the averages are compared from May 1929, when the one of 300 days has enough history.",
                 "The other markets are Kenneth French's market returns in US dollars, with US Treasury bills as cash. Their average is calculated from the value of the market with dividends, because he has no price index.",
                 f"The largest falls in the third tab are between daily values, {since[:4]} to 2025."],
        "tabs": [chart("bar", "Other averages", "Return of the rule minus holding shares, by length of the average", windows, subtitle="Difference in compound return per year, percentage points, May 1929 to December 1986 and January 1987 to December 2025"),
                 chart("bar", "Other markets", "Return of the rule and of holding shares in four markets", regions[[HOLD, RULE]], subtitle="Compound return per year in US dollars with dividends, July 1991 to December 2025"),
                 chart("bar", "Largest falls", "Largest fall of the rule and of holding shares in four markets", regions[["Largest fall held", "Largest fall rule"]].rename(columns={"Largest fall held": HOLD, "Largest fall rule": RULE}), subtitle="Largest fall from a previous peak in US dollars, July 1991 to December 2025")],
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

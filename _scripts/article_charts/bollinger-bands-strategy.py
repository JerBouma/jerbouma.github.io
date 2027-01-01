"""The charts of /articles/bollinger-bands-strategy.

Writes assets/data/article-charts/bollinger-bands-strategy.json and nothing else. The daily closes of the S&P 500
and four other indices and their Bollinger Bands, %B and BandWidth come through the Finance Toolkit, the daily
returns of the US stock market and of Treasury bills from Kenneth French's factor file:

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bollinger-bands-strategy.py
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

SLUG = "bollinger-bands-strategy"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END, SPLIT, COST = "1928-03-01", "2025-12-31", "1983-01-01", 0.001
LAST_WINDOW = "2025-11-28"  # the last day whose next 20 trading days end by 31 December 2025
SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via Yahoo Finance; Kenneth French Data Library, US stock market and Treasury bill returns, data to 31 December 2025"
INDEX_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via Yahoo Finance, data to 31 December 2025"
BEFORE, AFTER = "1928 to 1982", "1983 to 2025"
HOLD, REVERT, MIX = "Held all the time", "Lower band rule", "Fixed mix"
OTHERS = {"^GSPC": "S&P 500", "^FTSE": "FTSE 100", "^N225": "Nikkei 225", "^GDAXI": "DAX", "^HSI": "Hang Seng"}
SETTINGS = ((20, 2.0), (10, 1.9), (50, 2.1), (20, 1.5), (20, 2.5))


def french(name: str) -> tuple[pd.Series, pd.Series]:
    data = obtain_fama_and_french_dataset(KEN_FRENCH_URL + name)
    data = data[~data.index.duplicated()].loc[:END]
    return data["Mkt-RF"] + data["RF"], data["RF"]


def flat(frame: pd.DataFrame) -> pd.DataFrame:
    frame.columns = [c[0] if isinstance(c, tuple) else c for c in frame.columns]
    return frame


def bands_of(toolkit, **settings) -> pd.DataFrame:
    return flat(toolkit.technicals.get_bollinger_bands(close_column="Close", **settings))


def state(entry: pd.Series, exit_: pd.Series) -> pd.Series:
    """1 from a close that gives an entry until a close that gives an exit, else 0."""
    s = pd.Series(np.nan, index=entry.index)
    s[entry] = 1
    s[exit_ & ~entry] = 0
    return s.ffill().fillna(0)


def rules(bands: pd.DataFrame) -> tuple[pd.Series, pd.Series]:
    """The lower band rule (buy below the lower band, sell above the middle band) and the breakout rule (buy above the upper band, sell below the middle band)."""
    close = bands["Close"]
    revert = state(close < bands["Lower Band"], close > bands["Middle Band"])
    breakout = state(close > bands["Upper Band"], close < bands["Middle Band"])
    return revert, breakout


def position(held: pd.Series, days, delay=1) -> pd.Series:
    return held.reindex(days).ffill().shift(delay)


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
    """t-value of the mean daily difference between two return series."""
    d = np.log1p(a) - np.log1p(b)
    return float(d.mean() / d.std() * len(d) ** 0.5)


def lead(held, market, bills, cost=COST) -> float:
    """The rule's compound return per year minus a fixed mix with the same average share in shares."""
    s = held.mean()
    return yearly(follow(held, market, bills, cost)) - yearly(s * market + (1 - s) * bills)


def next_days(returns: pd.Series, days=20) -> pd.Series:
    """Compound return over the next `days` trading days, starting the day after."""
    log = np.log1p(returns)
    return np.expm1(log[::-1].rolling(days).sum()[::-1].shift(-1))


def hac_t(y: pd.Series, dummies: pd.DataFrame, lags=20) -> dict:
    """Newey-West t-values of the gap after each signal against other days."""
    import statsmodels.api as sm

    fit = sm.OLS(y.values, sm.add_constant(dummies.astype(float)).values).fit(cov_type="HAC", cov_kwds={"maxlags": lags})
    return dict(zip(dummies.columns, fit.tvalues[1:]))


def chart(kind, label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def charts():
    out, facts = {}, {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    toolkit = Toolkit(["^GSPC"], api_key=key, start_date="1927-12-30", end_date=END, enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    bands = bands_of(toolkit).reindex(close.index)
    all_market, all_bills = french("F-F_Research_Data_Factors_daily_CSV.zip")
    below, above = bands["Close"] < bands["Lower Band"], bands["Close"] > bands["Upper Band"]
    known = bands["Lower Band"].notna()

    # 1. the bands in early 2020, and the share of closes outside them by decade against a random walk
    rng = np.random.default_rng(1928)
    walk = []
    for _ in range(40):
        price = pd.Series(np.exp(np.cumsum(rng.normal(0, 0.01, 25_000))))
        middle, spread = price.rolling(20).mean(), price.rolling(20).std(ddof=0)
        walk.append(((price < middle - 2 * spread) | (price > middle + 2 * spread))[19:].mean())
    walk_share = float(np.mean(walk))
    outside = (below | above)[known]
    decade = outside.index.year // 10 * 10
    by_decade = outside.groupby(decade).mean()
    by_decade.index = [f"{d}s" for d in by_decade.index]
    by_decade = pd.DataFrame({"S&P 500": by_decade, "Random walk": walk_share})
    facts["outside"] = {"all": float(outside.mean()), "below": float(below[known].mean()), "above": float(above[known].mean()), "random walk": walk_share, "by decade": by_decade["S&P 500"].to_dict()}
    early_2020 = bands.loc["2020-01-02":"2020-06-30", ["Close", "Upper Band", "Middle Band", "Lower Band"]].rename(columns={"Close": "S&P 500"})
    early_2020.index = [str(i) for i in early_2020.index]
    facts["outside"]["2020 below"] = [str(i) for i in below.loc["2020-02-01":"2020-04-30"][below.loc["2020-02-01":"2020-04-30"]].index]
    out["bbt-bands"] = {
        "type": "tabs", "title": "The S&P 500 and its Bollinger Bands", "source": INDEX_SOURCE,
        "note": ["The middle band is the 20-day simple moving average of the S&P 500's close. The upper and lower bands lie two standard deviations of the last 20 closes above and below it, the standard deviation taken over the whole 20 days (dividing by 20), as Bollinger defines it.",
                 f"Since 1928, {facts['outside']['all']:.1%} of closes fell outside the bands: {facts['outside']['below']:.1%} below the lower band and {facts['outside']['above']:.1%} above the upper band. A simulated random walk, a price whose daily moves are independent of each other, closes outside bands built the same way on {walk_share:.1%} of days (40 runs of 25,000 days with daily moves of 1%)."],
        "tabs": [chart("line", "Early 2020", "The S&P 500 and its Bollinger Bands in early 2020", early_2020, "price", 2, subtitle="Daily close, middle band (20-day average) and bands two standard deviations above and below it, January to June 2020",
                       markers=[{"x": "2020-03-23", "label": "Pandemic low"}]),
                 chart("bar", "By decade", "Share of closes outside the Bollinger Bands, by decade", by_decade, subtitle="Share of trading days with a close above the upper band or below the lower band, 20 days and two standard deviations, 1928 to 2025")],
    }

    # 2. the next 20 trading days after a close below the lower band, above the upper band and after any day
    market_next = next_days(all_market)
    flags = pd.DataFrame({"below": below, "above": above}).reindex(all_market.index).fillna(False).astype(bool)
    after, facts["after"] = {}, {}
    for name, (a, z) in {BEFORE: (START, "1982-12-31"), AFTER: (SPLIT, LAST_WINDOW)}.items():
        y, f = market_next[a:z], flags[a:z]
        after[name] = {"Below the lower band": y[f.below].mean(), "Any day": y.mean(), "Above the upper band": y[f.above].mean()}
        facts["after"][name] = {**after[name], "days below": int(f.below.sum()), "days above": int(f.above.sum()), "rose below": float((y[f.below] > 0).mean()), "rose any": float((y > 0).mean()),
                                "t": hac_t(y, f)}
        early = ~y.index.year.isin([1987, 2008, 2020])
        facts["after"][name]["without 1987, 2008 and 2020"] = {"below": float(y[f.below & early].mean()), "any": float(y[early].mean())}
    index_next = next_days(close.pct_change().reindex(all_market.index).fillna(0))
    facts["after"]["S&P 500 price"] = {name: {"below": float(index_next[a:z][flags[a:z].below].mean()), "any": float(index_next[a:z].mean()), "above": float(index_next[a:z][flags[a:z].above].mean())}
                                       for name, (a, z) in {BEFORE: (START, "1982-12-31"), AFTER: (SPLIT, LAST_WINDOW)}.items()}
    after = pd.DataFrame(after)
    t = facts["after"]
    out["bbt-after"] = {
        **chart("bar", "", "The US stock market in the 20 trading days after a close outside the bands", after), "cards": False,
        "subtitle": "Average compound return with dividends over the next 20 trading days, signals on the S&P 500's close, 1928 to 1982 and 1983 to 2025", "source": SOURCE,
        "note": [f"The return is that of the whole US stock market with dividends, from the day after the close until 20 trading days later. Windows run to 31 December 2025, so the last signal counted is on 28 November 2025. Up to 1982 the S&P 500 closed below its lower band on {t[BEFORE]['days below']:,} days and above its upper band on {t[BEFORE]['days above']:,}; from 1983 on {t[AFTER]['days below']:,} and {t[AFTER]['days above']:,} days.",
                 f"Because signals come in clusters and the windows overlap, the gaps are tested with Newey-West standard errors (20 lags). Up to 1982 the gap after a close below the lower band has a t-value of {t[BEFORE]['t']['below']:.1f} and after a close above the upper band {t[BEFORE]['t']['above']:.1f}; from 1983 {t[AFTER]['t']['below']:.1f} and {t[AFTER]['t']['above']:.1f}.",
                 f"Without 1987, 2008 and 2020, the years with the largest falls, the 20 days after a close below the lower band from 1983 still returned {t[AFTER]['without 1987, 2008 and 2020']['below']:.1%} on average, against {t[AFTER]['without 1987, 2008 and 2020']['any']:.1%} after any day. On the S&P 500's own price, without dividends, the pattern is the same: from 1983 {t['S&P 500 price'][AFTER]['below']:.1%} after a close below the lower band against {t['S&P 500 price'][AFTER]['any']:.1%}."],
    }
    del out["bbt-after"]["label"]

    # 3. the lower band rule against holding shares and a fixed mix, and both rules by decade
    revert, breakout = rules(bands)
    held_r, held_b = position(revert, all_market.index), position(breakout, all_market.index)
    facts["rules"] = {}
    for name, (a, z) in {"all": (START, END), "before": (START, "1982-12-31"), "after": (SPLIT, END)}.items():
        m, b = all_market[a:z], all_bills[a:z]
        row = {"hold": yearly(m)}
        for label, held in (("revert", held_r[a:z]), ("breakout", held_b[a:z])):
            s = held.mean()
            fixed = s * m + (1 - s) * b
            net, gross = follow(held, m, b), follow(held, m, b, 0)
            row[label] = {"share": float(s), "switches a year": float(held.diff().abs().sum() / (len(held) / days_per_year(held))), "net": yearly(net), "gross": yearly(gross), "mix": yearly(fixed),
                          "t net-mix": t_gap(net, fixed), "t gross-mix": t_gap(gross, fixed), "fall": largest_fall(net), "fall mix": largest_fall(fixed),
                          "vol": float(net.std() * days_per_year(net) ** 0.5), "vol mix": float(fixed.std() * days_per_year(fixed) ** 0.5)}
        facts["rules"][name] = row
    m, b, h = all_market[SPLIT:END], all_bills[SPLIT:END], held_r[SPLIT:END]
    net = follow(h, m, b)
    same_risk = float(net.std() / m.std())
    facts["rules"]["after"]["same-risk mix"] = {"share": same_risk, "return": yearly(same_risk * m + (1 - same_risk) * b)}
    facts["rules"]["after"]["sharpe"] = {n: float((x - b).mean() / x.std() * 252 ** 0.5) for n, x in (("revert", net), ("mix", h.mean() * m + (1 - h.mean()) * b), ("hold", m))}
    value = pd.DataFrame({HOLD: m, REVERT: net, MIX: h.mean() * m + (1 - h.mean()) * b}).add(1).cumprod() * 100
    falls = value / value.cummax().clip(lower=100) - 1
    month = value.index.asfreq("M")
    decades = {"1928 to 1939": ("1928-03-01", "1939-12-31"), **{f"{d}s": (f"{d}-01-01", f"{d + 9}-12-31") for d in range(1940, 2020, 10)}, "2020 to 2025": ("2020-01-01", END)}
    by_decade = pd.DataFrame({name: {"Lower band rule": lead(held_r[a:z], all_market[a:z], all_bills[a:z]), "Breakout rule": lead(held_b[a:z], all_market[a:z], all_bills[a:z])}
                              for name, (a, z) in decades.items()}).T
    facts["rules"]["decades"] = by_decade.to_dict("index")
    facts["rules"]["sub-periods"] = {name: {"revert": lead(held_r[a:z], all_market[a:z], all_bills[a:z]), "breakout": lead(held_b[a:z], all_market[a:z], all_bills[a:z]), "carry-over": float(all_market[a:z].autocorr())}
                                     for name, (a, z) in {"1983 to 1989": (SPLIT, "1989-12-31"), "1990 to 2025": ("1990-01-01", END)}.items()}
    # the same rules on the S&P 500's own price up to 1982, and the day-to-day carry-over of both series
    index_return = close.pct_change().reindex(all_market.index).fillna(0)
    early = slice(START, "1982-12-31")
    facts["rules"]["before"]["on the index"] = {"revert": lead(held_r[early], index_return[early], all_bills[early]), "breakout": lead(held_b[early], index_return[early], all_bills[early]),
                                                "carry-over market": float(all_market[early].autocorr()), "carry-over index": float(index_return[early].autocorr())}
    r = facts["rules"]
    markers = [{"x": "1987-10", "label": "Black Monday"}, {"x": "2008-10", "label": "2008"}, {"x": "2020-03", "label": "Pandemic"}]
    out["bbt-rules"] = {
        "type": "tabs", "title": "Trading at the Bollinger Bands against holding US shares", "source": SOURCE,
        "note": [f"From March 1928 to December 2025 the lower band rule earned {r['all']['revert']['net']:.1%} a year after costs, a fixed mix with its average share in shares ({r['all']['revert']['share']:.0%}) {r['all']['revert']['mix']:.1%} and holding shares {r['all']['hold']:.1%}. Up to 1982 the breakout rule earned {r['before']['breakout']['net']:.1%} a year against {r['before']['breakout']['mix']:.1%} for its mix, and from 1983 {r['after']['breakout']['net']:.1%} against {r['after']['breakout']['mix']:.1%}.",
                 f"The lower band rule buys the US stock market at the close of a day on which the S&P 500 closed below its lower band and sells at the first close above the middle band, holding one-month Treasury bills in between. The breakout rule buys at a close above the upper band and sells at the first close below the middle band. Both earn from the day after the signal, and each switch costs {COST:.1%}. Returns include dividends and are before taxes and inflation.",
                 f"From 1983 the lower band rule held shares on {r['after']['revert']['share']:.0%} of days, and the fixed mix holds that share every day without costs. The rule earned {r['after']['revert']['net']:.1%} a year after costs, the mix {r['after']['revert']['mix']:.1%} (t-value of the gap {r['after']['revert']['t net-mix']:.1f}) and holding shares {r['after']['hold']:.1%}. The rule's volatility was {r['after']['revert']['vol']:.1%} a year, the mix's {r['after']['revert']['vol mix']:.1%}; a mix with the rule's volatility, {same_risk:.0%} in shares, earned {r['after']['same-risk mix']['return']:.1%} a year.",
                 f"In the third tab each decade has its own fixed mix. Up to 1982 the breakout rule's lead over its mix has a t-value of {r['before']['breakout']['t net-mix']:.1f} and from 1983 {r['after']['breakout']['t net-mix']:.1f}; the lower band rule's {r['before']['revert']['t net-mix']:.1f} and {r['after']['revert']['t net-mix']:.1f}. John Bollinger introduced the bands in 1983. From 1983 to 1989 the lower band rule was {r['sub-periods']['1983 to 1989']['revert']:+.1%} a year against its mix and the breakout rule {r['sub-periods']['1983 to 1989']['breakout']:+.1%}; from 1990 {r['sub-periods']['1990 to 2025']['revert']:+.1%} and {r['sub-periods']['1990 to 2025']['breakout']:+.1%}.",
                 f"Up to 1982 the broad US market carried a day's move into the next far more than the S&P 500 did (a correlation of {r['before']['on the index']['carry-over market']:.2f} between one day's return and the next, against {r['before']['on the index']['carry-over index']:.2f}). For the broad market it was {r['sub-periods']['1983 to 1989']['carry-over']:.2f} from 1983 to 1989 and {r['sub-periods']['1990 to 2025']['carry-over']:.2f} from 1990. Traded on the S&P 500's own price, the breakout rule's lead over its mix up to 1982 is {r['before']['on the index']['breakout']:+.1%} a year and the lower band rule's {r['before']['on the index']['revert']:+.1%}."],
        "tabs": [chart("line", "Value of $100", "Value of $100 from 1983", value.groupby(month).last(), "price", 2, subtitle="Dividends reinvested, after costs, logarithmic scale, end of month, January 1983 to December 2025", log=True, markers=markers),
                 chart("line", "Fall from the peak", "Fall from the previous peak", falls.groupby(month).last(), subtitle="Share of the highest value before, end of month, January 1983 to December 2025", markers=markers),
                 {**chart("bar", "By decade", "Return of each rule minus its fixed mix, by decade", by_decade), "subtitle": "Difference in compound return per year after 0.1% a switch, percentage points, March 1928 to December 2025", "markers": [{"x": "1980s", "label": "Bands introduced"}]}],
    }

    # 4. the squeeze: BandWidth and the volatility that followed
    width = flat(toolkit.technicals.get_bollinger_percent_b_and_bandwidth(close_column="Close"))["BandWidth"].reindex(close.index)
    daily = close.pct_change()
    vol_next = daily[::-1].rolling(20).std()[::-1].shift(-1) * 252 ** 0.5
    vol_last = daily.rolling(20).std() * 252 ** 0.5
    move_next = next_days(daily).abs()
    ok = width.notna() & vol_next.notna() & width.rolling(125).min().notna() & (width.index <= pd.Period(LAST_WINDOW, freq="D"))
    tenth = pd.qcut(width[ok], 10, labels=[f"{i}" for i in range(1, 11)])
    names = {"1": "Narrowest tenth", "10": "Widest tenth"}
    squeeze_table = pd.DataFrame({"Last 20 days": vol_last[ok], "Next 20 days": vol_next[ok], "tenth": tenth}).groupby("tenth", observed=True).mean()
    squeeze_table.index = [names.get(i, f"{i}") for i in squeeze_table.index]
    squeeze = (width <= width.rolling(125).min()) & ok
    first = squeeze & ~squeeze.shift(1).rolling(20, min_periods=1).max().fillna(0).astype(bool)
    facts["squeeze"] = {"episodes": int(first.sum()), "vol next": float(vol_next[first].mean()), "vol last": float(vol_last[first].mean()), "vol any": float(vol_next[ok].mean()),
                        "move next": float(move_next[first].mean()), "move any": float(move_next[ok].mean()), "move over 5%": float((move_next[first] > 0.05).mean()), "move over 5% any": float((move_next[ok] > 0.05).mean()),
                        "table": squeeze_table.to_dict("index")}
    q = facts["squeeze"]
    out["bbt-squeeze"] = {
        **chart("bar", "", "Volatility of the S&P 500 by the width of its Bollinger Bands", squeeze_table), "cards": False,
        "subtitle": "Annualised volatility of daily price returns in the 20 trading days before and after, by tenth of BandWidth, 1928 to 2025", "source": INDEX_SOURCE,
        "note": ["BandWidth is the distance between the upper and the lower band divided by the middle band. Each trading day is sorted into a tenth by its BandWidth, from the narrowest to the widest, and the bars show the average volatility of the S&P 500's daily returns over the 20 days before and the 20 days after.",
                 f"A squeeze here is a BandWidth at its lowest of the last 125 trading days, about six months, counted once per episode. After the {q['episodes']} squeezes since 1928 the next 20 days had a volatility of {q['vol next']:.1%} a year, against {q['vol last']:.1%} in the 20 days before and {q['vol any']:.1%} after an average day. The index moved more than 5% either way over the next 20 days after {q['move over 5%']:.0%} of squeezes and after {q['move over 5% any']:.0%} of all days."],
    }
    del out["bbt-squeeze"]["label"]

    # 5. other settings, the cost of a switch and five markets from 1990
    settings, facts["settings"] = {}, {}
    for window, width_sd in SETTINGS:
        r_, b_ = rules(bands_of(toolkit, window=window, num_std_dev=width_sd).reindex(close.index))
        hr, hb = position(r_, all_market.index)[SPLIT:END], position(b_, all_market.index)[SPLIT:END]
        settings[f"{window} days, {width_sd:g} sd"] = {"Lower band rule": lead(hr, all_market[SPLIT:END], all_bills[SPLIT:END]), "Breakout rule": lead(hb, all_market[SPLIT:END], all_bills[SPLIT:END])}
    settings = pd.DataFrame(settings).T
    facts["settings"] = settings.to_dict("index")
    costs = pd.DataFrame({"Lower band rule": {f"{c:.2%}": lead(held_r[SPLIT:END], all_market[SPLIT:END], all_bills[SPLIT:END], c) for c in [step / 2000 for step in range(7)]}})
    facts["costs"] = costs["Lower band rule"].to_dict()
    markets, facts["markets"] = {}, {}
    for ticker, name in OTHERS.items():
        index = Toolkit([ticker], api_key=key, start_date="1989-01-01", end_date=END, enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
        price = index.get_historical_data(period="daily")["Close"].squeeze().dropna()
        own = bands_of(index).reindex(price.index)
        r_, _ = rules(own)
        returns = price.pct_change().loc["1990-01-01":]
        held = r_.shift(1).loc[returns.index]
        markets[name] = {"Before costs": lead(held, returns, returns * 0, 0), f"After {COST:.1%} a switch": lead(held, returns, returns * 0)}
        ahead = next_days(price.pct_change()).loc["1990-01-01":LAST_WINDOW]
        low = (own["Close"] < own["Lower Band"]).loc[ahead.index]
        facts["markets"][name] = {**markets[name], "next 20 below": float(ahead[low].mean()), "next 20 any": float(ahead.mean())}
    markets = pd.DataFrame(markets).T
    out["bbt-checks"] = {
        "type": "tabs", "title": "The Bollinger Band rules with other settings, costs and markets", "source": "S&P Dow Jones Indices, FTSE Russell, Nikkei, Deutsche Börse and Hang Seng Indexes, daily closes via Yahoo Finance; Kenneth French Data Library, data to 31 December 2025",
        "note": ["Each bar is a rule's compound return per year minus a fixed mix of shares and cash with the rule's average share in shares. Bollinger suggests 1.9 standard deviations for 10 days and 2.1 for 50 days.",
                 f"From 1990 the 20 trading days after a close below the lower band returned more on average than 20 days after any day in all five markets, for example {facts['markets']['S&P 500']['next 20 below']:.1%} against {facts['markets']['S&P 500']['next 20 any']:.1%} for the S&P 500 and {facts['markets']['DAX']['next 20 below']:.1%} against {facts['markets']['DAX']['next 20 any']:.1%} for the DAX, price returns without dividends.",
                 "In the first two tabs the rules trade the US stock market with Treasury bills as cash, from January 1983. In the third the lower band rule trades each index's own price, in its own currency and without dividends, from January 1990, with cash that earns no interest."],
        "tabs": [chart("bar", "Settings", "Each rule minus its fixed mix, five settings", settings, subtitle="Difference in compound return per year after 0.1% a switch, percentage points, US stock market, January 1983 to December 2025"),
                 chart("bar", "Cost of a switch", "Lower band rule minus its fixed mix, by the cost of a switch", costs, subtitle="Difference in compound return per year, percentage points, cost as a share of the amount traded, January 1983 to December 2025"),
                 chart("bar", "Five markets", "Lower band rule minus its fixed mix, five stock markets", markets, subtitle="Difference in compound return per year, percentage points, price returns in local currency, January 1990 to December 2025")],
    }
    return out, facts


if __name__ == "__main__":
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

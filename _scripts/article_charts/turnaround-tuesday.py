"""The charts of /articles/turnaround-tuesday.

Writes assets/data/article-charts/turnaround-tuesday.json and nothing else. Daily index prices come through the
Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these indices start much
later; Kenneth French's daily factors come through the Finance Toolkit as well.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/turnaround-tuesday.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "turnaround-tuesday"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_FRENCH_ONLY = "Kenneth French Data Library, Fama/French research factors (daily), data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (TSX, FTSE Russell, Deutsche Börse, Euronext, SIX, BME, Nikkei, Hang Seng Indexes, Korea Exchange, BSE, S&P Dow Jones Indices) via Yahoo Finance, daily closing prices, data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily); S&P Dow Jones Indices, S&P 500 via Yahoo Finance; data to 31 December 2025"
MARKETS = {
    "^GSPTSE": "S&P/TSX",
    "^FTSE": "FTSE 100",
    "^GDAXI": "DAX",
    "^FCHI": "CAC 40",
    "^AEX": "AEX",
    "^SSMI": "SMI",
    "^IBEX": "IBEX 35",
    "^N225": "Nikkei 225",
    "^HSI": "Hang Seng",
    "^KS11": "KOSPI",
    "^BSESN": "Sensex",
    "^AXJO": "S&P/ASX 200",
}
EUROPE = ["^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX"]
PERIODS = {"1953 to 1979": ("1953", "1979"), "1980 to 2025": ("1980", "2025")}
COST = 0.001  # assumed cost of one round trip, in at Monday's close and out at Tuesday's close
BINS = [
    ("Fell 2% or more", -np.inf, -0.02),
    ("Fell 1% to 2%", -0.02, -0.01),
    ("Fell 0.5% to 1%", -0.01, -0.005),
    ("Fell less than 0.5%", -0.005, 0.0),
    ("Rose", 0.0, np.inf),
]


def values(series, digits: int = 6) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def welch_t(a: pd.Series, b: pd.Series) -> float:
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def to_dates(series: pd.Series) -> pd.Series:
    series = series.dropna()
    if isinstance(series.index, pd.PeriodIndex):
        series.index = series.index.to_timestamp()
    return series


def days(returns: pd.Series) -> pd.DataFrame:
    """Each day's return next to the return of the trading day before it and both weekdays."""
    returns = returns.dropna()
    weekday = pd.Series(returns.index.dayofweek, index=returns.index)
    frame = pd.DataFrame({"r": returns, "prev": returns.shift(1), "wd": weekday, "prevwd": weekday.shift(1)})
    return frame.iloc[1:]


def tuesdays(frame: pd.DataFrame) -> pd.DataFrame:
    """Tuesdays that follow a Monday session (no holiday in between)."""
    return frame[(frame["wd"] == 1) & (frame["prevwd"] == 0)]


def later_weekdays(frame: pd.DataFrame) -> pd.DataFrame:
    """Wednesdays to Fridays that follow the session of the day before."""
    return frame[(frame["wd"] >= 2) & (frame["wd"] <= 4) & (frame["prevwd"] == frame["wd"] - 1)]


def gap(frame: pd.DataFrame) -> float:
    return frame["r"][frame["prev"] < 0].mean() - frame["r"][frame["prev"] > 0].mean()


def tuesday_extra_gap(frame: pd.DataFrame) -> tuple[float, float]:
    """How much larger the gap after a fall is on Tuesday than on Wednesday to Friday, with a robust t-value."""
    z = pd.concat([tuesdays(frame), later_weekdays(frame)])
    z = z[z["prev"] != 0]
    fell, tue = (z["prev"] < 0).astype(float), (z["wd"] == 1).astype(float)
    x = np.column_stack([np.ones(len(z)), fell, tue, fell * tue])
    beta = np.linalg.lstsq(x, z["r"].to_numpy(), rcond=None)[0]
    e = z["r"].to_numpy() - x @ beta
    xtx = np.linalg.inv(x.T @ x)
    cov = xtx @ (x.T * e**2) @ x @ xtx
    return beta[3], beta[3] / np.sqrt(cov[3, 3])


def charts() -> dict:
    out = {}
    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")

    sp_toolkit = Toolkit(["^GSPC"], api_key=key, start_date="1950-01-03", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    sp_close = to_dates(sp_toolkit.get_historical_data(period="daily")["Close"].squeeze())
    # from 1953, the first full year after the NYSE stopped trading on Saturdays
    sp = days(sp_close.pct_change()).loc["1953":"2025"]

    # --- the Tuesday after a falling and after a rising Monday ---
    stats = {}
    for label, (a, b) in {**PERIODS, "1993 to 2025": ("1993", "2025")}.items():
        d = sp.loc[a:b]
        t = tuesdays(d)
        fell, rose = t[t["prev"] < 0], t[t["prev"] > 0]
        extra, extra_t = tuesday_extra_gap(d)
        later = later_weekdays(d)
        stats[label] = {
            "fell": fell["r"].mean(), "rose": rose["r"].mean(), "n_fell": len(fell), "n_rose": len(rose),
            "hit_fell": (fell["r"] > 0).mean(), "hit_rose": (rose["r"] > 0).mean(), "hit_all": (d["r"] > 0).mean(),
            "t": welch_t(fell["r"], rose["r"]), "extra": extra, "extra_t": extra_t,
            "later_fell": later["r"][later["prev"] < 0].mean(), "later_rose": later["r"][later["prev"] > 0].mean(),
        }
    out["ttu-split"] = {
        "type": "bar",
        "title": "The Tuesday after a falling and after a rising Monday",
        "x": list(stats),
        "series": [
            {"name": "After a falling Monday", "data": values([s["fell"] for s in stats.values()])},
            {"name": "After a rising Monday", "data": values([s["rose"] for s in stats.values()])},
        ],
        "format": "percent",
        "cards": False,
        "subtitle": "Average price change of the S&P 500 on Tuesdays that followed a Monday session, by the sign of Monday's change, 1953 to 1979, 1980 to 2025 and 1993 to 2025",
        "note": [
            "; ".join(f"{k}: {s['n_fell']} Tuesdays after a falling Monday rose on {s['hit_fell']:.1%} of them, {s['n_rose']} after a rising Monday on {s['hit_rose']:.1%}, and all days on {s['hit_all']:.1%}" for k, s in stats.items()) + ".",
            "t-values of the difference (Welch): " + "; ".join(f"{k} {s['t']:.2f}" for k, s in stats.items()) + f". After Bessembinder and Hertzel's article (1993 to 2025) the Tuesday after a falling Monday averaged {stats['1993 to 2025']['fell']:.2%} and after a rising one {stats['1993 to 2025']['rose']:.2%}.",
            "Returns are price changes without dividends. Tuesdays after a Monday holiday and Mondays that closed unchanged are left out.",
        ],
        "source": SOURCE_SP,
    }

    # --- per decade: Tuesday against Wednesday to Friday, French's market from 1927 ---
    # French's daily file starts in July 1926; the Toolkit reads it from its own start date
    french_toolkit = Toolkit(["^GSPC"], api_key=key, start_date="1926-07-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    factors = french_toolkit.performance.get_factor_returns(["Mkt-RF", "RF"])
    factors = to_dates(factors).loc[:"2025-12-31"]
    market = (factors["Mkt-RF"] + factors["RF"]).dropna()
    fr = days(market)
    decades, tue_gap, later_gap = [], [], []
    for start in range(1920, 2030, 10):
        d = fr[(fr.index.year >= max(start, 1927)) & (fr.index.year < start + 10)]
        decades.append(f"{start}s")
        tue_gap.append(gap(tuesdays(d)))
        later_gap.append(gap(later_weekdays(d)))
    french = {}
    for label, (a, b) in {"1927 to 1979": ("1927", "1979"), "1980 to 2025": ("1980", "2025")}.items():
        t = tuesdays(fr.loc[a:b])
        french[label] = (t["r"][t["prev"] < 0].mean(), t["r"][t["prev"] > 0].mean(), welch_t(t["r"][t["prev"] < 0], t["r"][t["prev"] > 0]))
    out["ttu-decades"] = {
        "type": "bar",
        "title": "The day after a fall, minus the day after a rise",
        "x": decades,
        "series": [
            {"name": "Tuesday", "data": values(tue_gap)},
            {"name": "Wednesday to Friday", "data": values(later_gap)},
        ],
        "format": "percent",
        "subtitle": "Average return of the US stock market on the day after a falling day minus after a rising day, Tuesdays against Wednesdays to Fridays, per decade, 1927 to 2025 (the 1920s from 1927, the 2020s to 2025)",
        "note": [
            "Above zero, the market did better the day after a fall: prices turned around. Below zero, a fall was followed by a weaker day: prices kept going the same way.",
            "In the S&P 500 the Tuesday gap minus the Wednesday to Friday gap was " + "; ".join(f"{s['extra']:.2%} from {k} (t-value {s['extra_t']:.2f}, robust standard errors)" for k, s in stats.items()) + ". "
            + "In French's market the Tuesday after a falling Monday averaged " + "; ".join(f"{v[0]:.2%} against {v[1]:.2%} after a rising one from {k} (t-value {v[2]:.2f})" for k, v in french.items()) + ".",
            "French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, with dividends. Before 1953 Saturdays were trading days too; Monday to Tuesday is not affected by that.",
        ],
        "source": SOURCE_FRENCH_ONLY,
    }

    # --- by the size of Monday's move, against Wednesday to Friday after a move of the same size ---
    size_tabs = []
    size_notes = []
    for label, (a, b) in reversed(list(PERIODS.items())):
        d = sp.loc[a:b]
        t, later = tuesdays(d), later_weekdays(d)
        tue_vals, later_vals, counts = [], [], []
        for name, low, high in BINS:
            tb = t[(t["prev"] > low) & (t["prev"] <= high)] if high <= 0 else t[t["prev"] > 0]
            lb = later[(later["prev"] > low) & (later["prev"] <= high)] if high <= 0 else later[later["prev"] > 0]
            tue_vals.append(tb["r"].mean())
            later_vals.append(lb["r"].mean())
            counts.append((name, len(tb), (tb["r"] > 0).mean(), len(lb)))
        size_tabs.append({
            "type": "bar", "label": label, "x": [b[0] for b in BINS],
            "series": [
                {"name": "Tuesday", "data": values(tue_vals)},
                {"name": "Wednesday to Friday", "data": values(later_vals)},
            ],
            "format": "percent",
        })
        big_tue = t[t["prev"] <= -0.02]["r"]
        size_notes_sd = f"daily volatility on Tuesdays after a fall of 2% or more {big_tue.std():.2%}, on all days {d['r'].std():.2%}"
        size_notes.append(f"{label}: " + "; ".join(f"{n.lower()} {k} Tuesdays (rose on {h:.0%}), {m} later weekdays" for n, k, h, m in counts) + f"; {size_notes_sd}.")
    d = sp.loc["1980":"2025"]
    t = tuesdays(d)
    fell = t[t["prev"] < 0]
    big = fell[fell["prev"] <= -0.02]
    small = fell[fell["prev"] > -0.02]
    out["ttu-size"] = {
        "type": "tabs",
        "title": "The day after a fall, by the size of the fall",
        "subtitle": "Average price change of the S&P 500 on Tuesdays by Monday's change, and on Wednesdays to Fridays by the change of the day before",
        "note": size_notes + [
            f"From 1980 to 2025 the {len(big)} Tuesdays after a Monday fall of 2% or more gave {big['r'].sum() / fell['r'].sum():.0%} of the summed gains of all {len(fell)} Tuesdays after a falling Monday. After the smaller falls Tuesday still averaged {small['r'].mean():.2%}, against {t['r'][t['prev'] > 0].mean():.2%} after a rising Monday (t-value {welch_t(small['r'], t['r'][t['prev'] > 0]):.2f}).",
        ],
        "source": SOURCE_SP,
        "tabs": size_tabs,
    }

    # --- twelve other markets, each against its own Monday ---
    toolkit = Toolkit(list(MARKETS), api_key=key, start_date="1999-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Close"]
    rets, res, pooled = {}, {}, []
    for ticker in MARKETS:
        c = to_dates(close[ticker])
        # leave out the days on which the market was closed and Yahoo Finance repeats the last price
        c = c[c.diff() != 0]
        rets[ticker] = c.pct_change()
        d = days(rets[ticker]).loc["2000":"2025"]
        t = tuesdays(d)
        t = t[t["prev"] != 0]
        res[ticker] = {"gap": gap(t), "t": welch_t(t["r"][t["prev"] < 0], t["r"][t["prev"] > 0]), "later": gap(later_weekdays(d))}
        pooled.append(pd.DataFrame({"r": t["r"], "fell": (t["prev"] < 0).astype(float), "date": t.index}))
    res = pd.DataFrame(res).T.sort_values("gap", ascending=False)
    # all markets together, with standard errors clustered by date because the markets share their days
    p = pd.concat(pooled)
    x = np.column_stack([np.ones(len(p)), p["fell"]])
    beta = np.linalg.lstsq(x, p["r"].to_numpy(), rcond=None)[0]
    u = p["r"].to_numpy() - x @ beta
    xtx = np.linalg.inv(x.T @ x)
    meat = np.zeros((2, 2))
    for idx in p.groupby("date").indices.values():
        g = x[idx].T @ u[idx]
        meat += np.outer(g, g)
    pooled_t = beta[1] / np.sqrt((xtx @ meat @ xtx)[1, 1])
    europe = pd.DataFrame(rets)[EUROPE].loc["2000":"2025"].dropna(how="any").mean(axis=1)
    et = tuesdays(days(europe))
    out["ttu-markets"] = {
        "type": "hbar",
        "title": "The Tuesday after a falling Monday, minus after a rising Monday",
        "x": [MARKETS[k] for k in res.index],
        "series": [{"name": "Gap", "data": values(res["gap"])}],
        "format": "percent",
        "subtitle": "Average price change on Tuesdays after the same market fell on Monday minus after it rose, twelve stock indices, 2000 to 2025",
        "note": [
            f"The gap was too large to be chance (t-value of 2 or more) in {int((res['t'] >= 2).sum())} of the 12 markets: " + ", ".join(f"{MARKETS[k]} {v:.2f}" for k, v in res["t"].items()) + f". All twelve together: {beta[1]:.2%} (t-value {pooled_t:.2f}, clustered by date because the markets share their days).",
            f"The six European indices, which trade at the same hours, averaged into one market: {et['r'][et['prev'] < 0].mean():.2%} on the Tuesday after a falling Monday and {et['r'][et['prev'] > 0].mean():.2%} after a rising one (t-value {welch_t(et['r'][et['prev'] < 0], et['r'][et['prev'] > 0]):.2f}). Wednesday to Friday after a fall minus after a rise, per market: " + ", ".join(f"{MARKETS[k]} {v:.2%}" for k, v in res["later"].items()) + ".",
            "Price changes in each index's own currency, without dividends apart from the DAX. Asian markets close before the US opens, so their Tuesday follows the US Monday.",
        ],
        "source": SOURCE_MARKETS,
    }

    # --- in the market only on Tuesdays after a falling Monday, in bills otherwise ---
    sig_days = tuesdays(sp)
    signal = sig_days[sig_days["prev"] < 0].index
    df = pd.DataFrame({"m": market, "rf": factors["RF"]}).loc["1953":"2025"]
    on = df.index.isin(signal)
    trade = {}
    for label, (a, b) in {**PERIODS, "1993 to 2025": ("1993", "2025")}.items():
        sel = (df.index >= a) & (df.index <= f"{b}-12-31")
        x, s = df[sel], on[sel]
        n = len(set(x.index.year))
        rule = pd.Series(np.where(s, x["m"], x["rf"]))
        costs = pd.Series(np.where(s, x["m"] - COST, x["rf"]))
        excess = (x["m"] - x["rf"])[s]
        per_year = lambda r: (1 + r).prod() ** (1 / n) - 1  # noqa: E731
        trade[label] = {
            "rule": per_year(rule), "costs": per_year(costs), "bills": per_year(x["rf"]), "market": per_year(x["m"]),
            "per_trade": excess.mean(), "trades": s.sum() / n, "t": excess.mean() / excess.std() * np.sqrt(len(excess)),
            "sd_on": x["m"][s].std(), "sd_all": x["m"].std(),
        }
    x = df.loc["1980":"2025"]
    s = on[df.index >= "1980"]
    lines = pd.DataFrame({
        "Market all the time": x["m"].to_numpy(),
        "Tuesdays after a falling Monday": np.where(s, x["m"], x["rf"]),
        "The same after costs": np.where(s, x["m"] - COST, x["rf"]),
        "Treasury bills": x["rf"].to_numpy(),
    }, index=x.index)
    growth = (1 + lines).groupby(lines.index.year).prod().cumprod()
    growth = pd.concat([pd.DataFrame([[1.0] * 4], columns=growth.columns, index=[1979]), growth])
    out["ttu-trade"] = {
        "type": "line",
        "title": "In the market only on the Tuesday after a falling Monday",
        "x": [str(y) for y in growth.index],
        "series": [{"name": c, "data": values(growth[c], 3)} for c in growth.columns],
        "format": "multiple",
        "log": True,
        "subtitle": "Growth of $1 in the US stock market all the time, in the market only on Tuesdays after the S&P 500 fell on Monday and in Treasury bills otherwise, before and after an assumed cost, and in bills, with dividends, end of year, 1979 to 2025 (log scale)",
        "note": [
            "; ".join(f"{k}: the rule {v['rule']:.1%} a year, {v['costs']:.1%} after costs, bills {v['bills']:.1%}, the market all the time {v['market']:.1%}" for k, v in trade.items()) + ".",
            "; ".join(f"{k}: {v['trades']:.0f} trades a year, {v['per_trade']:.2%} above bills per trade (t-value {v['t']:.2f}), daily volatility {v['sd_on']:.2%} on the trading days against {v['sd_all']:.2%} on all days" for k, v in trade.items()) + ".",
            f"The rule buys at the Monday close that gives the signal and sells at Tuesday's close. The cost is an assumed {COST:.1%} per round trip, not a measured one, and taxes are left out. Returns are Kenneth French's value-weighted US market with dividends and the one-month Treasury bill.",
        ],
        "source": SOURCE_FRENCH,
    }

    # --- the largest Monday falls and the Tuesday after ---
    t = tuesdays(sp.loc["1980":"2025"])
    worst = t.nsmallest(12, "prev").sort_index()
    fell = t[t["prev"] < 0]
    rose = t[t["prev"] > 0]
    ex = t[~t.index.year.isin([2008, 2020])]
    ex_fell, ex_rose = ex[ex["prev"] < 0], ex[ex["prev"] > 0]
    dec = {}
    for a, b in [("1980", "1989"), ("1990", "1999"), ("2000", "2009"), ("2010", "2019"), ("2020", "2025")]:
        dd = t.loc[a:b]
        dec[f"{a} to {b}"] = gap(dd)
    out["ttu-falls"] = {
        "type": "bar",
        "title": "The twelve largest Monday falls and the Tuesday after",
        "x": [d.strftime("%-d %b %Y") for d in worst.index],
        "series": [
            {"name": "Monday", "data": values(worst["prev"])},
            {"name": "Tuesday", "data": values(worst["r"])},
        ],
        "format": "percent",
        "subtitle": "Price change of the S&P 500 on the twelve Mondays with the largest falls from 1980 to 2025 and on the Tuesday after each (dates are the Tuesdays)",
        "note": [
            f"Without the years 2008 and 2020 the Tuesday after a falling Monday averaged {ex_fell['r'].mean():.2%} from 1980 to 2025, against {ex_rose['r'].mean():.2%} after a rising one (t-value {welch_t(ex_fell['r'], ex_rose['r']):.2f}); with them {fell['r'].mean():.2%} against {rose['r'].mean():.2%}.",
            "The gap per decade: " + "; ".join(f"{k} {v:.2%}" for k, v in dec.items()) + ".",
            "Returns are price changes without dividends.",
        ],
        "source": SOURCE_SP,
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

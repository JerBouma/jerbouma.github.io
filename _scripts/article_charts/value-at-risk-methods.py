"""The charts of /articles/value-at-risk-methods.

Writes assets/data/article-charts/value-at-risk-methods.json and nothing else. Everything comes through the Finance
Toolkit (needs an API key in FINANCIAL_MODELING_PREP_KEY):

- daily closes of the S&P 500 (^GSPC, from January 1985), the DAX (^GDAXI, from March 1996) and the VIX (^VIX, from
  January 1990) with `Toolkit.get_historical_data` (FinancialModelingPrep), and the 13-week Treasury bill rate with
  `Toolkit.get_treasury_data`;
- the rolling historical Value at Risk with `toolkit.risk.get_value_at_risk(rolling=...)`, the one-window historical,
  parametric (gaussian) and Student t Value at Risk with `get_value_at_risk(period="all")`;
- option prices and deltas with `financetoolkit.options.get_black_scholes` and `get_delta`.

The Monte Carlo Value at Risk is drawn here with numpy (normal, Student t and resampled returns), the calculation
the article's buttons ask of `get_value_at_risk(method="monte_carlo")`.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/value-at-risk-methods.py

Every rolling estimate is set from the returns before the day it is tested on (shifted by one day). Days with an
unchanged close (exchange holidays the data fill with the last close) stay in the rolling windows but are left out of
the breach counts, as in /articles/value-at-risk-backtest.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "value-at-risk-methods"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
START, END = "1985-01-01", "2025-12-31"
END_NOTE = "data to 31 December 2025"
SPX = f"S&P Dow Jones Indices, S&P 500 daily closes via FinancialModelingPrep, {END_NOTE}"
WINDOW = 250
HORIZON = 10
OPTION_DAYS = 21


def fix(frame):
    frame = frame.copy()
    frame.index = pd.to_datetime(frame.index.astype(str))
    return frame.sort_index().loc[:END]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def fetch():
    from financetoolkit import Toolkit

    toolkit = Toolkit(["^GSPC", "^GDAXI", "^VIX"], api_key=KEY, start_date=START, end_date=END,
                      benchmark_ticker=None, progress_bar=False)
    data = toolkit.get_historical_data(period="daily")
    close, returns = fix(data["Close"]), fix(data["Return"])
    hist = {}
    for alpha in (0.01, 0.05):
        hist[(alpha, WINDOW)] = fix(toolkit.risk.get_value_at_risk(period="daily", alpha=alpha, rolling=WINDOW,
                                                                  method="historic"))
    hist[(0.01, 1000)] = fix(toolkit.risk.get_value_at_risk(period="daily", alpha=0.01, rolling=1000,
                                                           method="historic"))
    bills = fix(toolkit.get_treasury_data()["Close"]["13 Week"])

    year = Toolkit(["^GSPC"], api_key=KEY, start_date="2024-12-31", end_date=END, benchmark_ticker=None,
                   progress_bar=False)
    year_returns = fix(year.get_historical_data(period="daily")[["Return"]]).iloc[:, 0].loc["2025-01-01":].dropna()
    one_window = {}
    for method in ("historic", "gaussian", "studentt"):
        for alpha in (0.01, 0.05):
            one_window[(method, alpha)] = float(
                year.risk.get_value_at_risk(period="all", alpha=alpha, method=method).values.ravel()[0])
    return close, returns, hist, bills, year_returns.values, one_window


def rolling_table(ticker, returns, hist, start, end):
    ret = returns[ticker].dropna()
    table = pd.DataFrame({"ret": ret})
    for (alpha, window), frame in hist.items():
        table[f"h{alpha}_{window}"] = frame[ticker].reindex(ret.index).shift(1)
    for alpha, window in ((0.01, WINDOW), (0.05, WINDOW), (0.01, 1000)):
        table[f"g{alpha}_{window}"] = (ret.rolling(window).mean()
                                       + stats.norm.ppf(alpha) * ret.rolling(window).std()).shift(1)
    table = table[table["ret"] != 0].loc[start:end]
    return table.dropna(subset=[c for c in table.columns if c.endswith(f"_{WINDOW}")])


def breaches(table, column, alpha):
    data = table[["ret", column]].dropna()
    return float((data["ret"] < data[column]).mean() / alpha)


def monte_carlo(sample):
    mu, sd = sample.mean(), sample.std(ddof=1)
    df, loc, scale = stats.t.fit(sample)
    out = {}
    for alpha in (0.01, 0.05):
        rng = np.random.default_rng(0)
        out[alpha] = {
            "normal": np.quantile(rng.normal(mu, sd, 100_000), alpha),
            "studentt": np.quantile(loc + scale * rng.standard_t(df, 100_000), alpha),
            "resampled": np.quantile(rng.choice(sample, 100_000), alpha),
        }
    rng = np.random.default_rng(1)
    spread = {}
    for draws in (1_000, 10_000, 100_000):
        estimates = [np.quantile(rng.normal(mu, sd, draws), 0.01) for _ in range(200)]
        spread[draws] = (min(estimates), max(estimates))
    return out, spread, df


def option_test(close, returns, bills):
    from financetoolkit.options import get_black_scholes, get_delta

    spx = close["^GSPC"].dropna()
    spx = spx[spx.pct_change() != 0]
    vix = close["^VIX"].reindex(spx.index).ffill() / 100
    rate = bills.reindex(spx.index).ffill()
    ret = spx.pct_change()
    sd = ret.rolling(WINDOW).std()
    t0, t1 = OPTION_DAYS / 252, (OPTION_DAYS - HORIZON) / 252
    z99 = stats.norm.ppf(0.99)
    rng = np.random.default_rng(0)
    rows = []
    for i in spx.index.get_indexer(spx.loc["1990-01-01":END].index):
        if i + HORIZON >= len(spx) or np.isnan(vix.iloc[i]) or np.isnan(sd.iloc[i]):
            continue
        s0, v0, r0 = spx.iloc[i], vix.iloc[i], rate.iloc[i]
        p0 = get_black_scholes(s0, s0, r0, v0, t0, put_option=True)
        d0 = get_delta(s0, s0, t0, r0, v0, put_option=True)
        s10 = sd.iloc[i] * np.sqrt(HORIZON)
        # a sold put loses when the put gains: loss = new price minus the premium, per unit of index
        delta_normal = z99 * abs(d0) * s10
        draws = rng.normal(0, s10, 10_000)
        mc = np.quantile((get_black_scholes(s0 * (1 + draws), s0, r0, v0, t1, put_option=True) - p0) / s0, 0.99)
        scenarios = ret.iloc[i - WINDOW + 1:i + 1].values * np.sqrt(HORIZON)
        hs = np.quantile((get_black_scholes(s0 * (1 + scenarios), s0, r0, v0, t1, put_option=True) - p0) / s0, 0.99)
        actual = (get_black_scholes(spx.iloc[i + HORIZON], s0, r0, vix.iloc[i + HORIZON], t1, put_option=True)
                  - p0) / s0
        rows.append((spx.index[i], delta_normal, mc, hs, actual, p0 / s0))
    table = pd.DataFrame(rows, columns=["date", "delta", "mc", "hs", "loss", "premium"]).set_index("date")

    # the profit and loss curve on 31 December 2025
    s0, v0, r0 = spx.iloc[-1], vix.iloc[-1], rate.iloc[-1]
    p0 = get_black_scholes(s0, s0, r0, v0, t0, put_option=True)
    d0 = get_delta(s0, s0, t0, r0, v0, put_option=True)
    moves = np.round(np.arange(-0.15, 0.1001, 0.01), 2)
    full = -(get_black_scholes(s0 * (1 + moves), s0, r0, v0, t1, put_option=True) - p0) / s0
    linear = -d0 * moves  # a sold put gains minus its delta times the move (a put's delta is negative)
    return table, moves, full, linear, (s0, v0, r0, p0 / s0, d0)


def main():
    close, returns, hist, bills, year, one = fetch()
    spx = rolling_table("^GSPC", returns, hist, "1990-01-01", END)
    dax = rolling_table("^GDAXI", returns, hist, "2001-01-01", END)
    charts = {}

    # 1. the same year, three methods
    mc, spread, df = monte_carlo(year)
    charts["vrm-same-day"] = {
        "type": "tabs",
        "title": "One-day Value at Risk of the S&P 500 by method",
        "source": SPX,
        "note": [
            "All three estimates use the same 250 daily returns, those of 2025, with their own average return. "
            "Historical simulation takes the loss below which the worst 1% (or 5%) of those days fall. The parametric "
            "method assumes a normal distribution with the year's average and standard deviation. Monte Carlo draws "
            "100,000 returns from that same normal distribution and takes the quantile of the draws.",
            "With 250 days, the 99% historical figure rests on the three worst days of the year, all in early April "
            "2025, after the United States announced sweeping new tariffs.",
        ],
        "tabs": [
            {"label": "99% confidence", "type": "bar",
             "subtitle": "Loss on a day that should be exceeded on 1 day in 100, from the 250 trading days of 2025",
             "format": "percent", "x": ["Historical simulation", "Parametric (normal)", "Monte Carlo (normal draws)"],
             "series": [{"name": "Value at Risk", "data": [r(-one[("historic", 0.01)]), r(-one[("gaussian", 0.01)]),
                                                           r(-mc[0.01]["normal"])]}]},
            {"label": "95% confidence", "type": "bar",
             "subtitle": "Loss on a day that should be exceeded on 1 day in 20, from the 250 trading days of 2025",
             "format": "percent", "x": ["Historical simulation", "Parametric (normal)", "Monte Carlo (normal draws)"],
             "series": [{"name": "Value at Risk", "data": [r(-one[("historic", 0.05)]), r(-one[("gaussian", 0.05)]),
                                                           r(-mc[0.05]["normal"])]}]},
        ],
    }

    # 2. breaches at 95% and 99%, S&P 500 and DAX
    def breach_tab(table, label, period):
        return {"label": label, "type": "bar",
                "subtitle": f"Days with a loss beyond the one-day Value at Risk, as a multiple of the number promised, "
                            f"250-day window, {period}",
                "format": "multiple", "x": ["95% confidence", "99% confidence"],
                "hlines": [{"value": 1, "label": "As promised"}],
                "series": [
                    {"name": "Historical simulation", "data": [r(breaches(table, "h0.05_250", 0.05), 2),
                                                               r(breaches(table, "h0.01_250", 0.01), 2)]},
                    {"name": "Parametric (normal)", "data": [r(breaches(table, "g0.05_250", 0.05), 2),
                                                             r(breaches(table, "g0.01_250", 0.01), 2)]},
                ]}

    ratio99 = (spx["h0.01_250"] / spx["g0.01_250"])
    ratio95 = (spx["h0.05_250"] / spx["g0.05_250"])
    charts["vrm-breaches"] = {
        "type": "tabs",
        "title": "Breaches of historical and parametric Value at Risk",
        "source": f"S&P 500 and DAX daily closes via FinancialModelingPrep, {END_NOTE}",
        "note": [
            f"Each estimate is set from the 250 trading days before the day it is tested on. The S&P 500 test covers "
            f"{len(spx):,} trading days from 1990 to 2025, so a correct 99% model has about {len(spx) // 100} days "
            f"beyond it and a correct 95% model about {len(spx) // 20}.",
            f"At 99% historical simulation gave the larger loss on {(spx['h0.01_250'] < spx['g0.01_250']).mean():.0%} "
            f"of days, on average {ratio99.mean() - 1:.0%} larger than the parametric figure; at 95% the two were "
            f"equal on average (ratio {ratio95.mean():.2f}).",
        ],
        "tabs": [breach_tab(spx, "S&P 500, 1990 to 2025", "1990 to 2025"),
                 breach_tab(dax, "DAX, 2001 to 2025", "2001 to 2025")],
    }

    # 3. Monte Carlo with three distributions, and its noise
    charts["vrm-monte-carlo"] = {
        "type": "tabs",
        "title": "Monte Carlo Value at Risk of the S&P 500 by what it draws from",
        "source": SPX,
        "note": [
            f"Each estimate draws 100,000 one-day returns from a distribution fitted to the 250 trading days of 2025: a "
            f"normal distribution with the year's average and standard deviation, a Student t distribution fitted by "
            f"maximum likelihood ({df:.1f} degrees of freedom, a fat tail), or the year's own returns drawn at random "
            f"with replacement.",
            "The second tab repeats the normal draw 200 times for each number of draws and shows the lowest and highest "
            "of the 200 estimates.",
        ],
        "tabs": [
            {"label": "By distribution", "type": "bar",
             "subtitle": "One-day 99% Value at Risk from 100,000 draws, 250 trading days of 2025",
             "format": "percent", "x": ["Normal draws", "Student t draws", "Resampled 2025 returns"],
             "hlines": [{"value": r(-one[("historic", 0.01)]), "label": "Historical simulation"}],
             "series": [{"name": "Value at Risk", "data": [r(-mc[0.01]["normal"]), r(-mc[0.01]["studentt"]),
                                                           r(-mc[0.01]["resampled"])]}]},
            {"label": "By number of draws", "type": "bar",
             "subtitle": "Lowest and highest of 200 Monte Carlo estimates of the one-day 99% Value at Risk, normal "
                         "draws, 250 trading days of 2025",
             "format": "percent", "x": ["1,000 draws", "10,000 draws", "100,000 draws"],
             "hlines": [{"value": r(-one[("gaussian", 0.01)]), "label": "Parametric"}],
             "series": [{"name": "Lowest estimate", "data": [r(-spread[n][1]) for n in spread]},
                        {"name": "Highest estimate", "data": [r(-spread[n][0]) for n in spread]}]},
        ],
    }

    # 4. a sold put: straight line against full repricing
    table, moves, full, linear, (s0, v0, r0, prem, d0) = option_test(close, returns, bills)
    hit = {c: float((table["loss"] > table[c]).mean() / 0.01) for c in ("delta", "mc", "hs")}
    charts["vrm-option"] = {
        "type": "tabs",
        "title": "Value at Risk of a sold S&P 500 put",
        "source": f"S&P 500 and Cboe VIX daily closes via FinancialModelingPrep, 13-week Treasury bill rate, {END_NOTE}",
        "note": [
            f"The position is one sold one-month (21 trading days) at-the-money put on the S&P 500, priced with "
            f"Black-Scholes at the VIX and the 13-week bill rate, without dividends. On 31 December 2025 it brought "
            f"in {prem:.1%} of the index level and had a delta of {d0:.2f}.",
            "The horizon is ten trading days, as in the Basel rules for market risk capital. The delta-normal method "
            "treats the put as {:.2f} of the index and applies the normal distribution of the past 250 days. Full "
            "revaluation prices the put again in every scenario, at the same volatility: Monte Carlo in 10,000 normal "
            "draws, historical simulation in the past 250 daily returns scaled to ten days.".format(-d0),
            f"The test starts a new position on each of the {len(table):,} trading days from 1990 to 2025 and prices "
            f"it ten trading days later at the index and VIX of that day. The ten-day windows overlap, so the counts "
            f"are less certain than their number of days suggests.",
        ],
        "tabs": [
            {"label": "Profit and loss", "type": "line",
             "subtitle": "Profit or loss of the sold put after ten trading days, % of the index level, by the move in "
                         "the index, 31 December 2025",
             "format": "percent", "xname": "Move in the S&P 500 over ten trading days",
             "x": [f"{m:+.0%}".replace("+0%", "0%") for m in moves],
             "series": [{"name": "Full revaluation", "data": [r(v) for v in full]},
                        {"name": "Delta (straight line)", "data": [r(v) for v in linear]}]},
            {"label": "Breaches, 1990 to 2025", "type": "bar",
             "subtitle": "Ten-day losses beyond the 99% Value at Risk, as a multiple of the number promised, new "
                         "position each trading day, 1990 to 2025",
             "format": "multiple", "x": ["Delta-normal", "Monte Carlo, full revaluation",
                                         "Historical, full revaluation"],
             "hlines": [{"value": 1, "label": "As promised"}],
             "series": [{"name": "Breaches against promised",
                         "data": [r(hit["delta"], 2), r(hit["mc"], 2), r(hit["hs"], 2)]}]},
        ],
    }

    # 5. the window against the method
    weekly = spx[["h0.01_250", "g0.01_250", "h0.01_1000"]].dropna()
    weekly = weekly.groupby(weekly.index.to_period("W-FRI")).tail(1)  # the last trading day of each week
    gap_method = (spx["h0.01_250"] - spx["g0.01_250"]).abs().mean()
    gap_window = (spx["h0.01_250"] - spx["h0.01_1000"]).abs().mean()
    charts["vrm-window"] = {
        "type": "line",
        "title": "One-day 99% Value at Risk of the S&P 500 by method and window",
        "subtitle": "Loss on a day that should be exceeded on 1 day in 100, set the day before, end of each week, "
                    "1990 to 2025",
        "source": SPX,
        "format": "percent",
        "markers": [{"x": "2008-09-19", "label": "Lehman"}, {"x": "2020-03-20", "label": "Pandemic"}],
        "note": [
            f"On an average day from 1990 to 2025 the historical and parametric estimates over the same 250 days were "
            f"{gap_method:.1%} of the index apart, while historical simulation over 250 and over 1,000 days were "
            f"{gap_window:.1%} apart.",
            f"With the 1,000-day window historical simulation was breached {breaches(spx, 'h0.01_1000', 0.01):.1f} "
            f"times and the parametric method {breaches(spx, 'g0.01_1000', 0.01):.1f} times as often as promised.",
        ],
        "x": [d.strftime("%Y-%m-%d") for d in weekly.index],
        "series": [{"name": "Historical, 250 days", "data": [r(-v) for v in weekly["h0.01_250"]]},
                   {"name": "Parametric, 250 days", "data": [r(-v) for v in weekly["g0.01_250"]]},
                   {"name": "Historical, 1,000 days", "data": [r(-v) for v in weekly["h0.01_1000"]]}],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")

    # the numbers of the text
    print("one window", {k: round(v, 4) for k, v in one.items()})
    print("monte carlo", {a: {k: round(v, 4) for k, v in m.items()} for a, m in mc.items()}, "t df", round(df, 2))
    print("spread", {n: tuple(round(x, 4) for x in s) for n, s in spread.items()})
    for name, t in (("S&P 500", spx), ("DAX", dax)):
        print(name, len(t), {c: round(breaches(t, c, a), 2) for c, a in
                             (("h0.05_250", .05), ("g0.05_250", .05), ("h0.01_250", .01), ("g0.01_250", .01))})
    print("ratio 99", round(ratio99.mean(), 3), "share hist larger", round((spx['h0.01_250'] < spx['g0.01_250']).mean(), 3),
          "ratio 95", round(ratio95.mean(), 3))
    print("avg VaR", {c: round(-spx[c].mean(), 4) for c in ("h0.01_250", "g0.01_250", "h0.05_250", "g0.05_250", "h0.01_1000")})
    print("gap method", round(gap_method, 4), "gap window", round(gap_window, 4),
          "1000d", round(breaches(spx, "h0.01_1000", .01), 2), round(breaches(spx, "g0.01_1000", .01), 2))
    print("option", len(table), {k: round(v, 2) for k, v in hit.items()}, "mc/delta", round((table.mc / table.delta).mean(), 3),
          "hs/delta", round((table.hs / table.delta).mean(), 3), "premium", round(table.premium.mean(), 4),
          "mean loss", round(table.loss.mean(), 4))
    print("option 31 Dec 2025", round(s0, 2), v0, r0, round(prem, 4), round(d0, 3))
    print("curve", dict(zip(moves[:6], np.round(full[:6], 4))), dict(zip(moves[:6], np.round(linear[:6], 4))))
    last = table.iloc[-1]
    print("last option row", table.index[-1], last.round(4).to_dict())


if __name__ == "__main__":
    main()

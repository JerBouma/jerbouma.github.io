"""The charts of /articles/regime-switching.

Writes assets/data/article-charts/regime-switching.json and nothing else. The data are Kenneth French's monthly and
weekly US stock market returns (Mkt-RF plus RF) and the one-month Treasury bill (RF), July 1926 to December 2025,
through the Finance Toolkit's get_factor_returns:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/regime-switching.py

Every model is the Finance Toolkit's two-regime Markov switching model (Econometrics class,
get_markov_regime_switching) with a switching mean and volatility, NumPy seeded with 0 before each fit. The storm
regime is the one with the higher volatility (Regime 2). "Known at the time" refits the model at the end of every
month from December 1936 to November 2025 on the returns up to that month and takes the probability of the storm
regime in that last month, which uses no later data. "With hindsight" is the smoothed probability of the model
fitted on all months to December 2025.

The month-by-month refits take about half an hour on two processes. With REGIME_CACHE set to a directory, the fits
are saved there as CSV files and read back on the next run.
"""

import json
import logging
import os
import warnings
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Toolkit

warnings.filterwarnings("ignore")

SLUG = "regime-switching"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")
CACHE = Path(os.environ["REGIME_CACHE"]) if os.environ.get("REGIME_CACHE") else None
SOURCE = "Kenneth French Data Library, US stock market and Treasury bill returns; data to 31 December 2025"
MARKERS = [{"x": "1929-10", "label": "1929 crash"}, {"x": "1987-10", "label": "Black Monday"},
           {"x": "2008-10", "label": "2008"}, {"x": "2020-03", "label": "Pandemic"}]


def r4(value):
    return None if value is None or pd.isna(value) else round(float(value), 4)


def label(date):
    return date.strftime("%Y-%m") if isinstance(date, pd.Period) else pd.Timestamp(date).strftime("%Y-%m")


def get_returns(period):
    toolkit = Toolkit(["SPY"], api_key=API_KEY, start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period=period)
    factors.index = factors.index.end_time.normalize()
    factors = factors.loc[:"2025-12-31"]
    return factors["Mkt-RF"] + factors["RF"], factors["RF"]


def fit(series, end=None, **kwargs):
    np.random.seed(0)
    data = (series.loc[:end] if end is not None else series).rename("Market").to_frame()
    return Econometrics(data=data, changes="none").get_markov_regime_switching(**kwargs)


def storm_now(args):
    """The storm probability in the last month of the data up to end, and the storm regime's parameters."""
    series, end = args
    logging.disable(logging.WARNING)
    summary = fit(series, end).iloc[:, 0]
    probability = summary["Current Regime Probability"]
    storm = probability if summary["Current Regime"] == 2 else 1 - probability
    return {"date": end, "storm": float(storm), "storm volatility": float(summary["Regime 2 Volatility"]),
            "storm duration": float(summary["Regime 2 Expected Duration"]), "storm share": float(summary["Regime 2 Share"])}


def cached(name, series, ends):
    path = CACHE / f"{SLUG}-{name}.csv" if CACHE else None
    if path is not None and path.exists():
        return pd.read_csv(path, parse_dates=["date"]).set_index("date")
    with Pool(2) as pool:
        rows = pool.map(storm_now, [(series, end) for end in ends], chunksize=8)
    table = pd.DataFrame(rows).set_index("date")
    if path is not None:
        table.to_csv(path)
    return table


def growth(returns):
    return (1 + returns).cumprod()


def stats(returns, bills):
    years = len(returns) / 12
    value = growth(returns)
    return {"per year": r4(value.iloc[-1] ** (1 / years) - 1), "volatility": r4(returns.std() * 12**0.5),
            "largest fall": r4((value / value.cummax() - 1).min()),
            "sharpe": r4((returns - bills.loc[returns.index]).mean() / returns.std() * 12**0.5)}


def main():
    logging.disable(logging.WARNING)
    market, bills = get_returns("monthly")
    weekly, _ = get_returns("weekly")
    facts = {}

    # 1. the model on all months, with hindsight
    summary = fit(market).iloc[:, 0]
    smoothed = fit(market, probabilities=True).iloc[:, 1]
    smoothed.index = pd.DatetimeIndex(smoothed.index.to_timestamp(how="end").normalize()
                                      if isinstance(smoothed.index, pd.PeriodIndex) else smoothed.index).normalize()
    facts["full sample"] = {k: r4(v) for k, v in summary.items()}
    storm_months = smoothed > 0.5
    facts["storm share by decade"] = storm_months.groupby(storm_months.index.year // 10 * 10).mean().round(3).to_dict()
    facts["storm months 1929-1939 share of all"] = r4(storm_months.loc["1929":"1939"].sum() / storm_months.sum())
    spells = (storm_months.astype(int).diff() != 0).cumsum()
    bands = []
    for _, group in storm_months.groupby(spells):
        if group.iloc[0]:
            bands.append({"from": label(group.index[0]), "to": label(group.index[-1])})
    facts["storm spells"] = [(b["from"], b["to"]) for b in bands]
    for regimes, start in [(2, "1946-01"), (3, "1926-07")]:
        other = fit(market.loc[start:], regimes=regimes).iloc[:, 0]
        facts[f"{regimes} regimes from {start}"] = {k: r4(v) for k, v in other.items()}
    three = fit(market, regimes=3, probabilities=True)
    wildest = three.values.argmax(axis=1) == 2
    facts["3 regimes: wildest months"] = [label(three.index[wildest][0]), label(three.index[wildest][-1]), int(wildest.sum())]

    x = [label(d) for d in market.index]
    chart_states = {
        "type": "tabs",
        "title": "Calm and storm in the US stock market",
        "tabs": [
            {"label": "Chance of a storm", "type": "line", "format": "percent", "x": x, "markers": MARKERS,
             "title": "Probability of the storm regime, with hindsight",
             "subtitle": "Two-regime Markov switching model fitted on all months, July 1926 to December 2025",
             "series": [{"name": "Storm regime", "area": True, "data": [r4(v) for v in smoothed.reindex(market.index)]}]},
            {"label": "Monthly return", "type": "bar", "format": "percent", "x": x, "bands": bands,
             "title": "Monthly return of the US stock market",
             "subtitle": "With dividends, storm months shaded, July 1926 to December 2025",
             "series": [{"name": "Monthly return", "data": [r4(v) for v in market]}]},
        ],
        "source": SOURCE,
        "note": [
            f"The model gives each month a probability of belonging to a calm or a storm regime. Calm months averaged "
            f"{summary['Regime 1 Mean']:.1%} with a volatility of {summary['Regime 1 Volatility'] * 12**0.5:.0%} a year, storm "
            f"months {summary['Regime 2 Mean']:.1%} with {summary['Regime 2 Volatility'] * 12**0.5:.0%}. A calm spell lasted "
            f"{summary['Regime 1 Expected Duration']:.0f} months on average, a storm {summary['Regime 2 Expected Duration']:.0f}.",
            "These are smoothed probabilities: each month is judged with all the returns before and after it, so they "
            "were not known at the time. A month is shaded when the storm probability is above one half.",
        ],
    }

    # 2. the model known at the time: refitted every month on the returns up to that month
    ends = [d for d in market.index if pd.Timestamp("1936-12-31") <= d <= pd.Timestamp("2025-11-30")]
    realtime = cached("monthly", market, ends)
    storm_signal = realtime["storm"] > 0.5
    following = market.shift(-1).reindex(realtime.index)
    facts["real-time storm share"] = r4(storm_signal.mean())
    facts["hindsight storm share, same months"] = r4((smoothed.reindex(realtime.index) > 0.5).mean())
    worst = market.loc["1937-01":].nsmallest(15)
    before = [d - pd.offsets.MonthEnd(1) for d in worst.index]
    facts["15 worst months"] = {label(d): (r4(v), r4(realtime.loc[b, "storm"]), r4(smoothed.loc[d]))
                                for d, v, b in zip(worst.index, worst.values, before)}
    facts["worst months flagged the month before"] = int(sum(realtime.loc[b, "storm"] > 0.5 for b in before))
    for name, mask in [("after calm", ~storm_signal), ("after storm", storm_signal)]:
        nxt = following[mask].dropna()
        facts[f"next month {name}"] = {"months": len(nxt), "mean": r4(nxt.mean()), "volatility per year": r4(nxt.std() * 12**0.5),
                                       "average size": r4(nxt.abs().mean()), "worst": r4(nxt.min()), "best": r4(nxt.max())}
    from scipy import stats as st
    calm_next, storm_next = following[~storm_signal].dropna(), following[storm_signal].dropna()
    facts["mean difference test"] = {"t": r4(st.ttest_ind(storm_next, calm_next, equal_var=False).statistic),
                                     "p": r4(st.ttest_ind(storm_next, calm_next, equal_var=False).pvalue)}
    facts["volatility test"] = {"ratio": r4(storm_next.std() / calm_next.std()), "levene p": float(st.levene(storm_next, calm_next).pvalue)}
    picked = [pd.Timestamp(d) for d in ["1936-12-31", "1960-12-31", "1989-12-31", "2007-12-31", "2025-11-30"]]
    facts["storm regime as fitted at the time"] = {label(d): {"volatility per year": r4(realtime.loc[d, "storm volatility"] * 12**0.5),
                                                               "duration": r4(realtime.loc[d, "storm duration"]),
                                                               "share": r4(realtime.loc[d, "storm share"])} for d in picked}

    xr = [label(d) for d in realtime.index]
    chart_realtime = {
        "type": "tabs",
        "title": "The storm regime known at the time and with hindsight",
        "tabs": [
            {"label": "Probability", "type": "line", "format": "percent", "x": xr, "markers": MARKERS[1:], "directLabels": False,
             "title": "Probability of the storm regime",
             "subtitle": "Known at the end of each month and with hindsight, December 1936 to November 2025",
             "series": [{"name": "Known at the time", "data": [r4(v) for v in realtime["storm"]]},
                        {"name": "With hindsight", "data": [r4(v) for v in smoothed.reindex(realtime.index)]}]},
            {"label": "The storm as fitted", "type": "line", "format": "percent", "x": xr,
             "title": "Volatility of the storm regime as fitted at the time",
             "subtitle": "Per year, model fitted on the months up to each date, December 1936 to November 2025",
             "series": [{"name": "Storm regime", "data": [r4(v * 12**0.5) for v in realtime["storm volatility"]]}]},
        ],
        "source": SOURCE,
        "note": [
            "Known at the time: at the end of every month the model is fitted again on the returns from July 1926 up to "
            "that month, and the line shows its probability of the storm regime in that month. With hindsight: the "
            "smoothed probability of the model fitted on all months to December 2025.",
            f"Of the 15 worst months from 1937 to 2025, the model known at the time had flagged a storm at the end of the "
            f"month before in {facts['worst months flagged the month before']}; it flagged a storm in "
            f"{facts['real-time storm share']:.0%} of all months.",
        ],
    }

    # 3. the month after a calm or a storm signal
    edges = [-np.inf, -0.10, -0.05, 0.0, 0.05, 0.10, np.inf]
    names = ["< -10%", "-10 to -5%", "-5 to 0%", "0 to 5%", "5 to 10%", "> 10%"]
    shares = {}
    for name, nxt in [("After a calm signal", calm_next), ("After a storm signal", storm_next)]:
        counts = pd.cut(nxt, edges, labels=names).value_counts(normalize=True).reindex(names)
        shares[name] = [r4(v) for v in counts]
    facts["next month buckets"] = shares
    chart_next = {
        "type": "bar",
        "title": "Return of the US stock market in the month after a signal",
        "subtitle": "Share of months in each range of return, signal known at the end of the month before, January 1937 to December 2025",
        "format": "percent",
        "x": names,
        "series": [{"name": name, "data": data} for name, data in shares.items()],
        "source": SOURCE,
        "note": [
            f"{len(calm_next)} months followed a calm signal and {len(storm_next)} a storm signal. After a storm signal the "
            f"next month averaged {storm_next.mean():.1%}, against {calm_next.mean():.1%} after a calm one; the difference has a "
            f"t-value of {facts['mean difference test']['t']:.1f} (Welch), so it could be chance. The volatility was "
            f"{facts['volatility test']['ratio']:.1f} times as high (Levene test p-value below 0.001).",
        ],
    }

    # 4. a switching rule: shares after a calm signal, Treasury bills after a storm signal
    weight_now = 1 - storm_signal.astype(int)
    weight_now.index = weight_now.index + pd.offsets.MonthEnd(1)
    weight_hindsight = 1 - (smoothed > 0.5).astype(int)

    def rule(weight, start, end, cost=0.0):
        weight = weight.loc[start:end]
        returns = weight * market.loc[weight.index] + (1 - weight) * bills.loc[weight.index]
        switches = weight.diff().abs().fillna(0)
        return returns - switches * cost, int(switches.sum())

    tabs = []
    for start, end, tab in [("1937-01", "2025-12", "1937 to 2025"), ("1937-01", "1989-12", "1937 to 1989"), ("1990-01", "2025-12", "1990 to 2025")]:
        now, switches = rule(weight_now, start, end)
        costly, _ = rule(weight_now, start, end, 0.005)
        hindsight, switches_h = rule(weight_hindsight, start, end)
        hold = market.loc[start:end]
        facts[f"rule {tab}"] = {"hold": stats(hold, bills), "known at the time": stats(now, bills),
                                "known at the time, 0.5% per switch": stats(costly, bills), "with hindsight": stats(hindsight, bills),
                                "switches": switches, "switches with hindsight": switches_h,
                                "months out": int((1 - weight_now.loc[start:end]).sum()), "months": len(hold)}
        if tab == "1937 to 1989":
            continue
        tabs.append({"label": tab, "type": "line", "format": "price", "log": True, "x": [label(d) for d in hold.index],
                     "title": "Value of $1 held in shares or switched to bills",
                     "subtitle": f"Dividends reinvested, logarithmic scale, end of month, {pd.Timestamp(start).strftime('%B %Y')} "
                                 f"to {pd.Timestamp(end).strftime('%B %Y')}",
                     "series": [{"name": "Holding shares", "data": [r4(v) for v in growth(hold)]},
                                {"name": "Switching rule", "data": [r4(v) for v in growth(now)]}]})
    full = facts["rule 1937 to 2025"]
    chart_rule = {
        "type": "tabs",
        "title": "Switching to bills in the storm regime, known at the time",
        "tabs": tabs,
        "source": SOURCE,
        "note": [
            "The rule holds the US stock market in a month after a calm signal and one-month Treasury bills after a storm "
            "signal, with the probability from the model fitted on the months up to the month before.",
            f"From 1937 to 2025 the rule returned {full['known at the time']['per year']:.1%} a year with a volatility of "
            f"{full['known at the time']['volatility']:.0%}, against {full['hold']['per year']:.1%} and "
            f"{full['hold']['volatility']:.0%} for holding shares. It switched {full['switches']} times; at 0.5% per switch it "
            f"returned {full['known at the time, 0.5% per switch']['per year']:.1%}. From 1990 to 2025 it returned "
            f"{facts['rule 1990 to 2025']['known at the time']['per year']:.1%}, against {facts['rule 1990 to 2025']['hold']['per year']:.1%}.",
        ],
    }
    hold = market.loc["1937-01":"2025-12"]
    hindsight, _ = rule(weight_hindsight, "1937-01", "2025-12")
    now, _ = rule(weight_now, "1937-01", "2025-12")
    xh = [label(d) for d in hold.index]
    fall = lambda r: [r4(v) for v in growth(r) / growth(r).cummax() - 1]
    chart_hindsight = {
        "type": "tabs",
        "title": "The switching rule with hindsight",
        "tabs": [
            {"label": "Value of $1", "type": "line", "format": "price", "log": True, "x": xh,
             "title": "Value of $1 held in shares or switched to bills",
             "subtitle": "Dividends reinvested, logarithmic scale, end of month, January 1937 to December 2025",
             "series": [{"name": "Holding shares", "data": [r4(v) for v in growth(hold)]},
                        {"name": "Known at the time", "data": [r4(v) for v in growth(now)]},
                        {"name": "With hindsight", "data": [r4(v) for v in growth(hindsight)]}]},
            {"label": "Fall from the peak", "type": "line", "format": "percent", "x": xh, "directLabels": False,
             "title": "Fall from the previous peak",
             "subtitle": "Share of the highest value before, end of month, January 1937 to December 2025",
             "series": [{"name": "Holding shares", "data": fall(hold)},
                        {"name": "With hindsight", "data": fall(hindsight), "area": "down"}]},
        ],
        "source": SOURCE,
        "note": [
            "With hindsight, the rule uses the smoothed probability of the month it holds, from the model fitted on all months "
            "to December 2025. No investor had it: each month's probability depends on the returns of that month and after.",
            f"With hindsight the rule returned {full['with hindsight']['per year']:.1%} a year and its largest fall was "
            f"{-full['with hindsight']['largest fall']:.0%}, against {full['hold']['per year']:.1%} and {-full['hold']['largest fall']:.0%} "
            "for holding shares.",
        ],
    }

    # 5. weekly data: the same check of the 15 worst months, and how often weekly data flags a storm
    grid = [d for d in market.index if d.month in (6, 12) and pd.Timestamp("1936-12-31") <= d <= pd.Timestamp("2025-06-30")]
    weekly_ends = sorted(set(before) | set(grid))
    weekly_fits = cached("weekly", weekly, weekly_ends)
    facts["weekly: worst months flagged the month before"] = int(sum(weekly_fits.loc[b, "storm"] > 0.5 for b in before))
    facts["weekly: storm share in June and December"] = r4((weekly_fits.loc[grid, "storm"] > 0.5).mean())
    facts["monthly: storm share in June and December"] = r4((realtime.reindex(grid)["storm"] > 0.5).mean())

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    charts = {"rgs-states": chart_states, "rgs-realtime": chart_realtime, "rgs-next": chart_next, "rgs-rule": chart_rule, "rgs-hindsight": chart_hindsight}
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

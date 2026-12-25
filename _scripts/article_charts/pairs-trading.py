"""The charts of /articles/pairs-trading.

Writes assets/data/article-charts/pairs-trading.json and nothing else. The data are the members of the S&P 500 at
the end of every June and December from 1989 to 2025 and their daily total returns (FinancialModelingPrep, through
the Finance Toolkit's Discovery and Toolkit classes), Kenneth French's 49 US industry portfolios (daily) and the
Fama/French market factor (monthly):

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/pairs-trading.py

The rule is the distance method of Gatev, Goetzmann and Rouwenhorst (2006): at the start of every month the shares
with a price on every day of the past twelve months are matched into the 20 pairs whose normalised total-return
prices were closest (smallest sum of squared differences). Over the next six months a pair opens when the two
prices drift more than two standard deviations (of their difference in the formation period) apart: one dollar
long the share that fell behind, one dollar short the one that ran ahead. It closes when the prices cross, at the
end of the six months, or when a share stops trading. The return is on committed capital (every selected pair counts
for one dollar, open or not), and the six portfolios started one month apart are averaged, as in the paper.
"""

import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Discovery, Toolkit

SLUG = "pairs-trading"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")
SOURCE = "S&P 500 members (S&P Dow Jones Indices) and daily total returns via FinancialModelingPrep and Yahoo Finance; data to 31 December 2025"
SOURCE_IND = "Kenneth R. French Data Library, 49 Industry Portfolios (daily); data to 31 December 2025"
# second share classes, so that a company is never paired with itself
SECOND_CLASS = {"GOOG", "FOX", "NWS", "DISCK", "DISCB", "UA", "CMCSK", "VIA", "LBTYK", "ZG", "BF.A", "HEI.A", "LEN.B", "MOG.B", "BRK.A"}
PERIODS = {"1990 to 2002": ("1990-01", "2002-12"), "2003 to 2025": ("2003-01", "2025-12")}
RULE = (
    "At the start of every month the S&P 500 members with a price on every day of the past twelve months are matched "
    "into the 20 pairs whose total-return prices, both set to 1 at the start, stayed closest together. Over the next "
    "six months a pair opens when the two prices drift more than two standard deviations of their past difference "
    "apart, buying one dollar of the share that fell behind and selling one dollar of the one that ran ahead, and it "
    "closes when the prices cross, after six months or when a share stops trading."
)
COMMITTED = (
    "Returns are on committed capital: every selected pair counts for one dollar, also when it never opens, as in "
    "Gatev, Goetzmann and Rouwenhorst. Six portfolios started one month apart run side by side and each month's return "
    "is their average. A paper portfolio, before trading costs unless stated."
)


def pairs_trading(returns, members=None, pairs=20, formation=12, trading=6, trigger=2.0, wait=0, cost=0.0):
    """Gatev, Goetzmann and Rouwenhorst (2006): monthly return on committed capital and the list of trades."""
    months = returns.index.to_period("M").unique()
    payoffs, trades = {}, []
    for i in range(formation, len(months) - trading + 1):
        form = returns.loc[str(months[i - formation]):str(months[i - 1])]
        names = form.columns[form.notna().all()]
        if members is not None:  # only the index members at the end of the formation period
            names = names.intersection(members(months[i - 1].end_time))
        form = form[names]
        trade = returns.loc[str(months[i]):str(months[i + trading - 1]), names]
        # pairs with the smallest sum of squared differences between normalised prices
        price = (1 + form).cumprod().to_numpy()
        square = (price**2).sum(axis=0)
        distance = square[:, None] + square[None, :] - 2 * price.T @ price
        upper = np.triu_indices(len(names), 1)
        best = np.argsort(distance[upper])[:pairs]
        r = trade.to_numpy()
        alive = ~np.isnan(r)
        r = np.nan_to_num(r)
        level = np.cumprod(1 + r, axis=0)
        days = len(r)
        payoff = np.zeros((days, pairs))
        for j, (a, b) in enumerate(zip(upper[0][best], upper[1][best])):
            band = trigger * (price[:, a] - price[:, b]).std()
            spread = level[:, a] - level[:, b]
            side, opening, closing = 0, None, None
            for t in range(days):
                if side:
                    buy, sell = (b, a) if side < 0 else (a, b)
                    payoff[t, j] = held_long * r[t, buy] - held_short * r[t, sell]
                    gain += payoff[t, j]
                    held_long, held_short = held_long * (1 + r[t, buy]), held_short * (1 + r[t, sell])
                    stopped = not (alive[t, a] and alive[t, b]) or (t + 1 < days and not (alive[t + 1, a] and alive[t + 1, b]))
                    if closing is None and spread[t] * side >= 0:  # the prices crossed
                        closing = t + wait
                    if (closing is not None and t >= closing) or stopped or t == days - 1:
                        payoff[t, j] -= 2 * cost
                        trades.append({"start": months[i], "pair": (names[a], names[b]), "converged": closing is not None,
                                       "gain": gain - 4 * cost, "gap": abs(spread[t_open]),
                                       "opened": trade.index[t_open], "closed": trade.index[t]})
                        side, closing = 0, None
                        if stopped:
                            break
                    continue
                if opening is not None:
                    if t >= opening:
                        side, held_long, held_short, gain, t_open, opening = signal, 1.0, 1.0, 0.0, t, None
                        payoff[t, j] -= 2 * cost
                    continue
                if t < days - 1 - wait and alive[t, a] and alive[t, b] and abs(spread[t]) > band:
                    signal = -1 if spread[t] > 0 else 1  # sell the share that rose, buy the one that fell
                    if wait:
                        opening = t + wait
                    else:
                        side, held_long, held_short, gain, t_open = signal, 1.0, 1.0, 0.0, t
                        payoff[t, j] -= 2 * cost
        payoffs[months[i]] = pd.Series(payoff.mean(axis=1), index=trade.index)
    payoffs = pd.concat(payoffs, axis=1)
    # six portfolios started one month apart run side by side; each month's return is their average
    monthly = payoffs.groupby(payoffs.index.to_period("M")).sum(min_count=1).mean(axis=1)
    return monthly, pd.DataFrame(trades)


def r4(x):
    return None if pd.isna(x) else round(float(x), 4)


def per_year(x: pd.Series) -> float:
    return float(x.mean() * 12)


def t_value(x: pd.Series) -> float:
    x = x.dropna()
    return float(x.mean() / x.std() * np.sqrt(x.count()))


def load():
    discovery = Discovery(api_key=API_KEY)
    snapshots = {}
    for year in range(1989, 2026):
        for day in ("06-30", "12-31"):
            date = f"{year}-{day}"
            snapshots[pd.Timestamp(date)] = set(discovery.get_index_constituents(index="S&P 500", date=date).index)
    tickers = sorted(set().union(*snapshots.values()))
    frames = []
    for i in range(0, len(tickers), 100):
        toolkit = Toolkit(tickers[i : i + 100], api_key=API_KEY, benchmark_ticker=None, start_date="1989-01-01",
                          end_date="2025-12-31", progress_bar=False, rounding=None)
        frames.append(toolkit.get_historical_data(period="daily")["Return"])
    returns = pd.concat(frames, axis=1)
    returns = returns.loc[:, ~returns.columns.duplicated()]
    returns.index = returns.index.to_timestamp()
    # data errors treated as missing: daily moves beyond 50%, and jumps of more than 25% undone the next day
    following = returns.shift(-1)
    spike = (returns.abs() > 0.25) & (np.sign(returns) != np.sign(following)) & (((1 + returns) * (1 + following) - 1).abs() < 0.05)
    returns = returns.mask((returns.abs() > 0.5) | spike | spike.shift(1, fill_value=False))
    dates = sorted(snapshots)

    def members(day):
        latest = [d for d in dates if d <= day][-1]
        return [t for t in snapshots[latest] if t not in SECOND_CLASS]

    return returns, members, snapshots


def period_values(monthly):
    return [r4(per_year(monthly.loc[a:b])) for a, b in PERIODS.values()]


def main() -> None:
    returns, members, snapshots = load()
    charts, facts = {}, {}

    base, trades = pairs_trading(returns, members=members)
    late, _ = pairs_trading(returns, members=members, wait=1)
    base, late = base.loc["1990-01":"2025-12"], late.loc["1990-01":"2025-12"]
    for name, (a, b) in PERIODS.items():
        facts[name] = {"per year": per_year(base.loc[a:b]), "t": t_value(base.loc[a:b]),
                       "a day later": per_year(late.loc[a:b]), "t later": t_value(late.loc[a:b])}

    # chart 1: Exxon Mobil and Chevron, one trade that converged and one that did not
    tabs = []
    for label, start in (("Traded from May 2007", "2007-05"), ("Traded from March 2024", "2024-03")):
        start = pd.Period(start, "M")
        pick = trades[(trades.start == start) & trades.pair.apply(lambda p: set(p) == {"XOM", "CVX"})].iloc[0]
        trading = returns.loc[str(start):str(start + 5), ["XOM", "CVX"]]
        level = (1 + trading).cumprod()
        x = [d.strftime("%Y-%m-%d") for d in trading.index]
        series = [{"name": name, "data": [r4(v) for v in level[ticker]]} for ticker, name in (("XOM", "Exxon Mobil"), ("CVX", "Chevron"))]
        tabs.append({
            "label": label, "type": "line", "x": x, "series": series, "format": "ratio",
            "markers": [
                {"x": pick.opened.strftime("%Y-%m-%d"), "label": "Opened"},
                {"x": pick.closed.strftime("%Y-%m-%d"), "label": "Prices crossed" if pick.converged else "Closed after six months"},
            ],
        })
        facts[f"xom-cvx {label}"] = {"gain": float(pick.gain), "converged": bool(pick.converged),
                                     "opened": str(pick.opened.date()), "closed": str(pick.closed.date())}
    charts["ptd-pair"] = {
        "type": "tabs",
        "title": "Exxon Mobil and Chevron as a pair",
        "subtitle": "Total-return price over the six months of trading, 1 at the start",
        "tabs": tabs,
        "source": SOURCE,
        "note": [
            "The prices include reinvested dividends and are set to 1 at the start of the six months in which the pair is "
            "traded, as in Gatev, Goetzmann and Rouwenhorst; the pair was chosen on the twelve months before. The position opens once the gap is more than two standard deviations of the gap in the "
            "formation period, buying the share that fell behind and selling the one that ran ahead.",
            f"The 2007 trade earned {facts['xom-cvx Traded from May 2007']['gain']:.1%} on each dollar long and short; the 2024 "
            f"trade lost {-facts['xom-cvx Traded from March 2024']['gain']:.1%} and was closed at the end of the six months.",
        ],
    }

    # chart 2: return per year per period and per calendar year
    years = base.groupby(base.index.year).apply(lambda m: (1 + m).prod() - 1)
    charts["ptd-periods"] = {
        "type": "tabs",
        "title": "Pairs trading in S&P 500 shares",
        "subtitle": "Average return per year of the 20 closest pairs, on committed capital, before costs",
        "tabs": [
            {"label": "Per period", "type": "bar", "cards": False, "x": list(PERIODS),
             "series": [{"name": "Trade on the day", "data": period_values(base)},
                        {"name": "Trade a day later", "data": period_values(late)}], "format": "percent"},
            {"label": "Per year", "type": "bar", "cards": False, "x": [str(y) for y in years.index],
             "series": [{"name": "Trade on the day", "data": [r4(v) for v in years]}], "format": "percent",
             "markers": [{"x": "2008", "label": "Financial crisis"}, {"x": "2020", "label": "Pandemic"}]},
        ],
        "source": SOURCE,
        "note": [
            RULE,
            COMMITTED,
            "Trading a day later opens a pair the day after the prices drift apart and closes it the day after they cross, the "
            "paper's check on bid-ask bounce. Only about 35% to 50% of the members before 2003 have prices in the data.",
        ],
    }
    yearly = {str(k): float(v) for k, v in years.items()}
    facts["years"] = {k: round(v, 4) for k, v in yearly.items() if k in ("2000", "2001", "2002", "2007", "2008", "2009", "2020", "2022")}

    # market exposure
    factors = Toolkit(["SPY"], benchmark_ticker=None, start_date="1989-01-01", end_date="2025-12-31").performance.get_factor_returns(["Mkt-RF"], period="monthly")
    data = pd.concat([base.rename("pairs"), factors["Mkt-RF"]], axis=1).dropna()
    fit = sm.OLS(data["pairs"], sm.add_constant(data["Mkt-RF"])).fit()
    facts["beta"] = float(fit.params["Mkt-RF"])
    facts["correlation"] = float(data.corr().iloc[0, 1])
    late_data = data.loc["2003":]
    worst = late_data["Mkt-RF"] <= late_data["Mkt-RF"].quantile(0.1)
    facts["worst tenth of market months 2003-2025"] = {"pairs per year": per_year(late_data.loc[worst, "pairs"]),
                                                       "other months per year": per_year(late_data.loc[~worst, "pairs"])}

    # chart 3: why it shrank
    trades["period"] = np.where(trades.start <= pd.Period("2002-12", "M"), "1990 to 2002", "2003 to 2025")
    trades = trades[trades.start >= pd.Period("1990-01", "M")]
    rows = {}
    for name in PERIODS:
        t = trades[trades.period == name]
        starts = t.start.nunique()
        rows[name] = {"gap": t.gap.mean(), "won": t[t.converged].gain.mean(), "lost": t[~t.converged].gain.mean(),
                      "converged": t.converged.mean(), "trades per pair per half year": len(t) / (20 * starts)}
    facts["trades"] = rows
    extremes = pd.concat([trades.nsmallest(12, "gain"), trades.nlargest(12, "gain")])
    facts["extreme trades"] = [f"{t.start} {t.pair} {t.gain:.3f} {t.opened.date()} {t.closed.date()}" for t in extremes.itertuples()]
    charts["ptd-trades"] = {
        "type": "bar",
        "title": "Trades of the 20 closest pairs in S&P 500 shares",
        "subtitle": "Average per trade, on one dollar long and one dollar short, before costs",
        "x": ["Gap when the pair opened", "Result when the prices crossed", "Result when they did not"],
        "series": [{"name": name, "data": [r4(rows[name]["gap"]), r4(rows[name]["won"]), r4(rows[name]["lost"])]} for name in PERIODS],
        "format": "percent",
        "source": SOURCE,
        "note": [
            "The gap is the difference between the two prices, both set to 1 at the start of trading, on the day the "
            "pair opened. A trade where the prices did not cross closes at the end of the six months or when a share "
            "stops trading.",
            f"The prices crossed in {rows['1990 to 2002']['converged']:.0%} of the trades from 1990 to 2002 and in "
            f"{rows['2003 to 2025']['converged']:.0%} from 2003 to 2025, and a pair opened about "
            f"{rows['2003 to 2025']['trades per pair per half year']:.1f} times per six months in both periods.",
        ],
    }

    # chart 4: costs, the same 160 shares, industries
    costs = [0.0, 0.0005, 0.001]
    cost_series = []
    for c in costs:
        m, _ = pairs_trading(returns, members=members, cost=c) if c else (base, None)
        cost_series.append({"name": "No costs" if c == 0 else f"{c:.2%} per trade", "data": period_values(m.loc["1990-01":"2025-12"])})
    facts["costs"] = {s["name"]: s["data"] for s in cost_series}
    early = snapshots[pd.Timestamp("1989-12-31")] - SECOND_CLASS
    fixed_names = [t for t in returns.columns if t in early and returns[t].loc["1989-01":"2025-12"].notna().mean() > 0.999]
    fixed, _ = pairs_trading(returns[fixed_names])
    facts["fixed"] = {"shares": len(fixed_names), "values": period_values(fixed.loc["1990-01":"2025-12"])}
    ind = Toolkit(["SPY"], benchmark_ticker=None, start_date="1926-01-01", end_date="2025-12-31").performance.get_fama_and_french_portfolios("industries_49", period="daily")
    ind.index = ind.index.to_timestamp()
    industries, _ = pairs_trading(ind)
    ind_periods = {"1927-1961": ("1927-07", "1961-12"), "1962-1989": ("1962-01", "1989-12"), "1990-2002": PERIODS["1990 to 2002"], "2003-2025": PERIODS["2003 to 2025"]}
    facts["industries"] = {k: per_year(industries.loc[a:b]) for k, (a, b) in ind_periods.items()}
    facts["industries t"] = {k: t_value(industries.loc[a:b]) for k, (a, b) in ind_periods.items()}
    charts["ptd-checks"] = {
        "type": "tabs",
        "title": "Pairs trading after costs, in a fixed group of shares and in industries",
        "subtitle": "Average return per year of the 20 closest pairs, on committed capital",
        "tabs": [
            {"label": "After costs", "type": "bar", "cards": False, "x": list(PERIODS), "series": cost_series, "format": "percent"},
            {"label": "The same shares throughout", "type": "bar", "cards": False, "x": list(PERIODS),
             "series": [{"name": f"{len(fixed_names)} shares in the index at the end of 1989", "data": facts["fixed"]["values"]}], "format": "percent"},
            {"label": "Industries", "type": "bar", "cards": False, "x": list(ind_periods),
             "series": [{"name": "49 US industries", "data": [r4(v) for v in facts["industries"].values()]}], "format": "percent"},
        ],
        "source": SOURCE + "; " + SOURCE_IND.replace("; data to 31 December 2025", ""),
        "note": [
            "A cost per trade is charged on each dollar bought or sold: four trades per round trip, two when a pair opens "
            "and two when it closes.",
            f"The same shares throughout are the {len(fixed_names)} members of the S&P 500 at the end of 1989 that have a "
            "price on every day from 1989 to 2025, so all of them survived. The industries are Kenneth French's 49 US "
            "industry portfolios, value-weighted, with the same rule.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

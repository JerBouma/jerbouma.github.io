"""The charts of /articles/industry-momentum.

Writes assets/data/article-charts/industry-momentum.json and nothing else. The data are Kenneth French's 49 US
industry portfolios (value- and equal-weighted, monthly returns compounded from the daily file) and his monthly
factors (Mkt-RF, MOM, RF), both through the Finance Toolkit:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/industry-momentum.py

The industry momentum strategy follows Moskowitz and Grinblatt (1999) on 49 instead of 20 industries: each month
the industries are ranked on their return over the past L months, the best 7 are bought and the worst 7 sold with
equal weights, and each portfolio is held for H months (H overlapping portfolios, as in Jegadeesh and Titman).
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit

SLUG = "industry-momentum"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12"
N = 7
COSTS = [0.0, 0.001, 0.0025, 0.005]
SOURCE_IND = "Kenneth R. French Data Library, 49 Industry Portfolios (daily); data to 31 December 2025"
SOURCE_BOTH = "Kenneth R. French Data Library, 49 Industry Portfolios (daily) and Fama/French factors (monthly); data to 31 December 2025"
BUILD = (
    "Each month the 49 US industries of Ken French are ranked on their return over the past six months. The "
    "strategy buys the best seven and sells the worst seven, each with the same weight, and holds every such "
    "portfolio for six months, so that six portfolios formed in successive months are held at once. The shares "
    "inside an industry are weighted by market value. A paper portfolio, without costs unless stated."
)
PERIODS = {
    "1927 to 1963": ("1927-07", "1963-06"),
    "1963 to 1995": ("1963-07", "1995-07"),
    "1995 to 2025": ("1995-08", END),
}
LATE = ("1963-07", "1995-07"), ("1995-08", END)


def strategy(industries: pd.DataFrame, formation: int = 6, holding: int = 6, n: int = N):
    """Monthly return and turnover of the industry momentum strategy."""
    past = (1 + industries).rolling(formation, min_periods=formation).apply(np.prod, raw=True) - 1
    past = past.shift(1)
    rank = past.rank(axis=1, ascending=False)
    count = past.notna().sum(axis=1)
    long = rank <= n
    short = rank.gt(count - n, axis=0) & past.notna()
    weights = long.astype(float) / n - short.astype(float) / n
    held = sum(weights.shift(k) for k in range(holding)) / holding
    returns = (held * industries.fillna(0)).sum(axis=1)
    complete = sum(weights.shift(k).abs().sum(axis=1) > 1.99 for k in range(holding)) == holding
    returns[~complete] = np.nan
    turnover = (held - held.shift(1)).abs().sum(axis=1)
    return returns.loc[:END], turnover.loc[:END]


def t_value(x: pd.Series) -> float:
    x = x.dropna()
    return float(x.mean() / x.std() * np.sqrt(x.count()))


def r(x, digits: int = 4):
    return None if pd.isna(x) else round(float(x), digits)


def pct(x: float, digits: int = 1) -> str:
    return f"{x * 100:.{digits}f}%"


def main() -> None:
    toolkit = Toolkit(["SPY"], benchmark_ticker=None, start_date="1926-01-01", end_date="2025-12-31")
    value = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc[:END]
    equal = toolkit.performance.get_fama_and_french_portfolios("industries_49", weighting="equal", period="monthly").loc[:END]
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "MOM", "RF"], period="monthly").loc[:END]
    charts = {}
    keys = list(PERIODS)

    # 1. the six-month strategy per period and per decade
    ind, turnover = strategy(value, 6, 6)
    stats = {k: (ind[a:b].mean() * 12, t_value(ind[a:b])) for k, (a, b) in PERIODS.items()}
    for k, (m, t) in stats.items():
        print(f"periods {k}: {pct(m, 2)} a year, t {t:.2f}")
    full = ind["1927-07":END]
    print(f"whole {pct(full.mean() * 12, 2)} t {t_value(full):.1f}; first month {ind.first_valid_index()}")
    decades = full.groupby((full.index.year // 10) * 10).mean() * 12
    print("decades", (decades * 100).round(1).to_dict())
    decade_labels = [("1927-1929" if d == 1920 else ("2020-2025" if d == 2020 else f"{d}s")) for d in decades.index]
    charts["inm-periods"] = {
        "type": "tabs",
        "title": "Industry momentum in US shares",
        "subtitle": "Average return per year, the seven best US industries of the past six months minus the seven worst",
        "tabs": [
            {
                "label": "Per period",
                "type": "bar",
                "cards": False,
                "x": keys,
                "series": [{"name": "Industry momentum", "data": [r(stats[k][0]) for k in keys]}],
                "format": "percent",
            },
            {
                "label": "Per decade",
                "type": "bar",
                "cards": False,
                "x": decade_labels,
                "series": [{"name": "Industry momentum", "data": [r(v) for v in decades]}],
                "format": "percent",
            },
        ],
        "note": [
            BUILD,
            "Moskowitz and Grinblatt used 20 industries from July 1963 to July 1995 and bought and sold three of them. The periods here are July 1927 to June 1963, their sample, and August 1995 to December 2025. Average return per year is twelve times the average monthly return.",
            "t-values: "
            + ", ".join(f"{k} {stats[k][1]:.1f}" for k in keys)
            + f". Over the whole period, {pct(full.mean() * 12)} a year (t-value {t_value(full):.1f}).",
        ],
        "source": SOURCE_IND,
    }

    # 2. stock momentum beyond the market and beyond industry momentum, and the other way round
    data = pd.concat([ind.rename("IND"), factors["MOM"], factors["Mkt-RF"]], axis=1).dropna()
    rows = {}
    for a, b in LATE:
        x = data[a:b]
        mom_mkt = sm.OLS(x["MOM"], sm.add_constant(x[["Mkt-RF"]])).fit()
        mom_both = sm.OLS(x["MOM"], sm.add_constant(x[["Mkt-RF", "IND"]])).fit()
        ind_mkt = sm.OLS(x["IND"], sm.add_constant(x[["Mkt-RF"]])).fit()
        ind_both = sm.OLS(x["IND"], sm.add_constant(x[["Mkt-RF", "MOM"]])).fit()
        rows[(a, b)] = dict(
            corr=x["IND"].corr(x["MOM"]),
            mom_mkt=(mom_mkt.params["const"] * 12, mom_mkt.tvalues["const"]),
            mom_both=(mom_both.params["const"] * 12, mom_both.tvalues["const"]),
            ind_mkt=(ind_mkt.params["const"] * 12, ind_mkt.tvalues["const"]),
            ind_both=(ind_both.params["const"] * 12, ind_both.tvalues["const"]),
        )
        print("stocks", a, b, {k: (round(v[0], 4), round(v[1], 1)) if isinstance(v, tuple) else round(v, 2) for k, v in rows[(a, b)].items()})
    late_keys = keys[1:]
    vals = list(rows.values())
    charts["inm-stocks"] = {
        "type": "tabs",
        "title": "Stock momentum and industry momentum",
        "subtitle": "Average return per year beyond what the market explains, and beyond the market and the other strategy",
        "tabs": [
            {
                "label": "Stock momentum",
                "type": "bar",
                "cards": False,
                "x": late_keys,
                "series": [
                    {"name": "Beyond the market", "data": [r(v["mom_mkt"][0]) for v in vals]},
                    {"name": "Also beyond industry momentum", "data": [r(v["mom_both"][0]) for v in vals]},
                ],
                "format": "percent",
            },
            {
                "label": "Industry momentum",
                "type": "bar",
                "cards": False,
                "x": late_keys,
                "series": [
                    {"name": "Beyond the market", "data": [r(v["ind_mkt"][0]) for v in vals]},
                    {"name": "Also beyond stock momentum", "data": [r(v["ind_both"][0]) for v in vals]},
                ],
                "format": "percent",
            },
        ],
        "note": [
            "Stock momentum is Ken French's momentum factor (MOM): US shares with the highest return over the past year without its last month minus those with the lowest. Industry momentum is the six-month strategy on 49 industries.",
            "The return beyond the market is the constant of a regression of the strategy's monthly returns on the market's return above Treasury bills (Mkt-RF), times twelve; the second bar adds the other strategy to the regression.",
            "Stock momentum, 1963 to 1995: "
            + f"{pct(vals[0]['mom_mkt'][0])} (t-value {vals[0]['mom_mkt'][1]:.1f}) and {pct(vals[0]['mom_both'][0])} (t-value {vals[0]['mom_both'][1]:.1f}); "
            + f"1995 to 2025: {pct(vals[1]['mom_mkt'][0])} ({vals[1]['mom_mkt'][1]:.1f}) and {pct(vals[1]['mom_both'][0])} ({vals[1]['mom_both'][1]:.1f}). "
            + f"Industry momentum, 1963 to 1995: {pct(vals[0]['ind_mkt'][0])} ({vals[0]['ind_mkt'][1]:.1f}) and {pct(vals[0]['ind_both'][0])} ({vals[0]['ind_both'][1]:.1f}); "
            + f"1995 to 2025: {pct(vals[1]['ind_mkt'][0])} ({vals[1]['ind_mkt'][1]:.1f}) and {pct(vals[1]['ind_both'][0])} ({vals[1]['ind_both'][1]:.1f}). "
            + f"The monthly returns of the two strategies have a correlation of {vals[0]['corr']:.2f} and {vals[1]['corr']:.2f}.",
        ],
        "source": SOURCE_BOTH,
    }

    # 3. last month's winners against the past six months' winners
    one, _ = strategy(value, 1, 1)
    one_stats = {k: (one[a:b].mean() * 12, t_value(one[a:b])) for k, (a, b) in PERIODS.items()}
    for k, (m, t) in one_stats.items():
        print(f"one month {k}: {pct(m, 2)} t {t:.2f}")
    charts["inm-horizon"] = {
        "type": "bar",
        "cards": False,
        "title": "Industry momentum on last month's return",
        "subtitle": "Average return per year, the seven best US industries minus the seven worst, ranked on last month (held one month) or on the past six months (held six)",
        "x": keys,
        "series": [
            {"name": "Last month", "data": [r(one_stats[k][0]) for k in keys]},
            {"name": "Past six months", "data": [r(stats[k][0]) for k in keys]},
        ],
        "format": "percent",
        "note": [
            "The one-month strategy ranks the 49 industries on their return in the month before and holds the best seven minus the worst seven for one month, formed again every month.",
            "t-values of the one-month strategy: " + ", ".join(f"{k} {one_stats[k][1]:.1f}" for k in keys) + ".",
        ],
        "source": SOURCE_IND,
    }

    # 4. growth of one dollar and its falls
    growth = (1 + full.fillna(0)).cumprod()
    start = (pd.Period(full.index[0], "M") - 1).strftime("%Y-%m")
    growth = pd.concat([pd.Series([1.0], index=pd.PeriodIndex([start], freq="M")), growth])
    falls = growth / growth.cummax() - 1
    low = falls.idxmin()
    print("growth", growth[["1963-06", "1995-07", END]].round(1).to_dict(), "max fall", round(falls.min(), 3), low, "peak", growth[:low].idxmax())
    print("worst months", full.nsmallest(5).round(3).to_dict())
    spring09 = (1 + full["2009-03":"2009-05"]).prod() - 1
    summer32 = (1 + full["1932-07":"1932-08"]).prod() - 1
    print(f"Mar-May 2009 {pct(spring09)}, Jul-Aug 1932 {pct(summer32)}")
    fall09 = falls["2008-01":"2012-12"]
    print("2009 fall", round(fall09.min(), 3), fall09.idxmin())
    mom = factors["MOM"]["1927-07":END]
    print("MOM Apr 2009", round(mom["2009-04"], 3), "Aug 1932", round(mom["1932-08"], 3))
    x = [str(p) for p in growth.index]
    charts["inm-growth"] = {
        "type": "tabs",
        "title": "Value of one dollar in industry momentum",
        "subtitle": f"The seven best US industries of the past six months minus the seven worst, month-end values, {pd.Period(start, 'M').strftime('%B %Y')} to December 2025",
        "tabs": [
            {
                "label": "Growth of one dollar",
                "type": "line",
                "x": x,
                "series": [{"name": "Industry momentum", "data": [r(v, 3) for v in growth]}],
                "format": "price",
                "log": True,
                "markers": [{"x": "1932-08", "label": "Summer 1932"}, {"x": "2009-04", "label": "Spring 2009"}],
            },
            {
                "label": "Fall from the high",
                "type": "line",
                "x": x,
                "series": [{"name": "Industry momentum", "data": [r(v, 4) for v in falls], "area": "down"}],
                "format": "percent",
                "markers": [{"x": "1932-08", "label": "Summer 1932"}, {"x": "2009-04", "label": "Spring 2009"}],
            },
        ],
        "note": [
            BUILD,
            f"The worst month was August 1932 ({pct(full['1932-08'])}), when the market rose by more than a third after its Depression low, and the second worst April 2009 ({pct(full['2009-04'])}). From its high of {growth[:low].idxmax().strftime('%B %Y')} the strategy lost {pct(-falls.min(), 0)} to {low.strftime('%B %Y')} and passed that high again in {growth[growth.index > growth[:low].idxmax()][growth[growth.index > growth[:low].idxmax()] >= growth[:low].max()].index[0].strftime('%B %Y')}.",
            "The growth line is on a log scale, so equal distances are equal percentage changes.",
        ],
        "source": SOURCE_IND,
    }

    # 5. costs and the weighting of shares inside an industry
    late = slice(*PERIODS["1995 to 2025"])
    cost_rows = []
    avg_turnover = turnover["1928-01":END].mean()
    for c in COSTS:
        net = ind - turnover * c
        cost_rows.append((net[late].mean() * 12, t_value(net[late])))
        print(f"cost {c}: 1995-2025 {pct(cost_rows[-1][0], 2)} t {cost_rows[-1][1]:.1f}")
    early_net = (ind - turnover * 0.0025)["1963-07":"1995-07"]
    print(f"turnover per month {avg_turnover:.3f}, per year {avg_turnover * 12:.2f}; 0.25% cost 1963-1995 {pct(early_net.mean() * 12, 2)}")
    breakeven = ind[late].mean() / turnover[late].mean()
    print(f"breakeven cost 1995-2025 {pct(breakeven, 2)} per trade")
    ew, _ = strategy(equal, 6, 6)
    ew_stats = {k: (ew[a:b].mean() * 12, t_value(ew[a:b])) for k, (a, b) in PERIODS.items()}
    for k, (m, t) in ew_stats.items():
        print(f"equal {k}: {pct(m, 2)} t {t:.1f}")
    charts["inm-costs"] = {
        "type": "tabs",
        "title": "Industry momentum after costs and with equal weights",
        "subtitle": "Average return per year, the seven best US industries of the past six months minus the seven worst",
        "tabs": [
            {
                "label": "Cost per trade, 1995 to 2025",
                "type": "bar",
                "cards": False,
                "x": ["No costs", "0.1%", "0.25%", "0.5%"],
                "series": [{"name": "Industry momentum", "data": [r(m) for m, _ in cost_rows]}],
                "format": "percent",
            },
            {
                "label": "Equal weights",
                "type": "bar",
                "cards": False,
                "x": keys,
                "series": [
                    {"name": "Value weights", "data": [r(stats[k][0]) for k in keys]},
                    {"name": "Equal weights", "data": [r(ew_stats[k][0]) for k in keys]},
                ],
                "format": "percent",
            },
        ],
        "note": [
            f"Costs are charged on the change in the strategy's weights each month, ignoring the drift of weights between rebalancing: on average it buys and sells {avg_turnover * 100:.0f}% of the money behind each side (one dollar long and one dollar short) every month. A cost of 0.25% per trade is the cost of buying or selling one dollar's worth.",
            "t-values after costs, 1995 to 2025: " + ", ".join(f"{lab} {t:.1f}" for lab, (_, t) in zip(["no costs", "0.1%", "0.25%", "0.5%"], cost_rows)) + f". The strategy breaks even at {pct(breakeven, 1)} per trade.",
            "With equal weights every share in an industry counts the same, so small companies weigh as much as the largest. t-values: " + ", ".join(f"{k} {ew_stats[k][1]:.1f}" for k in keys) + ".",
        ],
        "source": SOURCE_IND,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

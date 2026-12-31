"""The charts of /articles/tail-risk-hedging.

Writes assets/data/article-charts/tail-risk-hedging.json and nothing else. Prices come through the Finance Toolkit
(`Toolkit.get_historical_data`, Yahoo Finance enforced, one ticker per fetch): the S&P 500 (^GSPC), the S&P 500 total
return index (^SP500TR), the VIX (^VIX) and the 13-week Treasury bill rate (^IRX). The puts are priced with the
Toolkit's Black-Scholes formula (`black_scholes_model.get_black_scholes`). Cboe's VIX Tail Hedge Index (VXTH) is not in
the Toolkit yet (requested in .claude/automation/toolkit-gaps.md as `get_cboe_strategy_index`); this script reads
Cboe's own history file for it, only for the check against traded prices.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/tail-risk-hedging.py

The strategy: on the last trading day on or before the third Friday of each month from January 1990, the portfolio
spends 1/12 of 1% of its value on S&P 500 puts that expire three monthly expiries later, with a strike 25% below the
index, and holds the rest in the S&P 500 with dividends. A month later it sells the puts at their new value and buys
new ones. Puts are priced with Black-Scholes at the VIX plus a skew: 0.5 volatility points for every 1% the strike lies
below the index (12.5 points for a put 25% below), the 13-week bill rate and the dividend yield of the past year.
"""

import io
import json
import logging
import os
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "tail-risk-hedging"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
END = "data to 31 December 2025"
SOURCE = "S&P Dow Jones Indices, S&P 500 and S&P 500 Total Return; Cboe, VIX; 13-week Treasury bill rate; all via Yahoo Finance; " + END
VXTH_URL = "https://cdn.cboe.com/api/global/us_indices/daily_prices/VXTH_History.csv"
BUDGET = 0.01
BELOW = 0.25
SKEW = 0.5


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def fetch(ticker):
    from financetoolkit import Toolkit

    toolkit = Toolkit([ticker], api_key=KEY, start_date="1989-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data()
    prices.columns = [c[0] if isinstance(c, tuple) else c for c in prices.columns]
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices["Close"].loc[:"2025-12-31"]


def expiries(index, kind="expiry"):
    """Trading days on which puts are bought and sold, January 1990 to December 2025, and the three expiries after."""
    if kind == "expiry":
        days = []
        for month in pd.period_range("1990-01", "2026-03", freq="M"):
            day = pd.Timestamp(month.year, month.month, 1)
            days.append(day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14))
    else:
        days = list(pd.date_range("1990-01-31", "2026-03-31", freq="ME"))
    inside = [d for d in days if d <= pd.Timestamp("2025-12-31")]
    rolls = pd.DatetimeIndex(sorted({index[index <= d][-1] for d in inside}))
    return rolls, list(rolls) + [d for d in days if d > pd.Timestamp("2025-12-31")]


def put_value(spot, strike, years, vix, skew, bill, dividend_yield):
    from financetoolkit.options.pricing import black_scholes_model

    volatility = vix + skew * np.maximum(1 - strike / spot, 0)
    return np.asarray(
        black_scholes_model.get_black_scholes(
            stock_price=spot,
            strike_price=strike,
            risk_free_rate=np.log(1 + bill),
            volatility=volatility,
            time_to_expiration=np.maximum(years, 1e-6),
            dividend_yield=dividend_yield,
            put_option=True,
        ),
        dtype=float,
    )


def backtest(data, budget=BUDGET, below=BELOW, skew=SKEW, kind="expiry"):
    rolls, every = expiries(data.index, kind)
    p = data.loc[rolls]
    buy, sell = p.iloc[:-1], p.iloc[1:]
    expiry = pd.DatetimeIndex([every[i + 3] for i in range(len(buy))])
    strike = (1 - below) * buy["index"].values
    cost = put_value(buy["index"].values, strike, (expiry - buy.index).days.values / 365, buy["vix"].values, skew, buy["bill"].values, buy["dividend_yield"].values)
    value = put_value(sell["index"].values, strike, (expiry - sell.index).days.values / 365, sell["vix"].values, skew, sell["bill"].values, sell["dividend_yield"].values)
    shares = sell["total_return"].values / buy["total_return"].values
    spend = budget / 12
    return pd.DataFrame(
        {
            "shares": shares - 1,
            "hedged": (1 - spend) * shares + spend * value / cost - 1,
            "multiple": value / cost,
            "cost": cost / buy["index"].values,
            "bills": (1 + buy["bill"].values) ** ((sell.index - buy.index).days.values / 365) - 1,
        },
        index=sell.index,
    )


def compound(returns, per_year=12):
    return (1 + returns).prod() ** (per_year / len(returns)) - 1


def worst_fall(returns):
    wealth = pd.concat([pd.Series([1.0]), (1 + returns).cumprod()])
    return (wealth / wealth.cummax() - 1).min()


def growth(frame, first):
    out = (1 + frame).cumprod()
    return pd.concat([pd.DataFrame({c: [1.0] for c in frame.columns}, index=[first]), out])


def main():
    data = pd.DataFrame({"index": fetch("^GSPC"), "total_return": fetch("^SP500TR")}).dropna()
    data["vix"] = (fetch("^VIX") / 100).reindex(data.index).ffill()
    data["bill"] = (fetch("^IRX") / 100).reindex(data.index).ffill()
    data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
    data = data.loc["1990-01-02":]

    base = backtest(data)
    first = expiries(data.index)[0][0]
    stats, charts = {}, {}

    # 1. growth of $1
    g = growth(base[["shares", "hedged"]], first)
    stats["growth"] = g.iloc[-1].round(2).to_dict()
    stats["yearly"] = {c: r(compound(base[c])) for c in ["shares", "hedged"]}
    stats["volatility"] = {c: r(base[c].std() * np.sqrt(12)) for c in ["shares", "hedged"]}
    stats["worst_fall"] = {c: r(worst_fall(base[c])) for c in ["shares", "hedged"]}
    stats["months"] = len(base)
    stats["median_cost"] = r(base["cost"].median(), 6)
    stats["share_of_months_gained"] = r((base["multiple"] > 1).mean())
    stats["share_of_months_lost_90"] = r((base["multiple"] < 0.1).mean())
    stats["top_multiples"] = {str(k.date()): v for k, v in base["multiple"].sort_values().tail(5).round(1).items()}
    charts["tlh-growth"] = {
        "type": "line",
        "title": "Growth of $1 in the S&P 500, with and without a tail hedge",
        "subtitle": "Value of $1 invested January 1990, at each monthly expiry, log scale, dividends reinvested",
        "source": SOURCE,
        "format": "number",
        "log": True,
        "min": 0.5,
        "x": [d.strftime("%Y-%m") for d in g.index],
        "series": [
            {"name": "S&P 500", "data": [r(v, 3) for v in g["shares"]]},
            {"name": "With tail hedge", "data": [r(v, 3) for v in g["hedged"]]},
        ],
        "markers": [{"x": "2020-03", "label": "March 2020"}],
        "note": [
            "Each month the portfolio spends a twelfth of 1% of its value on S&P 500 puts with a strike 25% below the index that expire three months later, and holds the rest in the S&P 500 with dividends. A month later it sells the puts and buys new ones, so the hedge costs about 1% of the portfolio a year when the puts expire worthless.",
            f"The puts are priced with the Black-Scholes formula at the VIX plus 0.5 volatility points for every 1% the strike lies below the index, 12.5 points for a new put. $1 grew to ${stats['growth']['hedged']:.0f} with the hedge and ${stats['growth']['shares']:.0f} without it, {stats['yearly']['hedged']:.1%} against {stats['yearly']['shares']:.1%} a year.",
        ],
    }

    # 2. the yearly gap
    yearly = (1 + base[["shares", "hedged"]]).groupby(base.index.year).prod() - 1
    gap = yearly["hedged"] - yearly["shares"]
    stats["gap_by_year"] = gap.round(4).to_dict()
    stats["gap_median"] = r(gap.median())
    stats["years_ahead"] = int((gap > 0).sum())
    ex2020 = base[base.index.year != 2020]
    stats["without_2020"] = {c: r(compound(ex2020[c])) for c in ["shares", "hedged"]}
    best = (base["hedged"] - base["shares"]).idxmax()
    stats["best_month"] = str(best.date())
    ex_best = base.drop(best)
    stats["without_best_month"] = {c: r(compound(ex_best[c])) for c in ["shares", "hedged"]}
    charts["tlh-years"] = {
        "type": "bar",
        "title": "Return with the tail hedge minus the return of the S&P 500, per year",
        "subtitle": "Percentage points, calendar years by monthly expiry, 1990 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": [str(y) for y in gap.index],
        "series": [{"name": "Difference", "data": [r(v) for v in gap]}],
        "note": [
            f"The hedge was ahead in {stats['years_ahead']} of the 36 years. In a typical year it trailed by {abs(stats['gap_median']) * 100:.1f} points, and in 2020 it was {gap.loc[2020] * 100:.1f} points ahead, almost all from the puts bought on 21 February 2020 and sold on 20 March 2020.",
            f"Without 2020 the hedge returned {stats['without_2020']['hedged']:.1%} a year and the S&P 500 {stats['without_2020']['shares']:.1%}.",
        ],
    }

    # 3. the falls
    tabs = []
    stats["falls"] = {}
    for label, start, end, mark in [
        ("2007 to 2009", "2007-10", "2009-06", [{"x": "2008-10", "label": "Lehman"}]),
        ("2020", "2020-01", "2020-12", [{"x": "2020-03", "label": "Pandemic"}]),
        ("2000 to 2002", "2000-03", "2002-12", []),
        ("2022", "2022-01", "2022-12", []),
    ]:
        part = base.loc[start:end, ["shares", "hedged"]]
        w = (1 + part).cumprod()
        w = pd.concat([pd.DataFrame({"shares": [1.0], "hedged": [1.0]}, index=[base.index[base.index < part.index[0]][-1]]), w])
        dd = w / w.cummax() - 1
        stats["falls"][label] = dd.min().round(3).to_dict()
        tabs.append(
            {
                "label": label,
                "type": "line",
                "title": "Fall from the previous high, with and without a tail hedge",
                "subtitle": f"Drawdown at each monthly expiry, dividends reinvested, {label}",
                "source": SOURCE,
                "format": "percent",
                "directLabels": False,
                "x": [d.strftime("%Y-%m") for d in dd.index],
                "series": [
                    {"name": "S&P 500", "data": [r(v) for v in dd["shares"]]},
                    {"name": "With tail hedge", "data": [r(v) for v in dd["hedged"]]},
                ],
                "markers": mark,
            }
        )
    f = stats["falls"]
    charts["tlh-falls"] = {
        "type": "tabs",
        "title": "Fall from the previous high, with and without a tail hedge",
        "tabs": tabs,
        "note": [
            "Measured at each monthly expiry, so a fall and recovery within one month doesn't show. "
            f"Largest falls without and with the hedge: 2007 to 2009 {abs(f['2007 to 2009']['shares']):.0%} and {abs(f['2007 to 2009']['hedged']):.0%}; 2020 {abs(f['2020']['shares']):.0%} and {abs(f['2020']['hedged']):.0%}; 2000 to 2002 {abs(f['2000 to 2002']['shares']):.0%} and {abs(f['2000 to 2002']['hedged']):.0%}; 2022 {abs(f['2022']['shares']):.0%} and {abs(f['2022']['hedged']):.0%}.",
        ],
    }

    # 4. the price of the puts decides
    skews = [0.3, 0.4, 0.5, 0.6, 0.7, 0.8]
    diff = {}
    for s in skews:
        b = backtest(data, skew=s)
        diff[s] = compound(b["hedged"]) - compound(b["shares"])
    flat = backtest(data, skew=0.0)
    stats["skew_gap"] = {str(k): r(v) for k, v in diff.items()}
    stats["flat_vix_yearly"] = r(compound(flat["hedged"]))
    stats["flat_vix_median_cost"] = r(flat["cost"].median(), 6)
    charts["tlh-skew"] = {
        "type": "bar",
        "title": "Yearly return with the tail hedge minus the S&P 500, by the price of the puts",
        "subtitle": "Percentage points a year, 1990 to 2025; volatility points added to the VIX for a put 25% below the index",
        "source": SOURCE,
        "format": "percent",
        "xname": "Volatility points above the VIX",
        "x": [f"+{s * 25:g}" for s in skews],
        "series": [{"name": "Difference a year", "data": [r(diff[s]) for s in skews]}],
        "note": [
            "Every bar runs the same hedge with another price for the puts: the VIX plus the points shown for a new put 25% below the index, and proportionally fewer points for a put closer to the index when it is sold. The article's main case is +12.5.",
            f"Priced at the VIX itself, with no extra points, a new put would have cost a median {stats['flat_vix_median_cost'] * 100:.3f}% of the index, and the backtest would have returned an impossible {stats['flat_vix_yearly']:.0%} a year. Puts this far below the index trade at a much higher implied volatility than the VIX.",
        ],
    }

    # 5. traded check: Cboe VIX Tail Hedge Index
    with urllib.request.urlopen(urllib.request.Request(VXTH_URL, headers={"User-Agent": "Mozilla/5.0"})) as response:
        vxth = pd.read_csv(io.BytesIO(response.read()), parse_dates=["DATE"]).set_index("DATE")["VXTH"]
    monthly = pd.DataFrame({"vxth": vxth, "sp": data["total_return"]}).dropna().loc[:"2025-12-31"].resample("ME").last()
    vret = monthly.pct_change().dropna()
    vg = monthly / monthly.iloc[0]
    stats["vxth_start"] = str(monthly.index[0].date())
    stats["vxth_yearly"] = {c: r(compound(vret[c])) for c in vret}
    stats["vxth_growth"] = vg.iloc[-1].round(2).to_dict()
    stats["vxth_worst_fall"] = {c: r(worst_fall(vret[c])) for c in vret}
    v20 = vret[vret.index.year != 2020]
    stats["vxth_without_2020"] = {c: r(compound(v20[c])) for c in vret}
    vy = (1 + vret).groupby(vret.index.year).prod() - 1
    stats["vxth_2020"] = vy.loc[2020].round(3).to_dict()
    stats["vxth_2008"] = vy.loc[2008].round(3).to_dict()
    stats["vxth_years_ahead"] = int((vy["vxth"] > vy["sp"]).iloc[1:].sum())
    charts["tlh-traded"] = {
        "type": "line",
        "title": "Growth of $1 in the S&P 500 and in Cboe's VIX Tail Hedge Index",
        "subtitle": "Value of $1 invested at the end of March 2006, month-ends, dividends reinvested",
        "source": "Cboe, VIX Tail Hedge Index (VXTH); S&P Dow Jones Indices, S&P 500 Total Return via Yahoo Finance; " + END,
        "format": "number",
        "x": [d.strftime("%Y-%m") for d in vg.index],
        "series": [
            {"name": "S&P 500", "data": [r(v, 3) for v in vg["sp"]]},
            {"name": "VIX Tail Hedge Index", "data": [r(v, 3) for v in vg["vxth"]]},
        ],
        "markers": [{"x": "2008-10", "label": "Lehman"}, {"x": "2020-03", "label": "Pandemic"}],
        "note": [
            "Cboe's VIX Tail Hedge Index holds the S&P 500 with dividends and buys one-month call options on the VIX with a delta of about 0.30 each month at traded prices, with a weight in the portfolio that Cboe varies at each roll with the expected level of the VIX.",
            f"From the end of March 2006 to December 2025 it returned {stats['vxth_yearly']['vxth']:.1%} a year and the S&P 500 {stats['vxth_yearly']['sp']:.1%}; its largest fall at month-ends was {abs(stats['vxth_worst_fall']['vxth']):.0%} against {abs(stats['vxth_worst_fall']['sp']):.0%}. Without 2020 it returned {stats['vxth_without_2020']['vxth']:.1%} a year and the S&P 500 {stats['vxth_without_2020']['sp']:.1%}.",
        ],
    }

    # checks for the text
    me = backtest(data, kind="monthend")
    stats["month_end"] = {c: r(compound(me[c])) for c in ["shares", "hedged"]}
    stats["budgets"] = {}
    for b in [0.005, 0.02, 0.0333]:
        bt = backtest(data, budget=b)
        stats["budgets"][str(b)] = {"yearly": r(compound(bt["hedged"])), "worst_fall": r(worst_fall(bt["hedged"])), "volatility": r(bt["hedged"].std() * np.sqrt(12))}
    big = backtest(data, budget=0.0333)
    weight = big["hedged"].std() / base["shares"].std()
    mix = weight * base["shares"] + (1 - weight) * base["bills"]
    keep = mix.index.year != 2020
    stats["same_risk_mix"] = {"weight": r(weight), "yearly": r(compound(mix)), "hedge_3_33": r(compound(big["hedged"])), "worst_fall": r(worst_fall(mix)), "mix_without_2020": r(compound(mix[keep])), "hedge_without_2020": r(compound(big["hedged"][keep]))}
    halves = {}
    for a, z in [("1990", "2007"), ("2008", "2025")]:
        part = base.loc[a:z]
        halves[f"{a}-{z}"] = {c: r(compound(part[c])) for c in ["shares", "hedged"]}
    stats["halves"] = halves
    feb = base.loc["2020-03"]
    stats["march_2020_multiple"] = r(feb["multiple"].iloc[0], 1)
    stats["oct_2008_multiple"] = r(base.loc["2008-10", "multiple"].iloc[0], 1)
    # the February 2020 put held to its expiry in May
    p = data.loc[expiries(data.index)[0]]
    k = 0.75 * p.loc["2020-02-21", "index"]
    stats["feb_2020_put"] = {"strike": r(k, 0), "index_at_expiry_2020_05_15": r(p.loc["2020-05-15", "index"], 0), "index_2020_03_20": r(p.loc["2020-03-20", "index"], 0)}

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")) + "\n")
    print(json.dumps(stats, indent=1, default=str))


if __name__ == "__main__":
    main()

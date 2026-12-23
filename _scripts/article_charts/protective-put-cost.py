"""The charts of /articles/protective-put-cost.

Writes assets/data/article-charts/protective-put-cost.json and nothing else. Prices come through the Finance Toolkit
(`Toolkit.get_historical_data`, Yahoo Finance enforced, one ticker per fetch): the S&P 500 (^GSPC), the S&P 500 total
return index (^SP500TR), the VIX (^VIX) and the 13-week Treasury bill rate (^IRX). The puts are priced with the
Toolkit's Black-Scholes formula (`black_scholes_model.get_black_scholes`). Cboe's S&P 500 5% Put Protection Index
(PPUT) is not in the Toolkit yet (requested in .claude/automation/toolkit-gaps.md); this script reads Cboe's own
history file for it, only for the check against traded prices.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/protective-put-cost.py

The strategy: on the last trading day on or before the third Friday of each month from January 1990, hold the S&P 500
with dividends and buy a put on it that expires on the next such day, with a strike 5% below the index. The put is
priced with Black-Scholes at the VIX, the 13-week Treasury bill rate and the dividend yield of the past year, and is
paid for out of the portfolio. At expiry the put pays what the index ended below its strike, and the next put is bought.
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

SLUG = "protective-put-cost"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
END = "data to 31 December 2025"
SOURCE = "S&P Dow Jones Indices, S&P 500 and S&P 500 Total Return; Cboe, VIX; 13-week Treasury bill rate; all via Yahoo Finance; " + END
PPUT_URL = "https://cdn.cboe.com/api/global/us_indices/daily_prices/PPUT_History.csv"


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def fetch(ticker):
    from financetoolkit import Toolkit

    toolkit = Toolkit([ticker], api_key=KEY, start_date="1989-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data()
    prices.columns = [c[0] if isinstance(c, tuple) else c for c in prices.columns]
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices["Close"].loc[:"2025-12-31"]


def roll_dates(index):
    """The last trading day on or before the third Friday of each month, January 1990 to December 2025."""
    dates = []
    for month in pd.period_range("1990-01", "2025-12", freq="M"):
        day = pd.Timestamp(month.year, month.month, 1)
        day += pd.Timedelta(days=(4 - day.weekday()) % 7 + 14)
        dates.append(index[index <= day][-1])
    return pd.DatetimeIndex(dates)


def backtest(data, moneyness=0.95, add_volatility=0.0):
    from financetoolkit.options.pricing import black_scholes_model

    rolls = data.loc[roll_dates(data.index)]
    years = pd.Series(rolls.index, index=rolls.index).diff().shift(-1).dt.days / 365
    strike = moneyness * rolls["index"]
    put = black_scholes_model.get_black_scholes(
        stock_price=rolls["index"],
        strike_price=strike,
        risk_free_rate=np.log(1 + rolls["bill"]),
        volatility=rolls["vix"] + add_volatility,
        time_to_expiration=years.fillna(30 / 365),
        dividend_yield=rolls["dividend_yield"],
        put_option=True,
    )
    payout = np.maximum(strike - rolls["index"].shift(-1), 0)
    shares = rolls["total_return"].shift(-1) / rolls["total_return"]
    out = pd.DataFrame(
        {
            "cost": put / rolls["index"],
            "payout": payout / rolls["index"],
            "shares": shares - 1,
            "with_puts": (shares * rolls["index"] + payout) / (rolls["index"] + put) - 1,
            "bills": (1 + rolls["bill"]) ** years - 1,
            "vix": rolls["vix"],
        }
    ).iloc[:-1]
    out.index = rolls.index[1:]
    return out


def compound(returns):
    years = len(returns) / 12
    return (1 + returns).prod() ** (1 / years) - 1


def drawdown(returns):
    wealth = (1 + returns).cumprod()
    return wealth / wealth.cummax() - 1


def main():
    data = pd.DataFrame({"index": fetch("^GSPC"), "total_return": fetch("^SP500TR")}).dropna()
    data["vix"] = (fetch("^VIX") / 100).reindex(data.index).ffill()
    data["bill"] = (fetch("^IRX") / 100).reindex(data.index).ffill()
    # dividend yield of the past year: the total return index against the price index
    data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
    data = data.loc["1990-01-02":]

    base = backtest(data)
    first = data.loc[roll_dates(data.index)].index[0]
    x = [first.strftime("%Y-%m")] + [d.strftime("%Y-%m") for d in base.index]
    stats = {}
    charts = {}

    # 1. growth of $1
    growth = pd.concat([pd.DataFrame({"shares": [1.0], "with_puts": [1.0]}, index=[first]), (1 + base[["shares", "with_puts"]]).cumprod()])
    stats["growth"] = growth.iloc[-1].round(2).to_dict()
    stats["yearly"] = {c: r(compound(base[c])) for c in ["shares", "with_puts", "bills"]}
    stats["volatility"] = {c: r(base[c].std() * np.sqrt(12)) for c in ["shares", "with_puts"]}
    charts["ppt-growth"] = {
        "type": "line",
        "title": "Growth of $1 in the S&P 500, with and without a monthly put",
        "subtitle": "Value of $1 invested January 1990, at each monthly expiry, log scale, dividends reinvested",
        "source": SOURCE,
        "format": "number",
        "log": True,
        "min": 0.5,
        "x": x,
        "series": [
            {"name": "S&P 500", "data": [r(v, 3) for v in growth["shares"]]},
            {"name": "S&P 500 with puts", "data": [r(v, 3) for v in growth["with_puts"]]},
        ],
        "note": [
            "Each month, on the last trading day on or before the third Friday, the portfolio holds the S&P 500 with dividends and buys a one-month put with a strike 5% below the index, paid for out of the portfolio. At expiry the put pays what the index ended below its strike.",
            "The put is priced with the Black-Scholes formula at the VIX, the 13-week Treasury bill rate and the dividend yield of the past year. Traded puts this far below the index usually cost more than the VIX implies, so this is the cheaper case; no bid-ask spread or commissions.",
            f"From January 1990 to December 2025 the S&P 500 returned {stats['yearly']['shares']:.1%} a year and the portfolio with puts {stats['yearly']['with_puts']:.1%}. The last put expires on 19 December 2025.",
        ],
    }

    # 2. premiums and payouts per year
    yearly = base.groupby(base.index.year).agg(cost=("cost", "sum"), payout=("payout", "sum"))
    stats["cost_per_year"] = r(base["cost"].mean() * 12)
    stats["payout_per_year"] = r(base["payout"].mean() * 12)
    stats["payback"] = r(base["payout"].sum() / base["cost"].sum(), 3)
    stats["payout_months"] = int((base["payout"] > 0).sum())
    stats["months"] = len(base)
    stats["years_paid_more"] = [int(y) for y in yearly.index[yearly["payout"] > yearly["cost"]]]
    charts["ppt-cost"] = {
        "type": "bar",
        "title": "What the puts cost and what they paid out, per year",
        "subtitle": "Sum of the monthly premiums and payouts in each year, % of the value of the index, 1990 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": [str(y) for y in yearly.index],
        "series": [
            {"name": "Premiums paid", "data": [r(v) for v in yearly["cost"]]},
            {"name": "Payouts", "data": [r(v) for v in yearly["payout"]]},
        ],
        "note": [
            f"A one-month put with a strike 5% below the S&P 500, bought each month at the price Black-Scholes gives at the VIX. Over the {stats['months']} months the premiums came to {stats['cost_per_year']:.1%} of the index a year and the payouts to {stats['payout_per_year']:.1%}, so about {stats['payback']:.0%} of what was paid came back.",
            f"A put paid out in {stats['payout_months']} of the {stats['months']} months. The payouts were larger than the premiums in {len(stats['years_paid_more'])} years: {', '.join(str(y) for y in stats['years_paid_more'])}. The 2020 payout is almost all from the month to 20 March 2020.",
        ],
    }

    # 3. the price of a put at each purchase
    calm = base.loc[base["vix"] < 0.15, "cost"].median()
    stats["cost_median"] = r(base["cost"].median())
    stats["cost_calm"] = r(calm)
    stats["cost_max"] = (base["cost"].idxmax().strftime("%Y-%m-%d"), r(base["cost"].max()))
    bought = base.copy()
    bought.index = [first] + list(base.index[:-1])
    stats["cost_bought_max"] = (bought["cost"].idxmax().strftime("%Y-%m-%d"), r(bought["cost"].max()))
    stats["cost_2008_before"] = r(bought.loc["2008-09-19", "cost"])
    stats["cost_2008_after"] = r(bought.loc["2008-11-21", "cost"])
    stats["cost_2020_before"] = r(bought.loc["2020-02-21", "cost"])
    stats["cost_2020_after"] = r(bought.loc["2020-03-20", "cost"])
    charts["ppt-price"] = {
        "type": "line",
        "title": "Price of a one-month put 5% below the S&P 500",
        "subtitle": "Black-Scholes value at the VIX on each purchase date, % of the index, 1990 to 2025",
        "source": SOURCE,
        "format": "percent",
        "area": True,
        "x": [d.strftime("%Y-%m") for d in bought.index],
        "series": [{"name": "Price of the put", "data": [r(v) for v in bought["cost"]]}],
        "markers": [{"x": "2008-10", "label": "Autumn 2008"}, {"x": "2020-03", "label": "March 2020"}],
        "note": [
            f"The median put cost {stats['cost_median']:.2%} of the index, and {stats['cost_calm']:.2%} in months when the VIX was below 15. The highest price was {stats['cost_bought_max'][1]:.1%}, on {pd.Timestamp(stats['cost_bought_max'][0]).strftime('%-d %B %Y')}.",
            "The VIX measures what S&P 500 options expect of volatility over the next 30 days. A put whose strike is 5% below the index usually trades at a higher implied volatility than the VIX, so traded prices were somewhat higher.",
        ],
    }

    # 4. drawdowns
    dd = pd.DataFrame({c: drawdown(base[c]) for c in ["shares", "with_puts"]})
    dd = pd.concat([pd.DataFrame({"shares": [0.0], "with_puts": [0.0]}, index=[first]), dd])
    episodes = {"2000 to 2002": ("2000-03", "2002-10"), "2007 to 2009": ("2007-10", "2009-03"), "autumn 2008": ("2008-09", "2008-12"), "early 2020": ("2020-02", "2020-04"), "2022": ("2022-01", "2022-10")}
    stats["episodes"] = {}
    for name, (a, b) in episodes.items():
        part = base.loc[a:b, ["shares", "with_puts"]]
        wealth = pd.concat([pd.DataFrame({"shares": [1.0], "with_puts": [1.0]}), (1 + part).cumprod()])
        stats["episodes"][name] = (wealth / wealth.cummax() - 1).min().round(3).to_dict()
    stats["max_drawdown"] = dd.min().round(3).to_dict()
    charts["ppt-drawdown"] = {
        "type": "line",
        "title": "Fall from the previous high, with and without a monthly put",
        "directLabels": False,
        "subtitle": "Drawdown of the value of $1 at each monthly expiry, dividends reinvested, 1990 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": x,
        "series": [
            {"name": "S&P 500", "data": [r(v, 3) for v in dd["shares"]]},
            {"name": "S&P 500 with puts", "data": [r(v, 3) for v in dd["with_puts"]]},
        ],
        "markers": [{"x": "2002-09", "label": "Dot-com bust"}, {"x": "2008-09", "label": "Lehman"}, {"x": "2020-03", "label": "Pandemic"}, {"x": "2022-09", "label": "2022"}],
        "note": [
            "Measured at each monthly expiry, so a fall and recovery within one month doesn't show. The largest falls: " + "; ".join(f"{k} {-v['shares']:.0%} without and {-v['with_puts']:.0%} with puts" for k, v in stats["episodes"].items()) + ".",
        ],
    }

    # 5. checks: a same-risk mix of shares and bills, Cboe's index of traded puts, other volatility
    weight = base["with_puts"].std() / base["shares"].std()
    base["mix"] = weight * base["shares"] + (1 - weight) * base["bills"]
    stats["mix_weight"] = r(weight, 3)
    stats["mix"] = {"yearly": r(compound(base["mix"])), "volatility": r(base["mix"].std() * np.sqrt(12)), "max_drawdown": r(drawdown(base["mix"]).min(), 3)}
    stats["with_puts_max_drawdown"] = r(drawdown(base["with_puts"]).min(), 3)
    stats["mix_episodes"] = {}
    for name, (a, b) in episodes.items():
        part = base.loc[a:b, "mix"]
        wealth = pd.concat([pd.Series([1.0]), (1 + part).cumprod()])
        stats["mix_episodes"][name] = r((wealth / wealth.cummax() - 1).min(), 3)

    request = urllib.request.Request(PPUT_URL, headers={"User-Agent": "Mozilla/5.0"})
    pput = pd.read_csv(io.BytesIO(urllib.request.urlopen(request).read()), parse_dates=["DATE"], date_format="%m/%d/%Y").set_index("DATE")["PPUT"]
    pput = pput.reindex(data.index).ffill()
    dates = pd.DatetimeIndex([first]).append(base.index)
    pput_returns = pput.loc[dates].pct_change().dropna()
    stats["pput"] = {"yearly": r(compound(pput_returns)), "volatility": r(pput_returns.std() * np.sqrt(12)), "max_drawdown": r(drawdown(pput_returns).min(), 3), "correlation": r(pput_returns.corr(base["with_puts"]), 3)}

    stats["volatility_check"] = {}
    for add in [-0.02, 0.02]:
        stats["volatility_check"][add] = r(compound(backtest(data, add_volatility=add)["with_puts"]))
    stats["halves"] = {}
    for a, b in [("1990", "2007"), ("2008", "2025")]:
        part = base.loc[a:b]
        stats["halves"][f"{a}-{b}"] = {"shares": r(compound(part["shares"])), "with_puts": r(compound(part["with_puts"])), "pput": r(compound(pput_returns.loc[a:b]))}

    # month-end purchases instead of expiry dates
    month_end = data.groupby(data.index.to_period("M")).tail(1)
    me = month_end.copy()
    years = pd.Series(me.index, index=me.index).diff().shift(-1).dt.days / 365
    from financetoolkit.options.pricing import black_scholes_model

    put = black_scholes_model.get_black_scholes(me["index"], 0.95 * me["index"], np.log(1 + me["bill"]), me["vix"], years.fillna(30 / 365), me["dividend_yield"], put_option=True)
    payout = np.maximum(0.95 * me["index"] - me["index"].shift(-1), 0)
    shares = me["total_return"].shift(-1) / me["total_return"]
    me_returns = ((shares * me["index"] + payout) / (me["index"] + put) - 1).iloc[:-1]
    stats["month_end"] = {"with_puts": r(compound(me_returns)), "shares": r(compound((shares - 1).iloc[:-1]))}

    checks = pd.DataFrame({"with_puts": base["with_puts"], "pput": pput_returns, "mix": base["mix"]})
    checks = pd.concat([pd.DataFrame({c: [1.0] for c in checks.columns}, index=[first]), (1 + checks).cumprod()])
    charts["ppt-check"] = {
        "type": "line",
        "title": "Growth of $1 with puts, with traded puts and in shares and bills",
        "directLabels": False,
        "subtitle": f"Value of $1 invested January 1990, at each monthly expiry, log scale; mix of {weight:.0%} S&P 500 and {1 - weight:.0%} Treasury bills",
        "source": "Cboe, S&P 500 5% Put Protection Index (PPUT); " + SOURCE,
        "format": "number",
        "log": True,
        "min": 0.5,
        "x": x,
        "series": [
            {"name": "Puts at the VIX", "data": [r(v, 3) for v in checks["with_puts"]]},
            {"name": "Traded puts (Cboe)", "data": [r(v, 3) for v in checks["pput"]]},
            {"name": "Shares and bills", "data": [r(v, 3) for v in checks["mix"]]},
        ],
        "note": [
            f"The mix holds {weight:.0%} in the S&P 500 with dividends and the rest in 13-week Treasury bills, rebalanced each month, so that its monthly returns swing as widely as those of the portfolio with puts. It returned {stats['mix']['yearly']:.1%} a year, with a largest fall of {-stats['mix']['max_drawdown']:.0%}.",
            f"Cboe's S&P 500 5% Put Protection Index holds the S&P 500 with dividends and buys the monthly S&P 500 put 5% below the index at expiry, at the average traded price of late morning. Its monthly returns move almost one for one with the backtest (a correlation of 0.99). It returned {stats['pput']['yearly']:.1%} a year over the same dates, against {stats['yearly']['with_puts']:.1%} for the puts priced at the VIX. Priced at the VIX plus 2 points the backtest returns {stats['volatility_check'][0.02]:.1%} a year, at the VIX minus 2 points {stats['volatility_check'][-0.02]:.1%}.",
            f"The same puts bought on the last trading day of each month instead of at the monthly expiry return {stats['month_end']['with_puts']:.1%} a year, because several crashes, among them those of October 2008 and March 2020, were then split over two puts that each covered only part of the fall.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")) + "\n")
    print(json.dumps(stats, indent=1, default=str))


if __name__ == "__main__":
    main()

"""The charts of /articles/covered-call-returns.

Writes assets/data/article-charts/covered-call-returns.json and nothing else. Prices come through the Finance Toolkit
(`Toolkit.get_historical_data`, Yahoo Finance enforced, one ticker per fetch): the S&P 500 (^GSPC), the S&P 500 total
return index (^SP500TR), the VIX (^VIX) and the 13-week Treasury bill rate (^IRX). The model calls are priced with the
Toolkit's Black-Scholes formula (`black_scholes_model.get_black_scholes`). Cboe's buy-write indices, the S&P 500 2% OTM
BuyWrite Index (BXY) and the S&P 500 BuyWrite Index (BXM), are not in the Toolkit yet (requested in
.claude/automation/toolkit-gaps.md); this script reads Cboe's own history files for them.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/covered-call-returns.py

Everything is measured on the monthly roll dates of the Cboe indices: the last trading day on or before the third Friday
of each month, January 1990 to December 2025 (431 months).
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

SLUG = "covered-call-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
END = "data to 31 December 2025"
SP_SOURCE = "S&P Dow Jones Indices, S&P 500 and S&P 500 Total Return, via Yahoo Finance"
CBOE_SOURCE = "Cboe, S&P 500 2% OTM BuyWrite Index (BXY); " + SP_SOURCE + "; " + END
CBOE_URL = "https://cdn.cboe.com/api/global/us_indices/daily_prices/{}_History.csv"


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def fetch(ticker):
    from financetoolkit import Toolkit

    toolkit = Toolkit([ticker], api_key=KEY, start_date="1989-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data()
    prices.columns = [c[0] if isinstance(c, tuple) else c for c in prices.columns]
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices["Close"].loc[:"2025-12-31"]


def cboe(name):
    request = urllib.request.Request(CBOE_URL.format(name), headers={"User-Agent": "Mozilla/5.0"})
    data = pd.read_csv(io.BytesIO(urllib.request.urlopen(request).read()))
    data.index = pd.to_datetime(data["DATE"], format="%m/%d/%Y")
    return data[name].loc[:"2025-12-31"]


def roll_dates(index):
    """The last trading day on or before the third Friday of each month, January 1990 to December 2025."""
    dates = []
    for month in pd.period_range("1990-01", "2025-12", freq="M"):
        day = pd.Timestamp(month.year, month.month, 1)
        day += pd.Timedelta(days=(4 - day.weekday()) % 7 + 14)
        dates.append(index[index <= day][-1])
    return pd.DatetimeIndex(dates)


def compound(returns):
    returns = returns.dropna()
    return (1 + returns).prod() ** (12 / len(returns)) - 1


def drawdown(returns):
    wealth = pd.concat([pd.Series([1.0]), (1 + returns).cumprod()])
    return (wealth / wealth.cummax() - 1).iloc[1:]


def growth(frame, first):
    return pd.concat([pd.DataFrame({c: [1.0] for c in frame.columns}, index=[first]), (1 + frame).cumprod()])


def t_value(diff):
    diff = diff.dropna()
    return diff.mean() / diff.std() * np.sqrt(len(diff))


def main():
    from financetoolkit.options.pricing import black_scholes_model

    data = pd.DataFrame({"index": fetch("^GSPC"), "total_return": fetch("^SP500TR")}).dropna()
    data["vix"] = (fetch("^VIX") / 100).reindex(data.index).ffill()
    data["bill"] = (fetch("^IRX") / 100).reindex(data.index).ffill()
    data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
    data["BXY"] = cboe("BXY").reindex(data.index).ffill()
    data["BXM"] = cboe("BXM").reindex(data.index).ffill()
    data = data.loc["1990-01-02":]

    rolls = data.loc[roll_dates(data.index)]
    first = rolls.index[0]
    years = pd.Series(rolls.index, index=rolls.index).diff().shift(-1).dt.days / 365

    def nxt(series):
        out = (series.shift(-1) / series - 1).iloc[:-1]
        out.index = rolls.index[1:]
        return out

    m = pd.DataFrame(
        {
            "shares": nxt(rolls["total_return"]),
            "index_move": nxt(rolls["index"]),
            "BXY": nxt(rolls["BXY"]),
            "BXM": nxt(rolls["BXM"]),
        }
    )
    bills = ((1 + rolls["bill"]) ** years - 1).iloc[:-1]
    bills.index = m.index
    m["bills"] = bills

    # model: an at-the-money one-month call sold at each roll, priced with Black-Scholes at the VIX
    def model(moneyness=1.0, add=0.0):
        strike = moneyness * rolls["index"]
        call = black_scholes_model.get_black_scholes(
            stock_price=rolls["index"],
            strike_price=strike,
            risk_free_rate=np.log(1 + rolls["bill"]),
            volatility=rolls["vix"] + add,
            time_to_expiration=years.fillna(30 / 365),
            dividend_yield=rolls["dividend_yield"],
            put_option=False,
        )
        given = np.maximum(rolls["index"].shift(-1) - strike, 0)
        shares = rolls["total_return"].shift(-1) / rolls["total_return"]
        out = ((shares * rolls["index"] - given) / (rolls["index"] - call) - 1).iloc[:-1]
        out.index = m.index
        return out

    m["model"] = model()
    stats = {"months": len(m)}
    charts = {}
    x = [first.strftime("%Y-%m")] + [d.strftime("%Y-%m") for d in m.index]

    # 1. growth of $1, BXY against the S&P 500, and since 2002 with BXM
    full = growth(m[["shares", "BXY"]], first)
    stats["growth"] = full.iloc[-1].round(2).to_dict()
    stats["yearly"] = {c: r(compound(m[c])) for c in ["shares", "BXY", "bills"]}
    stats["volatility"] = {c: r(m[c].std() * np.sqrt(12)) for c in ["shares", "BXY"]}
    since = m.loc[m["BXM"].first_valid_index():, ["shares", "BXY", "BXM", "model", "bills"]]
    start_2002 = m.index[m.index.get_loc(since.index[0]) - 1]
    g2002 = growth(since[["shares", "BXY", "BXM"]], start_2002)
    stats["since_2002"] = {"start": start_2002.strftime("%Y-%m-%d"), "months": len(since), "yearly": {c: r(compound(since[c])) for c in ["shares", "BXY", "BXM", "model", "bills"]}, "growth": g2002.iloc[-1].round(2).to_dict(), "volatility": {c: r(since[c].std() * np.sqrt(12)) for c in ["shares", "BXY", "BXM"]}}
    x2002 = [d.strftime("%Y-%m") for d in g2002.index]
    charts["cvc-growth"] = {
        "type": "tabs",
        "title": "Growth of $1 in the S&P 500 and in Cboe's covered call indices",
        "source": "Cboe, S&P 500 2% OTM BuyWrite Index (BXY) and S&P 500 BuyWrite Index (BXM); " + SP_SOURCE + "; " + END,
        "note": [
            "BXY holds the S&P 500 with dividends and sells a one-month call with a strike about 2% above the index on each monthly expiry, at traded prices; BXM does the same with the call nearest at or above the index. The premiums are reinvested. Both are total return indices calculated by Cboe; BXY was launched in 2009 and BXM in March 2002, so the values before are calculated back.",
            f"From January 1990 to December 2025 the S&P 500 with dividends returned {stats['yearly']['shares']:.1%} a year and BXY {stats['yearly']['BXY']:.1%}. The volatility of the monthly returns, a year: {stats['volatility']['shares']:.0%} and {stats['volatility']['BXY']:.0%}. Cboe's daily history of BXM starts on 22 March 2002.",
        ],
        "tabs": [
            {
                "label": "1990 to 2025",
                "type": "line",
                "subtitle": "Value of $1 invested January 1990, at each monthly expiry, log scale, dividends and premiums reinvested",
                "format": "number",
                "log": True,
                "min": 0.5,
                "x": x,
                "series": [
                    {"name": "S&P 500", "data": [r(v, 3) for v in full["shares"]]},
                    {"name": "Covered calls (BXY)", "data": [r(v, 3) for v in full["BXY"]]},
                ],
            },
            {
                "label": "2002 to 2025",
                "type": "line",
                "subtitle": "Value of $1 invested April 2002, at each monthly expiry, log scale, dividends and premiums reinvested",
                "format": "number",
                "log": True,
                "min": 0.5,
                "x": x2002,
                "series": [
                    {"name": "S&P 500", "data": [r(v, 3) for v in g2002["shares"]]},
                    {"name": "Covered calls (BXY)", "data": [r(v, 3) for v in g2002["BXY"]]},
                    {"name": "Covered calls (BXM)", "data": [r(v, 3) for v in g2002["BXM"]]},
                ],
            },
        ],
    }

    # 2. premiums received and gains given up, per year, backed out of BXY
    strike = 1.02 * rolls["index"]
    given = (np.maximum(rolls["index"].shift(-1) - strike, 0) / rolls["index"]).iloc[:-1]
    given.index = m.index
    premium = 1 - (1 + m["shares"] - given) / (1 + m["BXY"])
    flows = pd.DataFrame({"premium": premium, "given": given})
    yearly = flows.groupby(flows.index.year).sum()
    stats["premium_per_year"] = r(flows["premium"].mean() * 12)
    stats["given_per_year"] = r(flows["given"].mean() * 12)
    stats["premium_median_month"] = r(flows["premium"].median())
    stats["months_called"] = int((flows["given"] > 0).sum())
    stats["years_given_more"] = int((yearly["given"] > yearly["premium"]).sum())
    stats["given_2020"] = r(yearly.loc[2020, "given"])
    stats["premium_2020"] = r(yearly.loc[2020, "premium"])
    charts["cvc-income"] = {
        "type": "bar",
        "title": "Premiums received and gains given up by covered calls 2% above the S&P 500, per year",
        "subtitle": "Sum of the monthly amounts in each year, % of the value of the index, 1990 to 2025",
        "source": CBOE_SOURCE,
        "format": "percent",
        "x": [str(y) for y in yearly.index],
        "series": [
            {"name": "Premiums received", "data": [r(v) for v in yearly["premium"]]},
            {"name": "Gains given up", "data": [r(v) for v in yearly["given"]]},
        ],
        "note": [
            "Gains given up: what the S&P 500 ended above 102% of its level on the roll day, the part of a rise the call takes away. Premiums received: what BXY's monthly return implies the calls brought in, given the return of the index with dividends and the gains given up.",
            f"Over the {stats['months']} months the premiums came to about {stats['premium_per_year']:.0%} of the index a year (a median of {stats['premium_median_month']:.1%} a month) and the gains given up to about {stats['given_per_year']:.0%}. The index rose past the strike in {stats['months_called']} months. Cboe sells the call at an average traded price during the roll day and picks a listed strike, while this split uses closing levels and a strike of exactly 102%, so single months are rough; the averages are not far off.",
        ],
    }

    # 3. the shape: best and worst months, and the falls
    fifth = pd.qcut(m["shares"], 5, labels=False)
    by_fifth = m.groupby(fifth)[["shares", "BXY"]].mean()
    stats["fifths"] = by_fifth.round(4).to_dict()
    dd = pd.DataFrame({c: drawdown(m[c]) for c in ["shares", "BXY"]})
    dd = pd.concat([pd.DataFrame({"shares": [0.0], "BXY": [0.0]}, index=[first]), dd])
    weight = m["BXY"].std() / m["shares"].std()
    m["mix"] = weight * m["shares"] + (1 - weight) * m["bills"]
    episodes = {"1990": ("1990-07", "1990-10"), "1998": ("1998-07", "1998-10"), "2000 to 2002": ("2000-03", "2002-10"), "2007 to 2009": ("2007-10", "2009-03"), "early 2020": ("2020-02", "2020-04"), "2022": ("2022-01", "2022-10")}
    stats["episodes"] = {k: {c: r(drawdown(m.loc[a:b, c]).min(), 3) for c in ["shares", "BXY", "mix"]} for k, (a, b) in episodes.items()}
    stats["max_drawdown"] = {c: r(drawdown(m[c]).min(), 3) for c in ["shares", "BXY", "mix"]}
    charts["cvc-shape"] = {
        "type": "tabs",
        "title": "Covered calls 2% above the S&P 500 in good and bad months",
        "source": CBOE_SOURCE,
        "note": [
            f"Fifths: the {stats['months']} months from January 1990 to December 2025 sorted on the return of the S&P 500 with dividends, from the worst fifth to the best, each with the average return of the index and of BXY in the same months. In the best fifth the index rose {by_fifth.loc[4, 'shares']:.1%} on average and BXY {by_fifth.loc[4, 'BXY']:.1%}; in the worst fifth they fell {-by_fifth.loc[0, 'shares']:.1%} and {-by_fifth.loc[0, 'BXY']:.1%}.",
            "Falls are measured at each monthly expiry, so a fall and recovery within one month doesn't show. The largest falls: " + "; ".join(f"{k} {-v['shares']:.0%} for the index and {-v['BXY']:.0%} with covered calls" for k, v in stats["episodes"].items()) + ".",
        ],
        "tabs": [
            {
                "label": "Months sorted on the index",
                "type": "bar",
                "subtitle": "Average monthly return in each fifth of the months, sorted on the S&P 500 with dividends, 1990 to 2025",
                "format": "percent",
                "x": ["Worst fifth", "Second", "Middle", "Fourth", "Best fifth"],
                "series": [
                    {"name": "S&P 500", "data": [r(v) for v in by_fifth["shares"]]},
                    {"name": "Covered calls (BXY)", "data": [r(v) for v in by_fifth["BXY"]]},
                ],
            },
            {
                "label": "Falls from the previous high",
                "type": "line",
                "subtitle": "Drawdown of the value of $1 at each monthly expiry, dividends and premiums reinvested, 1990 to 2025",
                "format": "percent",
                "x": x,
                "series": [
                    {"name": "S&P 500", "data": [r(v, 3) for v in dd["shares"]]},
                    {"name": "Covered calls (BXY)", "data": [r(v, 3) for v in dd["BXY"]]},
                ],
                "markers": [{"x": "2002-09", "label": "Dot-com bust"}, {"x": "2009-02", "label": "2008 crisis"}, {"x": "2020-03", "label": "Pandemic"}],
            },
        ],
    }

    # 4. the same risk bought with fewer shares, and the split at 2002
    stats["mix"] = {"weight": r(weight, 3), "yearly": r(compound(m["mix"])), "growth": r((1 + m["mix"]).prod(), 2), "t": r(t_value(m["BXY"] - m["mix"]), 2)}
    halves = {}
    for label, (a, b) in {"1990 to 2001": ("1990", "2001"), "2002 to 2025": ("2002", "2025")}.items():
        part = m.loc[a:b]
        halves[label] = {c: r(compound(part[c])) for c in ["shares", "BXY", "mix"]}
        halves[label]["t"] = r(t_value(part["BXY"] - part["mix"]), 2)
    stats["halves"] = halves
    bxm = since.dropna(subset=["BXM"])
    w_bxm = bxm["BXM"].std() / bxm["shares"].std()
    mix_bxm = w_bxm * bxm["shares"] + (1 - w_bxm) * bxm["bills"]
    stats["bxm_mix"] = {"weight": r(w_bxm, 3), "yearly": r(compound(mix_bxm)), "t": r(t_value(bxm["BXM"] - mix_bxm), 2), "max_drawdown": r(drawdown(mix_bxm).min(), 3), "bxm_max_drawdown": r(drawdown(bxm["BXM"]).min(), 3)}
    gm = growth(m[["BXY", "mix"]], first)
    charts["cvc-check"] = {
        "type": "tabs",
        "title": "Covered calls 2% above the S&P 500 against shares and Treasury bills with the same swings",
        "source": "Cboe, S&P 500 2% OTM BuyWrite Index (BXY); " + SP_SOURCE + "; 13-week Treasury bill rate via Yahoo Finance; " + END,
        "note": [
            f"The mix holds {weight:.0%} in the S&P 500 with dividends and {1 - weight:.0%} in 13-week Treasury bills, rebalanced at each monthly expiry, so that its monthly returns swing as widely as those of BXY from 1990 to 2025. It returned {stats['mix']['yearly']:.1%} a year, against {stats['yearly']['BXY']:.1%} for BXY.",
            f"The difference in the average monthly return of BXY and the mix could simply be chance: the t-value is {stats['mix']['t']:.1f} over 1990 to 2025, {halves['1990 to 2001']['t']:.1f} over 1990 to 2001 and {halves['2002 to 2025']['t']:.1f} over 2002 to 2025. Cboe's at-the-money index, BXM, returned {stats['since_2002']['yearly']['BXM']:.1%} a year from April 2002, against {stats['bxm_mix']['yearly']:.1%} for a mix with its swings ({w_bxm:.0%} shares; t-value {stats['bxm_mix']['t']:.1f}).",
        ],
        "tabs": [
            {
                "label": "Value of $1",
                "type": "line",
                "subtitle": f"Value of $1 invested January 1990, at each monthly expiry, log scale; mix of {weight:.0%} S&P 500 and {1 - weight:.0%} Treasury bills",
                "format": "number",
                "log": True,
                "min": 0.5,
                "x": x,
                "directLabels": False,
                "series": [
                    {"name": "Covered calls (BXY)", "color": "#818cf8", "data": [r(v, 3) for v in gm["BXY"]]},
                    {"name": "Shares and bills", "color": "#f97316", "data": [r(v, 3) for v in gm["mix"]]},
                ],
            },
            {
                "label": "Before and after 2002",
                "type": "bar",
                "subtitle": "Compounded return a year, January 1990 to December 2001 and January 2002 to December 2025",
                "format": "percent",
                "x": list(halves),
                "series": [
                    {"name": "S&P 500", "data": [halves[k]["shares"] for k in halves]},
                    {"name": "Covered calls (BXY)", "data": [halves[k]["BXY"] for k in halves]},
                    {"name": "Shares and bills", "data": [halves[k]["mix"] for k in halves]},
                ],
            },
        ],
    }

    # 5. the trap: the same at-the-money calls priced at the VIX
    stats["model_full"] = r(compound(m["model"]))
    stats["model_2pct_full"] = r(compound(model(1.02)))
    stats["model_checks"] = {f"{add:+.2f}": r(compound(model(1.0, add).loc[bxm.index])) for add in [-0.02, -0.03, -0.04]}
    gmod = growth(bxm[["shares", "model", "BXM"]], start_2002)
    charts["cvc-model"] = {
        "type": "line",
        "title": "Covered calls at the S&P 500, priced at the VIX and at traded prices",
        "subtitle": "Value of $1 invested April 2002, at each monthly expiry, log scale, dividends and premiums reinvested",
        "source": "Cboe, S&P 500 BuyWrite Index (BXM) and VIX; " + SP_SOURCE + "; 13-week Treasury bill rate via Yahoo Finance; " + END,
        "format": "number",
        "log": True,
        "min": 0.5,
        "x": [d.strftime("%Y-%m") for d in gmod.index],
        "series": [
            {"name": "S&P 500", "data": [r(v, 3) for v in gmod["shares"]]},
            {"name": "Calls priced at the VIX", "data": [r(v, 3) for v in gmod["model"]]},
            {"name": "Calls at traded prices (BXM)", "data": [r(v, 3) for v in gmod["BXM"]]},
        ],
        "note": [
            "Priced at the VIX: on each monthly expiry the portfolio sells a one-month call with a strike at the index, valued with the Black-Scholes formula at the VIX, the 13-week Treasury bill rate and the dividend yield of the past year. BXM sells the listed call nearest at or above the index at its average traded price.",
            f"From April 2002 to December 2025 the calls priced at the VIX return {stats['since_2002']['yearly']['model']:.1%} a year, BXM {stats['since_2002']['yearly']['BXM']:.1%} and the S&P 500 {stats['since_2002']['yearly']['shares']:.1%}. The model only comes close to BXM with the volatility set 3 to 4 points below the VIX ({stats['model_checks']['-0.03']:.1%} and {stats['model_checks']['-0.04']:.1%} a year).",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")) + "\n")
    print(json.dumps(stats, indent=1, default=str))


if __name__ == "__main__":
    main()

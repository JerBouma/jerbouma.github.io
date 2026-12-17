"""The charts of /articles/risk-parity-history.

Writes assets/data/article-charts/risk-parity-history.json and nothing else. The US stock market and Treasury
bill returns come from Kenneth French's factor files, the ten-year Treasury yield from Robert Shiller's data,
the commodity prices from the World Bank (all through the Finance Toolkit), the yearly returns of 16 markets
from the Jorda-Schularick-Taylor Macrohistory Database and the fund weights from the Toolkit's risk parity
weights:

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/risk-parity-history.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset
from financetoolkit.portfolio.construction.optimization.optimization_model import get_risk_parity_weights

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "risk-parity-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12"
WINDOW, CAP, SPREAD, COST = 36, 3.0, 0.005, 0.001
ASSETS = ["Stocks", "Bonds", "Commodities"]
COMMODITIES = ["Crude oil average", "Natural gas US", "Gold", "Silver", "Platinum", "Copper", "Aluminum", "Zinc", "Nickel", "Lead",
               "Tin", "Maize", "Wheat US HRW", "Soybeans", "Soybean oil", "Sugar world", "Coffee Arabica", "Cocoa", "Cotton A Index", "Beef"]
SOURCE = ("Kenneth French Data Library, US stock market and Treasury bill returns; Robert Shiller, US ten-year Treasury yield; "
          "World Bank, commodity prices (Pink Sheet); data to 31 December 2025")
JST_SOURCE = "Jordà-Schularick-Taylor Macrohistory Database (R6), yearly returns of 16 markets, data to 2020"
SIXTY, PARITY, UNLEVERED = "60/40", "Risk parity, same risk", "Risk parity, no borrowing"


def to_months(frame):
    frame = frame.astype(float)
    frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    return frame


def bond_return(rate: pd.Series) -> pd.Series:
    """A ten-year bond bought at par each month: the change in its price plus a month of interest."""
    coupon, half = rate.shift(1) / 2, rate / 2
    price = coupon / half * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1
    return price + rate.shift(1) / 12


def monthly_returns() -> pd.DataFrame:
    daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip")
    daily = daily[~daily.index.duplicated()]
    month = daily.index.asfreq("M")
    stocks = (1 + daily["Mkt-RF"] + daily["RF"]).groupby(month).prod() - 1
    bills = (1 + daily["RF"]).groupby(month).prod() - 1
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = to_months(economics.get_shiller_stock_market_data(rounding=None))
    prices = to_months(economics.get_commodity_prices(commodity=COMMODITIES, rounding=None))[COMMODITIES]
    commodities = np.exp(np.log(prices).diff().mean(axis=1)) - 1  # a geometric average, as the old CRB index
    frame = pd.DataFrame({"Stocks": stocks, "Bonds": bond_return(shiller["Long Interest Rate"]),
                          "Commodities": commodities + bills, "Bills": bills, "Yield": shiller["Long Interest Rate"]})
    return frame.loc["1926-07":END]


def per_year(x, periods=12):
    x = x.dropna()
    return (1 + x).prod() ** (periods / len(x)) - 1


def sharpe(x, bills, periods=12):
    above = (x - bills).dropna()
    return above.mean() / above.std() * periods**0.5


def largest_fall(x):
    value = (1 + x.dropna()).cumprod()
    return (value / np.maximum(value.cummax(), 1) - 1).min()


def t_value(x):
    x = x.dropna()
    return x.mean() / x.std() * len(x) ** 0.5


def parity_weights(returns, assets):
    """Equal risk contributions over the past 36 months, set at the start of each month."""
    out = {}
    for i in range(WINDOW, len(returns)):
        out[returns.index[i]] = get_risk_parity_weights(returns[assets].iloc[i - WINDOW:i].cov() * 12)
    return pd.DataFrame(out).T


def follow(returns, assets, weights, target=None, spread=SPREAD, cost=COST):
    """Monthly rebalanced portfolio; with a target the weights are scaled to that volatility, at most CAP."""
    weights = weights.copy()
    if target:
        scale = []
        for month in weights.index:
            j = returns.index.get_loc(month)
            cov = (returns[assets].iloc[j - WINDOW:j].cov() * 12).to_numpy()
            w = weights.loc[month].to_numpy()
            scale.append(min(target / np.sqrt(w @ cov @ w), CAP))
        weights = weights.mul(pd.Series(scale, index=weights.index), axis=0)
    r = returns.loc[weights.index]
    gross = weights.sum(axis=1)
    out = (weights * r[assets]).sum(axis=1) + (1 - gross) * r["Bills"] - (gross - 1).clip(lower=0) * spread / 12
    drift = (weights.shift(1) * (1 + r[assets].shift(1))).div(1 + out.shift(1), axis=0)
    traded = (weights - drift).abs().sum(axis=1).fillna(weights.abs().sum(axis=1))
    return out - traded * cost, weights


def same_risk(returns, assets, weights, benchmark, spread=SPREAD):
    """The volatility target at which the portfolio ends with the benchmark's volatility."""
    goal, low, high = benchmark.std(), 0.01, 0.30
    for _ in range(30):
        middle = (low + high) / 2
        if follow(returns, assets, weights, middle, spread)[0].std() > goal:
            high = middle
        else:
            low = middle
    return middle


def fixed(index, mix):
    return pd.DataFrame([mix] * len(index), index=index)


def chart(kind, label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def charts():
    out, facts = {}, {}
    data = monthly_returns()
    three = data.loc["1960-02":]
    weights = parity_weights(three, ASSETS)
    months = weights.index
    bills = three["Bills"].loc[months]
    period = f"{months[0].strftime('%B %Y')} to December 2025"
    sixty, _ = follow(three, ASSETS, fixed(months, {"Stocks": 0.6, "Bonds": 0.4, "Commodities": 0.0}))
    equal, _ = follow(three, ASSETS, fixed(months, {a: 1 / 3 for a in ASSETS}))
    unlevered, _ = follow(three, ASSETS, weights)
    target = same_risk(three, ASSETS, weights, sixty)
    parity, held = follow(three, ASSETS, weights, target)
    stocks = three["Stocks"].loc[months]
    inverse = three[ASSETS].rolling(WINDOW).std().shift(1).loc[months].rdiv(1)
    inverse = inverse.div(inverse.sum(axis=1), axis=0)
    measures = lambda x, b=bills: {"per year": per_year(x), "volatility": x.std() * 12**0.5, "sharpe": sharpe(x, b), "largest fall": largest_fall(x)}
    facts["main"] = {n: measures(x) for n, x in (("stocks", stocks), ("sixty", sixty), ("equal", equal), ("unlevered", unlevered), ("parity", parity),
                                                  ("inverse volatility", follow(three, ASSETS, inverse)[0]))}
    facts["main"].update({"target": target, "average money": held.sum(axis=1).mean(), "months at cap": (held.sum(axis=1) >= CAP - 1e-9).mean(),
                          "average weights": held.mean().to_dict(), "unlevered weights": weights.mean().to_dict(), "t difference": t_value(parity - sixty),
                          "no costs": per_year(follow(three, ASSETS, weights, target, 0, 0)[0])})

    # 1. where the risk of a 60/40 comes from
    two = data[["Stocks", "Bonds"]]
    share = {}
    for i in range(WINDOW, len(two)):
        cov = two.iloc[i - WINDOW:i].cov().to_numpy()
        w = np.array([0.6, 0.4])
        share[two.index[i]] = w[0] * (cov @ w)[0] / (w @ cov @ w)
    share = pd.Series(share, name="Stocks' share of the risk")
    cov = three[ASSETS].loc[months].cov().to_numpy()
    contributions = {}
    for name, w in ((SIXTY, [0.6, 0.4, 0.0]), ("Equal money", [1 / 3] * 3), ("Risk parity", weights.mean().to_numpy())):
        w = np.array(w)
        contributions[name] = dict(zip(ASSETS, w * (cov @ w) / (w @ cov @ w)))
    contributions = pd.DataFrame(contributions).T
    facts["risk"] = {"share": [share.min(), str(share.idxmin()), share.median(), share.max(), str(share.idxmax())],
                     "share 1963-2025": contributions.loc[SIXTY, "Stocks"], "contributions": contributions.T.to_dict(),
                     "correlation": three[ASSETS].loc[months].corr().to_dict(), "volatility": (three[ASSETS].loc[months].std() * 12**0.5).to_dict()}
    out["rpy-risk"] = {
        "type": "tabs", "title": "Where the risk of a portfolio comes from", "source": SOURCE,
        "note": ["A share of the risk is an asset's contribution to the volatility of the portfolio: its weight times its covariance with the portfolio, divided by the portfolio's variance. The shares add up to 100%, and one above 100% means the other asset lowered the risk.",
                 "The first tab measures the covariance over the past 36 months. The second uses the whole period, with the average risk parity weights of 17% in shares, 49% in bonds and 34% in commodities.",
                 "For three funds, the SPDR S&P 500 ETF (SPY), the iShares 7-10 Year Treasury Bond ETF (IEF) and the Invesco DB Commodity Index Tracking Fund (DBC), the same weights from monthly returns of 2016 to 2025 are 18%, 59% and 23%."],
        "tabs": [chart("line", "60/40 over time", "Stocks' share of the risk of a 60/40 portfolio", share.to_frame(), subtitle="US stocks and ten-year Treasury bonds, covariance of the past 36 months, July 1929 to December 2025", area=True),
                 chart("bar", "Three portfolios", "Share of the risk per asset in three portfolios", contributions, subtitle=f"US stocks, ten-year Treasury bonds and commodities, {period}")],
    }

    # 1b. the fund check with the Toolkit's own function
    try:
        toolkit = Toolkit(["SPY", "IEF", "DBC"], api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"], start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)
        funds = toolkit.portfolio.get_risk_parity_weights(period="monthly")
        facts["funds"] = funds["Weight"].to_dict()
        facts["funds 60/40"] = toolkit.portfolio.get_risk_contributions(weights={"SPY": 0.6, "IEF": 0.4, "DBC": 0.0}, period="monthly")["Percentage Contribution"].to_dict()
    except Exception as error:  # noqa: BLE001
        facts["funds"] = str(error)

    # 2. the value of 100 dollars
    returns = pd.DataFrame({SIXTY: sixty, PARITY: parity, UNLEVERED: unlevered})
    value = (1 + returns).cumprod() * 100
    falls = value / value.cummax().clip(lower=100) - 1
    facts["value"] = {"end": value.iloc[-1].to_dict(), "worst": {c: [falls[c].min(), str(falls[c].idxmin())] for c in falls}}
    markers = [{"x": "1973-12", "label": "1973"}, {"x": "2008-11", "label": "2008"}, {"x": "2022-10", "label": "2022"}]
    out["rpy-value"] = {
        "type": "tabs", "title": "A 60/40 portfolio and risk parity", "source": SOURCE,
        "note": [f"Each month risk parity sets the weights at which stocks, bonds and commodities each add a third of the risk, measured over the past 36 months. The same-risk version scales them to a volatility target of {target:.1%} a year, at most {CAP:g} times its money, which gives it the volatility of the 60/40 over the whole period, {facts['main']['sixty']['volatility']:.1%}. It held {facts['main']['average money']:.1f} times its money on average.",
                 f"Borrowing costs the Treasury bill rate plus {SPREAD:.1%} a year, and every dollar traded costs {COST:.1%}. Without those costs the same-risk version returned {facts['main']['no costs']:.1%} a year.",
                 f"The monthly difference between risk parity at the same risk and the 60/40 has a t-value of {facts['main']['t difference']:.1f}."],
        "tabs": [chart("line", "Value of $100", "Value of $100", value, "price", 2, subtitle=f"Logarithmic scale, end of month, {period}", log=True, markers=markers),
                 chart("line", "Fall from the peak", "Fall from the previous peak", falls, subtitle=f"Share of the highest value before, end of month, {period}", markers=markers)],
    }

    # 3. by period, and the money per dollar
    periods = {"1963-1981": ("1963", "1981"), "1982-2012": ("1982", "2012"), "2013-2025": ("2013", "2025")}
    by_period = pd.DataFrame({name: {SIXTY: per_year(sixty[a:z]), PARITY: per_year(parity[a:z])} for name, (a, z) in periods.items()}).T
    by_sharpe = pd.DataFrame({name: {SIXTY: sharpe(sixty[a:z], bills[a:z]), PARITY: sharpe(parity[a:z], bills[a:z])} for name, (a, z) in periods.items()}).T
    yearly = (1 + returns[[SIXTY, PARITY]]).groupby(returns.index.year).prod() - 1
    asset_years = (1 + three[ASSETS].loc[months]).groupby(months.year).prod() - 1
    facts["periods"] = {"return": by_period.T.to_dict(), "sharpe": by_sharpe.T.to_dict(), "years": yearly.loc[[1973, 1974, 2008, 2013, 2022]].T.to_dict(),
                        "assets": asset_years.loc[[1973, 1974, 2008, 2013, 2022]].T.to_dict(),
                        "money": {str(y): held.loc[str(y)].mean().to_dict() for y in (1980, 2012, 2021)},
                        "bond yield": {m: data["Yield"].loc[m] for m in ("1981-09", "2020-07", "2025-12")},
                        "t 2013": t_value(parity["2013":] - sixty["2013":])}
    out["rpy-periods"] = {
        "type": "tabs", "title": "A 60/40 portfolio and risk parity at the same risk by period", "source": SOURCE,
        "note": ["Clifford Asness, Andrea Frazzini and Lasse Pedersen published their test of risk parity in 2012, so 2013 to 2025 is data they could not use.",
                 "Return per unit of risk is the average return above Treasury bills divided by the volatility, both per year (the Sharpe ratio). The money per dollar is set at the start of each month; above 1 the rest is borrowed."],
        "tabs": [chart("bar", "Return per year", "Return per year by period", by_period, subtitle=f"Compound return per year, {period}"),
                 chart("bar", "Return per unit of risk", "Return per unit of risk by period", by_sharpe, "ratio", subtitle=f"Sharpe ratio per year, {period}"),
                 chart("line", "Money per dollar", "Money per dollar in each asset, risk parity at the same risk", held, "number", 3, subtitle=f"Set at the start of each month, {period}")],
    }

    # 4. stocks and bonds only: the United States from 1929 and 16 markets from 1910
    pair = ["Stocks", "Bonds"]
    two = data[pair + ["Bills"]]
    two_weights = parity_weights(two, pair)
    b2 = two["Bills"].loc[two_weights.index]
    sixty2, _ = follow(two, pair, fixed(two_weights.index, {"Stocks": 0.6, "Bonds": 0.4}))
    parity2, held2 = follow(two, pair, two_weights, same_risk(two, pair, two_weights, sixty2))
    facts["two"] = {"whole": {"sixty": measures(sixty2, b2), "parity": measures(parity2, b2)}, "money": held2.sum(axis=1).mean(),
                    "t": t_value(parity2 - sixty2),
                    "periods": {f"{a}-{z}": {"sixty": per_year(sixty2[a:z]), "parity": per_year(parity2[a:z]), "sixty sharpe": sharpe(sixty2[a:z], b2[a:z]), "parity sharpe": sharpe(parity2[a:z], b2[a:z])}
                                for a, z in (("1929", "1962"), ("1963", "1981"), ("1982", "2012"), ("2013", "2025"), ("1963", "2025"))}}
    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    jst = {a: economics.get_long_run_asset_returns(asset_class=a, accept_licence=True, rounding=None) for a in ("equity", "bonds", "bills")}
    countries, country_facts = {}, {}
    for country in jst["equity"].columns:
        yearly_returns = pd.DataFrame({"Stocks": jst["equity"][country], "Bonds": jst["bonds"][country], "Bills": jst["bills"][country]}).astype(float).loc["1900":].dropna()
        rows = []
        for i in range(10, len(yearly_returns)):
            cov = yearly_returns[pair].iloc[i - 10:i].cov()
            w = get_risk_parity_weights(cov).to_numpy()
            rows.append((yearly_returns.index[i], w, np.sqrt(w @ cov.to_numpy() @ w)))
        years = [r[0] for r in rows]
        r = yearly_returns.loc[years]

        def run(goal):
            values = []
            for year, w, volatility in rows:
                k = min(goal / volatility, CAP)
                x = yearly_returns.loc[year]
                values.append(k * (w[0] * x.Stocks + w[1] * x.Bonds) + (1 - k) * x.Bills - max(k - 1, 0) * SPREAD)
            return pd.Series(values, index=years)

        mix = 0.6 * r.Stocks + 0.4 * r.Bonds
        low, high = 0.01, 0.5
        for _ in range(30):
            middle = (low + high) / 2
            if run(middle).std() > mix.std():
                high = middle
            else:
                low = middle
        rp = run(middle)
        countries[country] = {
            "whole": {SIXTY: sharpe(mix, r.Bills, 1), PARITY: sharpe(rp, r.Bills, 1)},
            "before": {SIXTY: sharpe(mix[:"1981"], r.Bills[:"1981"], 1), PARITY: sharpe(rp[:"1981"], r.Bills[:"1981"], 1)},
            "after": {SIXTY: sharpe(mix["1982":], r.Bills["1982":], 1), PARITY: sharpe(rp["1982":], r.Bills["1982":], 1)},
        }
        country_facts[country] = {"start": str(years[0]), "years": len(years), "fall": [largest_fall(mix), largest_fall(rp)], **countries[country]}
    tables = {k: pd.DataFrame({c: v[k] for c, v in countries.items()}).T.sort_values(SIXTY, ascending=False) for k in ("whole", "before", "after")}
    facts["countries"] = {"wins": {k: int((t[PARITY] > t[SIXTY]).sum()) for k, t in tables.items()},
                          "median": {k: t.median().to_dict() for k, t in tables.items()}, "each": country_facts}
    out["rpy-countries"] = {
        "type": "tabs", "title": "Return per unit of risk of 60/40 and stock-bond risk parity in 16 markets", "source": JST_SOURCE,
        "note": ["Each year risk parity sets the weights at which shares and government bonds add the same risk, measured over the past ten years, and scales them to the volatility of that market's 60/40 portfolio, at most three times its money. Returns are in local currency, with that market's bills as cash and borrowing at the bill rate plus 0.5%.",
                 "Years without data, mostly around the world wars, are left out. The test starts in 1910 after the first ten years of data, and the database ends in 2020."],
        "tabs": [chart("bar", "1910-2020", "Return per unit of risk, 1910 to 2020", tables["whole"], "ratio", subtitle="Sharpe ratio, yearly returns in local currency, 1910 to 2020"),
                 chart("bar", "Before 1982", "Return per unit of risk, 1910 to 1981", tables["before"], "ratio", subtitle="Sharpe ratio, yearly returns in local currency, 1910 to 1981"),
                 chart("bar", "From 1982", "Return per unit of risk, 1982 to 2020", tables["after"], "ratio", subtitle="Sharpe ratio, yearly returns in local currency, 1982 to 2020")],
    }

    # 5. what borrowing costs, and the years since 2013
    spreads = [i / 400 for i in range(13)]
    cost_curve = pd.DataFrame({PARITY: [per_year(follow(three, ASSETS, weights, target, s)[0]) for s in spreads],
                               SIXTY: [per_year(sixty)] * len(spreads)}, index=[f"{s:.2%}" for s in spreads])
    low, high = 0.0, 0.05
    for _ in range(30):
        middle = (low + high) / 2
        if per_year(follow(three, ASSETS, weights, target, middle)[0]) > per_year(sixty):
            low = middle
        else:
            high = middle
    pair_weights = parity_weights(three, pair)
    pair_sixty, _ = follow(three, pair, fixed(pair_weights.index, {"Stocks": 0.6, "Bonds": 0.4}))
    pair_parity, _ = follow(three, pair, pair_weights, same_risk(three, pair, pair_weights, pair_sixty))
    facts["costs"] = {"curve": cost_curve[PARITY].to_dict(), "break even": middle,
                      "stocks and bonds only, same years": {"sixty": per_year(pair_sixty), "parity": per_year(pair_parity), "t": t_value(pair_parity - pair_sixty)}}
    recent = yearly.loc[2013:]
    recent.index = recent.index.astype(str)
    out["rpy-costs"] = {
        "type": "tabs", "title": "Risk parity at the same risk as a 60/40 portfolio", "source": SOURCE,
        "note": [f"The return of risk parity falls by about half a percentage point a year for every half point added to the cost of borrowing, because it borrowed about {facts['main']['average money'] - 1:.1f} times its money on average. At {middle:.1%} above the bill rate it returned as much as the 60/40.",
                 "The yearly returns include the cost of borrowing at the bill rate plus 0.5% and of trading."],
        "tabs": [chart("line", "Cost of borrowing", "Return per year by the cost of borrowing", cost_curve, xname="Borrowing cost above the Treasury bill rate", subtitle=f"Compound return per year, {period}"),
                 chart("bar", "2013-2025", "Return per calendar year", recent, subtitle="Calendar years, 2013 to 2025", markers=[{"x": "2022", "label": "2022"}])],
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

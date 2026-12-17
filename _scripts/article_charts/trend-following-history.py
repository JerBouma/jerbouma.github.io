"""The charts of /articles/trend-following-history.

Writes assets/data/article-charts/trend-following-history.json and nothing else. Share prices, long-term
interest rates and exchange rates per country and the World Bank's commodity prices come through the
Finance Toolkit's Economics module, the US stock market and Treasury bill returns from Kenneth French's
factor files, and the check on funds from the Toolkit's time series momentum of 24 exchange-traded funds:

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/trend-following-history.py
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

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "trend-following-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END = "1961-01", "2025-12"
TARGET, CAP, CENTER = 0.40, 5.0, 6
SOURCE = ("OECD share prices and long-term interest rates, Bank for International Settlements exchange rates and World Bank commodity prices; "
          "Kenneth French Data Library, US stock market and Treasury bill returns; data to 31 December 2025")
FUND_SOURCE = SOURCE.replace("; data to", "; exchange-traded fund prices via Yahoo Finance; data to")

STOCKS = ["United States", "United Kingdom", "Japan", "Germany", "France", "Canada", "Switzerland", "Australia", "Netherlands", "Sweden", "Italy"]
BONDS = ["United States", "Canada", "Germany", "United Kingdom", "France", "Switzerland", "Netherlands", "Australia", "Japan", "Italy"]
CURRENCIES = ["Japan", "United Kingdom", "Switzerland", "Canada", "Australia", "Germany", "Sweden", "Norway", "New Zealand"]
COMMODITIES = ["Crude oil WTI", "Crude oil Brent", "Natural gas US", "Gold", "Silver", "Platinum", "Copper", "Aluminum", "Zinc", "Nickel", "Lead",
               "Tin", "Maize", "Wheat US SRW", "Soybeans", "Soybean oil", "Sugar world", "Coffee Arabica", "Cocoa", "Cotton A Index", "Beef"]
# monthly averages need a month between the signal and the month held; exchange rates are month-end closes
GAP = {"Stocks": 1, "Bonds": 1, "Currencies": 0, "Commodities": 1}
ETFS = ["SPY", "EFA", "EWJ", "EWG", "EWU", "EWC", "EWA", "EEM", "IEF", "TLT", "TIP", "BWX",
        "GLD", "SLV", "USO", "UNG", "DBA", "DBB", "FXE", "FXY", "FXB", "FXC", "FXA", "FXF"]
TREND, MARKET = "Trend following", "US stock market"


def monthly(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.astype(float)
    frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    return frame


def bond_return(rate: pd.Series) -> pd.Series:
    """Price change of a 10-year bond with a coupon equal to last month's yield, paid twice a year."""
    coupon, half = rate.shift(1) / 2, rate / 2
    return coupon / half * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1


def asset_returns() -> dict:
    economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
    shares = monthly(economics.get_share_prices(period="monthly", rounding=None))[STOCKS]
    rates = monthly(economics.get_long_term_interest_rate(period="monthly", rounding=None))[BONDS]
    daily = economics.get_exchange_rates(period="daily", rounding=8).astype(float)[CURRENCIES]
    daily.index = pd.PeriodIndex(daily.index.astype(str), freq="D")
    month_end = daily.ffill().groupby(daily.index.asfreq("M")).last()
    commodities = monthly(economics.get_commodity_prices(commodity=COMMODITIES, rounding=None))[COMMODITIES]

    currencies = month_end.shift(1) / month_end - 1  # units per dollar, so a falling rate is a rising currency
    currencies.loc[:"1973-03"] = np.nan  # fixed exchange rates until the dollar floated in March 1973
    months = pd.period_range("1955-01", END, freq="M")
    returns = {"Stocks": shares.pct_change(), "Bonds": rates.apply(bond_return), "Currencies": currencies,
               "Commodities": commodities.pct_change()}
    return {k: v.reindex(months) for k, v in returns.items()}


def french() -> pd.DataFrame:
    daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip")
    daily = daily[~daily.index.duplicated()]
    return ((1 + daily[["Mkt-RF", "RF"]]).groupby(daily.index.asfreq("M")).prod() - 1).loc[:END]


def positions(returns: pd.DataFrame, lookback=12, gap=1, cap=CAP) -> pd.DataFrame:
    """Long after a rise over the lookback and short after a fall, each sized to 40% volatility."""
    traded = (returns.ne(0) & returns.notna()).astype(float).rolling(36).sum().shift(1) >= 32
    signal = np.sign(np.log1p(returns).rolling(lookback).sum()).shift(1 + gap)
    volatility = np.sqrt((returns ** 2).ewm(com=CENTER, min_periods=12).mean()).shift(1) * np.sqrt(12)
    held = signal * TARGET / volatility
    if cap:
        held = held.clip(-cap, cap)
    return held.where(traded & returns.notna())


def trend(assets: dict, lookback=12, gaps=GAP, cost=0.0, cap=CAP, classes=None) -> tuple[pd.Series, pd.DataFrame]:
    """Equal-weighted average over all assets traded in a month, as in Moskowitz, Ooi and Pedersen (2012)."""
    pnl = []
    for name, returns in assets.items():
        if classes and name not in classes:
            continue
        held = positions(returns, lookback, gaps[name], cap)
        traded = held.fillna(0).diff().abs() * cost
        part = held * returns - traded.where(held.notna())
        part.columns = [f"{name}: {c}" for c in part.columns]
        pnl.append(part)
    pnl = pd.concat(pnl, axis=1).loc[START:END]
    return pnl.mean(axis=1), pnl


def per_year(x: pd.Series) -> float:
    x = x.dropna()
    return (1 + x).prod() ** (12 / len(x)) - 1


def sharpe(x: pd.Series) -> float:
    x = x.dropna()
    return x.mean() / x.std() * 12 ** 0.5


def t_value(x: pd.Series) -> float:
    x = x.dropna()
    return x.mean() / (x.std() / len(x) ** 0.5)


def largest_fall(x: pd.Series) -> float:
    value = (1 + x.dropna()).cumprod()
    return (value / np.maximum(value.cummax(), 1) - 1).min()


def yearly(x: pd.Series) -> pd.Series:
    return (1 + x).groupby(x.index.year).prod() - 1


def after_fees(excess: pd.Series, bills: pd.Series) -> pd.Series:
    """2% a year and 20% of the gain above Treasury bills over the previous high, taken each month."""
    nav, high, out = 1.0, 1.0, []
    for r, b in zip(excess, bills):
        gross = nav * (1 + r + b - 0.02 / 12)
        hurdle = high * (1 + b)
        fee = 0.2 * max(gross - hurdle, 0)
        new = gross - fee
        high = max(hurdle, new) if new > hurdle else hurdle
        out.append(new / nav - 1 - b)
        nav = new
    return pd.Series(out, index=excess.index)


def line(label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {"type": "line", "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def bar(label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {**line(label, title, frame, fmt, digits, **extra), "type": "bar"}


def funds() -> pd.Series:
    """The same rule on 24 exchange-traded funds with the Toolkit's own time series momentum, 2007 to 2025."""
    toolkit = Toolkit(ETFS, api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"], start_date="2005-01-01", end_date="2025-12-31",
                      enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    held = toolkit.performance.get_time_series_momentum()  # month-end position for the next month, 40% volatility
    held.index = pd.PeriodIndex(held.index.astype(str), freq="M")
    prices = toolkit.get_historical_data(period="daily")["Adj Close"][ETFS]
    prices.index = pd.PeriodIndex(prices.index.astype(str), freq="D")
    returns = prices.groupby(prices.index.asfreq("M")).last().pct_change()
    return held[ETFS].clip(-CAP, CAP).shift(1), returns


def charts():
    out, facts = {}, {}
    assets = asset_returns()
    factors = french()
    market, bills = factors["Mkt-RF"].loc[START:END], factors["RF"].loc[START:END]
    portfolio, pnl = trend(assets)

    # 1. value of $1 above Treasury bills, and the fall from the peak
    excess = pd.DataFrame({TREND: portfolio, MARKET: market})
    value = (1 + excess).cumprod()
    falls = value / value.cummax() - 1
    one_asset = pnl.apply(sharpe)
    trough = falls[TREND].idxmin()
    facts["value"] = {
        "per year": excess.apply(per_year), "volatility": excess.std() * 12 ** 0.5, "sharpe": excess.apply(sharpe),
        "largest fall": excess.apply(largest_fall), "trend fall peak": str(value[TREND].loc[:trough].idxmax()), "trend fall low": str(trough),
        "market fall low": str(falls[MARKET].idxmin()), "correlation": portfolio.corr(market), "t full": t_value(portfolio),
        "$1 end": value.iloc[-1], "assets first": int(pnl.iloc[0].notna().sum()), "assets 1980": int(pnl.loc["1980-01"].notna().sum()),
        "assets last": int(pnl.iloc[-1].notna().sum()), "one asset sharpe median": one_asset.median(),
        "one asset positive share": (one_asset > 0).mean(), "n assets": len(one_asset),
        "class sharpe": {k: sharpe(trend(assets, classes=[k])[0]) for k in assets},
        "back to peak": str(value[TREND].loc[trough:][value[TREND].loc[trough:] >= value[TREND].loc[:trough].max()].index.min()),
    }
    note_value = [
        "Each month the portfolio holds every asset long when its price rose over the twelve months to the month before last, and short when it fell. "
        "Exchange rates are month-end closes and use the twelve months to the last month. Each position is sized so its volatility is 40% a year, "
        "with no position larger than five times the capital, and the portfolio is the average over all assets traded that month.",
        f"Returns are above one-month Treasury bills, before costs, fees and taxes. The trend portfolio holds 12 assets in 1961, "
        f"{facts['value']['assets 1980']} in 1980 and {facts['value']['assets last']} from the 1990s; an asset joins once its price moved in at least 32 of the past 36 months.",
        f"The average return above Treasury bills has a t-value of {facts['value']['t full']:.1f} over the whole period.",
    ]
    markers = [{"x": "1973-10", "label": "Oil crisis"}, {"x": "2008-09", "label": "Lehman"}, {"x": "2022-03", "label": "Rate rises"}]
    out["tf-value"] = {
        "type": "tabs", "title": "Trend following in 51 markets against US stocks", "source": SOURCE, "note": note_value,
        "tabs": [
            line("Value of $1", "Value of $1", value, fmt="price", digits=4, log=True, markers=markers,
                 subtitle="Growth of $1 invested in January 1961 earning the return above Treasury bills, log scale, to December 2025"),
            line("Fall from the peak", "Fall from the previous peak", falls, digits=4, markers=markers,
                 subtitle="Loss from the highest earlier value, return above Treasury bills, January 1961 to December 2025"),
        ],
    }

    # 2. every calendar year: the stock market against trend following
    years = pd.DataFrame({TREND: yearly(portfolio), MARKET: yearly(market + bills)})
    bad = years[years[MARKET] < -0.10]
    facts["crisis"] = {
        "bad years": bad.round(3).to_dict(orient="index"),
        "bad avg trend": bad[TREND].mean(), "other avg trend": years.loc[years[MARKET] >= -0.10, TREND].mean(),
        "best market years avg trend": years.loc[years[MARKET] > 0.25, TREND].mean(), "n best": int((years[MARKET] > 0.25).sum()),
        "2009": years.loc[2009].to_dict(), "2020": years.loc[2020].to_dict(),
        "2020 months": portfolio.loc["2020-01":"2020-06"].round(3).tolist(),
        "trend worst year": [int(years[TREND].idxmin()), years[TREND].min()], "trend best year": [int(years[TREND].idxmax()), years[TREND].max()],
    }
    points = [{"name": str(y), "x": round(float(r[MARKET]), 4), "y": round(float(r[TREND]), 4)} for y, r in years.iterrows()]
    out["tf-crisis"] = {
        "type": "scatter", "title": "Trend following and the US stock market, year by year",
        "subtitle": "Return in each calendar year, 1961 to 2025; trend following above Treasury bills, US stocks with dividends",
        "xname": "US stock market", "yname": "Trend following", "xformat": "percent", "yformat": "percent",
        "highlight": [p["name"] for p in points].index("2008"), "points": points, "source": SOURCE,
        "note": ["Each point is one calendar year. The trend portfolio's return is above Treasury bills, before costs and fees; "
                 "the stock market's is the total return of all US shares with dividends.",
                 f"In the {len(bad)} years in which US stocks lost more than 10%, trend following returned {bad[TREND].mean():.0%} on average."],
    }

    # 3. before and after the paper's data, by decade and by asset class, and the check on funds
    decades = pd.DataFrame({TREND: portfolio.groupby(portfolio.index.year // 10 * 10).apply(per_year),
                            MARKET: market.groupby(market.index.year // 10 * 10).apply(per_year)})
    decades.index = [f"{d}s" if d < 2020 else "2020-25" for d in decades.index]
    before, after = portfolio.loc[:"2009-12"], portfolio.loc["2010-01":]
    difference = (before.mean() - after.mean()) / np.sqrt(before.var() / len(before) + after.var() / len(after))
    classes = pd.DataFrame({
        "1961 to 2009": {k: sharpe(trend(assets, classes=[k])[0].loc[:"2009-12"]) for k in assets},
        "2010 to 2025": {k: sharpe(trend(assets, classes=[k])[0].loc["2010-01":]) for k in assets},
    })
    classes.loc["All 51 markets"] = [sharpe(before), sharpe(after)]
    held, etf = funds()
    etf_excess = etf.sub(factors["RF"].reindex(etf.index), axis=0)
    fund_rule = (held * etf_excess).loc["2007-01":END].mean(axis=1)
    check = pd.DataFrame({"24 funds, Toolkit time series momentum": fund_rule, "51 markets, this test": portfolio.loc["2007-01":],
                          MARKET: market.loc["2007-01":]})
    check_value = (1 + check).cumprod()
    facts["periods"] = {
        "decades": decades.round(4).to_dict(), "before": [per_year(before), sharpe(before)], "after": [per_year(after), sharpe(after)],
        "market before": per_year(market.loc[:"2009-12"]), "market after": per_year(market.loc["2010-01":]),
        "t after": t_value(after), "t before": t_value(before), "t difference": difference,
        "to 2011": per_year(portfolio.loc[:"2011-12"]), "from 2012": per_year(portfolio.loc["2012-01":]), "t from 2012": t_value(portfolio.loc["2012-01":]),
        "2010-2021": per_year(portfolio.loc["2010-01":"2021-12"]), "2022-2025": per_year(portfolio.loc["2022-01":]),
        "classes": classes.round(3).to_dict(),
        "funds per year": check.apply(per_year), "funds sharpe": check.apply(sharpe), "funds correlation": fund_rule.corr(portfolio.loc["2007-01":]),
        "funds 2008": yearly(fund_rule).loc[2008], "funds 2022": yearly(fund_rule).loc[2022], "funds 2010-2021": per_year(fund_rule.loc["2010-01":"2021-12"]),
        "funds largest fall": largest_fall(fund_rule),
    }
    out["tf-periods"] = {
        "type": "tabs", "title": "Trend following before and after 2010", "source": FUND_SOURCE,
        "note": [f"The paper of Moskowitz, Ooi and Pedersen used data to December 2009 and was published in 2012. From 2010 the average return above "
                 f"Treasury bills has a t-value of {t_value(after):.1f}, and the difference with 1961 to 2009 one of {difference:.1f}.",
                 "Return per unit of risk is the Sharpe ratio: the average return above Treasury bills per year divided by its volatility.",
                 "The funds are 24 exchange-traded funds of stock markets, government bonds, commodities and currencies. Their positions come from "
                 "the Finance Toolkit's time series momentum on daily prices, with the same 40% volatility and limit of five times the capital."],
        "tabs": [
            bar("By decade", "Return per year above Treasury bills, by decade", decades, digits=4,
                subtitle="Compound return per year above Treasury bills, 1961 to 2025"),
            bar("By asset class", "Return per unit of risk, by asset class", classes, fmt="ratio", digits=3,
                subtitle="Sharpe ratio of trend following per asset class, 1961 to 2009 and 2010 to 2025"),
            line("Funds, 2007 to 2025", "Value of $1 in funds and in this test", check_value, fmt="price", digits=4,
                 markers=[{"x": "2008-09", "label": "Lehman"}, {"x": "2022-03", "label": "Rate rises"}],
                 subtitle="Growth of $1 invested in January 2007 earning the return above Treasury bills, to December 2025"),
        ],
    }

    # 4. where it misleads: averages, lookback, costs and fees
    no_gap = {k: 0 for k in GAP}
    lookbacks = pd.DataFrame({
        "One month between signal and holding": {f"{n} months" if n > 1 else "1 month": sharpe(trend(assets, lookback=n)[0]) for n in (1, 3, 6, 12)},
        "Monthly averages used straight away": {f"{n} months" if n > 1 else "1 month": sharpe(trend(assets, lookback=n, gaps=no_gap)[0]) for n in (1, 3, 6, 12)},
    })
    costs = [0, 0.001, 0.002, 0.003, 0.005]
    cost_frame = pd.DataFrame({
        "1961 to 2025": [per_year(trend(assets, cost=c)[0]) for c in costs],
        "2010 to 2025": [per_year(trend(assets, cost=c)[0].loc["2010-01":]) for c in costs],
    }, index=[f"{c:.1%}" for c in costs])
    fees = after_fees(portfolio, bills)
    turnover = pd.concat([positions(r, 12, GAP[k]).fillna(0).diff().abs().loc[START:END] for k, r in assets.items()], axis=1)
    autocorrelation = {k: float(r.loc["1975":END].apply(lambda s: s.dropna().autocorr()).median()) for k, r in assets.items()}
    no_cap = trend(assets, cap=None)[0]
    facts["checks"] = {
        "lookbacks": lookbacks.round(3).to_dict(), "no gap per year": per_year(trend(assets, gaps=no_gap)[0]),
        "costs": cost_frame.round(4).to_dict(), "after fees": per_year(fees), "after fees before": per_year(fees.loc[:"2009-12"]),
        "after fees after": per_year(fees.loc["2010-01":]), "after fees sharpe": sharpe(fees),
        "traded per year": float(turnover.sum(axis=1).div(turnover.ne(0).any().sum()).mean() * 12),
        "autocorrelation": autocorrelation, "no cap": [per_year(no_cap), sharpe(no_cap), yearly(no_cap).max()],
        "without 1973-74": per_year(portfolio[~portfolio.index.year.isin([1973, 1974])]),
        "1973": yearly(portfolio).loc[1973], "1974": yearly(portfolio).loc[1974],
    }
    out["tf-checks"] = {
        "type": "tabs", "title": "Trend following with other choices", "source": SOURCE,
        "note": [f"World Bank commodity prices, OECD share prices and long-term interest rates are averages over each month. Their monthly changes "
                 f"carry a correlation with the previous month's change of about {np.median([autocorrelation[k] for k in ('Stocks', 'Bonds', 'Commodities')]):.2f}, "
                 f"against {autocorrelation['Currencies']:.2f} for exchange rates at month-end, which makes a trend look stronger than it was.",
                 "A cost of 0.1% means 0.1% of the value of every position bought or sold, on top of the cost in the return above Treasury bills."],
        "tabs": [
            bar("Lookback", "Return per unit of risk by lookback", lookbacks, fmt="ratio", digits=3, xname="Months of past returns",
                subtitle="Sharpe ratio of the trend portfolio, January 1961 to December 2025"),
            line("Costs", "Return per year by the cost of trading", cost_frame, digits=4, xname="Cost per unit traded",
                 subtitle="Compound return per year above Treasury bills"),
        ],
    }
    return out, facts


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if isinstance(value, pd.Series):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (float, np.floating)):
        return round(float(value), 4)
    if isinstance(value, (np.integer,)):
        return int(value)
    return value


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for key, entry in numbers.items():
        print(key, json.dumps(plain(entry)))

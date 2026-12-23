---
title: "Does Trend Following Work? 65 Years in 51 Markets"
seo_title: "Trend Following History: Tested on 51 Markets Since 1961"
date: 2030-09-03 15:00:00 +0200
last_modified_at: 2028-01-27
permalink: /articles/trend-following-history
excerpt: "Following the trend in 51 stock, bond, currency and commodity markets earned more than US shares from 1961 to 2025, with smaller swings, and it made money in most bad years for shares. Almost all of that came before 2010."
description: "Trend following (time series momentum) tested on 51 markets since 1961: more than US shares before fees, gains in most stock market falls, and very little after 2009."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Buy what has risen over the past year, sell short what has fallen, and do it in stocks, bonds, currencies and commodities at once. Trend followers have run money this way for decades. The longest data I could put together shows when it paid and when it didn't."
key_points:
  - "Before costs and fees, following the trend in 51 markets earned more than US shares from 1961 to 2025, with smaller swings, and the two hardly moved together."
  - "In the years in which US shares lost more than a tenth, the trend portfolio almost always made money, about a fifth on average."
  - "Almost all of the return came before 2010. After the usual fees it earned less than US shares over the whole period and lost money from 2010."
cover:
  image: /assets/images/articles/trend-following-history/cover.jpg
  alt: "Japanese woodblock print of a long wooden trading hall built on stilts over a river, crowded with traders, with sailing boats and rowing boats on the water in front of it."
  credit: "Yoshimitsu Sasaki, the Dōjima Rice Exchange in Osaka, about 1880, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Dojima-Rice-Exchange-Osaka-by-Yoshimitsu-Sasaki.png"
  position: "50% 55%"
  creator: "Yoshimitsu Sasaki"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2008, the year Lehman Brothers failed, US shares lost 36%. A portfolio that simply followed the trend of the past year in 51 markets, from Japanese shares to German bonds, the yen and copper, gained 25% that year. From 2010 to 2021 the same portfolio lost money, while shares had one of their best stretches.

Does following the trend pay? Over the long run it did. From 1961 to 2025 the trend portfolio earned about 9% a year more than cash before costs and fees, which is more than US shares earned, with smaller swings, and it did best in the years in which shares did worst. Almost all of that came before 2010, though. Since then it earned close to nothing.

Most investors learn that you can't predict a price from its own past, and this test doesn't overturn that. In a single market the trend was a weak signal, and the [200-day moving average](/articles/200-day-moving-average) on US shares stopped adding return in the late 1980s. What the trend portfolio had going for it is that it spread the same weak signal over 51 markets that rarely move together. The test uses monthly prices of shares in 11 countries, government bonds in 10, 9 currencies and 21 commodities, from 1961 to 2025.

## Fifty-One Markets Together Beat Stocks With Less Risk

Traders have followed trends for as long as there have been markets. Richard Donchian started one of the first public futures funds in the late 1940s, and the turtle traders made the idea famous in the 1980s. The academic version came in 2012. Tobias Moskowitz, Yao Hua Ooi and Lasse Heje Pedersen named it [time series momentum](https://ideas.repec.org/a/eee/jfinec/v104y2012i2p228-250.html){:target="_blank"} and found it in all 58 futures and forwards they tested, from 1985 to 2009. Each month you buy an asset (go long) if it rose over the past twelve months, and bet on a further fall (go short) if it fell. You size each position so it swings about as much as the others.

I rebuilt that rule on data that starts earlier and runs to 2025. Every return here is measured above what one-month Treasury bills paid, the return on cash, and the US stock market is the yardstick:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

stocks = ["United States", "United Kingdom", "Japan", "Germany", "France", "Canada", "Switzerland", "Australia", "Netherlands", "Sweden", "Italy"]
bonds = ["United States", "Canada", "Germany", "United Kingdom", "France", "Switzerland", "Netherlands", "Australia", "Japan", "Italy"]
currencies = ["Japan", "United Kingdom", "Switzerland", "Canada", "Australia", "Germany", "Sweden", "Norway", "New Zealand"]
commodities = ["Crude oil WTI", "Crude oil Brent", "Natural gas US", "Gold", "Silver", "Platinum", "Copper", "Aluminum", "Zinc", "Nickel", "Lead",
               "Tin", "Maize", "Wheat US SRW", "Soybeans", "Soybean oil", "Sugar world", "Coffee Arabica", "Cocoa", "Cotton A Index", "Beef"]


def monthly(frame):
    frame = frame.astype(float)
    frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    return frame


def bond_return(rate):
    """Price change of a 10-year bond with a coupon equal to last month's yield."""
    coupon, half = rate.shift(1) / 2, rate / 2
    return coupon / half * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1


# monthly averages of share prices, 10-year yields and commodity prices, month-end exchange rates
shares = monthly(economics.get_share_prices(period="monthly", rounding=None))[stocks]
rates = monthly(economics.get_long_term_interest_rate(period="monthly", rounding=None))[bonds]
daily = economics.get_exchange_rates(period="daily", rounding=8).astype(float)[currencies]
daily.index = pd.PeriodIndex(daily.index.astype(str), freq="D")
month_end = daily.ffill().groupby(daily.index.asfreq("M")).last()
prices = monthly(economics.get_commodity_prices(commodity=commodities, rounding=None))[commodities]

fx = month_end.shift(1) / month_end - 1
fx.loc[:"1973-03"] = np.nan  # fixed exchange rates until March 1973
assets = {"Stocks": shares.pct_change(), "Bonds": rates.apply(bond_return), "Currencies": fx, "Commodities": prices.pct_change()}
months = pd.period_range("1955-01", "2025-12", freq="M")
assets = {k: v.reindex(months) for k, v in assets.items()}
gaps = {"Stocks": 1, "Bonds": 1, "Currencies": 0, "Commodities": 1}  # a month between signal and holding for averages


def trend(assets, lookback=12, gaps=gaps, cost=0.0, classes=None):
    """Long after a rise, short after a fall, each position at 40% volatility and at most five times the capital."""
    pnl = []
    for name, returns in assets.items():
        if classes and name not in classes:
            continue
        traded = (returns.ne(0) & returns.notna()).astype(float).rolling(36).sum().shift(1) >= 32
        signal = np.sign(np.log1p(returns).rolling(lookback).sum()).shift(1 + gaps[name])
        volatility = np.sqrt((returns ** 2).ewm(com=6, min_periods=12).mean()).shift(1) * np.sqrt(12)
        held = (signal * 0.40 / volatility).clip(-5, 5).where(traded & returns.notna())
        pnl.append(held * returns - (held.fillna(0).diff().abs() * cost).where(held.notna()))
    return pd.concat(pnl, axis=1).loc["1961-01":"2025-12"].mean(axis=1)


def per_year(x):
    x = x.dropna()
    return (1 + x).prod() ** (12 / len(x)) - 1


def sharpe(x):
    x = x.dropna()
    return x.mean() / x.std() * 12 ** 0.5


portfolio = trend(assets)

# Kenneth French's US stock market return above Treasury bills, and the bill rate, compounded to months
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1960-01-01", end_date="2025-12-31", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1961-01":"2025-12"]
market, bills = factors["Mkt-RF"], factors["RF"]

returns = pd.DataFrame({"Trend following": portfolio, "US stock market": market})
value = (1 + returns).cumprod()
fall_from_peak = value / value.cummax() - 1

summary = pd.DataFrame({
    "Return per year": returns.apply(per_year),
    "Volatility": returns.std() * 12 ** 0.5,
    "Sharpe ratio": returns.apply(sharpe),
    "Largest fall": fall_from_peak.min(),
})
```
{% endcapture %}
{% include ft-chart.html id="tf-value" src="/assets/data/article-charts.json" label="Value of 1 dollar in a trend-following portfolio of 51 stock, bond, currency and commodity markets and in the US stock market, both above Treasury bills, and the fall of each from its previous peak, January 1961 to December 2025" code=code_value mcp="Using the OECD share price indices of the United States, Japan and Germany, by how much did each market rise or fall in every year from 1970 to 1975?" %}

**Before costs and fees, one dollar earning the trend portfolio's return above cash grew to $248, against $48 for US shares.** It also swung less from year to year than shares did, so it earned about one and a half times as much for the risk it took. And the two hardly moved together, which is what makes it interesting next to a portfolio of shares.

The single markets show where this came from. Taken one at a time, the trend made money in 46 of the 51 markets, but in most of them only a little and with large swings. Combined, much of the noise cancelled out, for the same reason a mix of assets is calmer than any one of them.

Its worst fall was also a long one. From its peak in February 2009 the portfolio lost about half its value, and by December 2025 it hadn't made that up. US shares had a fall of the same size from late 1968 to the oil crisis and recession of 1974, but they hit bottom in about half the time.

## It Gained When Stocks Fell Hardest

For many investors the reason to hold trend following is when its returns come, so I set the return of each year against what US shares did in the same year:

{% capture code_crisis %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

stocks = ["United States", "United Kingdom", "Japan", "Germany", "France", "Canada", "Switzerland", "Australia", "Netherlands", "Sweden", "Italy"]
bonds = ["United States", "Canada", "Germany", "United Kingdom", "France", "Switzerland", "Netherlands", "Australia", "Japan", "Italy"]
currencies = ["Japan", "United Kingdom", "Switzerland", "Canada", "Australia", "Germany", "Sweden", "Norway", "New Zealand"]
commodities = ["Crude oil WTI", "Crude oil Brent", "Natural gas US", "Gold", "Silver", "Platinum", "Copper", "Aluminum", "Zinc", "Nickel", "Lead",
               "Tin", "Maize", "Wheat US SRW", "Soybeans", "Soybean oil", "Sugar world", "Coffee Arabica", "Cocoa", "Cotton A Index", "Beef"]


def monthly(frame):
    frame = frame.astype(float)
    frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    return frame


def bond_return(rate):
    """Price change of a 10-year bond with a coupon equal to last month's yield."""
    coupon, half = rate.shift(1) / 2, rate / 2
    return coupon / half * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1


# monthly averages of share prices, 10-year yields and commodity prices, month-end exchange rates
shares = monthly(economics.get_share_prices(period="monthly", rounding=None))[stocks]
rates = monthly(economics.get_long_term_interest_rate(period="monthly", rounding=None))[bonds]
daily = economics.get_exchange_rates(period="daily", rounding=8).astype(float)[currencies]
daily.index = pd.PeriodIndex(daily.index.astype(str), freq="D")
month_end = daily.ffill().groupby(daily.index.asfreq("M")).last()
prices = monthly(economics.get_commodity_prices(commodity=commodities, rounding=None))[commodities]

fx = month_end.shift(1) / month_end - 1
fx.loc[:"1973-03"] = np.nan  # fixed exchange rates until March 1973
assets = {"Stocks": shares.pct_change(), "Bonds": rates.apply(bond_return), "Currencies": fx, "Commodities": prices.pct_change()}
months = pd.period_range("1955-01", "2025-12", freq="M")
assets = {k: v.reindex(months) for k, v in assets.items()}
gaps = {"Stocks": 1, "Bonds": 1, "Currencies": 0, "Commodities": 1}  # a month between signal and holding for averages


def trend(assets, lookback=12, gaps=gaps, cost=0.0, classes=None):
    """Long after a rise, short after a fall, each position at 40% volatility and at most five times the capital."""
    pnl = []
    for name, returns in assets.items():
        if classes and name not in classes:
            continue
        traded = (returns.ne(0) & returns.notna()).astype(float).rolling(36).sum().shift(1) >= 32
        signal = np.sign(np.log1p(returns).rolling(lookback).sum()).shift(1 + gaps[name])
        volatility = np.sqrt((returns ** 2).ewm(com=6, min_periods=12).mean()).shift(1) * np.sqrt(12)
        held = (signal * 0.40 / volatility).clip(-5, 5).where(traded & returns.notna())
        pnl.append(held * returns - (held.fillna(0).diff().abs() * cost).where(held.notna()))
    return pd.concat(pnl, axis=1).loc["1961-01":"2025-12"].mean(axis=1)


def per_year(x):
    x = x.dropna()
    return (1 + x).prod() ** (12 / len(x)) - 1


def sharpe(x):
    x = x.dropna()
    return x.mean() / x.std() * 12 ** 0.5


portfolio = trend(assets)

# Kenneth French's US stock market return above Treasury bills, and the bill rate, compounded to months
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1960-01-01", end_date="2025-12-31", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1961-01":"2025-12"]
market, bills = factors["Mkt-RF"], factors["RF"]


def yearly(x):
    return (1 + x).groupby(x.index.year).prod() - 1


years = pd.DataFrame({"Trend following": yearly(portfolio), "US stock market": yearly(market + bills)})
bad_years = years[years["US stock market"] < -0.10]
```
{% endcapture %}
{% include ft-chart.html id="tf-crisis" src="/assets/data/article-charts.json" label="Return of the trend-following portfolio above Treasury bills against the return of the US stock market in each calendar year, 1961 to 2025" code=code_crisis mcp="What were the time series momentum positions of SPY, TLT, GLD and FXY at the end of each month from July to December 2008?" %}

**In the nine years since 1961 in which US shares lost more than a tenth, the trend portfolio made money in eight, and gained about a fifth on average.** The one exception was 1962, when shares fell sharply in late spring. By the autumn of 2008 the portfolio was short every stock market and long gold and the yen. In 2022, when central banks raised rates faster than in decades, it was short every bond market and long the dollar.

Its best year was 1973, the year of the Arab oil embargo, when metal and crop prices rose almost across the board and the portfolio earned 65%.

It didn't work as well the other way round. In the years in which shares rose strongly, the trend portfolio usually made far less than they did, and its worst moments came at turning points. In 2009 shares turned up in March while the portfolio was still short, and in March 2020 the pandemic crash came so fast that it lost 22% in a single month, before the signal could change. Trend following helps in a fall that takes its time, and a sudden crash or a sharp recovery works against it.

## The Returns Faded After 2009

The data in that 2012 paper ends in December 2009. What happened after is the fairest test, since nobody could have fitted the rule to it:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

stocks = ["United States", "United Kingdom", "Japan", "Germany", "France", "Canada", "Switzerland", "Australia", "Netherlands", "Sweden", "Italy"]
bonds = ["United States", "Canada", "Germany", "United Kingdom", "France", "Switzerland", "Netherlands", "Australia", "Japan", "Italy"]
currencies = ["Japan", "United Kingdom", "Switzerland", "Canada", "Australia", "Germany", "Sweden", "Norway", "New Zealand"]
commodities = ["Crude oil WTI", "Crude oil Brent", "Natural gas US", "Gold", "Silver", "Platinum", "Copper", "Aluminum", "Zinc", "Nickel", "Lead",
               "Tin", "Maize", "Wheat US SRW", "Soybeans", "Soybean oil", "Sugar world", "Coffee Arabica", "Cocoa", "Cotton A Index", "Beef"]


def monthly(frame):
    frame = frame.astype(float)
    frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    return frame


def bond_return(rate):
    """Price change of a 10-year bond with a coupon equal to last month's yield."""
    coupon, half = rate.shift(1) / 2, rate / 2
    return coupon / half * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1


# monthly averages of share prices, 10-year yields and commodity prices, month-end exchange rates
shares = monthly(economics.get_share_prices(period="monthly", rounding=None))[stocks]
rates = monthly(economics.get_long_term_interest_rate(period="monthly", rounding=None))[bonds]
daily = economics.get_exchange_rates(period="daily", rounding=8).astype(float)[currencies]
daily.index = pd.PeriodIndex(daily.index.astype(str), freq="D")
month_end = daily.ffill().groupby(daily.index.asfreq("M")).last()
prices = monthly(economics.get_commodity_prices(commodity=commodities, rounding=None))[commodities]

fx = month_end.shift(1) / month_end - 1
fx.loc[:"1973-03"] = np.nan  # fixed exchange rates until March 1973
assets = {"Stocks": shares.pct_change(), "Bonds": rates.apply(bond_return), "Currencies": fx, "Commodities": prices.pct_change()}
months = pd.period_range("1955-01", "2025-12", freq="M")
assets = {k: v.reindex(months) for k, v in assets.items()}
gaps = {"Stocks": 1, "Bonds": 1, "Currencies": 0, "Commodities": 1}  # a month between signal and holding for averages


def trend(assets, lookback=12, gaps=gaps, cost=0.0, classes=None):
    """Long after a rise, short after a fall, each position at 40% volatility and at most five times the capital."""
    pnl = []
    for name, returns in assets.items():
        if classes and name not in classes:
            continue
        traded = (returns.ne(0) & returns.notna()).astype(float).rolling(36).sum().shift(1) >= 32
        signal = np.sign(np.log1p(returns).rolling(lookback).sum()).shift(1 + gaps[name])
        volatility = np.sqrt((returns ** 2).ewm(com=6, min_periods=12).mean()).shift(1) * np.sqrt(12)
        held = (signal * 0.40 / volatility).clip(-5, 5).where(traded & returns.notna())
        pnl.append(held * returns - (held.fillna(0).diff().abs() * cost).where(held.notna()))
    return pd.concat(pnl, axis=1).loc["1961-01":"2025-12"].mean(axis=1)


def per_year(x):
    x = x.dropna()
    return (1 + x).prod() ** (12 / len(x)) - 1


def sharpe(x):
    x = x.dropna()
    return x.mean() / x.std() * 12 ** 0.5


portfolio = trend(assets)

# Kenneth French's US stock market return above Treasury bills, and the bill rate, compounded to months
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1960-01-01", end_date="2025-12-31", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1961-01":"2025-12"]
market, bills = factors["Mkt-RF"], factors["RF"]

decades = pd.DataFrame({
    "Trend following": portfolio.groupby(portfolio.index.year // 10 * 10).apply(per_year),
    "US stock market": market.groupby(market.index.year // 10 * 10).apply(per_year),
})
classes = pd.DataFrame({
    "1961 to 2009": {k: sharpe(trend(assets, classes=[k]).loc[:"2009-12"]) for k in assets},
    "2010 to 2025": {k: sharpe(trend(assets, classes=[k]).loc["2010-01":]) for k in assets},
})

# the same rule on exchange-traded funds with the Toolkit's own time series momentum
funds = ["SPY", "EFA", "EWJ", "EWG", "EWU", "EWC", "EWA", "EEM", "IEF", "TLT", "TIP", "BWX",
         "GLD", "SLV", "USO", "UNG", "DBA", "DBB", "FXE", "FXY", "FXB", "FXC", "FXA", "FXF"]
fund_toolkit = Toolkit(funds, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
held = fund_toolkit.performance.get_time_series_momentum()
held.index = pd.PeriodIndex(held.index.astype(str), freq="M")
closes = fund_toolkit.get_historical_data(period="monthly")["Adj Close"][funds]
closes.index = pd.PeriodIndex(closes.index.astype(str), freq="M")
fund_excess = closes.pct_change().sub(factors["RF"].reindex(closes.index), axis=0)
fund_rule = (held[funds].clip(-5, 5).shift(1) * fund_excess).loc["2007-01":"2025-12"].mean(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="tf-periods" src="/assets/data/article-charts.json" label="Return per year of the trend-following portfolio and the US stock market above Treasury bills by decade, the Sharpe ratio of trend following per asset class before and after 2010, and the same rule on 24 exchange-traded funds from 2007 to 2025" code=code_periods mcp="What were the time series momentum positions of SPY, EFA, TLT, GLD, USO and FXE at the end of each year from 2007 to 2025?" %}

**From 1961 to 2009 the portfolio earned almost 12% a year above cash, and from 2010 to 2025 less than 1%.** That drop is too large to be chance, and the small return since 2010 could itself simply be chance.

Every decade before the 2010s earned well above cash, and the 2010s lost money, while US shares had one of their best decades. Trends in stock markets and currencies stopped paying altogether, and trends in bonds and commodities paid about half as much for the risk as before.

Real funds tell the same story. The same rule on 24 exchange-traded funds, which hold the real assets and pay the real costs of replacing futures contracts as they expire, made money in 2008 and 2022 and little in the years in between. From 2007 to 2025 it earned well under half of what US shares did.

The data can't tell why the trends faded. Interest rates near zero and central banks that stepped in quickly cut many trends short, and from 2022, when rates and inflation moved again, the portfolio did well again. Next to that, many more investors followed trends by then. That is my reading, and four years aren't enough to say the effect is back.

## Averaged Prices Flatter the Rule and Fees Take Most of It

The first trap is in the data itself. The World Bank's commodity prices and the OECD's share prices and bond yields are averages over each month, not prices on the last day. An average moves slowly, so this month's change partly repeats last month's, and a rule that buys what just rose seems to know what comes next. So I ran the rule with and without a month between the signal and the month held:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

stocks = ["United States", "United Kingdom", "Japan", "Germany", "France", "Canada", "Switzerland", "Australia", "Netherlands", "Sweden", "Italy"]
bonds = ["United States", "Canada", "Germany", "United Kingdom", "France", "Switzerland", "Netherlands", "Australia", "Japan", "Italy"]
currencies = ["Japan", "United Kingdom", "Switzerland", "Canada", "Australia", "Germany", "Sweden", "Norway", "New Zealand"]
commodities = ["Crude oil WTI", "Crude oil Brent", "Natural gas US", "Gold", "Silver", "Platinum", "Copper", "Aluminum", "Zinc", "Nickel", "Lead",
               "Tin", "Maize", "Wheat US SRW", "Soybeans", "Soybean oil", "Sugar world", "Coffee Arabica", "Cocoa", "Cotton A Index", "Beef"]


def monthly(frame):
    frame = frame.astype(float)
    frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    return frame


def bond_return(rate):
    """Price change of a 10-year bond with a coupon equal to last month's yield."""
    coupon, half = rate.shift(1) / 2, rate / 2
    return coupon / half * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1


# monthly averages of share prices, 10-year yields and commodity prices, month-end exchange rates
shares = monthly(economics.get_share_prices(period="monthly", rounding=None))[stocks]
rates = monthly(economics.get_long_term_interest_rate(period="monthly", rounding=None))[bonds]
daily = economics.get_exchange_rates(period="daily", rounding=8).astype(float)[currencies]
daily.index = pd.PeriodIndex(daily.index.astype(str), freq="D")
month_end = daily.ffill().groupby(daily.index.asfreq("M")).last()
prices = monthly(economics.get_commodity_prices(commodity=commodities, rounding=None))[commodities]

fx = month_end.shift(1) / month_end - 1
fx.loc[:"1973-03"] = np.nan  # fixed exchange rates until March 1973
assets = {"Stocks": shares.pct_change(), "Bonds": rates.apply(bond_return), "Currencies": fx, "Commodities": prices.pct_change()}
months = pd.period_range("1955-01", "2025-12", freq="M")
assets = {k: v.reindex(months) for k, v in assets.items()}
gaps = {"Stocks": 1, "Bonds": 1, "Currencies": 0, "Commodities": 1}  # a month between signal and holding for averages


def trend(assets, lookback=12, gaps=gaps, cost=0.0, classes=None):
    """Long after a rise, short after a fall, each position at 40% volatility and at most five times the capital."""
    pnl = []
    for name, returns in assets.items():
        if classes and name not in classes:
            continue
        traded = (returns.ne(0) & returns.notna()).astype(float).rolling(36).sum().shift(1) >= 32
        signal = np.sign(np.log1p(returns).rolling(lookback).sum()).shift(1 + gaps[name])
        volatility = np.sqrt((returns ** 2).ewm(com=6, min_periods=12).mean()).shift(1) * np.sqrt(12)
        held = (signal * 0.40 / volatility).clip(-5, 5).where(traded & returns.notna())
        pnl.append(held * returns - (held.fillna(0).diff().abs() * cost).where(held.notna()))
    return pd.concat(pnl, axis=1).loc["1961-01":"2025-12"].mean(axis=1)


def per_year(x):
    x = x.dropna()
    return (1 + x).prod() ** (12 / len(x)) - 1


def sharpe(x):
    x = x.dropna()
    return x.mean() / x.std() * 12 ** 0.5


portfolio = trend(assets)

# Kenneth French's US stock market return above Treasury bills, and the bill rate, compounded to months
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1960-01-01", end_date="2025-12-31", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1961-01":"2025-12"]
market, bills = factors["Mkt-RF"], factors["RF"]

# the lookback, with and without a month between signal and holding
no_gap = {k: 0 for k in gaps}
lookbacks = pd.DataFrame({
    "One month between signal and holding": {n: sharpe(trend(assets, lookback=n)) for n in (1, 3, 6, 12)},
    "Monthly averages used straight away": {n: sharpe(trend(assets, lookback=n, gaps=no_gap)) for n in (1, 3, 6, 12)},
})

# the cost of trading, as a share of the value of every position bought or sold
costs = pd.DataFrame({
    "1961 to 2025": {c: per_year(trend(assets, cost=c)) for c in (0, 0.001, 0.002, 0.003, 0.005)},
    "2010 to 2025": {c: per_year(trend(assets, cost=c).loc["2010-01":]) for c in (0, 0.001, 0.002, 0.003, 0.005)},
})
```
{% endcapture %}
{% include ft-chart.html id="tf-checks" src="/assets/data/article-charts.json" label="Sharpe ratio of the trend-following portfolio for lookbacks of one to twelve months, with and without a month between signal and holding, and its return per year above Treasury bills by the cost of trading, 1961 to 2025" code=code_checks mcp="What were the OECD long-term interest rates of the United States, Germany and Japan at the end of each year from 2019 to 2025?" %}

**Taken straight from the monthly averages, the rule would have earned more than 14% a year instead of about 9%.** That is why all results here leave a month between the signal and the month held, except for exchange rates, which are closing prices. Any test of a trend rule on past monthly averages deserves the same check.

The second trap is cost. The portfolio traded a lot, about eight times the capital in each market every year, so a cost of 0.5% per trade takes away more than half of the return. From 2010, even a cost of 0.1% per trade was enough to turn it into a loss. Then there are fees. Funds that follow trends have usually charged 2% of the money invested a year and 20% of the profits, the fee Brian Hurst, Ooi and Pedersen assume in [A Century of Evidence on Trend-Following Investing](https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing){:target="_blank"}. With those fees the portfolio earned about 5% a year since 1961, less than US shares, and lost money from 2010.

The third trap is leaning on a single episode. Without 1973 and 1974 the return falls to just under 8% a year, still above shares. Trends measured over fewer than twelve months were weaker, but all of them made money.

## What This Means for a Portfolio Hedge

I would treat trend following as a hedge, something that makes money when the rest of a portfolio loses, but one that needs time. I wouldn't count on much return from it. Over 65 years it earned more than shares for less risk and made money in eight of the nine worst years for shares. But after fees it lost money for the sixteen years from 2010, and in that time nobody could tell a broken strategy from a long dry spell.

As a hedge, it is the timing of its returns that counts. It paid in falls that took months, like the oil crisis, the end of the dot-com bubble, 2008 and the rate rises of 2022. It didn't pay in a crash of a few weeks, and it lost in the rebounds after. Someone who adds it to a portfolio of shares and bonds should plan for that, with scenarios that hold a long stretch of small losses next to the gains in a crisis.

What I would watch is whether the gains of 2022 to 2025 hold up in a period without large moves in rates or inflation. If they do, the 2010s were a long dry spell. If they don't, I would assume the market has learned the rule.

### Data and method

**Source:** monthly share price indices and 10-year government bond yields from the OECD, daily exchange rates against the US dollar from the Bank for International Settlements, and monthly commodity prices from the World Bank's Pink Sheet. The return of the US stock market and of one-month Treasury bills comes from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, and the fund prices from Yahoo Finance. All data runs to 31 December 2025.

**How the series is built:** stock markets are price indices in local currency without dividends, bonds are the price change of a 10-year bond calculated from its yield, currencies are the month-end change against the dollar, and commodities are spot prices. All four leave out the interest of the futures and forwards a trend follower would hold, and commodity spot prices leave out the cost or gain of rolling futures. The Deutsche Mark becomes the euro in 1999. Every asset joins once its price moved in at least 32 of the 36 months before, which keeps out prices that were fixed or set by producers. Currencies are counted from April 1973, after the dollar floated, and join at the end of 1975. Gold joins at the end of 1974 and oil in the early 1980s.

**What I did to it:** the signal is the sign of the past twelve months' change, with a month between the signal and the month held for the series that are monthly averages. Each position is sized to 40% volatility a year, as in the paper, using an exponentially weighted volatility of past monthly returns with a centre of mass of six months, and no position is larger than five times the capital. The portfolio is the average over all assets traded in a month: 12 in 1961, 41 in 1980 and 50 or 51 from the 1990s. Without the limit on positions the return is 10.5% a year with a Sharpe ratio of 0.80. When I say that a difference is too large to be chance its t-value is above 2, and the values are in the notes of the charts.

**Limits:** returns are before taxes, and before costs and fees unless said otherwise. Price indices without dividends make long positions in shares look worse and short ones better, and the bond return leaves out the coupon above the short-term rate. The portfolio holds only 12 assets in the early 1960s, so those years rest on a few markets.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has [time series momentum](/projects/financetoolkit/docs/performance/time-series-momentum) as a function. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Tobias Moskowitz, Yao Hua Ooi and Lasse Heje Pedersen, [Time Series Momentum](https://ideas.repec.org/a/eee/jfinec/v104y2012i2p228-250.html){:target="_blank"} (Journal of Financial Economics, 2012), the paper that defined the rule. Brian Hurst, Yao Hua Ooi and Lasse Heje Pedersen, [A Century of Evidence on Trend-Following Investing](https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing){:target="_blank"} (Journal of Portfolio Management, 2017), the same rule on 67 markets from 1880, with costs and fees. The [momentum factor and its 2009 crash](/articles/momentum-crash-2009), on the other kind of momentum, which compares stocks with each other.

{% include ft-charts-script.html %}

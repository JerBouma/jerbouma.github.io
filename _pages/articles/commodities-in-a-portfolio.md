---
title: "Commodities in a 60/40 Portfolio: Diversifier or Drag?"
seo_title: "Commodities in a Portfolio: Diversification Tested, 1960 to 2025"
date: 2038-03-02 15:00:00 +0100
last_modified_at: 2038-03-02
permalink: /articles/commodities-in-a-portfolio
excerpt: "From 1960 to 2025 a fifth in a broad commodity basket made a US portfolio of shares and bonds calmer and softened most of its worst years. With the commodity funds of 2007 to 2025, the same fifth lowered the return."
description: "Commodities in a portfolio tested: a fifth in a commodity basket made US 60/40 calmer from 1960 to 2025, but commodity funds cut its return after 2006."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Commodities have long been offered to pension funds as the asset that moves when shares and bonds don't. I wanted to know how much a slice of them did for a portfolio, and how much of that an investor could actually get."
key_points:
  - "From 1960 to 2025 a fifth in a broad commodity basket lowered the swings of a US 60/40 portfolio from 8.2% to 7.1% a year, and made the loss smaller in 9 of its 12 worst years."
  - "From 2005 to 2025 the basket moved far more with shares than before, and the drop in the swings of 60/40 shrank from about a sixth to about a twentieth."
  - "With the funds an investor could buy, a fifth in GSG lowered the return of 60/40 after inflation from 5.4% to 3.6% a year from 2007 to 2025, without making it calmer."
cover:
  image: /assets/images/articles/commodities-in-a-portfolio/cover.jpg
  alt: "Colour print of the New Orleans levee in the 1880s, with steamboats smoking along the river and the quay covered in cotton bales, barrels, sacks and timber, with carts and workers between them."
  credit: "The Levee, New Orleans, chromolithograph by Currier & Ives after William A. Walker, 1884, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_levee-New_Orleans_LCCN2002708517.jpg"
  position: "50% 60%"
  creator: "Currier & Ives, after William Aiken Walker"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1973 a US portfolio of 60% shares and 40% government bonds lost 16% after inflation. A broad basket of commodities gained about two thirds after inflation that year, the year of the Arab oil embargo.

So does a slice of commodities make a portfolio of shares and bonds safer? Over the 66 years from 1960 to 2025 it mostly did. A fifth in a broad commodity basket made the classic 60/40 portfolio swing about a seventh less, and in 9 of its 12 worst years it made the loss smaller. Two things took much of that away. From the financial crisis of 2008 the basket moved far more with shares, and the commodity funds an investor could buy lost so much on rolling their futures, and swung so much, that a fifth in them lowered the portfolio's return without making it calmer.

This matters for anyone who sets a strategic allocation, because a commodity weight is usually justified with long histories of price indices, while the investor holds a fund. I use Robert Shiller's US stock and bond data, the World Bank's monthly commodity prices and Treasury bill rates from 1960 to 2025, and the prices of two commodity funds from 2007. [What commodity funds earned on their own](/articles/commodities-long-term-returns) and [the same test with gold](/articles/gold-allocation-portfolio) are in separate articles.

## A Fifth in Commodities Made 60/40 Calmer

The case for commodities in a portfolio is old. Zvi Bodie and Victor Rosansky looked at commodity futures from 1950 to 1976 in [Risk and Return in Commodity Futures](https://rpc.cfainstitute.org/research/financial-analysts-journal/1980/risk-and-return-in-commodity-futures){:target="_blank"}. They found that "the futures tended to do well in years when the stocks were doing badly, and vice versa", and that an investor who moved from all stocks to 60% stocks and 40% futures "could have reduced his return variability by one-third without sacrificing any of his return." Gary Gorton and Geert Rouwenhorst made the same case again in 2004 with [data from 1959 onwards](https://www.nber.org/papers/w10595.pdf){:target="_blank"}.

I test it on a basket of the 22 commodities that the World Bank prices every month since 1960, from oil and copper to coffee and gold, in equal amounts. An investor in futures keeps the money behind the contracts in Treasury bills, so the basket also earns the bill rate. What it leaves out is the cost or gain of rolling the contracts, which comes later. Volatility is the usual size of the swings in a year, and the worst fall is the largest drop from a high to a later low. Each step up to a fifth in commodities made both smaller:

{% capture code_mix %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# US shares, ten-year bonds and consumer prices from Robert Shiller, commodity prices from the World Bank
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float).loc["1960-01":"2025-12"]
prices = economics.get_commodity_prices(rounding=None).astype(float).loc["1960-01":"2025-12"]
shiller.index, prices.index = shiller.index.astype(str), prices.index.astype(str)

# the 22 commodities with futures contracts that the World Bank prices in every month since 1960
basket = [
    "Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
    "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel",
    "Zinc", "Gold", "Platinum", "Silver",
]
prices = prices[basket]

# the three-month Treasury bill rate at the end of each month
toolkit = Toolkit(["^IRX"], start_date="1960-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
bill_rate = toolkit.get_historical_data(period="daily")["Adj Close"]
bill_rate.index = bill_rate.index.astype(str)
bill_rate = bill_rate.groupby(bill_rate.index.str[:7]).last()


def equal_weights_every_december(prices):
    """The value of a basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


cpi, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * cpi).pct_change()

# a ten-year bond bought at par every month and sold a month later at the new yield
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

# commodity prices plus the interest on the cash behind a futures position, before the roll
bills = bill_rate.shift(1) / 100 / 12
commodities = equal_weights_every_december(prices).pct_change() + bills

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "commodities": commodities, "inflation": cpi.pct_change()})
returns = returns.loc["1960-02":"2025-12"]


def portfolio(returns, share_in_commodities):
    """60/40 with a share in commodities taken from both, restored every month, after inflation."""
    mix = (1 - share_in_commodities) * (0.6 * returns["shares"] + 0.4 * returns["bonds"]) + share_in_commodities * returns["commodities"]
    return (1 + mix) / (1 + returns["inflation"]) - 1


def per_year(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


def worst_fall(r):
    wealth = (1 + r).cumprod()
    return (wealth / wealth.cummax() - 1).min()

mixes = pd.DataFrame({f"{s:.0%} commodities": portfolio(returns, s) for s in (0, 0.05, 0.10, 0.15, 0.20)})
table = pd.DataFrame({
    "Return": mixes.apply(per_year),
    "Volatility": mixes.std() * 12**0.5,
    "Worst fall": mixes.apply(worst_fall),
})
correlation = returns[["shares", "bonds", "commodities"]].corr()
```
{% endcapture %}
{% include ft-chart.html id="cip-mix" src="/assets/data/article-charts.json" label="Return, volatility and worst fall after inflation of a US 60/40 portfolio with 0% to 20% in a commodity basket, February 1960 to December 2025" code=code_mix mcp="Using Robert Shiller's US stock market data, the World Bank commodity prices of crude oil, copper, maize and gold, and the three-month Treasury bill rate (^IRX), what were the real total return price, the long interest rate, the consumer price index, the commodity prices and the bill rate in December of every year from 1960 to 2025?" %}

**With a fifth in commodities the portfolio swung about a seventh less, and its worst fall after inflation was 27% instead of 37%.** That is what diversification predicts. From month to month the basket moved only a little with shares and slightly against bonds, so a large part of its swings cancelled out against those of the rest of the portfolio.

The return is the weaker part of the result. With the bill interest the portfolio earned about half a percentage point a year more with a fifth in commodities. With prices alone, as if the cash earned nothing, it earned about a third of a point less. The risk came down by the same amount in both cases, but whether commodities added to the return depended on what an investor earned beyond the price.

## Commodities Softened Most of the Worst Years, but Not 2008

The years that matter most for an allocation are the bad ones. In 12 of the 66 years the 60/40 portfolio lost more than 5% after inflation, and in most of them commodities made the loss smaller:

{% capture code_years %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# US shares, ten-year bonds and consumer prices from Robert Shiller, commodity prices from the World Bank
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float).loc["1960-01":"2025-12"]
prices = economics.get_commodity_prices(rounding=None).astype(float).loc["1960-01":"2025-12"]
shiller.index, prices.index = shiller.index.astype(str), prices.index.astype(str)

# the 22 commodities with futures contracts that the World Bank prices in every month since 1960
basket = [
    "Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
    "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel",
    "Zinc", "Gold", "Platinum", "Silver",
]
prices = prices[basket]

# the three-month Treasury bill rate at the end of each month
toolkit = Toolkit(["^IRX"], start_date="1960-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
bill_rate = toolkit.get_historical_data(period="daily")["Adj Close"]
bill_rate.index = bill_rate.index.astype(str)
bill_rate = bill_rate.groupby(bill_rate.index.str[:7]).last()


def equal_weights_every_december(prices):
    """The value of a basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


cpi, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * cpi).pct_change()

# a ten-year bond bought at par every month and sold a month later at the new yield
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

# commodity prices plus the interest on the cash behind a futures position, before the roll
bills = bill_rate.shift(1) / 100 / 12
commodities = equal_weights_every_december(prices).pct_change() + bills

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "commodities": commodities, "inflation": cpi.pct_change()})
returns = returns.loc["1960-02":"2025-12"]


def portfolio(returns, share_in_commodities):
    """60/40 with a share in commodities taken from both, restored every month, after inflation."""
    mix = (1 - share_in_commodities) * (0.6 * returns["shares"] + 0.4 * returns["bonds"]) + share_in_commodities * returns["commodities"]
    return (1 + mix) / (1 + returns["inflation"]) - 1


def per_year(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


def worst_fall(r):
    wealth = (1 + r).cumprod()
    return (wealth / wealth.cummax() - 1).min()

mixes = pd.DataFrame({"60/40": portfolio(returns, 0), "20% commodities": portfolio(returns, 0.20)})

# calendar years in which 60/40 lost more than 5% after inflation
years = (1 + mixes).groupby(mixes.index.str[:4]).prod() - 1
worst_years = years[years["60/40"] < -0.05]
smaller_loss = (worst_years["20% commodities"] > worst_years["60/40"]).sum()
```
{% endcapture %}
{% include ft-chart.html id="cip-years" src="/assets/data/article-charts.json" label="Calendar-year returns after inflation of a US 60/40 portfolio with and without a fifth in commodities, in the years in which 60/40 lost more than 5%, 1960 to 2025" code=code_years mcp="Using Robert Shiller's US stock market data and the World Bank commodity prices of crude oil, copper, maize, sugar and gold, how did US shares and these commodity prices change after inflation in 1969, 1973, 1974, 2002, 2008 and 2022?" %}

**In 9 of the 12 worst years a fifth in commodities made the loss smaller, and across all 12 the loss was about 4 percentage points smaller on average.** The largest help came in 1973 and 1974, when the oil price quadrupled and inflation pushed shares and bonds down together. It also helped in years without such a shock, such as 1987, the year of the October stock market crash, and in 2022, when US inflation reached its highest level in four decades and the basket held its value while shares and bonds both fell.

The years in which it didn't help say as much. In 2008, in the financial crisis after the collapse of Lehman Brothers, the basket fell about a quarter after inflation and the portfolio with commodities lost slightly more than the one without.

## After 2008 Commodities Moved More With Shares

Diversification depends on the correlation, a number from -1 to 1 that says how closely two returns move together: 0 means no relation and 1 means the same moves. Over five-year windows the correlation of the basket with US shares swung around zero for more than four decades, and then jumped in the financial crisis:

{% capture code_corr %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# US shares, ten-year bonds and consumer prices from Robert Shiller, commodity prices from the World Bank
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float).loc["1960-01":"2025-12"]
prices = economics.get_commodity_prices(rounding=None).astype(float).loc["1960-01":"2025-12"]
shiller.index, prices.index = shiller.index.astype(str), prices.index.astype(str)

# the 22 commodities with futures contracts that the World Bank prices in every month since 1960
basket = [
    "Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
    "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel",
    "Zinc", "Gold", "Platinum", "Silver",
]
prices = prices[basket]

# the three-month Treasury bill rate at the end of each month
toolkit = Toolkit(["^IRX"], start_date="1960-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
bill_rate = toolkit.get_historical_data(period="daily")["Adj Close"]
bill_rate.index = bill_rate.index.astype(str)
bill_rate = bill_rate.groupby(bill_rate.index.str[:7]).last()


def equal_weights_every_december(prices):
    """The value of a basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


cpi, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * cpi).pct_change()

# a ten-year bond bought at par every month and sold a month later at the new yield
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

# commodity prices plus the interest on the cash behind a futures position, before the roll
bills = bill_rate.shift(1) / 100 / 12
commodities = equal_weights_every_december(prices).pct_change() + bills

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "commodities": commodities, "inflation": cpi.pct_change()})
returns = returns.loc["1960-02":"2025-12"]


def portfolio(returns, share_in_commodities):
    """60/40 with a share in commodities taken from both, restored every month, after inflation."""
    mix = (1 - share_in_commodities) * (0.6 * returns["shares"] + 0.4 * returns["bonds"]) + share_in_commodities * returns["commodities"]
    return (1 + mix) / (1 + returns["inflation"]) - 1


def per_year(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


def worst_fall(r):
    wealth = (1 + r).cumprod()
    return (wealth / wealth.cummax() - 1).min()

# the correlation over the past five years
correlation = returns["shares"].apply(np.log1p).rolling(60).corr(returns["commodities"].apply(np.log1p)).dropna()

# volatility with and without a fifth in commodities, before and after 2004
volatility = pd.DataFrame({
    name: {"60/40": portfolio(part, 0).std() * 12**0.5, "20% commodities": portfolio(part, 0.20).std() * 12**0.5}
    for name, part in (("1960 to 2004", returns.loc[:"2004-12"]), ("2005 to 2025", returns.loc["2005-01":]))
}).T
before_and_after = returns.loc[:"2004-12", "shares"].corr(returns.loc[:"2004-12", "commodities"]), returns.loc["2005-01":, "shares"].corr(returns.loc["2005-01":, "commodities"])
```
{% endcapture %}
{% include ft-chart.html id="cip-corr" src="/assets/data/article-charts.json" label="Five-year correlation of a commodity basket with US shares, 1965 to 2025, and the volatility of 60/40 with and without commodities before and after 2004" code=code_corr mcp="Using Robert Shiller's US stock market data and the World Bank commodity prices of crude oil, copper, maize and gold, what was the yearly change in US share prices and in these commodity prices from 1990 to 2025?" %}

**The correlation was about zero from 1960 to 2004 and about 0.4 from 2005 to 2025, and the drop in the swings of 60/40 shrank from about a sixth to about a twentieth.** The rise is too large to be chance. It came with the crisis of 2008, when commodities and shares fell together, but it didn't end there: from 2010 to 2025 the correlation was still about 0.4. By the end of 2025 the five-year figure was back at about 0.2, within its range before 2008.

The data shows when the correlation rose, not why. One possible reason is that far more money was held in commodity index funds in those years, which could tie commodities more closely to other markets, but that is not something these data can test.

## The Funds Cost Return Without Making It Calmer

The basket isn't something an investor could buy. Funds hold futures and have to replace each contract before it expires, and when the next contract costs more, every roll loses money. Two large US commodity funds are GSG, which follows the energy-heavy S&P GSCI, and DBC, which holds 14 commodities. With their prices, and with funds for the shares and bonds as well, the picture from 2007 to 2025 turns around:

{% capture code_funds %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

# an S&P 500 fund, a fund of seven- to ten-year Treasuries and two commodity funds, at the end of each month
toolkit = Toolkit(["SPY", "IEF", "GSG", "DBC"], start_date="2006-06-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
daily = toolkit.get_historical_data(period="daily")["Adj Close"]
daily.index = daily.index.astype(str)
monthly = daily.groupby(daily.index.str[:7]).last().loc["2006-12":"2025-12"].pct_change().iloc[1:]

# US consumer prices from Robert Shiller
economics = Economics(start_date="2006-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
shiller.index = shiller.index.astype(str)
inflation = shiller["Consumer Price Index"].pct_change().loc[monthly.index]


def portfolio(fund, share):
    """60/40 of SPY and IEF with a share in a commodity fund, restored every month, after inflation."""
    mix = (1 - share) * (0.6 * monthly["SPY"] + 0.4 * monthly["IEF"]) + share * monthly[fund]
    return (1 + mix) / (1 + inflation) - 1


def worst_fall(r):
    wealth = (1 + r).cumprod()
    return (wealth / wealth.cummax() - 1).min()


mixes = {
    "60/40": portfolio("GSG", 0), "10% GSG": portfolio("GSG", 0.10), "20% GSG": portfolio("GSG", 0.20),
    "10% DBC": portfolio("DBC", 0.10), "20% DBC": portfolio("DBC", 0.20),
}
table = pd.DataFrame({
    name: {"Return": (1 + r).prod() ** (12 / len(r)) - 1, "Volatility": r.std() * 12**0.5, "Worst fall": worst_fall(r)}
    for name, r in mixes.items()
}).T
correlation = monthly.corr()
```
{% endcapture %}
{% include ft-chart.html id="cip-funds" src="/assets/data/article-charts.json" label="Return, volatility and worst fall after inflation of a 60/40 portfolio of SPY and IEF with 0% to 20% in the commodity funds GSG or DBC, January 2007 to December 2025" code=code_funds mcp="What were the yearly returns of GSG, DBC, SPY and IEF from 2007 to 2025, using their adjusted closing prices?" %}

**A fifth in GSG lowered the return of 60/40 after inflation from 5.4% to 3.6% a year, and the portfolio swung slightly more instead of less.** DBC did less damage, and it made the portfolio only a little calmer with a tenth and not at all with a fifth. On its own GSG lost about 5% a year after inflation over these 19 years, and at its worst it was 90% below its high. Why the roll cost so much is in [the article on commodity returns](/articles/commodities-long-term-returns). Over the same years the basket of prices with interest still made the portfolio a little calmer, at about the same return, so the difference lies in what the funds held and how they rolled it.

This doesn't contradict diversification. A fund that swings more than twice as much as the portfolio and has a correlation of about 0.5 with shares adds more risk of its own than it spreads. Diversification lowers risk when the new asset moves on its own, and after 2006 these funds didn't do that enough to make up for their own swings.

## Where It Misleads: Two Years and the Weights

The smaller worst fall rests on one episode. Without 1973 and 1974, the worst fall of 60/40 was 28% and with a fifth in commodities 27%, so nearly all of the improvement in the headline came from those two years. The lower swings held without them: a fifth in commodities still cut volatility by about a seventh. Over calendar years, which no monthly average smooths, the yearly returns also swung about a sixth less with a fifth in commodities.

The weights in the basket matter as well. The S&P GSCI holds commodities in proportion to world production, which makes it mostly oil and gas. From 1984, when its data starts, a fifth in that index made 60/40 calmer too, but less than the equal basket did, and its worst fall became deeper instead of shallower:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# US shares, ten-year bonds and consumer prices from Robert Shiller, commodity prices from the World Bank
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float).loc["1960-01":"2025-12"]
prices = economics.get_commodity_prices(rounding=None).astype(float).loc["1960-01":"2025-12"]
shiller.index, prices.index = shiller.index.astype(str), prices.index.astype(str)

# the 22 commodities with futures contracts that the World Bank prices in every month since 1960
basket = [
    "Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
    "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel",
    "Zinc", "Gold", "Platinum", "Silver",
]
prices = prices[basket]

# the three-month Treasury bill rate at the end of each month
toolkit = Toolkit(["^IRX"], start_date="1960-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
bill_rate = toolkit.get_historical_data(period="daily")["Adj Close"]
bill_rate.index = bill_rate.index.astype(str)
bill_rate = bill_rate.groupby(bill_rate.index.str[:7]).last()


def equal_weights_every_december(prices):
    """The value of a basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


cpi, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * cpi).pct_change()

# a ten-year bond bought at par every month and sold a month later at the new yield
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

# commodity prices plus the interest on the cash behind a futures position, before the roll
bills = bill_rate.shift(1) / 100 / 12
commodities = equal_weights_every_december(prices).pct_change() + bills

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "commodities": commodities, "inflation": cpi.pct_change()})
returns = returns.loc["1960-02":"2025-12"]


def portfolio(returns, share_in_commodities):
    """60/40 with a share in commodities taken from both, restored every month, after inflation."""
    mix = (1 - share_in_commodities) * (0.6 * returns["shares"] + 0.4 * returns["bonds"]) + share_in_commodities * returns["commodities"]
    return (1 + mix) / (1 + returns["inflation"]) - 1


def per_year(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


def worst_fall(r):
    wealth = (1 + r).cumprod()
    return (wealth / wealth.cummax() - 1).min()

# the S&P GSCI, averaged over each month like the World Bank prices, plus bill interest
toolkit = Toolkit(["^SPGSCI"], start_date="1984-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
gsci = toolkit.get_historical_data(period="daily")["Adj Close"]
gsci.index = gsci.index.astype(str)
gsci = gsci.groupby(gsci.index.str[:7]).mean().pct_change() + bills

mixes = pd.DataFrame({f"{s:.0%} commodities": portfolio(returns, s) for s in (0, 0.10, 0.20)})

# without 1973 and 1974, and over calendar years
without = returns[~returns.index.str[:4].isin(["1973", "1974"])]
without_two_years = {s: (portfolio(without, s).std() * 12**0.5, worst_fall(portfolio(without, s))) for s in (0, 0.10, 0.20)}
calendar_years = ((1 + mixes.loc["1961":]).groupby(mixes.loc["1961":].index.str[:4]).prod() - 1).std()

# equal weights against the energy-heavy index, from February 1984
since_1984 = returns.loc["1984-02":].copy()
energy_heavy = since_1984.assign(commodities=gsci.loc["1984-02":"2025-12"])
weighting = pd.DataFrame({
    name: {"Return": per_year(r), "Volatility": r.std() * 12**0.5, "Worst fall": worst_fall(r)}
    for name, r in (("60/40", portfolio(since_1984, 0)), ("Equal weights", portfolio(since_1984, 0.20)), ("Energy-heavy index", portfolio(energy_heavy, 0.20)))
}).T
```
{% endcapture %}
{% include ft-chart.html id="cip-checks" src="/assets/data/article-charts.json" label="Volatility of 60/40 with and without commodities over all years, without 1973 and 1974 and over calendar years, and a fifth in an equally weighted basket against the S&P GSCI from 1984" code=code_checks mcp="Using the World Bank commodity prices and Robert Shiller's US stock market data, what were the prices of crude oil, natural gas, copper, maize and gold, the real total return price of US shares and the S&P GSCI (^SPGSCI) in December of every year from 1984 to 2025?" %}

**With the energy-heavy index the worst fall of the portfolio was about 31% instead of 28%, because oil fell with shares in 2008.** So a result for a broad, equal basket says little about an index that is mostly energy, and GSG follows that index.

## What This Means for a Strategic Allocation

The textbook point holds in these data. An asset that moves largely on its own makes a portfolio calmer, even when it swings a lot by itself, and a broad commodity basket did that for a US 60/40 portfolio over 66 years. The largest help came in 1973 and 1974, when inflation hurt shares and bonds together, and there was none in 2008, when commodities fell with shares.

Whether an investor gets that benefit depends on two things. One is the correlation with shares, which was about zero from 1960 to 2004 and about 0.4 from 2005 to 2025, so a weight set on the older data assumes more diversification than the later years gave. The other is what the investor actually holds. The price of a broad basket is not the return of a fund that rolls energy futures, and from 2007 to 2025 that difference turned a diversifier into a drag on the return.

I would judge a commodity allocation on the fund's own history, after its roll and fees, and on its correlation with shares over the last ten years and more, and test the portfolio in a year like 1973 as well as one like 2008. A long price index makes the case for commodities look stronger than the funds that were available to invest in.

### Data and method

**Source:** monthly US share prices with dividends, ten-year US government bond yields and consumer prices from [Robert Shiller's US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}; monthly prices of 22 commodities from the World Bank's [Commodity Price Data (The Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}; the three-month Treasury bill rate (^IRX), the S&P GSCI and daily prices of SPY, IEF, GSG and DBC from Yahoo Finance, February 1960 to December 2025 (the S&P GSCI from January 1984, the funds from December 2006).

**How the series is built:** shares are the S&P 500 and its predecessors with dividends reinvested. Bonds are a ten-year US government bond bought at par every month at last month's yield and sold a month later at the new yield. The commodity basket holds 22 World Bank prices in equal amounts and goes back to equal weights every December, the same basket as in the article on commodity returns. Beef stands in for cattle and oranges for orange juice. It earns the bill rate of the end of the previous month on top of its price change. The fund prices include distributions and are after the funds' fees.

**What I did to it:** each portfolio holds shares and bonds in a ratio of 60 to 40 with the share in commodities taken from both in that ratio, and goes back to its weights every month. Returns are after US consumer price inflation. Volatility is the standard deviation of monthly returns times the square root of twelve, and the worst fall is the largest drop from a high to a later low. The correlation is that of monthly log returns over five-year windows. The fund comparison uses month-end prices for every leg, the rest monthly averages, so the two sets of numbers are not compared with each other. The S&P GSCI is averaged over each month to match the World Bank prices.

**Limits:** the basket and the S&P GSCI are prices with interest and leave out the result of rolling futures, which was positive for much of the time before 2004 and negative for most of the years after it. Shiller's data and the World Bank prices are monthly averages, which smooth the swings, and the calendar-year check is there for that reason. Returns are before costs and taxes, except for the funds. Restoring the weights every month is more often than most investors rebalance. The data covers one investor in dollars.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the [Shiller data](/projects/financetoolkit/docs/economics/shiller-stock-market-data) and the [World Bank commodity prices](/projects/financetoolkit/docs/economics/commodity-prices) used here. The Python button on each chart shows the code that rebuilds it, and the MCP button a question that fetches the main series behind it.

**Further reading:** Zvi Bodie and Victor I. Rosansky, [Risk and Return in Commodity Futures](https://rpc.cfainstitute.org/research/financial-analysts-journal/1980/risk-and-return-in-commodity-futures){:target="_blank"} (Financial Analysts Journal, 1980). Gary Gorton and K. Geert Rouwenhorst, [Facts and Fantasies about Commodity Futures](https://www.nber.org/papers/w10595.pdf){:target="_blank"} (NBER Working Paper 10595, 2004). Claude B. Erb and Campbell R. Harvey, [The Strategic and Tactical Value of Commodity Futures](https://people.duke.edu/~charvey/Research/Published_Papers/P91_The_strategic_and.pdf){:target="_blank"} (Financial Analysts Journal, 2006).

{% include ft-charts-script.html %}

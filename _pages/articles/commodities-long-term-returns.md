---
title: "Commodity Returns: Prices Rose 26%, the Fund Lost 42%"
seo_title: "Commodities: Long-Term Returns, Spot Prices and Roll Yield"
date: 2029-03-27 15:00:00 +0200
last_modified_at: 2027-08-05
permalink: /articles/commodities-long-term-returns
excerpt: "The futures prices in the S&P GSCI rose 26% from the end of 2006 to the end of 2025. The fund that follows the index lost 42%, because replacing expiring contracts cost more than the price rise and the interest brought in."
description: "Long-term commodity returns tested: S&P GSCI futures prices rose 26% from 2006 to 2025 while the fund tracking it lost 42%, because rolling the futures cost money."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Commodities became an asset class on the strength of research into 45 years of futures returns. An investor who bought in after that research came out got the price rise and still lost money."
key_points:
  - "From the end of 2006 to the end of 2025 the futures prices in the S&P GSCI rose 26%, and the fund that follows the index lost 42%."
  - "The difference is the roll, the cost of replacing contracts before they expire. It added to the return in earlier decades and cost about 5% a year in these years."
  - "Commodity prices beat inflation when it was high and rising, and lost when it was high and falling. In the 2008 crisis the fund fell as far as US shares."
cover:
  image: /assets/images/articles/commodities-long-term-returns/cover.jpg
  alt: "Painting of rows of workers carrying baskets of coal on their heads over narrow planks between barges and the bank of the Seine."
  credit: "The Coalmen, Claude Monet, 1875, public domain (Google Arts & Culture via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Claude_Monet_-_The_Coalmen_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "Claude Monet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The S&P GSCI, an index of commodity futures prices, stood 26% higher at the end of 2025 than at the end of 2006. The iShares fund that follows the index lost 42% over the same 19 years, even with the interest on its cash included.

Do commodities pay a return of their own? Studies that go back a century or more say they do: over the long run, futures earned more than cash. Over these 19 years they didn't. A futures contract, which fixes today the price of a later delivery, expires and has to be replaced, and replacing contracts cost more than the price rise and the interest brought in. That matters for anyone who buys commodities on a price forecast, since the forecast can be right and the position can still lose money.

I use the World Bank's prices of 22 commodities from 1960 to 2025, and the prices of commodity funds and futures from the end of 2006. The fund part covers one broad index and a few funds over one period, so it shows how much replacing contracts can cost and not what commodities will always earn.

## The Typical Commodity Didn't Keep Up With Inflation

The price comes first, measured against US consumer prices from 1960 onwards:

{% capture code_spot %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

commodities = [
    "Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
    "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel",
    "Zinc", "Gold", "Platinum", "Silver",
]
spot = economics.get_commodity_prices(commodity=commodities, rounding=6)[commodities].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)
spot.index, shiller.index = spot.index.astype(str), shiller.index.astype(str)
prices = shiller["Consumer Price Index"].loc["1960-01":"2025-12"]

# price change after inflation per year, January 1960 to December 2025
real = spot.div(prices, axis=0)
years = 65 + 11 / 12
per_commodity = ((real.loc["2025-12"] / real.loc["1960-01"]) ** (1 / years) - 1).sort_values(ascending=False)
median, above_inflation = per_commodity.median(), (per_commodity > 0).sum()

# a basket that goes back to equal weights every December
dates = ["1960-01"] + [month for month in spot.index if month.endswith("-12")]
value, basket = 1.0, {"1960-01": 1.0}
for start, end in zip(dates[:-1], dates[1:]):
    year = (spot.loc[start:end] / spot.loc[start]).mean(axis=1) * value
    basket.update(year.to_dict())
    value = year.iloc[-1]

# $1 after inflation
wealth = pd.DataFrame({
    "Shares": shiller["Real Total Return Price"].loc["1960-01":"2025-12"],
    "Basket, rebalanced": pd.Series(basket) / prices,
    "Basket, untouched": (spot / spot.iloc[0]).mean(axis=1) / prices,
})
wealth = wealth / wealth.iloc[0]
per_year = wealth.iloc[-1] ** (1 / years) - 1
```
{% endcapture %}
{% include ft-chart.html id="cas-spot" src="/assets/data/article-charts.json" label="Yearly price change after inflation of 22 commodities, 1960 to 2025, and a basket of them against US shares" code=code_spot mcp="Using the World Bank commodity prices deflated with United States consumer prices and an end date of 31 December 2025, what were the prices of gold, crude oil, copper, maize, wheat and cotton in January 1960 and in December 2025?" %}

**The typical commodity did slightly worse than inflation, and only 8 of the 22 beat it.** Gold and silver did best and most crops did worst, with cotton losing about 2% a year after inflation. My reading is that better seeds and machines made these crops cheaper to grow, which is good for buyers and bad for anyone who holds them.

A basket of all 22 that goes back to equal weights every December did better than the typical commodity, with almost 3% a year after inflation. Most of that came from selling what had gone up and buying what had gone down, which I come back to below. Shares made 6.6% a year with dividends.

Hardly any investor earned these returns, though. Storing wheat or copper costs money and takes a lot of space, so investors buy futures contracts instead, and those give a different result.

## Between the Price and the Return Sits the Roll

A futures contract fixes a price for delivery in a certain month. An investor who doesn't want the oil sells the contract before that month and buys a later one, which is called the roll. When the later contract costs more than the one sold, the same money buys fewer barrels and the position loses. When it costs less, the position gains.

The case for commodities as an asset class rests on research from the years just before 2006. Gary Gorton and Geert Rouwenhorst built an index of futures from 1959 to 2004 and found [a premium of about 5% a year over Treasury bills](https://www.nber.org/papers/w10595.pdf){:target="_blank"}, which are short-term US government debt. That premium was similar to the one on US shares. Claude Erb and Campbell Harvey were less convinced. They found that [the average single commodity had returned about nothing over bills](https://people.duke.edu/~charvey/Research/Published_Papers/P91_The_strategic_and.pdf){:target="_blank"}, and that the roll decided which ones did well. What came after both papers, for an investor in the index:

{% capture code_roll %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(
    ["GSG", "^SPGSCI", "DBC", "SPY", "^IRX"],
    start_date="2006-06-01",
    end_date="2025-12-31",
    enforce_source="YahooFinance",
    benchmark_ticker=None,
)

# the last value of each month, with income reinvested
daily = toolkit.get_historical_data(period="daily")["Adj Close"]
daily.index = daily.index.astype(str)
month = daily.ffill(limit=5).groupby(daily.index.str[:7]).last()

# interest on three-month Treasury bills
bills = (1 + (month["^IRX"].shift(1) / 100 / 12).fillna(0)).cumprod()

paths = pd.DataFrame({
    "Futures prices": month["^SPGSCI"],
    "With interest": month["^SPGSCI"] * bills,
    "Fund": month["GSG"],
}).loc["2006-12":"2025-12"]
paths = paths / paths.iloc[0] * 100


def roll(years):
    """The fund's return beyond futures prices and interest."""
    return (1 + years["GSG"]) / ((1 + years["^SPGSCI"]) * (1 + years["bills"])) - 1


# per calendar year and per year over the whole period
month["bills"] = bills
decembers = month.loc[[f"{year}-12" for year in range(2006, 2026)]]
roll_per_year = roll(decembers.pct_change().iloc[1:])
per_year = (decembers.iloc[-1] / decembers.iloc[0]) ** (1 / 19) - 1
roll_whole_period = roll(per_year)
over_bills = (1 + per_year) / (1 + per_year["bills"]) - 1

# the sensitivity check: without the two worst years, and before and after the end of 2020
without_two_worst = (1 + roll_per_year.drop(roll_per_year.nsmallest(2).index)).prod() ** (1 / 17) - 1
until_2020 = (1 + roll_per_year.loc[:"2020-12"]).prod() ** (1 / 14) - 1
since_2020 = (1 + roll_per_year.loc["2021-12":]).prod() ** (1 / 5) - 1
last_five = (decembers.loc["2025-12"] / decembers.loc["2020-12"]) ** (1 / 5) - 1

# months in which shares fell, and the correlation of monthly returns
falls = {f"{a} to {b}": month.loc[b] / month.loc[a] - 1 for a, b in [("2007-10", "2009-02"), ("2019-12", "2020-03"), ("2021-12", "2022-12")]}
monthly = month.loc["2006-12":, ["GSG", "SPY"]].pct_change().dropna()
correlation = monthly["GSG"].corr(monthly["SPY"])

# volatility of shares, and of 90% shares with 10% in the fund
volatility = {"shares": monthly["SPY"].std() * 12**0.5, "with 10% fund": (0.9 * monthly["SPY"] + 0.1 * monthly["GSG"]).std() * 12**0.5}
```
{% endcapture %}
{% include ft-chart.html id="cas-roll" src="/assets/data/article-charts.json" label="The S&P GSCI, the same index with interest and the fund that follows it, December 2006 to December 2025, and the result of the roll per year" code=code_roll mcp="What were the dividend-adjusted closing prices of the iShares S&P GSCI fund (GSG) and of the S&P GSCI index (^SPGSCI) at the end of each year from 2006 to 2025?" %}

**With interest on top of the price change, $100 would have become $167, and the fund turned it into $58.** The difference is the roll and the fund's fee of 0.75% a year, which together cost 5.4% a year.

Prices did about as well as in the decades Erb and Harvey studied. What changed was the roll. From 1982 to 2004 it added to the return, and from 2006 it cost money in most years.

Why did the roll turn? It depends on how much of a commodity is in storage. When tanks and silos are full, the nearest contract is cheap compared with later ones, and the roll costs money. The worst years were 2009 and 2020, both with a recession and a lot of unsold oil. That fits this explanation, although prices alone can't prove it.

## The Roll Decided Which Fund Did Well

The broad index is mostly energy, so the result could come from oil alone. Funds that each hold futures on one commodity show whether it does:

{% capture code_funds %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

# each fund with the futures contract closest to delivery
funds = {
    "USO": ("CL=F", "WTI oil"), "BNO": ("BZ=F", "Brent oil"), "UGA": ("RB=F", "Gasoline"), "UNG": ("NG=F", "Natural gas"),
    "CORN": ("ZC=F", "Corn"), "WEAT": ("ZW=F", "Wheat"), "SOYB": ("ZS=F", "Soybeans"), "CPER": ("HG=F", "Copper"),
}
toolkit = Toolkit(
    [*funds, *[future for future, _ in funds.values()], "^IRX"],
    start_date="2006-06-01",
    end_date="2025-12-31",
    enforce_source="YahooFinance",
    benchmark_ticker=None,
)
daily = toolkit.get_historical_data(period="daily")["Adj Close"]
daily.index = daily.index.astype(str)
month = daily.ffill(limit=5).groupby(daily.index.str[:7]).last()
month["bills"] = (1 + (month["^IRX"].shift(1) / 100 / 12).fillna(0)).cumprod()

# change per year, December 2011 to December 2025
per_year = (month.loc["2025-12"] / month.loc["2011-12"]) ** (1 / 14) - 1
table = pd.DataFrame({
    name: {
        "Futures price": per_year[future],
        "Fund": per_year[fund],
        "Roll and costs": (1 + per_year[fund]) / ((1 + per_year[future]) * (1 + per_year["bills"])) - 1,
    }
    for fund, (future, name) in funds.items()
}).T.sort_values("Roll and costs", ascending=False)
total = month.loc["2025-12"] / month.loc["2011-12"] - 1

# oil in 2009
oil_2009 = month.loc["2009-12", ["CL=F", "USO"]] / month.loc["2008-12", ["CL=F", "USO"]] - 1
```
{% endcapture %}
{% include ft-chart.html id="cas-funds" src="/assets/data/article-charts.json" label="Yearly change of the futures price and of the fund for eight commodities, December 2011 to December 2025" code=code_funds mcp="Using Yahoo Finance as the source, what were the dividend-adjusted closing prices of the funds USO, UNG, WEAT and CPER and of the futures CL=F, NG=F, ZW=F and HG=F at the end of 2011 and at the end of 2025?" %}

**Natural gas cost 23% more at the end of 2025 than at the end of 2011, and the fund that holds it lost 97%.** Of the eight commodities only copper saw its price do better than that of gas, yet no fund did worse than the gas fund. The gasoline fund went the other way: the price of gasoline fell, and the fund still made money because its roll paid.

Copper shows that the price can still count, since its fund kept most of the price rise. But anyone who picked one of these funds on an opinion about the price was mostly picking a futures curve, the line of prices for contracts further and further ahead. Oil in 2009 shows how quickly that can go wrong. The nearest contract rose by more than three quarters that year, and the oil fund by about a fifth.

## Rising Inflation Is Where Commodities Paid

There is a second reason to hold commodities, which is protection against inflation. For that I go back to 1960 and to prices, since the funds are too young to have seen the inflation of the 1970s:

{% capture code_inflation %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

commodities = [
    "Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
    "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel",
    "Zinc", "Gold", "Platinum", "Silver",
]
spot = economics.get_commodity_prices(commodity=commodities, rounding=6)[commodities].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)
spot.index, shiller.index = spot.index.astype(str), shiller.index.astype(str)
prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]

# a basket that goes back to equal weights every December
dates = ["1960-01"] + [month for month in spot.index if month.endswith("-12")]
value, basket = 1.0, {"1960-01": 1.0}
for start, end in zip(dates[:-1], dates[1:]):
    year = (spot.loc[start:end] / spot.loc[start]).mean(axis=1) * value
    basket.update(year.to_dict())
    value = year.iloc[-1]

# a ten-year bond bought at par and rolled every month
before, discount = rate.shift(1), (1 + rate / 12) ** -119
bond = (1 + ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)).cumprod()

# returns after inflation over every window of 12 months
real = pd.DataFrame({
    "Commodities": pd.Series(basket) / prices,
    "Shares": shiller["Real Total Return Price"],
    "Government bonds": bond / prices,
}).loc["1960-01":"2025-12"]
windows = real.pct_change(12).dropna()
inflation = prices.pct_change(12)
change = (inflation - inflation.shift(12)).loc[windows.index]
inflation = inflation.loc[windows.index]

# by level, and by level and direction
labels = ["Below 2%", "2-4%", "4-6%", "6-8%", "Above 8%"]
by_level = windows.groupby(pd.cut(inflation, [-1, 0.02, 0.04, 0.06, 0.08, np.inf], right=False, labels=labels), observed=False).mean()
direction = np.where(inflation < 0.04, "Below 4%", "Above 4%") + np.where(change > 0, ", rising", ", falling")
by_direction = windows.groupby(direction).mean()

# how much of the differences the level and the change of inflation explain
explained = {"level": inflation.corr(windows["Commodities"]) ** 2, "change": change.corr(windows["Commodities"]) ** 2}

# the same table for the windows after 1980
late = windows.index >= "1981-12"
by_direction_after_1980 = windows[late].groupby(direction[late]).mean()
```
{% endcapture %}
{% include ft-chart.html id="cas-inflation" src="/assets/data/article-charts.json" label="Average return after inflation over 12 months on commodity prices, shares and government bonds by rate and direction of US inflation, 1960 to 2025" code=code_inflation mcp="Using the World Bank commodity prices deflated with United States consumer prices, how did the prices of crude oil, copper, maize, gold and cotton change over the 12 months to December 1973, December 1981, December 2007 and December 2021?" %}

**When US inflation was above 4% and rising, commodity prices beat it by about 12% over 12 months on average.** Shares and government bonds lost money after inflation in those periods. When inflation was above 4% and falling, commodity prices lost about 7% after inflation.

So the direction of inflation mattered far more than its level. Part of that is arithmetic, because energy and food are in the consumer price index themselves. After 1980 [gold](/articles/gold-inflation-hedge) no longer gained when inflation was high and rising, but the basket still did.

Commodities were no protection when shares fell in a recession. In the financial crisis of 2008 the fund lost about half its value, as much as US shares. In 2022, when inflation was the problem, it gained about a quarter while shares lost almost a fifth.

## The Loss Depends on the Period and the Index

The first thing that matters is the period. The fund started when oil was already expensive and went through two large gluts. From the end of 2020 the roll paid in every year, and the fund almost kept up with US shares. **Without 2009 and 2020 the roll and the fee still cost about 3% a year, so the loss gets smaller but doesn't go away.** A study of futures [back to 1877](https://www.nber.org/system/files/working_papers/w22793/w22793.pdf){:target="_blank"} finds that a basket with equal weights earned close to 5% a year more than cash, so these 19 years are a bad stretch in a long record that is positive.

The second is the index. The S&P GSCI weighs commodities by how much of each is produced, which makes it mostly energy. Another broad fund, DBC, holds fewer commodities and picks contracts that keep the cost of the roll down. It gained 12% over the 19 years, which is far better than a loss of 42% and still less than Treasury bills.

The gain from rebalancing the basket of prices, by going back to equal weights each year, deserves a warning as well. Gorton and Rouwenhorst found that it lifted the return on prices and did nothing for the return on futures. When a price is high because of the season or a bad harvest, the futures price already allows for it to fall back. I wouldn't put that gain in a return assumption.

## What This Means for a Commodity Allocation

A return assumption for commodities needs three separate numbers: the interest on the cash, the price change and the roll. Interest is known at the start. For the price, inflation is a generous guess given what the typical commodity did since 1960. The roll is the one that turned a gain into a loss over these years, and it can be read from the futures curve when the decision is made. It says something about the next months and very little about the next ten years.

In a risk model I would treat commodities as protection against rising inflation that comes at a cost, and test them in a year like 2009 as well as one like 2022. They also spread risk, as any asset does that doesn't move exactly with shares, but in this period the effect was small: with a tenth of a share portfolio in the fund, its ups and downs would have been only slightly calmer. A pension fund or insurer with obligations linked to inflation can still have use for the protection, as [shares and bonds both lose](/articles/stocks-during-inflation) in those years.

What to watch is the gap between the price of the nearest contract and the one a year later, together with the amount of oil in storage. When the later contract is more expensive, the price has to rise by that gap before the investor earns anything beyond interest. My conclusion would change if the roll of a broad index stayed positive through the next recession, because it was at its worst in the two recessions of this period.

### Data and method

**Source:** the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), monthly prices from January 1960 to December 2025. US consumer prices, shares and the long interest rate from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}. Daily prices of the funds, the futures, the S&P GSCI and the three-month Treasury bill rate from Yahoo Finance, to 31 December 2025.

**How the series is built:** the World Bank prices are averages of a month in US dollars. The S&P GSCI spot index follows the futures contracts closest to delivery and leaves out the result of replacing them. The [iShares S&P GSCI Commodity-Indexed Trust](https://www.ishares.com/us/products/239757/ishares-sp-gsci-commodityindexed-trust-fund){:target="_blank"} (GSG) follows the total return version of the index, with interest, and charges 0.75% a year. US shares over the same years are the SPDR S&P 500 ETF with dividends reinvested.

**What I did to it:** I kept one price per commodity, only for commodities with a futures market and a price in every month since January 1960. I divided prices by US consumer prices, and reset the basket to equal weights every December. The roll and costs are the fund's return divided by the change of the index and by the interest on Treasury bills, so they include the fee and any tracking difference. The comparison with 1982 to 2004 uses the figures Erb and Harvey published, which have no fee in them.

**Limits:** the fund has existed since July 2006, so the test of the roll covers 19 years. Monthly averages make prices look calmer than they are. The list of 22 leaves out commodities without a long price history, and the US price of natural gas and the price of gold were regulated or fixed in the early years. Windows of 12 months start every month and overlap. For the funds in one commodity, the contracts they hold differ from the nearest one, so their roll figures are approximate.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Gary Gorton and K. Geert Rouwenhorst, [Facts and Fantasies about Commodity Futures](https://www.nber.org/papers/w10595.pdf){:target="_blank"} (Financial Analysts Journal, 2006). Claude Erb and Campbell Harvey, [The Strategic and Tactical Value of Commodity Futures](https://people.duke.edu/~charvey/Research/Published_Papers/P91_The_strategic_and.pdf){:target="_blank"} (Financial Analysts Journal, 2006). Ari Levine, Yao Hua Ooi and Matthew Richardson, [Commodities for the Long Run](https://www.nber.org/system/files/working_papers/w22793/w22793.pdf){:target="_blank"} (NBER Working Paper, 2016), with futures prices since 1877.

{% include ft-charts-script.html %}

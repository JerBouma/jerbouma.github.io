---
title: "Commodity Returns: Prices Rose 26%, the Fund Lost 42%"
seo_title: "Commodities: Long-Term Returns, Spot Prices and Roll Yield"
date: 2027-08-05 15:00:00 +0200
last_modified_at: 2027-08-05
permalink: /articles/commodities-long-term-returns
excerpt: "The futures prices in the S&P GSCI rose 26% from the end of 2006 to the end of 2025. The fund that follows the index lost 42%, because replacing expiring contracts cost more than the prices and the interest brought in."
description: "Long-term commodity returns tested: S&P GSCI futures prices rose 26% from 2006 to 2025 while the fund tracking it lost 42%. Spot prices against roll yield since 1960."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Commodities became an asset class on the strength of 45 years of futures returns. An investor who bought in after that research came out got the price rise and still lost money."
key_points:
  - "From December 2006 to December 2025 the futures prices in the S&P GSCI rose 26%, and the fund that follows the index lost 42%."
  - "The price change was close to that of 1982 to 2004 (1.2% a year against 1.9%), but the roll went from a gain of 2.6% a year to a loss of 5.4%, with the fund's fee included."
  - "Commodity prices rose 12.3% on average after inflation over 12-month periods with inflation above 4% and rising, and fell 6.9% when it was above 4% and falling."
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

Are commodities an asset class that pays a return of its own? In studies that go back much further, futures did earn more than cash. Over these 19 years they didn't. Futures contracts expire and have to be replaced, and replacing them cost 5.4% a year, including the fund's fee. That matters for any allocation based on a price forecast, since the forecast can be right and the position can lose money anyway.

I use the World Bank's prices of 22 commodities from 1960 to 2025, and the prices of commodity funds and futures from the end of 2006. The second part tests one broad index and a few funds over one period, so it says how much the roll can cost and not what commodities will always earn.

## The Typical Commodity Didn't Keep Up With Inflation

The price comes first. The yearly change after US inflation of every commodity that has a futures market and a price in each month since 1960, with a basket of all 22 against shares in the second tab:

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

**The median commodity lost 0.3% a year against US consumer prices, and 8 of the 22 rose faster than inflation.** Gold and silver did best. Most crops are at the other end, and cotton lost 2.2% a year. My reading is that better seeds and machines made these crops cheaper to grow, which is bad news for anyone who holds them.

A basket that goes back to equal weights every December does better, with 2.8% a year after inflation. Left alone since 1960 it made 0.8%. The gap comes from selling what went up and buying what went down, which pays when prices move a lot and out of step with each other. Shares made 6.6% a year, with dividends.

Hardly any investor earned these returns, though. Storing wheat or copper costs money and takes a lot of space, so investors buy futures contracts, and those come with a different result.

## Between the Price and the Return Sits the Roll

A futures contract fixes a price for delivery in a certain month. An investor who doesn't want the oil sells the contract before that month and buys a later one. If the later one is more expensive, a market in contango, the same money buys fewer barrels, and the position loses as the new contract moves towards the price of the nearest one. If it is cheaper, a market in backwardation, the position gains. This gain or loss is the roll yield.

The case for commodities as an asset class rests on research from the years just before 2006. Gary Gorton and Geert Rouwenhorst built an index of futures from 1959 to 2004 and found [a premium of about 5% a year over Treasury bills](https://www.nber.org/papers/w10595.pdf){:target="_blank"}, similar to that of US shares. Claude Erb and Campbell Harvey were less convinced. They found that [the average single commodity had returned about nothing over bills](https://people.duke.edu/~charvey/Research/Published_Papers/P91_The_strategic_and.pdf){:target="_blank"}, and that the roll decided which ones did well. The years after both papers, for the index and for the fund:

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

**With interest on top of the price change, $100 would have become $167, and the fund turned it into $58.** The roll and the fee of 0.75% a year took the difference, and they cost 5.4% a year together.

The most useful comparison is with Erb and Harvey's own split of the same index. From December 1982 to May 2004 they give 1.9% a year for the price and 2.6% for the roll, so 4.5% over bills. From 2006 to 2025 the price brought 1.2% a year, which is not that different. The roll went from a gain to a loss, and the return over bills became -4.3% a year.

Why did it turn? The shape of the futures curve depends on stocks. When tanks and silos are full, the nearest contract is cheap compared with later ones, and the roll costs money. The worst years were 2009 (-26.1%) and 2020 (-19.3%), both with a recession and a lot of unsold oil. That fits this explanation, although prices alone can't prove it.

## The Roll Decided Which Fund Did Well

The broad index is mostly energy, so the result could come from one market. Eight funds that each hold futures on one commodity, from the first December in which all of them existed:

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

**Natural gas cost 23% more at the end of 2025 than at the end of 2011, and the fund that holds it lost 97%.** Only copper had a better price, and no fund did worse. Six of the eight funds lost something on the roll and costs. The gasoline fund made 3.5% a year on it, although the price of gasoline fell 3.2% a year.

The best and the worst price were 8 percentage points a year apart, and the best and the worst roll 28. Copper shows that the price can still win, as its fund kept 2.6% of the 3.6% a year. But anyone who picked one of these funds on an opinion about the price was mostly picking a futures curve.

Oil in 2009 shows how quickly it goes. The price of the nearest contract rose 78% that year, from $44.60 to $79.36 a barrel, and the oil fund rose 19%.

## Rising Inflation Is Where Commodities Paid

There is a second reason to hold commodities, which is protection. For that I go back to 1960 and to prices, since the funds are too young to have seen the 1970s. The average over periods of 12 months, grouped by inflation in the same months:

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

**With inflation above 4% and rising, commodity prices went up by 12.3% on average after inflation, while shares lost 1.1% and government bonds 4.5%.** With inflation above 4% and falling, commodity prices lost 6.9%.

The change in inflation explains 33% of the differences between these 12-month results, and the level only 4%. Part of it is arithmetic, because energy and food are in the consumer price index themselves. [Gold](/articles/gold-inflation-hedge) had the same pattern in the 1970s and lost it after 1980. The basket kept it, with 7.9% when inflation was above 4% and rising in the periods after 1980.

It was no protection in the two recessions of these 19 years. From October 2007 to February 2009 the fund lost 52% and US shares 51%, and in the first quarter of 2020 the fund lost more than twice as much as shares. In 2022, when inflation was the problem, it gained 24% and shares lost 18%.

## Two Choices Change the Answer

The first one is the period. The fund started when oil was already expensive and went through two large gluts. From the end of 2020 to the end of 2025 the roll was positive in every year, and the fund made 13.3% a year, not far behind the 14.3% of US shares. Without 2009 and 2020 the roll and the fee cost 3.2% a year over the other 17 years, so the loss gets smaller but doesn't go away. A study of futures [back to 1877](https://www.nber.org/system/files/working_papers/w22793/w22793.pdf){:target="_blank"} finds an average of 4.8% a year over cash for a basket with equal weights, so these 19 years are a bad stretch in a long record that is positive.

The second one is the index. The S&P GSCI weighs commodities by how much is produced, which makes it mostly energy. Another broad fund, DBC, holds fewer commodities and picks contracts along the curve to keep the cost of the roll down. It gained 12% over the 19 years. That is far better than a loss of 42%, and still 0.9% a year less than Treasury bills.

The gain from rebalancing deserves a warning of its own. It lifts my basket of prices from 0.8% to 2.8% a year, but a price that is high because of the season or a bad harvest is expected to fall, and the futures price already has that in it. Gorton and Rouwenhorst found that rebalancing every month more than doubled the return on prices and did nothing for the return on futures. I wouldn't put the 2.8% in a return assumption.

## What This Means for a Commodity Allocation

A return assumption for commodities needs three separate numbers: interest on the cash, the price change and the roll. Interest is known at the start. For the price, inflation is a generous guess given what the typical commodity did since 1960. The roll is the one that made the difference between 4.5% and -4.3% a year over bills, and it can be read from the futures curve at the time of the decision. It says something about the next months and very little about the next ten years.

In a risk model I would treat commodities as protection against rising inflation, with a cost, and test them in a year like 2009 as well as one like 2022. They also spread risk, as any asset does that doesn't move exactly with shares, but the effect was small. The correlation with US shares was 0.47 over the 19 years, and 10% in the fund would have lowered the volatility of a share portfolio from 15.4% to 15.0%. A pension fund or insurer with obligations linked to inflation can have use for the protection against inflation, as [shares and bonds both lose](/articles/stocks-during-inflation) in those years.

What to watch is the slope of the curve between the nearest contract and the one a year later, together with the level of oil stocks. A curve in contango means that the price has to rise by that slope before the investor earns anything beyond interest. My conclusion would change if the roll of a broad index stayed positive through the next recession, because in the two of this period it was at its worst.

### Data and method

**Source:** the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), monthly prices from January 1960 to December 2025. US consumer prices, shares and the long interest rate from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}. Daily prices of the funds, the futures, the S&P GSCI and the three-month Treasury bill rate from Yahoo Finance, to 31 December 2025.

**How the series is built:** the World Bank prices are averages of a month in US dollars. The S&P GSCI spot index follows the futures contracts closest to delivery and leaves out the result of replacing them. The [iShares S&P GSCI Commodity-Indexed Trust](https://www.ishares.com/us/products/239757/ishares-sp-gsci-commodityindexed-trust-fund){:target="_blank"} (GSG) follows the total return version of the index, with interest, and charges 0.75% a year. US shares over the same years are the SPDR S&P 500 ETF with dividends reinvested.

**What I did to it:** I kept one price per commodity, only for commodities with a futures market and a price in every month since January 1960. I divided prices by US consumer prices, and reset the basket to equal weights every December. The roll and costs are the fund's return divided by the change of the index and by the interest on Treasury bills, so they include the fee and any tracking difference. The comparison with 1982 to 2004 uses the figures Erb and Harvey published, which have no fee in them.

**Limits:** the fund has existed since July 2006, so the test of the roll covers 19 years. Monthly averages make prices look calmer than they are. The list of 22 leaves out commodities without a long price history, and the US price of natural gas and the price of gold were regulated or fixed in the early years. Windows of 12 months start every month and overlap. For the funds in one commodity, the contracts they hold differ from the nearest one, so their roll figures are approximate.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Gary Gorton and K. Geert Rouwenhorst, [Facts and Fantasies about Commodity Futures](https://www.nber.org/papers/w10595.pdf){:target="_blank"} (Financial Analysts Journal, 2006). Claude Erb and Campbell Harvey, [The Strategic and Tactical Value of Commodity Futures](https://people.duke.edu/~charvey/Research/Published_Papers/P91_The_strategic_and.pdf){:target="_blank"} (Financial Analysts Journal, 2006). Ari Levine, Yao Hua Ooi and Matthew Richardson, [Commodities for the Long Run](https://www.nber.org/system/files/working_papers/w22793/w22793.pdf){:target="_blank"} (NBER Working Paper, 2016), with futures prices since 1877.

{% include ft-charts-script.html %}

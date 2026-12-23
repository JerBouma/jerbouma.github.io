---
title: "Gold as an Inflation Hedge: It Worked in the 1970s"
seo_title: "Gold as an Inflation Hedge: Returns Since 1971"
date: 2029-03-06 15:00:00 +0100
last_modified_at: 2027-07-29
permalink: /articles/gold-inflation-hedge
excerpt: "Gold beat US inflation by a wide margin in the 1970s. After 1980 it usually lost purchasing power in the years in which prices rose fast."
description: "Is gold a good inflation hedge? It beat US inflation by a wide margin in the 1970s, but after 1980 it usually lost ground when inflation was high. Data from 1971 to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Gold owes its name as protection against inflation to one decade. Over the 45 years that followed, its price had little to do with how fast American prices were rising."
key_points:
  - "Gold beat US inflation by a wide margin in the 1970s, then fell behind it for twenty years."
  - "Since 1980 gold usually lost purchasing power in years of high inflation and gained in years of low inflation. What moved it was interest rates and what people expected, not the inflation figure."
  - "Most of gold's long-run return after inflation comes from the 1970s: bought at the end of 1980, it made less than 2% a year to 2025, and much of that in 2025 alone."
cover:
  image: /assets/images/articles/gold-inflation-hedge/cover.jpg
  alt: "Painting of a goldsmith in a red robe and cap at his workbench, looking up at a richly dressed young couple, with rings, beads, coral and metal vessels on the shelves behind him."
  credit: "A Goldsmith in his Shop, Petrus Christus, 1449, CC0 (The Metropolitan Museum of Art, New York, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:A_Goldsmith_in_his_Shop_MET_DT711.jpg"
  position: "50% 45%"
  creator: "Petrus Christus"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 2025 gold gained more than half after inflation, in a year of fairly ordinary inflation in the United States. In 2022, when US prices rose by 6.5%, it lost purchasing power.

Does gold protect against inflation? It did in the 1970s, when it beat US prices by a wide margin. Since 1980 the years of high inflation have mostly been bad years for gold, and its good years came when inflation was low.

Over the long run gold did keep its value, as the textbooks say: an ounce bought in January 1980, close to the peak, was worth about half as much again after inflation by December 2025. A hedge has to pay out when inflation is high, though, and that is what I test here. This matters to anyone who holds gold against obligations that grow with prices. I use the World Bank's monthly gold price and US consumer prices from August 1971, when [the dollar's link to gold ended](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"}, to December 2025, and then look at 30 countries.

## One Great Decade, Then Twenty Years Behind Prices

Roy Jastram's The Golden Constant (1977), the best known study of the question, found that gold held its purchasing power in England over four centuries, but that it was [a poor hedge against major inflation](https://www.lbma.org.uk/alchemist/issue-56/jastrams-golden-constant){:target="_blank"}, because it was money or tied to money and lost value along with it. Since 1971 the market has set the price, so the question can be asked again, decade by decade:

{% capture code_decades %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)
policy = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
gold.index, shiller.index = gold.index.astype(str), shiller.index.astype(str)
policy = policy.groupby(policy.index.astype(str).str[:7]).mean()
prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]

# a ten-year bond bought at par and rolled every month
before, discount = rate.shift(1), (1 + rate / 12) ** -119
bond = (1 + ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)).cumprod()

# every asset after inflation
real = pd.DataFrame({
    "Gold": gold / prices,
    "Shares": shiller["Real Total Return Price"],
    "Government bonds": bond / prices,
    "Cash": (1 + policy.reindex(prices.index).shift(1) / 12).fillna(1).cumprod() / prices,
})

def per_year(series, start, end):
    years = int(end[:4]) - int(start[:4]) + (int(end[5:]) - int(start[5:])) / 12
    return (series.loc[end] / series.loc[start]) ** (1 / years) - 1

decades = {
    "1972-79": ("1971-12", "1979-12"), "1980-89": ("1979-12", "1989-12"), "1990-99": ("1989-12", "1999-12"),
    "2000-09": ("1999-12", "2009-12"), "2010-19": ("2009-12", "2019-12"), "2020-25": ("2019-12", "2025-12"),
}
after_inflation = pd.DataFrame({name: per_year(real, *period) for name, period in decades.items()}).T
gold_price = pd.Series({name: per_year(gold, *period) for name, period in decades.items()})
consumer_prices = pd.Series({name: per_year(prices, *period) for name, period in decades.items()})

# the check on the first month: from August 1971, December 1974, January 1980 and December 1980 to December 2025
starts = {start: per_year(real["Gold"], start, "2025-12") for start in ["1971-08", "1974-12", "1980-01", "1980-12"]}
first_years = per_year(real["Gold"], "1971-08", "1980-12")
without_2025 = per_year(real["Gold"], "1980-12", "2024-12")
```
{% endcapture %}
{% include ft-chart.html id="ghi-decades" src="/assets/data/article-charts.json" label="Average yearly change of the gold price and of US consumer prices by decade, and the return after inflation on gold, shares, government bonds and cash" code=code_decades mcp="Using the World Bank commodity prices deflated with United States consumer prices and an end date of 31 December 2025, what was the gold price in December of 1971, 1979, 1989, 1999, 2009, 2019 and 2025?" %}

**In the 1970s gold beat inflation by almost a quarter a year, and in the 1980s and 1990s it fell behind it by about 6% a year.** Prices still rose quite fast in the 1980s, faster than in any decade since, and yet the dollar price of gold went down.

The other strong decade doesn't fit either. In the 2000s gold made about 12% a year after inflation, while prices rose only slowly. If gold followed inflation, the 2000s and the 1980s would have swapped places.

The years since 2020 only look like protection. In the three years to December 2023 US prices rose by almost a fifth and gold lost purchasing power. Its gains came in 2024 and 2025, when inflation was back at around 3%, and the data can't show whether that was a late answer to the earlier inflation.

Next to that, what cash earned changed completely. In the 1980s money kept at the short-term interest rate earned about 5% a year after inflation, without any of the swings of gold, whereas in the 1970s it had lost value. That change is also how I read [the peak of 1980](/articles/gold-peak-1980).

## After 1980 High Inflation Came With Losses on Gold

Decades are a rough way to look at this, because inflation can rise and fall within one. So I took every period of 12 months since 1971, grouped the periods by how fast prices rose in them and split them at the end of 1980:

{% capture code_groups %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
prices = economics.get_shiller_stock_market_data()["Consumer Price Index"].astype(float)
gold.index, prices.index = gold.index.astype(str), prices.index.astype(str)

# every window of 12 months that starts in August 1971 or later
inflation = prices.pct_change(12)
windows = pd.DataFrame({
    "inflation": inflation,
    "change": inflation - inflation.shift(12),
    "gold": (gold / prices).pct_change(12),
}).loc["1972-08":"2025-12"]
edges = [-1, 0.02, 0.04, 0.06, 0.08, np.inf]
labels = ["Below 2%", "2-4%", "4-6%", "6-8%", "Above 8%"]
windows["group"] = pd.cut(windows["inflation"], edges, right=False, labels=labels)

periods = {"1971 to 1980": windows.loc[:"1980-12"], "1980 to 2025": windows.loc["1981-12":]}
by_level, by_direction, split, explained = {}, {}, {}, {}
for name, x in periods.items():
    high, rising = x["inflation"] >= 0.04, x["change"] > 0
    by_level[name] = x.groupby("group", observed=False)["gold"].mean()
    by_direction[name] = {
        "Below 4%": x.loc[~high, "gold"].mean(),
        "Above 4%, falling": x.loc[high & ~rising, "gold"].mean(),
        "Above 4%, rising": x.loc[high & rising, "gold"].mean(),
    }
    split[name] = x.groupby(high)["gold"].mean()
    # how much of the differences the change in inflation explains
    explained[name] = x["change"].corr(x["gold"]) ** 2
by_level, by_direction = pd.DataFrame(by_level), pd.DataFrame(by_direction)
```
{% endcapture %}
{% include ft-chart.html id="ghi-groups" src="/assets/data/article-charts.json" label="Average return on gold after inflation over 12 months by rate and direction of US inflation, before and after the end of 1980" code=code_groups mcp="Using the World Bank commodity prices deflated with United States consumer prices, how did the gold price change over the 12 months to December 1974, December 1979, December 1981, December 1990, December 2022 and December 2025?" %}

**After 1980 gold lost about 6% of its purchasing power in the average year with inflation above 4%, where before 1980 it had gained more than a quarter in such years.** In the years of low inflation after 1980 it did better, with an average gain of about 5% after inflation.

In the 1970s it mattered which way inflation was going. While inflation was high and still rising, gold gained almost half over 12 months on average, and when it was high but falling, gold lost money. After 1980 the gain was gone, and gold lost money on average in both cases.

Economists at the Chicago Fed offer an explanation in [What Drives Gold Prices?](https://www.chicagofed.org/publications/chicago-fed-letter/2021/464){:target="_blank"} (2021). From 1971 to 2019 the gold price after inflation rose when people expected more inflation, and fell when the interest rate after inflation (what a saver earns once rising prices are taken off) went up. In the 1970s both pushed it up, as people came to expect more and more inflation and interest rates didn't keep up. Gold reacts to what people expect and to what central banks do about it, and a high inflation figure on its own says little about either.

## Waiting Longer Barely Helped

Is it only a matter of patience? If gold really follows prices, an investor who holds it for decades should see the noise wash out:

{% capture code_horizon %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)
policy = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
gold.index, shiller.index = gold.index.astype(str), shiller.index.astype(str)
policy = policy.groupby(policy.index.astype(str).str[:7]).mean()
prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]

# a ten-year bond bought at par and rolled every month
before, discount = rate.shift(1), (1 + rate / 12) ** -119
bond = (1 + ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)).cumprod()

# every asset after inflation
real = pd.DataFrame({
    "Gold": gold / prices,
    "Shares": shiller["Real Total Return Price"],
    "Government bonds": bond / prices,
    "Cash": (1 + policy.reindex(prices.index).shift(1) / 12).fillna(1).cumprod() / prices,
}).loc["1971-08":"2025-12"]

# share of periods with a gain after inflation
share_ahead = pd.DataFrame({
    years: (real / real.shift(12 * years)).dropna().gt(1).mean() for years in range(1, 31)
}).T

# worst and best return on gold per year over 20 years
twenty_years = (real["Gold"] / real["Gold"].shift(240)) ** (1 / 20) - 1
worst, best = twenty_years.min(), twenty_years.max()

# how much of the variance of the 12-month change in the gold price is the real price
nominal_change = np.log(gold.loc["1971-08":"2025-12"]).diff(12).dropna()
real_change = np.log(real["Gold"]).diff(12).dropna()
real_part = real_change.cov(nominal_change) / nominal_change.var()
```
{% endcapture %}
{% include ft-chart.html id="ghi-horizon" src="/assets/data/article-charts.json" label="Share of holding periods of 1 to 30 years in which gold, shares, government bonds and cash beat US inflation" code=code_horizon mcp="Using the World Bank commodity prices deflated with United States consumer prices and an end date of 31 December 2025, what was the gold price in January 1980, January 1990, January 2000, January 2010 and January 2020?" %}

**Gold beat inflation in about half of all periods of one year, and in less than two thirds of the periods of 20 years.** Shares and government bonds beat inflation over every period of 20 years in the data, and even cash did so more often than gold. The worst 20 years for gold ended in January 2000 and left a holder with about a fifth of the purchasing power they started with.

The reason is how much the price moves. Almost all of the yearly ups and downs in the dollar price of gold come from changes in its price after inflation, and very little from inflation itself. Claude Erb and Campbell Harvey put it well in [The Golden Dilemma](https://people.duke.edu/~charvey/Research/Published_Papers/P113_The_golden_dilemma.pdf){:target="_blank"} (2013): "An investment in gold is a bet on the future evolution of the real price of gold, whether or not an investor is aware of the bet."

## The Price Paid Mattered More Than Inflation

If gold is a bet on its price after inflation, the price paid should say something about the odds. That price has swung a long way since 1971:

{% capture code_price %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
prices = economics.get_shiller_stock_market_data()["Consumer Price Index"].astype(float)
gold.index, prices.index = gold.index.astype(str), prices.index.astype(str)

# in dollars of December 2025
real_price = (gold / prices * prices.loc["2025-12"]).loc["1971-08":"2025-12"]

# the price in each December and the return per year over the next ten years
next_ten = (real_price.shift(-120) / real_price) ** 0.1 - 1
decembers = [month for month in real_price.index if month.endswith("-12") and month <= "2015-12"]
pairs = pd.DataFrame({"price": real_price, "next ten years": next_ten}).loc[decembers]

explained = np.log(pairs["price"]).corr(pairs["next ten years"]) ** 2
expensive = pairs["price"] >= pairs["price"].median()
by_price = pairs.groupby(expensive)["next ten years"].mean()

# the ten years after the last month in the paper of Erb and Harvey
after_the_paper = next_ten.loc["2012-03"]
to_the_end = (real_price.loc["2025-12"] / real_price.loc["2012-03"]) ** (12 / 165) - 1
```
{% endcapture %}
{% include ft-chart.html id="ghi-price" src="/assets/data/article-charts.json" label="Gold price in dollars of December 2025, 1971 to 2025, and the return after inflation over the ten years after each December" code=code_price mcp="Using the World Bank commodity prices deflated with United States consumer prices and an end date of 31 December 2025, what was the gold price in January 1980, April 2001, March 2012, March 2022 and December 2025?" %}

**Bought in a December when the price after inflation was low, gold made about 6% a year after inflation over the next ten years, and bought when it was high, it lost about 1% a year.** It is the same pattern as with [share valuations](/articles/cape-ratio-predictive-power), and it comes with the same warning. Ten-year periods that start a year apart share nine of their years, so the 45 Decembers hold little more than four separate periods.

Erb and Harvey's paper makes a good test, because its data ends in March 2012 with gold close to a record. Going by the years before, they expected a loss of about 10% a year after inflation over the next decade, while warning that the pattern wasn't stable. Gold did fall behind inflation over those ten years, but by less than 1% a year. The price paid says something about the average outcome and much less about a single purchase.

## Where Inflation Was High, Gold Still Kept Up

An American investor has had low inflation and a strong currency. A Turkish or Mexican saver has lived with something very different:

{% capture code_countries %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

currencies = {
    "Australia": "AUD", "Canada": "CAD", "Chile": "CLP", "Colombia": "COP", "Denmark": "DKK", "Egypt": "EGP",
    "Hungary": "HUF", "Iceland": "ISK", "India": "INR", "Indonesia": "IDR", "Israel": "ILS", "Japan": "JPY",
    "Kenya": "KES", "Malaysia": "MYR", "Mexico": "MXN", "New Zealand": "NZD", "Nigeria": "NGN", "Norway": "NOK",
    "Pakistan": "PKR", "Philippines": "PHP", "Poland": "PLN", "Singapore": "SGD", "South Africa": "ZAR",
    "South Korea": "KRW", "Sweden": "SEK", "Switzerland": "CHF", "Thailand": "THB", "Turkey": "TRY",
    "United Kingdom": "GBP", "United States": "USD",
}
levels = economics.get_consumer_price_index(countries=list(currencies), period="yearly", rounding=None).astype(float)
levels.index = levels.index.astype(str)

# average change per year from 1980 to 2025, with gold as the average of each year in local currency
rows = {}
for country, currency in currencies.items():
    gold = economics.get_commodity_prices(commodity="Gold", currency=currency, rounding=12)["Gold"].astype(float)
    gold = gold.groupby(gold.index.astype(str).str[:4]).mean()
    rows[country] = {
        "Consumer prices": (levels.loc["2025", country] / levels.loc["1980", country]) ** (1 / 45) - 1,
        "Gold price": (gold["2025"] / gold["1980"]) ** (1 / 45) - 1,
    }

countries = pd.DataFrame(rows).T
countries["Gold after inflation"] = (1 + countries["Gold price"]) / (1 + countries["Consumer prices"]) - 1
median = countries["Gold after inflation"].median()
correlation = countries["Consumer prices"].corr(countries["Gold after inflation"])
```
{% endcapture %}
{% include ft-chart.html id="ghi-countries" src="/assets/data/article-charts.json" label="Average yearly change of consumer prices and of the gold price in local currency in 30 countries, 1980 to 2025" code=code_countries mcp="Using the World Bank commodity prices converted to Japanese yen, what was the 12-month average of the gold price in yen in December 1980 and in December 2025, and how did consumer prices in Japan change between 1980 and 2025?" %}

**In all 30 countries gold roughly kept up with local prices or beat them, whether inflation was low, as in Japan, or very high, as in Turkey.** In the country in the middle of the ranking, gold made about 2% a year after inflation, and the countries with more inflation did neither better nor worse. The dates pull in opposite directions: 1980 is an unkind year to start from, with gold close to its peak, and 2025 is a kind one to end with.

This has little to do with gold itself. Over 45 years a currency loses value abroad at about the rate at which it loses value at home, so anything that kept its value in dollars, dollar cash with interest included, kept up with Turkish inflation too. For someone whose main risk is their own currency, that is worth a lot, and it explains why the belief is so persistent. None of this helps against inflation of the dollar itself.

## The 1970s Carry Most of the Return

The first trap in reading these returns is the starting date. Since August 1971 gold has made almost 5% a year after inflation, but the starting price had been held down for decades at a fixed $35 an ounce, and Americans have only been free to own gold [since 1974](https://www.federalreservehistory.org/essays/gold-reserve-act){:target="_blank"}. Bought at the end of 1980, after the big rise, gold made less than 2% a year.

The last year counts for a lot too: without 2025 that return falls below 1% a year.

The next trap is the cost of holding it. All of these returns are price changes, with nothing taken off for storage, insurance or the fee of a fund. With a cost of 0.5% a year, which is my assumption, the return from 1980 to 2024 is nearly gone.

The last trap works in favour of gold. The years of high inflation since 1980 come from only nine separate stretches. Gold gained in the five short ones, and the average loss rests on the four long ones. The last of them, from 2021 to 2023, is also the hardest to explain with interest rates, because cash earned less than inflation all through it and gold still lost money.

## What This Means for a Gold Allocation

Gold can have a place in a portfolio, but a risk model shouldn't count it as an inflation hedge. Its price has swung more than share prices have, while the price index it is supposed to follow moves very little, so for a pension fund or insurer with obligations linked to inflation it adds far more risk than it takes away. Shares are [no hedge within the year](/articles/stocks-during-inflation) either, though they did beat inflation over every period of 15 years since 1971.

For a stress test I would keep two kinds of inflation apart. In a scenario like the 1970s, where people stop believing that inflation will come down, gold gets a large positive return. In one where they expect the central bank to bring it down, gold gets a loss, and the years since 1980 looked more like that one.

The series to watch are the interest rate after inflation, expected inflation and the gold price after inflation against its own history. What would change my conclusion is a long stretch with inflation above 4%, interest rates below it and gold gaining throughout. Since 1981 the longest such stretch lasted four months, in the summer of 2008.

### Data and method

**Source:** the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), monthly gold price. US consumer prices, shares and the long interest rate from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}. The federal funds rate and the exchange rates from the Bank for International Settlements, and yearly consumer prices for 30 countries from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}. All of them run to December 2025.

**How the series is built:** the gold price is the average of a month in US dollars per troy ounce, rounded to whole dollars. Shares are the S&P Composite index with dividends reinvested. Cash earns the federal funds rate, and the bond is a ten-year government bond bought at par and rolled every month.

**What I did to it:** I divided every series by US consumer prices and took the change over each period, starting every month from August 1971. Periods of 12 months are grouped by the inflation in the same 12 months, and the ones that contain parts of both sides of December 1980 are left out. For the countries I converted each month's gold price at the average exchange rate of that month, took the average of the year and compared it with the consumer price index of the same year.

**Limits:** monthly averages hide daily extremes and make the volatility look lower than it is. Periods that start every month overlap, so 529 of them since 1980 hold far less information than that number suggests. US consumer prices were not published for October 2025, so that month is an estimate in Shiller's data. The exchange rates are official ones, which weren't always the rates people could trade at. No costs or taxes are included.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Claude Erb and Campbell Harvey, [The Golden Dilemma](https://people.duke.edu/~charvey/Research/Published_Papers/P113_The_golden_dilemma.pdf){:target="_blank"} (Financial Analysts Journal, 2013). Robert Barsky, Craig Epstein, Adrian Lafont-Mueller and Younggeun Yoo, [What Drives Gold Prices?](https://www.chicagofed.org/publications/chicago-fed-letter/2021/464){:target="_blank"} (Chicago Fed Letter, 2021). Robert Barro and Sanjay Misra, [Gold Returns](https://ideas.repec.org/p/nbr/nberwo/18759.html){:target="_blank"} (NBER Working Paper, 2013), with the real price of gold in the United States from 1836 to 2011.

{% include ft-charts-script.html %}

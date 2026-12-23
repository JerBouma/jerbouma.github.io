---
title: "The Great Debasement: How Henry VIII Doubled England's Coin"
seo_title: "Great Debasement of Henry VIII: Coin, Prices and Wages"
date: 2027-12-14 15:00:00 +0100
last_modified_at: 2027-06-08
permalink: /articles/great-debasement-henry-viii
excerpt: "To pay for his wars Henry VIII had the mint make more coins out of the same silver. Prices rose and stayed up, and the people on a day wage paid most of the bill."
description: "The Great Debasement of Henry VIII in numbers: the coin stock doubled between 1543 and 1550, prices rose 72% and a day of work bought 18% less in the 1550s."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the 1540s an ageing king at war found a way to raise money without asking Parliament. It was quietly paid for by everyone who used a coin."
cover:
  image: /assets/images/articles/great-debasement-henry-viii/cover.jpg
  alt: "Henry VIII sits on a throne under a gold canopy with his son Edward and Jane Seymour beside him, and his daughters Mary and Elizabeth stand between gilded columns on either side."
  credit: "British School, The Family of Henry VIII, around 1545, Royal Collection, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Family_of_Henry_VIII_c_1545.jpg"
  position: "50% 55%"
  creator: "British School, 16th century"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1544 Henry VIII, by then in his fifties and in poor health, crossed the Channel to lead his army against France, while another English army burned its way through the south of Scotland. Wars on two fronts cost far more than the Crown's rents and taxes brought in. Parliament could be asked for more, but the royal mint, where every coin in the country was struck, could raise money without anybody's consent.

This is the story of what happened when the king decided to make more coins out of the same silver, who gained from it and who paid. I follow England from 1530 to 1570 with the Bank of England's "A millennium of macroeconomic data", and end with the recoinage of 1696, when the country tried the same thing in reverse.

## A King Who Paid His Wars at the Mint

English silver coin had been sterling, 92.5% silver, for centuries, and people trusted a shilling to hold the silver it was supposed to. In 1544 the mint started to put less silver in each coin, and it kept cutting. After Henry died in 1547 his son Edward VI, a boy of nine, became king, and the men who ruled in his name carried on until the coins held only a quarter silver.[^mint] Somebody who brought old coin or silver to the mint got back more coins than before, each with less silver in it, and the Crown kept the rest. The face value of all the coin in England, with a shilling counted as a shilling whatever it was made of:

{% capture code_coin %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Coin in circulation outside the Bank of England", "Population (England)"]
)
data.index = data.index.astype(str)

# coin is in millions of pounds and the population in thousands: shillings of coin per person
coin = data["Coin in circulation outside the Bank of England"]
coin_per_head = coin * 1_000_000 / (data["Population (England)"] * 1_000) * 20

# the last year with less coin than 1543, and the first year with more than 1550
last_year_lower = coin.loc[:"1542"][coin.loc[:"1542"] < coin.loc["1543"]].index[-1]
first_year_higher = coin.loc["1551":][coin.loc["1551":] > coin.loc["1550"]].index[0]

coin = coin.loc["1530":"1570"]
coin_per_head = coin_per_head.loc["1530":"1570"]
```
{% endcapture %}
{% include ft-chart.html id="gd-coin" src="/assets/data/article-charts.json" label="Coin in circulation in England in millions of pounds and in shillings per head, 1530 to 1570" code=code_coin mcp="How much coin was in circulation in England in each year from 1530 to 1570 according to the Bank of England's millennium of macroeconomic data, and how many shillings is that per head of the population of England?" %}

**In seven years the coin in England went from about one million pounds to about two million.**

For the Crown it worked like a tax that needed no vote. The historian C. E. Challis put the mints' profit over those years at more than all the coin in England had been worth before the debasement, and that profit paid for over a third of what the wars cost.[^munro] The new coins were so thin on silver that the copper underneath wore through on the highest point of the king's portrait, which earned Henry the nickname Old Coppernose. Next to that, the extra coins did not stay in the treasury. They went out as pay for soldiers and sailors and as payment to the merchants who supplied them, and from there into the rest of the country.

## Prices Went Up and Stayed Up

What a household needed did not change, but the coins it paid with did, and shopkeepers and farmers soon asked for more of them. The price of a household's basket, most of it food, over those forty years:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["Consumer price index", "Consumer price inflation"])
data.index = data.index.astype(str)

# the price level as an index with the average of 1534 to 1543 at 100
prices = data["Consumer price index"]
prices = prices / prices.loc["1534":"1543"].mean() * 100

during, in_1550s, in_1560s = (
    prices.loc["1544":"1551"].mean(), prices.loc["1550":"1559"].mean(), prices.loc["1560":"1569"].mean()
)
highest_before_1551 = prices.loc[:"1550"].max()

# the index ends in 2016, so continue it with the yearly changes of the United Kingdom's consumer prices
economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

recent = economics.get_consumer_price_index(countries=["United Kingdom"], period="yearly")["United Kingdom"]
recent.index = recent.index.astype(str)
to_2025 = pd.concat([prices.loc["1530":"2016"], recent.loc["2017":] / recent.loc["2016"] * prices.loc["2016"]])

# the first and third tab: around the debasement
prices = prices.loc["1530":"1570"]
inflation = data["Consumer price inflation"].loc["1530":"1570"]
```
{% endcapture %}
{% include ft-chart.html id="gd-prices" src="/assets/data/article-charts.json" label="Consumer prices in England, 1530 to 1570 and to 2025, and their yearly change" code=code_prices mcp="How did the consumer price index of England change from 1530 to 1570 in the Bank of England's millennium of macroeconomic data, as an index with the average of 1534 to 1543 at 100, how did it continue to 2016 and the consumer price index of the United Kingdom from 2016 to 2025, and what was consumer price inflation in each year from 1530 to 1570?" %}

**In the 1550s the same basket cost almost three quarters more than in the ten years before the debasement.**

The path was far from smooth, because a basket that is mostly food follows the harvest, and some of the worst years came after failed harvests and not after new coin. Still, people at the time knew where to look. "A Discourse of the Common Weal of this Realm of England", written in 1549, a year of risings in Norfolk and the West Country, and usually attributed to Sir Thomas Smith, named the debasing of the coin as the chief cause of the dearth, as high prices were then called.[^discourse] The government came round to that view. In 1551 it cut the face value of the shilling in two steps to half of what it had been, and prices fell back for a couple of years.

However, prices never fell all the way back to where they had been before 1544. The higher level stayed, and later centuries built on top of it, very slowly at first and fast in the twentieth century. In 2025 consumer prices in the United Kingdom were more than 700 times their level of the ten years before Henry's first debased coins.

## Prices Followed the Number of Coins

If prices had followed only the amount of silver in each coin, they could have more than tripled. They rose far less, and the reason lies in how money works. All the coin in the country, multiplied by the number of times each coin is spent in a year (its velocity), pays for everything the economy produces at the prices of the day. If output and velocity stay about the same, more coins can only mean higher prices. Coin, real output and the price of everything produced:

{% capture code_quantity %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Coin in circulation outside the Bank of England",
        "Real GDP of England at market prices",
        "GDP deflator at market prices",
        "Nominal GDP of England at market prices",
    ]
)
data.index = data.index.astype(str)
data = data[[column for column in data.columns if "growth rate" not in column]]

# velocity: how many times a year the coin stock paid for the output of the economy
data["Velocity"] = data["Nominal GDP of England at market prices"] / data["Coin in circulation outside the Bank of England"]
velocity = data["Velocity"].loc["1530":"1570"]

# as an index with the average of 1534 to 1543 at 100
index = data / data.loc["1534":"1543"].mean() * 100
last_years, in_1550s, in_1560s = (
    index.loc["1547":"1551"].mean(), index.loc["1550":"1559"].mean(), index.loc["1560":"1569"].mean()
)
index = index.drop(columns=["Nominal GDP of England at market prices", "Velocity"]).loc["1530":"1570"]

# the profit of the mints (Challis, 1967: about 1.285 million pounds) against the output of 1544 to 1551
share_of_output = 1.285 / data["Nominal GDP of England at market prices"].loc["1544":"1551"].sum()
```
{% endcapture %}
{% include ft-chart.html id="gd-quantity" src="/assets/data/article-charts.json" label="Coin in circulation, real GDP, the GDP deflator and the velocity of coin in England, 1530 to 1570" code=code_quantity mcp="Using the Bank of England's millennium of macroeconomic data, how did coin in circulation, real GDP of England and the GDP deflator change from 1530 to 1570, each compared with its average of 1534 to 1543, and what was nominal GDP of England divided by coin in circulation in each year?" %}

**Prices rose with the number of coins people held, and the mint had not quite doubled that number.**

In the 1550s the coin stock was about two thirds larger than in the ten years before the debasement, and the price of everything produced had risen almost as much, while output hardly grew and velocity ended close to where it started. Part of the new coin never stayed in England. Good old coins were melted or sent abroad, where they were worth more than their face value at home. The merchant Thomas Gresham, who handled the Crown's loans in Antwerp, wrote to Elizabeth I in 1558 that the debasement "was the occasion that all your fine gold was conveyed out of this your realm".[^gresham] Bad money driving out good was later named Gresham's law after him.

The new coin also took a few years to reach prices. Money paid to soldiers and suppliers first had to be spent, and spent again, across the rest of the economy, and in the last years of the debasement prices still lagged behind the coin. When Elizabeth called in the base coin in 1560 and had it struck again as sterling, the coin stock shrank by about 15% within a year. Prices did not follow it down, because the coin that was left changed hands faster.

## The People on a Day Wage Paid for It

The Crown gained, but somebody had to pay, and that was mostly the people who lived off a wage. The real wage is the day wage of a labourer divided by the price of the basket, so it says what a day of work bought, and it moves with both pay and prices:

{% capture code_wages %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real consumption wages", "Earnings per head", "Consumer price index"]
)
data.index = data.index.astype(str)

# the last year in which the real wage was as low as in 1556
wage = data["Real consumption wages"]
last_year_as_low = wage.loc[:"1555"][wage.loc[:"1555"] <= wage.loc["1556"]].index[-1]

# as an index with the average of 1534 to 1543 at 100
index = data / data.loc["1534":"1543"].mean() * 100
in_1550s, in_1560s = index.loc["1550":"1559"].mean(), index.loc["1560":"1569"].mean()
index = index.loc["1530":"1570"]
```
{% endcapture %}
{% include ft-chart.html id="gd-wages" src="/assets/data/article-charts.json" label="Real consumption wages, earnings per head and consumer prices in England, 1530 to 1570" code=code_wages mcp="Using the Bank of England's millennium of macroeconomic data, how did real consumption wages, earnings per head and the consumer price index of England change between 1530 and 1570 compared with their average of 1534 to 1543?" %}

**A day of work bought almost a fifth less in the 1550s than before the debasement.**

Pay did rise, but it came late. Employers raised wages only once prices had already climbed, and in the meantime a labourer's family paid more for bread with the same number of coins. The worst year was 1556, after two failed harvests on top of the higher prices, when a day of work bought less than at any time since 1370, in the decades when [the Black Death made labour scarce and doubled English real wages](/articles/black-death-economic-effects). The data cannot separate the coin from the harvest in that year.

In the 1560s wage earners won back most of what they had lost, as pay caught up. Anybody with an income fixed in money did not. A landlord on a long lease or a lender who was repaid after the debasement got the agreed number of pounds, and each pound bought not much more than half of what it had. The Crown was the largest debtor and the largest buyer in the country, so it gained on both sides.

## Then and Now: In 1696 England Took Coin Away and Prices Held at First

A century and a half later England did the opposite. By 1695 the old hand-struck silver coins had been clipped at the edges for decades and held far less silver than their face value said. In 1696 Parliament called them in to be struck again at the full standard, with Isaac Newton newly arrived at the mint, and this time the state carried the loss.[^recoinage] Coin and consumer prices around the recoinage:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Coin in circulation outside the Bank of England",
        "Consumer price index",
        "Nominal GDP of England at market prices",
    ]
)
data.index = data.index.astype(str)

# velocity: how many times a year the coin stock paid for the output of the economy
velocity = data["Nominal GDP of England at market prices"] / data["Coin in circulation outside the Bank of England"]
velocity = velocity.loc["1690":"1705"]

# as an index with 1695 at 100, the last year before the recoinage
index = data[["Coin in circulation outside the Bank of England", "Consumer price index"]]
index = index / index.loc["1695"] * 100
index = index.loc["1690":"1705"]
```
{% endcapture %}
{% include ft-chart.html id="gd-then-now" src="/assets/data/article-charts.json" label="Coin in circulation, consumer prices and the velocity of coin in England, 1690 to 1705" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, how did coin in circulation and the consumer price index of England change from 1690 to 1705, as an index with 1695 at 100, and what was nominal GDP of England divided by coin in circulation in each year?" %}

**More than a quarter of the coin disappeared in two years, and prices were still a little higher at the end of them.**

So putting more coin into the economy had raised prices, while taking a large part of it away did not bring them down in the first years. Prices did fall from 1700, after part of the coin had come back, and from 1701 to 1705 they were well below their level of 1695. My reading is that the two operations differ in who held the money and what they did with it. Henry spent every new coin on soldiers, ships and supplies, so it arrived in the economy as extra spending. In 1696 people handed in their coin and had to wait for the mint, and in the meantime they paid each other with credit and paper. The Bank of England had opened two years earlier, and the government issued Exchequer bills that passed from hand to hand like money.[^bills] None of that credit or paper is in the coin stock. The data shows what happened in both periods, and the cause is my interpretation.

For anyone who looks at a state that pays its bills with new money, the route the money takes says more than the amount created. The series to follow are the money stock at face value, the spending it pays for and velocity, because prices only move once the new money is spent. And what Henry's new money did to the price level was never undone, although the silver was back in the coin ten years after the last debased coins were struck.

[^mint]: [The Royal Mint, debasement and Tudor coinage](https://www.royalmint.com/collect/coin-history-and-tradition/debasement-and-tudor-coinage/){:target="_blank"}
[^munro]: [John Munro, The Coinages and Monetary Policies of Henry VIII, summarising Challis (University of Toronto working paper 417)](https://www.economics.utoronto.ca/public/workingPapers/tecipa-417.pdf){:target="_blank"}
[^discourse]: [Gonville and Caius College library, on "A Discourse of the Common Weal"](https://www.cai.cam.ac.uk/library/featured-books/commons-and-commonweal){:target="_blank"}
[^gresham]: [John Burgon, The Life and Times of Sir Thomas Gresham (1839), in modern spelling](https://archive.org/details/lifetimesofsirth01burguoft){:target="_blank"}
[^recoinage]: [University of Oxford, Newton and the Mint: the Great Recoinage](https://newtonandthemint.history.ox.ac.uk/great-recoinage/the-great-recoinage){:target="_blank"}
[^bills]: [Bank Underground, "New money, old money", 12 March 2024](https://bankunderground.co.uk/2024/03/12/new-money-old-money/){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1530 to 1570 and 1690 to 1705 for England, with the full coin and real wage series for the comparisons with earlier years. The long price index uses the same dataset up to 2016 and the United Kingdom's consumer prices in the Global Macro Database from 2017 to 2025.

**How the series is built:** coin in circulation is the estimate of Nuno Palma, the face value of the gold and silver coin in the country, built from mint output and benchmark counts. The consumer price index follows a basket of food, fuel and clothing, and the real consumption wage divides the day wage of labourers by it. Real GDP is rebuilt per sector from manorial, tithe, trade and probate records. Population is interpolated between benchmark years before 1541.

**What I did to it:** I indexed every series to its average of 1534 to 1543, the ten years before the first debased coins were issued, and compared averages over ten years, because single years move with the harvest. Coin per head is the coin stock divided by the population of England, in shillings, 20 of which made a pound. Velocity is nominal GDP divided by the coin in circulation. To bring the price index to 2025, I continued the value of 2016 with the yearly changes of the Global Macro Database. For the recoinage I set 1695 to 100. The silver content of the coinage, the profit of the mints and the cost of the wars are quoted from Munro's summary of Challis. None of them is in the dataset.

**Limits:** all figures are reconstructions, and the coin stock is the weakest of them. It leaves out credit, which shows up here as higher velocity. The real wage is that of a labourer paid by the day and assumes the same number of working days in every year. The harvest moves prices by 20% or more in single years, so the effect of the coin can only be read from averages. Measured from the single year 1543, prices in 1551 were 68% higher. The coin series stays near £2.0 million in 1552, so it does not show the cut in the face value of the shilling in 1551.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** C. E. Challis, "[The Debasement of the Coinage, 1542-1551](https://www.jstor.org/stable/2593065){:target="_blank"}" (Economic History Review, 1967), the count of what the mints struck and what the Crown earned. John Munro, "[The Coinages and Monetary Policies of Henry VIII (r. 1509-1547): Contrasts between Defensive and Aggressive Debasements](https://www.economics.utoronto.ca/index.php/index/research/workingPaperDetails/417){:target="_blank"}" (University of Toronto working paper 417, 2010), with every change of the standard in one table. Ling-Fan Li, "[After the Great Debasement, 1544-51: Did Gresham's Law Apply?](https://researchonline.lse.ac.uk/id/eprint/27874/1/WP126.pdf){:target="_blank"}" (LSE Economic History working paper 126, 2009), on the exchange rate with Antwerp and the good coin that stayed. Nuno Palma, "[Reconstruction of money supply over the long run: the case of England, 1270-1870](https://ideas.repec.org/a/bla/ehsrev/v71y2018i2p373-392.html){:target="_blank"}" (Economic History Review, 2018), the source of the coin series.

{% include ft-charts-script.html %}

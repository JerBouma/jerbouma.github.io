---
title: "The Great Debasement: How Henry VIII Doubled England's Coin"
seo_title: "Great Debasement of Henry VIII: Coin, Prices and Wages"
date: 2027-06-08 15:00:00 +0200
last_modified_at: 2027-06-08
permalink: /articles/great-debasement-henry-viii
excerpt: "Between 1543 and 1550 the face value of the coin in England went from £1.02 million to £2.03 million. Prices in the 1550s averaged 72% above their level before the debasement, and pay rose 40%."
description: "The Great Debasement of Henry VIII in numbers: the coin stock doubled between 1543 and 1550, prices rose 72% and a day of work bought 18% less in the 1550s."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "To pay for his wars Henry VIII had the mint strike more coins from the same silver. The Bank of England's millennium of data shows what that did to prices, and to the people who lived off a day wage."
key_points:
  - "The face value of the coin in circulation in England went from £1.02 million in 1543 to £2.03 million in 1550, while the silver in a coin was cut from 92.5% to 25%."
  - "Consumer prices in the 1550s averaged 72% above their level of 1534 to 1543 and earnings per head 40%, so a day of work bought 18% less."
  - "Restoring the silver in 1560 and 1561 did not bring the old prices back: the coin stock shrank 15% in a year and prices in the 1560s averaged 81% above the level before the debasement."
cover:
  image: /assets/images/articles/great-debasement-henry-viii/cover.jpg
  alt: "Henry VIII sits on a throne under a gold canopy with his son Edward and Jane Seymour beside him, and his daughters Mary and Elizabeth stand between gilded columns on either side."
  credit: "British School, The Family of Henry VIII, around 1545, Royal Collection, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Family_of_Henry_VIII_c_1545.jpg"
  position: "50% 55%"
  creator: "British School, 16th century"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1543 the gold and silver coin in circulation in England had a face value of £1.02 million. By 1550 it was £2.03 million, almost double, while the economy produced 5% more than seven years earlier.

Where did a second million pounds come from? Henry VIII and the government of his son Edward VI had the mint strike more coins from the same silver, and spent the difference on wars with France and Scotland. Prices in the 1550s averaged 72% above their level of the ten years before, and pay rose 40%, so a day of work bought 18% less. It is an early and well-documented case of a state that pays its bills by creating money, and it shows who ends up paying for that. I follow England from 1530 to 1570 with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", and set it next to the recoinage of 1696, when the silver was put back into the coin.

## The Coin Stock Doubled in Seven Years

The coin stock had been shrinking for 15 years before it doubled. Coin in circulation is the face value of all gold and silver coin in the country, so a shilling counts as a shilling whatever it is made of. The stock in millions of pounds, with the amount per head on the second tab:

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

**The coin in circulation went from £1.02 million in 1543 to £2.03 million in 1550, which is from 7.1 to 13.5 shillings a head.** The stock of 1543 was the smallest since 1508, and the level of 1550 was not passed again until 1573.

The mint did it by putting less silver in each coin. English silver coin had been sterling, 92.5% silver, for centuries. Henry cut the standard to 75% in May 1544, 50% in 1545 and 33.3% in 1546, and after several changes in both directions the government of Edward brought it to 25% in April 1551. Somebody who brought old coin or silver to the mint got back more coins by count with less silver in them, and the Crown kept the rest. Historians call it the [Great Debasement](https://www.royalmint.com/collect/coin-history-and-tradition/debasement-and-tudor-coinage/){:target="_blank"}.

For the Crown it worked like a tax that needed no vote in parliament. The historian C. E. Challis counted a profit for the mints of about £1.29 million between July 1542 and September 1551, as [John Munro summarises his tables](https://www.economics.utoronto.ca/public/workingPapers/tecipa-417.pdf){:target="_blank"}, which is more than all the coin in England had been worth in 1543. It comes to 1.9% of everything the economy produced in the eight years from 1544 to 1551, and it covered over a third of the roughly £3.5 million that the wars cost in those years. The new coins were so thin on silver that the copper wore through on the highest point of the king's portrait, which gave Henry the nickname Old Coppernose.

## Prices Settled 72% Higher

The extra coin went into prices. The consumer price index is the price of a household's basket, most of it food. With the average of 1534 to 1543 at 100, the second tab runs the same index to 2025 and the third has the change on the year before:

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

**In the 1550s the index averaged 172, which is 72% above the ten years before the debasement.** The peak of the debasement itself was 1551, at 182, the highest value the series had reached up to then.

The path was far from smooth, because the basket is mostly food and food follows the harvest. Prices fell 26.0% in 1547, when the coin stock grew by a fifth, and the highest years of the whole period, 1556 and 1557, came after two failed harvests and not after new coin.

I therefore read the chart in averages over several years, and those leave little doubt, as prices averaged 134 in the eight years of the debasement, 172 in the 1550s and 181 in the 1560s.

People at the time drew the same conclusion. "[A Discourse of the Common Weal of this Realm of England](https://www.cai.cam.ac.uk/library/featured-books/commons-and-commonweal){:target="_blank"}", written in 1549 and attributed to Sir Thomas Smith, called the debasing of the coin the chief cause of the dearth. The government came round to that view. In July and August 1551 it cried the shilling down from twelve pence to nine and then to six, and prices fell 11.3% in 1552 and 9.6% in 1553.

The higher price level stayed, and over the next three and a half centuries it rose slowly, with falls along the way. In 1914 the index stood at 669, under four times its average of the 1560s. Most of the rise came afterwards, and in 2025 consumer prices were 725 times as high as in the ten years before the debasement.

## Prices Followed the Number of Coins and Not the Silver

The standard of April 1551 was 27% of sterling, so on the silver in a coin alone prices could have more than tripled, while in practice they rose 72%. The equation of exchange shows why: the stock of money times the number of times it is spent in a year, its velocity, equals the price level times real output. Coin in circulation, real GDP and the GDP deflator, which is the price of everything produced:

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

**Between the average of 1534 to 1543 and the 1550s the coin in circulation grew 68%, real GDP 6% and the GDP deflator 64%.** Velocity ended where it started, 2% higher. Prices followed the number of coins people held, and the mint had less than doubled that number.

Much of the good coin left the country or the circulation. The merchant Thomas Gresham wrote to Elizabeth I in 1558 that the debasement had halved the pound in Antwerp, from 26 shillings and 8 pence Flemish to 13 shillings and 4 pence, and that this "was the occasion that all your fine gold was conveyed out of this your realm" ([Burgon, 1839](https://archive.org/details/lifetimesofsirth01burguoft){:target="_blank"}, in modern spelling). Bad money driving out good has been called [Gresham's law](https://eh.net/encyclopedia/greshams-law/){:target="_blank"} since 1858.

The new coin did not reach prices at once. In the last five years of the debasement, 1547 to 1551, the coin stock averaged 63% above the base and the deflator 33%, with velocity 13% lower. Money that the Crown paid to soldiers and suppliers took a few years to be spent through the rest of the economy.

Putting the silver back did not undo any of it. After a proclamation of 27 September 1560 Elizabeth I called in the base coin and had it struck again as sterling within about a year, and the coin stock went from £1.71 million in 1560 to £1.45 million in 1561, a fall of 15%. Prices did not follow. In the 1560s the deflator averaged 177 with the coin stock at 147, because the same coin was spent faster: velocity was 49% above its level before the debasement.

## Pay Rose 40% and Prices 72%

The people who paid for the wars in the end were those who lived off a wage. The real consumption wage is the day wage of a labourer divided by the price of the basket, so it says what a day of work bought. The second tab splits it into earnings per head and consumer prices:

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

**In the 1550s earnings per head averaged 140 and prices 172, so the real wage averaged 82: a day of work bought 18% less than before the debasement.**

Pay did rise, but it came late. Earnings stood at 117 in 1549, when the coin stock was already at 165.

The worst year was 1556, with the real wage at 68. A day of work had not bought so little since 1370, in the decades in which [the Black Death made labour scarce and doubled English real wages](/articles/black-death-economic-effects). That year has two causes that the data cannot separate, a price level raised by the coin and a failed harvest on top of it.

Wage earners made up most of the loss in the 1560s, when earnings averaged 167 and the real wage 92. Anybody with a fixed income in money did not. A landlord on a long lease or a lender who was repaid in 1560 got the same number of pounds as agreed, and each pound bought 42% less than in the ten years before the debasement. The Crown was the largest debtor and the largest buyer in the country, and it gained on both sides.

## Then and Now: In 1696 a Quarter of the Coin Left and Prices Stayed

England repeated the operation in reverse a century and a half later. By 1695 the old hammered silver coin had been clipped at the edges for decades and held far less silver than its face value said. An act of 13 January 1696 [called it in to be struck again at the old standard](https://newtonandthemint.history.ox.ac.uk/great-recoinage/the-great-recoinage){:target="_blank"}, and this time the state carried the loss, which a later official estimate put at no less than £2.7 million. Coin in circulation and consumer prices around the recoinage, with 1695 at 100, and velocity on the second tab:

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

**The coin in circulation fell from £12.3 million in 1695 to £8.9 million in 1697, a fall of 28%, and consumer prices rose 5.3%.**

Velocity went from 5.4 to 7.8, so the coin that was left did 45% more work.

Doubling the coin had raised prices by 72%, while taking a quarter of it away did not lower them at all. My reading is that the two operations differ in who holds the money afterwards. Henry spent every new coin on soldiers, ships and supplies, so it arrived in the economy as extra spending. In 1696 people handed in coin and had to wait for the mint, and in the meantime they paid each other with credit and paper. The Bank of England had opened in 1694, and in 1696 the government [launched Exchequer bills as a paper currency](https://bankunderground.co.uk/2024/03/12/new-money-old-money/){:target="_blank"}. Neither is in the coin stock. The data shows the outcome in both periods, and the cause is my interpretation.

For anyone who looks at a state that finances itself with new money, the route the money takes says more than the amount created. The series to follow are the money stock at face value, the spending it pays for and velocity, because prices only move once the new money is spent. What the new money did to the price level was permanent. After 1548 the price index never came back to its level of 1543, although the silver was back in the coin from 1561.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1530 to 1570 and 1690 to 1705 for England, with the full coin and real wage series for the comparisons with earlier years. The long price index uses the same dataset up to 2016 and the United Kingdom's consumer prices in the Global Macro Database from 2017 to 2025.

**How the series is built:** coin in circulation is the estimate of Nuno Palma, the face value of the gold and silver coin in the country, built from mint output and benchmark counts. The consumer price index follows a basket of food, fuel and clothing, and the real consumption wage divides the day wage of labourers by it. Real GDP is rebuilt per sector from manorial, tithe, trade and probate records. Population is interpolated between benchmark years before 1541.

**What I did to it:** I indexed every series to its average of 1534 to 1543, the ten years before the first debased coins were issued, and compared it with averages of ten years, because single years move with the harvest. Coin per head is the coin stock divided by the population of England, in shillings of which 20 made a pound. Velocity is nominal GDP divided by the coin in circulation. To bring the price index to 2025, I continued the value of 2016 with the yearly changes of the Global Macro Database. For the recoinage I set 1695 to 100. The silver content of the coinage, the profit of the mints and the cost of the wars are quoted from Munro's summary of Challis, and the cost of the recoinage of 1696 from Ruding's "Annals of the Coinage" (1817). None of them is in the dataset.

**Limits:** all figures are reconstructions, and the coin stock is the weakest of them. It leaves out credit, which shows up here as higher velocity. The real wage is that of a labourer paid by the day and assumes the same number of working days in every year. The harvest moves prices by 20% or more in single years, so the effect of the coin can only be read from averages. Measured from the single year 1543, prices in 1551 were 68% higher. The coin series stays near £2.0 million in 1552, so it does not show the crying down of the shilling in 1551.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** C. E. Challis, "[The Debasement of the Coinage, 1542-1551](https://www.jstor.org/stable/2593065){:target="_blank"}" (Economic History Review, 1967), the count of what the mints struck and what the Crown earned. John Munro, "[The Coinages and Monetary Policies of Henry VIII (r. 1509-1547): Contrasts between Defensive and Aggressive Debasements](https://www.economics.utoronto.ca/index.php/index/research/workingPaperDetails/417){:target="_blank"}" (University of Toronto working paper 417, 2010), with every change of the standard in one table. Ling-Fan Li, "[After the Great Debasement, 1544-51: Did Gresham's Law Apply?](https://researchonline.lse.ac.uk/id/eprint/27874/1/WP126.pdf){:target="_blank"}" (LSE Economic History working paper 126, 2009), on the exchange rate with Antwerp and the good coin that stayed. Nuno Palma, "[Reconstruction of money supply over the long run: the case of England, 1270-1870](https://ideas.repec.org/a/bla/ehsrev/v71y2018i2p373-392.html){:target="_blank"}" (Economic History Review, 2018), the source of the coin series.

{% include ft-charts-script.html %}

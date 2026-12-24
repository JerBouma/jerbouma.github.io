---
title: "The Great Recoinage of 1696: New Silver in a Crisis"
seo_title: "Great Recoinage of 1696: Clipped Coins, War and Wages"
date: 2034-09-26 15:00:00 +0200
last_modified_at: 2034-09-26
permalink: /articles/great-recoinage-1696
excerpt: "In 1696 England called in its clipped silver coins in the middle of a war and a run of bad harvests. The coin in circulation fell by more than a quarter in two years."
description: "The Great Recoinage of 1696 in numbers: clipped coins at half their weight, coin in circulation down 28% in two years and real wages a quarter lower by 1699."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "By 1695 the silver coins of England held about half the silver they were meant to. Parliament chose to make them whole again, at the worst possible moment."
cover:
  image: /assets/images/articles/great-recoinage-1696/cover.jpg
  alt: "Portrait of Isaac Newton in his late fifties, with long grey-brown curls, a white shirt open at the neck and a dark red robe, against a dark background."
  credit: "Godfrey Kneller, Sir Isaac Newton, 1702, National Portrait Gallery, London, public domain (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Sir_Isaac_Newton_by_Sir_Godfrey_Kneller,_Bt.jpg"
  position: "50% 40%"
  creator: "Godfrey Kneller"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1695 the Treasury in London had a problem it could weigh. The bags of silver coin that arrived at the Exchequer for taxes and loans "commonly want about one half of their due weight", its officials reported to the Lords Justices: a hundred pounds in coin that should have weighed over 32 pounds troy came in at 16 or 18.[^treasury] Clippers had been shaving silver from the edges of the old hand-struck coins for decades, and a gold guinea, which used to change hands for 21 shillings and sixpence, now went for 30.

This is the story of how England decided to remake its silver coinage in the middle of a war with France and a run of bad harvests, and what that did to the money people had and to what a day of work could buy. I follow England from 1680 to 1710 with the Bank of England's "A millennium of macroeconomic data", and end with the gold recoinage of 1774, which went through without a crisis.

## A War Paid For in Silver

From 1689 England was at war with Louis XIV's France, in what became the Nine Years' War. William III, who had taken the throne in the revolution of 1688, kept large armies in the Low Countries, and they had to be paid there. That meant buying foreign money with English coin, and since silver bought more abroad than at home, it was mostly silver that left the country.[^bu] Taxes did not cover the war, and the gap widened as it went on:

{% capture code_war %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Public Sector Net Lending(+)/Borrowing(-)", "Nominal GDP of England at market prices"]
)
data.index = data.index.astype(str)

# borrowing as a positive share of nominal GDP (the series is negative when the state borrows)
borrowing = -data["Public Sector Net Lending(+)/Borrowing(-)"] / data["Nominal GDP of England at market prices"]
borrowing = borrowing.loc["1689":"1700"]
```
{% endcapture %}
{% include ft-chart.html id="grc-war" src="/assets/data/article-charts.json" label="Government borrowing of England as a share of its GDP, 1689 to 1700" code=code_war mcp="Using the Bank of England's millennium of macroeconomic data, how much did the public sector of England borrow in each year from 1689 to 1700 as a share of nominal GDP of England?" %}

**In 1696 the state borrowed about 5% of everything England produced, the most of the war.**

That borrowing is also why [the Bank of England was founded in 1694](/articles/founding-of-the-bank-of-england), when a group of lenders gave the government a large loan in return for a charter. The war sent money out of the country while taxpayers had to hand over more of it, and the clipped coin made both harder. A merchant who had to send money abroad melted down or shipped the few heavy coins he could find, and paid at home with the light ones, because a shilling was accepted as a shilling at the Exchequer whatever it weighed, so the good coin left and the bad coin stayed.

## Parliament Chose the Old Standard

There were two ways to fix the coin. William Lowndes, the Secretary to the Treasury, proposed to strike new coins with less silver in them, close to what the clipped coins really held, so that nobody would lose much in the exchange, much as Henry VIII had once [put less silver in each coin](/articles/great-debasement-henry-viii) to pay for his wars. The philosopher John Locke answered that a pound was a fixed weight of silver and should stay one. Changing it would cheat everybody who was owed money, landlords and lenders first, and in his own calculation a pound was 1,860 grains of sterling silver.[^locke] Parliament sided with Locke, and in January 1696 an Act ordered all the old hammered coin to be called in and struck again at the full Elizabethan standard.[^theories]

The coin was taken off people faster than the mint could replace it. Clipped coin stopped being legal tender in May 1696 and was no longer taken for taxes from late June.[^nyfed] The money in people's hands:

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

fall = coin.loc["1697"] / coin.loc["1695"] - 1

coin = coin.loc["1680":"1710"]
coin_per_head = coin_per_head.loc["1680":"1710"]
```
{% endcapture %}
{% include ft-chart.html id="grc-coin" src="/assets/data/article-charts.json" label="Coin in circulation in England in millions of pounds and in shillings per head, 1680 to 1710" code=code_coin mcp="How much coin was in circulation in England in each year from 1680 to 1710 according to the Bank of England's millennium of macroeconomic data, and how many shillings is that per head of the population of England?" %}

**Between 1695 and 1697 the coin in circulation fell by more than a quarter, from about £12 million to under £9 million.**

The summer of 1696 was the worst of it. On 4 May, the day the old coin lost its legal tender, depositors queued at the Bank of England to take out their money in silver, and two days later the Bank stopped paying out. It could not pay in full again until October.[^nyfed] Its directors called "the present want of specie" the "common calamity of the whole nation".[^bu] The army abroad became hard to pay, and at home trade ran on promises to pay. The government tried to fill the gap with Exchequer bills, paper that could be handed on like money, but at first only a small part of what was planned found takers. From 1696 to the end of 1699 the London mint and temporary mints in the country struck about £6.8 million in new silver coin,[^act] with Isaac Newton, who arrived at the Tower as Warden of the Mint in 1696, chasing the clippers and forgers.

The economy shrank for three years running, and only after the peace of Ryswick in September 1697 did the pressure ease. The coin stock was back above £10 million by 1699, which was still less than before the recoinage.

## Bread Became Dearer and Pay Stood Still

While the coin was being remade, the weather did its own damage. The 1690s were one of the coldest decades of the little ice age, and harvests failed several times across northern Europe, with famine in France and Scotland. In England food grew expensive without people starving in large numbers. A labourer's pay hardly moved, so the price of the basket decided what a day of work bought. Food prices climbed through the decade while pay stayed where it was:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price index", "Earnings per head", "Real consumption wages"]
)
data.index = data.index.astype(str)
data = data[["Consumer price index", "Earnings per head", "Real consumption wages"]]

# as an index with the average of 1680 to 1689 at 100, the ten years before the war
index = data / data.loc["1680":"1689"].mean() * 100
index = index.loc["1680":"1710"]

wage_change = index.loc["1699", "Real consumption wages"] / index.loc["1692", "Real consumption wages"] - 1
```
{% endcapture %}
{% include ft-chart.html id="grc-prices" src="/assets/data/article-charts.json" label="Consumer prices, earnings per head and real consumption wages in England, 1680 to 1710, average of 1680 to 1689 = 100" code=code_prices mcp="Using the Bank of England's millennium of macroeconomic data, how did the consumer price index, earnings per head and real consumption wages of England change from 1680 to 1710, compared with their average of 1680 to 1689?" %}

**By 1699 a day of work bought about a quarter less than in 1692.**

Prices kept rising after the coin had started to shrink, and they only fell back when the harvests recovered in 1700. That makes it hard to blame the recoinage for the dearness, since less coin should if anything have pushed prices down. My reading is that the harvests set the price of bread, and the shortage of coin hit in another way: it made it hard to pay and be paid at all, which hurt trade and output more than prices. The data shows the timing, and the cause is my interpretation.

Once the harvests were good again, the loss was soon made up. In the first years of the new century a day of work bought more than in the 1680s, with the same pay and cheaper food, until the hard winter of 1709 brought dear bread back.

## Locke's Pound Kept Its Silver for 120 Years

The recoinage did what Parliament wanted. The new milled coins had a raised edge that showed at once if anyone clipped them, and the pound held its 1,860 grains of silver from then on. However, the mint valued gold a little too high against silver compared with the rest of Europe, so a full-weight silver coin was worth more as metal abroad than as money at home. The new coins went the same way as the old good ones and were melted and shipped out. When Newton, by then Master of the Mint, set the guinea at 21 shillings in 1717, gold became the money of England in practice, and the Coinage Act of 1816 made it so in law and put less silver in the shilling.[^theories]

The silver Locke defended in each pound, about 3.6 troy ounces, has since become worth far more than a pound:

{% capture code_silver %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the World Bank's monthly silver price per troy ounce, in pounds
silver = economics.get_commodity_prices(commodity="Silver", currency="GBP")["Silver"]

# a pound held 1,860 grains of sterling silver (92.5% silver), with 480 grains in a troy ounce
fine_ounces_per_pound = 1860 * 0.925 / 480
silver_in_one_pound = silver * fine_ounces_per_pound
```
{% endcapture %}
{% include ft-chart.html id="grc-silver" src="/assets/data/article-charts.json" label="Price in pounds of the silver in one pound sterling of the 1696 standard, monthly, 1960 to 2025" code=code_silver mcp="What was the monthly price of silver in British pounds from January 1960 to December 2025 according to the World Bank, and what is 3.584 troy ounces of silver worth in each month?" %}

**In December 2025 the silver that made up one pound in 1696 was worth about £167.**

In January 1960, when British coins had not contained any silver for more than a decade, the same amount was worth a little over a pound. Most of the climb since then came in a few jumps of the silver price, and the largest was the last one, in 2025, when its value in pounds almost doubled within the year.

## Then and Now: In 1774 Britain Recoined Its Gold Without a Crisis

Almost eighty years later Britain had the same problem with gold. Worn and light guineas were passing at full value, and in 1774 an Act set a minimum weight for each gold coin, below which it had to be brought in to be melted and struck again.[^mint1774] Set against 1696, the gold recoinage hardly shows:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Coin in circulation outside the Bank of England", "Real GDP of England at market prices"]
)
data.index = data.index.astype(str)
data = data[["Coin in circulation outside the Bank of England", "Real GDP of England at market prices"]]

# by years from the recoinage, with the year before at 100: 1693 to 1700 and 1771 to 1778
then = data.loc["1693":"1700"] / data.loc["1695"] * 100
later = data.loc["1771":"1778"] / data.loc["1773"] * 100
then.index = later.index = range(-2, 6)

coin = pd.DataFrame({"1696": then.iloc[:, 0], "1774": later.iloc[:, 0]})
real_gdp = pd.DataFrame({"1696": then.iloc[:, 1], "1774": later.iloc[:, 1]})

# the balance sheet of the Bank of England as a share of nominal GDP in 1774
bank = economics.get_millennium_of_macroeconomic_data(series="Bank of England Balance sheet (% of nominal GDP)")
bank.index = bank.index.astype(str)
bank_in_1774 = bank.squeeze().loc["1774"]
```
{% endcapture %}
{% include ft-chart.html id="grc-then-now" src="/assets/data/article-charts.json" label="Coin in circulation and real GDP of England by years from the recoinages of 1696 and 1774" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, how did coin in circulation and real GDP of England change from 1693 to 1700 compared with 1695, and from 1771 to 1778 compared with 1773?" %}

**In 1774 the coin stock dipped by about 3% and was back within a year, and output grew in the years after.**

Britain was not yet at war, as the fighting in America only started in 1775, and the harvests were ordinary. Next to that, large payments no longer needed coin. Notes of the Bank of England, and of the country banks that had opened across England, did much of the work that silver had done alone in 1696, and the Bank's balance sheet had grown to about 15% of the country's output. While the old guineas were at the mint, paper kept trade going.

For anyone looking at a state that withdraws or replaces its money, what people can pay with in the meantime says more than the amount taken away. The series to watch are the money people hold next to what can stand in for it (notes, deposits and credit), and trade and output in the months of the exchange. With those in place a recoinage is mostly a job for the mint, as in 1774. Without them, as in 1696, it can bring trade to a halt for the better part of a year.

[^treasury]: [World Gold Council, Key documents in the history of gold: Treasury representation on the price of guineas, 3 July 1695](https://www.gold.org/sites/default/files/documents/1695jul3.pdf){:target="_blank"}
[^locke]: [World Gold Council, Key documents in the history of gold: John Locke's paper on guineas, 1695](https://www.gold.org/sites/default/files/documents/1695.pdf){:target="_blank"}
[^theories]: [University of Oxford, Newton and the Mint: recoinage theories](https://newtonandthemint.history.ox.ac.uk/great-recoinage/recoinage-theories){:target="_blank"}
[^nyfed]: [Federal Reserve Bank of New York, Liberty Street Economics, "Crisis Chronicles: The Not-So-Great Re-Coinage of 1696", 30 September 2013](https://libertystreeteconomics.newyorkfed.org/2013/09/crisis-chronicles-the-not-so-great-re-coinage-of-1696/){:target="_blank"}
[^bu]: [Bank Underground, "New money, old money", 12 March 2024](https://bankunderground.co.uk/2024/03/12/new-money-old-money/){:target="_blank"}
[^act]: [University of Oxford, Newton and the Mint: the Great Recoinage](https://newtonandthemint.history.ox.ac.uk/great-recoinage/the-great-recoinage){:target="_blank"}
[^mint1774]: [Royal Mint Museum, George III](https://www.royalmintmuseum.org.uk/journal/british-monarchs/george-iii/){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1680 to 1710 and 1771 to 1778 for England, and the World Bank's monthly commodity prices (Pink Sheet) for silver in pounds, January 1960 to December 2025.

**How the series is built:** coin in circulation is Nuno Palma's estimate of the face value of the gold and silver coin in the country, built from mint output and benchmark counts. The consumer price index follows a basket of food, fuel and clothing, and the real consumption wage divides the day wage of labourers by it. Earnings per head is average nominal pay. Public sector borrowing is spending minus revenue, and real GDP is rebuilt per sector from historical records.

**What I did to it:** I indexed prices, earnings and the real wage to their average of 1680 to 1689, the ten years before the war, and divided borrowing by nominal GDP of England. Coin per head is the coin stock divided by the population, in shillings. For the two recoinages I set the year before each Act, 1695 and 1773, to 100. The silver in one pound is 1,860 grains of sterling silver at 92.5% silver, or 3.584 troy ounces, multiplied by the monthly silver price in pounds. The weight of the clipped coin, the guinea price and the mint's output are quoted from the sources above and are not in the dataset.

**Limits:** all figures before 1700 are reconstructions, and the coin stock is the weakest of them. It counts coin at face value, so it shows the fall in 1696 and 1697 but not that the old coin held half its silver. It leaves out notes, bills and credit, which mattered far more in 1774 than in 1696. Prices follow the harvest, so single years move by a fifth or more, and the data cannot separate the harvest from the coin. The real wage assumes the same number of working days in every year.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Stephen Quinn, "[Gold, Silver, and the Glorious Revolution: Arbitrage between Bills of Exchange and Bullion](https://ideas.repec.org/a/bla/ehsrev/v49y1996i3p473-490.html){:target="_blank"}" (Economic History Review, 1996), on how the war turned England from importing gold to exporting silver. Nuno Palma, "[Reconstruction of money supply over the long run: the case of England, 1270-1870](https://ideas.repec.org/a/bla/ehsrev/v71y2018i2p373-392.html){:target="_blank"}" (Economic History Review, 2018), the source of the coin series.

{% include ft-charts-script.html %}

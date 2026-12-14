---
title: "The Bank Restriction Act of 1797: 24 Years of Paper Money"
seo_title: "Bank Restriction Act 1797: Prices Rose 73%, Then Fell 37%"
date: 2027-04-27 15:00:00 +0200
last_modified_at: 2027-04-27
permalink: /articles/bank-restriction-act-1797
excerpt: "In 1797 the Bank of England stopped paying gold for its notes, for what was meant to be a short while. It took a generation to go back, and going back hurt as well."
description: "After the Bank Restriction Act of 1797 the Bank of England paid no gold for 24 years. UK consumer prices rose 73% to 1813 and fell 37% by 1822, while consol yields stayed near 5%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A small French landing in Wales was enough to cut the pound loose from gold. The country had to get used to paper money, and then argue its way back."
cover:
  image: /assets/images/articles/bank-restriction-act-1797/cover.jpg
  alt: "An engraving of the Bank of England on Threadneedle Street in London in 1797, a long colonnaded stone front with a carriage and two horses passing and people walking in the street."
  credit: "A View of the Bank of England, Threadneedle Street, London, printed for Bowles & Carver, 1797, New York Public Library, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:A_view_of_the_Bank_of_England,_Threadneedle_Street,_London_(NYPL_Hades-280166-1253467).jpg"
  position: "50% 60%"
  creator: "Bowles & Carver"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In February 1797 Britain had been at war with revolutionary France for four years, and there were constant rumours of an invasion. On a Wednesday late that month four French ships [put some 1,400 men ashore](https://aber.ac.uk/en/news/archive/2023/02/title-262072-en.html){:target="_blank"} near Fishguard in Wales. More than half of them came out of prison, and they surrendered two days later to a smaller force of local militia and volunteers. The scare travelled faster than that. When the news reached London on Saturday, the ministers met at once, and on Sunday the King himself [came in from Windsor](https://www.gold.org/sites/default/files/documents/1797feb27.pdf){:target="_blank"}, which nobody could remember happening before. By the end of that day it was decided that the Bank of England had to stop paying out gold.

Until then, anyone holding one of the Bank's notes could walk in and exchange it for gold coins. The notes were worth something because of that promise, and now the promise was set aside. It was meant to be a short emergency measure. What happens to a country's money when there is nothing behind it any more, and can you go back?

## Paper Money Reached Ordinary People

The French landing was the last push. Gold had been [flowing out of the country](https://hummedia.manchester.ac.uk/schools/soss/economics/discussionpapers/EDP-1808.pdf){:target="_blank"} for a couple of years, to allies who were paid to fight and to France, which was going back to coins after its own paper money had collapsed. A bank in Newcastle had just stopped paying, and worried people all over the country wanted coins in their hands.

On the Monday after the decision, hundreds of London merchants publicly agreed to keep accepting the notes as if nothing had changed. Within days the Bank was allowed to issue notes for small amounts, and the first of £1 and £2 appeared. A pound was about what a labourer earned in a week, so many people now held a banknote for the first time. The cartoonist James Gillray drew the prime minister, William Pitt, courting [an old lady in a dress of banknotes](https://www.bankofengland.co.uk/explainers/who-is-the-old-lady-of-threadneedle-street){:target="_blank"} while he reached for her gold, and the Bank has been called the Old Lady of Threadneedle Street ever since.

The obvious fear was that a bank which no longer has to pay out gold will print and lend without end. Its balance sheet, which is everything it had lent to the government and to merchants plus its gold, shows how far it went:

{% capture code_bank %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

series = [
    "Bank of England Balance sheet (% of nominal GDP)",
    "Nominal UK GDP at market prices",
    "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders",
    "GDP deflator at market prices",
]
data = economics.get_millennium_of_macroeconomic_data(series=series)
data.index = data.index.astype(str)
data = data[series]
data.columns = ["Balance sheet to GDP", "Nominal GDP", "Real GDP", "Deflator"]

# the share is published against this nominal GDP, so the product is the balance sheet in £ million
data["Balance sheet"] = data["Balance sheet to GDP"] * data["Nominal GDP"]

# growth between the suspension and the year prices peaked
change = data.loc["1813"] / data.loc["1797"] - 1
average_share = data["Balance sheet to GDP"].loc["1797":"1821"].mean()
peak_year = data["Balance sheet"].loc["1797":"1821"].idxmax()

data = data.loc["1790":"1825"]
```
{% endcapture %}
{% include ft-chart.html id="br-bank" src="/assets/data/article-charts.json" label="Balance sheet of the Bank of England in millions of pounds and as a share of GDP, 1790 to 1825" code=code_bank mcp="How large was the balance sheet of the Bank of England as a share of nominal GDP in each year from 1790 to 1825 in the Bank of England's millennium of macroeconomic data, and what was the nominal GDP of the United Kingdom in those years?" %}

**By 1813 the Bank had grown to almost twice its size, and so had the economy around it, measured in pounds.**

Compared with the economy it was therefore about as large as before. The Bank [said no to the government more than once](https://hummedia.manchester.ac.uk/schools/soss/economics/discussionpapers/EDP-1808.pdf){:target="_blank"}, even during the war. That doesn't settle the matter, because part of the growth in pounds was simply higher prices, and the figures can't say whether the lending pushed up prices or followed them.

## Bread Became Expensive and Forgers Were Hanged

For most families the price that counted was that of bread. Bad weather ruined part of the harvest at the end of the 1790s and the price of grain [tripled](https://www.campop.geog.cam.ac.uk/blog/2024/08/29/hansel-and-gretel/){:target="_blank"}. Parliament tried to stretch the flour by allowing [only wholemeal bread](https://en.wikipedia.org/wiki/Making_of_Bread,_etc._Act_1800){:target="_blank"}, which people hated so much that the law was gone again within two months. In Sussex a group of women went to a mill and took it out on the miller. Prices in those years, with the change per year and the earnings of workers on the other tabs:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

series = [
    "Consumer price index",
    "Consumer price inflation",
    "GDP deflator at market prices",
    "Earnings per head",
]
data = economics.get_millennium_of_macroeconomic_data(series=series)
data.index = data.index.astype(str)
data = data[series]
data.columns = ["Consumer prices", "Inflation", "Deflator", "Earnings"]

change = data.loc["1813"] / data.loc["1797"] - 1
yearly_inflation = (1 + change["Consumer prices"]) ** (1 / 16) - 1
real_earnings = (1 + change["Earnings"]) / (1 + change["Consumer prices"]) - 1

# measured from the year before the suspension instead
from_1796 = data["Consumer prices"].loc["1813"] / data["Consumer prices"].loc["1796"] - 1

# the years of the restriction in which prices fell
years_of_falling_prices = (data["Inflation"].loc["1797":"1821"] < 0).sum()

# the level of prices in the years after each fall, against 1797
lows = data["Consumer prices"].loc[["1803", "1807"]] / data["Consumer prices"].loc["1797"] - 1

# as an index with 1797 at 100
index = data[["Consumer prices", "Deflator", "Earnings"]]
index = (index / index.loc["1797"] * 100).loc["1790":"1825"]
inflation = data["Inflation"].loc["1790":"1825"]
```
{% endcapture %}
{% include ft-chart.html id="br-prices" src="/assets/data/article-charts.json" label="Consumer price index, GDP deflator and earnings per head in the United Kingdom, 1790 to 1825" code=code_prices mcp="How did the consumer price index, the GDP deflator and earnings per head of the United Kingdom change from 1790 to 1825 in the Bank of England's millennium of macroeconomic data, each as an index with 1797 at 100, and what was consumer price inflation in each of those years?" %}

**By 1813 the cost of living was almost three quarters higher than in 1797, and pay had risen by far less.**

It went up and down with the harvests and the war, so paper money alone can't be the explanation. When better harvests and a short peace came, prices dropped sharply, although they never fell all the way back. The people who lived on wages paid for most of it. Farmers and merchants could sell at the new prices, and anyone with a debt repaid it in pounds that bought less.

The small notes brought misery of their own. They were easy to copy, and they ended up with people who [had never used paper money and often could not read](https://www.bankofengland.co.uk/about/history){:target="_blank"}. Passing on a false one could cost you your life. More than 300 people were hanged for forgery in these years, and in 1819 the artist George Cruikshank made [a mock banknote signed by a hangman](https://www.bankofengland.co.uk/museum/online-collections/banknotes/counterfeit-and-imitation-notes){:target="_blank"} to show what he thought of it.

## Parliament Quarrelled While Lenders Stayed Calm

The emergency measure was extended again and again. The Bank itself had wanted to pay gold again before the first year was over, and [Pitt did not allow it](https://cgr.sbm.qmul.ac.uk/CGRWP67.pdf){:target="_blank"}. Ten years later the Bank and much of the City had grown used to the situation and preferred to keep it.

Others had lost their patience. The economist David Ricardo was among those who [blamed the rising prices on too many banknotes](https://hetwebsite.net/het/schools/bullion.htm){:target="_blank"}, and in 1810 a committee of the House of Commons agreed with them. It wanted the Bank to [pay gold again within two years](https://www.gold.org/sites/default/files/documents/1810jun8.pdf){:target="_blank"}, war or no war. With Napoleon in control of much of Europe, Parliament voted the idea down.

You would expect the people who lent to the government to be the most worried of all. Many held consols, bonds that paid a fixed amount for ever and had no date on which the money came back, so inflation ate straight into what they received. The yield shows what return they asked for:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

series = [
    "Consols / long-term government bond yields",
    "Bank Rate (%, calendar year average)",
]
data = economics.get_millennium_of_macroeconomic_data(series=series)
data.index = data.index.astype(str)
data = data[series]
data.columns = ["Consol yield", "Bank Rate"]

consol_yield = data["Consol yield"]
average_yield = consol_yield.loc["1799":"1821"].mean()
highest_year = consol_yield.loc["1799":"1821"].idxmax()

# the last year before 1797 and the first after 1798 with a yield as high as in 1797
earlier = consol_yield.loc[:"1796"][consol_yield.loc[:"1796"] >= consol_yield.loc["1797"]].index[-1]
later = consol_yield.loc["1799":][consol_yield.loc["1799":] >= consol_yield.loc["1797"]].index[0]

data = data.loc["1790":"1825"]
```
{% endcapture %}
{% include ft-chart.html id="br-yields" src="/assets/data/article-charts.json" label="Yield on consols and Bank Rate, 1790 to 1825" code=code_yields mcp="What were the yield on consols and Bank Rate in each year from 1790 to 1825 in the Bank of England's millennium of macroeconomic data, and what did the consol yield average from 1799 to 1821?" %}

**After the scare of the first two years, lenders were satisfied with a little under 5%, even while prices kept rising.**

My reading is that they expected the old pound to come back. The law said so too: as it stood, the Bank had to pay gold again [six months after a peace treaty](https://www.gold.org/sites/default/files/documents/1810jun8.pdf){:target="_blank"}. Next to that, the Bank had built up its good name over a century, which the historians Patrick O'Brien and Nuno Palma see as [the reason the paper pound worked at all](https://hummedia.manchester.ac.uk/schools/soss/economics/discussionpapers/EDP-1808.pdf){:target="_blank"}. The yields show that lenders were calm and can't prove why.

## The Way Back Was Paid by Those in Debt

Napoleon was beaten at Waterloo in 1815, and the old excuse was gone. It still took until 1819 before a committee led by the young Robert Peel, a later prime minister, got a date through Parliament. The return went in steps, at first [only in bars of gold](https://api.parliament.uk/historic-hansard/commons/1819/may/26/resolutions-respecting-the-resumption-of){:target="_blank"} that no ordinary person would ever ask for. The coins were brought forward to the spring of 1821, because the Bank had collected enough gold and because [fewer small notes meant less forgery](https://api.parliament.uk/historic-hansard/commons/1821/mar/19/bank-cash-payments-bill){:target="_blank"}. A pound was again worth the same weight of gold as before the landing at Fishguard. What that did to prices, pay and output, with the coins in circulation and the long run of prices on the other tabs:

{% capture code_return %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

series = [
    "Consumer price index",
    "Earnings per head",
    "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders",
    "Nominal UK GDP at market prices",
    "Coin in circulation outside the Bank of England",
]
data = economics.get_millennium_of_macroeconomic_data(series=series)
data.index = data.index.astype(str)
data = data[series]
data.columns = ["Consumer prices", "Earnings", "Real GDP", "Nominal GDP", "Coin"]

change = data.loc["1822"] / data.loc["1813"] - 1
real_earnings = (1 + change["Earnings"]) / (1 + change["Consumer prices"]) - 1
since_1797 = data["Consumer prices"].loc["1822"] / data["Consumer prices"].loc["1797"] - 1
by_1820 = data["Consumer prices"].loc["1820"] / data["Consumer prices"].loc["1813"] - 1

# the first year after 1813 with consumer prices above their level of 1813
prices = data["Consumer prices"]
next_higher_year = prices.loc["1814":][prices.loc["1814":] > prices.loc["1813"]].index[0]

# as an index with 1813 at 100
index = data[["Consumer prices", "Earnings", "Real GDP"]]
index = (index / index.loc["1813"] * 100).loc["1813":"1825"]
coin = data["Coin"].loc["1790":"1830"]

# the millennium data ends in 2016, so continue prices with the Global Macro Database
recent = Economics(start_date="2015-01-01", end_date="2025-12-31")
recent = recent.get_consumer_price_index(countries=["United Kingdom"], period="yearly")["United Kingdom"]
recent.index = recent.index.astype(str)
prices_to_2025 = pd.concat([prices.loc["1790":"2016"], recent.loc["2017":] / recent.loc["2016"] * prices.loc["2016"]])
prices_to_2025 = prices_to_2025 / prices.loc["1797"] * 100
```
{% endcapture %}
{% include ft-chart.html id="br-return" src="/assets/data/article-charts.json" label="Consumer price index, earnings per head and real GDP of the United Kingdom from 1813 to 1825, coin in circulation from 1790 to 1830 and consumer prices from 1790 to 2025" code=code_return mcp="Using the Bank of England's millennium of macroeconomic data, how did the consumer price index, earnings per head and real GDP of the United Kingdom change from 1813 to 1825, each as an index with 1813 at 100, and how much coin was in circulation outside the Bank of England in each year from 1790 to 1830? And how did the consumer price index continue from 1790 to 2016 and the consumer price index of the United Kingdom from 2016 to 2025 in the Global Macro Database, as an index with 1797 at 100?" %}

**Between 1813 and 1822 the cost of living fell by more than a third.**

A large part of that came before the law of 1819 was passed, in the years around the end of the war. Pay fell less than prices, so workers who kept their job could buy more than before, and the economy as a whole kept growing.

The pain was on the side of those who had borrowed or rented land when prices were high. They owed the same number of pounds and received far fewer for their crops. In 1822 more than a thousand landowners and farmers in Kent [sent a petition to Parliament](https://api.parliament.uk/historic-hansard/lords/1822/feb/21/agricultural-distress){:target="_blank"}, in which they blamed their taxes and said that the change in the value of money had made these much heavier. Charles Western, a member of the Commons, called the return to gold [one of the most "impolitic, and mischievous measures"](https://api.parliament.uk/historic-hansard/commons/1822/jun/11/resumption-of-cash-payments){:target="_blank"} ever adopted. William Huskisson answered him with the case of someone who had lent money in 1796 and had been paid back in weaker pounds for years. Who had looked after him? Both had a point, I think. A change in the value of money always takes something from one side of a loan and gives it to the other.

The old pound then lasted for most of a century, with prices that moved up and down without going anywhere. They only passed their level of 1813 in 1917, in the middle of another great war. After that the direction was up, and in 2025 the cost of living was about 130 times that of 1797.

## Then and Now: In 1925 Britain Tried It Again

In August 1914 much the same happened as in 1797. Within days of going to war with Germany the government [issued its own notes](https://www.gold.org/sites/default/files/documents/1914aug6.pdf){:target="_blank"} of a pound and ten shillings, and the gold coins disappeared from people's pockets. When the war was over, hardly anyone in power doubted that the old pound had to come back. Winston Churchill, who was in charge of the country's finances, told the House of Commons in 1925 that it had [always been taken "as a matter of course"](https://api.parliament.uk/historic-hansard/commons/1925/apr/28/return-to-gold-standard){:target="_blank"}. Prices after both suspensions, with the pound against the dollar and the yield on consols after 1914 on the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

series = [
    "Consumer price index",
    "$/£ exchange rate",
    "Consols / long-term government bond yields",
]
data = economics.get_millennium_of_macroeconomic_data(series=series)
data.index = data.index.astype(str)
data = data[series]
data.columns = ["Consumer prices", "Dollars per pound", "Consol yield"]

# consumer prices by years since each suspension, with the first year at 100
prices = data["Consumer prices"]
after_1797 = (prices.loc["1797":"1822"] / prices.loc["1797"] * 100).reset_index(drop=True)
after_1914 = (prices.loc["1914":"1931"] / prices.loc["1914"] * 100).reset_index(drop=True)

fall_after_1920 = prices.loc["1923"] / prices.loc["1920"] - 1

later = data[["Dollars per pound", "Consol yield"]].loc["1914":"1931"]
```
{% endcapture %}
{% include ft-chart.html id="br-then-now" src="/assets/data/article-charts.json" label="Consumer price index of the United Kingdom by years since the suspensions of 1797 and 1914, with dollars per pound and the consol yield from 1914 to 1931" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, how did the consumer price index of the United Kingdom change from 1914 to 1931 as an index with 1914 at 100, compared with 1797 to 1822 as an index with 1797 at 100, and what were the dollar to pound exchange rate and the consol yield in each year from 1914 to 1931?" %}

**In 1925 prices were still almost twice as high as before the war, where in 1822 they had come nearly all the way back.**

The old rate against gold was possible again because prices in the United States had gone up as well. Officials knew that the pound [might be somewhat too expensive](https://eprints.whiterose.ac.uk/id/eprint/232472/1/Mr%20Churchill%20%20Mr%20Keynes%20and%20the%20UK%20s%20Re-Entry%20to%20and%20Exit%20from%20the%20Gold%20Standard.pdf){:target="_blank"} and thought the rest would sort itself out. It lasted six years. In the crisis of 1931, with money leaving London, the government [gave up gold](https://api.parliament.uk/historic-hansard/commons/1931/sep/21/gold-standard-amendment-bill){:target="_blank"}, and according to his doctor Churchill later spoke of the return as the biggest blunder of his life.

I would not say that the price level alone decided it, since the world of 1931 had many other problems. It is still the first thing I would look at when a country wants to return to an old promise about its money, whether that is gold or a fixed exchange rate. The further prices have moved away, the more they have to fall to make the old rate fit, and the more people with debts will have to pay for it.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly, 1790 to 1830 and 1914 to 1931: the Bank of England's balance sheet as a share of GDP, nominal and real GDP, the GDP deflator, the consumer price index, earnings per head, the consol yield, Bank Rate, coin in circulation and the dollar exchange rate. For consumer prices up to 2025 I use the same index to 2016 and the Global Macro Database after it.

**How the series is built:** the balance sheet is the consolidated one, at the end of February, as a share of the nominal GDP of Great Britain and Northern Ireland. Consumer prices and earnings are the dataset's spliced long-run series, and GDP before 1870 is reconstructed from output per sector. After 2016 consumer prices follow the yearly changes in the Global Macro Database. The consol yield is the coupon of the 3% consol divided by its yearly average price.

**What I did to it:** I multiplied the balance sheet share by the same nominal GDP series to get it back in millions of pounds. Prices, the deflator and earnings are rebased to 1797 = 100, the year of the suspension, and to 1813 = 100, the year consumer prices peaked. Real earnings are earnings per head divided by the consumer price index. The yearly rate of 3.5% is the compound rate between 1797 and 1813. For the comparison with 1914 both price series start at 100 in the year of the suspension.

**Limits:** consumer prices fell 10.0% in 1797, so the starting year matters: from 1796 the rise to 1813 is 56%. The balance sheet leaves out the notes of the country banks, which grew in number during these years. The yearly averages hide the days of the run in February 1797. The dates of the order in council, the Act, the Bullion Report, Peel's Act, the resumption and the return to gold of 1925 are from the historical literature and are not in the dataset.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Patrick O'Brien and Nuno Palma, "[Danger to the Old Lady of Threadneedle Street? The Bank Restriction Act and the regime shift to paper money, 1797-1821](https://academic.oup.com/ereh/article/24/2/390/5530726){:target="_blank"}" (European Review of Economic History, 2020), which argues that the suspension worked because of the reputation the Bank had built. Pamfili Antipa, "[How Fiscal Policy Affects Prices: Britain's First Experience with Paper Money](https://ideas.repec.org/a/cup/jechis/v76y2016i04p1044-1077_00.html){:target="_blank"}" (Journal of Economic History, 2016), which ties the price level of these years to the outlook for the public finances.

{% include ft-charts-script.html %}

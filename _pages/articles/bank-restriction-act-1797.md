---
title: "The Bank Restriction Act of 1797: 24 Years of Paper Money"
seo_title: "Bank Restriction Act 1797: Prices Rose 73%, Then Fell 37%"
date: 2027-04-27 15:00:00 +0200
last_modified_at: 2027-04-27
permalink: /articles/bank-restriction-act-1797
excerpt: "The Bank of England stopped paying gold for its notes in 1797 and did not resume until 1821. Consumer prices rose 73% up to 1813 and then fell 37% on the way back to gold."
description: "After the Bank Restriction Act of 1797 the Bank of England paid no gold for 24 years. UK consumer prices rose 73% to 1813 and fell 37% by 1822, while consol yields stayed near 5%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the fifth year of the war with France, the Bank of England was told to stop paying gold for its notes. The pound stayed a paper currency for 24 years."
key_points:
  - "Consumer prices in the United Kingdom rose 73% between 1797, the year the Bank of England stopped paying gold for its notes, and 1813, which is 3.5% a year."
  - "The yield on consols was 5.91% in 1797 and averaged 4.65% from 1799 to 1821, so lenders never asked to be paid for the inflation."
  - "The return to gold took it back: prices fell 37% between 1813 and 1822, to 9.7% above their level of 1797, and the 1813 level was not passed again until 1917."
cover:
  image: /assets/images/articles/bank-restriction-act-1797/cover.jpg
  alt: "An engraving of the Bank of England on Threadneedle Street in London in 1797, a long colonnaded stone front with a carriage and two horses passing and people walking in the street."
  credit: "A View of the Bank of England, Threadneedle Street, London, printed for Bowles & Carver, 1797, New York Public Library, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:A_view_of_the_Bank_of_England,_Threadneedle_Street,_London_(NYPL_Hades-280166-1253467).jpg"
  position: "50% 60%"
  creator: "Bowles & Carver"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 26 February 1797 the Privy Council ordered the Bank of England to stop paying out gold for its notes. Sixteen years later, in 1813, consumer prices in the United Kingdom were 73% higher than in 1797.

What happens to prices when a central bank no longer has to redeem its money? Here they rose 3.5% a year for 16 years and then fell 37% in nine, because Parliament took the pound back to gold at the old rate. The yield on government debt hardly moved through all of it, which suggests that lenders expected that return from the start. A suspension that everyone takes to be temporary behaves very differently from a currency without an anchor. I follow the Bank's balance sheet, prices, wages and yields from 1790 to 1825 in the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", and set the episode next to the suspension of 1914.

## The Bank's Balance Sheet Grew 85%, in Step With the Economy

The suspension began as an emergency. Britain had been at war with France since 1793, the government borrowed heavily from the Bank, and gold left the country to pay armies and allies. When French troops landed near Fishguard in Wales on 22 February 1797, people went to their banks for coin, and four days later the Bank was told to stop paying. Parliament confirmed the order in the Bank Restriction Act of 3 May 1797, which was meant to be temporary and was renewed time after time until 1821.

A bank that does not have to pay out gold can lend as much as it likes. The balance sheet is the simplest measure of how far the Bank went: everything it had lent to the government and to merchants, plus its gold. In millions of pounds, and on the second tab against the size of the economy:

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

**The balance sheet grew 85% between 1797 and 1813, from £28.0 million to £51.8 million, and nominal GDP grew 88%.**

It peaked in 1817 at £56.3 million, twice the amount of 1797.

Against the economy the Bank was therefore no larger than before. Its balance sheet was 10.8% of GDP in 1797 and averaged 11.1% over the 25 years to 1821, well below the 16.2% of 1790.

That does not clear the Bank, because nominal GDP is itself partly prices. Of the 88%, output at constant prices accounts for 28% and the GDP deflator, the price of everything produced, for 47%. The Bank's lending and prices went up together, and the data can't say which one led. That was the argument of the time. David Ricardo and the Bullion Report of 1810 held that the Bank had issued too much. The Bank's directors answered that they only lent against real trade, and that harvests and the war did the rest.

## Prices Rose 73% in 16 Years, and Wages Did Not Keep Up

Prices moved too unevenly for either side to be wholly right. The consumer price index measures what a household paid, at this time mostly for food. With 1797 at 100, and on the other tabs the change per year and prices against earnings:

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

The rise came in bursts. Prices went up 21% in 1799 and 30% in 1800, after two failed harvests, and fell 23% in 1802 when the harvests recovered and a short peace was signed.

In 12 of the 25 years from 1797 to 1821 prices fell. The Bank's lending can't explain jumps and falls like these, so the path from year to year belongs to the harvests and the war. What they leave unexplained is that every fall ended higher than the one before: prices were 15% above 1797 in 1803 and 31% above it in 1807.

**Earnings per head rose 40% between 1797 and 1813 while consumer prices rose 73%, so what a worker could buy fell 19%.** The inflation of the paper pound was paid for mostly by people who lived on wages. A farmer or a merchant sold at the new prices, and anyone with a debt repaid it in cheaper pounds.

## Consol Yields Stayed Near 5% Through the Inflation

Someone who lends for ever at a fixed coupon should fear inflation most of all. Consols were perpetual government bonds without a redemption date, so their yield shows what the market expected of the pound over the very long run. The yield, with the rate at which the Bank itself lent:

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

The yield peaked at the suspension itself. It was 3.33% in 1792, the last year of peace, and 5.91% in 1797 and 5.93% in 1798, which the dataset had not shown since 1714 and does not show again until 1961. It was the worst year of the war for the government's credit.

**From 1799 to 1821 the consol yield averaged 4.65% and was never above 5.25%, while prices rose 3.5% a year up to 1813.** Lenders did not ask for more when the pound lost value. My reading is that they took the old gold price as a promise, because the Act was only ever extended for a limited time. The data shows the calm in yields and can't prove the reason for it. The Bank's own rate says even less. It stood at 5% in every year from 1720 to 1821, so it was not used to manage the currency.

## The Return to Gold Took Prices Down 37%

Parliament kept that promise, although the way back had costs of its own. In 1810 the Bullion Report had asked for a return to gold within two years, and Parliament did not follow it while the war lasted. After the war it passed Peel's Act in 1819, and on 1 May 1821 the Bank paid gold coin for its notes again, at the rate of before 1797. Prices, earnings and output with 1813 at 100, on the second tab the coin in circulation and on the third consumer prices up to 2025:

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

**Consumer prices fell 37% between 1813 and 1822, which left them 9.7% above their level of 1797.** Most of it came before the Bank paid a single coin: by 1820 prices were already 26% below 1813. The price level of 1813 was not passed again until 1917.

The fall did not stop the economy. Real GDP was 15% higher in 1822 than in 1813, and earnings fell 19%, far less than prices, so the worker who had lost a fifth of his buying power got it back with something on top. The losers were the ones who had gained before. Nominal GDP was 18% lower in 1822 than in 1813, and anyone who had rented land or borrowed at war prices, the government included, owed the same number of pounds out of a smaller income.

Gold came back into daily use slowly. The coin in circulation outside the Bank went from £42.4 million in 1797 to £17.9 million in 1817, replaced by paper, and was back at £41.2 million in 1825.

Prices stayed near where the return had left them for most of a century, with the index between 99 and 133 from 1822 to 1913 (1797 = 100). From 1914 they rose 4.3% a year, and in 2025 they were 131 times as high as in 1797.

## Then and Now: In 1925 the Same Road Back Held for Six Years

The United Kingdom did the same thing once more. With the outbreak of war in 1914 gold payments stopped in practice, and in 1925 the country went back to gold at the old rate of $4.86 to the pound. Consumer prices by years since each suspension, with the dollar rate and the consol yield after 1914 on the other tabs:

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

The second inflation was faster and larger. Prices were 2.6 times their 1914 level by 1920, after six years, where the first episode needed 16 years for 73%. The consol yield again stayed low, with a highest yearly average of 5.37% in 1920.

**Prices fell 26% between 1920 and 1923, and in 1925 they were 90% above their level of 1914, where in 1822 they had come back to within 9.7% of 1797.**

The old rate against gold could be restored because prices in the United States had risen as well, and the pound, which had bought $3.66 on average in 1920, bought $4.86 in 1926. The old price level did not come back with it.

The first return to gold held from 1821 until 1914, which is 93 years, while the second ended in September 1931 after six. The price data can't say why the second one failed. It does show that the first return was made with prices almost back where they started, and the second with prices far above it.

The same two series are useful for any currency whose anchor has been set aside, whether that is gold, a fixed rate or an inflation target. The long yield says whether the market reads the break as temporary, and between 1799 and 1821 it averaged 4.65% with prices rising 3.5% a year. Next to that, I would check how far prices have moved from the old anchor, because that distance is the deflation a return asks for. After 1813 that was 37%, in an economy that kept growing while it happened.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly, 1790 to 1830 and 1914 to 1931: the Bank of England's balance sheet as a share of GDP, nominal and real GDP, the GDP deflator, the consumer price index, earnings per head, the consol yield, Bank Rate, coin in circulation and the dollar exchange rate. For consumer prices up to 2025 I use the same index to 2016 and the Global Macro Database after it.

**How the series is built:** the balance sheet is the consolidated one, at the end of February, as a share of the nominal GDP of Great Britain and Northern Ireland. Consumer prices and earnings are the dataset's spliced long-run series, and GDP before 1870 is reconstructed from output per sector. After 2016 consumer prices follow the yearly changes in the Global Macro Database. The consol yield is the coupon of the 3% consol divided by its yearly average price.

**What I did to it:** I multiplied the balance sheet share by the same nominal GDP series to get it back in millions of pounds. Prices, the deflator and earnings are rebased to 1797 = 100, the year of the suspension, and to 1813 = 100, the year consumer prices peaked. Real earnings are earnings per head divided by the consumer price index. The yearly rate of 3.5% is the compound rate between 1797 and 1813. For the comparison with 1914 both price series start at 100 in the year of the suspension.

**Limits:** consumer prices fell 10.0% in 1797, so the starting year matters: from 1796 the rise to 1813 is 56%. The balance sheet leaves out the notes of the country banks, which grew in number during these years. The yearly averages hide the days of the run in February 1797. The dates of the order in council, the Act, the Bullion Report, Peel's Act, the resumption and the return to gold of 1925 are from the historical literature and are not in the dataset.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Patrick O'Brien and Nuno Palma, "[Danger to the Old Lady of Threadneedle Street? The Bank Restriction Act and the regime shift to paper money, 1797-1821](https://academic.oup.com/ereh/article/24/2/390/5530726){:target="_blank"}" (European Review of Economic History, 2020), which argues that the suspension worked because of the reputation the Bank had built. Pamfili Antipa, "[How Fiscal Policy Affects Prices: Britain's First Experience with Paper Money](https://ideas.repec.org/a/cup/jechis/v76y2016i04p1044-1077_00.html){:target="_blank"}" (Journal of Economic History, 2016), which ties the price level of these years to the outlook for the public finances.

{% include ft-charts-script.html %}

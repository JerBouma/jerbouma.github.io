---
title: "South Sea Bubble: Shares Doubled in 1720 and Fell 58%"
seo_title: "South Sea Bubble Explained: Share Prices in 1720 and After"
date: 2027-12-21 15:00:00 +0100
last_modified_at: 2027-12-21
permalink: /articles/south-sea-bubble-1720
excerpt: "British share prices rose 103% in 1720 and fell 58% in 1721, the largest yearly fall in three centuries of data. The government behind the scheme borrowed at 3% two years later, against 4% before."
description: "The South Sea Bubble explained with data: British share prices rose 103% in 1720 and fell 58% in 1721, public debt stood at £58 million and the state borrowed at 3% from 1722."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A company offered to turn more than half of Britain's public debt into its own shares. The shares collapsed within a year, and the credit of the state came out better than it went in."
key_points:
  - "British share prices rose 103.1% in 1720 and fell 57.5% in 1721, the largest yearly fall in the Bank of England's data from 1700 to 2016."
  - "Public debt had gone from £17.8 million in 1700 to £58.2 million in 1719, and the South Sea Company offered to swap about £31 million of it for its own shares."
  - "The state's credit survived, with new long-term debt at 3% from 1722 to 1726 against 4% in 1719. In France, where a bank printed money to hold the share price up, consumer prices rose 39.5% in 1720."
cover:
  image: /assets/images/articles/south-sea-bubble-1720/cover.jpg
  alt: "A coloured engraving of a crowded London alley in 1720, with men and women in wigs and wide dresses trading papers around a table and a pawnbroker's shop on the left."
  credit: "The South Sea Bubble, a Scene in 'Change Alley in 1720, engraving after the painting of 1847 by Edward Matthew Ward, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:South_Sea_Bubble.jpg"
  position: "50% 40%"
  creator: "Edward Matthew Ward"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1720 the index of British share prices stood at 203, with 1719 at 100. In 1721 it stood at 86, and in 1722 at 70.

What was the South Sea Bubble, and what was left when it was over? Share prices rose 103.1% in 1720 and fell 57.5% in 1721, the largest fall of any year from 1700 to 2016. Behind it was a plan to swap government debt for the shares of one company. The shareholders lost their money. The state paid 4% on new long-term debt before the bubble and 3% from 1722. It matters because a bubble built on public debt can end in two ways. The loss can stay with the people who bought the shares, or it can be spread over everyone through newly printed money, which is what France did in the same year. I follow share prices, public debt and interest rates per year with the Bank of England's [millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}, from 1700 to 1850, and consumer prices in France, Britain and the Netherlands with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, from 1715 to 1725.

## Share Prices Rose 103% in 1720 and Fell 58% in 1721

There were only a handful of large companies to buy shares in, and the South Sea Company was one of them. Its stock went from about £128 in January 1720 to close to £1,000 in the summer, and it pulled the Bank of England and the East India Company up with it. The index of share prices per year, with the years from 1700 to 1850 on the second tab:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="2016-12-31")

shares = economics.get_millennium_of_macroeconomic_data(series="Share prices")["Share prices"].astype(float)
shares.index = shares.index.astype(str)

# the change per year, and the largest rises and falls between 1701 and 2016
change = shares.pct_change()
largest_rises = change.nlargest(3)
largest_falls = change.nsmallest(3)

# how far below 1719 and 1720 the index was in 1722
against_1719 = shares.loc["1722"] / shares.loc["1719"] - 1
against_1720 = shares.loc["1722"] / shares.loc["1720"] - 1

# the first year in which the index was above its level of 1719 and of 1720 again
later = shares.loc["1721":]
back_above_1719 = later[later > shares.loc["1719"]].index[0]
back_above_1720 = later[later > shares.loc["1720"]].index[0]

# as an index with 1719 at 100
index = (shares / shares.loc["1719"] * 100).loc["1700":"1850"]
```
{% endcapture %}
{% include ft-chart.html id="ssb-shares" src="/assets/data/article-charts.json" label="Index of share prices in Britain with 1719 at 100, per year, 1715 to 1725 and 1700 to 1850" code=code_shares mcp="What was the index of share prices in the Bank of England's millennium of macroeconomic data in each year from 1715 to 1725, how much did it rise in 1720 and fall in 1721, and in which year was it above its level of 1720 again?" %}

**Share prices rose 103.1% in 1720 and fell 57.5% in 1721.** In the yearly data from 1700 to 2016 only 1975 had a larger rise, of 136.4%, and no year had a larger fall. The year that comes closest is 1974, with 55.0%.

The fall was also larger than the rise. In 1722 the index was 30.4% below its level of 1719, so the bubble took away more than it had brought, and prices were not above the level of 1719 again until 1736. The second tab shows how exceptional the one year was. Share prices were above their level of 1720 again in 1840, which is 120 years later. And the yearly figure hides most of the peak. It is an average over twelve months, and the monthly index in the same dataset stood three times as high in June 1720 as in January.

## Public Debt Had More Than Tripled to £58 Million

The bubble started with a debt problem. Britain fought the War of the Spanish Succession from 1701 to 1714 and paid for most of it by borrowing, at rates of up to 8.7% in 1711 and 1712. The South Sea Company was founded in 1711 to take some of that debt off the government's hands. Holders of government paper handed it in and got shares in a company with a monopoly on trade with Spanish South America. The trade brought in little, and the income of the company was mostly the interest the government paid it. Public debt in pounds, with the share of GDP on the second tab:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1730-12-31")

debt = economics.get_millennium_of_macroeconomic_data(
    series=["UK Public sector debt", "UK Public sector debt (as a % of nominal GDP: measure 1)"]
).astype(float)
debt.index = debt.index.astype(str)
debt.columns = ["Public debt", "Public debt to GDP"]
debt = debt.loc["1700":"1730"]

# how many times larger the debt of 1719 was than that of 1700, in millions of pounds
times_larger = debt["Public debt"].loc["1719"] / debt["Public debt"].loc["1700"]

# the offer of 1720 covered about 31 million pounds of it
share_of_debt = 31 / debt["Public debt"].loc["1719"]
```
{% endcapture %}
{% include ft-chart.html id="ssb-debt" src="/assets/data/article-charts.json" label="Public sector debt of Britain in millions of pounds and as a share of GDP, per year, 1700 to 1730" code=code_debt mcp="What was the public sector debt of the United Kingdom in millions of pounds and as a share of GDP in each year from 1700 to 1730 according to the Bank of England's millennium of macroeconomic data, and how many times larger was it in 1719 than in 1700?" %}

**Public debt went from £17.8 million in 1700 to £58.2 million in 1719, and from 19.7% to 59.8% of GDP.** Much of it was in annuities that ran for decades at the high rates of the war years, and the government could not simply pay those off when rates came down.

In 1720 the company offered to take over about £31 million of that debt, more than half of the total, and to pay the government up to £7.5 million for the right to do so. The holders would swap their annuities for South Sea shares, and the government would pay the company a lower rate than it had paid them. Everything depended on the share price. The higher it stood, the fewer shares the company had to hand over for every £100 of debt, and the more shares it had left to sell for cash. So the company did what it could to push the price up. It sold new shares against a small first payment and lent buyers money with its own shares as security.

## French Prices Rose 39% in 1720 and British Prices 5%

France had tried the same plan a year earlier, and went one step further. John Law's Compagnie des Indes took over the debt of the French state in exchange for shares, and Law also ran the bank that issued the country's paper money. When the share price needed support, the bank printed notes to buy shares. François Velde, who reconstructed the scheme, concludes that Law held the shares at too high a level and that this led to uncontrolled money creation. Consumer prices in the three countries, with the change per year on the second tab:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1714-01-01", end_date="1725-12-31")

prices = economics.get_consumer_price_index(period="yearly")[["France", "United Kingdom", "Netherlands"]].astype(float)
prices.index = prices.index.astype(str)

# the change per year, and the change between 1717 and 1720
inflation = prices.pct_change().loc["1715":"1725"]
three_years = prices.loc["1720"] / prices.loc["1717"] - 1

# as an index with 1717 at 100
index = (prices / prices.loc["1717"] * 100).loc["1715":"1725"]
```
{% endcapture %}
{% include ft-chart.html id="ssb-prices" src="/assets/data/article-charts.json" label="Consumer price index of France, Britain and the Netherlands with 1717 at 100, and the yearly change in France and Britain, 1715 to 1725" code=code_prices mcp="What was the yearly consumer price index of France, the United Kingdom and the Netherlands in each year from 1715 to 1725 according to the Global Macro Database, and how much did prices in each country change in 1720 and between 1717 and 1720?" %}

**French consumer prices rose 39.5% in 1720, and British prices 5.2%.** Between 1717 and 1720 prices in France more than doubled, against a rise of 7.4% in Britain and 6.0% in the Netherlands.

The scheme collapsed in the course of 1720, and in 1721 French prices fell 23.1%. The South Sea Company had no such bank behind it. The Bank of England was a rival that had bid for the same debt, and it did not print money to hold up South Sea shares. So in Britain the bubble stayed inside the share market, and in France it reached the price of bread. That is my reading of it. The yearly price data shows the timing, and a harvest can move these indices by 10% in a year, which is why the gap with the two neighbours says more than the French figure alone.

## From 1722 the Government Borrowed at 3%

Parliament acted twice. The first time was before the peak: the Bubble Act got royal assent on 11 June 1720, and it forbade anyone to raise money for a joint-stock company without a royal charter or an act of Parliament. The second time was after the fall. A committee of the House of Commons reported in 1721 on fraud by the directors and on bribes to ministers. John Aislabie, the Chancellor of the Exchequer, was found guilty of corruption and imprisoned, and the directors lost most of their wealth. Robert Walpole arranged the settlement. What the government paid on its long-term debt in those years, next to the rate at which the Bank of England lent:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1740-12-31")

rates = economics.get_millennium_of_macroeconomic_data(
    series=["Consols / long-term government bond yields", "Bank Rate", "UK Public sector debt"]
).astype(float)
rates.index = rates.index.astype(str)
rates = rates[["Consols / long-term government bond yields", "Bank Rate", "UK Public sector debt"]]
rates.columns = ["Long-term yield", "Bank Rate", "Public debt"]

around_the_bubble = rates.loc["1719":"1726"]

# the chart: the yield on long-term government debt and Bank Rate, 1703 to 1740
chart = rates[["Long-term yield", "Bank Rate"]].loc["1703":"1740"]
```
{% endcapture %}
{% include ft-chart.html id="ssb-yields" src="/assets/data/article-charts.json" label="Yield on long-term government debt and Bank Rate in Britain, per year, 1703 to 1740" code=code_yields mcp="What were the yield on long-term government bonds, Bank Rate and the public sector debt of the United Kingdom in each year from 1719 to 1726 according to the Bank of England's millennium of macroeconomic data?" %}

**The government paid 4% on new long-term debt in 1719 and 1720, 5% in 1721 and 3% in every year from 1722 to 1726.** The year of the fall cost it one percentage point, and after that it borrowed more cheaply than it had before the scheme, and at about a third of the 8.7% of 1711.

The debt figures show why. Public debt was £59.2 million in 1720 and £57.4 million in 1725. Nobody was rescued with public money, and the annuities that had been swapped for shares stayed swapped, at the lower rate. The loss fell on those who had bought shares near the top, and on the annuity holders who had traded a safe income for shares at a high price. A lender to the British state in 1722 saw a government that owed the same amount at a lower rate. The other outcome is a state that loses its lenders as well, as in [Mexico's peso crisis of December 1994](/articles/tequila-crisis-1994).

The Bubble Act stayed in force for more than a century. Setting up a company with tradable shares needed a charter or an act of Parliament until the ban was lifted in 1825. That fits the second tab of the first chart, on which share prices hardly move for a century, although the yearly data can't show how much of that is the act.

## Then and Now: The Railway Mania Rose 62% and Lost 20%

The same dataset has a later boom that came after the ban was gone. In the 1840s Parliament approved hundreds of railway companies by private act, and their shares were sold to the public against a small first payment, as South Sea shares had been. The two episodes by years since their start, with the yield on government debt on the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1852-12-31")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Share prices", "Consols / long-term government bond yields"]
).astype(float)
data.index = data.index.astype(str)
data = data[["Share prices", "Consols / long-term government bond yields"]]
data.columns = ["Share prices", "Long-term yield"]


def since(series: pd.Series, start: str, years: int = 10) -> pd.Series:
    """The series from a starting year, for the ten years after it."""
    position = series.index.get_loc(start)
    return series.iloc[position : position + years + 1].reset_index(drop=True)


starts = {"From 1719": "1719", "From 1842": "1842"}
shares = pd.DataFrame({name: since(data["Share prices"], start) / data["Share prices"].loc[start] * 100 for name, start in starts.items()})
yields = pd.DataFrame({name: since(data["Long-term yield"], start) for name, start in starts.items()})

# the rise to 1846, the fall to 1849 and the first year above the level of 1846
rise = data["Share prices"].loc["1846"] / data["Share prices"].loc["1842"] - 1
fall = data["Share prices"].loc["1849"] / data["Share prices"].loc["1846"] - 1
later = data["Share prices"].loc["1847":]
back = later[later > data["Share prices"].loc["1846"]].index[0]
```
{% endcapture %}
{% include ft-chart.html id="ssb-then-now" src="/assets/data/article-charts.json" label="Index of share prices in Britain by years since 1719 and since 1842, with the first year at 100, and the yield on long-term government debt in the same years" code=code_then_now mcp="What were the index of share prices and the yield on long-term government bonds in the Bank of England's millennium of macroeconomic data in each year from 1842 to 1852, how much did share prices rise between 1842 and 1846 and fall between 1846 and 1849, and how does that compare with 1719 to 1729?" %}

**Share prices rose 62.2% between 1842 and 1846 and were 20.0% lower in 1849.** They passed the level of 1846 again in 1851, after five years where the level of 1720 took 120.

The yield on government debt went from 3.04% in 1844 to 3.52% in 1848 and was back at 3.03% in 1852. That rise was about half the one percentage point the government lost in 1721, and it was gone within four years.

The two are not measured in the same way. The index of the 1840s covers several hundred companies and railways were only a part of it, so railway shares alone fell much further than 20%. But the difference in kind is real as well. The money raised in the 1840s was spent on track and stations that kept earning after their shareholders had lost. The South Sea Company had raised its money against government debt that existed already, and when the price fell there was nothing new underneath it.

Two episodes prove little. They do suggest that the damage a share bubble does outside the share market depends on who is left with the loss. In Britain in 1720 it was the shareholders, and the state borrowed at 3% two years later. In France the bank printed money, and everyone who bought bread paid. For anyone who looks at a boom that is tied to public debt, the series to watch next to the share price are the yield on long-term government debt and consumer prices. As long as those two stay calm while shares fall, the loss is staying with the shareholders.


### Data and method

**Source:** the Bank of England's [A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Thomas and Dimsdale, version 3.1), yearly: share prices from 1700 to 2016, public sector debt in pounds and as a share of GDP from 1700 to 1730, and the yield on long-term government debt and Bank Rate from 1703 to 1852. Consumer prices of France, the United Kingdom and the Netherlands from 1714 to 1725 come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen).

**How the series is built:** until 1810 the share price index is Mirowski's unweighted average of six companies, as the average over each year. From 1811 the dataset uses broader indices, from 1825 one of several hundred companies weighted by market value at the end of each year. The long-term yield is the rate on new long-term loans from 1703 to 1726, the yield on the 3% perpetual annuities from 1727 to 1753 and the yield on Consols after that.

**What I did to it:** share prices are rebased to 100 in 1719, and for the comparison with the 1840s also to 100 in 1842. The rises and falls are the change between two yearly values. Consumer prices are rebased to 100 in 1717, and inflation is the yearly change in the index. The size of the offer of 1720 against the total debt is £31 million divided by the debt of 1719.

**Limits:** the data is yearly, so it can't show the months of 1720. The one figure within the year, that the index stood three times as high in June 1720 as in January, comes from the monthly sheet of the Bank of England's workbook (Neal's index of the South Sea Company, the Bank of England and the East India Company), which I read directly. The share price index leaves out dividends. The price of South Sea stock, the size of the offer and the dates come from the historical literature and are not in the data. The Bubble Act's date is in the Old Style calendar that Britain used in 1720.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Peter Temin and Hans-Joachim Voth, "[Riding the South Sea Bubble](https://www.aeaweb.org/articles?id=10.1257/0002828043052268){:target="_blank"}" (American Economic Review, 2004), on a London bank that knew it was a bubble and made money by buying the stock anyway. Rik Frehen, William Goetzmann and Geert Rouwenhorst, "[New Evidence on the First Financial Bubble](https://ideas.repec.org/a/eee/jfinec/v108y2013i3p585-607.html){:target="_blank"}" (Journal of Financial Economics, 2013), who argue that innovation drove the expectations of investors more than the debt swap did. François Velde, "[Government Equity and Money: John Law's System in 1720 France](https://www.chicagofed.org/publications/working-papers/2003/2003-31){:target="_blank"}" (Federal Reserve Bank of Chicago Working Paper 2003-31), with the reconstruction of the French scheme.

{% include ft-charts-script.html %}

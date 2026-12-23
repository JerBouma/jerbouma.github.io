---
title: "South Sea Bubble: Shares Doubled in 1720 and Fell 58%"
seo_title: "South Sea Bubble Explained: Share Prices in 1720 and After"
date: 2028-11-14 15:00:00 +0100
last_modified_at: 2027-12-21
permalink: /articles/south-sea-bubble-1720
excerpt: "In 1720 a trading company offered to take over Britain's war debt, and all of London wanted its shares. Within a year most of that money was gone, and the state came out of it in better shape than the investors."
description: "The South Sea Bubble explained with data: British share prices rose 103% in 1720 and fell 58% in 1721, public debt stood at £58 million and the state borrowed at 3% from 1722."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "London, 1720. Britain owed more than it ever had after a long war, and a company that hardly traded at all promised to take that debt off its hands."
cover:
  image: /assets/images/articles/south-sea-bubble-1720/cover.jpg
  alt: "A coloured engraving of a crowded London alley in 1720, with men and women in wigs and wide dresses trading papers around a table and a pawnbroker's shop on the left."
  credit: "The South Sea Bubble, a Scene in 'Change Alley in 1720, engraving after the painting of 1847 by Edward Matthew Ward, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:South_Sea_Bubble.jpg"
  position: "50% 40%"
  creator: "Edward Matthew Ward"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1720 a good part of Britain's savings found its way to Exchange Alley, a narrow lane next to the Royal Exchange in London where shares changed hands in the coffee houses. Most of it went into one share, that of the South Sea Company, and the rush for it was so great that it became known as a frenzy.[^boe] The company had a royal charter and a grand name, but it did very little trade. What it had was a deal with the government, and that winter it had offered a far bigger one.

What was that deal, why did so many people want a piece of it, and who was left with the bill when it went wrong? The answer runs through Britain's debt, its share prices and the price of money, and it can be followed year by year in the Bank of England's long history of the British economy. Next to that, the same year in France shows how the story could have ended differently.

## A Long War Left Britain With a Debt It Could Not Shake

Britain had fought the War of the Spanish Succession from 1701 to 1714, against France and Spain, over who would sit on the Spanish throne. It paid for most of it by borrowing, often at high rates and in long annuities. These paid the lender a fixed sum every year for decades, and the government could not pay them off early when rates came down. The South Sea Company was founded in 1711 as one answer. People who had lent to the government handed in their claims and received shares in a company with the right to trade with Spanish South America. That trade never brought in much, and the company's income was mostly the interest the government paid it. This is the debt the state was left with after the war:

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

**By 1719 Britain owed more than three times what it had owed in 1700.**

The ministers who ran the Treasury, Robert Walpole among them, spent the years after the war looking for ways to make that burden lighter. The problem was these expensive annuities, which could only be swapped for something cheaper if their owners agreed.[^velde2025] In 1720 the South Sea Company offered to do exactly that for more than half of all the debt. It would persuade the owners to trade their annuities for South Sea shares, the government would pay the company a lower rate than it had paid them, and the company would pay the state several million pounds for the privilege. The Bank of England made a rival bid, and the bidding war pushed the company to promise even more.

Everything depended on the share price. The company had to give every annuity owner a certain value in shares, so the higher the price, the fewer shares it needed to hand over and the more it had left to sell for cash. The directors did all they could to push it up. They sold new shares against a small first payment, and they lent buyers money with South Sea shares as security, so that the same money went round again.

## All of London Bought, and Most of It Lost

The price went from about £130 early in the year to £1,000 in the summer, when the company sold its last new shares.[^velde2025] The rise pulled the Bank of England and the East India Company up with it, and dozens of smaller ventures appeared to catch some of the same enthusiasm. Then, in August, the price started to slide, and in September it fell hard:

{% capture code_shares %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="2016-12-31")

data = economics.get_millennium_of_macroeconomic_data(series=["Share prices", "Consumer price index"]).astype(float)
data.index = data.index.astype(str)
shares = data["Share prices"]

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

# to December 2025: the OECD share price index in December of each year and the
# OECD consumer price index, chained to the level of 2016
recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
monthly = recent.get_share_prices(period="monthly")["United Kingdom"].astype(float)
monthly.index = monthly.index.astype(str)
december = pd.Series({month[:4]: value for month, value in monthly.items() if month.endswith("-12")})
cpi = recent.get_consumer_price_index(period="yearly")["United Kingdom"].astype(float)
cpi.index = cpi.index.astype(str)

share_level = pd.concat([shares, shares.loc["2016"] * december.loc["2017":] / december.loc["2016"]])
price_level = pd.concat([data["Consumer price index"], data["Consumer price index"].loc["2016"] * cpi.loc["2017":"2025"] / cpi.loc["2016"]])

# share prices after consumer prices, 1719 = 100, and how far 2025 is above 1720
real = share_level / price_level
real = (real / real.loc["1719"] * 100).loc["1700":"2025"]
real_since_1720 = real.loc["2025"] / real.loc["1720"]
nominal_since_1720 = share_level.loc["2025"] / share_level.loc["1720"]
back_above_1720_real = real.loc["1721":][real.loc["1721":] > real.loc["1720"]].index[0]
```
{% endcapture %}
{% include ft-chart.html id="ssb-shares" src="/assets/data/article-charts.json" label="Index of share prices in Britain with 1719 at 100, per year, 1715 to 1725 and 1700 to 1850, and after consumer prices from 1700 to 2025" code=code_shares mcp="What was the index of share prices in the Bank of England's millennium of macroeconomic data in each year from 1715 to 1725, how much did it rise in 1720 and fall in 1721, in which year was it above its level of 1720 again, and how far above 1720 were British share prices in December 2025 before and after consumer prices, using the OECD share price and consumer price indices from 2017?" %}

**Measured over the year as a whole, share prices doubled in 1720, and in 1721 they lost more than half their value.** No year from 1700 to 2016 had a larger fall. And the yearly average hides most of the peak, which lasted only a few months in the summer.

Walpole hurried back from his estate in Norfolk and arranged for the Bank of England to support the company, but the price kept sinking and the Bank backed out. The people hit hardest were the annuity owners who had traded a safe income for shares near the top, and the buyers who had paid with borrowed money. By 1722 share prices were lower than before the bubble started, and they did not pass their average of 1720 again for 120 years.

Over a much longer stretch the damage did wear off. After inflation, British share prices passed their level of 1720 in the 1840s and kept climbing, with long setbacks along the way. In December 2025 they were about eleven times their average of 1720 after consumer prices, and that is before dividends.

## In Paris, a Printing Press Held the Price Up

France had tried the same plan a year earlier, and gone one step further. The Scottish financier John Law ran a company that took over the debt of the French state in exchange for its shares, and he also ran the bank that issued the country's paper money. When the share price needed support, the bank printed notes to buy shares. François Velde, who reconstructed the scheme, concludes that Law held the shares at too high a level and that this led to uncontrolled money creation.[^velde2003] The notes did not stay in the share market for long:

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

**In France the cost of living rose by about two-fifths in 1720, against about 5% in Britain.**

The South Sea Company had no bank of its own behind it. The Bank of England was its rival, and when it was asked for help it pulled out rather than lend without limit. So in Britain the bubble stayed inside the share market, and in France it reached the price of bread. That is how I read the gap between the two countries. Law's system collapsed before the year was out, Law left the country, and in 1721 French prices fell back by about a quarter. The yearly price data shows the timing. A single harvest can move these indices a long way, which is why the comparison with Britain and the Netherlands, which shared much of the same weather, says more than the French figure alone.

## Parliament Punished the Directors and Kept the Savings

Parliament had acted once before the crash. In June 1720 it passed what became known as the Bubble Act, which forbade raising money for a joint-stock company without a royal charter or an act of Parliament. It is often read as a move against the smaller ventures that competed with the South Sea Company for investors' money.[^harris] After the crash the mood in the country was furious. Petitions poured into the House of Commons in the spring of 1721, a committee of the Commons looked into fraud by the directors and bribes to ministers, and John Aislabie, the Chancellor of the Exchequer, was expelled from the House and sent to the Tower of London. The directors' estates were confiscated to compensate the victims, although they did not raise nearly enough.[^velde2025]

Walpole, by then back in charge of the Treasury, tried to save what the scheme had done for the public finances. Parliament let the company off most of the payment it had promised the state, after a close vote, but the annuities that had been swapped for shares stayed swapped, at the lower rate. This is what the government paid to borrow for the long term in those years, next to the rate at which the Bank of England lent:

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

**For one year the government paid more to borrow, and from 1722 it borrowed more cheaply than before the bubble.**

A lender to the British state in 1722 saw a government that owed about as much as before, at a lower rate. The other outcome is a state that loses its lenders as well, as in [Mexico's peso crisis of December 1994](/articles/tequila-crisis-1994).

The Bubble Act stayed in force for more than a century, until it was repealed in 1825. That fits the long flat stretch in British share prices after 1722, although the yearly data can't show how much of that was due to the Act.

## Then and Now: The Railways Left Something Behind

A later boom came after the ban was gone. In the 1840s, the decade in which Britain built its first national railway network, Parliament approved hundreds of railway companies by private act, and their shares were sold to the public against a small first payment, as South Sea shares had been. The two booms side by side, each from the year before prices took off:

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

**The railway boom lifted share prices by about three-fifths and gave back only about half of that rise.** Within five years prices were above the peak again, whereas getting back to the level of 1720 had taken 120 years. The government's cost of borrowing rose a little and was back where it started within a few years.

The two indices are not built the same way, and railway shares alone fell much further than the broad index. Still, there is also a real difference in kind. The money raised in the 1840s was spent on track and stations that kept earning after their first shareholders had lost. The South Sea Company had raised its money against government debt that already existed, and when the price fell there was nothing new underneath it.

Two episodes prove little. Together with Paris in 1720, they do suggest that the damage a share bubble does outside the share market depends on who is left with the loss, and on whether money is printed to keep the price up. For anyone looking at a boom that is tied to public debt, the series to watch next to the share price are the yield on long-term government debt and consumer prices. As long as those two stay calm while shares fall, the loss is staying with the shareholders.

[^boe]: [Bank of England, Our history](https://www.bankofengland.co.uk/about/history){:target="_blank"}
[^velde2025]: [François Velde, Britain's Debt Restructuring, 1717–22, Federal Reserve Bank of Chicago Working Paper 2025-21](https://www.chicagofed.org/publications/working-papers/2025/2025-21){:target="_blank"}
[^velde2003]: [François Velde, Government Equity and Money: John Law's System in 1720 France, Federal Reserve Bank of Chicago Working Paper 2003-31](https://www.chicagofed.org/publications/working-papers/2003/2003-31){:target="_blank"}
[^harris]: [Ron Harris, The Bubble Act: Its Passage and Its Effects on Business Organization, Journal of Economic History, 1994](https://doi.org/10.1017/S0022050700015059){:target="_blank"}


### Data and method

**Source:** the Bank of England's [A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Thomas and Dimsdale, version 3.1), yearly: share prices from 1700 to 2016, public sector debt in pounds and as a share of GDP from 1700 to 1730, and the yield on long-term government debt and Bank Rate from 1703 to 1852. Consumer prices of France, the United Kingdom and the Netherlands from 1714 to 1725 come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen). From 2017 to 2025 the share prices and consumer prices of the United Kingdom are the OECD's [share price and consumer price indices](https://data-explorer.oecd.org/){:target="_blank"}, December 2025 being the last month used.

**How the series is built:** until 1810 the share price index is Mirowski's unweighted average of six companies, as the average over each year. From 1811 the dataset uses broader indices, from 1825 one of several hundred companies weighted by market value at the end of each year. The long-term yield is the rate on new long-term loans from 1703 to 1726, the yield on the 3% perpetual annuities from 1727 to 1753 and the yield on Consols after that.

**What I did to it:** share prices are rebased to 100 in 1719, and for the comparison with the 1840s also to 100 in 1842. The rises and falls are the change between two yearly values. Consumer prices are rebased to 100 in 1717, and inflation is the yearly change in the index. The size of the offer of 1720 against the total debt is £31 million divided by the debt of 1719. For the long view to 2025 I chained the OECD share price index in December of each year and the OECD's yearly consumer price index to the dataset's levels of 2016, divided share prices by consumer prices and rebased the result to 100 in 1719.

**Limits:** the data is yearly, so it can't show the months of 1720. The one figure within the year, that the index stood three times as high in June 1720 as in January, comes from the monthly sheet of the Bank of England's workbook (Neal's index of the South Sea Company, the Bank of England and the East India Company), which I read directly. The share price index leaves out dividends. The long view mixes yearly averages before 1825 with year-end levels after it, which matters little over three centuries but makes the level of 1720 an average and that of 2025 a December figure. The price of South Sea stock, the size of the offer and the dates come from the historical literature and are not in the data. The Bubble Act's date is in the Old Style calendar that Britain used in 1720.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Peter Temin and Hans-Joachim Voth, "[Riding the South Sea Bubble](https://www.aeaweb.org/articles?id=10.1257/0002828043052268){:target="_blank"}" (American Economic Review, 2004), on a London bank that knew it was a bubble and made money by buying the stock anyway. Rik Frehen, William Goetzmann and Geert Rouwenhorst, "[New Evidence on the First Financial Bubble](https://ideas.repec.org/a/eee/jfinec/v108y2013i3p585-607.html){:target="_blank"}" (Journal of Financial Economics, 2013), who argue that innovation drove the expectations of investors more than the debt swap did. François Velde, "[Government Equity and Money: John Law's System in 1720 France](https://www.chicagofed.org/publications/working-papers/2003/2003-31){:target="_blank"}" (Federal Reserve Bank of Chicago Working Paper 2003-31), with the reconstruction of the French scheme.

{% include ft-charts-script.html %}

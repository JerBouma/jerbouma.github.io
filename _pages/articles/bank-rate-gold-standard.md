---
title: "Bank Rate Under the Gold Standard: 309 Changes in 44 Years"
seo_title: "How Bank Rate Defended the Gold Standard, 1870 to 1914"
date: 2035-02-27 15:00:00 +0100
last_modified_at: 2035-02-27
permalink: /articles/bank-rate-gold-standard
excerpt: "From 1870 to the summer of 1914 the Bank of England changed Bank Rate 309 times to hold on to its gold. The pound kept its gold price, and long-term interest rates hardly moved."
description: "How the Bank of England used Bank Rate under the gold standard: 309 changes from 1870 to 1914, about seven a year, while the pound and consol yields held steady."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Before 1914 a pound was a fixed weight of gold, and the Bank of England kept only a small stock of it. When gold drained away, its main answer was to raise the price of money, and to raise it again until the gold came back."
cover:
  image: /assets/images/articles/bank-rate-gold-standard/cover.jpg
  alt: "Black-and-white photograph of the Bank of England's long windowless wall and columns on a busy London street around 1901, with a horse-drawn omnibus, carriages and men in top hats in the foreground."
  credit: "Bank of England, 1901, George Grantham Bain Collection, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Bank_of_England_LCCN96515703.jpg"
  position: "50% 50%"
  creator: "George Grantham Bain Collection"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the autumn of 1873, a bank failure in New York set off a panic on Wall Street, and London felt it within days. The Bank of England answered by raising Bank Rate, the rate at which it lent to the City, six times in six weeks, until it reached 9% in early November. Before Christmas it had cut the rate back to 4.5%, and by the end of the year it had changed it 24 times.[^boe] [The Panic of 1873](/articles/panic-of-1873) has the story of the crash itself.

Why would a central bank change its rate two dozen times in one year? Because a pound was a fixed weight of gold, anyone could turn Bank of England notes into gold coins, and the Bank kept only a small reserve of that gold. When gold left the country, a higher rate drew money back to London, and once it had come back the rate came down again. From 1870 to the outbreak of the First World War in 1914 the Bank changed Bank Rate 309 times, about seven times a year. In those same years the pound kept its gold price, which is what the changes were for, and long-term interest rates barely changed. I follow it in the Bank of England's own list of every change in Bank Rate since 1694 and in its millennium dataset of British economic history, 1870 to 1914.

## Seven Changes a Year, and More in a Crisis

Under the gold standard a sovereign, the one-pound coin, held a fixed weight of gold, and the Bank of England exchanged its notes for sovereigns on demand. That made the Bank's gold the anchor of the whole system, and Walter Bagehot, the editor of The Economist, worried about how little of it there was. In Lombard Street, his book of 1873 on the London money market, he wrote that the cash held against all the credit of the country was "so exceedingly small that a bystander almost trembles".[^small] His advice was that whoever held that reserve should, "at the very beginning of an unfavourable foreign exchange at once", raise the rate of interest.[^duty] The Bank followed that advice year after year, and in 1873 it did so first when the Vienna stock exchange crashed in May and again after the panic in New York in September:

{% capture code_changes %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1914-07-31")

bank_rate = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
rate = bank_rate["United Kingdom"]

# a change is a day on which the rate differs from the day before
changes = rate[rate.diff() != 0].iloc[1:]
changes_per_year = changes.groupby(changes.index.year).size()

rate_1873 = rate.loc["1873-01-01":"1873-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="bgs-changes" src="/assets/data/article-charts.json" label="Number of changes in Bank Rate in each year from 1870 to 31 July 1914, and Bank Rate on each day of 1873" code=code_changes mcp="On which days did the Bank of England change Bank Rate between 1 January 1870 and 31 July 1914, how many changes were there in each year, and what was Bank Rate on each day of 1873?" %}

**In quiet years Bank Rate moved a handful of times, and in the worst weeks of a crisis it moved twice in a week.**

The busy years were years of trouble, abroad or in the City itself. In 1890 Barings, one of the oldest banks in London, nearly failed over its loans to Argentina, and the rate moved eleven times that year ([how the Bank and the City rescued Barings](/articles/baring-crisis-1890)). In 1907 a panic in New York drew gold out of London, and the rate went to 7%, its highest since 1873 ([the Panic of 1907](/articles/panic-of-1907)). In 1895, on the other hand, the rate stayed at 2% for the whole year, at the end of two decades of falling prices ([the Long Depression](/articles/long-deflation-1873-1896)). Almost every change was a step of half a point or a full point, and nine in ten were announced on a Thursday.

## The Pound Stayed at Its Gold Price

Both the pound and, from 1879, the American dollar were fixed amounts of gold, so their exchange rate could only move as far as it paid to ship gold across the Atlantic. If a pound bought clearly fewer dollars than the gold in it was worth, a dealer could change notes for sovereigns at the Bank, send the gold to New York and make a profit. Gold left London as soon as the pound weakened, which is why the Bank watched the exchange rate so closely. From the year the dollar returned to gold until the war, the pound hardly moved:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1913-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound = millennium["$/£ exchange rate"].loc["1879":"1913"]

# the gold in a sovereign, valued at the American price of gold
mint_parity = 4.8665
distance_from_parity = pound / mint_parity - 1
```
{% endcapture %}
{% include ft-chart.html id="bgs-pound" src="/assets/data/article-charts.json" label="US dollars per pound, yearly average from 1879 to 1913, against the mint parity of 4.8665 dollars" code=code_pound mcp="What was the yearly average dollar-pound exchange rate in the Bank of England's millennium of macroeconomic data from 1879 to 1913, and how far was it from the mint parity of 4.8665 dollars in its lowest and highest year?" %}

**From 1879 to 1913 the yearly average of the pound never strayed more than 1% from its mint parity of $4.8665.**

That steadiness was what all the changes in Bank Rate were for. Bagehot described how a rise worked: it "does attract money from the Continent and from all the world much faster than could have been anticipated", but not at once, and finding the right rate "requires several 'moves,' as the phrase goes".[^moves] A higher rate made it worth keeping money in London, lent out in bills, instead of taking it home as gold. Next to that, it made credit dearer for merchants and builders at home, which is the side of it that people in Britain felt. The data shows that the pound held. How much of that was Bank Rate, and how much London's place at the centre of world trade and finance, it can't tell apart.

## Short Rates Swung, Long Rates Stayed Put

Consols were British government bonds without a date on which they had to be repaid, and their yield was the cost of borrowing for the long term. The government could pay them off at £100, and in 1888 it used that right to swap them for a stock with a lower coupon. If the swings in Bank Rate had made investors doubt the pound, consols would have fallen in price and their yield would have risen, and that hardly happened:

{% capture code_consols %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="2025-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
rates = millennium[["Bank Rate (%, calendar year average)", "Consols / long-term government bond yields"]]
rates = rates.loc["1870":"1914"]

# the average move from one year to the next, in percentage points
average_move = rates.diff().abs().mean() * 100

# where it stands: Bank Rate at the end of each year, from 2017 the policy rate in December
year_end = millennium["Bank Rate"].loc["1870":"2016"]
policy = economics.get_central_bank_policy_rate(countries="United Kingdom", period="monthly")
december = policy.loc[policy.index.month == 12, "United Kingdom"].loc["2017":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="bgs-consols" src="/assets/data/article-charts.json" label="Yearly averages of Bank Rate and the consol yield from 1870 to 1914, and Bank Rate at the end of each year from 1870 to 2025" code=code_consols mcp="What were the calendar year average of Bank Rate and the consols yield in each year from 1870 to 1914 according to the Bank of England's millennium of macroeconomic data, how much did each move from one year to the next on average, and what was the UK central bank policy rate in December of each year from 2017 to 2025?" %}

**From one year to the next the average Bank Rate moved by more than half a percentage point, and the consol yield by less than a tenth of a point.**

My reading is that investors treated every rise as temporary, because the Bank had always cut again once the gold came back, and hardly anyone expected the pound to leave gold. That trust let the Bank move its short rate as sharply as it needed to without making long-term borrowing dearer for the government or the railways. The consol yield drifted slowly, down until the late 1890s and up again after that, and it hardly reacted to Bank Rate from one year to the next.

The arrangement ended in a week. At the end of July 1914, as Europe went to war, the Bank's reserve fell by nearly two-thirds in a few days, and Bank Rate went from 3% to 10% in three days, the highest since the panic of 1866. After an extended bank holiday and a moratorium on debts it was back at 5% by 8 August, and banks paid their customers in new Treasury notes rather than gold coin.[^bu] The pound only returned to gold in 1925 ([Churchill's return to gold](/articles/churchill-gold-standard-1925)), and for six years.

In December 2025 Bank Rate was 3.75%, inside the range of 2% to 9% that the Bank used from 1870 to July 1914, although by then the Bank set it to bring inflation to a target of 2%.

## Then and Now: Bank Rate Defended the Pound Again, and Long Rates Rose

After 1914 the rate moved far less often. From the summer of 1932 it sat at 2% for almost twenty years, apart from a few weeks when war broke out in 1939. It became a tool again in November 1951, when the new government of Winston Churchill raised it to defend the pound, which was fixed at $2.80 under the Bretton Woods system. For the next sixteen years the Bank raised it whenever the pound came under pressure, to 7% in September 1957 and again in 1961, 1964 and 1966, and cut it when the pressure eased.[^boe] The Bank used the old method, while long-term rates went their own way:

{% capture code_1957 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1967-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
rates = millennium[["Bank Rate (%, calendar year average)", "Consols / long-term government bond yields"]]
rates = rates.loc["1951":"1967"]
```
{% endcapture %}
{% include ft-chart.html id="bgs-1957" src="/assets/data/article-charts.json" label="Yearly averages of Bank Rate and the consol yield in the United Kingdom from 1951 to 1967" code=code_1957 mcp="What were the calendar year average of Bank Rate and the consols yield of the United Kingdom in each year from 1951 to 1967 according to the Bank of England's millennium of macroeconomic data?" %}

**From 1951 to 1967 the consol yield rose from below 4% to almost 7%, while from 1870 to 1914 it had stayed within a band of little more than one point.**

In those years the Bank changed Bank Rate 35 times, about twice a year, far less often than before 1914. Prices rose by a few percent a year, and my reading is that markets no longer took it for granted that the pound would keep its value, so every defence of the pound also raised what the government paid to borrow for the long term. In November 1967 the pound was devalued anyway, on the same day that Bank Rate went to 8% ([the 1967 devaluation](/articles/pound-devaluation-1967)). For any currency that is defended with interest rates, the series I would watch is the long-term yield next to the short rate. In these two episodes the long yield stayed put while the market believed the defence, and climbed with the short rate once it no longer did.

[^boe]: [Bank of England, Official Bank Rate history data from 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xlsx){:target="_blank"}
[^small]: [Walter Bagehot, Lombard Street: A Description of the Money Market (1873), chapter I](https://www.gutenberg.org/ebooks/4359){:target="_blank"}
[^duty]: [Walter Bagehot, Lombard Street (1873), chapter II](https://www.gutenberg.org/ebooks/4359){:target="_blank"}
[^moves]: [Walter Bagehot, Lombard Street (1873), chapter XII](https://www.gutenberg.org/ebooks/4359){:target="_blank"}
[^bu]: [Mike Anson, David Bholat, Mark Billings, Miao Kang and Ryland Thomas, The Great War and the Bank of England as market maker of last resort, Bank Underground, 30 April 2019](https://bankunderground.co.uk/2019/04/30/the-great-war-and-the-bank-of-england-as-market-maker-of-last-resort/){:target="_blank"}

### Data and method

**Source:** the dates and levels of every change in Bank Rate come from the Bank of England's [Official Bank Rate history from 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xlsx){:target="_blank"}. The yearly series are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1): Bank Rate at the end of each year and as a calendar-year average, the yield on consols and the dollar-pound exchange rate. From 2017, where the millennium dataset stops, Bank Rate at the end of each year is the December policy rate of the Bank for International Settlements.

**How the series is built:** a change is a new rate announced by the Bank. The yearly average of Bank Rate weighs each rate by the days it was in force, which is why it is smoother than the rate at the end of the year. The consol yield is the yearly average of the interest on consols divided by their market price. The exchange rate is a yearly average of market rates.

**What I did to it:** I counted the changes per year from 1 January 1870 to 31 July 1914, the last day before war measures took over, so 1914 counts five changes. The average move from one year to the next is the mean of the absolute change in each yearly series, in percentage points. The mint parity of $4.8665 is the gold in a sovereign valued at the American price of gold, and the distance from it is the yearly average divided by that parity. For the long tab of Bank Rate I joined the millennium series up to 2016 to the BIS rate from 2017; from 1946 to 2016, where both have it, they are the same.

**Limits:** yearly averages hide the weeks when the pound was closest to the point where gold left London, and the rate at the end of a year hides the peaks within it, such as the 9% of November 1873. None of the series measures the Bank's gold reserve, so the link from Bank Rate to the flow of gold comes from Bagehot and the Bank's own historians, not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Bank of England's millennium dataset and the policy rates of central banks directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Walter Bagehot, "[Lombard Street: A Description of the Money Market](https://www.gutenberg.org/ebooks/4359){:target="_blank"}" (1873), the book that set out when and how the Bank should raise its rate. Mike Anson, David Bholat, Mark Billings, Miao Kang and Ryland Thomas, "[The Great War and the Bank of England as market maker of last resort](https://bankunderground.co.uk/2019/04/30/the-great-war-and-the-bank-of-england-as-market-maker-of-last-resort/){:target="_blank"}" (Bank Underground, 2019), on the week in which the system broke.

{% include ft-charts-script.html %}

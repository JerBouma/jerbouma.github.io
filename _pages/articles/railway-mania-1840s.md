---
title: "Railway Mania: Investment Hit 7.3% of GDP in 1847"
seo_title: "Railway Mania of the 1840s Explained: Shares, Bust and Network"
date: 2029-01-16 15:00:00 +0100
last_modified_at: 2028-02-01
permalink: /articles/railway-mania-1840s
excerpt: "In the 1840s Britain bought railway shares for a small deposit. When the rest of the money was due, it had to be found in the year of a failed harvest."
description: "The Railway Mania of the 1840s in data: British share prices rose 62% and fell 15.7% in 1847, investment went from 3.2% to 7.3% of GDP and Bank Rate hit 8%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Railways were the new technology of the 1840s, and for a few years it seemed that everyone in Britain wanted a piece of one."
cover:
  image: /assets/images/articles/railway-mania-1840s/cover.jpg
  alt: "A painting of a steam locomotive coming towards the viewer over a railway bridge in rain and mist, with a river, a rowing boat and a stone road bridge on the left."
  credit: "Rain, Steam and Speed, the Great Western Railway, J. M. W. Turner, 1844, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Rain_Steam_and_Speed_the_Great_Western_Railway.jpg"
  position: "60% 50%"
  creator: "J. M. W. Turner"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

By the middle of the 1840s the railway had proved itself. The line between Liverpool and Manchester had been running since 1830, trains linked London with Birmingham and Bristol, and the companies that ran the first lines paid good dividends. The newspapers filled up with the plans of new companies, each with a line between two towns that did not have one yet. Anyone with some savings could join in, because a share in a railway that was still on paper cost only a small deposit. This is the story of what happened when the rest of the money was due, and of what the country kept once the shareholders had lost.

## A Railway Share for a Small Deposit

Every new line needed its own act of Parliament, and its promoters needed subscribers before they could ask for one. Those subscribers paid a deposit of up to a tenth of the price of their shares. The rest came later, in 'calls' that the company made whenever the building work needed the money. Bank Rate, the rate at which the Bank of England lent, was lower at the end of 1844 than at any time since the Bank was founded in 1694, and with the older lines paying well, a railway share looked like an easy way to earn more. British share prices through the boom and the years after it:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1930-12-31")

shares = economics.get_millennium_of_macroeconomic_data(series="Share prices")["Share prices"].astype(float)
shares.index = shares.index.astype(str)

# the rise from 1842 to 1846, the fall of 1847 and the fall from 1846 to 1849
rise = shares.loc["1846"] / shares.loc["1842"] - 1
fall_1847 = shares.loc["1847"] / shares.loc["1846"] - 1
fall_to_1849 = shares.loc["1849"] / shares.loc["1846"] - 1

# the largest falls of a single year, to see where 1847 stands
change = shares.pct_change()
largest_falls = change.nsmallest(6)

# the first year in which the index was above its level of 1846 again
later = shares.loc["1847":]
back_above_1846 = later[later > shares.loc["1846"]].index[0]

# as an index with 1842 at 100
index = (shares / shares.loc["1842"] * 100).loc["1825":"1870"]
```
{% endcapture %}
{% include ft-chart.html id="rm-shares" src="/assets/data/article-charts.json" label="Index of share prices in Britain with 1842 at 100, per year, 1838 to 1855 and 1825 to 1870" code=code_shares mcp="What was the index of share prices in the Bank of England's millennium of macroeconomic data in each year from 1838 to 1855, how much did it rise between 1842 and 1846 and fall in 1847, and in which year was it above its level of 1846 again?" %}
**Share prices rose by about three fifths in four years, and in 1847 they had their worst year between the 1790s and the First World War.**

The yearly index is the calm version of the story. It covers several hundred companies, with banks, insurers and canals next to the railways, so it smooths out what railway shareholders went through. Railway shares on their own peaked in the summer of 1845 and had lost about two thirds of their price by the spring of 1850.[^campbellturner] The small deposit made those swings larger. A share on which only a tenth had been paid worked like a bet with borrowed money on the full share, so it rose faster on the way up and fell faster once the calls came.[^campbell]

## The Building Came Two Years After the Buying

A share bought in 1845 was a promise to pay for a railway in 1846 and 1847. In those two years Parliament passed the acts for more miles of new line than the whole network that was open at the time,[^odlyzko] and the digging followed the acts. Fixed investment is what a country spends on buildings, machines and works such as railways. How large a part of the country's income went into it, then and much later:

{% capture code_investment %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1830-01-01", end_date="2016-12-31")

gdp_name = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"
data = economics.get_millennium_of_macroeconomic_data(series=["Real investment", gdp_name]).astype(float)
data.index = data.index.astype(str)

investment = data["Real investment"]
share = investment / data[gdp_name]

# how many times larger investment was in 1847 than in 1843, and the fall to 1850
times_larger = investment.loc["1847"] / investment.loc["1843"]
fall_to_1850 = investment.loc["1850"] / investment.loc["1847"] - 1

# the first year after 1847 with a higher share of GDP, and with a higher amount
later = share.loc["1848":]
share_back = later[later > share.loc["1847"]].index[0]
later = investment.loc["1848":]
amount_back = later[later > investment.loc["1847"]].index[0]

# how much GDP changed in 1847 and between 1847 and 1850
gdp_1847 = data[gdp_name].loc["1847"] / data[gdp_name].loc["1846"] - 1
gdp_to_1850 = data[gdp_name].loc["1850"] / data[gdp_name].loc["1847"] - 1

chart = share.loc["1830":"1870"]

# after 2016, where the dataset ends: the share carried forward with the yearly change in the
# Global Macro Database's fixed investment to GDP ratio, up to 2025
recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
ratio = recent.get_fixed_investment_to_gdp_ratio(countries="United Kingdom")["United Kingdom"].astype(float)
ratio.index = ratio.index.astype(str)
longer = pd.concat([share.loc["1830":"2016"], share.loc["2016"] * ratio.loc["2017":"2025"] / ratio.loc["2016"]])
share_2025 = longer.loc["2025"]
```
{% endcapture %}
{% include ft-chart.html id="rm-investment" src="/assets/data/article-charts.json" label="Fixed investment in Britain as a share of GDP and in millions of pounds of 2013, per year, 1830 to 1870, and as a share of GDP from 1830 to 2025" code=code_investment mcp="What were real investment and real GDP of the United Kingdom in each year from 1840 to 1852 according to the Bank of England's millennium of macroeconomic data, what was investment as a share of GDP in each year, how many times larger was investment in 1847 than in 1843, and what was the fixed investment to GDP ratio of the United Kingdom in 2016 and 2025 according to the Global Macro Database?" %}
**By 1847 Britain put more than twice as large a part of its income into investment as three years before.**

There had been a smaller railway boom in the late 1830s, and it shows on the chart as the hill before 1840. This one went far beyond it, to a share that was not passed again until the 1920s. The trouble was that the companies called up money faster than their shareholders had it. Many subscribers had signed for more shares than they could pay for, because they meant to sell at a profit before the calls came. Once prices fell, a sale no longer covered the call, and the choice was between paying up and walking away from the deposit.

Seen from much later, the peak of 1847 looks modest. A modern economy spends a far larger part of its income on buildings, equipment and homes, and in 2025 fixed investment in Britain was about 17% of GDP, well over twice the share of the Railway Mania. The strain in 1847 came from how quickly the share had risen, in an economy that was used to far less.

## A Failed Harvest Drained the Gold

The calls came in a bad year. The potato crop failed in 1845 and again in 1846, the start of the famine in Ireland, and the grain harvest of 1846 was poor. Britain had to buy food abroad and pay for it in gold. Under the Bank Charter Act of 1844 the Bank of England could only issue notes beyond a fixed amount if it held gold for them, so every shipment of gold that paid for grain left it with less room to lend. What happened to the price of money and the price of food:

{% capture code_crisis %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1694-01-01", end_date="1852-12-31")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Bank Rate",
        "Bank Rate (%, calendar year average)",
        "Consols / long-term government bond yields",
        "Consumer price index",
        "Import volumes",
    ]
).astype(float)
data.index = data.index.astype(str)
data = data[["Bank Rate", "Bank Rate (%, calendar year average)", "Consols / long-term government bond yields", "Consumer price index", "Import volumes"]]
data.columns = ["Bank Rate", "Bank Rate, yearly average", "Consol yield", "Consumer prices", "Import volumes"]

# the average of Bank Rate over 1847, and the highest yearly average before it
average_1847 = data["Bank Rate, yearly average"].loc["1847"]
highest_before = data["Bank Rate, yearly average"].loc[:"1846"].max()
year_of_highest = data["Bank Rate, yearly average"].loc[:"1846"].idxmax()

# the rise of the Consol yield between 1844 and 1848, in basis points
yield_rise = (data["Consol yield"].loc["1848"] - data["Consol yield"].loc["1844"]) * 10_000

# consumer prices between 1845 and 1847, and import volumes in 1847
prices_rise = data["Consumer prices"].loc["1847"] / data["Consumer prices"].loc["1845"] - 1
imports_rise = data["Import volumes"].loc["1847"] / data["Import volumes"].loc["1846"] - 1

# the chart: Bank Rate at the end of each year and the Consol yield, and prices and imports with 1845 at 100
rates = data[["Bank Rate", "Consol yield"]].loc["1840":"1852"]
index = (data[["Consumer prices", "Import volumes"]] / data[["Consumer prices", "Import volumes"]].loc["1845"] * 100).loc["1840":"1852"]
```
{% endcapture %}
{% include ft-chart.html id="rm-crisis" src="/assets/data/article-charts.json" label="Bank Rate at the end of each year and the yield on Consols, and consumer prices and import volumes in Britain with 1845 at 100, per year, 1840 to 1852" code=code_crisis mcp="What were Bank Rate, the yield on Consols, the consumer price index and import volumes of the United Kingdom in each year from 1840 to 1852 according to the Bank of England's millennium of macroeconomic data, and how much did consumer prices rise between 1845 and 1847?" %}
**Bank Rate doubled in three years, and prices in the shops rose by about a fifth in two.**

The figures at the end of each year hide the worst weeks. Grain merchants who had bought at the high prices of the spring failed when the price fell back in the summer, and they took banks down with them. On 25 October 1847 the government wrote to the Bank that it could issue notes beyond the legal limit, as long as it charged at least 8% for them. The letter ended the panic within days, and the Bank never needed to use the permission.[^bu1847] Railways were not the only cause, but the calls took money out of the market in the same months and could not be put off. A central bank that has to defend its gold reserve while its borrowers need money has few good options, which was also the position of [the Bank of Mexico in December 1994](/articles/tequila-crisis-1994).

The state itself got off lightly. The yield on government bonds hardly moved, so lenders still trusted the government, even while the money market, where banks and merchants borrow for short periods, was in trouble. The rest of the economy paid, with less output in 1847 and three years of falling investment after it.

## The Shareholders Lost and the Country Kept the Lines

What the shareholders had paid for did not go away. Between 1843 and 1850 the railway network that was open in Britain more than tripled. Capital services measure how much the stock of buildings, machines and infrastructure adds to production in a year. Here they are for the whole economy, next to GDP:

{% capture code_capital %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1760-01-01", end_date="1960-12-31")

gdp_name = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"
data = economics.get_millennium_of_macroeconomic_data(series=["Capital Services, whole economy", gdp_name]).astype(float)
data.index = data.index.astype(str)
data = data[["Capital Services, whole economy", gdp_name]]
data.columns = ["Capital services", "Real GDP"]

# growth over the 1840s, and the growth of capital services in every decade from 1760 to 1950
growth_1840s = data.loc["1850"] / data.loc["1840"] - 1
decades = {str(year): data["Capital services"].loc[str(year + 10)] / data["Capital services"].loc[str(year)] - 1 for year in range(1760, 1950, 10)}

# as an index with 1840 at 100
index = (data / data.loc["1840"] * 100).loc["1830":"1870"]
```
{% endcapture %}
{% include ft-chart.html id="rm-capital" src="/assets/data/article-charts.json" label="Capital services of the whole economy and real GDP in Britain with 1840 at 100, per year, 1830 to 1870" code=code_capital mcp="What were the capital services of the whole economy and real GDP of the United Kingdom in 1830, 1840, 1850, 1860 and 1870 according to the Bank of England's millennium of macroeconomic data, and how much did each grow between 1840 and 1850?" %}
**No decade between 1760 and 1950 added capital as quickly as the 1840s.**

Over the decade capital grew about twice as fast as output, and capital that grows faster than what it produces earns less on each pound, which is what the shareholders found out. Many of the new lines ran next to a competitor or through country with little traffic, and the dividends of 1845 did not come back. George Hudson, the 'Railway King' who had controlled more than a thousand miles of line, was accused of fraud in 1849, and railway shares fell further. Andrew Odlyzko argues that the evidence for weak returns was there at the time and that investors chose not to see it. The gain went to the people who used the railways, who could move coal, mail and themselves faster and more cheaply on a network the shareholders had paid too much for. That is my reading of it. The data shows that the capital was added and that share prices fell, but it can't show who gained from the cheaper transport.

## Then and Now: The Second Boom Ended in a Sharper Panic

Twenty years later Britain did it again, with different money. In the 1860s many new lines were built by contractors who took their payment in the railway's own shares and bonds and borrowed against that paper from finance houses in the City. Overend, Gurney and Company, the largest discount house in London (a firm that lent money against short-term bills), had lent heavily against those shares and bonds. In May 1866 the Bank of England refused to rescue the firm, which stopped paying its debts, and the contractors Peto and Betts failed a day later. The government again allowed the Bank to pass the limit of the Bank Charter Act, this time on condition of a 10% Bank Rate, which stayed for three months.[^overend] The two booms side by side, counted from the year before each began:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1830-01-01", end_date="1871-12-31")

gdp_name = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"
data = economics.get_millennium_of_macroeconomic_data(
    series=["Share prices", "Real investment", gdp_name, "Bank Rate (%, calendar year average)"]
).astype(float)
data.index = data.index.astype(str)
shares = data["Share prices"]
share_of_gdp = data["Real investment"] / data[gdp_name]


def since(series: pd.Series, start: str, years: int = 10) -> pd.Series:
    """The series from a starting year, for the ten years after it."""
    position = series.index.get_loc(start)
    return series.iloc[position : position + years + 1].reset_index(drop=True)


starts = {"From 1842": "1842", "From 1861": "1861"}
index = pd.DataFrame({name: since(shares, start) / shares.loc[start] * 100 for name, start in starts.items()})
investment = pd.DataFrame({name: since(share_of_gdp, start) for name, start in starts.items()})

# the rise to 1865, the fall to 1867 and the first year above the level of 1865
rise = shares.loc["1865"] / shares.loc["1861"] - 1
fall = shares.loc["1867"] / shares.loc["1865"] - 1
later = shares.loc["1866":]
back = later[later > shares.loc["1865"]].index[0]

# the average of Bank Rate over 1866 and over 1847
bank_rate = data["Bank Rate (%, calendar year average)"].loc[["1847", "1866"]]
```
{% endcapture %}
{% include ft-chart.html id="rm-then-now" src="/assets/data/article-charts.json" label="Index of share prices in Britain by years since 1842 and since 1861, with the first year at 100, and fixed investment as a share of GDP in the same years" code=code_then_now mcp="What were the index of share prices, real investment and real GDP of the United Kingdom in each year from 1861 to 1871 according to the Bank of England's millennium of macroeconomic data, how much did share prices rise between 1861 and 1865 and fall between 1865 and 1867, and what was investment as a share of GDP in each year?" %}
**The boom of the 1860s took a smaller part of the country's income, and it frightened the City more.**

Investment in the 1860s stayed well below the share of 1847, and share prices fell only about a third as far. The reason was that the risky shares and bonds had ended up at one large firm in London instead of with thousands of shareholders across the country. Two episodes prove little, and in both of them railways were only a part of the index and of the investment figures.

They do suggest where to look. A boom in share prices on its own moves wealth between buyers and sellers. A boom that doubles the part of a country's income that goes into investment commits the economy to spending for years after the peak, and the fall in that spending is what everyone else feels. So for a boom in a new kind of infrastructure I would watch investment as a share of GDP next to the share price, together with the payments that have been promised and not yet made. In the 1840s railway shares peaked in 1845, and the spending only in 1847.

[^campbellturner]: [Gareth Campbell and John Turner, "Dispelling the Myth of the Naive Investor during the British Railway Mania, 1845–46", Business History Review, 2012](https://www.cambridge.org/core/journals/business-history-review/article/dispelling-the-myth-of-the-naive-investor-during-the-british-railway-mania-18451846/C2ECF0AB3880B37219FC78AB0D9CAFF1){:target="_blank"}
[^campbell]: [Gareth Campbell, "Deriving the Railway Mania", Financial History Review, 2013](https://pureadmin.qub.ac.uk/ws/files/17386220/RailwayDeriving.pdf){:target="_blank"}
[^odlyzko]: [Andrew Odlyzko, "Collective Hallucinations and Inefficient Markets: The British Railway Mania of the 1840s", 2010](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf){:target="_blank"}
[^bu1847]: [Bank Underground, "The Bank Charter Act goes on trial in 1847", 2016](https://bankunderground.co.uk/2016/12/19/the-ghost-of-crises-past-present-and-future-the-bank-charter-act-goes-on-trial-in-1847/){:target="_blank"}
[^overend]: [Bank of England Quarterly Bulletin, "The demise of Overend Gurney", 2016](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/2016/the-demise-of-overend-gurney){:target="_blank"}

### Data and method

**Source:** the Bank of England's [A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Thomas and Dimsdale, version 3.1), yearly: share prices from 1700 to 1930, real investment and real GDP from 1830 to 1930, Bank Rate at the end of each year and as the average of each calendar year from 1695 to 1871, the yield on Consols, consumer prices and import volumes from 1840 to 1852, and the capital services of the whole economy from 1760 to 1960. For 2017 to 2025, the fixed investment to GDP ratio of the United Kingdom from the Global Macro Database.

**How the series is built:** from 1825 the share price index covers several hundred companies weighted by market value, at the end of each year, without dividends. Real investment and real GDP are volume series in prices of 2013, and GDP is the estimate for the United Kingdom within its borders after 1922. Capital services have one estimate per decade before 1850, with the years in between filled in at a constant growth rate.

**What I did to it:** share prices are rebased to 100 in 1842, and for the comparison with the 1860s also to 100 in 1861. The investment share is real investment divided by real GDP. For the years after 2016, where the dataset ends, I carried the investment share forward with the yearly change in the Global Macro Database's ratio. Consumer prices and import volumes are rebased to 100 in 1845, capital services and GDP to 100 in 1840. The rises and falls are the change between two yearly values, and changes in rates are in percentage points or basis points.

**Limits:** the data is yearly, so it can't show the months of 1845 or the weeks of October 1847. The investment series covers all fixed investment and the share index all listed companies, so neither isolates the railways. Because the investment share divides two volume series, its level differs from the share of spending at the prices of the time. The railway mileage (Odlyzko), the deposit on shares and the fall of railway shares (Campbell and Turner), the steps of Bank Rate within 1847 and 1866 (the Bank of England's history of its official rate) and the dates of both crises come from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Andrew Odlyzko, "[Collective Hallucinations and Inefficient Markets: The British Railway Mania of the 1840s](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf){:target="_blank"}" (2010), with the yearly figures for miles authorised and opened and the case that investors could have known better. Gareth Campbell, "[Deriving the Railway Mania](https://pureadmin.qub.ac.uk/ws/files/17386220/RailwayDeriving.pdf){:target="_blank"}" (Financial History Review, 2013), on how partly paid shares worked like leveraged derivatives. Rudiger Dornbusch and Jacob Frenkel, "[The Gold Standard and the Bank of England in the Crisis of 1847](https://ideas.repec.org/h/nbr/nberch/11130.html){:target="_blank"}" (in Bordo and Schwartz, A Retrospective on the Classical Gold Standard, 1984), on how a harvest shock turned into a crisis of confidence.

{% include ft-charts-script.html %}

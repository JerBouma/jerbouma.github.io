---
title: "Railway Mania: Investment Hit 7.3% of GDP in 1847"
seo_title: "Railway Mania of the 1840s Explained: Shares, Bust and Network"
date: 2027-07-13 15:00:00 +0200
last_modified_at: 2027-07-11
permalink: /articles/railway-mania-1840s
excerpt: "British investment went from 3.2% of GDP in 1844 to 7.3% in 1847, a share it did not pass again until 1925. Share prices fell 15.7% in that year, and the railways that were paid for stayed."
description: "The Railway Mania of the 1840s in data: British share prices rose 62% and fell 15.7% in 1847, investment went from 3.2% to 7.3% of GDP and Bank Rate hit 8%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In three years Parliament approved more than 8,000 miles of new railway, paid for by shareholders in instalments. The bills came due while the country was paying for a failed harvest."
key_points:
  - "British share prices rose 62.2% between 1842 and 1846 and fell 15.7% in 1847, the largest yearly fall between 1798 and 1914."
  - "Fixed investment went from 3.2% of GDP in 1844 to 7.3% in 1847, a share it did not pass again until 1925, and was 30.5% lower by 1850."
  - "The shareholders lost and the capital stayed: capital services grew 41.9% in the 1840s against 19.7% for GDP, the fastest decade between 1760 and 1950."
cover:
  image: /assets/images/articles/railway-mania-1840s/cover.jpg
  alt: "A painting of a steam locomotive coming towards the viewer over a railway bridge in rain and mist, with a river, a rowing boat and a stone road bridge on the left."
  credit: "Rain, Steam and Speed, the Great Western Railway, J. M. W. Turner, 1844, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Rain_Steam_and_Speed_the_Great_Western_Railway.jpg"
  position: "60% 50%"
  creator: "J. M. W. Turner"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1847 fixed investment in Britain was 7.3% of GDP. In 1844 it had been 3.2%, and it would not pass the level of 1847 again until 1925.

What was the Railway Mania, and what did it leave behind? Between 1844 and 1847 Parliament approved more than 9,000 miles of new railway, and the public bought the shares against a small first payment. Share prices rose 62.2% between 1842 and 1846 and fell 15.7% in 1847, when the instalments on those shares had to be paid in the same months as a failed harvest. The shareholders lost a large part of their money, and the country kept a railway network about three times the size of the one it had started with. It matters because an investment boom has a second half that a share chart does not show. The money promised at the top still has to be found after prices have turned. I follow share prices, investment, interest rates and the capital stock per year with the Bank of England's [millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}, from 1825 to 1871.

## Share Prices Rose 62% in Four Years and Fell 16% in 1847

The boom started with cheap money and a proven product. Bank Rate was 2.5% at the end of 1844, and the lines that had opened in the 1830s were paying good dividends. A new company needed a private act of Parliament, and its subscribers paid a deposit of up to 10% of the price of their shares. The rest was due later, in 'calls' that the company made when construction needed the money. The index of share prices per year, with the years from 1825 to 1870 on the second tab:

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

**Share prices rose 62.2% between 1842 and 1846 and fell 15.7% in 1847.** No year between 1798 and 1914 had a larger fall. In 1849 the index was 20.0% below its level of 1846, and it passed that level again in 1851.

For a bubble that is a mild chart, and the reason is what the index measures. It covers several hundred companies, with banks, insurers and canals next to the railways, and it has one value per year. Railway shares on their own peaked on 8 August 1845 and had lost 66% of their price by April 1850, in the index that Gareth Campbell and John Turner built from the share lists of the time. The part payment made it worse on both sides. Campbell shows that a share on which only the deposit had been paid behaved like a leveraged bet on the full share, so it rose faster on the way up and fell faster once the calls came due.

## Investment Went From 3.2% to 7.3% of GDP

A share bought in 1845 was a promise to pay for a railway in 1846 and 1847. That is why the boom in the economy came two years after the boom in the market. Parliament authorised 2,700 miles of line in 1845 and 4,538 miles in 1846, and construction followed the acts. Fixed investment as a share of GDP, with the amounts on the second tab:

{% capture code_investment %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1830-01-01", end_date="1930-12-31")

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
```
{% endcapture %}
{% include ft-chart.html id="rm-investment" src="/assets/data/article-charts.json" label="Fixed investment in Britain as a share of GDP and in millions of pounds of 2013, per year, 1830 to 1870" code=code_investment mcp="What were real investment and real GDP of the United Kingdom in each year from 1840 to 1852 according to the Bank of England's millennium of macroeconomic data, what was investment as a share of GDP in each year, and how many times larger was investment in 1847 than in 1843?" %}

**Investment went from 3.2% of GDP in 1844 to 7.3% in 1847, and in 1847 it was 2.6 times what it had been in 1843.** The share was not passed again until 1925, which is 78 years later, and the amount not until 1863.

The 1830s had seen a railway boom too, and it shows on the chart as the rise to 5.7% in 1839 and 1840. The boom of the 1840s went well beyond it, and that is the measure of how much was built. Close to a quarter of a million men were at work on the new lines in 1847. But the companies were calling up money faster than their shareholders had it. Many subscribers had signed for more shares than they could pay for, because they had meant to sell at a profit before the calls came. When prices fell, selling no longer covered the call, and the choice was between paying up and losing the deposit.

## Bank Rate Doubled to 5% and Food Prices Rose 20%

The calls came in a bad year. The potato crop failed in 1845 and 1846, the grain harvest of 1846 was poor, and Britain had to buy food abroad and pay for it in gold. Under the Bank Charter Act of 1844 the Bank of England could only issue notes beyond a fixed £14 million against gold in its vaults, so every shipment of gold to pay for grain left it with less room to lend. Bank Rate and the yield on government debt, with consumer prices and import volumes on the second tab:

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

**Bank Rate stood at 2.5% at the end of 1844 and at 5% at the end of 1847, and consumer prices rose 19.9% between 1845 and 1847.** Import volumes went up 23.1% in 1847 alone. Averaged over the year, Bank Rate was 5.2% in 1847, which is the highest of any year since the series starts in 1695.

The end of the year hides the worst weeks. Bank Rate stood at 3% at the start of 1847 and at 8% on 25 October, the day on which the government wrote to the Bank that it could issue notes beyond the legal limit if it charged at least 8% for them. The letter ended the panic within days, and the Bank never had to use the permission. Railways were not the only cause. Grain merchants who had bought at the high prices of the spring failed when prices fell in the summer, and they took banks with them. But the railway calls took money out of the market in the same months, and those could not be put off. A central bank that has to defend its reserve while its borrowers need money has few good options, which was also the position of [the Bank of Mexico in December 1994](/articles/tequila-crisis-1994).

The government paid little for it. The yield on Consols went from 3.04% in 1844 to 3.52% in 1848, a rise of 48 basis points, so the money market was in trouble and the credit of the state was not. The economy did pay. GDP fell 1.4% in 1847, and investment was 30.5% lower in 1850 than in 1847.

## Capital Grew 42% in the 1840s and GDP 20%

The shareholders had paid for something that did not go away. About 2,000 miles of railway were open in Britain in 1843 and more than 6,600 in 1850. Capital services measure how much the stock of buildings, machines and infrastructure adds to production in a year. The capital stock of the whole economy next to GDP:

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

**Capital services grew 41.9% between 1840 and 1850, and GDP 19.7%.** No other decade between 1760 and 1950 added capital as quickly. The 1830s come second with 31.1%, and the 1850s added 25.2%.

Capital that grows twice as fast as output earns less per pound, and that is what the shareholders found. The lines were built, and many of them ran next to a competitor or through country with little traffic, so the dividends of 1845 did not come back. Andrew Odlyzko argues that the evidence for this was available at the time and that investors ignored it. George Hudson, who controlled more than 1,000 miles of line and was known as the Railway King, was exposed for fraud in 1849. The gain went to the people who used the railways. Coal, mail and passengers moved faster and more cheaply on a network that shareholders had paid too much for. That is my reading of it. The data shows that the capital was added and that share prices fell, and it can't show who gained from the cheaper transport.

## Then and Now: The Boom of the 1860s Peaked at 5.8% of GDP

Twenty years later Britain did it again, with different financing. In the 1860s new lines were often built by contractors who took their payment in the shares and bonds of the railway and borrowed against them from finance companies. Overend, Gurney and Company, the largest discount house in London, had lent heavily on such paper and stopped payment on 10 May 1866. The contractors Peto and Betts followed a day later. On 11 May the government allowed the Bank of England to pass the limit of the Bank Charter Act as it had in 1847, and on 12 May Bank Rate went to 10%, where it stayed until August. The two booms by years since their start, with investment on the second tab:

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

**Investment peaked at 5.8% of GDP in 1864, against 7.3% in 1847.** Share prices rose 34.6% between 1861 and 1865, were 6.6% lower in 1867 and passed the level of 1865 again in 1869. Bank Rate averaged 6.9% over 1866, which is more than the 5.2% of 1847.

So the second boom was the smaller one on every measure except the one for the panic. The investment share rose by 1.5 percentage points from its low of 1860, where the 1840s had added 4.1, and shares fell a third as far. The money market had the harder time in 1866, because the paper had ended up at one large firm in the City instead of with thousands of shareholders across the country. Investment came down slowly again, to 4.5% of GDP in 1869.

Two episodes prove little, and in both of them railways were only a part of the index and of the investment series. They do suggest where to look. A share boom on its own moves wealth between buyers and sellers. A boom that doubles the share of investment in GDP commits the economy to spending for years after the peak, and the fall in that spending is what the rest of the economy feels. For anyone who looks at a boom in a new kind of infrastructure, the series to watch next to the share price is fixed investment as a share of GDP, together with the payments that have been promised and not yet made. In the 1840s the share price turned in 1845 and the spending in 1847.


### Data and method

**Source:** the Bank of England's [A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Thomas and Dimsdale, version 3.1), yearly: share prices from 1700 to 1930, real investment and real GDP from 1830 to 1930, Bank Rate at the end of each year and as the average of each calendar year from 1695 to 1871, the yield on Consols, consumer prices and import volumes from 1840 to 1852, and the capital services of the whole economy from 1760 to 1960.

**How the series is built:** from 1825 the share price index covers several hundred companies weighted by market value, at the end of each year, without dividends. Real investment and real GDP are volume series in prices of 2013, and GDP is the estimate for the United Kingdom within its borders after 1922. Capital services have one estimate per decade before 1850, with the years in between filled in at a constant growth rate.

**What I did to it:** share prices are rebased to 100 in 1842, and for the comparison with the 1860s also to 100 in 1861. The investment share is real investment divided by real GDP. Consumer prices and import volumes are rebased to 100 in 1845, capital services and GDP to 100 in 1840. The rises and falls are the change between two yearly values, and changes in rates are in percentage points or basis points.

**Limits:** the data is yearly, so it can't show the months of 1845 or the weeks of October 1847. The investment series covers all fixed investment and the share index all listed companies, so neither isolates the railways. Because the investment share divides two volume series, its level differs from the share of spending at the prices of the time. The railway mileage (Odlyzko), the deposit on shares and the fall of railway shares (Campbell and Turner), the number of workers, the steps of Bank Rate within 1847 and 1866 (the Bank of England's history of its official rate) and the dates of both crises come from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Andrew Odlyzko, "[Collective Hallucinations and Inefficient Markets: The British Railway Mania of the 1840s](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf){:target="_blank"}" (2010), with the yearly figures for miles authorised and opened and the case that investors could have known better. Gareth Campbell, "[Deriving the Railway Mania](https://pureadmin.qub.ac.uk/ws/files/17386220/RailwayDeriving.pdf){:target="_blank"}" (Financial History Review, 2013), on how partly paid shares worked like leveraged derivatives. Rudiger Dornbusch and Jacob Frenkel, "[The Gold Standard and the Bank of England in the Crisis of 1847](https://ideas.repec.org/h/nbr/nberch/11130.html){:target="_blank"}" (in Bordo and Schwartz, A Retrospective on the Classical Gold Standard, 1984), on how a harvest shock turned into a crisis of confidence.

{% include ft-charts-script.html %}

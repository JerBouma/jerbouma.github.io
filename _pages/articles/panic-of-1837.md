---
title: "The Panic of 1837 and the Deflation That Followed"
seo_title: "Panic of 1837: Causes, the Crisis of 1839 and Falling Prices"
date: 2035-05-22 15:00:00 +0200
last_modified_at: 2035-05-22
permalink: /articles/panic-of-1837
excerpt: "In May 1837 the banks of New York stopped paying out gold and silver. A second crisis followed in 1839, and by 1843 American prices had fallen by a fifth while output kept growing."
description: "The Panic of 1837 in data: a land boom on British credit, the bank suspensions of May 1837, the crisis of 1839, state defaults and prices down a fifth by 1843."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the mid-1830s Americans bought public land, cotton and British goods on credit. Within two years of the first bank runs in New York, a second crisis had followed, and this one lasted."
cover:
  image: /assets/images/articles/panic-of-1837/cover.jpg
  alt: "A hand-coloured aquatint of the harbour of New Orleans seen from across the Mississippi, with sailing ships and smoking steamboats in front of the city under a dark, cloudy sky, and people on the near bank."
  credit: "New Orleans, aquatint by William James Bennett, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:New_Orleans_-_William_James_Bennett.png"
  position: "50% 60%"
  creator: "William James Bennett"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Early on the morning of 4 May 1837 the president of the Mechanics' Bank in New York died of a heart attack. There were already rumours about how the bank was run, and within hours its note holders and small depositors were queuing to get their money out in coin. The bank paid them all, but the run spread to other banks. On 8 and 9 May more than $1 million in gold and silver left the city's banks, and most of them stopped paying out coin on the evening of 9 May, with the rest following the next morning. Within a week the banks of Philadelphia, Boston, New Orleans and most other cities had done the same.[^rousseau]

How did a boom in land and cotton end in years of falling prices? The answer is that there were two crises. The panic of 1837 itself passed within about a year, and prices hardly moved. The long fall came after a second crisis in 1839, when the states that had borrowed to build canals and railways could no longer pay, and by 1843 prices were a fifth lower. I follow both with the Global Macro Database for the United States and the Bank of England's millennium dataset, by year from 1825 to 1850, and compare the deflation with that of 1929 to 1933.

## The Boom Ran on Land and British Credit

The 1830s were good years for the young country. Cotton from the South was its largest export, and the federal government sold land in the West so quickly that it paid off its whole debt in 1835.[^nyfed] At the same time Andrew Jackson had fought and won his "war" against the Second Bank of the United States, the closest thing the country had to a central bank. In 1832 he refused to renew its charter, his Treasury moved the government's money to a set of state banks, and when the Bank's federal charter ran out in 1836 it carried on as a bank of the state of Pennsylvania.[^sylla] With more banks issuing more notes, credit was easy, and much of what was spent came from abroad:

{% capture code_borrowing %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1825-01-01", end_date="1846-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries="United States")["United States"]
imports = economics.get_imports(countries="United States")["United States"]
exports = economics.get_exports(countries="United States")["United States"]

borrowing = pd.DataFrame({"Current account": current_account, "Imports": imports, "Exports": exports})
borrowing.index = borrowing.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="p37-borrowing" src="/assets/data/article-charts.json" label="The current account balance of the United States as a share of GDP and its imports and exports in millions of dollars, 1825 to 1846" code=code_borrowing mcp="According to the Global Macro Database, what were the current account balance of the United States as a share of GDP and its imports and exports in each year from 1825 to 1846?" %}

**In 1836 the United States spent about 3% of its GDP more abroad than it earned there, the most of any year in the 1830s.**

The difference was paid for with British money. British investors bought the bonds that the states sold to pay for canals, railways and banks, and British merchants sold their cloth and iron to American importers on credit. Imports more than doubled between 1830 and 1836. As long as land kept rising in price and cotton kept selling, it all looked safe enough.

## Gold Left New York Before the Run

The trouble started in Washington. In the summer of 1836 Congress decided to hand the federal surplus to the states, and the Treasury began moving the government's money between banks to prepare for it. A few weeks later, on 11 July 1836, Jackson's Specie Circular ordered that public land could from then on only be bought with gold or silver. Coin went west to the land offices and out of the banks of New York. Between September 1836 and May 1837 the gold and silver held by the city's banks that kept the government's money fell by four fifths.[^rousseau]

Credit got dearer in London as well:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1830-01-01", end_date="1846-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(series="Bank Rate")
bank_rate = millennium["Bank Rate"]
bank_rate.index = bank_rate.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="p37-bank-rate" src="/assets/data/article-charts.json" label="Bank Rate of the Bank of England at the end of each year, 1830 to 1846" code=code_rate mcp="According to the Bank of England's millennium of macroeconomic data, what was Bank Rate at the end of each year from 1830 to 1846?" %}

**The Bank of England raised its rate to 5% in the summer of 1836, after years at 4%.**

It was losing gold of its own, and it also told its Liverpool branch to turn down bills drawn on the houses that financed the American trade. In March 1837 a large New Orleans cotton firm, Herman, Briggs and Co., stopped its payments, the New York house that had backed its bills followed, and later that month news reached New Orleans that the price of American cotton had fallen in Britain.[^rousseau] Economic historians disagree on which of these mattered most. Peter Temin put the blame on the Bank of England and the cotton market. Peter Rousseau, working from the banks' own balance sheets, found that the drain of coin from New York was already under way when London moved, and that the fall in the cotton price came late in the selling season, when most of the crop had been sold.[^rousseau] My reading is that London made a weak position worse, since by May 1837 the New York banks had too little coin left to survive a run of a few days.

## A Second Crisis Brought the Fall in Prices

The suspension of 1837 lasted about a year. Because banks did not have to pay out coin, few of them had to close, and by 1838 trade had picked up again.[^sylla] What came next was the work of the states. They had borrowed heavily after 1836, often against the future income of land, banks and canals, and the Bank of the United States of Pennsylvania under Nicholas Biddle had bought and sold many of their bonds in Europe. In 1839 the money ran out. Work on the canals and railways stopped in the West and South, the Pennsylvania bank suspended again, and this time the trouble lasted.[^wallis] In the [Panic of 1819](/articles/panic-of-1819) prices had been falling for years before the banks got into trouble. This time they only started to fall after the second crisis:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries="United States", period="yearly")["United States"]
inflation.index = inflation.index.astype(str)

# the price level from yearly inflation, with 1837 = 100
prices = (1 + inflation).cumprod()
prices = pd.DataFrame({"Consumer prices": prices / prices.loc["1837"] * 100})

to_1848 = prices.loc["1830":"1848"]
to_2025 = prices.loc["1830":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="p37-prices" src="/assets/data/article-charts.json" label="Consumer prices in the United States, 1830 to 1848 and 1830 to 2025, 1837 = 100" code=code_prices mcp="According to the Global Macro Database, what was the yearly consumer price inflation of the United States from 1830 to 2025, and how did the price level in 1839, 1843 and 2025 compare with 1837?" %}

**Between 1839 and 1843 consumer prices in the United States fell by a fifth.**

Every debt became heavier to carry as prices fell, and the states, with their new debts, felt it hard. In 1841 and 1842 eight states and the Territory of Florida stopped paying on their bonds, among them Pennsylvania and Maryland. Most of those debts had been taken on after 1837, during the short recovery.[^defaults] Biddle's bank closed for good in 1841.

Prices went the other way in the long run. In 2025 consumer prices in the United States rose 2.7%, and the price level was about 34 times its level of 1837.

## Output Kept Growing Through the Slump

The early 1840s are often described as one of the worst depressions in American history, with production and work falling across the country.[^nyfed] The yearly data gives a milder picture:

{% capture code_output %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1830-01-01", end_date="1850-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries="United States")["United States"]
population = economics.get_population_statistics(countries="United States")["United States"]
per_person.index = per_person.index.astype(str)
population.index = population.index.astype(str)

# real GDP per person with 1836 = 100, and total output as GDP per person times the population
output = pd.DataFrame({"Real GDP per person": per_person / per_person.loc["1836"] * 100})
total_output = per_person * population
growth_1839_to_1843 = total_output.loc["1843"] / total_output.loc["1839"] - 1
```
{% endcapture %}
{% include ft-chart.html id="p37-output" src="/assets/data/article-charts.json" label="Real GDP per person in the United States, 1830 to 1850, 1836 = 100" code=code_output mcp="According to the Global Macro Database, what were the real GDP per capita and the population of the United States in each year from 1830 to 1850, and how much did total real output grow between 1839 and 1843?" %}

**Output per person fell by about 3% after 1839, and by 1844 it was above its level of the boom again.**

Because the population grew by about 3% a year, the country as a whole produced more in almost every year of the slump. That was Temin's argument in 1969: the early 1840s were a time of falling prices more than of falling output, and "neither as serious as historians assume".[^sylla] Many people still had a very hard time. Merchants and banks failed, building on the canals and railways stopped, and the farmers and workers who had bought land or borrowed during the boom owed the same dollars at lower prices. But the yearly figures for the whole economy fell far less than many accounts of these years suggest. The numbers for these years are reconstructions, and a deep fall in the towns of the East could hide in a country where most people still lived on farms.

## Then and Now: After 1929 Output Fell With Prices

Ninety years later the United States went through a deflation of about the same size. After the crash of October 1929, banks failed in waves, the Federal Reserve did little to stop it, and prices fell year after year until 1933. Prices and output per person, measured from the start of each deflation:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1830-01-01", end_date="1940-12-31")

inflation = economics.get_inflation_rate(countries="United States", period="yearly")["United States"]
per_person = economics.get_real_gross_domestic_product_per_capita(countries="United States")["United States"]
inflation.index = inflation.index.astype(str)
per_person.index = per_person.index.astype(str)

prices = (1 + inflation).cumprod()


def from_start(series: pd.Series, start: int, years: int = 6) -> list:
    """The series by years after the start year, start year = 100."""
    window = series.loc[str(start) : str(start + years)]
    return list(window / window.iloc[0] * 100)


then_now_prices = pd.DataFrame({"From 1839": from_start(prices, 1839), "From 1929": from_start(prices, 1929)})
then_now_output = pd.DataFrame({"From 1839": from_start(per_person, 1839), "From 1929": from_start(per_person, 1929)})
```
{% endcapture %}
{% include ft-chart.html id="p37-then-now" src="/assets/data/article-charts.json" label="Consumer prices and real GDP per person in the United States by years after 1839 and after 1929, start year = 100" code=code_then_now mcp="According to the Global Macro Database, what were the yearly consumer price inflation and the real GDP per capita of the United States from 1839 to 1845 and from 1929 to 1935, and how did prices and real GDP per capita in 1843 and 1933 compare with 1839 and 1929?" %}

**In both deflations prices fell by a fifth to a quarter in four years. After 1929 output per person fell by more than a quarter, against about 3% after 1839.**

The data shows how large the difference was, and economic historians disagree about why. My reading is that the economy of 1839 could take falling prices better. Most Americans worked on farms, where a lower price for the crop meant a poorer year but not the loss of a job. In 1929 far more people worked for a wage in a factory or an office, and when prices fell faster than wages, firms let people go. For a later deflation, the series to watch are the same as in 1839: the price level, what borrowers owe against it, and whether output falls with it.

[^rousseau]: [Peter L. Rousseau, "Jacksonian Monetary Policy, Specie Flows, and the Panic of 1837", Journal of Economic History 62(2), 2002 (NBER Working Paper 7528)](https://www.nber.org/papers/w7528){:target="_blank"}
[^nyfed]: [Thomas Klitgaard and James Narron, "Crisis Chronicles: The Man on the Twenty-Dollar Bill and the Panic of 1837", Liberty Street Economics, Federal Reserve Bank of New York, 2015](https://libertystreeteconomics.newyorkfed.org/2015/05/crisis-chronicles-the-man-on-the-twenty-dollar-bill-and-the-panic-of-1837/){:target="_blank"}
[^sylla]: [Richard Sylla, review of Peter Temin, "The Jacksonian Economy", EH.Net](https://eh.net/book_reviews/the-jacksonian-economy/){:target="_blank"}
[^wallis]: [John Joseph Wallis, "What Caused the Crisis of 1839?", NBER Historical Working Paper 133, 2001](https://www.nber.org/papers/h0133){:target="_blank"}
[^defaults]: [John Joseph Wallis, Richard E. Sylla and Arthur Grinath III, "Sovereign Debt and Repudiation: The Emerging-Market Debt Crisis in the U.S. States, 1839-1843", NBER Working Paper 10753, 2004](https://www.nber.org/papers/w10753){:target="_blank"}

### Data and method

**Source:** the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025) for the United States: the current account balance as a share of GDP, imports and exports, consumer price inflation, real GDP per person and the population, yearly from 1825 to 2025. Bank Rate comes from the Bank of England's "A millennium of macroeconomic data for the UK" (version 3.1).

**How the series is built:** the figures for the 1830s and 1840s are reconstructions by economic historians, not official statistics of the time. Imports and exports are in current dollars. Bank Rate is the rate at the end of each year, so changes within a year don't show.

**What I did to it:** the consumer price level is chained from the yearly inflation rate and set to 100 in 1837. Real GDP per person is set to 100 in 1836, the last year of the boom, and total output is real GDP per person times the population. For the comparison with 1929, prices and real GDP per person are set to 100 in 1839 and in 1929 and followed for six years.

**Limits:** yearly data can't show a crisis that came and went within months, such as the suspension of May 1837. The dates, the specie figures of the New York banks and the account of the state defaults come from the sources, not from the data, and the reasons I give for the difference with 1929 are my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database and the Bank of England's millennium dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Peter Temin, *The Jacksonian Economy* (Norton, 1969), the book that moved the blame for the panic from Jackson to London. Peter L. Rousseau, "[Jacksonian Monetary Policy, Specie Flows, and the Panic of 1837](https://www.nber.org/papers/w7528){:target="_blank"}" (2002), on the drain of coin from New York. John Joseph Wallis, "[What Caused the Crisis of 1839?](https://www.nber.org/papers/h0133){:target="_blank"}" (2001), on the state borrowing behind the second crisis.

{% include ft-charts-script.html %}

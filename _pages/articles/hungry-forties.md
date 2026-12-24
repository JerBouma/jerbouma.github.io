---
title: "The Hungry Forties: No Work in 1842, Dear Food in 1847"
seo_title: "The Hungry Forties in Britain: Wages, Prices and Jobs"
date: 2034-12-19 15:00:00 +0100
last_modified_at: 2034-12-19
permalink: /articles/hungry-forties
excerpt: "In 1842 about one in eight British workers had no job, more than in any year until 1931. Prices peaked five years later. By 1851 the pay of someone in work bought about a fifth more than in 1840."
description: "The Hungry Forties in Britain: unemployment of 12% in 1842, dear food in 1847 and real wages that were a fifth higher by 1851. What the data shows."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The 1840s are remembered in Britain as the hungry decade, with closed mills, Chartist crowds and dear bread. The hunger came twice, and each time it hit different people."
cover:
  image: /assets/images/articles/hungry-forties/cover.jpg
  alt: "An early photograph of a vast crowd in top hats and coats filling Kennington Common in south London, with a tall factory chimney and low buildings behind it."
  credit: "View of the Great Chartist Meeting on Kennington Common, 10 April 1848, William Edward Kilburn, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:William_Edward_Kilburn_-_View_of_the_Great_Chartist_Meeting_on_Kennington_Common_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "William Edward Kilburn"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In August 1842 cotton workers in Lancashire and Cheshire walked out after another cut in their pay. They went from mill to mill and pulled the plugs out of the boilers, so that the engines stopped and nobody could work. Within weeks the strikes had spread across the north of England and the Midlands, and the government sent in troops.[^plug] Three months earlier the House of Commons had turned down the Chartists, whose petition for the vote carried more than three million signatures.[^petition]

Sixty years later these years got the name they are known by, the Hungry Forties. Was the decade as hungry as that? In Britain it was, twice, and for different reasons: first for lack of work, then for the price of food. I follow the decade in the Bank of England's millennium dataset, 1835 to 1855, and compare it with Britain in the 1930s.

## One in Eight Had No Work in 1842

Trade had been uneasy since 1837, when banks failed in the United States and the demand for British cloth fell away. Then came a run of poor harvests, and from 1839 it turned into a slump. Mills went on short time or closed, and a worker without a job had little to fall back on. Under the New Poor Law of 1834, relief for many meant the workhouse. The unemployment rate is the share of the people who want to work but have none, and it climbed for three years:

{% capture code_unemployment %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1760-01-01", end_date="2025-12-31")

# the Bank of England's series runs to 2016
unemployment = economics.get_millennium_of_macroeconomic_data(series="Unemployment rate")
forties = unemployment.loc["1830":"1860"]

# from 2017 the Office for National Statistics, monthly, averaged over each year
monthly = economics.get_unemployment_rate(countries=["United Kingdom"], period="monthly")["United Kingdom"]
recent = monthly.groupby(monthly.index.year).mean().loc[2017:2025]

# one series from 1760 to 2025
long_run = unemployment["Unemployment rate"].loc["1760":"2016"]
long_run.index = long_run.index.year
long_run = pd.concat([long_run, recent])
```
{% endcapture %}
{% include ft-chart.html id="hf-unemployment" src="/assets/data/article-charts.json" label="Unemployment rate in the United Kingdom, yearly, 1830 to 1860 and 1760 to 2025" code=code_unemployment mcp="Using the Bank of England millennium of macroeconomic data, what was the UK unemployment rate in each year from 1830 to 1860, which year was highest, and what was the average UK unemployment rate in 2025?" %}

**In 1841 and 1842 about one in eight workers had no job, twice as many as in 1839.**

In the data no year passed it until 1931, when the Great Depression closed factories across the world. The towns of cotton and iron were hit hardest, and that is where the strikes of 1842 started. Unemployment fell quickly after that. By 1845, with the railway boom under way, the rate was well under half its peak. It rose once more in 1850, a year in which food was cheap, and fell back within a few years.

In 2025 the unemployment rate in the United Kingdom averaged just under 5%, about two-fifths of the level of 1842.

## Prices Jumped Again in 1847

The years of mass unemployment were years of falling prices. From 1840 to 1843 consumer prices fell by about 15%. In March 1842 Robert Peel brought back the income tax, in peacetime, and used it to cut the duties on hundreds of imported goods.[^peel] The real trouble with food came later, and it started in Ireland. Potato blight destroyed the crop from 1845, and in the famine that followed about one million people died.[^ograda] In Britain the harvest of 1846 was poor too, and Parliament repealed the Corn Laws that June, but [cheap foreign grain took years to arrive](/articles/repeal-of-the-corn-laws):

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["Consumer price index", "Earnings per head"])
data = data.loc["1835":"1855"]

# consumer prices and average pay, 1840 = 100
indexed = data / data.loc["1840"] * 100
```
{% endcapture %}
{% include ft-chart.html id="hf-prices" src="/assets/data/article-charts.json" label="Consumer prices and average pay in Britain, yearly, 1835 to 1855, 1840 = 100" code=code_prices mcp="Using the Bank of England millennium of macroeconomic data, what were the consumer price index and earnings per head in the UK in each year from 1835 to 1855, indexed to 1840 = 100?" %}

**From 1845 to 1847 consumer prices rose by a fifth, and pay by less than a tenth.**

Food made up most of what a working family bought, so dear food hit almost every household at once. Work was easier to find this time: in 1846 unemployment was the lowest of the decade, with the railway companies hiring. Then, in the autumn of 1847, the City had its own crisis. Grain prices fell after a good harvest, merchants who had bought at the top went bankrupt, and the reserves of the Bank of England ran low. On 25 October the government promised to cover the Bank if it broke the limit on the notes it could issue.[^boe] It is the same crisis that [ended the railway mania](/articles/railway-mania-1840s).

## Those With Work Ate Better Than Before

The real wage puts pay and prices together. It is average pay divided by consumer prices, so it says how much a week's pay of someone in work could buy. Over the decade it moved in the opposite direction of the hunger the name suggests:

{% capture code_real_wage %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

real_wage = economics.get_millennium_of_macroeconomic_data(series="Real consumption wages")
real_wage = real_wage.loc["1835":"1855"]

# 1840 = 100
real_wage = real_wage / real_wage.loc["1840"] * 100
```
{% endcapture %}
{% include ft-chart.html id="hf-real-wage" src="/assets/data/article-charts.json" label="Real wage in Britain, yearly, 1835 to 1855, 1840 = 100" code=code_real_wage mcp="Using the Bank of England millennium of macroeconomic data, what was the real consumption wage in the UK in each year from 1835 to 1855, indexed to 1840 = 100?" %}

**By 1851 a week's pay bought about a fifth more than in 1840.**

The best years for those in work were 1843 and the years after 1848, when prices fell. In 1843 the real wage was about 15% higher than in 1840, while about one worker in eleven still had no job. Only in 1847 did dear food take the real wage back to where it had started the decade.

This is why the real wage alone gives the wrong picture of these years. It measures the pay of the people who had a job. It says nothing of the weaver whose mill had closed or the family in the workhouse, and in 1842 they were many. Cheaper bread helped the first group and did little for the second.

## The Name Came Sixty Years Later

People at the time did not speak of the Hungry Forties. The name became common in 1904, when Jane Cobden Unwin, the daughter of the free-trade campaigner Richard Cobden, published a book of letters and memories from people who had lived through the years before the repeal of the Corn Laws: "The Hungry Forties: Life Under the Bread Tax".[^unwin] It came out for the Cobden Club while Joseph Chamberlain was campaigning to bring back tariffs on imports, and its purpose was to remind voters what dear bread had been like.[^gurney]

That memory fits the data only in part. Prices were highest in 1847, after the tax had been repealed, and in Britain the hardest year for work was 1842, in the slump.

## Then and Now: In the 1930s, Too, the Jobless Paid the Price

Britain went through the same split ninety years later. From 1929 to 1932 unemployment more than doubled, and prices fell faster than pay. Counted from the last year before each slump, the two decades look much alike:

{% capture code_thirties %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["Unemployment rate", "Real consumption wages"])

# ten years from the last year before each slump, real wage with that year = 100
forties = data.loc["1839":"1848"]
thirties = data.loc["1929":"1938"]

real_forties = forties["Real consumption wages"] / forties["Real consumption wages"].iloc[0] * 100
real_thirties = thirties["Real consumption wages"] / thirties["Real consumption wages"].iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="hf-thirties" src="/assets/data/article-charts.json" label="Unemployment rate and real wage in the United Kingdom, ten years from 1839 and from 1929" code=code_thirties mcp="Using the Bank of England millennium of macroeconomic data, what were the UK unemployment rate and the real consumption wage in each year from 1839 to 1848 and from 1929 to 1938?" %}

**By 1932 about 15% of workers had no job, and the pay of those who did bought about 5% more than in 1929.**

The rise in the real wage was smaller than in the 1840s, but the pattern was the same, and the worst years for jobs were good years for the people who kept theirs. The difference was what the others could fall back on. In the 1930s there was unemployment insurance, the dole. In the 1840s there was the workhouse, and the Chartist crowds that gathered once more at Kennington Common in 1848.

To see whether a slump is hurting households, I would look at the real wage and the unemployment rate together, never at one of them. A real wage that rises while more people lose their jobs is what Britain had from 1839 to 1842 and again from 1929 to 1932.

[^plug]: [Alan Reid and Robert Reid, "The 1842 'Plug Plot' in Stockport", International Review of Social History, 1979](https://www.cambridge.org/core/journals/international-review-of-social-history/article/1842-plug-plot-in-stockport/769953ED496B5C9753C17A735F7181A5){:target="_blank"}
[^petition]: [Hansard, House of Commons, The National Petition: The Charter, 3 May 1842](https://api.parliament.uk/historic-hansard/commons/1842/may/03/the-national-petition-the-charter){:target="_blank"}
[^peel]: [Hansard, House of Commons, Financial Statement: Ways and Means, 11 March 1842](https://api.parliament.uk/historic-hansard/commons/1842/mar/11/financial-statement-ways-and-means){:target="_blank"}
[^ograda]: [Cormac Ó Gráda, Ireland's Great Famine, EH.Net Encyclopedia](https://eh.net/encyclopedia/irelands-great-famine/){:target="_blank"}
[^boe]: [Bank Underground, The ghost of crises past, present and future: the Bank Charter Act goes on trial in 1847, 19 December 2016](https://bankunderground.co.uk/2016/12/19/the-ghost-of-crises-past-present-and-future-the-bank-charter-act-goes-on-trial-in-1847/){:target="_blank"}
[^unwin]: [Jane Cobden Unwin, The Hungry Forties: Life Under the Bread Tax, T. Fisher Unwin for the Cobden Club, 1904 (Internet Archive)](https://archive.org/details/hungryfortieslif46unwi){:target="_blank"}
[^gurney]: [Peter Gurney, "'Rejoicing in Potatoes': The Politics of Consumption in England during the 'Hungry Forties'", Past and Present, 2009](https://doi.org/10.1093/pastj/gtp016){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1), yearly: the unemployment rate from 1760 to 2016, consumer prices, earnings per head and the real consumption wage from 1835 to 1855 and from 1929 to 1938. For 2017 to 2025, the unemployment rate of the Office for National Statistics' labour force survey (series MGSX).

**How the series is built:** before 1855 the unemployment rate is a reconstruction by economic historians. The consumer price index follows a household basket in which food weighs most, earnings per head are the average pay of people in work, and the real consumption wage is pay divided by that index. The labour force survey reports each month as the average of the three months to it, and I took the average of the twelve months of each year.

**What I did to it:** I set consumer prices, pay and the real wage to 100 in 1840, the first year of the decade. The long unemployment series joins the Bank of England's rate up to 2016 with the Office for National Statistics' rate from 2017. The two match within 0.1 percentage points in every year from 2005 to 2016. For the comparison with the 1930s I took ten years from 1839 and from 1929, the last year before each slump, with the real wage set to 100 in that year.

**Limits:** the data is yearly and covers the whole of Britain, so it can't show the worst months of 1842 or 1847 or the gap between a cotton town and a farming county. The unemployment rate before 1855 is rough in its level, and the movement from 1839 to 1842 is what I rely on. Ireland, where the famine struck, is not in these series. The events, and the weight I give to the slump against the price of bread, come from the sources cited and are my reading, not something the data proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Charles Feinstein, "[Pessimism Perpetuated: Real Wages and the Standard of Living in Britain during and after the Industrial Revolution](https://econpapers.repec.org/RePEc:cup:jechis:v:58:y:1998:i:03:p:625-658_02){:target="_blank"}" (Journal of Economic History, 1998), on how little living standards rose before the 1850s. Peter Gurney, "[Rejoicing in Potatoes](https://doi.org/10.1093/pastj/gtp016){:target="_blank"}" (Past and Present, 2009), on how the name was made and used in the free-trade campaign of 1903 and 1904.

{% include ft-charts-script.html %}

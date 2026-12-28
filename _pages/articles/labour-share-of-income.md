---
title: "The Labour Share Tested: Steady for 50 Years, Then It Fell"
seo_title: "Labor Share of Income: US Data From 1929 to 2025"
date: 2035-11-27 15:00:00 +0100
last_modified_at: 2035-11-27
permalink: /articles/labour-share-of-income
excerpt: "For half a century after the Second World War, US employees took about 56% of the income the economy earned. By 2025 it was 50.9%, the lowest since 1935, with profits and depreciation taking the difference."
description: "The labor share of income tested on US data from 1929 to 2025: steady near 56% until 2000, 50.9% in 2025. Britain since 1855 and the G7 as a check."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Economists long treated the split of income between workers and owners as one of the few constants in economics. In the United States it held for half a century and then gave way."
key_points:
  - "From 1947 to 2000 US employees took between 52.5% and 58.4% of gross domestic income, about 56% on average. By 2025 their share was 50.9%, the lowest since 1935."
  - "Of the 4.6 points that employees lost against the post-war average, corporate profits gained 2.7 and depreciation 3.0. Since the 1990s profits took most of it."
  - "The fall is mostly a US story: in Britain labour's share held for a century after 1920, and from 2004 to 2025 Germany, Italy and Japan saw no fall at all. A falling share also doesn't mean falling pay."
cover:
  image: /assets/images/articles/labour-share-of-income/cover.jpg
  alt: "A painting of a crowd of factory workers on a muddy street in front of a brick house, where a factory owner in a top hat listens to them from the steps, with smoking chimneys behind."
  credit: "Robert Koehler, The Strike, 1886, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Robert_Koehler_-_Der_Streik_(1886).jpg"
  position: "50% 50%"
  creator: "Robert Koehler"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2025 US employees received 50.9% of all the income earned in producing the country's output, counting wages, salaries and what employers pay into pensions and health insurance. That was the lowest share since 1935. From 1947 to 2000 it had never been below 52.5%.

Is the split of income between labour and capital a constant, as economists long assumed? For the United States it was for half a century, and then it wasn't. After 2000 employees' share fell by about 5 percentage points against its post-war average, and corporate profits and depreciation took the difference. The split matters to anyone who forecasts profits, because the profit margin of an economy is the other side of what it pays its workers. I test the idea on the US national accounts from 1929 to 2025, with Britain since 1855 and the G7 since 2004 as checks. The test is about shares of income: it says nothing about whether pay rose, which it did.

## The Split Stayed Steady for 50 Years

The idea is an old one. Arthur Bowley found in British data before the First World War that labour's part of national income hardly changed, and it became known as Bowley's law. In 1939 John Maynard Keynes called it "one of the most surprising, yet best-established, facts in the whole range of economic statistics, both for Great Britain and for the United States".[^keynes] Nicholas Kaldor put it among the "stylised facts" of economic growth in 1961, and many growth models build it in. If machines replace workers, or wages rise, the two sides should still end up with about the same parts.

The measure here is employees' pay as a share of gross domestic income: everything earned in producing US output, which is pay, profits, interest, rents, the income of the self-employed, depreciation and taxes on production. For half a century it stayed in a narrow band, and from the dot-com peak of 2000 it drifted lower:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1929-01-01", end_date="2025-12-31")

# each part of US gross domestic income as a share of the total, yearly
shares = economics.get_gross_domestic_income_shares()

employees = shares["Compensation of Employees"]
postwar_average = employees.loc[1947:2000].mean()
```
{% endcapture %}
{% include ft-chart.html id="lsh-us" src="/assets/data/article-charts.json" label="Employees' share of US income, 1929 to 2025" code=code_us mcp="What share of US gross domestic income went to compensation of employees in each year from 1929 to 2025, and what was its average from 1947 to 2000?" %}

**From 1947 to 2000 US employees took about 56% of income in a typical year, and every year from 2003 to 2025 was below that average.** Over those years it rarely strayed more than a point or two from its average. Even in the pandemic year 2020, when the share jumped partly because low-paid jobs disappeared first, it only got back to 54.6%.

So the constant held for a long time. The question for the rest of the test is where the lost points went, and whether the same happened outside the United States.

## Profits and Depreciation Took the Points

Because the parts of income add up to the whole, a fall in one share must show up as a rise somewhere else. Set against the post-war average, the points went to two places:

{% capture code_parts %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1929-01-01", end_date="2025-12-31")

shares = economics.get_gross_domestic_income_shares()

parts = {
    "Employee pay": shares["Compensation of Employees"],
    "Corporate profits": shares["Corporate Profits"],
    "Depreciation": shares["Consumption of Fixed Capital"],
    "Self-employed income": shares["Proprietors' Income"],
    "Interest, rent and other": shares[["Net Interest", "Rental Income", "Business Transfer Payments", "Government Enterprises Surplus"]].sum(axis=1),
    "Production taxes": shares["Taxes on Production and Imports"] - shares["Subsidies"],
}

# change in each share, in percentage points, from an earlier average to 2023-2025
change = {}
for first, last in [(1947, 2000), (1990, 1999)]:
    change[f"From {first}-{last}"] = {name: (part.loc[2023:2025].mean() - part.loc[first:last].mean()) * 100 for name, part in parts.items()}
```
{% endcapture %}
{% include ft-chart.html id="lsh-parts" src="/assets/data/article-charts.json" label="Change in the shares of US income, to 2023-2025" code=code_parts mcp="How did the shares of US gross domestic income going to compensation of employees, domestic corporate profits, consumption of fixed capital, proprietors' income and taxes on production change between their 1947 to 2000 average and their 2023 to 2025 average?" %}

**Of the 4.6 points employees lost, corporate profits gained 2.7 and depreciation 3.0.** Depreciation is the wear on buildings, machines and software, and it grew because companies hold more computers and software, which wear out in a few years. That part is not income anyone takes home. The self-employed lost ground as well, mostly because far fewer Americans run their own farm or shop than in the 1950s.

Measured from the 1990s, the picture is plainer. Employees lost about 5 points and profits gained almost 4, so since the 1990s most of the shift went to profits. That is also why US profit margins stayed high for so long after 2000, as [the test of whether profit margins revert to the mean](/articles/profit-margins-mean-reversion) found. Karabarbounis and Neiman measured the same trend in the business sectors of many countries and put the fall in labour's share at about 5 points from the early 1980s.[^kn]

## Britain's Share Held for a Century After 1920

A rule of thumb from British data should hold in British data. The Bank of England's long series counts the pay of employees and the labour income of the self-employed. Its level is higher than in the US series because it leaves rents out of income, so only its changes over time matter. It rose once, around the First World War, and then stayed:

{% capture code_uk %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="2025-12-31")

uk = economics.get_millennium_of_macroeconomic_data(series="Labour share, whole economy excluding rents")
uk = uk.loc["1855":"2016"]
```
{% endcapture %}
{% include ft-chart.html id="lsh-uk" src="/assets/data/article-charts.json" label="Labour's share of UK income, 1855 to 2016" code=code_uk mcp="What was the labour share of the UK whole economy excluding rents in the Bank of England millennium of macroeconomic data in each year from 1855 to 2016?" %}

**Labour's share in Britain averaged about 66% before 1914 and about 73% from 1920 to 2016.** The step came with the war, when unions grew, the working day got shorter and the government held down profits. After that the share swung with the business cycle, highest in 1975 when inflation pushed up pay, but it kept coming back to the same level for close to a century. The Bank's series ends in 2016.

So Bowley's law has some truth in it. The share wasn't fixed, but it moved in rare steps and stayed put in between.

## Other Rich Countries Held Steady After 2004

If the US decline came from something global, such as cheaper machines or software, it should show up in other rich countries over the same years. The International Labour Organization estimates the labour share of every G7 economy from 2004, counting the self-employed:

{% capture code_g7 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2004-01-01", end_date="2025-12-31")

g7 = ["Canada", "France", "Germany", "Italy", "Japan", "United Kingdom", "United States"]
labour_share = economics.get_labour_share(countries=g7)

# change in percentage points, average of 2023-2025 against the average of 2004-2006
change = (labour_share.iloc[-3:].mean() - labour_share.iloc[:3].mean()) * 100
```
{% endcapture %}
{% include ft-chart.html id="lsh-g7" src="/assets/data/article-charts.json" label="Change in labour's share of income in the G7, 2004-2006 to 2023-2025" code=code_g7 mcp="By how many percentage points did the ILO labour income share of each G7 country change between its 2004 to 2006 average and its 2023 to 2025 average?" %}

**The United States lost almost 6 points of labour share between 2004 and 2025, more than any other G7 economy.** Britain lost about 2, Canada about 1 and France less than 1, while Germany, Italy and Japan ended slightly higher than they started. Whatever pulled the US share down did not pull most of the others down with it, at least over these two decades. The ILO data starts in 2004, so it can't say how the countries moved in the 1980s and 1990s, when Karabarbounis and Neiman found the decline to be widespread.

## Counting the Self-Employed Makes the Fall Larger

The first trap is who counts as labour. A shopkeeper's or a farmer's income is partly pay for their work and partly a return on their shop or land, and the national accounts put all of it in one line. Employees' pay alone leaves the work part out, so as the self-employed became employees over the decades, that measure rose for reasons that have little to do with the split between labour and capital. How the work part is estimated matters as well: Elsby, Hobijn and Şahin found that the government's published labour share gives the self-employed less and less labour income over time, which makes about a third of its fall an artefact.[^ehs] Three ways to count it give falls of different sizes:

{% capture code_measures %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1929-01-01", end_date="2025-12-31")

shares = economics.get_gross_domestic_income_shares()

employees = shares["Compensation of Employees"]
taxes = shares["Taxes on Production and Imports"] - shares["Subsidies"]

measures = {
    "Employees, share of all income": employees,
    # proprietors' income split between labour and capital like the rest of income
    "With the self-employed": employees / (1 - taxes - shares["Proprietors' Income"]),
    "After depreciation": employees / (1 - taxes - shares["Consumption of Fixed Capital"]),
}
```
{% endcapture %}
{% include ft-chart.html id="lsh-measures" src="/assets/data/article-charts.json" label="Three measures of labour's share of US income, 1929 to 2025" code=code_measures mcp="What were the shares of US compensation of employees in gross domestic income, in income without proprietors' income and taxes on production, and in income after consumption of fixed capital and taxes on production, in each year from 1929 to 2025?" %}

**Counting the self-employed, labour's share fell by about 7 points against its post-war average, and its 2025 level was the lowest since the data starts in 1929.** Leaving depreciation out, the fall is about 4 points. Every measure shows a fall after 2000, so the decline is real, but its size depends on the choice by a factor of almost two.

The second trap is the start year. 1970 and 2000 were both high points of the share, and measured from either one the fall looks as large as it can. That's why the comparison here runs from the 1947-2000 average and from the 1990s average, which give falls of 4.6 and 4.9 points, close to each other.

The third is that a falling share is not falling pay. US pay after inflation kept rising after 2000, just more slowly than the income of the economy as a whole. How much of that gap came from the labour share and how much from prices and the spread of pay is the subject of [the test of the productivity-pay gap](/articles/productivity-pay-gap), which found the share to be the smaller part.

## What This Means for Long-Run Profit Assumptions

Constant shares are a reasonable starting point. They held in the United States for half a century and in Britain for most of the twentieth century, and in most of the G7 they held from 2004 to 2025 as well. But the data also shows that the split can move by several points and stay there: the US share fell after 2000 and never came back to its post-war average in the 25 years to 2025.

For anyone who forecasts profits that has a plain consequence. A model in which margins fall back to their post-war average assumes that labour wins back the points it lost, and nothing in the data to 2025 says when or whether that happens. Next to that, part of what looks like higher profits is higher depreciation, which companies have to spend again to keep their capital going. The series to watch are employees' share of income, the profit share of the national accounts, and unit labour costs against prices: a few years of pay rising faster than prices, with the share back above its 1990s level, would be the first sign that the split is moving back. That is my reading of the accounts, which show where the income went, not why.

[^keynes]: [John Maynard Keynes, Relative Movements of Real Wages and Output, Economic Journal, March 1939, reprinted in The Collected Writings of John Maynard Keynes](https://www.cambridge.org/core/books/collected-writings-of-john-maynard-keynes/relative-movements-of-real-wages-and-output-1939/7D8867CEFEC7E0BEA30AB9E1B2169EAD){:target="_blank"}
[^kn]: [Loukas Karabarbounis and Brent Neiman, The Global Decline of the Labor Share, Quarterly Journal of Economics 129(1), 2014 (NBER Working Paper 19136)](https://www.nber.org/papers/w19136){:target="_blank"}
[^ehs]: [Michael Elsby, Bart Hobijn and Ayşegül Şahin, The Decline of the U.S. Labor Share, Brookings Papers on Economic Activity, Fall 2013 (Federal Reserve Bank of San Francisco Working Paper 2013-27)](https://www.frbsf.org/economic-research/publications/working-papers/2013/27){:target="_blank"}

### Data and method

**Source:** for the United States, the Bureau of Economic Analysis' shares of gross domestic income (National Income and Product Accounts, table 1.11), yearly from 1929 to 2025: compensation of employees, wages and salaries, supplements, taxes on production and imports, subsidies, proprietors' income, rental income, domestic corporate profits, net interest, business transfer payments, the surplus of government enterprises and consumption of fixed capital. For the United Kingdom, the labour share of the whole economy excluding rents from the Bank of England's A millennium of macroeconomic data (v3.1), yearly from 1855 to 2016. For the G7, the International Labour Organization's modelled estimates of the labour income share, yearly from 2004 to 2025.

**How the series is built:** the BEA's shares are of gross domestic income, which includes depreciation and taxes on production, so employees' share is lower than in measures of income at factor cost. Corporate profits are those of domestic industries, with the inventory and capital consumption adjustments. The Bank of England's series adds an estimate of the labour income of the self-employed and leaves rents out of income, and the ILO's imputes the labour income of the self-employed from what similar employees earn. The levels of the three sources can't be compared with each other.

**What I did to it:** the decomposition takes the average share of each part over 1947 to 2000 and over the 1990s and subtracts it from the 2023 to 2025 average. The six parts add up to all of income, within the rounding of the published shares. The measure with the self-employed is employees' pay over income without proprietors' income and production taxes, which splits proprietors' income between labour and capital in the same proportion as the rest of the economy. The measure after depreciation is employees' pay over income without consumption of fixed capital and production taxes. For the G7 I compare three-year averages at both ends, because the ILO's yearly figures are estimates.

**Limits:** the accounts show where income went, not why. The ILO's last few years are modelled and revised, its data starts in 2004, and the Bank of England's series ends in 2016. The BEA's shares are revised with every comprehensive update of the national accounts.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the labour share by country, the shares of US income and the Bank of England's long series in its [economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Matthew Rognlie, [Deciphering the Fall and Rise in the Net Capital Share](https://www.brookings.edu/bpea-articles/deciphering-the-fall-and-rise-in-the-net-capital-share/){:target="_blank"} (2015), on how much of the rise in capital's share is depreciation and housing. Douglas Gollin, [Getting Income Shares Right](https://econpapers.repec.org/RePEc:ucp:jpolec:v:110:y:2002:i:2:p:458-474){:target="_blank"} (2002), on why the income of the self-employed changes labour shares across countries. Michael Elsby, Bart Hobijn and Ayşegül Şahin, [The Decline of the U.S. Labor Share](https://www.frbsf.org/economic-research/publications/working-papers/2013/27){:target="_blank"} (2013), on the measurement and the causes of the US fall. For profits against the economy, see [earnings growth against GDP growth](/articles/earnings-growth-vs-gdp-growth).

{% include ft-charts-script.html %}

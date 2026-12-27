---
title: "Productivity and Pay Tested: Where the Gap After 1973 Went"
seo_title: "The Productivity-Pay Gap: US Data From 1948 to 2025"
date: 2035-11-13 15:00:00 +0100
last_modified_at: 2035-11-13
permalink: /articles/productivity-pay-gap
excerpt: "From 1973 to 2025 an hour of work in US businesses came to produce about two and a half times as much, while the typical worker's pay after inflation rose by 14%. Most of that gap is about which prices and whose pay you measure."
description: "The productivity-pay gap tested on US data from 1948 to 2025: output per hour rose 158% after 1973, the typical worker's real pay 14%. Where the gap went."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Economics says pay follows what workers produce. In the United States the two moved together for 25 years after the Second World War and then came apart. Most of the gap turns out to be about which prices and whose pay you measure."
key_points:
  - "For 25 years after the Second World War, US pay rose as fast as what an hour of work produced. After 1973 the typical worker's pay after inflation rose by 14%, while output per hour rose about two and a half times."
  - "Most of that gap comes from two things: the prices households pay rose faster than the prices of what businesses make, and benefits and the best paid took a growing part of pay. A falling share of income for workers adds the rest, almost all of it after 2000."
  - "Productivity still moved pay: decades in which it grew faster brought faster pay growth, and in Britain average pay kept up with output for 160 years."
cover:
  image: /assets/images/articles/productivity-pay-gap/cover.jpg
  alt: "A black and white photograph of a long factory hall with a steel roof, where a row of unfinished airliners stands on an assembly line between scaffolding, workbenches and parts racks."
  credit: "Swissair, Assembly line of the Convair CV-240, between 1947 and 1958, ETH-Bibliothek Zürich, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Assembly_line_of_the_Convair_CV-240.jpg"
  position: "50% 45%"
  creator: "Swissair"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

From 1973 to 2025 the output of an hour of work in US businesses rose by 158%. Over the same years the hourly pay of production and nonsupervisory workers, the four in five private-sector employees who aren't managers, rose by 14% after inflation.

Did pay stop following productivity after 1973? For pay as a whole, mostly not: in decades when productivity grew faster, pay grew faster too. The large gap for the typical worker comes mostly from two other things. The prices households pay rose faster than the prices of what businesses make, and benefits and the pay of the best paid took a growing part of the total. A smaller share of income for workers adds the rest, almost all of it after 2000. This matters for every long-run wage forecast, from a pension fund's salary assumption to a central bank's view of what pay growth is safe. I use the Bureau of Labor Statistics' figures for US businesses from 1948 to 2025, with Britain since 1856 as a check. The test shows where the gap went, not why pay was spread the way it was.

## Pay Kept Pace With Output Until 1973

The idea that pay follows productivity is the oldest in the economics of wages. John Bates Clark put it in 1899: "At any one time wages tend to equal the product of the final unit of labor".[^clark] When workers produce more per hour, competition between employers should push their pay up by about as much. Productivity here is output per hour: what US businesses outside farming produce, after inflation, divided by the hours everyone in them worked. Pay is hourly compensation, which is wages plus what employers pay for pensions and social insurance.

For the first 25 years after the Second World War the two rose together:

{% capture code_together %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1948-01-01", end_date="2025-12-31")

# output per hour and real hourly compensation, nonfarm business sector, 2017 = 100
productivity = economics.get_labour_productivity(countries="United States", measure="nonfarm_business")
real_compensation = economics.get_hourly_compensation(countries="United States", real=True)

productivity = productivity.groupby(productivity.index.year).mean()["United States"]
real_compensation = real_compensation.groupby(real_compensation.index.year).mean()["United States"]

productivity = productivity / productivity.loc[1948] * 100
real_compensation = real_compensation / real_compensation.loc[1948] * 100
```
{% endcapture %}
{% include ft-chart.html id="ppg-together" src="/assets/data/article-charts.json" label="US productivity and real hourly compensation, 1948 to 2025" code=code_together mcp="What were US labour productivity (output per hour) and real hourly compensation in the nonfarm business sector in each year from 1948 to 2025, both set to 100 in 1948?" %}

**From 1948 to 1973 output per hour and pay after inflation both about doubled.** In 1973, the year of the first oil shock, when OPEC's embargo quadrupled the price of oil, productivity growth slowed, and pay slowed by more.

Most claims that the link between pay and productivity broke rest on this comparison. Two choices in it matter: whose pay it counts, and which prices it uses to take out inflation.

## The Typical Worker Fell Further Behind

Average compensation includes the pay of managers, executives and specialists at the top. The pay of production and nonsupervisory workers is closer to what a typical worker earns. It is wages only, without benefits, and from 1973 it barely moved:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1973-01-01", end_date="2025-12-31")

productivity = economics.get_labour_productivity(countries="United States", measure="nonfarm_business")
compensation = economics.get_hourly_compensation(countries="United States")
real_compensation = economics.get_hourly_compensation(countries="United States", real=True)
production_pay = economics.get_average_hourly_earnings(countries="United States", measure="production")

yearly = lambda series: series.groupby(series.index.year).mean()["United States"]
productivity, compensation, real_compensation, production_pay = map(yearly, [productivity, compensation, real_compensation, production_pay])

# deflate production workers' pay with the same consumer price index the BLS uses for compensation
consumer_prices = compensation / real_compensation
production_real = production_pay / consumer_prices

series = {"Output per hour": productivity, "Average compensation": real_compensation, "Production workers' pay": production_real}
series = {name: values / values.loc[1973] * 100 for name, values in series.items()}
```
{% endcapture %}
{% include ft-chart.html id="ppg-after" src="/assets/data/article-charts.json" label="US productivity, average compensation and production workers' pay, 1973 to 2025" code=code_after mcp="From 1973 to 2025, how much did US nonfarm business output per hour, real hourly compensation and the real average hourly earnings of production and nonsupervisory employees rise, each year set to 100 in 1973?" %}

**A typical worker in 2025 could buy only about a seventh more with an hour's pay than one in 1973, while that hour produced about two and a half times as much.** For more than three decades production workers earned less after inflation than in 1973, and only from 2009 were they above that level for good. Average pay did better than theirs, but it too fell well behind output.

## Prices and the Spread of Pay Made Most of the Gap

Each year output per hour grew about 1.6 percentage points faster than production workers' pay after inflation. That yearly gap can be split into three parts that add up. The first is prices: workers spend their pay on what households buy, which got dearer faster than what businesses make. The second is benefits and the spread of pay: the gap between average compensation and the wages of production workers. The third is the labour share, the part of business income that goes to workers. Which part mattered most changed after 2000:

{% capture code_split %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1973-01-01", end_date="2025-12-31")

productivity = economics.get_labour_productivity(countries="United States", measure="nonfarm_business")
compensation = economics.get_hourly_compensation(countries="United States")
real_compensation = economics.get_hourly_compensation(countries="United States", real=True)
compensation_output = economics.get_hourly_compensation(countries="United States", real=True, deflator="output")
production_pay = economics.get_average_hourly_earnings(countries="United States", measure="production")

yearly = lambda series: series.groupby(series.index.year).mean()["United States"]
productivity, compensation, real_compensation, compensation_output, production_pay = map(
    yearly, [productivity, compensation, real_compensation, compensation_output, production_pay]
)
production_real = production_pay / (compensation / real_compensation)

# growth a year in log points, and the gap split in three parts that add up
growth = lambda series, first, last: np.log(series.loc[last] / series.loc[first]) / (last - first)

split = {}
for first, last in [(1973, 2000), (2000, 2025), (1973, 2025), (1979, 2019)]:
    split[f"{first} to {last}"] = {
        "Labour share fell": growth(productivity, first, last) - growth(compensation_output, first, last),
        "Consumer prices rose faster than output prices": growth(compensation_output, first, last) - growth(real_compensation, first, last),
        "Benefits and the spread of pay": growth(real_compensation, first, last) - growth(production_real, first, last),
    }
```
{% endcapture %}
{% include ft-chart.html id="ppg-split" src="/assets/data/article-charts.json" label="Where the gap between US productivity and production workers' pay went" code=code_split mcp="For the US nonfarm business sector, what was the yearly growth of output per hour, of hourly compensation deflated by the output price deflator and by consumer prices, and of the real average hourly earnings of production and nonsupervisory employees, from 1973 to 2000 and from 2000 to 2025?" %}

**Prices and the spread of pay explain about four fifths of the gap, and a falling labour share the rest.** Until 2000, the year the dot-com boom peaked, the labour share hardly moved, and the gap came from prices and from production workers' wages falling behind average pay. After 2000 that order turned around: the spread of pay added little, and workers' share of income fell by about a seventh.

Martin Feldstein made the same point in 2008. Counted as total compensation and measured in the prices of what businesses produce, pay rose "at approximately the same annual rate" as productivity from 1970 to 2006.[^feldstein] The data to 2025 still shows that, apart from the fall in the labour share after 2000.

## Faster Productivity Went With Faster Pay

A gap between two lines doesn't say whether productivity stopped moving pay. If it still moves pay, the decades in which output per hour grew faster should also be the decades in which pay grew faster. They were:

{% capture code_link %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1948-01-01", end_date="2025-12-31")

productivity = economics.get_labour_productivity(countries="United States", measure="nonfarm_business")
compensation = economics.get_hourly_compensation(countries="United States")
real_compensation = economics.get_hourly_compensation(countries="United States", real=True)
production_pay = economics.get_average_hourly_earnings(countries="United States", measure="production")

yearly = lambda series: series.groupby(series.index.year).mean()["United States"]
productivity, compensation, real_compensation, production_pay = map(yearly, [productivity, compensation, real_compensation, production_pay])
production_real = production_pay / (compensation / real_compensation)

# growth a year over the ten years to each year, in log points
ten_years = lambda series: np.log(series).diff(10) / 10
link = {
    "Output per hour": ten_years(productivity),
    "Average compensation": ten_years(real_compensation),
    "Production workers' pay": ten_years(production_real),
}

# how much more pay growth came with a point more productivity growth
slope_average = np.polyfit(*np.array([link["Output per hour"], link["Average compensation"]])[:, 10:], 1)[0]
```
{% endcapture %}
{% include ft-chart.html id="ppg-link" src="/assets/data/article-charts.json" label="Ten-year growth of US productivity and real pay, 1958 to 2025" code=code_link mcp="What was the yearly growth of US nonfarm business output per hour and of real hourly compensation over rolling 10-year windows from 1948 to 2025, and how closely did the two move together?" %}

**When productivity grew a point faster, average pay grew about a point faster too, and production workers' pay about two thirds of a point.** Productivity grew fastest in the 1950s and 1960s and again around 2000, and pay after inflation grew fastest in the same decades. Anna Stansbury and Lawrence Summers ran a stricter version of this test on the years 1973 to 2016 and found "substantial evidence of linkage between productivity and compensation".[^ss]

So pay kept rising with productivity. For the typical worker it rose by less than one for one, and over half a century that shortfall added up to the gap.

## British Pay Kept Up for 160 Years

A gap that shows in one country could come from that country's labour market or its statistics. In Britain, the Bank of England's long dataset shows average pay keeping up with output since the 1850s:

{% capture code_uk %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="2025-12-31")

uk = economics.get_millennium_of_macroeconomic_data(series=["Labour productivity", "Real consumption wages"])

uk = uk.loc["1856":"2016"]
uk = uk / uk.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="ppg-uk" src="/assets/data/article-charts.json" label="UK labour productivity and real wages, 1856 to 2016" code=code_uk mcp="What were UK labour productivity and real consumption wages in the Bank of England millennium of macroeconomic data in each year from 1856 to 2016?" %}

**Over 160 years, average British pay after inflation grew about as fast as output per worker, at roughly 1.5% a year.** There was no lasting gap after 1973 either. The link also worked the other way after the financial crisis of 2008: output per worker barely grew, and pay after inflation fell.

These are averages, so they say nothing about the typical British worker. They do show that average pay keeping up with productivity over the long run is the normal case, and that the US gap from prices is specific to that country and how it measures them.

## Where the Productivity-Pay Gap Misleads

The first trap is the price index. Workers buy what households buy, including imports and housing, while output per hour is measured in the prices of what businesses produce, such as machines and computers. The prices households pay rose much faster:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1973-01-01", end_date="2025-12-31")

compensation = economics.get_hourly_compensation(countries="United States")
real_compensation = economics.get_hourly_compensation(countries="United States", real=True)
compensation_output = economics.get_hourly_compensation(countries="United States", real=True, deflator="output")
official_cpi = economics.get_consumer_price_index(countries="United States")

yearly = lambda series: series.groupby(series.index.year).mean()["United States"]
compensation, real_compensation, compensation_output, official_cpi = map(yearly, [compensation, real_compensation, compensation_output, official_cpi])

prices = {
    "Consumer prices": compensation / real_compensation,
    "Output prices": compensation / compensation_output,
    "Official consumer price index": official_cpi,
}
prices = {name: values / values.loc[1973] * 100 for name, values in prices.items()}
```
{% endcapture %}
{% include ft-chart.html id="ppg-prices" src="/assets/data/article-charts.json" label="US consumer prices and nonfarm business output prices, 1973 to 2025" code=code_prices mcp="How much did US consumer prices and the implicit price deflator of nonfarm business output rise from 1973 to 2025?" %}

Which consumer price index you use matters as well. From 1978 the BLS uses a research version of the index, which applies later methods to the past and rose a little more slowly than the official one.[^bls] With the official index, production workers' real pay rose by only 4% from 1973 to 2025 instead of 14%. That is why [the wage-price spiral test](/articles/wage-price-spiral), which uses the official index, found that their pay took almost half a century to recover.

The second is that wages aren't compensation. The pay of production workers leaves out what employers pay for pensions, social insurance and health insurance, which grew faster than wages. The part of the split for benefits and the spread of pay also holds differences between the two BLS surveys, so it can't say how much of it is inequality.

The third is the start year. 1973 was close to a peak in production workers' real pay, which makes the gap look as large as it can. As a check, I reran the split from 1979 to 2019, leaving out the oil shocks at the start and the pandemic at the end. The three parts hardly moved.

## What This Means for a Long-Run Wage Assumption

Productivity is what makes lasting growth of pay after inflation possible, and the data from 1948 to 2025 shows that it did. Decades of faster productivity brought faster pay, and in Britain average pay kept up with output for 160 years.

What doesn't follow one for one is the pay of a typical worker, measured in the prices households pay. In the United States it fell further behind every year after 1973. For anyone who sets a long-run wage assumption, such as the salary growth in a pension liability, that gives a simple order of work. Start from productivity growth, then take off what is specific to the measure: households' prices rising faster than business prices, the part of pay that goes to benefits and the top, and any fall in workers' share of income. Next to that, keep the price index the same throughout, because a different consumer price index alone can turn a rise of 14% into one of 4%. That is my reading of the data, and it only shows where the gap went.

[^clark]: [John Bates Clark, The Distribution of Wealth: A Theory of Wages, Interest and Profits, Macmillan, 1899](https://archive.org/details/distributionofwe00clariala){:target="_blank"}
[^feldstein]: [Martin Feldstein, Did wages reflect growth in productivity?, Journal of Policy Modeling 30(4), 2008](https://ideas.repec.org/a/eee/jpolmo/v30y2008i4p591-594.html){:target="_blank"}
[^ss]: [Anna Stansbury and Lawrence H. Summers, Productivity and Pay: Is the Link Broken?, PIIE Working Paper 18-5, 2018](https://www.piie.com/publications/working-papers/productivity-and-pay-link-broken){:target="_blank"}
[^bls]: [Bureau of Labor Statistics, Handbook of Methods, Office of Productivity and Technology: Calculation](https://www.bls.gov/opub/hom/opt/calculation.htm){:target="_blank"}

### Data and method

**Source:** for the United States, the Bureau of Labor Statistics' Productivity and Costs release for the nonfarm business sector, quarterly from 1947 to the fourth quarter of 2025: output per hour, hourly compensation, real hourly compensation, the implicit price deflator of output and the labour share, all indexed to 2017 = 100 (FRED series OPHNFB, COMPNFB, COMPRNFB, IPDNBS and PRS85006173). Production workers' pay is the BLS's average hourly earnings of production and nonsupervisory employees on private payrolls (Current Employment Statistics, FRED series AHETPI), monthly from 1964 to December 2025. For the United Kingdom, labour productivity (real GDP per worker) and real consumption wages (average weekly earnings over the consumer price index) from the Bank of England's A millennium of macroeconomic data (v3.1), yearly, which ends in 2016.

**How the series is built:** the nonfarm business sector is about three quarters of US output; it leaves out government, households, nonprofits and farms. Its hours and compensation include the self-employed. The BLS deflates compensation with the consumer price index for all urban consumers before 1978 and with its research series from 1978.

**What I did to it:** every series is averaged over each calendar year. Production workers' pay is deflated with the BLS's own consumer price deflator, which is hourly compensation divided by real hourly compensation, so that both pay series use the same prices. Compensation in output prices is hourly compensation over the output deflator. The split of the gap uses growth a year in log points, 1973 to 2025 and its two halves, so the three parts add up exactly: output per hour minus compensation in output prices (the labour share), compensation in output prices minus real compensation (prices), and real compensation minus production workers' real pay (benefits and the spread of pay). The link test regresses ten-year growth of pay on ten-year growth of output per hour from 1958 (from 1974 for production workers); the windows overlap, so the correlations of 0.75 and 0.55 overstate how much independent evidence there is.

**Limits:** the split is an accounting identity, not a model: it says where the gap went, not what caused it. The third part is what is left between two surveys with different coverage, so it mixes benefits, inequality and measurement. UK productivity and wages are averages and end in 2016.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has labour productivity, the labour share and wage growth by country in its [economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Anna Stansbury and Lawrence Summers, [Productivity and Pay: Is the Link Broken?](https://www.piie.com/publications/working-papers/productivity-and-pay-link-broken){:target="_blank"} (2018), on how closely pay followed productivity from year to year. Martin Feldstein, [Did wages reflect growth in productivity?](https://ideas.repec.org/a/eee/jpolmo/v30y2008i4p591-594.html){:target="_blank"} (2008), on compensation and the choice of price index. For pay over a far longer span, see [English real wages over 800 years](/articles/english-real-wages-800-years), and for profits against the economy, [earnings growth against GDP growth](/articles/earnings-growth-vs-gdp-growth).

{% include ft-charts-script.html %}

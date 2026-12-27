---
title: "Productivity and Pay Tested: Where the Gap After 1973 Went"
seo_title: "The Productivity-Pay Gap: US Data From 1948 to 2025"
date: 2035-11-13 15:00:00 +0100
last_modified_at: 2035-11-13
permalink: /articles/productivity-pay-gap
excerpt: "From 1973 to 2025 US output per hour rose by 158% and the real hourly pay of production workers by 14%. Prices and the spread of pay explain about four fifths of that gap, and a smaller share of income for labour after 2000 the rest."
description: "The productivity-pay gap tested on US data from 1948 to 2025: output per hour rose 158% after 1973 and production workers' real pay 14%. Where the gap went."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Economics says pay follows what workers produce. In the United States the two moved together for 25 years after the Second World War and then came apart. Most of the gap turns out to be about which prices and whose pay you measure."
key_points:
  - "From 1948 to 1973 US output per hour and real hourly compensation both about doubled. From 1973 to 2025 output per hour rose by 158%, average real compensation by 64% and production workers' real hourly pay by 14%."
  - "Of the yearly gap of about 1.6 points between productivity and production workers' pay, consumer prices rising faster than business output prices explain about a third, benefits and the spread of pay almost half, and a falling labour share after 2000 about a fifth."
  - "Decades of faster productivity growth brought faster pay growth, and in Britain average real wages kept pace with output per worker from 1856 to 2016."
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

Did pay keep following productivity after 1973? For pay as a whole, mostly yes. Hourly compensation, measured in the prices of what businesses sell, rose most of the way with output per hour, and in decades when productivity grew faster, pay did too. The large gap for the typical worker comes mostly from two other things: consumer prices rose faster than the prices of what businesses make, and benefits and the pay of the best paid took a growing part of the total. A smaller share of income for labour adds the rest, almost all of it after 2000. The link matters for every long-run forecast of wages, from a pension fund's salary assumption to a central bank's view of what pay growth is safe. The test uses the Bureau of Labor Statistics' figures for the US nonfarm business sector from 1948 to 2025, with Britain since 1856 as a check. It measures where the gap went, not why pay was spread the way it was.

## Pay Kept Pace With Output Until 1973

The idea that pay follows productivity is the oldest in the economics of wages. John Bates Clark put it in 1899: "At any one time wages tend to equal the product of the final unit of labor".[^clark] When workers produce more per hour, competition between employers should push their pay up by about as much. Productivity here is output per hour: what the nonfarm business sector produces in real terms, divided by the hours everyone in it worked. Hourly compensation adds employers' contributions for pensions and social insurance to wages and salaries.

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

**From 1948 to 1973 output per hour and real hourly compensation both about doubled.** From 1973, the year of the first oil shock, productivity growth slowed, and pay after inflation slowed by more. Over the whole period from 1948 to 2025 output per hour rose about five times and real compensation about three times.

Most claims that the link between pay and productivity broke rest on this comparison. Two of its choices matter: whose pay it counts and which prices it deflates by.

## The Typical Worker Fell Further Behind

Average compensation includes the pay of managers, executives and specialists at the top. The pay of production and nonsupervisory workers is closer to what a typical worker earns. It is wages only, without benefits, and it rose far less:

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

**From 1973 to 2025 output per hour rose by 158%, average real compensation by 64% and production workers' real pay by 14%.** For more than three decades production workers earned less after inflation than in 1973, and only from 2009 were they above that level for good.

A typical worker in 2025 could buy little more with an hour's pay than one in 1973, while the hour produced more than twice as much.

## Prices and the Spread of Pay Made Most of the Gap

The gap of about 1.6 points a year between output per hour and production workers' real pay can be split in three parts that add up. The first is the labour share: the part of the sector's income that goes to workers, which falls when compensation, measured in the prices of what the sector sells, grows more slowly than output per hour. The second is prices: workers spend their pay on what households buy, which got dearer faster than what businesses make. The third is the difference between average compensation and production workers' wages: benefits that aren't wages, and pay that rose faster at the top. The three changed places over time:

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

**From 1973 to 2025 prices explain about a third of the gap, benefits and the spread of pay almost half, and the labour share about a fifth.** Before 2000 the labour share hardly moved, and production workers' wages fell behind average compensation. After 2000, the peak of the dot-com boom, the order turned around. The spread of pay added little, and the labour share fell by about a seventh, which made it the largest part of the gap together with prices.

Martin Feldstein made the first point in 2008. Measured as total compensation and deflated by the prices of what businesses produce, pay rose "at approximately the same annual rate" as productivity from 1970 to 2006.[^feldstein] The data to 2025 shows most of that too: compensation in output prices rose by 120% against 158% for output per hour, and the difference is the labour share's fall after 2000.

## Faster Productivity Went With Faster Pay

A gap in levels doesn't say whether productivity kept moving pay. If it does, the decades in which output per hour grew faster should also be the decades in which pay grew faster, whatever happened to the gap. Over ten-year windows they were:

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

**A point more productivity growth went with about one point more growth of average real compensation, and about two thirds of a point for production workers.** Productivity growth was fastest in the 1950s and 1960s and again around 2000, and real pay grew fastest in the same decades. Anna Stansbury and Lawrence Summers ran a stricter version of this test on the years 1973 to 2016 and found "substantial evidence of linkage between productivity and compensation": a point more productivity growth went with 0.7 to 1 point more growth of both median and average compensation.[^ss]

Pay kept rising with productivity, by less than one for one for the typical worker, and over half a century the difference added up to the gap.

## British Pay Kept Up for 160 Years

A gap that shows in one country could come from that country's labour market. The Bank of England's long dataset gives British output per worker and average weekly earnings after consumer prices from 1856:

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

**From 1856 to 2016 British output per worker grew by 1.4% a year and average real wages by 1.5%.** There was no lasting gap after 1973 either: real wages grew faster than output per worker over 1973 to 2016. The link showed in the other direction after the financial crisis of 2008. Output per worker barely grew from 2007 to 2016, and real wages fell.

These are averages, like the US compensation series, so they say nothing about the typical British worker. They do show that average pay keeping up with productivity over the long run is the normal case, and that the US gap in consumer prices is specific to that country and its measures.

## Where the Productivity-Pay Gap Misleads

The first trap is the price index. Workers buy what households buy, including imports and housing, while output per hour is measured in the prices of what businesses produce, such as machines and computers whose prices rose slowly:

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

From 1973 to 2025 consumer prices rose about 6.6 times and output prices about 4.9 times. Which consumer price index you use matters as well. The BLS deflates compensation with a research series of the consumer price index from 1978, which applies later methods to the past and rose a little more slowly than the official index.[^bls] With the official index throughout, production workers' real pay rose by 4% from 1973 to 2025 instead of 14%, and passed its 1972 level only in 2020 instead of 2009. That is why [the wage-price spiral test](/articles/wage-price-spiral), which uses the official index, found that their pay took almost half a century to recover.

The second is that wages aren't compensation. The pay of production workers leaves out what employers pay for pensions, social insurance and health insurance, which grew faster than wages. The third part of the split holds this and the spread of pay together, as well as differences in how the two BLS surveys count workers and hours, so it can't say how much of it is inequality.

The third is the start year. 1973 was close to a peak in production workers' real pay, which makes the gap look as large as it can. As a check, I reran the split from 1979 to 2019, which leaves out the oil shocks at the start and the pandemic at the end. The three parts hardly moved: prices about two fifths of the gap, benefits and the spread of pay two fifths, and the labour share a sixth.

## What This Means for a Long-Run Wage Assumption

Productivity is what makes lasting growth of real pay possible, and the data from 1948 to 2025 shows that it did throughout. Average compensation, measured in the prices of what businesses sell, rose most of the way with output per hour, faster productivity decades brought faster pay, and in Britain average pay kept pace with output per worker for 160 years.

What doesn't follow one for one is the pay of a typical worker in the prices of what households buy. In the United States from 1973 to 2025 that grew by about 1.6 points a year less than productivity. Two lessons follow for anyone who sets a long-run wage assumption, such as the salary growth in a pension liability or the wage path in a forecast. Start from productivity growth, then take off what is specific to the measure: the gap between consumer and output prices, the share of pay that goes to benefits and the top, and any change in the labour share. And keep the price index consistent: with the official consumer price index, the real pay of US production workers rose by 4% over five decades, and with the research series the BLS uses, by 14%.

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

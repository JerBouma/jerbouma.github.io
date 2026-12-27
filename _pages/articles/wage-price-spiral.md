---
title: "The Wage-Price Spiral Tested: Pay Fell Behind Prices"
seo_title: "Wage Growth and Inflation: Which Leads? US Data 1965 to 2025"
date: 2035-10-30 15:00:00 +0100
last_modified_at: 2035-10-30
permalink: /articles/wage-price-spiral
excerpt: "US pay and prices rose by about 4% a year together from 1965 to 2025. In the bursts of 1974, 1980 and 2022, though, prices ran ahead of pay and real pay fell by up to 6% on a year earlier, while which of the two turned first changed from one burst to the next."
description: "Wage growth and inflation tested on US data from 1965 to 2025: in the bursts of 1974, 1980 and 2022 prices ran ahead of pay, and real pay fell by up to 6% on a year earlier."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "When inflation rises, the fear is that workers ask for more, firms raise prices to pay for it, and the two chase each other upwards. Sixty years of US pay and prices show which of the two ran ahead."
key_points:
  - "From 1965 to 2025 the hourly pay of US production workers rose by 4.2% a year on average and consumer prices by 3.9%, and the two moved closely together."
  - "At the peaks of 1974, 1980 and 2022 prices were rising faster than pay, and real pay fell by up to 6% on a year earlier; which of the two turned first changed each time."
  - "From the late 1990s to 2019 pay growth and inflation moved almost independently, and Britain from 1972 to 1976 is the clearest case of pay running ahead of prices for years."
cover:
  image: /assets/images/articles/wage-price-spiral/cover.jpg
  alt: "A black and white photograph of an office with two women at a desk behind a wooden counter, where miners in work clothes and a helmet wait behind a railing at the pay window."
  credit: "Russell Lee, Credit department of the company, miners drawing money in advance of payday, Inland Steel Company, Wheelwright, Kentucky, 1946, public domain (U.S. National Archives, Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Credit_department_of_the_company._Miners_are_pictured_drawing_money_in_advance_of_payday._Inland_Steel_Company..._-_NARA_-_541493.jpg"
  position: "50% 40%"
  creator: "Russell Lee"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In June 2022 US consumer prices were 9.1% higher than a year earlier, the fastest rise in four decades. The hourly pay of production and nonsupervisory workers, the four in five private-sector employees who aren't managers, was up 6.6%.

Does pay push prices up, or does it follow them? In 60 years of US data, neither reliably led. Pay and prices rose together, by about 4% a year, but at the peak of each big burst of inflation prices had run far ahead of pay, and real pay fell. That matters for every inflation forecast, because a spiral in which pay keeps prices rising is the reason central banks give for acting hard against high inflation. The test uses US hourly pay and consumer prices from 1965 to 2025, with the euro area and Britain as a check. It shows which moved first, not what caused what.

## Pay and Prices Rose Together for 60 Years

The idea of a wage-price spiral is older than any paper, but the clearest model of it comes from Olivier Blanchard. In "The Wage Price Spiral" of 1986, firms set prices as a markup on their wage costs and workers set wages on the prices they expect. Each side tries to catch up with the other, so a shock to prices or pay is passed back and forth for a long time before it fades.[^blanchard] The textbook part of this is not in doubt. Pay that rises faster than what workers produce raises the cost of every product, and firms pass that on. The question is which side usually starts.

Over six decades the two moved in a similar way:

{% capture code_together %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1964-01-01", end_date="2025-12-31")

# hourly earnings of production and nonsupervisory employees, change on a year earlier
pay_growth = economics.get_wage_growth(countries="United States", measure="production_hourly_earnings")

# consumer prices, all items, change on a year earlier
inflation = economics.get_inflation_rate(countries="United States")

pay_growth = pay_growth.loc["1965-01":"2025-12"]
inflation = inflation.loc["1965-01":"2025-12"]
correlation = pay_growth["United States"].corr(inflation["United States"])
```
{% endcapture %}
{% include ft-chart.html id="wps-together" src="/assets/data/article-charts.json" label="US pay growth and consumer price inflation, 1965 to 2025" code=code_together mcp="What was the yearly growth of average hourly earnings of US production and nonsupervisory employees and the US consumer price inflation rate in each month from 1965 to 2025, and what was the correlation between the two?" %}

**From 1965 to 2025 pay rose by 4.2% a year on average and prices by 3.9%.** The small gap is what workers gained in buying power. The two lines rose and fell together through the inflation of the 1970s, the slow fall of inflation after Paul Volcker's Federal Reserve raised rates in 1979, and the burst after the pandemic. Correlation measures how closely two series move, from 1 for in step to 0 for no link, and for these two it was almost 0.8.

That they moved together doesn't say which of the two led. The turning points of the big bursts show that better.

## Prices Outran Pay at Each Peak

If pay drove inflation, pay growth should rise above inflation and stay there while inflation climbs. In the three biggest bursts since 1965 the order of the turning points changed each time, and at each peak prices were far ahead:

{% capture code_turns %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1964-01-01", end_date="2025-12-31")

pay_growth = economics.get_wage_growth(countries="United States", measure="production_hourly_earnings")
inflation = economics.get_inflation_rate(countries="United States")

# the month each series peaked in the three biggest bursts of inflation
peaks = {}
for first, last in [("1972-01", "1977-12"), ("1978-01", "1983-12"), ("2021-01", "2025-12")]:
    peaks[f"{first[:4]} to {last[:4]}"] = {
        "Inflation peak": inflation.loc[first:last, "United States"].idxmax(),
        "Pay growth peak": pay_growth.loc[first:last, "United States"].idxmax(),
    }
```
{% endcapture %}
{% include ft-chart.html id="wps-turns" src="/assets/data/article-charts.json" label="US pay growth and consumer price inflation in the bursts of 1974, 1980 and 2022" code=code_turns mcp="In which month did US consumer price inflation peak and in which month did the yearly growth of average hourly earnings of production and nonsupervisory employees peak, in 1972 to 1977, 1978 to 1983 and 2021 to 2025?" %}

**Inflation reached 12% in 1974 and almost 15% in 1980, while pay growth peaked at about 8% and 9%.** In 1974, the year after the oil embargo quadrupled the price of crude, pay growth peaked two months before inflation, but at a far lower level. In 1980 inflation peaked in the spring and pay growth only in January 1981, ten months later. In 2022 pay growth peaked in March and inflation in June. Pay did run ahead once, before the first burst. In 1972, with President Nixon's wage and price controls holding inflation down, pay rose about 4 points faster than prices. From the summer of 1973, a few months before the oil embargo, prices were ahead again, and they stayed ahead until inflation peaked.

Bernanke and Blanchard came to the same view for the burst after the pandemic: "most of the rise in inflation in 2021 and 2022 was driven by developments that directly raised prices rather than wages", such as energy, food and the shortages in supply chains.[^bb]

## Real Pay Fell in Every Burst

Real pay is what pay buys after prices, and its growth shows how much more a worker can buy than a year earlier. If pay had been pushing prices upwards, real pay would have risen in the bursts. It fell in each of them:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1964-01-01", end_date="2025-12-31")

# hourly earnings after consumer price inflation, change on a year earlier
real_pay_growth = economics.get_wage_growth(countries="United States", measure="production_hourly_earnings", real=True)

# hourly earnings over the consumer price index, January 2021 = 100
pay = economics.get_average_hourly_earnings(countries="United States", measure="production")
prices = economics.get_consumer_price_index(countries="United States")
real_pay = (pay["United States"] / prices["United States"]).loc["2019-01":"2025-12"]
real_pay = real_pay / real_pay.loc["2021-01"] * 100
```
{% endcapture %}
{% include ft-chart.html id="wps-real" src="/assets/data/article-charts.json" label="US real pay growth and the level of real pay" code=code_real mcp="What was the yearly growth of average hourly earnings of US production and nonsupervisory employees after consumer price inflation in each month from 1965 to 2025?" %}

**At the low point of each burst, real pay was 4% lower than a year earlier in 1974 and 6% lower in 1980.** In the burst after the pandemic real pay fell for about two years, and by the summer of 2022 it was more than 3% below its level at the start of 2021. Pay then kept rising after inflation had come down, and by the autumn of 2024 real pay was back above that level. Catching up isn't certain, though: after the 1970s the real hourly pay of production workers did not get back to its peak of early 1973 for almost half a century, which has as much to do with productivity and how prices were measured as with inflation.

Economists at the IMF found the same across 38 advanced economies from 1960 to 2021. Of 79 episodes in which both prices and pay sped up, only a small minority were followed by a lasting rise in both. In the episodes most like 2021, with prices rising faster than pay, inflation usually came down while pay growth rose and real pay recovered.[^imf] It also fits Blanchard's model when prices start the spiral: workers catch up with prices they have already paid.

## The Link Faded From the Late 1990s

How closely pay and prices moved together changed over time. Over ten-year windows the correlation was highest in the 1980s and early 1990s, weak from the late 1990s to 2019 and high again after 2022:

{% capture code_link %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1964-01-01", end_date="2025-12-31")

pay_growth = economics.get_wage_growth(countries="United States", measure="production_hourly_earnings")
inflation = economics.get_inflation_rate(countries="United States")

# correlation over the 120 months to each month
rolling = pay_growth["United States"].rolling(120, min_periods=110).corr(inflation["United States"])
rolling = rolling.loc["1974-12":"2025-12"]

# which tells more about the next December's inflation: a December's inflation or its pay growth?
december = (inflation["United States"].to_frame("inflation").join(pay_growth["United States"].rename("pay"))).loc["1965":"2025"]
december = december[december.index.month == 12]
next_inflation = december["inflation"].shift(-1)
miss_by_inflation = (next_inflation - december["inflation"]).abs()
miss_by_pay = (next_inflation - december["pay"]).abs()
```
{% endcapture %}
{% include ft-chart.html id="wps-link" src="/assets/data/article-charts.json" label="Ten-year correlation of US pay growth and inflation, 1974 to 2025" code=code_link mcp="What was the correlation between the yearly growth of average hourly earnings of US production and nonsupervisory employees and US consumer price inflation over rolling 10-year windows of monthly data from 1965 to 2025?" %}

**In the ten years to December 2019 the correlation was 0.05: pay growth and inflation moved almost independently.** Inflation then swung with oil prices around 2%, while pay growth followed the job market, slow after the financial crisis of 2008 and faster as unemployment came down.

A simple forecast shows the same change. Before 1985, a year's pay growth was a better guide to the next year's inflation than that year's inflation itself: it missed by about 1.8 percentage points on average, against 2.1, though it was the closer guess in only 11 of the 20 years, so the edge could simply be chance. Pay growth moves slowly and followed the underlying trend, while headline inflation jumped with oil. From 1985 to 2019 both missed by about one point, and neither was the better guide. In neither period did inflation help forecast the next year's pay growth: a year's own pay growth did that far better.

## Real Pay Fell in Europe Too, Not in 1970s Britain

A pattern that holds in one country could be an accident of its institutions. In the euro area real pay fell in the burst after the pandemic as it did in the United States, while in Britain in the 1970s pay kept ahead of prices:

{% capture code_abroad %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2025-12-31", quarterly=True)

# euro area wages and salaries per hour, before and after consumer prices
pay_growth = economics.get_wage_growth(countries="Euro Area", measure="labour_cost")
real_pay_growth = economics.get_wage_growth(countries="Euro Area", measure="labour_cost", real=True)
inflation = (1 + pay_growth) / (1 + real_pay_growth) - 1

# the United Kingdom from the Bank of England's millennium of data, 1950 to 2016
history = Economics(start_date="1700-01-01", end_date="2025-12-31")

uk = history.get_millennium_of_macroeconomic_data(series=["Earnings per head", "Consumer price index"])
uk_growth = uk.pct_change(fill_method=None).loc["1950":"2016"]
```
{% endcapture %}
{% include ft-chart.html id="wps-abroad" src="/assets/data/article-charts.json" label="Pay growth and consumer price inflation in the euro area and the United Kingdom" code=code_abroad mcp="What was the yearly growth of the euro area labour cost index of wages and salaries, before and after inflation, in each quarter from 2010 to 2025, and what were UK average earnings per head and consumer prices in the Bank of England millennium dataset from 1950 to 2016?" %}

**In the euro area inflation peaked at 10% at the end of 2022 and pay growth nine months later, at about 5%.** Here prices turned first, the other way round from the United States. Real pay fell by about 6% on a year earlier, more than in the United States, and only grew again from the second half of 2023.

Britain in the 1970s is the exception, and it shows what a spiral looks like. From 1972 to 1976 average earnings rose faster than prices in every year, with pay up 29% in 1975 against prices up 23%. Unions bargained for pay that kept ahead of inflation, and inflation kept rising until a government pay policy in 1975 held pay growth back. As in the United States, the link between the two was weaker after the mid-1980s.

## Where the Wage-Price Story Misleads

The first trap is who is in the average. In April 2020 average hourly pay was 7.8% higher than a year earlier while prices were up 0.3%. That wasn't a pay rise. Millions of lower-paid workers in restaurants and shops lost their jobs, which lifted the average of those who kept working. Read as pay growth, that spring looks like the start of a spiral. As a check, I reran the forecast without 2019 to 2022: pay growth still missed the next year's inflation by a little less than inflation itself did, so the result doesn't come from the pandemic years.

The second is productivity. Pay can rise faster than prices without pushing them up, as long as workers produce more per hour. Unit labour costs measure that: the labour cost of each unit of output. They rose by about a point a year less than hourly pay:

{% capture code_costs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

# labour cost per unit of output and consumer prices
unit_labour_costs = economics.get_unit_labour_costs(countries="United States", growth=True, lag=4)
inflation = economics.get_inflation_rate(countries="United States")

unit_labour_costs = unit_labour_costs.loc["1965Q1":"2025Q4"]
inflation = inflation.loc["1965-01":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="wps-costs" src="/assets/data/article-charts.json" label="US unit labour costs and consumer price inflation, 1965 to 2025" code=code_costs mcp="What was the yearly growth of US unit labour costs in each quarter from 1965 to 2025, and how did it compare with US consumer price inflation?" %}

Unit labour costs followed inflation a little more closely than pay did, with a correlation of 0.83 against 0.78. For a view on whether pay is adding to inflation, pay growth minus the growth of output per hour is a better number than pay growth alone.

The third is the price index itself. Until January 1983 the US consumer price index counted the cost of owning a home through house prices and mortgage rates, and switched to an estimate of the rent owners would pay after that.[^bls] With mortgage rates far higher than ever before around 1980, that lifted measured inflation in 1979 and 1980, so the old index overstates how far prices ran ahead of pay in that burst.

## What This Means for an Inflation Forecast

Pay matters for inflation. Labour is the largest cost of most firms, so pay that rises faster than productivity pushes up prices, and Britain in the 1970s shows that pay and prices can chase each other for years.

What the US data from 1965 to 2025 does not show is pay carrying the bursts. In 1974, 1980 and 2022 prices had run far ahead of pay by the peak, and real pay fell. A rise in pay growth after a burst of prices is then mostly catching up, and it does not by itself mean a spiral. The sign of one is pay growth staying above inflation plus productivity growth, which shows up as unit labour costs rising faster than prices for more than a year. In the United States that came closest in 1972, by less than a point, while in Britain pay ran far ahead for five years. Outside such bursts, with inflation low and steady, pay growth said little about the next year's inflation at all.

[^blanchard]: [Olivier J. Blanchard, The Wage Price Spiral, Quarterly Journal of Economics 101(3), 1986](https://academic.oup.com/qje/article-abstract/101/3/543/1916893){:target="_blank"}
[^bb]: [Ben S. Bernanke and Olivier Blanchard, What caused the U.S. pandemic-era inflation?, Hutchins Center Working Paper, Brookings, 2023](https://www.brookings.edu/articles/what-caused-the-u-s-pandemic-era-inflation/){:target="_blank"}
[^imf]: [Jorge Alvarez, John Bluedorn, Niels-Jakob Hansen, Youyou Huang, Evgenia Pugacheva and Alexandre Sollaci, Wage-Price Spirals: What is the Historical Evidence?, IMF Working Paper 2022/221](https://www.imf.org/en/Publications/WP/Issues/2022/11/11/Wage-Price-Spirals-What-is-the-Historical-Evidence-525073){:target="_blank"}
[^bls]: [Bureau of Labor Statistics, Historical changes to the CPI](https://www.bls.gov/cpi/additional-resources/historical-changes.htm){:target="_blank"}

### Data and method

**Source:** for the United States, the Bureau of Labor Statistics' average hourly earnings of production and nonsupervisory employees on private payrolls (Current Employment Statistics, FRED series AHETPI, monthly from 1964) and the consumer price index for all urban consumers, all items, not seasonally adjusted, to December 2025; core inflation leaves out food and energy. US unit labour costs come from the OECD, quarterly from 1955. For the euro area, Eurostat's labour cost index of wages and salaries per hour worked and the harmonised index of consumer prices, quarterly from 2009. For the United Kingdom, average earnings per head and the consumer price index from the Bank of England's A millennium of macroeconomic data (v3.1), yearly, which ends in 2016.

**How the series is built:** pay is seasonally adjusted, prices are not, and both are taken as the change on the same month a year earlier. Production and nonsupervisory employees make up about four in five private-sector jobs; the BLS series for all employees starts only in 2006. The consumer price index for October 2025 was not collected during the US government shutdown, so that month is blank.

**What I did to it:** real pay growth is (1 + pay growth) / (1 + inflation) - 1, and the level of real pay is hourly earnings over the price index with January 2021 set to 100. The bursts are the three windows 1972 to 1977, 1978 to 1983 and 2021 to 2025, with the peak month of each series. The ten-year correlation uses the 120 months to each month. The forecast test takes the December values of each year, 1965 to 2024, and compares each December's inflation with the inflation and with the pay growth of the December before; the miss is the average absolute difference. As a check, a regression of a year's inflation on the inflation and pay growth of the year before gives pay growth a clear weight over 1965 to 2025 (t-value 3.7) and none from 1985 to 2019 (t-value 0.4); inflation adds nothing to the forecast of the next year's pay growth in any period (t-values below 1). Unit labour costs are compared with the inflation rate of the last month of each quarter.

**Limits:** which series moves first is not the same as which one causes the other: both answer the same shocks, from oil prices to the job market. Average hourly earnings move with the mix of jobs, the price index before 1983 counted mortgage costs, and three bursts in one country are few to generalise from.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which gives wage growth, inflation and unit labour costs by country in its [economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Jorge Alvarez and co-authors, [Wage-Price Spirals: What is the Historical Evidence?](https://www.imf.org/en/Publications/WP/Issues/2022/11/11/Wage-Price-Spirals-What-is-the-Historical-Evidence-525073){:target="_blank"} (2022), on the 79 episodes since 1960 and what followed them. Ben Bernanke and Olivier Blanchard, [What caused the U.S. pandemic-era inflation?](https://www.brookings.edu/articles/what-caused-the-u-s-pandemic-era-inflation/){:target="_blank"} (2023), on how much of the burst came from prices and how much from the job market. For how unemployment and pay growth were linked in the first place, see [the Phillips curve tested](/articles/phillips-curve-unemployment-inflation), and for the decade in which a spiral was most feared, [the Great Inflation of the 1970s](/articles/great-inflation-1970s).

{% include ft-charts-script.html %}

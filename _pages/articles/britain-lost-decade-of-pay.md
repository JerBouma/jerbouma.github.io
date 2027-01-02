---
title: "Britain's Lost Decade of Pay: Real Wages After 2008"
seo_title: "UK Real Wages Since 2008: Britain's Lost Decade of Pay"
date: 2037-12-01 15:00:00 +0100
last_modified_at: 2037-12-01
permalink: /articles/britain-lost-decade-of-pay
excerpt: "After the financial crisis, a week's pay in Britain bought about a tenth less by 2014 than in the spring of 2008. Only from 2025 did it stay above that level, after the longest wait for real wages since the wars with Napoleon."
description: "How UK real wages fell after 2008 and took 17 years to recover: pay growth against inflation, the productivity puzzle and the longest squeeze since 1822."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The financial crisis of 2008 hit Britain's banks first and its workers for much longer. Pay kept rising on paper, but for years it bought less than before, and a whole generation started work in that time."
cover:
  image: /assets/images/articles/britain-lost-decade-of-pay/cover.jpg
  alt: "Two cyclists and people on foot cross Waterloo Bridge in London on an April evening, blurred by their speed, with office blocks and towers on the far bank under a grey sky."
  credit: "Commuters on Waterloo Bridge, London, 10 April 2012, by jacme31, CC BY-SA 2.0 (Flickr via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Commuters_(6970826924).jpg"
  position: "50% 60%"
  creator: "jacme31"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

On 22 June 2010 George Osborne, chancellor for six weeks, stood up in the House of Commons with what he called an emergency budget. The crisis had left a hole in the public finances, and he set out the cuts to close it. One of them was a pay freeze of two years for most people who worked for the state, from nurses to civil servants, with only a small rise for those on the lowest pay.[^budget] When the freeze ended, rises were held to 1% a year until 2018. Pay in the private sector went much the same way, without any freeze.

How far did British pay fall behind prices after 2008, and why did it take so long to come back? A week's pay bought about a tenth less in the spring of 2014 than in the spring of 2008, and it only stayed above its old level from 2025, seventeen years later. On yearly figures it is the longest wait since the wars with Napoleon. It matters because over the long run pay can only grow as fast as what a worker produces in an hour, and after 2008 that stopped growing as well. I use the Office for National Statistics' average weekly earnings and consumer prices, monthly from 2000 to 2025, the OECD's figures for output per hour, and the Bank of England's millennium dataset for the wages of the two centuries before.

## Prices Ran Ahead of Pay for Seven Years

Before the crisis, pay in Britain rose by more than 4% a year, more than twice as fast as prices. Then the banks ran into trouble, Lehman Brothers failed in September 2008 and the economy shrank for more than a year. Employers who kept their staff held back on rises, and many workers accepted that as the price of keeping their job. At the same time prices kept rising, because the pound had lost about a fifth of its value against the currencies of Britain's trading partners, which made everything the country imports dearer, and because VAT went up to 20% in January 2011.[^vat] Rises in pay shrank, while prices kept going:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2019-12-31")

pay = economics.get_average_weekly_earnings(countries="United Kingdom", period="yearly")["United Kingdom"]
prices = economics.get_consumer_price_index(countries="United Kingdom", period="yearly")["United Kingdom"]

# the yearly change in pay and in prices, 2001 to 2019
pay_growth = pay.pct_change().loc["2001":"2019"]
inflation = prices.pct_change().loc["2001":"2019"]

# how far the pound fell against the currencies of Britain's trading partners, 2007 to 2009
pound = economics.get_real_effective_exchange_rate(countries="United Kingdom")["United Kingdom"]
fall = pound.loc["2009"] / pound.loc["2007"] - 1
```
{% endcapture %}
{% include ft-chart.html id="lwp-growth" src="/assets/data/article-charts.json" label="Yearly change in average weekly earnings and consumer prices in Britain, 2001 to 2019" code=code_growth mcp="How fast did average weekly earnings and the consumer price index of the United Kingdom rise in each year from 2001 to 2019?" %}

**Pay growth fell from more than 4% a year before the crisis to about 1%, well below inflation.**

The gap was never large in one year, a point or two, which is why it took a while before people called it a squeeze. In 2011 prices rose more than 4% while pay rose a little over 2%. Pay growth did not pick up when inflation came down either, and pay only caught up with prices in 2015, when cheap oil brought inflation down to almost nothing.

## A Week's Pay Bought a Tenth Less

Real pay is what a week's wages buy: the pay divided by the level of prices. If pay rises 2% and prices 4%, real pay falls by about 2%. Measured that way, the years after 2008 were a long slide:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2019-12-31")

pay = economics.get_average_weekly_earnings(countries="United Kingdom", period="monthly")["United Kingdom"]
prices = economics.get_consumer_price_index(countries="United Kingdom", period="monthly")["United Kingdom"]

# weekly pay divided by prices, as a three-month average with March 2008 at 100
real_pay = (pay / prices).rolling(3).mean()
real_pay = real_pay / real_pay.loc["2008-03"] * 100
real_pay = real_pay.loc["2000-01":"2019-12"]

# the rise in unemployment after 2007 and after 1979, yearly
history = Economics(start_date="1700-01-01")
unemployment = history.get_millennium_of_macroeconomic_data(series="Unemployment rate")["Unemployment rate"]
unemployment.index = unemployment.index.year
rise_after_2007 = unemployment.loc[2008:2013].max() - unemployment.loc[2007]
rise_after_1979 = unemployment.loc[1980:1986].max() - unemployment.loc[1979]
```
{% endcapture %}
{% include ft-chart.html id="lwp-real" src="/assets/data/article-charts.json" label="Real average weekly earnings in Britain, March 2008 = 100, January 2000 to December 2019" code=code_real mcp="What were the average weekly earnings of the United Kingdom divided by its consumer price index in each month from January 2000 to December 2019, with March 2008 at 100?" %}

**Even at the end of 2019, just before the pandemic, real pay was still about 4% below its level of 2008.**

On the payslip the amount still went up a little in most years, so it never looked like a cut, but each year it paid for a little less of the weekly shopping. Next to that, the loss was spread over many people. Unemployment rose by less than half as much as in the recession of the early 1980s, and economists at the Institute for Fiscal Studies found that real pay had fallen for people who stayed in the same job, not because cheaper workers had taken the place of dearer ones.[^ifs] I think employers held on to their staff and paid them less in real terms, where in earlier recessions they would have let them go.

## Output per Hour Stopped Growing

Over the long run a worker's pay follows what that worker produces. Output per hour is the value of everything the economy makes, after inflation, divided by the hours everyone worked. For almost thirty years before the crisis it grew a little over 2% a year in Britain, and after 2008 it more or less stopped:

{% capture code_productivity %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

productivity = economics.get_labour_productivity(countries="United Kingdom")["United Kingdom"]
productivity.index = productivity.index.year

# the trend of 1980 to 2007, carried forward to 2025
fit = np.polyfit(np.arange(1980, 2008), np.log(productivity.loc[1980:2007]), 1)
trend = np.exp(np.polyval(fit, np.arange(1980, 2026)))

# the growth of output per hour in the eighteen years before and after 2007
before = productivity[2007] / productivity[1989] - 1
after = productivity[2025] / productivity[2007] - 1
```
{% endcapture %}
{% include ft-chart.html id="lwp-productivity" src="/assets/data/article-charts.json" label="GDP per hour worked in the United Kingdom, 1980 to 2025, with the trend of 1980 to 2007" code=code_productivity mcp="What was the labour productivity, GDP per hour worked, of the United Kingdom in each year from 1980 to 2025, and how fast did it grow from 1980 to 2007 and from 2007 to 2019?" %}

**By 2019 output per hour was about a quarter below where the old trend would have put it.**

Economists at the Bank of England called this the productivity puzzle, and they never found one answer.[^puzzle] Their best guess was that the financial crisis itself had done lasting damage: banks lent less, companies invested less, and workers and money moved more slowly from weak firms to strong ones. My reading is that low pay and weak productivity fed each other: when workers cost less, firms had less reason to invest, and without that investment there was less to pay more from. The data only shows that both stalled at the same time. It can't say which one came first.

In 2025 output per hour was about 6% higher than in 2007, after eighteen years. In the eighteen years before 2007 it had grown by more than half.

## The Longest Wait Since Napoleon

Real wages have fallen before, and the Bank of England's dataset, which carries them back for centuries, shows how often.[^boe] I followed [eight centuries of English real wages](/articles/english-real-wages-800-years) in a separate article. On yearly figures a fall usually lasted a few years before pay bought more again. The spells below an earlier high that lasted longest were these:

{% capture code_spells %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

history = Economics(start_date="1700-01-01")
wage = history.get_millennium_of_macroeconomic_data(series="Real consumption wages")["Real consumption wages"]
wage.index = wage.index.year
wage = wage.loc[1800:2016]

# after 2016: average weekly earnings divided by consumer prices, from the level of 2016
economics = Economics(start_date="2000-01-01", end_date="2025-12-31")
pay = economics.get_average_weekly_earnings(countries="United Kingdom", period="yearly")["United Kingdom"]
prices = economics.get_consumer_price_index(countries="United Kingdom", period="yearly")["United Kingdom"]
ratio = pay / prices
ratio.index = ratio.index.year
wage = pd.concat([wage, wage[2016] * ratio.loc[2017:2025] / ratio[2016]])

# the years between each high and the first year the wage was higher again
spells, peak, peak_year = [], wage.iloc[0], wage.index[0]
for year, level in wage.iloc[1:].items():
    if level >= peak:
        if year - peak_year > 1:
            spells.append((peak_year, year, year - peak_year - 1))
        peak, peak_year = level, year
longest = sorted(spells, key=lambda spell: -spell[2])[:6]
```
{% endcapture %}
{% include ft-chart.html id="lwp-spells" src="/assets/data/article-charts.json" label="The six longest spells of British real wages below an earlier high, 1800 to 2025" code=code_spells mcp="Using the Bank of England's millennium of macroeconomic data, in which years from 1800 to 2016 was the real consumption wage of the United Kingdom below its highest level of the years before, and which spells lasted longest?" %}

**Of the long spells since 1800, the one after 2007 had one of the smallest falls, but only one spell lasted longer.**

The one longer spell ran from 1803 to 1822, the years of the wars with Napoleon and their aftermath. They brought war taxes, bad harvests and the Corn Laws of 1815, which kept the price of bread high, and real wages fell by almost a fifth. After 2007 the fall was less than a tenth on yearly figures, but it dragged on: real wages stayed below their high of 2007 for thirteen years, until 2021, a year lifted by the pandemic. Even the slump between the two world wars, with mass unemployment in the north of England, was over sooner. When Mark Carney, then governor of the Bank of England, spoke in Liverpool in December 2016, he said real earnings had grown "at the slowest rate since the mid-19th Century" and called it "the first lost decade since the 1860s".[^carney]

## Then and Now: Pay Fought Back After 2022

Real pay had only just reached its old level when the next squeeze came. On the monthly figures it touched the high of March 2008 early in 2022, fell back, and was above it again at the end of 2024. After Russia's invasion of Ukraine in February 2022, gas and food prices rose sharply, and by the autumn British inflation was above 10%. This time pay did respond. Nurses, rail workers, teachers and junior doctors went on strike, and pay rose 6% to 7% a year, faster than at any time since at least 2000. Side by side, the two falls look very different:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

pay = economics.get_average_weekly_earnings(countries="United Kingdom", period="monthly")["United Kingdom"]
prices = economics.get_consumer_price_index(countries="United Kingdom", period="monthly")["United Kingdom"]

# weekly pay divided by prices, as a three-month average
real_pay = (pay / prices).rolling(3).mean()

# from each high, with the high at 100, for 96 months
after_2008 = real_pay.loc["2008-03":].iloc[:97]
after_2008 = after_2008 / after_2008.iloc[0] * 100
after_2022 = real_pay.loc["2022-02":]
after_2022 = after_2022 / after_2022.iloc[0] * 100

# and where it stands, with March 2008 at 100
since_2000 = real_pay.loc["2000-03":] / real_pay.loc["2008-03"] * 100
```
{% endcapture %}
{% include ft-chart.html id="lwp-then-now" src="/assets/data/article-charts.json" label="Real average weekly earnings in Britain by months from the highs of March 2008 and February 2022, and from 2000 to 2025" code=code_then_now mcp="What were the average weekly earnings of the United Kingdom divided by its consumer price index in each month from January 2000 to December 2025, with March 2008 at 100?" %}

**After 2022 real pay fell about half as far as after 2008 and was back at its old high within four years.**

My reading is that the labour market made the difference: in 2022 employers were short of staff and workers pushed for rises, while after 2008 many were glad to keep their job. The high of early 2022 is a little flattering, as the lowest paid had lost their jobs or were on furlough in the pandemic, which lifted the average of those still paid. In December 2025 a week's pay in Britain bought about 1% more than in March 2008, close to where it had started seventeen years earlier.

For anyone who has to assume real wage growth, in a pension, a wage settlement or a valuation, the series I would watch is output per hour. Pay can rise faster than prices for a few years after a squeeze, as it did after 2022, but in the end output per hour decides whether it keeps doing so, and by 2025 it had barely grown since 2007.

[^budget]: [HM Government, "Government accepts pay review body recommendations" (21 March 2011), on the two-year freeze for public sector workers earning over £21,000 announced in the Budget of June 2010](https://www.gov.uk/government/news/government-accepts-pay-review-body-recommendations--4){:target="_blank"}
[^vat]: [HM Revenue and Customs, VAT rates: "The standard rate of VAT increased to 20% on 4 January 2011 (from 17.5%)"](https://www.gov.uk/vat-rates){:target="_blank"}
[^ifs]: [Richard Blundell, Claire Crawford and Wenchao Jin, "What Can Wages and Employment Tell Us about the UK's Productivity Puzzle?" (The Economic Journal, 124(576), 2014)](https://ideas.repec.org/a/wly/econjl/vy2014i576p377-407.html){:target="_blank"}
[^puzzle]: [Alina Barnett, Sandra Batten, Adrian Chiu, Jeremy Franklin and María Sebastiá-Barriel, "The UK productivity puzzle" (Bank of England Quarterly Bulletin, 2014 Q2)](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q2/the-uk-productivity-puzzle){:target="_blank"}
[^boe]: [Bank of England, A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}
[^carney]: [Mark Carney, "The Spectre of Monetarism", Roscoe Lecture, Liverpool John Moores University, 5 December 2016](https://www.bankofengland.co.uk/speech/2016/the-spectre-of-monetarism){:target="_blank"}

### Data and method

**Source:** average weekly earnings of Great Britain (whole economy, total pay, seasonally adjusted, series KAB9) from the Office for National Statistics and the consumer price index of the United Kingdom (series D7BT), also from the Office for National Statistics, monthly from January 2000 to December 2025; GDP per hour worked from the OECD, yearly from 1980 to 2025; and real consumption wages from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1800 to 2016.

**How the series is built:** real pay is average weekly earnings divided by consumer prices. Earnings include bonuses, which makes the months around bonus season noisy, and they are an average over everyone in work, so they rise when low-paid jobs disappear, as in 2020 and 2021. Output per hour is real GDP divided by the total hours worked, in US dollars at 2020 prices and purchasing power. The Bank of England's real consumption wage is earnings per head divided by the price of a household basket.

**What I did to it:** for the monthly charts I took a three-month average of real pay and set March 2008, its highest point before the crisis, to 100. The yearly changes in the first chart compare the average of a year's twelve months with the year before. The trend of output per hour is a straight line through its logarithm from 1980 to 2007, carried forward. For the long spells I carried the Bank of England's series on after 2016 with yearly average weekly earnings divided by consumer prices, and counted the years between each high and the first year the wage was higher again.

**Limits:** the Office for National Statistics' own measure of real pay uses a price index that includes housing costs (CPIH), which gives slightly different figures. Yearly figures say real wages were back above 2007 in 2021, a year lifted by the pandemic. The monthly figures reached the old level briefly in early 2022, and stayed above it from 2025. Average pay says nothing about how the loss was shared between workers. The figures before the twentieth century are reconstructions.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Office for National Statistics, the OECD and the Bank of England dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** João Paulo Pessoa and John Van Reenen, "[The UK Productivity and Jobs Puzzle: Does the Answer Lie in Wage Flexibility?](https://ideas.repec.org/a/wly/econjl/vy2014i576p433-452.html){:target="_blank"}" (The Economic Journal, 124(576), 2014), on why employment held up while output per hour stalled. Ryland Thomas and Nicholas Dimsdale, "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Bank of England, version 3.1), the dataset behind the long spells, an earlier version of which gave the chart in Carney's speech.

{% include ft-charts-script.html %}

---
title: "Kurzarbeit: Why German Jobs Survived the 2009 Recession"
seo_title: "Kurzarbeit in 2009: How Germany Kept Unemployment Down"
date: 2036-07-01 15:00:00 +0200
last_modified_at: 2036-07-01
permalink: /articles/germany-kurzarbeit-2009
excerpt: "In the 2009 recession German output fell about twice as far as American output, yet German unemployment rose by half a point while the US rate doubled to almost 10%. German firms cut hours instead of workers."
description: "Kurzarbeit in 2009 explained: German output fell further than US output, but unemployment barely rose because firms cut hours, not jobs. With GDP, jobs and hours."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "When orders for German machines and cars dried up after Lehman Brothers failed, most factories kept their workers and sent them home for part of the week. The state paid much of the difference."
cover:
  image: /assets/images/articles/germany-kurzarbeit-2009/cover.jpg
  alt: "Olaf Scholz, then Germany's labour minister, in a dark pinstripe suit and red tie, smiling as he talks to a woman at an outdoor campaign event in August 2009, with a glass pavilion and trees behind him."
  credit: "Olaf Scholz, August 2009, SPD Schleswig-Holstein, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Olaf_Scholz,_August_2009-2_-_by_SPD-Schleswig-Holstein.jpg"
  position: "60% 40%"
  creator: "SPD Schleswig-Holstein"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In the winter after Lehman Brothers failed in September 2008, the order books of German industry emptied within a few months. Germany makes the machines, cars and chemicals that the rest of the world buys when it invests, and the rest of the world had stopped investing. Instead of laying off their workers, thousands of firms in the metal and engineering industries filed a form with the Federal Employment Agency and put them on *Kurzarbeit*, short-time work: fewer hours per week, with the agency paying a large part of the pay lost on the hours not worked.

Why did German unemployment hardly rise in 2009, when German output fell further than American output? Because German firms cut the hours of the people they employed, while American firms cut the number of people, and short-time work was one of the ways they did it. It matters for every recession, because whether a shock lands on hours or on jobs decides how many people lose their income and how fast an economy can start up again. I follow it with quarterly GDP and unemployment from Eurostat, the OECD and the US Bureau of Labor Statistics from 2006 to 2012, and up to 2025 where it says where things stand.

## German Output Fell Twice as Far

The crisis started in American mortgages and banks, but it hit Germany through trade. When credit froze in the autumn of 2008, companies around the world cancelled orders for equipment, and shipping, car sales and factory investment fell together. An economy that lives from selling exactly those goods took the larger blow:

{% capture code_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2012-12-31")

# quarter-on-quarter growth of real GDP, compounded into an index, first quarter of 2008 = 100
growth = economics.get_gross_domestic_product_growth(countries=["Germany", "United States"])
growth.index = growth.index.astype(str)
level = (1 + growth).cumprod()
gdp = (level / level.loc["2008Q1"] * 100).loc["2006Q1":"2012Q4"]
```
{% endcapture %}
{% include ft-chart.html id="kza-gdp" src="/assets/data/article-charts.json" label="Real GDP of Germany and the United States, quarterly, 2006 to 2012" code=code_gdp mcp="Using quarterly real GDP growth, how did the output of Germany and the United States move from 2006 to 2012, as an index with the first quarter of 2008 at 100?" %}

**At the low, in early 2009, German output was about 7% below its level of a year before, twice the American fall.**

Over the whole of 2009 the German economy shrank by about 5.5%, its deepest fall in any year from 1950 to 2025, against about 2.6% for the United States. By the usual rule, a fall in output that large should have cost Germany far more jobs than America. In the [link between growth and unemployment that Arthur Okun described](/articles/okuns-law-growth-unemployment), each point of output lost pushes unemployment up, and on that reading Germany was due for the worse labour market of the two.

## Unemployment Hardly Moved in Germany

In the United States, where the crisis came with a collapse of house building and a run on the banks, firms let people go month after month. In Germany the unemployment rate barely changed:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2006-01-01", end_date="2025-12-31")

# unemployment rate, quarterly average of the monthly survey rates
unemployment = economics.get_unemployment_rate(countries=["Germany", "United States"], period="quarterly")
```
{% endcapture %}
{% include ft-chart.html id="kza-jobs" src="/assets/data/article-charts.json" label="Unemployment in Germany and the United States, quarterly, 2006 to 2012 and 2006 to 2025" code=code_jobs mcp="What was the quarterly unemployment rate of Germany and the United States from 2006 to 2025?" %}

**US unemployment doubled to almost 10% by the end of 2009, while German unemployment rose by about half a point.**

German unemployment went from 7% to 7.5% at its worst, in the summer of 2009, and by the middle of 2010 it was below where it had been before Lehman fell. It then kept falling for a decade. In the last quarter of 2025 it was 3.9%, about half its level of 2009.

One part of the gap is a matter of how people are counted. Both countries use the international definition, under which a German worker on short-time work has a job and counts as employed, also when the working week is cut by half. In the United States a worker who is laid off temporarily and expects to be called back counts as unemployed, even without looking for work.[^bls] That difference matters little in a long downturn, but it becomes large in a shock that is expected to pass quickly.

## Kurzarbeit Spread the Cut Over Everyone

Short-time work is an old German idea. It started in the mining industry in 1910 and became a national scheme in 1927.[^ilo] A firm that can show its loss of work is temporary applies to the Federal Employment Agency, cuts the hours of some or all of its staff, and the agency pays the workers about 60% of the pay they lose on the hours they no longer work.[^imf] The worker keeps the job and most of the income, and the firm keeps a trained workforce without paying for idle hours.

In 2009 the government of Angela Merkel, with Olaf Scholz as labour minister, made the scheme larger and longer. A firm could use it for up to two years, temporary and fixed-term workers were let in, and the agency took over the social security contributions that employers paid on the hours not worked, so keeping an idle worker became much cheaper.[^ilo] The number of people on short-time work rose to about 1.4 million in May 2009.[^bundestag] Most of them were men in the metal, engineering and car industries, which the collapse in exports hit hardest. It was the widest use of the scheme since the years after reunification.[^ilo] For a worker it meant a shorter week and a somewhat smaller pay packet. For a firm it meant that the welders and machine operators it had trained were still on the payroll when the orders returned.

## Hours Fell, and So Did Output per Hour

The clearest way to see what happened is to split output into two parts: the total number of hours worked, and how much each hour produces. In 2009 both countries lost output, but they lost it in different places:

{% capture code_hours %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2012-12-31")

# real GDP (Global Macro Database) and GDP per hour worked (OECD), 2007 = 100
countries = ["Germany", "United States"]
gdp = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True, gmdb_source=True)
per_hour = economics.get_labour_productivity(countries=countries)
gdp.index = gdp.index.astype(str)
per_hour.index = per_hour.index.astype(str)

hours = gdp / per_hour  # total hours worked, implied
hours = hours / hours.loc["2007"] * 100
productivity = per_hour / per_hour.loc["2007"] * 100
```
{% endcapture %}
{% include ft-chart.html id="kza-hours" src="/assets/data/article-charts.json" label="Total hours worked and output per hour in Germany and the United States, 2005 to 2012" code=code_hours mcp="Using the OECD's GDP per hour worked and real GDP from the Global Macro Database, how did output per hour and total hours worked move in Germany and the United States from 2005 to 2012, with 2007 at 100?" %}

**In 2009 total hours worked fell about 6% in the United States and each remaining hour produced more, while in Germany hours fell less than 3% and each hour produced less.**

An American factory that lost a large part of its orders typically laid off a large part of its staff, and the people who stayed were kept busy. A German factory kept almost everyone, so there were more workers than there was work, and output per hour fell. Economists call this labour hoarding. Its cost was carried by the firms, in lower profits, and by the state, through the agency. What Germany bought with that money was a trained workforce that was already in place when the orders came back in 2010.

## Kurzarbeit Was Not the Whole Story

The scheme gets most of the credit, but the economists who looked closely found more. Michael Burda and Jennifer Hunt estimated that about 40% of the jobs that Germany 'should' have lost were never there to lose, because firms had hired cautiously in the boom of 2005 to 2008 and did not trust it to last. Another 20% they put down to years of modest wage rises, which kept German workers cheap enough to keep. They also pointed to the working-time accounts that many firms had built up, where overtime is saved as hours rather than paid out and can be run down in a slump.[^burda] The IMF estimated that only about a third of the fall in hours per worker came from short-time work, and the rest from those accounts and from leave that people took.[^imf]

My reading is that the kind of shock mattered as much as the scheme. German firms lost orders that they expected to come back, for products that need skilled workers who are hard to find again once they are gone. Many of the American jobs that disappeared were in house building in particular, which was not coming back soon after a housing bust, so there was little reason to hold on to those workers.

## Then and Now: The Pandemic Put Six Million on Short Time

The scheme got its largest test in the spring of 2020, when lockdowns closed shops, restaurants and factories across Europe and America in the same weeks. Germany relied on short-time work again, this time far outside industry, and around six million people were on it at the end of April 2020, about four times the peak of 2009.[^bz] The United States let the shock land on jobs, many of them counted as temporary layoffs. The two countries came through the lockdowns very differently:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2022-12-31")

countries = ["Germany", "United States"]
growth = economics.get_gross_domestic_product_growth(countries=countries)
unemployment = economics.get_unemployment_rate(countries=countries, period="quarterly")
growth.index = growth.index.astype(str)
unemployment.index = unemployment.index.astype(str)

# real GDP with the fourth quarter of 2019 = 100
level = (1 + growth).cumprod()
gdp = (level / level.loc["2019Q4"] * 100).loc["2019Q4":"2022Q4"]
unemployment = unemployment.loc["2019Q4":"2022Q4"]
```
{% endcapture %}
{% include ft-chart.html id="kza-then" src="/assets/data/article-charts.json" label="Real GDP and unemployment of Germany and the United States, quarterly, 2019 to 2022" code=code_then_now mcp="How did quarterly real GDP, with the fourth quarter of 2019 at 100, and the quarterly unemployment rate of Germany and the United States move from the end of 2019 to the end of 2022?" %}

**US unemployment averaged 13% in the second quarter of 2020, while German unemployment never went above 4%.**

Germany kept its jobs again, but this time it did not recover faster. By the end of 2021 American output was about 5% above its level before the pandemic, helped by large payments to households, and German output was only just back where it had started. Keeping people in their jobs protects their income and the skills a firm needs. It does little to bring demand back, though, and when a shock lasts longer than expected it can keep workers in firms that will not recover.

For a professional the two episodes say which numbers to read together in a downturn. The unemployment rate alone can hide a large fall in work in countries with short-time schemes, so it pays to watch total hours worked and output per hour next to it, and the number of workers on short time, which the Federal Employment Agency publishes every month.

[^ilo]: [International Labour Organization, "Germany's response to the crisis", G20 country brief, April 2010](https://webapps.ilo.org/public/libdoc/jobcrisis/download/g20_germany_countrybrief.pdf){:target="_blank"}
[^imf]: [IMF, "Kurzarbeit: Germany's Short-Time Work Benefit", 11 June 2020](https://www.imf.org/en/News/Articles/2020/06/11/na061120-kurzarbeit-germanys-short-time-work-benefit){:target="_blank"}
[^bundestag]: [Wissenschaftliche Dienste des Deutschen Bundestages, "Kurzarbeit in der COVID-19-Pandemie", Aktueller Begriff 05/20, 6 May 2020](https://www.bundestag.de/resource/blob/694420/Kurzarbeit_Corona.pdf){:target="_blank"}
[^bls]: [US Bureau of Labor Statistics, Current Population Survey, Concepts and Definitions](https://www.bls.gov/cps/definitions.htm){:target="_blank"}
[^burda]: [Michael C. Burda and Jennifer Hunt, "What Explains the German Labor Market Miracle in the Great Recession?", Brookings Papers on Economic Activity, Spring 2011](https://www.brookings.edu/articles/what-explains-the-german-labor-market-miracle-in-the-great-recession/){:target="_blank"}
[^bz]: [Börsen-Zeitung, "Kurzarbeit auf Rekordhoch", 3 June 2020](https://www.boersen-zeitung.de/konjunktur-politik/kurzarbeit-auf-rekordhoch){:target="_blank"}

### Data and method

**Source:** quarterly real GDP growth from Eurostat for Germany and the OECD for the United States; the monthly unemployment rate from Eurostat for Germany and the US Bureau of Labor Statistics for the United States, 2006 to 2025; yearly real GDP from the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"} of Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen; and GDP per hour worked from the OECD Productivity database, 2005 to 2012.

**How the series is built:** GDP growth is the change in real GDP on the previous quarter, seasonally and calendar adjusted. The unemployment rate is the share of the labour force without work and looking for it, from labour force surveys, seasonally adjusted, under the International Labour Organization's definition. GDP per hour worked is in US dollars at constant prices and purchasing power parities.

**What I did to it:** the quarterly growth rates are compounded into an index, with the first quarter of 2008 = 100 for the recession and the fourth quarter of 2019 = 100 for the pandemic. The monthly unemployment rates are averaged per quarter. Total hours worked are implied by dividing real GDP by GDP per hour worked, and both are rebased to 2007 = 100.

**Limits:** the German growth rates are rounded to a tenth of a percent, so the quarterly index drifts slightly from the official level; the yearly falls of 2009 match the Global Macro Database. The implied hours combine two sources and are an approximation. The US has no unemployment rate for October 2025, so its last quarter is the third of 2025. The numbers of workers on short-time work and the estimates of what caused the German result come from the sources cited, not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Eurostat, the OECD, the Bureau of Labor Statistics and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael C. Burda and Jennifer Hunt, ["What Explains the German Labor Market Miracle in the Great Recession?"](https://www.brookings.edu/articles/what-explains-the-german-labor-market-miracle-in-the-great-recession/){:target="_blank"} (Brookings Papers on Economic Activity, 2011). Alexander Hijzen and Danielle Venn, ["The Role of Short-Time Work Schemes during the 2008-09 Recession"](https://doi.org/10.1787/5kgkd0bbwvxp-en){:target="_blank"} (OECD Social, Employment and Migration Working Papers No. 115, 2011). Andreas Crimmann and Frank Wießner, ["Verschnaufpause dank Kurzarbeit"](https://doku.iab.de/kurzber/2009/kb1409.pdf){:target="_blank"} (IAB-Kurzbericht 14/2009).

{% include ft-charts-script.html %}

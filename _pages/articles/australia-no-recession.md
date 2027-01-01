---
title: "How Australia Went Almost 30 Years Without a Recession"
seo_title: "Australia's Record Run Without a Recession, 1991 to 2020"
date: 2038-01-26 15:00:00 +0100
last_modified_at: 2038-01-26
permalink: /articles/australia-no-recession
excerpt: "After the recession of 1991 Australia's economy did not shrink for two quarters in a row until the pandemic of 2020, and over those 28 years it grew to about two and a half times its size."
description: "Why Australia had no recession from 1991 to 2020: the recession we had to have, the inflation target, China's demand for iron ore and coal, and the per person recession of 2023 and 2024."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1991 Australia came out of a recession its own Treasurer had called necessary. It then went through the Asian crisis and the global financial crisis without another one."
cover:
  image: /assets/images/articles/australia-no-recession/cover.jpg
  alt: "A long bulk carrier with a dark hull and a red waterline, loaded low in the water, sails out of Port Hedland harbour under a blue sky with tugboats beside it, seen from a rocky shore."
  credit: "Bulk carrier Maria in Port Hedland harbour, 2023, Kgbo, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Bulk_Carrier_Maria_in_Port_Hedland_Harbour,_2023,_01.jpg"
  position: "50% 60%"
  creator: "Kgbo"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In November 1990, with unemployment rising and businesses failing, the Treasurer, Paul Keating, told reporters that this was "a recession that Australia had to have".[^keating] The Reserve Bank had pushed the rate banks pay each other for overnight money to 18% in 1989 to cool a boom in property and credit, and the economy had gone into reverse. The remark followed Keating for the rest of his career.

How long did it take before Australia had its next recession? It took almost 29 years, as from the middle of 1991 until the pandemic of 2020 the economy never shrank for two quarters in a row. Over that time it grew to about two and a half times its size. It matters because it shows what it takes for an economy to keep growing for that long, and how much of it came down to what China wanted to buy. I use the OECD's quarterly national accounts and monthly unemployment rates, 1960 to 2025, the Global Macro Database for yearly GDP per person and the World Bank's commodity prices.

## The Recession We Had to Have

A recession has no official definition in Australia. The usual rule of thumb is two quarters in a row in which the economy produces less than in the quarter before. By that rule the recession of 1990 and 1991 ended in the middle of 1991, and the next one came only with the lockdowns of 2020:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

growth = economics.get_gross_domestic_product_growth(countries=["Australia"])["Australia"]
growth = growth.loc["1980Q1":"2025Q4"]

# quarters with a fall during the run from the third quarter of 1991 to the end of 2019
falls = growth.loc["1991Q3":"2019Q4"][growth.loc["1991Q3":"2019Q4"] < 0]
```
{% endcapture %}
{% include ft-chart.html id="anr-growth" src="/assets/data/article-charts.json" label="Quarterly real GDP growth of Australia, 1980 to 2025" code=code_growth mcp="Using the OECD quarterly national accounts, what was the real GDP growth of Australia on the quarter before in each quarter from 1980 to 2025, and in which quarters between the third quarter of 1991 and the end of 2019 did it fall?" %}

**In the 114 quarters from the middle of 1991 to the end of 2019 output fell six times, and never twice in a row.**

The recovery itself was slow, and for many families the recession did not end in 1991. Companies kept letting people go well after output had started to grow again, and unemployment reached its high point only at the end of 1992:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1978-01-01", end_date="2025-12-31")

unemployment = economics.get_unemployment_rate(countries=["Australia"], period="monthly")["Australia"]
unemployment = unemployment.dropna()
```
{% endcapture %}
{% include ft-chart.html id="anr-jobs" src="/assets/data/article-charts.json" label="Unemployment rate of Australia, monthly, 1978 to 2025" code=code_jobs mcp="Using the OECD monthly unemployment rates, what was the unemployment rate of Australia in each month from February 1978 to December 2025, and when was it highest in the early 1990s?" %}

**At the end of 1992 more than one in nine Australians who wanted a job could not find one.**

It then took until the start of 2008 to bring that down to 4%. Jobs came back slowly, year after year, because nothing interrupted the growth for long enough to undo it.

## Inflation Was Brought Under Control

In the 1980s consumer prices had risen by about 8% a year on average, and every time the economy picked up, the Reserve Bank had to choke it off again. The recession of 1990 and 1991 pushed inflation down, and in 1993 the bank said for the first time that it would aim to keep inflation at 2 to 3% on average.[^target] The target was meant as an average over the ups and downs of the economy, so a single year above it was no failure.

Next to that, the Australian dollar had floated since December 1983, [after years of being set by a committee of officials](/articles/australia-dollar-float-1983). When the Asian financial crisis hit Australia's biggest customers in 1997 and 1998, the dollar fell and made Australian exports cheaper, and the economy kept growing. The two worst quarters of the run show how thin the margin could be at times. At the end of 2000, after a new goods and services tax had been brought in and building had been brought forward ahead of it, output fell 0.4% in a quarter, and it grew again in the next.

## China Bought the Iron Ore and the Coal

From the early 2000s China built cities, railways and steel mills at a pace the world had not seen, and Australia had the iron ore and coal it needed. Their prices rose far above anything in the 1990s, even after the fall of 2008:

{% capture code_ore %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

# in US dollars of December 2025, deflated with US consumer prices
prices = economics.get_commodity_prices(
    commodity=["Iron ore cfr spot", "Coal Australian"], deflate_with="United States"
)
```
{% endcapture %}
{% include ft-chart.html id="anr-ore" src="/assets/data/article-charts.json" label="Iron ore and Australian coal prices in US dollars of December 2025, 1990 to 2025" code=code_ore mcp="Using the World Bank Pink Sheet, what were the monthly prices of iron ore and Australian coal from January 1990 to December 2025 in US dollars of December 2025, deflated with US consumer prices?" %}

**After inflation, iron ore cost about three times as much in the early 2010s as it had in the 1990s.**

That helped most in the global financial crisis. After Lehman Brothers collapsed in September 2008, the price of iron ore more than halved within months and the economy shrank in the last quarter of the year. Then the Reserve Bank cut interest rates quickly, the government sent cash payments to households, the dollar fell by nearly a third and China spent heavily to keep its own economy going. In the Reserve Bank's account, those together made the downturn far milder than expected.[^lowe] Treasury economists later estimated that without the government's spending the economy would have shrunk for three quarters in a row.[^treasury] So China was one reason the run survived 2008, and the policy response was at least as important.

In June 2017 Australia reached 103 quarters without a recession, matching the Netherlands for the longest run of growth of any rich country on record.[^record] It kept going for another two and a half years.

## The Pandemic Ended It

In March 2020, as the virus spread, the government closed the country's borders, and in the weeks after that shops, restaurants and offices closed across the states. In the three months to June output fell by 7.1%, the largest fall in a quarter since the OECD's data begins in 1960 and more than three times the worst quarter of the 1970s. Added to a small fall at the start of the year, that made it a recession by the rule of thumb, the first since 1991.

The recession was short. Output rose again from the middle of 2020, and unemployment, which had gone above 7%, fell in 2022 to its lowest level since the monthly data begins in 1978.

## Then and Now: A Recession per Person in 2023 and 2024

The long run also had help from people. Australia's population grew by about 1.4% a year from 1992 to 2019, faster than in most rich countries, mostly through migration. More people means more output, even when each of them produces no more than before. After the pandemic, with the borders open again and migration at a record, that gap showed up clearly:

{% capture code_person %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

total = economics.get_gross_domestic_product(countries=["Australia"], inflation_adjusted=True, growth=True)
per_person = economics.get_real_gross_domestic_product_per_capita(countries=["Australia"], growth=True)
population = economics.get_population_statistics(countries=["Australia"], growth=True)
```
{% endcapture %}
{% include ft-chart.html id="anr-person" src="/assets/data/article-charts.json" label="Real GDP growth of Australia, in total and per person, 1992 to 2025" code=code_person mcp="Using the Global Macro Database, what was the yearly growth of real GDP, of real GDP per person and of the population of Australia from 1992 to 2025?" %}

**In 2023 and 2024 the economy as a whole kept growing, while output per person fell in both years.**

By the rule of thumb there was no recession, and yet the headlines called it one: output per person fell for six quarters in a row up to the middle of 2024.[^percap] Higher interest rates and prices had squeezed households, and the population was growing by 2 to 2.5% a year. Seen per person, the long run was also less smooth than the total suggests. Output per person grew by about 1.8% a year from 1992 to 2019, against 3.2% for the economy as a whole, and in 2009 it went slightly backwards.

In 2025 the economy grew by about 2% and output per person barely rose. Unemployment was 4.1% in December 2025. For a country that grows through migration, the series I would watch are output per person next to the total and the unemployment rate. The total says whether there is a recession by the rule of thumb, and the other two whether people notice one.

[^keating]: [SBS News, The year of record interest rates: 1990](https://www.sbs.com.au/news/article/the-year-of-record-interest-rates-1990/3oir2lrnc){:target="_blank"}
[^target]: [Guy Debelle and Glenn Stevens, Monetary Policy Goals for Inflation in Australia, Reserve Bank of Australia, Research Discussion Paper 9503, March 1995](https://www.rba.gov.au/publications/rdp/1995/9503/inflation-objective-in-australia.html){:target="_blank"}
[^lowe]: [Jonathan Kearns and Philip Lowe, Australia's Prosperous 2000s: Housing and the Mining Boom, Reserve Bank of Australia, Research Discussion Paper 2011-07](https://www.rba.gov.au/publications/rdp/2011/2011-07/overview-decade.html){:target="_blank"}
[^treasury]: [Tony McDonald and Steve Morling, The Australian economy and the global downturn, Part 1: Reasons for resilience, Treasury Economic Roundup, 2011](https://treasury.gov.au/publication/economic-roundup-issue-2-2011/economic-roundup-issue-2-2011/the-australian-economy-and-the-global-downturn-part-1-reasons-for-resilience){:target="_blank"}
[^record]: [UNSW Sydney, Australia approaches GDP growth record, 6 June 2017](https://www.unsw.edu.au/news/2017/06/australia-approaches-gdp-growth-record){:target="_blank"}
[^percap]: [Al Jazeera, Australia's economy posts worst performance since 1992 excluding pandemic, 4 September 2024](https://www.aljazeera.com/economy/2024/9/4/australias-economy-posts-worst-performance-since-1992-excluding-pandemic){:target="_blank"}

### Data and method

**Source:** the OECD's quarterly national accounts for the growth of real GDP of Australia, 1960 to 2025, and its monthly unemployment rates, February 1978 to December 2025; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly real GDP, real GDP per person and population; the World Bank's Commodity Price Data (the Pink Sheet) for monthly iron ore and Australian coal prices, with US consumer prices to deflate them.

**How the series is built:** quarterly growth is the change in seasonally adjusted real GDP in chain-linked volumes on the quarter before, as the Australian Bureau of Statistics publishes it. Unemployment is the share of the labour force without a job and looking for one, seasonally adjusted. Iron ore is ore with 62% iron delivered to China, coal the thermal coal shipped from Newcastle. Until the late 2000s most iron ore was sold under yearly contracts.

**What I did to it:** I counted the quarters with falling output from the third quarter of 1991 to the fourth quarter of 2019 and chained the quarterly growth to get the growth over the whole run. The commodity prices are in US dollars of December 2025. The averages of GDP growth, GDP per person and population are plain averages of the yearly rates from 1992 to 2019.

**Limits:** two quarters of falling output is a rule of thumb and not an official date, and the first estimates of a quarter are often revised later. The yearly figures for 2025 are early estimates and may change. The reasons for the long run, and the weight of China in it, come from the sources cited. The data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jonathan Kearns and Philip Lowe, "[Australia's Prosperous 2000s: Housing and the Mining Boom](https://www.rba.gov.au/publications/rdp/2011/2011-07/overview-decade.html){:target="_blank"}" (Reserve Bank of Australia, Research Discussion Paper 2011-07), on the decade of the mining boom and the crisis of 2008. Tony McDonald and Steve Morling, "[The Australian economy and the global downturn, Part 1: Reasons for resilience](https://treasury.gov.au/publication/economic-roundup-issue-2-2011/economic-roundup-issue-2-2011/the-australian-economy-and-the-global-downturn-part-1-reasons-for-resilience){:target="_blank"}" (Treasury, 2011), which weighs the stimulus against China. Guy Debelle and Glenn Stevens, "[Monetary Policy Goals for Inflation in Australia](https://www.rba.gov.au/publications/rdp/1995/9503/inflation-objective-in-australia.html){:target="_blank"}" (Reserve Bank of Australia, 1995), on how the inflation target came about.

{% include ft-charts-script.html %}

---
title: "Britain's Interwar Unemployment: Twice the Pre-War Level"
seo_title: "Interwar Unemployment in Britain: Why It Stayed So High"
date: 2036-01-15 15:00:00 +0100
last_modified_at: 2036-01-15
permalink: /articles/britain-interwar-unemployment
excerpt: "From 1921 to 1938 about one in ten British workers was out of work, twice the share of the years before 1914. Exports never came back, and the recovery of the 1930s went to the south while the old industrial towns waited."
description: "Interwar unemployment in Britain: why about a tenth of the workforce was out of work from 1921 to 1938, how lost exports and the gold standard kept it high, and who gained."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Britain won the First World War and then spent the next twenty years with far more people out of work than before it. In the towns that had built its ships and mined its coal, a man could go years without a job."
cover:
  image: /assets/images/articles/britain-interwar-unemployment/cover.jpg
  alt: "A group of men in flat caps, waistcoats and jackets, each with a badge on his chest, walks down a country road past a stone church, one of them leading a dog on a lead, in a black and white photograph."
  credit: "Jarrow marchers on their way to London, October 1936, photographer unknown, National Media Museum, no known copyright restrictions (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Jarrow_Marchers_en_route_to_London_(3084877308).jpg"
  position: "50% 55%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 5 October 1936, 200 unemployed men set out from Jarrow, a shipbuilding town on the River Tyne, to walk to London. They carried a petition signed by 12,000 people that asked for a new steelworks. Palmer's shipyard, for decades the town's main employer, had closed, and the town had little else.[^jarrow] Almost a month later the marchers reached London, and their MP, Ellen Wilkinson, handed the petition to Parliament on 4 November. Nothing much came of it.

The marchers were the best-known face of a problem that lasted almost twenty years. Why did so many British workers stay out of work after 1920, when the war was over and the country was still one of the richest in the world? Unemployment averaged about 10% from 1921 to 1938, twice the level of the years before 1914, because the industries that had sold Britain's goods abroad lost their markets and never got them back. I follow it in the Bank of England's millennium dataset of British economic history and the unemployment series of the Global Macro Database, from 1900 to 1938, with the same series run on to 2025.

## Unemployment Doubled in 1921 and Stayed There

Before the First World War about one worker in twenty was out of work in an average year. The share went up in bad years and down in good ones, but it never stayed high for long. The war then took almost everyone into the army or the factories, and in 1919 and 1920 a short boom kept people in work. In 1921 it broke. Prices fell by about a fifth in two years, and unemployment went up from 2% to 11%:

{% capture code_unemployment %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

unemployment = economics.get_unemployment_rate(countries=["United Kingdom"], gmdb_source=True)

# the monthly rate, for December 2025
monthly = economics.get_unemployment_rate(countries=["United Kingdom"], period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="iwu-unemployment" src="/assets/data/article-charts.json" label="Unemployment rate of the United Kingdom, yearly from 1900 to 1950 and from 1900 to 2025" code=code_unemployment mcp="What was the yearly unemployment rate of the United Kingdom from 1900 to 2025 in the Global Macro Database, and what was its average from 1900 to 1913 and from 1921 to 1938?" %}

**In no year from 1921 to 1938 did unemployment fall back to the average of the years before the war.**

The best year was 1927, at about 7%. Even then there were more people out of work than in all but a few of the years before 1914, and in the slump of the early 1930s the rate went above 15%. The number that ministers and newspapers watched was higher still, because it counted only the workers in the unemployment insurance scheme, most of them in industry, which is where the jobs were lost.

Only the Second World War brought it down. From 1940 the army and the munitions factories took every worker they could find, and after 1945 unemployment stayed below 4% for a quarter of a century. In December 2025 the rate was 5.2%, about the average of the years before 1914.

## The Export Industries Never Got Their Markets Back

Britain before 1914 lived on its exports. Coal from South Wales and the North East, cotton cloth from Lancashire, and ships from the Clyde and the Tyne were sold all over the world, and whole towns did nothing else. During the war those customers had to find other suppliers. India and Japan built their own cotton mills, ships started to burn oil instead of coal, and the world had more shipyards than it needed. When the war ended, the orders did not come back:

{% capture code_exports %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1938-12-31")

exports = economics.get_millennium_of_macroeconomic_data(series="Export volumes")

# export volumes with 1913, the last full year before the war, at 100
exports = exports / exports.loc["1913"] * 100
```
{% endcapture %}
{% include ft-chart.html id="iwu-exports" src="/assets/data/article-charts.json" label="British export volumes, yearly from 1900 to 1938, 1913 = 100" code=code_exports mcp="What were the export volumes of the United Kingdom in each year from 1900 to 1938 in the Bank of England millennium dataset, with 1913 set to 100?" %}

**Even in the good year of 1929, Britain sold about 15% less abroad than in 1913, and in the 1930s more than a third less.**

The gold standard made it harder. In April 1925 Winston Churchill, then Chancellor of the Exchequer, put the pound back on gold at its pre-war value of $4.86 ([the story of that decision](/articles/churchill-gold-standard-1925)). John Maynard Keynes argued that this made British goods about a tenth too expensive abroad, and that the only way back was to cut wages, starting with the miners'.[^keynes] The coal owners did try to cut pay, which led to the General Strike of May 1926 and a miners' lockout that lasted until the winter. Exports did grow in the late 1920s, but the world slump after 1929 took them back down to about the level of the slump of 1921.

Because these industries sat in a few regions, so did the unemployment. South Wales, Scotland and the North had far more people out of work than the Midlands and the South East, which had the new car, electrical and building trades. The national average hides how bad it was in a town like Jarrow.

## Those in Work Earned More

For the people who kept their jobs, the interwar years were rather good. Prices fell faster than pay in the slump of 1921, and again after 1929, so a week's wage bought more. A real wage is what that week's pay buys once prices are taken into account:

{% capture code_wages %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1913-01-01", end_date="1938-12-31")

pay = economics.get_millennium_of_macroeconomic_data(series=["Real consumption wages", "Earnings per head", "Consumer price index"])

# each series with 1913 at 100
pay = pay / pay.loc["1913"] * 100
```
{% endcapture %}
{% include ft-chart.html id="iwu-wages" src="/assets/data/article-charts.json" label="Real wages, earnings in money and consumer prices in the United Kingdom, yearly from 1913 to 1938, 1913 = 100" code=code_wages mcp="What were real consumption wages, earnings per head and the consumer price index of the United Kingdom in each year from 1913 to 1938 in the Bank of England millennium dataset, with 1913 set to 100?" %}

**By 1938 a week's pay bought about 18% more than in 1913, and most of that gain came after 1929, in the years of the slump and the slow recovery.**

From 1929 to 1933 pay in money fell by about 6% and prices by about 11%. That is good news for a family with a wage coming in, and it is part of why the 1930s were also the years of a housing boom in the south ([how that boom worked](/articles/britain-1930s-housing-boom)). For employers it meant that labour got more expensive in real terms while their own selling prices fell, which is one reason they hired so few people.

Economists have long argued about how much of the unemployment that explains. Daniel Benjamin and Levis Kochin argued in 1979 that unemployment benefits had become generous enough, next to wages, to keep part of the unemployed out of work by choice.[^benjamin] Others pointed out that the long-term unemployed were concentrated in the towns where there were no jobs to take, whatever the benefit was. The data here shows that pay held up while jobs did not, not which of the two came first.

## The Recovery of the 1930s Did Not Reach the Old Towns

The turn came in September 1931, when Britain left the gold standard after a run on the pound. The new National Government cut unemployment benefit by a tenth from October and brought in a means test for the long-term unemployed, under which an official checked a family's savings and income before paying out.[^benefit] Without gold to defend, the Bank of England could cut Bank Rate to 2% in June 1932, and it kept it there for the rest of the decade. Cheap money helped the building trade and the new industries in the south, and output grew quickly:

{% capture code_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1924-01-01", end_date="1938-12-31")

gdp = economics.get_millennium_of_macroeconomic_data(series="Real UK GDP at market prices, geographically")
unemployment = economics.get_unemployment_rate(countries=["United Kingdom"], gmdb_source=True)

# real GDP with 1929, the last year before the slump, at 100
gdp = gdp / gdp.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="iwu-gdp" src="/assets/data/article-charts.json" label="Real GDP of the United Kingdom with 1929 = 100 and the unemployment rate, yearly from 1924 to 1938" code=code_gdp mcp="What was the real GDP of the United Kingdom in each year from 1924 to 1938 in the Bank of England millennium dataset, with 1929 set to 100, and what was the unemployment rate in the same years?" %}

**From 1932 to 1937 output grew by almost a quarter, and still about one worker in thirteen had no job.**

Most of that growth went to places that were already doing well. The new factories were built near London and in the Midlands, close to the customers, and the men of Jarrow or the Rhondda could not easily move there. Many of them had been out of work for years, had lost the skills of a trade that no longer wanted them, and could not afford to rent a house in the south. When the Jarrow men walked to London in 1936, output was already well above its level of 1929. In 1938, with a small slump, unemployment went back above 9%. It took rearmament and then the war to find work for everyone.

## Then and Now: The 1980s Were Almost as Long

Britain went through a second long period of high unemployment fifty years later. The recession of 1980 and 1981 came with a strong pound and high interest rates, and it hit the same kind of industry: coal, steel, shipbuilding and engineering, in many of the same regions. Counted in years from 1920 and from 1979:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

unemployment = economics.get_unemployment_rate(countries=["United Kingdom"], gmdb_source=True)
unemployment.index = unemployment.index.astype(str)

# 19 years from 1920 and from 1979, year 0 is the first year
side = pd.DataFrame(
    {
        "From 1920": unemployment.loc["1920":"1938", "United Kingdom"].values,
        "From 1979": unemployment.loc["1979":"1997", "United Kingdom"].values,
    },
    index=range(19),
)
```
{% endcapture %}
{% include ft-chart.html id="iwu-then" src="/assets/data/article-charts.json" label="Unemployment rate of the United Kingdom by years from 1920 (1920 to 1938) and from 1979 (1979 to 1997)" code=code_then mcp="What was the yearly unemployment rate of the United Kingdom from 1920 to 1938 and from 1979 to 1997 in the Global Macro Database, and what was the average of each period?" %}

**From 1980 to 1997 unemployment averaged almost 10%, about the same as from 1921 to 1938.**

The shape was different. Between the wars the rate jumped at once and stayed up, while in the 1980s it climbed for five years and then stayed above 10% until 1987, with a second rise in the early 1990s. The cause was much the same, though. Industries that had lost their markets sat in regions with little else, and their workers could not simply move to where the new jobs were. The two periods are also counted in different ways, so I would not read too much into a gap of a few tenths of a point.

For a professional, the lesson of both periods is that a national unemployment rate can stay high long after output has recovered. The series I would watch next to it are the share of the unemployed who have been out of work for more than a year and the gap between the regions, since that is where the unemployment of the interwar years was concentrated.

[^jarrow]: [Historic England, "People and Protest: The Story of the Jarrow March", 4 October 2021](https://heritagecalling.com/2021/10/04/the-story-of-the-jarrow-march/){:target="_blank"}
[^keynes]: [John Maynard Keynes, "The Economic Consequences of Mr. Churchill" (1925), in Essays in Persuasion](https://www.economicsnetwork.ac.uk/archive/keynes_persuasion/The_Economic_Consequences_of_Mr._Churchill.htm){:target="_blank"}
[^benjamin]: [Daniel K. Benjamin and Levis A. Kochin, "Searching for an Explanation of Unemployment in Interwar Britain", Journal of Political Economy 87(3), 1979](https://doi.org/10.1086/260773){:target="_blank"}
[^benefit]: [House of Commons, "Benefit Reductions", written answer of 16 November 1933 (Hansard vol. 281, c1088)](https://api.parliament.uk/historic-hansard/commons/1933/nov/16/benefit-reductions){:target="_blank"}

### Data and method

**Source:** the Bank of England's [A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Thomas and Dimsdale, version 3.1) for export volumes, real consumption wages, earnings per head, consumer prices and real GDP, 1900 to 1938; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the yearly unemployment rate of the United Kingdom, 1900 to 2025, which follows the Bank of England's series up to 2016. The December 2025 rate is the Office for National Statistics' seasonally adjusted monthly rate for people aged 16 and over.

**How the series is built:** the interwar unemployment rate is Charles Feinstein's estimate for the whole workforce, built from trade union returns and the records of the unemployment insurance scheme. The rate published at the time covered insured workers only and was higher. Export volumes are exports at constant prices. Real consumption wages are average weekly wages divided by consumer prices. Real GDP is for the borders of the United Kingdom after 1922.

**What I did to it:** I set exports, wages, earnings and prices to 100 in 1913 and real GDP to 100 in 1929. The averages in the text are simple averages of the yearly rates: 1900 to 1913 and 1921 to 1938 for the two periods around the war, and 1980 to 1997 for the comparison with the 1980s. For that comparison I lined up 19 years from 1920 and from 1979.

**Limits:** the interwar rate is a reconstruction, and the rate after 1971 comes from surveys of households, so the two periods are not measured in exactly the same way. The series are national: the regional differences in the text come from the sources, not from the data in the charts. Real wages are an average for people in work and say nothing about the families of the unemployed.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Daniel K. Benjamin and Levis A. Kochin, "[Searching for an Explanation of Unemployment in Interwar Britain](https://ideas.repec.org/a/ucp/jpolec/v87y1979i3p441-78.html){:target="_blank"}" (Journal of Political Economy, 1979), the case that benefits kept unemployment high. Michael Collins, "[Still Searching for an Explanation](https://econpapers.repec.org/RePEc:ucp:jpolec:v:90:y:1982:i:2:p:369-79){:target="_blank"}" (Journal of Political Economy, 1982), one of the replies that disputes it. Ryland Thomas and Nicholas Dimsdale, [A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Bank of England, 2017), on how the long series are built.

{% include ft-charts-script.html %}

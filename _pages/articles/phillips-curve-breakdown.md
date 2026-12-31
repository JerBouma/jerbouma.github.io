---
title: "The Phillips Curve: How a Trade-Off Broke in the 1970s"
seo_title: "Phillips Curve Breakdown: Why It Failed in the 1970s"
date: 2037-10-20 15:00:00 +0200
last_modified_at: 2037-10-20
permalink: /articles/phillips-curve-breakdown
excerpt: "In the 1960s American unemployment halved while inflation rose about five times, as the Phillips curve promised. In the 1970s inflation averaged three times its rate of the 1960s, and unemployment was higher too."
description: "Why the Phillips curve broke down in the 1970s: from Phillips's British wages of 1861 to 1913 to the US menu of the 1960s, Friedman's warning and stagflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1958 an engineer turned economist drew a curve through a century of British wages. Within a few years governments read it as a choice they could make, and the 1970s showed what that choice cost."
cover:
  image: /assets/images/articles/phillips-curve-breakdown/cover.jpg
  alt: "Black-and-white photograph of Bill Phillips in a suit, holding a cigarette, standing beside his machine of clear plastic tanks, pipes and labels that models the economy with flowing water, with a chart on top."
  credit: "Professor A.W.H. (Bill) Phillips with the Phillips machine, about 1958 to 1967, LSE Library, no known copyright restrictions (Flickr Commons via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Phillips_and_MONIAC_LSE.jpg"
  position: "50% 5%"
  creator: "LSE Library"
  license: "https://www.flickr.com/commons/usage/"
---

In 1949 a student at the London School of Economics built a machine of clear plastic tanks and pipes in which coloured water stood for money. It flowed from income into spending, taxes and savings, and with a few valves you could watch what a tax rise did to the rest of the economy. The student was Bill Phillips, a New Zealander who had trained as an engineer and spent three and a half years in a Japanese prisoner-of-war camp. Nine years later he published the paper that made his name, a study of British wages and unemployment.

Why did the trade-off between inflation and unemployment seem to hold in the 1960s and fall apart in the 1970s? The curve Phillips found was real, but it only held for as long as people did not expect inflation. Governments in the United States and Britain read it as a permanent choice, more jobs for a little more inflation. Once people came to count on rising prices they asked for higher pay at every level of unemployment, and both countries ended up with high inflation and high unemployment at the same time. It matters because a central bank that raises rates to cool the labour market relies on the short-run version of the same trade-off. I follow British wages in the Bank of England's millennium dataset from 1861 to 1982, and American prices and unemployment in the Global Macro Database from 1958. How well the curve holds up as a statistical rule I tested in [a separate article on the Phillips curve in the data](/articles/phillips-curve-unemployment-inflation).

## Phillips Found a Curve in Half a Century of British Wages

Phillips started from something every employer knows. When few people are looking for work, employers have to pay more to hire and keep staff, and wages rise quickly. When many people are out of work, wages hardly rise at all. In November 1958 he showed in the journal Economica that British data from 1861 to 1913 followed that pattern closely, and that the years after the Second World War fitted the same curve.[^phillips] Grouped by how many people were out of work, the years before the First World War line up neatly:

{% capture code_bands %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01")

uk = economics.get_millennium_of_macroeconomic_data(
    series=["Unemployment rate", "Earnings per head"], rounding=8
).astype(float)
uk.index = uk.index.year
uk["Wage growth"] = uk["Earnings per head"].pct_change()

# the years 1861 to 1913 grouped by their unemployment rate, with the average wage growth of each group
years = uk.loc[1861:1913]
bands = pd.cut(years["Unemployment rate"], [0.02, 0.03, 0.04, 0.05, 0.07, 0.11])
average_wage_growth = years.groupby(bands, observed=False)["Wage growth"].mean()
```
{% endcapture %}
{% include ft-chart.html id="pcb-bands" src="/assets/data/article-charts.json" label="Average yearly growth of British earnings per head by unemployment band, 1861 to 1913" code=code_bands mcp="According to the Bank of England's millennium of macroeconomic data, what were the UK unemployment rate and the yearly growth of earnings per head in each year from 1861 to 1913?" %}

**Before 1914, pay rose by almost 3% a year in the years when unemployment was below 3%, and fell a little when it was above 7%.**

Phillips drew one curve through those years and worked out where it crossed the line of stable prices. Since output per worker rose about 2% a year, wages could rise that fast without pushing up prices, and by his curve that happened with unemployment at "a little under 2½ per cent". He called the result "of course tentative", a warning that most of the people who used his curve later left out.

## Washington Read It as a Menu

Paul Samuelson and Robert Solow, two of the best-known economists in the United States, drew the same curve with American prices in 1960. They called it a "menu of choice between different degrees of unemployment and price stability", and added that all of their discussion was "phrased in short-run terms" and that policy itself could make the curve shift.[^ss] Under Presidents Kennedy and Johnson, the government aimed for unemployment of 4%, cut taxes in 1964 and then spent heavily on the war in Vietnam and on new social programmes. For most of the decade, the economy moved along the menu year by year:

{% capture code_menu %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1958-01-01", end_date="1969-12-31")

inflation = economics.get_inflation_rate(countries="United States", period="yearly")["United States"]
unemployment = economics.get_unemployment_rate(countries="United States", gmdb_source=True)["United States"]

menu = pd.DataFrame({"Unemployment": unemployment, "Inflation": inflation}).loc["1958":"1969"]
```
{% endcapture %}
{% include ft-chart.html id="pcb-menu" src="/assets/data/article-charts.json" label="US consumer price inflation against the unemployment rate per year, 1958 to 1969" code=code_menu mcp="According to the Global Macro Database, what were the yearly consumer price inflation rate and the unemployment rate of the United States in each year from 1958 to 1969?" %}

**By 1969 unemployment was about half of what it had been in 1961, and inflation was about five times as high.**

To the people in charge this looked like the menu working as advertised. They had chosen fewer people out of work, and the price was inflation of about 5%, which seemed a fair trade. What the chart can't show is what people were learning along the way: that prices went up every year by then, and faster each year.

## Friedman Said the Trade-Off Would Not Last

Milton Friedman explained what would happen next before it did. In his presidential address to the American Economic Association, in Washington on 29 December 1967, he argued that workers and employers would come to expect inflation and build it into wages. "There is always a temporary trade-off between inflation and unemployment; there is no permanent trade-off", he said, and more bluntly: "A rising rate of inflation may reduce unemployment, a high rate will not."[^friedman] Edmund Phelps had made a similar argument in Economica a few months earlier. Low unemployment could only be bought with inflation that kept rising, faster than people expected.

The 1970s tested the idea. President Nixon froze wages and prices in August 1971, which held inflation down for a while. Then in October 1973 the Arab oil embargo began, which quadrupled the price of oil, and every slowdown that followed left inflation higher than the one before:

{% capture code_us %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1958-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries="United States", period="yearly")["United States"]
unemployment = economics.get_unemployment_rate(countries="United States", gmdb_source=True)["United States"]

data = pd.DataFrame({"Unemployment": unemployment, "Inflation": inflation})
the_1970s = data.loc["1970":"1979"].mean()
the_1960s = data.loc["1960":"1969"].mean()
```
{% endcapture %}
{% include ft-chart.html id="pcb-us" src="/assets/data/article-charts.json" label="US consumer price inflation and the unemployment rate per year, 1958 to 1982 and 1960 to 2025" code=code_us mcp="According to the Global Macro Database, what were the yearly consumer price inflation rate and the unemployment rate of the United States in each year from 1958 to 2025, and what were their averages in the 1960s and the 1970s?" %}

**In the 1970s American inflation averaged about three times its rate of the 1960s, and with higher unemployment as well.**

The points of the 1960s had formed a neat curve. Those of the 1970s go round in loops, up and to the right, and the Federal Reserve's own history of the period puts it plainly: "The trade-off that policymakers hoped to exploit did not exist."[^fed] It took [the Volcker shock](/articles/volcker-shock-1979), when the Fed raised interest rates far above inflation from October 1979, and the worst recession since the 1930s to bring inflation down. Unemployment was close to 10% in 1982, and the next year inflation was back near 3%. I wrote about [the policy of those years](/articles/great-inflation-1970s) separately.

After that, the two settled down. In 2025 American consumer prices rose 2.7% on average and unemployment averaged 4.3%, close to where the menu of the 1960s would have put it.

## Britain Paid More at Every Level of Unemployment

Britain went through the same decade in a harder form. The government of Edward Heath pushed for growth in 1972 and 1973, the miners' dispute of the winter of 1973 and 1974 put industry on a three-day week, and the Labour governments that followed tried to agree pay limits with the unions. In 1975 average pay rose by almost 30%, and that year Phillips died in New Zealand. Set against his own years, the 1970s look like a different country:

{% capture code_britain %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01")

uk = economics.get_millennium_of_macroeconomic_data(
    series=["Unemployment rate", "Earnings per head"], rounding=8
).astype(float)
uk.index = uk.index.year
uk["Wage growth"] = uk["Earnings per head"].pct_change()


def by_band(start, end):
    """The average wage growth of the years in each unemployment band."""
    years = uk.loc[start:end]
    bands = pd.cut(years["Unemployment rate"], [0.02, 0.03, 0.04, 0.05, 0.07, 0.11])
    return years.groupby(bands, observed=False)["Wage growth"].mean()


comparison = pd.DataFrame({"1861 to 1913": by_band(1861, 1913), "1970 to 1982": by_band(1970, 1982)})
```
{% endcapture %}
{% include ft-chart.html id="pcb-britain" src="/assets/data/article-charts.json" label="Average yearly growth of British earnings per head by unemployment band, 1861 to 1913 and 1970 to 1982" code=code_britain mcp="According to the Bank of England's millennium of macroeconomic data, what were the UK unemployment rate and the yearly growth of earnings per head in each year from 1861 to 1913 and from 1970 to 1982?" %}

**From 1970 to 1982 British pay rose by 12% to 18% a year at every level of unemployment, against less than 3% before 1914.**

That is Friedman's argument in British numbers. Unemployment still mattered, as pay rose a little more slowly in the years when more people were out of work, but the whole curve had moved up by the inflation that people expected. In September 1976, during the run on the pound that ended with a loan from the International Monetary Fund, Prime Minister James Callaghan told the Labour Party conference in Blackpool that the old way out of a recession, spending more and cutting taxes, "no longer exists", because it had only bought a bigger dose of inflation and then more unemployment.[^hansard] Inflation came down in the 1980s under Margaret Thatcher, at the cost of unemployment of almost 12% in 1984.

## Then and Now: Britain's Inflation of 2022 Fell Without Mass Unemployment

The next large test in Britain came almost fifty years later. After the pandemic and Russia's invasion of Ukraine in February 2022, energy and food prices rose sharply while unemployment was below 4%, the lowest since the 1970s. The Bank of England had started to raise its rate in December 2021, and kept going until the summer of 2023. Inflation peaked at 11% in October 2022. This time it came down without the unemployment of the 1980s:

{% capture code_2022 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

# the twelve-month change in consumer prices and the unemployment rate, monthly
inflation = economics.get_inflation_rate(countries="United Kingdom", period="monthly")["United Kingdom"]
unemployment = economics.get_unemployment_rate(countries="United Kingdom", period="monthly")["United Kingdom"]
recent = pd.DataFrame({"Inflation": inflation, "Unemployment": unemployment}).loc["2019-01":"2025-12"]

# the same in the 1970s and 1980s, yearly
history = Economics(start_date="1700-01-01")
then = history.get_millennium_of_macroeconomic_data(
    series=["Consumer price inflation", "Unemployment rate"], rounding=8
).loc["1970":"1990"]
```
{% endcapture %}
{% include ft-chart.html id="pcb-2022" src="/assets/data/article-charts.json" label="UK consumer price inflation and the unemployment rate, monthly from January 2019 to December 2025, and yearly from 1970 to 1990" code=code_2022 mcp="What were the twelve-month consumer price inflation rate and the unemployment rate of the United Kingdom in each month from January 2019 to December 2025?" %}

**British inflation fell from 11% to below 2% in two years, while unemployment stayed below 4.5%.**

Much of that fall came from energy prices coming down again, which has little to do with the labour market. My reading is that expectations did the rest: since 1997 the Bank of England has set interest rates on its own to meet an inflation target, and people did not come to count on 10% a year the way they had in the 1970s. The data shows the timing, not the cause. It was not a clean ending either. In December 2025 consumer prices were 3.4% higher than a year before, and unemployment had risen to 5.2%, both higher than a year earlier.

For the Phillips curve, the series I would watch are pay growth and the inflation people expect, set against unemployment. If pay keeps rising faster at the same level of unemployment, the curve is moving up again, as it did in the 1970s.

[^phillips]: [A. W. Phillips, "The Relation Between Unemployment and the Rate of Change of Money Wage Rates in the United Kingdom, 1861–1957" (Economica, 25(100), November 1958)](https://ideas.repec.org/a/bla/econom/v25y1958i100p283-299.html){:target="_blank"}
[^ss]: [Johannes A. Schwarzer, "Samuelson and Solow on the Phillips Curve and the 'Menu of Choice': A Retrospective" (Œconomia, 3(3), 2013), quoting Samuelson and Solow, American Economic Review, May 1960](https://journals.openedition.org/oeconomia/138?lang=en){:target="_blank"}
[^friedman]: [Milton Friedman, "The Role of Monetary Policy" (American Economic Review, 58(1), March 1968), presidential address of 29 December 1967](https://www.aeaweb.org/aer/top20/58.1.1-17.pdf){:target="_blank"}
[^fed]: [Michael Bryan, "The Great Inflation" (Federal Reserve History, 2013)](https://www.federalreservehistory.org/essays/great-inflation){:target="_blank"}
[^hansard]: [House of Commons, "The Causes of Decline", 12 June 1979, quoting Callaghan's speech at Blackpool of 28 September 1976 (Hansard, vol. 968, cols. 239-240)](https://api.parliament.uk/historic-hansard/commons/1979/jun/12/the-causes-of-decline){:target="_blank"}

### Data and method

**Source:** British unemployment, earnings per head and consumer price inflation, 1860 to 1990, come from the Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (version 3.1). American consumer price inflation and unemployment per year, 1958 to 2025, come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen). The monthly British figures, January 2019 to December 2025, are the twelve-month change in consumer prices from the Bank for International Settlements and the unemployment rate from the Office for National Statistics.

**How the series is built:** wage growth is the yearly change in average earnings per head. Phillips used an index of wage rates, which is not the same series but moves much the same way. Yearly inflation is the change in the average price level of a year on the year before; the monthly rate compares each month with the same month a year earlier.

**What I did to it:** for the two wage charts, every year goes into one of five bands by its unemployment rate (2% to 3%, 3% to 4%, 4% to 5%, 5% to 7% and 7% to 11%), and each bar is the average wage growth of the years in that band. From 1970 to 1982 no year had unemployment below 3%, so that chart starts at the 3% to 4% band. The American points are joined in the order of the years, so that the path through time shows.

**Limits:** some bands hold only two or three years, so a single year can move a bar. The charts show how wages, prices and unemployment moved together, not why; the role of expectations is the reading of Friedman, Phelps and most economists since, and mine. The fall in British inflation after 2022 also reflects the fall in energy prices, which these series can't separate from the labour market.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Bank of England dataset, the Global Macro Database, the BIS and the Office for National Statistics directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jonathon Hazell, Juan Herreño, Emi Nakamura and Jón Steinsson, "[The Slope of the Phillips Curve: Evidence from U.S. States](https://ideas.repec.org/p/nbr/nberwo/28005.html){:target="_blank"}" (NBER working paper 28005, 2020), which finds that the curve was flatter than it looked even in the early 1980s and that changing expectations did most of the work. Michael McLeay and Silvana Tenreyro, "[Optimal Inflation and the Identification of the Phillips Curve](https://ideas.repec.org/h/nbr/nberch/14245.html){:target="_blank"}" (NBER Macroeconomics Annual 2019), on why a central bank that does its job well hides the curve in the data.

{% include ft-charts-script.html %}

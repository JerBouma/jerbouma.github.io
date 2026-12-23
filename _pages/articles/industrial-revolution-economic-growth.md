---
title: "The Industrial Revolution in Numbers: 0.6% Growth a Year"
seo_title: "Industrial Revolution Economic Growth Statistics, 1700 to 1900"
date: 2028-10-03 15:00:00 +0200
last_modified_at: 2027-11-23
permalink: /articles/industrial-revolution-economic-growth
excerpt: "Steam engines, cotton mills and railways changed Britain between the 1760s and the 1860s. The growth they brought was slow, and it lasted."
description: "Industrial Revolution economic growth statistics for the United Kingdom, 1700 to 1900: real GDP grew 1.7% a year between the 1760s and 1860s, 0.6% per head."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the century of the steam engine and the cotton mill, Britain's furnaces lit up the night and its towns filled with people. What it did for the income of the average person took far longer to show."
cover:
  image: /assets/images/articles/industrial-revolution-economic-growth/cover.jpg
  alt: "Blast furnaces light up the night sky above the ironworks of Coalbrookdale in orange and red, with dark cottages on the left and a horse-drawn cart on the road below."
  credit: "Philip James de Loutherbourg, Coalbrookdale by Night, 1801, Science Museum, London, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Philipp_Jakob_Loutherbourg_d._J._002.jpg"
  position: "50% 50%"
  creator: "Philip James de Loutherbourg"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1801 the painter Philip James de Loutherbourg showed Coalbrookdale at night: blast furnaces lighting up the sky in orange and red above a valley of dark cottages. For the people who saw such places, Britain was turning into something new. Cotton was spun by machines in large mills, steam engines pumped and turned wheels, canals and later railways carried coal and goods across the country, and the towns of the north filled with people who had left the land.

Historians have called this century, roughly from the 1760s to the 1860s, the Industrial Revolution, and it is often told as a sudden break. The figures that economic historians have since put together for the whole economy tell a slower story. That raises two questions: how fast did Britain really grow in those years, and why does that century still count as the turning point in the history of the economy?

## A Revolution That Moved Slowly

The new industries were impressive, but they were a small corner of an economy in which most people still worked on farms, in building, in shops and in service. To see how fast the whole economy grew, take real GDP, which is the output of all those trades added up, with price changes taken out:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real UK GDP at market prices, geographically-consistent", "Population (GB+NI)"]
)
data.index = data.index.astype(str)
data.columns = ["Real GDP", "Population"]
data["Real GDP per head"] = data["Real GDP"] / data["Population"]
data = data.drop(columns="Population").loc["1700":"1900"]

# as an index with the average of 1760 to 1769 at 100
index = data["Real GDP"] / data["Real GDP"].loc["1760":"1769"].mean() * 100


# the growth a year between two ten-year averages
def growth(series, start, end):
    first = series.loc[str(start) : str(start + 9)].mean()
    last = series.loc[str(end) : str(end + 9)].mean()
    return (last / first) ** (1 / (end - start)) - 1


periods = [(1700, 1760), (1760, 1800), (1800, 1830), (1830, 1860), (1860, 1890)]
per_period = {f"{start}s to {end}s": growth(data, start, end) for start, end in periods}
century = growth(data, 1760, 1860)
```
{% endcapture %}
{% include ft-chart.html id="ir-output" src="/assets/data/article-charts.json" label="Real GDP of the United Kingdom from 1700 to 1900 and its growth a year per period" code=code_output mcp="Using the Bank of England's millennium of macroeconomic data, how did the real GDP of the United Kingdom at market prices change from 1700 to 1900, and what was its yearly growth between the average of 1760 to 1769 and the average of 1860 to 1869?" %}

**The economy grew a little faster in every period up to the 1860s, but nowhere does the line jump.**

Before 1760 output grew about half a percent a year, and it passed 2% a year only after the 1830s, when James Watt's steam engine was already sixty years old. For a long time the textbooks told it differently. In the 1950s Walt Rostow described a 'take-off' in the last decades of the eighteenth century, when Britain was supposed to have gone from slow growth to fast growth in about twenty years.[^rostow] The first estimates of national output for the period seemed to show that as well.

In the 1980s Nick Crafts and Knick Harley went back to those estimates and found much slower growth before 1830.[^craftsharley] In their account the cotton mills and ironworks did grow very fast, but they started so small that it took decades before they moved the total. The Bank of England's series follows that later view.

## More People, and for Once They Were Better Off

The century stands out for what happened to the number of people. From the 1760s to the 1860s the population of Britain roughly tripled. To see whether people were also better off, put the population next to real GDP per head, which is output per person. The same comparison for England in the two centuries before, and for the United Kingdom up to 2025, shows how unusual that was:

{% capture code_per_head %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Real UK GDP at market prices, geographically-consistent",
        "Population (GB+NI)",
        "Real GDP of England at market prices",
        "Population (England)",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Real GDP", "Population", "Real GDP of England", "Population of England"]
data["Real GDP per head"] = data["Real GDP"] / data["Population"]
data["Real GDP per head of England"] = data["Real GDP of England"] / data["Population of England"]

# the United Kingdom from 1700 to 1900, with the average of 1760 to 1769 at 100
kingdom = data[["Population", "Real GDP per head"]]
kingdom = (kingdom / kingdom.loc["1760":"1769"].mean() * 100).loc["1700":"1900"]
by_1860s = kingdom.loc["1860":"1869"].mean() / 100

# England from 1500 to 1700, with the average of 1500 to 1509 at 100
england = data[["Population of England", "Real GDP per head of England"]]
england = (england / england.loc["1500":"1509"].mean() * 100).loc["1500":"1700"]
by_1650s = england.loc["1650":"1659"].mean() / 100

# after 2016, where the dataset ends: the yearly change in the Global Macro Database's series, up to 2025
recent = Economics(start_date="2000-01-01", end_date="2025-12-31")
per_head = recent.get_real_gross_domestic_product_per_capita(countries="United Kingdom")["United Kingdom"]
population = recent.get_population_statistics(countries="United Kingdom")["United Kingdom"]
per_head.index = per_head.index.astype(str)
population.index = population.index.astype(str)

longer = data[["Population", "Real GDP per head"]].loc["1700":"2016"]
later = longer.loc["2016"] * pd.DataFrame(
    {"Population": population.loc["2017":"2025"] / population.loc["2016"],
     "Real GDP per head": per_head.loc["2017":"2025"] / per_head.loc["2016"]}
)
longer = pd.concat([longer, later])
longer = longer / longer.loc["1760":"1769"].mean() * 100
by_2025 = longer.loc["2025"] / 100
```
{% endcapture %}
{% include ft-chart.html id="ir-per-head" src="/assets/data/article-charts.json" label="Population and real GDP per head of the United Kingdom from 1700 to 1900 and to 2025, and of England from 1500 to 1700" code=code_per_head mcp="Using the Bank of England's millennium of macroeconomic data, how did the population of Great Britain and Northern Ireland and its real GDP per head change from 1700 to 2016, compared with their average of 1760 to 1769, and how did the real GDP per capita and the population of the United Kingdom change from 2016 to 2025 according to the Global Macro Database?" %}

**This time a fast-growing population did not make the average person poorer.**

Output per head grew about 0.6% a year, which added up to about three quarters more after a century. Most of that came late. Someone who lived from 1760 to 1830 saw the towns, the canals and the mills appear, while income per head rose by only about a quarter in those seventy years.

The second tab shows why that still mattered. In the sixteenth and early seventeenth century the population of England grew fast as well, and output per head ended slightly lower than it started. The economy could feed more people but could not make them richer, which is the world Thomas Malthus described in 1798: more mouths meant dearer food and cheaper labour.[^malthus] The same rule had worked the other way after 1348, when [the Black Death made labour scarce and pushed English wages up](/articles/black-death-economic-effects).

The third tab follows both lines up to 2025, with the years after 2016 carried forward from another dataset. Income per head kept rising through the nineteenth and twentieth centuries, with setbacks such as the financial crisis of 2008 and the pandemic of 2020, when much of the economy was closed. In 2025 real GDP per head was about 16 times its level of the 1760s, in a country of about 70 million people.

## Longer Days Before Better Machines

Output can grow because more hours are worked or because each hour produces more, and only the second makes people richer for the same effort. Total factor productivity is the part of growth that more work and more machines do not explain. Here is how hours, capital and productivity moved:

{% capture code_productivity %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Real UK GDP at market prices, geographically-consistent",
        "Employment",
        "Average weekly hours worked",
        "Capital Services",
        "TFP growth",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Real GDP", "Employment", "Weekly hours", "Capital services", "TFP growth"]
data = data.loc["1760":"1900"]

data["Hours worked"] = data["Employment"] * data["Weekly hours"]
data["Output per hour"] = data["Real GDP"] / data["Hours worked"]

# total factor productivity as a level: 1760 at 1, then the growth of each year
data["Total factor productivity"] = (1 + data["TFP growth"].fillna(0)).cumprod()

# as an index with the average of 1760 to 1769 at 100
index = data[["Hours worked", "Output per hour"]]
index = index / index.loc["1760":"1769"].mean() * 100


# the growth a year between two ten-year averages
def growth(series, start, end):
    first = series.loc[str(start) : str(start + 9)].mean()
    last = series.loc[str(end) : str(end + 9)].mean()
    return (last / first) ** (1 / (end - start)) - 1


periods = [(1760, 1800), (1800, 1830), (1830, 1860), (1860, 1890)]
sources = data[["Hours worked", "Capital services", "Total factor productivity", "Output per hour"]]
per_period = {f"{start}s to {end}s": growth(sources, start, end) for start, end in periods}
```
{% endcapture %}
{% include ft-chart.html id="ir-productivity" src="/assets/data/article-charts.json" label="Hours worked and output per hour in the United Kingdom from 1760 to 1900, and the growth of hours, capital and total factor productivity per period" code=code_productivity mcp="Using the Bank of England's millennium of macroeconomic data, how did employment, average weekly hours worked, capital services and TFP growth of the United Kingdom change from 1760 to 1900, next to its real GDP at market prices?" %}

**Until about 1800 the extra output came from more people working longer hours.**

Between the 1760s and the 1800s employment grew by about a third and the average working week by more than a dozen hours. Output per hour did not rise at all.

After 1800 that slowly changed. Output per hour began to grow, a little faster in each period, while the working week grew shorter again. Capital grew fastest from the 1830s to the 1860s, the decades in which Britain built its railways. That order fits Crafts's work on steam power, which estimated that steam added little to growth before 1830 and had its largest effect about a hundred years after Watt's invention, once high-pressure engines drove railways, ships and factories in every industry.[^crafts] A new technology first has to be built, paid for and learned, and until then it shows up in a few places and not in the national total.

## Cotton and Iron Found Their Buyers Abroad

The fast-growing part of the economy is easier to see in trade. Much of the cotton cloth and iron the new industries made was sold abroad, so the volume of exports follows those industries more closely than GDP does. Set the two side by side and the difference is clear:

{% capture code_exports %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Export volumes", "Real UK GDP at market prices, geographically-consistent"]
)
data.index = data.index.astype(str)
data.columns = ["Export volumes", "Real GDP"]
data = data.loc["1700":"1900"]

# as an index with the average of 1760 to 1769 at 100
index = data / data.loc["1760":"1769"].mean() * 100
by_1860s = index.loc["1860":"1869"].mean() / 100
growth_a_year = by_1860s ** (1 / 100) - 1

# between the 1830s and the 1860s
later = (data.loc["1860":"1869"].mean() / data.loc["1830":"1839"].mean()) ** (1 / 30) - 1
```
{% endcapture %}
{% include ft-chart.html id="ir-exports" src="/assets/data/article-charts.json" label="Export volumes and real GDP of the United Kingdom, 1700 to 1900" code=code_exports mcp="Using the Bank of England's millennium of macroeconomic data, how did the export volumes of the United Kingdom change from 1700 to 1900 compared with its real GDP at market prices, both as an index with the average of 1760 to 1769 at 100?" %}

**Exports grew almost twice as fast as the economy as a whole.**

Over the century the volume of goods sold abroad grew more than twentyfold. The gap with the economy as a whole was widest from the 1830s to the 1860s. By then the modern industries had become large enough to move the total, and that is also when income per head picked up.

That link with the new industries is my reading of the two lines, and the dataset has no output per industry to test it with. What it does show is that the name Industrial Revolution fits the export trade of the period far better than it fits the economy as a whole.

## Then and Now: The Computer Age Was Slow to Show Up Too

Two centuries later another technology was visible long before it could be found in the growth rate. The microprocessor dates from 1971, and by the late 1980s computers were in offices everywhere. In a book review in 1987 the economist Robert Solow wrote: "You can see the computer age everywhere but in the productivity statistics."[^solow] Output per hour and total factor productivity in the United Kingdom, in the decades of the computer and in those before:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["Labour productivity", "TFP growth"])
data.index = data.index.astype(str)
data = data[["Labour productivity", "TFP growth"]].loc["1950":"2007"]

# total factor productivity as a level, from the growth of each year after 1950
data["Total factor productivity"] = (1 + data["TFP growth"].where(data.index > "1950", 0)).cumprod()
data = data.drop(columns="TFP growth").rename(columns={"Labour productivity": "Output per hour"})

# as an index with 1973 at 100
index = data / data.loc["1973"] * 100

# the growth a year in each period
spans = [("1950", "1973"), ("1973", "1995"), ("1995", "2007")]
per_period = {
    f"{start} to {end}": (data.loc[end] / data.loc[start]) ** (1 / (int(end) - int(start))) - 1
    for start, end in spans
}
```
{% endcapture %}
{% include ft-chart.html id="ir-then-now" src="/assets/data/article-charts.json" label="Output per hour and total factor productivity in the United Kingdom from 1950 to 2007" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, how did labour productivity and TFP growth of the United Kingdom develop from 1950 to 2007, and what was the yearly growth of labour productivity from 1950 to 1973, from 1973 to 1995 and from 1995 to 2007?" %}

**Output per hour grew more slowly in the decades of the computer than in the years after the war.**

From 1950 to 1973, the year of the first oil crisis, output per hour grew about 3% a year. In the decades after, when computers went from the first microprocessor to every desk and then onto the internet, growth was below 2% a year, and the years after 1995 were no faster than the years before.

Productivity might have grown even less without computers, and the years up to 1973 benefited from rebuilding after the war, so the comparison is a rough one and does not prove that the same thing was at work. Still, the pattern looks like that of 1760 to 1830: a technology that everyone can see, next to an ordinary growth rate for decades, because the parts of the economy that use it well start small.

For anyone who has to put a number on what a new technology does to growth, in a forecast or a valuation, the series to follow are output per hour and total factor productivity, measured over decades. In the Industrial Revolution the hours worked and the capital invested grew first, and productivity came later.

[^rostow]: [W. W. Rostow, "The Take-Off Into Self-Sustained Growth", The Economic Journal, 1956](https://doi.org/10.2307/2227401){:target="_blank"}
[^craftsharley]: [Nick Crafts and Knick Harley, "Output growth and the British industrial revolution", Economic History Review, 1992](https://ideas.repec.org/a/bla/ehsrev/v45y1992i4p703-730.html){:target="_blank"}
[^malthus]: [Thomas Malthus, An Essay on the Principle of Population, 1798 (Econlib)](https://www.econlib.org/library/Malthus/malPop.html){:target="_blank"}
[^crafts]: [Nick Crafts, "Steam as a general purpose technology: a growth accounting perspective", The Economic Journal, 2004](https://ideas.repec.org/a/ecj/econjl/v114y2004i495p338-351.html){:target="_blank"}
[^solow]: [Robert Solow, "We'd Better Watch Out", The New York Times Book Review, 12 July 1987](http://www.standupeconomist.com/pdf/misc/solow-computer-productivity.pdf){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1): real GDP at market prices and the population of Great Britain and Northern Ireland from 1700 to 2016, employment, capital services and total factor productivity from 1760, average weekly hours worked, export volumes, labour productivity from 1856, and the real GDP and population of England for 1500 to 1700. For 2017 to 2025, the real GDP per capita and the population of the United Kingdom from the Global Macro Database.

**How the series is built:** the real GDP series uses the borders of the United Kingdom after 1922 for the whole period. Up to 1870 it rests on the reconstruction of Broadberry and co-authors, who add up the output of farming, industry and services from production records. Employment and the working week before the censuses and surveys of the nineteenth century are estimates as well.

**What I did to it:** I divided real GDP by the population for output per head, and by employment times the weekly hours for output per hour. Every series is an index with the average of 1760 to 1769 at 100. Growth rates compare the average of ten years with the average of ten years, because single years move with harvests and wars, and 'the 1760s' in the text stands for 1760 to 1769. I turned the dataset's yearly growth of total factor productivity into a level before comparing decades. For 1950 to 2007 I used the dataset's own labour productivity series and growth from year to year. For the years after 2016, where the dataset ends, I carried real GDP per head and the population forward with the yearly change in the Global Macro Database's series.

**Limits:** these are reconstructions, and estimates of growth in this period have been revised more than once. The choice of decades matters too. From the 1750s to the 1850s output per head grew 0.5% a year and from the 1770s to the 1870s 0.7%. The working week is the weakest series, so the fall in output per hour before 1800 is uncertain too. Output per worker, which leaves the hours out, rose 0.5% a year over the forty years from the 1760s to the 1800s. The comparison with 1973 to 2007 shows the same pattern in the growth rates and does not prove the same cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Nick Crafts and Knick Harley, "[Output growth and the British industrial revolution: a restatement of the Crafts-Harley view](https://ideas.repec.org/a/bla/ehsrev/v45y1992i4p703-730.html){:target="_blank"}" (Economic History Review, 1992). Nick Crafts, "[Steam as a general purpose technology: a growth accounting perspective](https://ideas.repec.org/a/ecj/econjl/v114y2004i495p338-351.html){:target="_blank"}" (The Economic Journal, 2004), with the estimate that steam added little to growth before 1830. Stephen Broadberry, Bruce Campbell, Alexander Klein, Mark Overton and Bas van Leeuwen, "[British Economic Growth, 1270-1870](https://doi.org/10.1017/CBO9781107707603){:target="_blank"}" (Cambridge University Press, 2015), the reconstruction behind the GDP series.

{% include ft-charts-script.html %}

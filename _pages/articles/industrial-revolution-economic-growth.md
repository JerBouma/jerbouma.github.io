---
title: "The Industrial Revolution in Numbers: 0.6% Growth a Year"
seo_title: "Industrial Revolution Economic Growth Statistics, 1700 to 1900"
date: 2027-06-06 09:00:00 +0200
last_modified_at: 2027-06-06
permalink: /articles/industrial-revolution-economic-growth
excerpt: "Between the 1760s and the 1860s output per head in the United Kingdom grew 0.6% a year. What made it a revolution is that the population tripled over the same century."
description: "Industrial Revolution economic growth statistics for the United Kingdom, 1700 to 1900: real GDP grew 1.7% a year between the 1760s and 1860s, 0.6% per head."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The century of the steam engine and the cotton mill has a growth rate that would count as a weak year in any modern economy. The numbers show why it was a break with everything before it."
key_points:
  - "Between the 1760s and the 1860s the real GDP of the United Kingdom grew 1.7% a year and real GDP per head 0.6% a year, which is 75% in a century."
  - "The population tripled over that century, from 8.3 million to 25.6 million. When the population of England last grew that fast, between the 1500s and the 1650s, output per head did not rise at all."
  - "Until 1800 the growth came from more work: hours worked rose 66% between the 1760s and the 1800s and output per hour fell 1.9%."
cover:
  image: /assets/images/articles/industrial-revolution-economic-growth/cover.jpg
  alt: "Blast furnaces light up the night sky above the ironworks of Coalbrookdale in orange and red, with dark cottages on the left and a horse-drawn cart on the road below."
  credit: "Philip James de Loutherbourg, Coalbrookdale by Night, 1801, Science Museum, London, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Philipp_Jakob_Loutherbourg_d._J._002.jpg"
  position: "50% 50%"
  creator: "Philip James de Loutherbourg"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between the 1760s and the 1860s, the century of the spinning jenny, the steam engine and the railway, output per head in the United Kingdom grew 0.6% a year. In the sixty years before, without any of those inventions, it had grown 0.3% a year.

How fast did the economy grow during the Industrial Revolution? It grew slower than the name suggests. Real GDP grew 1.7% a year over that century and most of it was needed for a population that tripled, which left 75% more output per head after a hundred years. The reason it mattered anyway is that population. In the centuries before, more people had meant a lower or flat income per head, and this time income rose with the population and kept rising. I follow output, population, hours and productivity from 1700 to 1900 with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}".

## Output Grew 1.7% a Year for a Century

Real GDP is the output of the whole economy with the change in prices taken out. Its growth picked up in steps, and no single decade stands out as the start. The first tab has the level on a logarithmic scale, where a constant growth rate is a straight line, and the second the growth a year per period:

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

**Between the 1760s and the 1860s real GDP grew 5.4 times, which is 1.7% a year.** The pace went from 0.6% a year before 1760 to 1.2% up to the 1800s and passed 2% only after the 1830s, by which time James Watt's steam engine was sixty years old. So the economy grew faster in every period, but nowhere on the first tab does the line jump.

For a long time the textbooks told a different story. Walt Rostow wrote in 1960 of a 'take-off' between 1783 and 1802, and the first national accounts for the period showed growth speeding up sharply around 1780. In the 1980s Nick Crafts and Knick Harley recalculated those accounts and found much slower growth before 1830. In their account the cotton mills and ironworks did grow very fast, but they were a small part of an economy in which most people worked on farms, in building and in services, where the methods hardly changed. The Bank of England's series follows that later view.

## The Population Tripled and Output per Head Rose 75%

A growth rate of 1.7% looks different once the population is counted. The number of people in Great Britain and Northern Ireland went from 8.3 million in the 1760s to 25.6 million in the 1860s. Population and real GDP per head for the United Kingdom on the first tab, and for England in the two centuries before on the second:

{% capture code_per_head %}
```python
# pip install financetoolkit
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
```
{% endcapture %}
{% include ft-chart.html id="ir-per-head" src="/assets/data/article-charts.json" label="Population and real GDP per head of the United Kingdom from 1700 to 1900 and of England from 1500 to 1700" code=code_per_head mcp="Using the Bank of England's millennium of macroeconomic data, how did the population of Great Britain and Northern Ireland and its real GDP per head change from 1700 to 1900, compared with their average of 1760 to 1769?" %}

**Between the 1760s and the 1860s the population grew 3.1 times and real GDP per head rose 75%, which is 0.6% a year.** Up to the 1830s it was 0.3% a year, the same as in the sixty years before 1760, and only between the 1830s and the 1860s did it reach 1.1%. Someone who lived from 1760 to 1830 saw the towns, the canals and the mills appear, and an income per head that was a quarter higher after seventy years.

The second tab puts that quarter next to the two centuries before. Between the 1500s and the 1650s the population of England grew 2.4 times, from 2.2 million to 5.3 million, and output per head ended 1.2% lower than it started. It rose only after 1650, when the population stopped growing. The economy fed more people and could not do more than that, which is the world Thomas Malthus described in 1798. The plague of 1348 had shown the same rule from the other side, when [the Black Death made labour scarce and doubled English real wages](/articles/black-death-economic-effects). After 1760 the population grew faster than in the sixteenth century, and this time income per head rose along with it for a hundred years.

## Until 1800 the Growth Came From More Hours

Output can grow because more hours are worked or because an hour of work produces more. Only the second makes people richer for the same effort. Total hours worked and output per hour on the first tab, and on the second the growth of hours, of capital and of total factor productivity, the part of growth that more labour and more capital do not explain:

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

**Between the 1760s and the 1800s hours worked rose 66% and output per hour fell 1.9%.** Employment grew 32% and the average working week went from 52.8 to 66.4 hours, so the whole of the extra output of those forty years came from more people working longer. Total factor productivity did not move either, at 0.0% a year.

After 1800 this changed step by step. Output per hour grew 0.6% a year up to the 1830s, 1.3% up to the 1860s and 1.5% up to the 1890s, while the working week came down to 57.0 hours. Capital grew fastest between the 1830s and the 1860s, at 2.9% a year, which are the decades in which the railways were built.

That order matches the work of Crafts on steam. He estimated that steam power added little to growth before 1830 and had its largest effect about a hundred years after Watt's invention, once high-pressure engines drove railways, ships and factories in every industry. A new technology first has to be built, paid for and learned, and until then it shows up in a few places and not in the national total.

## Exports Grew Almost Twice as Fast as the Economy

The fast-growing part of the economy is easier to find in trade. Cotton cloth and iron were sold abroad, so the volume of exports follows the new industries more closely than GDP does. Both on a logarithmic scale:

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

**Between the 1760s and the 1860s export volumes grew 23 times, which is 3.2% a year against 1.7% for the economy.** The gap was widest between the 1830s and the 1860s, when exports grew 4.9% a year. In those decades the modern industries had become large enough to move the total, and that is when growth per head went above 1%.

This is my reading of the two lines, and the dataset has no output per industry to test it with. What it does show is that the name fits the export trade of the period better than it fits the economy as a whole.

## Then and Now: Computers Did Not Lift Productivity Growth Either

Two centuries later another technology was visible long before it could be found in the growth rate. The microprocessor dates from 1971 and the personal computer from the years after, and in 1987 the economist Robert Solow remarked that the computer age was everywhere except in the productivity statistics. Output per hour and total factor productivity in the United Kingdom from 1950 to 2007, and their growth in three periods on the second tab:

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

**Output per hour grew 3.0% a year from 1950 to 1973, 1.8% from 1973 to 1995 and 1.8% from 1995 to 2007.** Total factor productivity went from 2.4% a year to 1.2% and then 1.1%. The 34 years in which computers went from the first microprocessor to every desk had slower productivity growth than the 23 years before them, and the internet years after 1995 were no faster than the years up to it.

Productivity might have grown even less without computers, and the years up to 1973 had the rebuilding after the war behind them, so the comparison is a rough one. But the pattern is the one of 1760 to 1830. A technology that everyone can see goes together with an ordinary growth rate for decades, because the sectors that use it well start small.

In the Industrial Revolution the gain came in the end from a low rate that did not stop. At 0.6% a year the ten-year average of output per head was twice that of the 1760s by 1868 to 1877. For anyone who has to put a number on what a new technology does to growth, in a forecast or a valuation, the series to follow are output per hour and total factor productivity, measured over decades. In both episodes the hours worked and the capital invested moved first and productivity came later.

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1): real GDP at market prices and the population of Great Britain and Northern Ireland from 1700, employment, capital services and total factor productivity from 1760, average weekly hours worked, export volumes, labour productivity from 1856, and the real GDP and population of England for 1500 to 1700.

**How the series is built:** the real GDP series uses the borders of the United Kingdom after 1922 for the whole period. Up to 1870 it rests on the reconstruction of Broadberry and co-authors, who add up the output of farming, industry and services from production records. Employment and the working week before the censuses and surveys of the nineteenth century are estimates as well.

**What I did to it:** I divided real GDP by the population for output per head, and by employment times the weekly hours for output per hour. Every series is an index with the average of 1760 to 1769 at 100. Growth rates compare the average of ten years with the average of ten years, because single years move with harvests and wars, and 'the 1760s' in the text stands for 1760 to 1769. I turned the dataset's yearly growth of total factor productivity into a level before comparing decades. For 1950 to 2007 I used the dataset's own labour productivity series and growth from year to year.

**Limits:** these are reconstructions, and estimates of growth in this period have been revised more than once. The choice of decades matters too. From the 1750s to the 1850s output per head grew 0.5% a year and from the 1770s to the 1870s 0.7%. The working week is the weakest series, and with it the fall in output per hour before 1800; output per worker rose 0.5% a year over those forty years. The comparison with 1973 to 2007 shows the same pattern in the growth rates and does not prove the same cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Nick Crafts and Knick Harley, "[Output growth and the British industrial revolution: a restatement of the Crafts-Harley view](https://ideas.repec.org/a/bla/ehsrev/v45y1992i4p703-730.html){:target="_blank"}" (Economic History Review, 1992). Nick Crafts, "[Steam as a general purpose technology: a growth accounting perspective](https://ideas.repec.org/a/ecj/econjl/v114y2004i495p338-351.html){:target="_blank"}" (The Economic Journal, 2004), with the estimate that steam added little to growth before 1830. Stephen Broadberry, Bruce Campbell, Alexander Klein, Mark Overton and Bas van Leeuwen, "[British Economic Growth, 1270-1870](https://doi.org/10.1017/CBO9781107707603){:target="_blank"}" (Cambridge University Press, 2015), the reconstruction behind the GDP series.

{% include ft-charts-script.html %}

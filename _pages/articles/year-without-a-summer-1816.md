---
title: "1816, the Year Without a Summer: The Economic Effects"
seo_title: "Year Without a Summer 1816: Economic Effects"
date: 2028-08-01 15:00:00 +0200
last_modified_at: 2027-10-12
permalink: /articles/year-without-a-summer-1816
excerpt: "In 1816 a volcano on the other side of the world took away Europe's summer, the first summer after the wars with Napoleon."
description: "The year without a summer of 1816 and its economic effects: English prices rose 9.5%, real wages fell 12.2% and real GDP 5.3%, while German prices rose 172% in two years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A volcano erupted in Indonesia in the spring of 1815, and the next summer in Europe barely came. What that did to people's lives depended on more than the weather."
cover:
  image: /assets/images/articles/year-without-a-summer-1816/cover.jpg
  alt: "Dark grey clouds tower over an empty beach and a low green hill on the Dorset coast, in an oil sketch John Constable painted in the autumn of 1816."
  credit: "Weymouth Bay: Bowleaze Cove and Jordon Hill, John Constable, 1816 to 1817, National Gallery, London, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:John_Constable_-_Weymouth_Bay_(1816-17)_-_National_Gallery,_London.jpg"
  position: "50% 45%"
  creator: "John Constable"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the spring of 1815 Europe was about to come out of more than twenty years of war with France. Napoleon had escaped from Elba, and in June he was beaten at Waterloo. Far away, on the Indonesian island of Sumbawa, a volcano called Mount Tambora had erupted that April, and hardly anyone in Europe heard of it. The next year the summer barely came. Across much of the continent the grain ripened late or rotted in the fields, and bread became dear in the same months in which the armies and navies sent their men home.

What does a cold summer do to an economy that still lives on its harvest? In England it took away much of what the peace had given working families, and on the continent it hit some places far harder than others. I follow England through those years with the Bank of England's millennium of macroeconomic data, set it next to France and the German states, and compare it with a failed harvest thirty years later, when the rules on foreign grain had changed.

## A Volcano Took Away the Summer

Tambora is the largest eruption in recorded history. It killed more than 70,000 people on Sumbawa and the neighbouring island of Lombok, and the sulphur it threw high into the stratosphere cooled the summer of the next year.[^tambora] In western and central Europe the summer of 1816 was several degrees colder than normal, and June brought about twice the usual rain.[^summer] In England, July 1816 is still the coldest July in a temperature record that goes back to 1659.[^cet]

For England it came at an odd moment. With the war over, prices had been falling fast, and in 1815 a household's basket cost almost a quarter less than two years before. Bread weighed heavily in that basket, and the failed harvest turned prices around:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01", end_date="2025-12-31")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price inflation", "Consumer price index", "Wholesale/producer price index"]
)
inflation = data["Consumer price inflation"].loc["1810":"1822"]

# the price level as an index with 1815 at 100
prices = data["Consumer price index"]
prices = (prices / prices.loc["1815"] * 100).loc["1810":"1822"]

# wholesale prices, which lean on traded goods, in the same years
wholesale = data["Wholesale/producer price index"].pct_change().loc["1814":"1818"]

# the years from 1790 to 1815 with a higher rate than 1816
higher = data["Consumer price inflation"].loc["1790":"1815"]
higher = higher[higher > inflation.loc["1816"]]

# the third tab: the same series up to 2025, continued from 2017 with the
# United Kingdom figures of the Global Macro Database
recent = economics.get_inflation_rate(countries=["United Kingdom"], period="yearly")["United Kingdom"]
long_run = pd.concat(
    [data["Consumer price inflation"].loc["1810":"2016"], recent.loc["2017":"2025"]]
)
```
{% endcapture %}
{% include ft-chart.html id="yws-prices" src="/assets/data/article-charts.json" label="Consumer price inflation and the consumer price index of England, 1810 to 1822, and inflation up to 2025" code=code_prices mcp="What was consumer price inflation in England in each year from 1810 to 1822 according to the Bank of England's millennium of macroeconomic data, and how did the consumer price index change between 1813 and 1817? And how high was inflation in each year from 1823 to 2016 in the same dataset, and from 2017 to 2025 in the United Kingdom according to the Global Macro Database?" %}

**Food went up in a year in which nearly everything else went down.**

The prices of most traded goods kept falling in 1816, so what rose was the price of food. Taken on its own, the rise was nothing unusual for the time, and the price level stayed well under that of the war years. What stood out was the turn, from cheap bread in the first year of peace to dear bread in the second.

Inflation has gone much higher since then, to about a quarter during the First World War. In 2022, when Russia invaded Ukraine and energy prices jumped, it came close to the rate of 1816 again, and in 2025 it was 3.4%.

## Bread Cost More and Pay Did Not Follow

For a working family the question was what a week of work could buy. The real consumption wage measures that: pay divided by the price of the household's basket. Pay drifted down in these years, because the end of the war had put a great many men back on the labour market. The navy alone roughly halved in the two years to the end of 1815.[^hartley] So the dearer bread had to come out of smaller pay packets:

{% capture code_wages %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real consumption wages", "Earnings per head", "Consumer price index"]
)

# the real wage of 1817 against the average of the ten years before 1815
against_war_years = data["Real consumption wages"].loc["1817"] / data["Real consumption wages"].loc["1805":"1814"].mean() - 1

# as an index with 1815 at 100
data = data / data.loc["1815"] * 100
data = data.loc["1810":"1822"]
```
{% endcapture %}
{% include ft-chart.html id="yws-wages" src="/assets/data/article-charts.json" label="Real consumption wages, earnings per head and consumer prices in England, 1810 to 1822" code=code_wages mcp="Using the Bank of England's millennium of macroeconomic data, how did real consumption wages, earnings per head and the consumer price index of England change between 1810 and 1822, as an index with 1815 at 100?" %}

**The cold summer took back from English workers what the peace had given them.**

The real wage fell by about an eighth in two years. That put it roughly where it had been during the war, since cheap bread in 1815 had lifted it well above that level. It was still a much smaller fall than after the failed harvests of 1799 and 1800, in the middle of the war, and it took until 1822 before a week's pay bought as much as it had in 1815.

People did not wait that long. In the spring of 1816 farm labourers in the Fens around Littleport and Ely rioted over the price of bread and the lack of work, and in December a mass meeting at Spa Fields in London ended in a riot. A fall like this one came from a bad harvest and passed again. A lasting change in what work was worth needed something much bigger, like the century after 1348, when [the Black Death doubled English real wages](/articles/black-death-economic-effects).

## The Peace and the Harvest Struck Together

A failed harvest is also lost production, at a time when farming was still one of the largest parts of the economy. England's output, adjusted for prices, fell in 1816 and stayed below its level of 1815 for four years:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real GDP of England at market prices", "Unemployment rate", "Export volumes"]
)
data = data.drop(columns=[column for column in data.columns if "growth rate" in column])

# the largest yearly falls of real GDP between 1760 and 1860
growth = data["Real GDP of England at market prices"].pct_change()
largest_falls = growth.loc["1760":"1860"].sort_values().head(5)

# export volumes in the same year
exports = data["Export volumes"].pct_change().loc["1816"]

# real GDP as an index with 1815 at 100, next to the unemployment rate
gdp = data["Real GDP of England at market prices"]
gdp = (gdp / gdp.loc["1815"] * 100).loc["1810":"1822"]
unemployment = data["Unemployment rate"].loc["1810":"1822"]
```
{% endcapture %}
{% include ft-chart.html id="yws-output" src="/assets/data/article-charts.json" label="Real GDP and the unemployment rate of England, 1810 to 1822" code=code_output mcp="How did real GDP of England at market prices and the unemployment rate change from 1810 to 1822 in the Bank of England's millennium of macroeconomic data, and which years between 1760 and 1860 had the largest fall in real GDP?" %}

**Output fell by about a twentieth in 1816, more than in almost any other year between 1760 and 1860.**

The only larger fall came in 1826, after the banking panic of 1825 had brought down a long list of country banks. Unemployment kept rising for three more years after the cold summer, and output was back above its level of 1815 only in 1820.

How much of that was the weather cannot be read from these series. The harvest failed in the same year in which the army and navy came home, the government stopped buying for the war and exports fell by about a seventh. My reading is that the cold summer turned a post-war slump into a deeper one, because it took spending power away from households at the moment the state stopped spending. The data shows the timing, not the cause.

## Far From the Sea, Bread Became Scarce

Compared with much of the continent, England got off lightly. The summer was just as cold everywhere, and yet prices went very different ways:

{% capture code_europe %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

inflation = economics.get_inflation_rate(
    countries=["United Kingdom", "France", "Germany"], period="yearly"
)
inflation = inflation.loc["1811":"1822"]

# the price level as an index with 1815 at 100, built from the yearly rates
level = (1 + inflation).cumprod()
level = level / level.loc["1815"] * 100
```
{% endcapture %}
{% include ft-chart.html id="yws-europe" src="/assets/data/article-charts.json" label="Consumer prices in the United Kingdom, France and Germany, 1811 to 1822" code=code_europe mcp="What was yearly consumer price inflation in the United Kingdom, France and Germany from 1811 to 1822 according to the Global Macro Database, and how far did the price level of each rise between 1815 and 1817?" %}

**In the German states the price of the basket nearly tripled in two years.**

France saw a rise of about a fifth in 1816, and England far less. The weather was as bad in London as in Munich, so it does not explain a gap of that size. Luterbacher and Pfister, following the historian John Post, point to transport. In port cities such as London and Hamburg grain could arrive by sea and prices rose modestly, while inland it had to come overland and prices went up most.[^summer] Post called these years "the last great subsistence crisis in the Western world", and he found more deaths than births in 1817 in Switzerland, Austria and parts of Germany.[^post]

The spike broke with the next harvest, and German prices fell by more than half in 1818.

## Then and Now: Thirty Years Later the Ports Were Open

England's own ports were shut to foreign grain through the summer of 1816. The Corn Law, passed in the spring of 1815 to protect landowners and farmers, kept foreign wheat off the home market as long as the price stayed below 80 shillings a quarter (a measure of grain). The ports opened only in November, "after one of the worst harvests known in this country", as Lord Goderich told the House of Lords years later.[^goderich]

Thirty years later the harvest failed again, and the potato crop with it. This time the law changed within the year: Parliament repealed the Corn Laws in the summer of 1846 and suspended what was left of the duties early in 1847. Prices rose by more the second time, and still England came through it far better:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price index", "Real consumption wages", "Import volumes", "Real GDP of England at market prices"]
)
data = data.drop(columns=[column for column in data.columns if "growth rate" in column])
data.index = data.index.astype(str)


def years_around(series, year, before=2, after=5):
    # the series from two years before to five years after, with the year itself at 100
    window = series.loc[str(year - before) : str(year + after)]
    return pd.Series((window / series.loc[str(year)] * 100).values, index=range(-before, after + 1))


then_now = {
    name: pd.DataFrame({"From 1815": years_around(data[name], 1815), "From 1845": years_around(data[name], 1845)})
    for name in data.columns
}
```
{% endcapture %}
{% include ft-chart.html id="yws-then-now" src="/assets/data/article-charts.json" label="Consumer prices, real wages, import volumes and real GDP of England around 1816 and 1846" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, compare the consumer price index, real consumption wages, import volumes and real GDP of England from 1813 to 1820 with 1843 to 1850, each as an index with 1815 and 1845 at 100." %}

**Two years on from 1815, England was importing slightly less than before, while two years on from 1845 it was importing about a fifth more.**

The economic historian Paul Sharp counts more than ten times as much foreign wheat and flour coming onto the market in 1847 as in 1816.[^sharp] Prices rose almost twice as much as after 1815 and the real wage fell by about as much, but output stayed above its level of 1845, and by 1848 the real wage was back at its level of 1845.

There are two cautions here. England in 1846 was in the middle of its railway boom, so the stronger output is not only the work of open ports. And the comparison is about England. Ireland, in the same kingdom and under the same law, lost about one million people in the famine of those years, because grain that comes in by ship only helps those who can pay for it.[^ograda]

The grain also had to be paid for abroad, which added to the strain on the money market. In the spring of 1847 the Bank of England's gold reserve drained away, and that October the government suspended the Bank Charter Act to stop a panic. A shortage of food had become partly a shortage of gold, and for England that was the easier of the two to live through.

When a harvest fails, or another shock takes food off the market, the price tells you how large the shortage is in the place where you measure it. Whether it stays a price spike depends on what can be brought in and on who can afford it, so the series to watch next to the price are the volume of imports, the real wage of the lowest paid and the reserves that pay for the imports.

[^tambora]: [Clive Oppenheimer, Tambora volcano 1815, Progress in Physical Geography, 2003](https://doi.org/10.1191/0309133303pp379ra){:target="_blank"}
[^summer]: [Jürg Luterbacher and Christian Pfister, The year without a summer, Nature Geoscience, 2015](https://doi.org/10.1038/ngeo2404){:target="_blank"}
[^cet]: [Met Office Hadley Centre, Central England temperature record](https://www.metoffice.gov.uk/hadobs/hadcet/data/download.html){:target="_blank"}
[^hartley]: [Janet Hartley, Veterans and empire, Journal of the Society for Army Historical Research, 2022](https://researchonline.lse.ac.uk/id/eprint/114461/1/Hartley_14_31.pdf){:target="_blank"}
[^post]: [John D. Post, The Last Great Subsistence Crisis in the Western World, 1977 (review in the Journal of Economic History)](https://www.cambridge.org/core/journals/journal-of-economic-history/article/abs/last-great-subsistence-crisis-in-the-western-world-by-john-d-post-baltimore-and-london-the-john-hopkins-university-press-1977-pp-xv-240-1295/6641C431F3ACBB9ECE95CB49F6B0CEC3){:target="_blank"}
[^goderich]: [Lord Goderich in the House of Lords, 25 May 1827 (Hansard)](https://api.parliament.uk/historic-hansard/lords/1827/may/25/corn-bill){:target="_blank"}
[^sharp]: [Paul Sharp, the repeal of the Corn Laws and the British wheat market, University of Copenhagen working paper, 2006](https://www.economics.ku.dk/research/publications/wp/2006/0614.pdf){:target="_blank"}
[^ograda]: [Cormac Ó Gráda, Ireland's Great Famine, EH.Net Encyclopedia](https://eh.net/encyclopedia/irelands-great-famine/){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1810 to 1822 and 1843 to 1850, with longer stretches for the rankings (inflation from 1790, real GDP from 1760 to 1860) and for inflation from 1810 to 2016. The inflation rates of the United Kingdom, France and Germany, 1811 to 1822, are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} of Müller, Xu, Lehbib and Chen (2025), which also gives the inflation rate of the United Kingdom from 2017 to 2025.

**How the series is built:** the consumer price index follows a household basket, and the real consumption wage divides pay by it. Real GDP is that of England, rebuilt per sector. The Global Macro Database joins up historians' price series for each country, which for these years are baskets in a few towns.

**What I did to it:** I indexed prices, pay, the real wage and output to 1815, the last year before the cold summer. The long inflation series is the Bank of England's up to 2016 and the Global Macro Database's from 2017, which differ by less than 0.1 percentage points in 2010 to 2016. The price levels of the three countries are compounded from the yearly inflation rates and set to 100 in 1815. For the comparison with 1846 I set 1815 and 1845 to 100, the last year before each failed harvest, and took two years before and five years after. The temperatures, the size of the navy, the quantities of foreign wheat and the deaths are quoted from the sources in the notes and are not in the datasets.

**Limits:** 1816 was also the first full year of peace, and the series cannot separate the harvest from the end of war spending. Import volumes cover all goods, not grain alone. The unemployment rate is a reconstruction. The German and French price series are rough, and Germany was a collection of states with very different outcomes: the rise of 172% in German prices is one series, not a national average in the modern sense. With the average of 1805 to 1814 as the base instead of 1815, the real wage of 1817 is 3.7% below it instead of 12.2%.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John D. Post, "[The Last Great Subsistence Crisis in the Western World](https://www.cambridge.org/core/journals/journal-of-economic-history/article/abs/last-great-subsistence-crisis-in-the-western-world-by-john-d-post-baltimore-and-london-the-john-hopkins-university-press-1977-pp-xv-240-1295/6641C431F3ACBB9ECE95CB49F6B0CEC3){:target="_blank"}" (Johns Hopkins University Press, 1977; the link is the review in the Journal of Economic History), the standard history of 1816 and 1817 in Europe. Jürg Luterbacher and Christian Pfister, "[The year without a summer](https://doi.org/10.1038/ngeo2404){:target="_blank"}" (Nature Geoscience, 2015), on the weather and its consequences. Clive Oppenheimer, "[Climatic, environmental and human consequences of the largest known historic eruption: Tambora volcano (Indonesia) 1815](https://doi.org/10.1191/0309133303pp379ra){:target="_blank"}" (Progress in Physical Geography, 2003), on the eruption. Janet Hartley, "[Veterans and empire](https://researchonline.lse.ac.uk/id/eprint/114461/1/Hartley_14_31.pdf){:target="_blank"}" (Journal of the Society for Army Historical Research, 2022), on the demobilisation after 1815.

{% include ft-charts-script.html %}

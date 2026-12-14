---
title: "1816, the Year Without a Summer: The Economic Effects"
seo_title: "Year Without a Summer 1816: Economic Effects"
date: 2027-10-12 15:00:00 +0200
last_modified_at: 2027-10-12
permalink: /articles/year-without-a-summer-1816
excerpt: "Consumer prices in England rose 9.5% in 1816, the year a volcanic eruption in Indonesia cooled the European summer. Real GDP fell 5.3%, and in the German states prices rose 172% in two years."
description: "The year without a summer of 1816 and its economic effects: English prices rose 9.5%, real wages fell 12.2% and real GDP 5.3%, while German prices rose 172% in two years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A volcano erupted in Indonesia in April 1815 and the next European summer was one of the coldest on record. How much that cost depended on how far a town was from a port."
key_points:
  - "Consumer prices in England rose 9.5% in 1816, after falling 23.1% in the two years before, and the average price of wheat went to 96s 11d a quarter in 1817 from 65s 7d in 1815."
  - "The English real wage fell 12.2% between 1815 and 1817, and real GDP fell 5.3% in 1816. Between 1760 and 1860 only 1826, after the banking panic of 1825, had a larger fall, at 5.4%."
  - "In the German states consumer prices rose 172% in two years. It ended with the next harvest: they fell 55.2% in 1818."
cover:
  image: /assets/images/articles/year-without-a-summer-1816/cover.jpg
  alt: "Dark grey clouds tower over an empty beach and a low green hill on the Dorset coast, in an oil sketch John Constable painted in the autumn of 1816."
  credit: "Weymouth Bay: Bowleaze Cove and Jordon Hill, John Constable, 1816 to 1817, National Gallery, London, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:John_Constable_-_Weymouth_Bay_(1816-17)_-_National_Gallery,_London.jpg"
  position: "50% 45%"
  creator: "John Constable"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1816, consumer prices in England rose 9.5%. In the two years before, they had fallen 10.2% and 14.4%, as the wars with Napoleon came to an end.

What did the cold summer cost? In England it took 12.2% off the real wage in two years and 5.3% off output in 1816, while prices in the German states rose 172% over the same two years. The weather was the same on both sides of the North Sea, so the difference shows what a harvest failure does to a country that can bring grain in by ship and to one that cannot. I follow England from 1810 to 1822 with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", set France and Germany next to it with the Global Macro Database, and compare it with the failed harvest of 1846.

## English Prices Rose 9.5% After Two Years of Falling

On 10 April 1815 Mount Tambora erupted on the island of Sumbawa in Indonesia, which according to the volcanologist Clive Oppenheimer killed over 71,000 people there and on Lombok. The sulphur it threw into the stratosphere cooled the summer that followed. The climate historians Jürg Luterbacher and Christian Pfister put the summer of 1816 in western and central Europe at 2 to 4°C below the average of 1951 to 1980, with about twice the usual rain in June. In the Met Office's [Central England temperature record](https://www.metoffice.gov.uk/hadobs/hadcet/data/download.html){:target="_blank"}, which starts in 1659, July 1816 is the coldest July of all at 13.4°C.

The grain ripened late or not at all. Consumer price inflation is the change of the price of a household's basket on a year earlier, and bread weighed heavily in that basket. The second tab has the price level with 1815 at 100, and the third runs inflation up to 2025:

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

**The 9.5% of 1816 was an ordinary number for its time: five years between 1790 and 1815 had a higher rate.** It stood out because prices had been going the other way. They had fallen 23.1% between 1813 and 1815, and the wholesale price index of the same dataset, which leans on traded goods, fell another 8.7% in 1816 itself. Food went up in a year in which nearly everything else went down.

The price of wheat shows how much. The yearly average recorded in the London Gazette, which W. H. R. Curtler reprints in his [history of English agriculture](https://www.gutenberg.org/files/16594/16594-h/16594-h.htm){:target="_blank"}, went to 96 shillings and 11 pence a quarter in 1817 from 65 shillings and 7 pence in 1815. Within those years the swing was wider, from 52 shillings and 6 pence in January 1816 to 117 shillings in June 1817.

The consumer price index as a whole rose 10.6% between 1815 and 1817, which left it 14.9% below its level of 1813. So the dearest bread in years came at a price level well under that of the war.

Later on, inflation went far higher. It reached 25.2% in 1917, during the First World War, and the last year with a rate above the 9.5% of 1816 was 1981. In 2022, when Russia invaded Ukraine and energy prices jumped, it came close at 9.1%. In 2025 it was 3.4%.

## The Real Wage Fell 12.2% in Two Years

For a household the question was what a week of work bought. The real consumption wage divides pay by the price of the basket. The second tab splits it into earnings per head and consumer prices, all with 1815 at 100:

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

Pay did not follow prices up. Earnings per head fell 2.9% between 1815 and 1817 while prices rose 10.6%. The end of the war had put a great many men back on the labour market, which is the likely reason. The navy alone went from some 147,000 men in 1813 to about 79,000 by the end of 1815, according to the historian Janet Hartley.

**The real wage fell 10.0% in 1816 and 12.2% over the two years to 1817.** That is far less than the 29.5% of the failed harvests of 1799 and 1800, and it took the real wage back to roughly where it had been during the war: the value of 1817 is 3.7% below the average of 1805 to 1814. What the cold summer cost the English worker was the gain of the peace, which cheap bread had delivered in 1815. It took until 1822 for the real wage to pass its level of 1815 again.

People did not wait for that. Between 22 and 24 May 1816 labourers in Littleport and Ely rioted under the slogan "bread or blood", and five of them were hanged in June. On 2 December a mass meeting at Spa Fields in London ended in a riot. A fall like this one came from a bad harvest and passed again. A lasting change in what work was worth needed something much bigger, like the century after 1348, when [the Black Death doubled English real wages](/articles/black-death-economic-effects).

## Output Fell 5.3% in 1816

A failed harvest is also lost production. Real GDP of England with 1815 at 100, and on the second tab the unemployment rate:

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

**Real GDP fell 5.3% in 1816, and between 1760 and 1860 only 1826 had a larger fall, at 5.4%.** The unemployment rate rose to 7.8% and kept rising to 10.3% in 1819. Output passed its level of 1815 again in 1820.

How much of that is the weather cannot be read from these series. The harvest failed in the same year in which the army and navy were sent home, war spending stopped and export volumes fell 14.0%. My reading is that the cold summer turned a post-war slump into a deeper one, because it took spending power away from households at the moment the state stopped spending.

## In the German States Prices Rose 172%

England got off lightly. The Global Macro Database joins the price series that historians have built per country, which makes it possible to put three of them on one base. The price level with 1815 at 100, and on the second tab the yearly rates:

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

**Consumer prices in the German states rose 66.2% in 1816 and 63.6% in 1817, which is 172% in two years.**

France had a rise of 20.6% in 1816, and for the United Kingdom the same database gives 13.7% over the two years. The summer was as cold in London as in Munich, so the weather does not explain a gap of that size. Luterbacher and Pfister, following the historian John Post, point to transport: port cities such as London and Hamburg had modest price rises because grain could reach them by sea, and prices went up most inland, where it had to come by road. Post called these years "the last great subsistence crisis in the Western world", and he found more deaths than births in 1817 in Switzerland, Austria and parts of Germany.

The spike ended with the next harvest. German prices fell 55.2% in 1818, and by 1819 they were 29.7% below their level of 1815.

## Then and Now: In 1846 the Grain Could Come In

England's ports were not open to foreign grain in the summer of 1816. The Corn Law of March 1815 kept foreign wheat off the home market as long as the price was below 80 shillings a quarter, so the ports stayed closed through the whole summer of 1816. They opened in November 1816, as Lord Goderich [told the House of Lords](https://api.parliament.uk/historic-hansard/lords/1827/may/25/corn-bill){:target="_blank"} in 1827, "after one of the worst harvests known in this country".

Thirty years later the harvest failed again, and the potato crop with it. This time the law changed within the year. Parliament repealed the Corn Laws in June 1846 and suspended what was left of the duties in January 1847. Consumer prices, the real wage, import volumes and real GDP around both episodes, with 1815 and 1845 at 100:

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

The second price shock was the larger one. Prices rose 19.9% between 1845 and 1847, against 10.6% between 1815 and 1817, and the real wage fell 11.0%, against 12.2%.

**Import volumes rose 19.4% between 1845 and 1847, where they had fallen 14.0% in 1816.** The economic historian Paul Sharp [counts](https://www.economics.ku.dk/research/publications/wp/2006/0614.pdf){:target="_blank"} 2.6 million quarters of foreign wheat and flour entering the market in 1847, against 0.2 million in 1816.

Real GDP of England grew 4.6% over the two years, where it had fallen 3.7%, and in 1848 prices fell 14.4% and the real wage was back at its level of 1845.

There are two cautions here. England in 1846 was in the middle of its railway boom, so the stronger output is not only the work of open ports. And the comparison is about England. Ireland, in the same kingdom and under the same law, lost about one million people in the famine of those years by the estimate of the economic historian [Cormac Ó Gráda](https://eh.net/encyclopedia/irelands-great-famine/){:target="_blank"}, because grain that comes in by ship only helps those who can pay for it.

The grain also had to be paid for abroad, and that moved the problem to the money market. The Bank of England's gold reserve drained away in the spring of 1847, and on 25 October the government suspended the Bank Charter Act to stop a panic. So a shortage of food turned into a shortage of gold, which was the easier of the two for England to live through.

When a harvest fails, or another shock takes food off the market, the price tells you how large the shortage is in the place where you measure it. Whether it stays a price spike depends on what can be brought in and on who can afford it, so the series to watch next to the price are the volume of imports, the real wage of the lowest paid and the reserves that pay for the imports.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1810 to 1822 and 1843 to 1850, with longer stretches for the rankings (inflation from 1790, real GDP from 1760 to 1860) and for inflation from 1810 to 2016. The inflation rates of the United Kingdom, France and Germany, 1811 to 1822, are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} of Müller, Xu, Lehbib and Chen (2025), which also gives the inflation rate of the United Kingdom from 2017 to 2025.

**How the series is built:** the consumer price index follows a household basket, and the real consumption wage divides pay by it. Real GDP is that of England, rebuilt per sector. The Global Macro Database joins the price series of historians per country, which for these years are baskets in a few towns.

**What I did to it:** I indexed prices, pay, the real wage and output to 1815, the last year before the cold summer. The long inflation series is the Bank of England's up to 2016 and the Global Macro Database's from 2017, which differ by less than 0.1 percentage points in 2010 to 2016. The price levels of the three countries are compounded from the yearly inflation rates and set to 100 in 1815. For the comparison with 1846 I set 1815 and 1845 to 100, the last year before each failed harvest, and took two years before and five years after. The wheat prices, temperatures, quantities of foreign wheat and the deaths are quoted from the works linked in the text and are not in the datasets.

**Limits:** 1816 was also the first full year of peace, and the series cannot separate the harvest from the end of war spending. Import volumes cover all goods, not grain alone. The unemployment rate is a reconstruction. The German and French price series are rough, and Germany was a collection of states with very different outcomes: the 172% is one series, not a national average in the modern sense. With the average of 1805 to 1814 as the base instead of 1815, the real wage of 1817 is 3.7% below it instead of 12.2%.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John D. Post, "[The Last Great Subsistence Crisis in the Western World](https://www.cambridge.org/core/journals/journal-of-economic-history/article/abs/last-great-subsistence-crisis-in-the-western-world-by-john-d-post-baltimore-and-london-the-john-hopkins-university-press-1977-pp-xv-240-1295/6641C431F3ACBB9ECE95CB49F6B0CEC3){:target="_blank"}" (Johns Hopkins University Press, 1977; the link is the review in the Journal of Economic History), the standard history of 1816 and 1817 in Europe. Jürg Luterbacher and Christian Pfister, "[The year without a summer](https://doi.org/10.1038/ngeo2404){:target="_blank"}" (Nature Geoscience, 2015), on the weather and its consequences. Clive Oppenheimer, "[Climatic, environmental and human consequences of the largest known historic eruption: Tambora volcano (Indonesia) 1815](https://doi.org/10.1191/0309133303pp379ra){:target="_blank"}" (Progress in Physical Geography, 2003), on the eruption. Janet Hartley, "[Veterans and empire](https://researchonline.lse.ac.uk/id/eprint/114461/1/Hartley_14_31.pdf){:target="_blank"}" (Journal of the Society for Army Historical Research, 2022), on the demobilisation after 1815.

{% include ft-charts-script.html %}

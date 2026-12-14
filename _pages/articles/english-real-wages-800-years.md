---
title: "Real Wages in England: 600 Years Flat, Then 13 Times Higher"
seo_title: "History of Real Wages in England, 1209 to 2016"
date: 2027-08-31 15:00:00 +0200
last_modified_at: 2027-08-31
permalink: /articles/english-real-wages-800-years
excerpt: "In the seventeenth century a day of work in England bought what it had bought in the thirteenth. Between 1800 to 1809 and 2007 to 2016 the real wage then rose 13.2 times."
description: "The history of real wages in England from 1209 to 2016: no gain between the thirteenth and seventeenth century, then 13.2 times higher after 1800, at 1.25% a year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A yearly rise in real pay is the exception in the Bank of England's eight centuries of English wages. For most of them more output meant more hours of work and the same pay for a day."
key_points:
  - "The real wage in England averaged 99.8 in the seventeenth century against 100 in the thirteenth, and the nineteenth century (179) stayed below the fifteenth (182)."
  - "Between 1800 to 1809 and 2007 to 2016 it rose 13.2 times, which is 1.25% a year, while the working week fell from 66.4 to 31.9 hours."
  - "The dataset ends in 2016 with the real wage 4.2% below its high of 2007, and it only got back above that high in 2021, after 13 years."
cover:
  image: /assets/images/articles/english-real-wages-800-years/cover.jpg
  alt: "Labourers in shirtsleeves dig up a sunlit street in Victorian London with shovels, surrounded by passers-by, children, a flower seller and two gentlemen who stand watching."
  credit: "Ford Madox Brown, Work, 1852 to 1865, Manchester Art Gallery, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Ford_Madox_Brown_-_Work_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Ford Madox Brown"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the seventeenth century a day of work in England bought what it had bought in the thirteenth. With the average real wage of 1209 to 1299 at 100, the years 1600 to 1699 averaged 99.8, so four hundred years had passed without any gain for people who lived off their pay.

When did work start to pay more? It did so only after 1800. Between 1800 to 1809 and 2007 to 2016 the real wage rose 13.2 times, which is 1.25% a year, and in those last ten years it stood at 18 times its level of the thirteenth century. A yearly rise in real pay is easy to take as the normal state of an economy. Here it only shows up in the last two of eight centuries, because before 1800 a gain in pay was lost again once the population grew, and more output came from more hours of work. I follow the history of real wages in England with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", from 1209 to 2016.

## Six Centuries Without a Gain, Then 13.2 Times

The real consumption wage is what a worker earned divided by the price of a household's basket, so it says what the pay of a day could buy. Over six centuries it went up once and came down again. The first tab has all 808 years on a logarithmic scale, the second the years to 1850, and the third the average of each century:

{% capture code_wage %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

wage = economics.get_millennium_of_macroeconomic_data(series="Real consumption wages")
wage.index = wage.index.astype(str)
wage = wage["Real consumption wages"].loc["1209":"2016"]

# as an index with the average of 1209 to 1299 at 100
wage = wage / wage.loc["1209":"1299"].mean() * 100

# the average of each century, and the last ten years against the first ten after 1800
centuries = {
    f"{start} to {end}": wage.loc[str(start) : str(end)].mean()
    for start, end in [(1209, 1299), (1300, 1399), (1400, 1499), (1500, 1599), (1600, 1699), (1700, 1799), (1800, 1899), (1900, 1999), (2000, 2016)]
}
multiple = wage.loc["2007":"2016"].mean() / wage.loc["1800":"1809"].mean()
yearly_rate = multiple ** (1 / 207) - 1

# the highest year before 1800, and the first year from which the wage stayed above it
highest = wage.loc[:"1800"].idxmax()
passed_for_good = [year for year in wage.loc["1800":].index if (wage.loc[year:] > wage.loc[highest]).all()][0]
```
{% endcapture %}
{% include ft-chart.html id="ew-wage" src="/assets/data/article-charts.json" label="Real consumption wages in England from 1209 to 2016, yearly and as the average of each century" code=code_wage mcp="How did real consumption wages in England change from 1209 to 2016 in the Bank of England's millennium of macroeconomic data, as an index with the average of 1209 to 1299 at 100, and what was the average of each century?" %}

The one rise before 1800 followed the plague of 1348 to 1351, the years in which [the Black Death made labour scarce and doubled English real wages](/articles/black-death-economic-effects). The fifteenth century averaged 182 and the best single year, 1464, reached 226. Then the population came back and prices rose faster than pay for a century and a half, until the wage of the seventeenth century was that of the thirteenth again.

**Between 1800 to 1809 and 2007 to 2016 the real wage went from 137 to 1,804, which is 13.2 times.** The start was slow, as the nineteenth century as a whole averaged 179, just under the fifteenth, and the 1870s were the first decade above it. The wage of 1464 was passed for good in 1882, more than four centuries later.

Thomas Malthus described the first six centuries in 1798, in his essay on the principle of population. In his account higher pay let more children survive, the extra hands pushed pay down again, and so the living standard of working people could not rise for long. The data fits him well up to the year he wrote it down, but not for long after that.

## Pay Rose 863 Times After 1800 and Prices 65 Times

A real wage has two parts, the pay in money and the price of the basket. Splitting it shows how different the two periods were. Earnings per head and consumer prices on a logarithmic scale, up to 1809 on the first tab and from 1800 on the second:

{% capture code_pay %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["Earnings per head", "Consumer price index"])
data.index = data.index.astype(str)
data = data.loc["1209":"2016"]

# up to 1809, as an index with the average of 1209 to 1299 at 100
before = data / data.loc["1209":"1299"].mean() * 100
before = before.loc[:"1809"]
by_1800s = before.loc["1800":"1809"].mean() / 100

# from 1800, as an index with the average of 1800 to 1809 at 100
after = data.loc["1800":] / data.loc["1800":"1809"].mean() * 100
by_2010s = after.loc["2007":"2016"].mean() / 100
```
{% endcapture %}
{% include ft-chart.html id="ew-pay-prices" src="/assets/data/article-charts.json" label="Earnings per head and consumer prices in England, 1209 to 1809 and 1800 to 2016" code=code_pay mcp="Using the Bank of England's millennium of macroeconomic data, how did earnings per head and the consumer price index of England change from 1209 to 1809 compared with their average of 1209 to 1299, and from 1800 to 2016 compared with their average of 1800 to 1809?" %}

Up to 1800 the two lines stay close together. By 1800 to 1809 earnings stood at 17.2 times their average of the thirteenth century and prices at 12.1 times, and most of both came from the long inflation of the sixteenth century and the wars with France. Whoever was paid more in those centuries also paid more for bread within a generation or two.

**Between 1800 to 1809 and 2007 to 2016 earnings per head rose 863 times and consumer prices 65 times.** Nearly all of that inflation came in the twentieth century, as prices in the 1890s were a quarter below those of 1800 to 1809. The difference with the centuries before is that pay kept ahead of prices in almost every decade, whether prices fell or rose.

## The Working Week Went From 31 Hours to 66

Pay for a day says little about a year's income when the number of days changes, and it changed a lot. The dataset has an estimate of the hours worked in an average week, which starts in 1260:

{% capture code_hours %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

hours = economics.get_millennium_of_macroeconomic_data(series="Average weekly hours worked")
hours.index = hours.index.astype(str)
hours = hours["Average weekly hours worked"].loc["1260":"2016"]

late_medieval = hours.loc["1450":"1499"].mean()
after_1800 = hours.loc["1800":"1809"].mean()
last_ten_years = hours.loc["2007":"2016"].mean()

# the years with a working week of more than 60 hours
above_60 = hours[hours > 60].index[[0, -1]]
```
{% endcapture %}
{% include ft-chart.html id="ew-hours" src="/assets/data/article-charts.json" label="Average weekly hours worked in England, 1260 to 2016" code=code_hours mcp="How many hours a week did people work on average in England from 1260 to 2016, according to the Bank of England's millennium of macroeconomic data?" %}

At the end of the thirteenth century the average week had 45 hours of work. After the Black Death it fell to 23.9 hours in 1374, the lowest of the series. My reading is that labourers who were paid twice as much for a day chose to work fewer days, and the many holy days of the church calendar gave them the room for it.

**Between 1450 to 1499 and 1800 to 1809 the working week went from 30.8 to 66.4 hours, more than double.** It stayed above 60 hours from 1785 to 1871. So the worker of 1800 was paid about a third more for a day than in the thirteenth century, and had to work far more days and longer days for it. Jan de Vries called this the industrious revolution. In his account households gave up free time and work for their own use to earn money, because there was more to buy with it.

After 1830 the direction turned. The week came under 40 hours in 1961 and averaged 31.9 hours between 2007 and 2016, close to where it had been in the fifteenth century, with a real wage about ten times as high.

## Output per Head Doubled While the Day Wage Fell

The hours explain something that looks odd at first, which is that the economy did grow before 1800. Real GDP per head, the output of the country divided by its population, next to the real wage, both with the average of 1270 to 1299 at 100:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real GDP of England at market prices", "Population (England)", "Real consumption wages", "Average weekly hours worked"]
)
data.index = data.index.astype(str)
data = data[[column for column in data.columns if "growth rate" not in column]]
data["Real GDP per head"] = data["Real GDP of England at market prices"] / data["Population (England)"]

# as an index with the average of 1270 to 1299 at 100
index = data[["Real GDP per head", "Real consumption wages"]].loc["1270":"2016"]
index = index / index.loc["1270":"1299"].mean() * 100

# from the second half of the fifteenth century to the first years of the nineteenth
change = index.loc["1800":"1809"].mean() / index.loc["1450":"1499"].mean()
hours = data["Average weekly hours worked"]
change_in_hours = hours.loc["1800":"1809"].mean() / hours.loc["1450":"1499"].mean()

# from the 1790s to the 1840s
pause = index.loc["1840":"1849"].mean() / index.loc["1790":"1799"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ew-output" src="/assets/data/article-charts.json" label="Real GDP per head and real consumption wages in England, 1270 to 2016" code=code_output mcp="Using the Bank of England's millennium of macroeconomic data, how did the real GDP of England divided by the population of England and real consumption wages change from 1270 to 2016, each compared with its average of 1270 to 1299?" %}

**Between 1450 to 1499 and 1800 to 1809 real GDP per head rose 2.1 times, from 145 to 305, while the real wage fell 26%.**

The working week grew 2.2 times over the same years, about as much as output. People produced twice as much per head by working twice as many hours, and the pay for one of those days bought a quarter less.

The first decades of industry did little to change that. Between the 1790s and the 1840s output per head rose 30% and the real wage 15%. The economic historian Robert Allen named this gap Engels' pause, after Friedrich Engels, who described the workers of Manchester in 1845. In Allen's account the gains of those decades went to profits, which paid for the factories.

Only after that did pay and output rise together. Between 1800 to 1809 and 2007 to 2016 real GDP per head rose 12.0 times and the real wage 13.2 times, with the working week halved. In these two centuries output per hour went up, where before 1800 only the number of hours had.

## Then and Now: 13 Years Below the High of 2007

The dataset ends with a period in which the old pattern came back for a while. The real wage reached its highest value in 2007. Earnings per head and consumer prices from 2000 to 2016, with 2007 at 100, the real wage next to output per head on the second tab, and the real wage up to 2025 on the third:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Earnings per head", "Consumer price index", "Real consumption wages", "Real GDP of England at market prices", "Population (England)"]
)
data.index = data.index.astype(str)
data = data[[column for column in data.columns if "growth rate" not in column]]
data["Real GDP per head"] = data["Real GDP of England at market prices"] / data["Population (England)"]
data = data.drop(columns=["Real GDP of England at market prices", "Population (England)"])

# how long the real wage stayed below an earlier high, from 1830
wage = data["Real consumption wages"].loc["1830":"2016"]
below_high = wage < wage.cummax()
spells = below_high.groupby((~below_high).cumsum()).sum().sort_values(ascending=False).head(3)

# as an index with 2007 at 100
data = data / data.loc["2007"] * 100
data = data.loc["2000":"2016"]

# after 2016, average weekly earnings divided by consumer prices, up to 2025
earnings = economics.get_average_weekly_earnings(countries="United Kingdom", period="yearly")["United Kingdom"]
prices = economics.get_consumer_price_index(countries="United Kingdom", period="yearly")["United Kingdom"]
earnings.index, prices.index = earnings.index.astype(str), prices.index.astype(str)
ratio = earnings / prices
wage = pd.concat([wage, wage.loc["2016"] * ratio.loc["2017":"2025"] / ratio.loc["2016"]])

# the longest spells below an earlier high again, now up to 2025, and the index with 2007 at 100
below_high = wage < wage.cummax()
spells_to_2025 = below_high.groupby((~below_high).cumsum()).sum().sort_values(ascending=False).head(3)
wage_to_2025 = wage.loc["2000":] / wage.loc["2007"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ew-then-now" src="/assets/data/article-charts.json" label="Earnings per head, consumer prices and real GDP per head in the United Kingdom, 2000 to 2016, and real wages from 2000 to 2025" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, how did earnings per head, the consumer price index and real consumption wages of the United Kingdom change from 2000 to 2016, as an index with 2007 at 100, and how did average weekly earnings divided by the consumer price index of the United Kingdom develop from 2016 to 2025?" %}

Between 2007 and 2016 earnings per head rose 18.0% and consumer prices 23.1%. The real wage was at its lowest in 2014, 8.0% below 2007, and the data ends in 2016 with a gap of 4.2%.

**By 2016 that made nine years below an earlier high, as long as the spell of 1922 to 1930, the longest since 1830.** The low of the 1920s was 8.2% below the high before it, almost the same number. Output per head recovered sooner: it was back at its level of 2007 in 2014 and 2.6% above it in 2016, with a working week that was the same 32 hours in both years.

The real wage only got back above its level of 2007 in 2021, after 13 years, the longest spell below an earlier high since 1830. It fell under that level again in 2022, and in 2025 it was 2.8% above 2007.

Set against 800 years, 13 years is short, and a fall of 8% is small next to the halving between the fifteenth and the seventeenth century. The long series does show how unusual the two centuries in between were. A real wage that rises 1.25% a year doubles in 56 years, and nothing in the six centuries before 1800 comes near that. For anyone who has to assume a rate of real wage growth for decades ahead, in a pension or a valuation, the series to look at are output per hour and the split between pay and profits. Engels' pause and the years after 2007 both show that output can grow for years without pay following.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1): real consumption wages, earnings per head and consumer prices from 1209 to 2016, average weekly hours worked from 1260 and the real GDP and population of England from 1270. For 2017 to 2025, average weekly earnings of Great Britain (total pay, series KAB9) from the Office for National Statistics and the yearly consumer price index of the United Kingdom from the Global Macro Database.

**How the series is built:** the real consumption wage is earnings per head divided by the consumer price index, which follows a basket of food, fuel and clothing. For the centuries before official statistics the earnings are the day wages of labourers and craftsmen, and the hours are a reconstruction. After 2016 the real wage moves with average weekly earnings divided by consumer prices, starting from the dataset's value of 2016. Real GDP is rebuilt per sector from manorial, tithe, trade and probate records before 1700, and the population is interpolated between benchmark years before 1541.

**What I did to it:** I indexed wages, earnings and prices to their average of 1209 to 1299, and output per head to 1270 to 1299 because real GDP starts in 1270. I compared averages of ten, fifty or a hundred years, because single years move with the harvest. The 13.2 times is the average of 2007 to 2016 divided by that of 1800 to 1809, and the 1.25% a year spreads it over 207 years. Real GDP per head is the real GDP of England divided by the population of England. The yearly earnings are the average of the twelve months. For the last section I set 2007 to 100 and counted, from 1830, the years in which the real wage was below an earlier high.

**Limits:** everything before the nineteenth century is a reconstruction. The wage is that of men paid by the day and says nothing certain about the income of a household, which also depended on the number of days worked and on the work of women and children. The hours series moves between a small number of estimates. With the average of 1820 to 1829 as the start, after the wars with France, the real wage to 2007 to 2016 rose 12.5 times. The last section follows the dataset's earnings and prices for the United Kingdom and its output per head for England.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gregory Clark, "[The Condition of the Working Class in England, 1209-2004](https://ideas.repec.org/a/ucp/jpolec/v113y2005i6p1307-1340.html){:target="_blank"}" (Journal of Political Economy, 2005), a real wage series for building workers over the same eight centuries. Jane Humphries and Jacob Weisdorf, "[Unreal Wages? Real Income and Economic Growth in England, 1260-1850](https://ideas.repec.org/a/oup/econjl/v129y2019i623p2867-2887..html){:target="_blank"}" (The Economic Journal, 2019), who use workers paid by the year and find that day wages overstate medieval incomes and understate those of the Industrial Revolution. Jan de Vries, "[The Industrial Revolution and the Industrious Revolution](https://ideas.repec.org/a/cup/jechis/v54y1994i02p249-270_01.html){:target="_blank"}" (Journal of Economic History, 1994). Robert Allen, "[Engels' pause: Technical change, capital accumulation, and inequality in the British industrial revolution](https://ideas.repec.org/a/eee/exehis/v46y2009i4p418-435.html){:target="_blank"}" (Explorations in Economic History, 2009).

{% include ft-charts-script.html %}

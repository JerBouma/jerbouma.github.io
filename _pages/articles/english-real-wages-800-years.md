---
title: "Real Wages in England: 600 Years Flat, Then 13 Times Higher"
seo_title: "History of Real Wages in England, 1209 to 2016"
date: 2028-05-30 15:00:00 +0200
last_modified_at: 2027-08-31
permalink: /articles/english-real-wages-800-years
excerpt: "For six hundred years a day of work in England bought about the same food, fuel and clothing. Then, around 1800, pay slowly began to pull away from prices."
description: "The history of real wages in England from 1209 to 2016: no gain between the thirteenth and seventeenth centuries, then 13.2 times higher after 1800, at 1.25% a year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For most of the last eight centuries a day of work in England bought about as much as it had for earlier generations. The change came late, and the first generations to see it worked longer days for it."
cover:
  image: /assets/images/articles/english-real-wages-800-years/cover.jpg
  alt: "Labourers in shirtsleeves dig up a sunlit street in Victorian London with shovels, surrounded by passers-by, children, a flower seller and two gentlemen who stand watching."
  credit: "Ford Madox Brown, Work, 1852 to 1865, Manchester Art Gallery, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Ford_Madox_Brown_-_Work_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Ford Madox Brown"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1315 and again in 1316 the summers were so wet that the harvests of northern Europe failed. Bread cost so much in England that a day of work bought about half of what it had bought in an ordinary year of the century before, the lowest point in eight centuries of wages that the Bank of England has put together.[^boe] Most people then lived off the land or off a day wage, and what that wage bought depended on the harvest and on how many other hands were looking for work.

For five hundred years after that, little changed. A labourer of the seventeenth century could buy about what one in the thirteenth could, and when the wage did rise, it fell back again within a few generations. Then, some time around 1800, pay started to pull away from prices and kept doing so for two centuries. The Bank's data also has prices, hours of work and output, and together they show why it took so long and what working people gave up before it happened.

## The Plague Gave Workers Their Only Rise

The real consumption wage is the pay of a worker divided by the price of a household's basket of food, fuel and clothing, so it says what the pay of a day could buy. For centuries it moved up and down with the harvests, and only once before 1800 did it rise for any length of time:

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

**The one large rise before 1800 came after the Black Death, when labour suddenly ran short.**

The plague reached England in 1348 and killed somewhere between a third and half of its people within a few years. The workers who survived could ask for more, and [the Black Death made labour scarce and roughly doubled English real wages](/articles/black-death-economic-effects). For a labourer, the fifteenth century was the best time before the modern age. Then the population recovered, and over the sixteenth century the gain was lost again. The best years of the fifteenth century were only passed for good in the 1880s.

## Malthus Explained Why Every Gain Was Lost

Thomas Malthus, an English clergyman, published his essay on the principle of population in 1798, and it explained this pattern in a way many of his readers found grim.[^malthus] Higher pay let families marry earlier and let more of their children survive, the extra hands then competed for the same land and work, and pay fell back. In his view the living standard of working people could not rise for long. A real wage has two sides, the pay in money and the price of what it buys, and for six centuries those two stayed close together:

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

**Whoever was paid more before 1800 soon paid more for bread as well.**

Most of the price rise before 1800 came in two long bursts, the inflation of the sixteenth century and the years of war with France at the end of the eighteenth. After 1800 the two lines part. Prices fell for much of the nineteenth century and rose fastest in the twentieth, but pay kept ahead of them in almost every decade, whether prices fell or rose. Over those two centuries pay rose more than 800-fold and prices about 65-fold. Malthus had described the old world very well, just as it was coming to an end.

## Families Worked Longer to Buy More

A day wage says little about a year's income when the number of days people work changes, and in England it changed a great deal. In the century after the plague people worked far fewer hours, and in the three centuries after that, far more:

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

**By 1800 the average working week was more than twice as long as in the late fifteenth century.**

My reading of the short weeks after the plague is that labourers who earned twice as much for a day chose to work fewer days, and the many holy days of the church calendar gave them room for it, although the data only shows the hours. The Dutch historian Jan de Vries called what came later the industrious revolution. In his account households spent less time resting and making things for their own use, and more time earning money, because there was more to buy with it.[^devries] So the worker of 1800 earned about a third more for a day than one in the thirteenth century, and worked many more and longer days to get it.

After 1830 the direction turned. Factory laws, first for children and women, and later the unions, shortened the working day, and by the 2010s the average week was back near where it had been in the fifteenth century, with a day's pay that bought many times as much.

## The First Factories Paid Their Owners First

The economy did grow before 1800, and its output per head, the output of the country divided by its population, rose for centuries before the wage did:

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

**Between the late fifteenth century and 1800 output per head doubled, and a day of work came to buy a quarter less.**

Over the same years the working week more than doubled, about as much as output per head, so the extra output came from more hours of work. The first decades of industry did not change this at once. While the cotton mills of Lancashire grew, between the 1790s and the 1840s, output per head rose about twice as fast as the real wage. Friedrich Engels, the son of a German mill owner, worked in his father's firm in Manchester, and in 1845 he described the crowded streets and cellars where its workers lived.[^engels] The economic historian Robert Allen later called this gap 'Engels' pause'. In Allen's account the gains of those decades went to profits, which paid for more factories and machines.[^allen]

Only from the middle of the century did pay and output rise together, and over the two centuries after 1800 both became about twelve to thirteen times as large, while the working week was halved. What grew now was the output of an hour of work, whereas before 1800 output had mostly grown because people worked more hours.

## Then and Now: Thirteen Years Below the High of 2007

The real wage reached the highest level in the dataset in 2007, just before the financial crisis hit the banks. After it, prices ran ahead of pay for years:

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

**The real wage stayed below its level of 2007 for thirteen years, until 2021, the longest such wait since at least 1830.**

Output per head was back at its old level years earlier, with the same working week, so for a while the gains of the economy did not reach pay, much as in Engels' pause. The recovery of the wage did not last long. In 2022, when energy prices rose sharply after Russia's invasion of Ukraine, prices ran ahead of pay again and the real wage dropped back below 2007. In 2025 it was about 3% above that level.

Set against 800 years, thirteen years is short, and the dip was small next to the near halving between the fifteenth and the seventeenth century. The long series does show how unusual the two centuries after 1800 were: a real wage that grows about 1.25% a year doubles in a little over half a century, and nothing in the six centuries before comes near that. For anyone who has to assume real wage growth for decades ahead, in a pension or a valuation, I would look at output per hour and at the split between pay and profits, since both the 1840s and the years after 2007 show that output can grow for years without pay following.

[^boe]: [Bank of England, A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}
[^malthus]: [Thomas Malthus, An Essay on the Principle of Population (1798)](https://www.gutenberg.org/ebooks/4239){:target="_blank"}
[^devries]: [Jan de Vries, The Industrial Revolution and the Industrious Revolution](https://ideas.repec.org/a/cup/jechis/v54y1994i02p249-270_01.html){:target="_blank"}
[^engels]: [Friedrich Engels, The Condition of the Working Class in England (1845)](https://www.marxists.org/archive/marx/works/1845/condition-working-class/ch04.htm){:target="_blank"}
[^allen]: [Robert Allen, Engels' pause](https://ideas.repec.org/a/eee/exehis/v46y2009i4p418-435.html){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1): real consumption wages, earnings per head and consumer prices from 1209 to 2016, average weekly hours worked from 1260 and the real GDP and population of England from 1270. For 2017 to 2025, average weekly earnings of Great Britain (total pay, series KAB9) from the Office for National Statistics and the yearly consumer price index of the United Kingdom from the Global Macro Database.

**How the series is built:** the real consumption wage is earnings per head divided by the consumer price index, which follows a basket of food, fuel and clothing. For the centuries before official statistics the earnings are the day wages of labourers and craftsmen, and the hours are a reconstruction. After 2016 the real wage moves with average weekly earnings divided by consumer prices, starting from the dataset's value of 2016. Real GDP is rebuilt per sector from manorial, tithe, trade and probate records before 1700, and the population is interpolated between benchmark years before 1541.

**What I did to it:** I indexed wages, earnings and prices to their average of 1209 to 1299, and output per head to 1270 to 1299 because real GDP starts in 1270. I compared averages of ten, fifty or a hundred years, because single years move with the harvest. The 13.2 times is the average of 2007 to 2016 divided by that of 1800 to 1809, and the 1.25% a year spreads it over 207 years. Real GDP per head is the real GDP of England divided by the population of England. The yearly earnings are the average of the twelve months. For the last section I set 2007 to 100 and counted, from 1830, the years in which the real wage was below an earlier high.

**Limits:** everything before the nineteenth century is a reconstruction. The wage is that of men paid by the day and says nothing certain about the income of a household, which also depended on the number of days worked and on the work of women and children. The hours series moves between a small number of estimates. With the average of 1820 to 1829 as the start, after the wars with France, the real wage to 2007 to 2016 rose 12.5 times. The last section follows the dataset's earnings and prices for the United Kingdom and its output per head for England.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gregory Clark, "[The Condition of the Working Class in England, 1209-2004](https://ideas.repec.org/a/ucp/jpolec/v113y2005i6p1307-1340.html){:target="_blank"}" (Journal of Political Economy, 2005), a real wage series for building workers over the same eight centuries. Jane Humphries and Jacob Weisdorf, "[Unreal Wages? Real Income and Economic Growth in England, 1260-1850](https://ideas.repec.org/a/oup/econjl/v129y2019i623p2867-2887..html){:target="_blank"}" (The Economic Journal, 2019), who use workers paid by the year and find that day wages overstate medieval incomes and understate those of the Industrial Revolution. Jan de Vries, "[The Industrial Revolution and the Industrious Revolution](https://ideas.repec.org/a/cup/jechis/v54y1994i02p249-270_01.html){:target="_blank"}" (Journal of Economic History, 1994). Robert Allen, "[Engels' pause: Technical change, capital accumulation, and inequality in the British industrial revolution](https://ideas.repec.org/a/eee/exehis/v46y2009i4p418-435.html){:target="_blank"}" (Explorations in Economic History, 2009).

{% include ft-charts-script.html %}

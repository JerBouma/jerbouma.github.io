---
title: "The Great Famine of 1315 to 1317: What It Cost England"
seo_title: "Great Famine of 1315: Causes and Economic Effects"
date: 2027-01-19 15:00:00 +0100
last_modified_at: 2027-01-19
permalink: /articles/great-famine-1315
excerpt: "In the spring of 1315 it began to rain over England, and two harvests in a row were lost. Not even the king could count on finding bread."
description: "The Great Famine of 1315 to 1317 in England: its causes and what it cost. Prices rose 41.6% in 1316, real wages fell by a third and output dropped 15.2% in two years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Seven centuries ago two wet summers were enough to bring a whole country to hunger. The bad weather passed, but the trouble it caused went on for years."
cover:
  image: /assets/images/articles/great-famine-1315/cover.jpg
  alt: "Two barefoot men in tunics swing wooden flails at a bound sheaf of grain on the ground, in the margin of a fourteenth-century English manuscript."
  credit: "Two men threshing a sheaf, Luttrell Psalter, c. 1325 to 1335, British Library Add MS 42130, f. 74v, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Two_men_threshing_sheaf_-_Luttrell_Psalter_(c.1325-1335),_f.74v_-_BL_Add_MS_42130.jpg"
  position: "50% 55%"
  creator: "Unknown illuminator, British Library"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the summer of 1315 King Edward II stopped at St Albans, north of London, and his household needed bread. According to [a chronicler at the abbey there](https://sourcebooks.web.fordham.edu/source/famin1315a.asp){:target="_blank"}, there was hardly any for sale. It had been raining since May, the grain in the fields would not ripen, and if the king's own table was hard to fill, everyone else's was a good deal harder.

England was a country of farmers at the time, with more than four and a half million people who ate mostly what the last harvest had brought in. Things were not going well before the rain either. The year before, the king had lost the battle of [Bannockburn](https://www.nts.org.uk/visit/places/bannockburn){:target="_blank"} against the Scots, whose raids went on to [wreck much of the north](https://pureadmin.qub.ac.uk/ws/files/1641202/4_Famines_a_pestilence.pdf){:target="_blank"}. What happens to such a country when the harvest fails, and then fails again?

## It Rained From May Until the Autumn

The chronicler, a monk called John of Trokelowe, describes grain so wet that it had to be dried in pots before anyone could bake with it. The bread it gave had so little in it that people were hungry again shortly after eating. The rest of the food went the same way. There was no affordable fodder for the pigs, and salt, which people needed to preserve their meat, cost more than anyone could remember.

One bad harvest was something people knew how to get through. The one of 1316 was worse, though, and by then many had little left to fall back on. Consumer prices in England, which mostly meant the price of grain:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price inflation", "Consumer price index"]
)
inflation = data["Consumer price inflation"].loc["1300":"2016"]

# the first tab: the famine years
famine = inflation.loc["1300":"1330"]

# the price level as an index with the average of 1300 to 1314 at 100
prices = data["Consumer price index"]
prices = prices / prices.loc["1300":"1314"].mean() * 100
prices = prices.loc["1300":"1330"]

# the highest yearly rates of the whole series
highest = data["Consumer price inflation"].sort_values(ascending=False).head(5)
```
{% endcapture %}
{% include ft-chart.html id="gf-prices" src="/assets/data/article-charts.json" label="Consumer price inflation in England, 1300 to 1330 and 1300 to 2016, and the consumer price index, 1300 to 1330" code=code_prices mcp="What was consumer price inflation in England in each year from 1300 to 2016 according to the Bank of England's millennium of macroeconomic data, which years had the highest inflation, and what was its average from 1946 to 2016?" %}

**Within two years the things a household bought cost about half as much again.**

Wheat itself went up far more. Thorold Rogers, who worked through the accounts of the manors in the 1860s, found that it cost almost three times as much in the famine years as it had shortly before. The historian William Chester Jordan describes the same weather and the same hunger all over northern Europe.

England had many more bad harvests after this one, and for centuries a year of sharply rising prices was often followed by one in which they came down again. After the Second World War that stopped. Prices rose every single year, though never by as much as in 1316. In 2016, the last year of the dataset, they went up by 0.7%.

## The King Tried to Forbid High Prices

Food was already getting more expensive before the rain came, and in March 1315 the crown set maximum prices for oxen, cows, sheep, poultry and eggs. It went the way such rules often go: traders [would not sell](https://edwardthesecond.blogspot.com/2009/01/great-famine-1315-to-1317.html){:target="_blank"} at the official price, and there was less on the market than before. A chronicler in Bridlington thought the whole idea was against reason, since it was God who decided whether the land was fertile. Early in 1316 the parliament at Lincoln withdrew the rules.

**Next to that, the government did much of what a modern one would try.** It [encouraged imports of grain, banned exports and limited what could be used to brew beer](https://ehs.org.uk/article/royal-paternalism-and-the-moral-economy-in-the-reign-of-edward-ii-the-response-to-the-great-famine/){:target="_blank"}, and it asked the bishops to persuade people who were hoarding grain to sell whatever their own family did not need. The historian Buchanan Sharp, who studied these measures, finds no older evidence of a government trying to fight a famine, and says it is unclear whether it helped much. Grain had to come from somewhere, and the countries across the sea had stood in the same rain.

## A Day's Work Bought Less and Less Food

For anyone who worked for a wage, what mattered was how much food a day of work could buy. That is what the real wage measures, the pay of a labourer divided by the price of what he buys:

{% capture code_wages %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real consumption wages", "Earnings per head", "Consumer price index"]
)

# the lowest real wages of the whole series, 1209 to 2016
lowest = data["Real consumption wages"].sort_values().head(5)

# as an index with the average of 1300 to 1314 at 100
data = data / data.loc["1300":"1314"].mean() * 100
data = data.loc["1300":"1330"]
```
{% endcapture %}
{% include ft-chart.html id="gf-wages" src="/assets/data/article-charts.json" label="Real consumption wages, earnings per head and consumer prices in England, 1300 to 1330" code=code_wages mcp="Using the Bank of England's millennium of macroeconomic data, how did real consumption wages, earnings per head and the consumer price index of England change between 1300 and 1330, and in which year of the whole series was the real consumption wage lowest?" %}

**In 1316 a day's pay bought about a third less than two years before, the least in eight centuries of data.**

Pay itself hardly moved. With so many people looking for work at the same time, an employer had little reason to offer more. A labourer already spent most of his money on bread and ale, so there was not much else to save on, and these figures only count those who still had work.

The records show what people did next. All over the country, smallholders [sold small pieces of land](https://pureadmin.qub.ac.uk/ws/files/1641202/4_Famines_a_pestilence.pdf){:target="_blank"} to pay their debts and buy food, which helped for a while and left them with less to live on afterwards. Theft went up as well. Trokelowe writes that horse meat became precious and that plump dogs were stolen. He also passes on reports of people who ate their own children, which nobody can check.

The harvest of 1318 was finally a good one. Bread became cheap again, and by the next year a day's work bought more than it had before the rain.

## Just as It Got Better, the Cattle Died

By then grain was growing again and the output of the country, most of which came from the land, was nearly back to where it had been. Then, in 1319, a disease reached the English cattle:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real GDP of England at market prices", "Population (England)"]
)
data["Real GDP per head"] = data["Real GDP of England at market prices"] / data["Population (England)"]
data = data[["Real GDP of England at market prices", "Real GDP per head"]]

# as an index with the average of 1300 to 1314 at 100
data = data / data.loc["1300":"1314"].mean() * 100
data = data.loc["1300":"1330"]
```
{% endcapture %}
{% include ft-chart.html id="gf-output" src="/assets/data/article-charts.json" label="Real GDP and real GDP per head of England, 1300 to 1330" code=code_output mcp="How did real GDP of England and real GDP divided by the population of England change from 1300 to 1330 in the Bank of England's millennium of macroeconomic data, compared to the average of 1300 to 1314?" %}

**The historian Philip Slavin estimates that it [killed about six in ten](https://storre.stir.ac.uk/handle/1893/30401){:target="_blank"} of the cattle and oxen in England and Wales.**

Next to the milk and the meat, this took away the animals that pulled the ploughs. A farmer who had come through the famine with his land and his seed could still be left with no way to work his fields. And in 1321, after a hard winter and a late spring, the harvest failed once more. Output fell by as much in that one year as it had in the two famine years together.

So while the famine is usually dated from 1315 to 1317, people at the time lived through some seven years of one setback after another. The economy stayed about a tenth smaller for the rest of the decade, mostly because there were fewer people left to work in it.

## Nobody Counted the Dead

How many people died is the least certain part of this story. There was no census and no register of deaths, so historians depend on the manors that kept good records of their tenants. On some of them, such as Halesowen in the Midlands, [10% to 15% of the people](https://pureadmin.qub.ac.uk/ws/files/1641202/4_Famines_a_pestilence.pdf){:target="_blank"} were gone after the famine, with the poorest hit hardest. The estimate for the whole country:

{% capture code_population %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

population = economics.get_millennium_of_macroeconomic_data(series="Population (England)")
population = population.loc["1290":"1348"] / 1000  # in millions
```
{% endcapture %}
{% include ft-chart.html id="gf-population" src="/assets/data/article-charts.json" label="Population of England, 1290 to 1348" code=code_population mcp="How did the population of England change between 1290 and 1348, according to the Bank of England's millennium of macroeconomic data?" %}

**By 1325 England had lost about one in eight of its people.**

Most of them will not have starved in the literal sense. In a famine, people who are weak from hunger usually die of the diseases that come with it, and the old and the very young go first.

It took until the 1340s before the country had as many people as before the rain, and in 1348 the plague arrived. The two disasters worked out very differently for those who survived them. After the Black Death workers were so scarce that [their real wages doubled](/articles/black-death-economic-effects) over the following century. The famine brought them nothing like that. It took fewer lives, spread over more years, and it left the survivors short of oxen and seed.

## Then and Now: In 1800 the Harvest Failed and the Country Got Through

Almost five centuries later it happened again. The harvests of 1799 and 1800 were both poor, England was at war with France, and for a while [Russia put an embargo on British ships](https://gutenberg.org/cache/epub/16594/pg16594-images.html){:target="_blank"}. Both episodes, counted from the last year before prices took off:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price index", "Real consumption wages", "Real GDP of England at market prices"]
)
data.index = data.index.astype(str)


def years_around(series, year, before=2, after=5):
    # the series from two years before to five years after, with the year itself at 100
    window = series.loc[str(year - before) : str(year + after)]
    return pd.Series((window / series.loc[str(year)] * 100).values, index=range(-before, after + 1))


then_now = {
    name: pd.DataFrame({"From 1314": years_around(data[name], 1314), "From 1798": years_around(data[name], 1798)})
    for name in data.columns
}
```
{% endcapture %}
{% include ft-chart.html id="gf-then-now" src="/assets/data/article-charts.json" label="Consumer prices, real wages and real GDP of England around 1315 to 1316 and 1799 to 1800" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, compare the consumer price index, real consumption wages and real GDP of England from 1312 to 1319 with 1796 to 1803, each as an index with 1314 and 1798 at 100." %}

**The blow to households was about as heavy as in 1316, but this time there was no famine.**

Prices rose by more than half once again, and a day's pay lost almost a third of its value. The agricultural writer Arthur Young described a man near Bury [who could once buy his weekly wheat, malt, butter, cheese and tobacco for five shillings](https://gutenberg.org/cache/epub/16594/pg16594-images.html){:target="_blank"}. In 1801 he earned nine, received another six from his parish, and still could not pay for the same basket. Yet the economy kept growing, and according to the historian Bruce Campbell the [death rate rose only a little](https://pureadmin.qub.ac.uk/ws/files/1641202/4_Famines_a_pestilence.pdf){:target="_blank"}.

Those six shillings are a large part of the answer, I think. In 1315 the poor depended on the [charity of the church, which fell well short](https://pureadmin.qub.ac.uk/ws/files/1641202/4_Famines_a_pestilence.pdf){:target="_blank"}. By 1800 every parish had to support its poor by law, and in the years right after the crisis [about one in nine people](https://eh.net/encyclopedia/english-poor-laws/){:target="_blank"} in England and Wales received something. Next to that, there was grain to buy abroad, mostly from Germany and Denmark, and according to the price historian Thomas Tooke, Parliament guaranteed importers a minimum price. Farming had also become a smaller part of the economy, so a lost harvest no longer dragged everything else down with it. How much each of these counted is my reading, as the data only shows how it ended.

That is also why I would not judge a food crisis by the price of bread alone. The price says how bad the harvest was. Whether people go hungry also depends on what the poorest earn or are given, and on whether there is grain to bring in from elsewhere.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1290 to 1348 and 1796 to 1803 for England, with the full length of the inflation series (1210 to 2016) and the real wage series (1209 to 2016) for the rankings.

**How the series is built:** the consumer price index follows a basket of food, fuel and clothing, and the real consumption wage divides the day wage of labourers by it. Real GDP is rebuilt per sector from manorial, tithe and trade records. Population is estimated for benchmark years and interpolated between them.

**What I did to it:** I indexed prices, pay, the real wage and output to the average of 1300 to 1314, the fifteen years before the rain. Real GDP per head is real GDP divided by population. For the comparison with 1800 I set 1314 and 1798 to 100, the last year before prices rose, and took two years before and five years after. The wheat prices, the cattle losses and the mortality, wage and relief figures of 1800 and 1801 are quoted from the works named in the text and are not in the dataset.

**Limits:** all figures for the fourteenth century are reconstructions. The fall of the population is known for 1315 and 1325 only, so the deaths per year cannot be read from it, and real GDP per head carries the same uncertainty. The real wage is that of a labourer in work, which understates the loss of those who found none. The data covers England, while the famine hit all of northern Europe. With 1310 to 1314 as the base, which includes two expensive years, the real wage of 1316 is 29.5% below average instead of 34.8%.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** William Chester Jordan, "[The Great Famine: Northern Europe in the Early Fourteenth Century](https://press.princeton.edu/books/paperback/9780691058917/the-great-famine){:target="_blank"}" (Princeton University Press, 1996), the standard history of the famine. Ian Kershaw, "[The Great Famine and Agrarian Crisis in England 1315-1322](https://academic.oup.com/past/article-abstract/59/1/3/1459749){:target="_blank"}" (Past & Present, 1973), on the English manors and the years after 1317. Bruce Campbell, "[Four famines and a pestilence: harvest, price, and wage variations in England, 13th to 19th centuries](https://pureadmin.qub.ac.uk/ws/files/1641202/4_Famines_a_pestilence.pdf){:target="_blank"}" (2009), which compares 1315 to 1317 with 1800 to 1801. Philip Slavin, "[The Great Bovine Pestilence and its economic and environmental consequences in England and Wales, 1318-50](https://storre.stir.ac.uk/handle/1893/30401){:target="_blank"}" (Economic History Review, 2012), on the cattle disease.

{% include ft-charts-script.html %}

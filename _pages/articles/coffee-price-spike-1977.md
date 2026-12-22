---
title: "The 1977 Coffee Price Spike: One Frost, Six Times the Price"
seo_title: "The 1977 Coffee Price Spike Explained"
date: 2033-11-08 15:00:00 +0100
last_modified_at: 2033-11-08
permalink: /articles/coffee-price-spike-1977
excerpt: "One night of frost in southern Brazil in July 1975 made arabica coffee almost six times as expensive within two years. After inflation, it was the highest coffee price of any month from 1960 to 2025."
description: "The 1977 coffee price spike in data: how the black frost of July 1975 in Paraná sent arabica from $1.23 to $7.00 a kilogram, why it fell again and how 2021 compares."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the 1970s the state of Paraná grew about half of Brazil's coffee. Then came a winter night so cold that the trees froze where they stood, and coffee drinkers on the other side of the world paid for it."
cover:
  image: /assets/images/articles/coffee-price-spike-1977/cover.jpg
  alt: "A black and white photograph from around 1900 of a coffee harvest in São Paulo: women and children pick berries from tall coffee bushes onto cloths spread on the ground, a man carries a basket, and oxen wait on the right in front of hills covered with rows of coffee trees."
  credit: "São Paulo, Colheita de café, Guilherme Gaensly, around 1900, Museu Paulista da USP, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Guilherme_Gaensly_-_S%C3%A3o_Paulo_-_Colheita_de_Caf%C3%A9,_Acervo_do_Museu_Paulista_da_USP.jpg"
  position: "50% 50%"
  creator: "Guilherme Gaensly"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the morning of 18 July 1975 a young farmer in Cambé, in the north of the Brazilian state of Paraná, found a bull in his pasture shaking ice off its back.[^cna] People in Paraná came to call that night the *geada negra*, the black frost, after the colour of the coffee leaves the next morning. Paraná was the largest coffee state in Brazil at the time, and Brazil was the largest coffee grower in the world.

How far can one night of bad weather move the price of a crop that the whole world drinks? For coffee the answer was almost six times, in less than two years. After inflation the high of April 1977 was the most a kilogram of arabica cost in any month from 1960 to 2025, and it lasted only a few months. I follow the price through the World Bank's monthly commodity prices from 1960 to 2025.

## One Night Took Away a Whole Harvest

Paraná's coffee for 1975 had been picked just before the frost: about 10 million bags of 60 kilograms, close to half of Brazil's crop. The next year the state harvested 3,800 bags.[^cna] The farmers' federation counted 950 million dead coffee trees. Many farmers could not even cut the trees back to the stump to let them grow again, and a newly planted tree takes years before it carries a full crop. Prices moved within weeks, and kept rising as it became clear that the harvest of 1976 was lost as well:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the average price of each month in US dollars per kilogram
coffee = economics.get_commodity_prices(commodity=["Coffee Arabica", "Coffee Robusta"])
data = coffee.loc["1974-01":"1979-12"]

arabica_rise = coffee.loc["1977-04", "Coffee Arabica"] / coffee.loc["1975-06", "Coffee Arabica"]
robusta_rise = coffee.loc["1977-04", "Coffee Robusta"] / coffee.loc["1975-06", "Coffee Robusta"]
fall_to_july_1978 = coffee.loc["1978-07", "Coffee Arabica"] / coffee.loc["1977-04", "Coffee Arabica"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cf77-price" src="/assets/data/article-charts.json" label="Average price of arabica and robusta coffee of each month in US dollars per kilogram, January 1974 to December 1979" code=code_price mcp="What were the monthly prices of arabica and robusta coffee in US dollars per kilogram from January 1974 to December 1979 according to the World Bank Pink Sheet?" %}

**In less than two years arabica became almost six times as expensive.**

The frost hit arabica, the coffee grown in Brazil and Latin America. Robusta, a hardier coffee grown mostly in Africa and Asia, was not touched, and yet its price rose just as far. Roasters can blend more robusta into their coffee when arabica runs short, so once they started buying it in place of Brazilian beans, the shortage of one kind of coffee became a shortage of both.

## Shoppers Were Asked to Stop Buying

By early 1977 a pound of coffee in North American shops cost more than three dollars, and the anger reached the supermarkets themselves. In Canada grocery stores and the consumers' association asked people to stop buying. One store hung a sign in its window: "We urge our customers not to buy coffee until the price drops to a more reasonable level." Not every shopper went along. "When we need it, I buy it," one woman told a reporter.[^cbc] The association suggested switching to tea, and tea did get dearer in the same months, though far less:

{% capture code_tea %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

drinks = economics.get_commodity_prices(commodity=["Coffee Arabica", "Tea avg 3 auctions"])

# each price against its own average of January to June 1975, before the frost
index = drinks / drinks.loc["1975-01":"1975-06"].mean() * 100
data = index.loc["1974-01":"1979-12"]

highs = index.loc["1975-01":"1979-12"].max()
```
{% endcapture %}
{% include ft-chart.html id="cf77-tea" src="/assets/data/article-charts.json" label="Monthly prices of arabica coffee and tea in US dollars, January 1974 to December 1979, with the average of January to June 1975 at 100" code=code_tea mcp="What were the monthly prices of arabica coffee and tea (average of three auctions) from January 1974 to December 1979 according to the World Bank Pink Sheet, indexed to 100 at their average of January to June 1975?" %}

**At their highs, coffee cost about six times as much as in early 1975 and tea about two and a half times.**

Tea peaked in the same month as coffee and was back near its old level by the following year. That fits drinkers and traders moving towards tea for a while, but it is my reading: the data shows the timing, not who bought the tea or why.

The boycotts themselves did little to the price, which kept climbing into the spring. It fell once the high price did its work: people bought less coffee, and roasters had little reason to buy beans at the top. From April 1977 the price went down month after month.

## The Boom Was Over Within Two Years

By the summer of 1978 arabica had lost more than half of its price. Corrected for inflation, the fall looks just as steep, and it shows how far above anything before or since the high of 1977 stood:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# monthly arabica price in dollars of December 2025
arabica = economics.get_commodity_prices(commodity=["Coffee Arabica"])["Coffee Arabica"]
real = economics.get_commodity_prices(commodity=["Coffee Arabica"], deflate_with="United States")["Coffee Arabica"]

# no US consumer price index for October 2025: the middle of September and November
real = arabica / (arabica / real).interpolate()
real.index = real.index.astype(str)
data = real.loc["1970-01":"1990-12"]

june_1975, april_1977, october_1980 = real.loc[["1975-06", "1977-04", "1980-10"]]
```
{% endcapture %}
{% include ft-chart.html id="cf77-real" src="/assets/data/article-charts.json" label="Average arabica price of each month in US dollars per kilogram of December 2025, January 1970 to December 1990" code=code_real mcp="What was the monthly arabica coffee price from January 1970 to December 1990 according to the World Bank Pink Sheet in real terms, deflated with United States consumer prices?" %}

**After inflation, arabica in the autumn of 1980 still cost about half more than in the month before the frost.**

Brazil's growers replanted, but not where they had been. Coffee in Paraná never came back to its old size: its farmers turned to soybeans, which give a crop in the first year and were spreading fast across the state.[^cna] New coffee went to regions further north, where frost is rarer.

There was no producers' agreement to hold the price in either direction. The International Coffee Agreement had worked with export quotas since the 1960s, but its members could not agree on them in the early 1970s and suspended them from October 1972. The agreement of 1976 kept them suspended while the price was high and brought them back in October 1980, once it had fallen.[^ico] Through the 1980s the quotas held the price up, until they broke down in 1989 and the real price fell to about a tenth of its high of 1977.

## Then and Now: The Frost of 2021 Did Not Repeat 1977

On 20 July 2021 frost struck again, this time in the south of Minas Gerais, the largest coffee region of Brazil. One estimate put the loss at 3.45 million bags in that region alone, and arabica futures rose by more than 30% in a week.[^fortune] Droughts followed in Brazil and in Vietnam, the largest grower of robusta, and in 2024 world coffee prices rose by almost two fifths.[^fao] Counted from the month before each frost, after inflation:

{% capture code_2021 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# monthly arabica price in dollars of December 2025
arabica = economics.get_commodity_prices(commodity=["Coffee Arabica"])["Coffee Arabica"]
real = economics.get_commodity_prices(commodity=["Coffee Arabica"], deflate_with="United States")["Coffee Arabica"]

# no US consumer price index for October 2025: the middle of September and November
real = arabica / (arabica / real).interpolate()
real.index = real.index.astype(str)


def after(series: pd.Series, month: str) -> pd.Series:
    """The series from a month to 60 months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position : position + 61]
    return (window / series.loc[month] * 100).reset_index(drop=True).reindex(range(61))


data = pd.DataFrame({"1975": after(real, "1975-06"), "2021": after(real, "2021-06")})
long_run = real.loc["1960-01":"2025-12"]

highs = data.max()
december_2025 = real.loc["2025-12"]
december_2025_against_april_1977 = real.loc["2025-12"] / real.loc["1977-04"]
```
{% endcapture %}
{% include ft-chart.html id="cf77-2021" src="/assets/data/article-charts.json" label="Real arabica price by months from June 1975 and from June 2021, with that month at 100, to December 2025, and the real arabica price of each month from January 1960 to December 2025 in dollars of December 2025" code=code_2021 mcp="What was the monthly arabica coffee price from January 1960 to December 2025 according to the World Bank Pink Sheet in real terms, deflated with United States consumer prices, and how did it move in the 60 months after June 1975 and after June 2021?" %}

**After inflation, arabica rose about fivefold after the frost of 1975 and at most by about four fifths after that of 2021.**

In dollars of the day, the high of February 2025 was a record, above that of 1977. Corrected for half a century of inflation it was about a quarter of the old high. In December 2025 arabica averaged $8.40 a kilogram, still about two thirds more than before the frost of 2021 after inflation, and less than a quarter of the real price of April 1977.

I think the main reason for the difference is where coffee grows. In 1975 a single frost could reach a large part of the world's arabica at once, because so much of it stood in one state where frost was a known risk. Brazil's coffee has since moved north, and Vietnam has become a large grower of robusta, so one cold night does less damage. The rise of 2024 came from dry weather in several countries, one season after the other. For anyone who follows the market, Brazil's winter weather from June to August is the first thing to watch, next to the stocks held by roasters and the gap between the prices of arabica and robusta.

[^cna]: [Confederação da Agricultura e Pecuária do Brasil, "Geada negra: 50 anos do evento climático que modificou o agro do Paraná", 18 July 2025 (in Portuguese)](https://cnabrasil.org.br/noticias/geada-negra-50-anos-do-evento-climatico-que-modificou-o-agro-do-parana){:target="_blank"}
[^cbc]: [CBC Archives, "Give up coffee? Not even a price hike made it likely in 1977"](https://www.cbc.ca/archives/give-up-coffee-not-even-a-price-hike-made-it-likely-in-1977-1.5404542){:target="_blank"}
[^ico]: [International Coffee Organization, "International Coffee Organization 1963 to 2013: 50 years serving the world coffee community"](https://ico.org/documents/history-ico-50-years-e.pdf){:target="_blank"}
[^fortune]: [Fortune (Bloomberg), "Coffee prices surge as freezing temperatures destroy Brazil's crops", 26 July 2021](https://fortune.com/2021/07/26/coffee-prices-surge-as-freezing-temperatures-destroy-brazils-crops/){:target="_blank"}
[^fao]: [FAO, "Adverse climatic conditions drive coffee prices to highest level in years", 14 March 2025](https://www.fao.org/newsroom/detail/adverse-climatic-conditions-drive-coffee-prices-to-highest-level-in-years/en){:target="_blank"}

### Data and method

**Source:** monthly prices of arabica coffee, robusta coffee and tea are from the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), January 1960 to December 2025. The harvest of Paraná and the count of dead trees are from the Brazilian farmers' confederation, citing the national statistics office IBGE and the farmers' federation of Paraná. The dates of the quota suspension are from the International Coffee Organization's history of its first 50 years.

**How the series is built:** the Pink Sheet gives the average price of each month in US dollars per kilogram. Arabica is the price of other mild arabicas, from Central America and Colombia, which moves closely with the Brazilian arabica that the frost destroyed. Robusta is the price of robusta from Africa and Asia, and tea the average of the auctions in Colombo, Kolkata and Mombasa.

**What I did to it:** the real prices are the monthly prices corrected with US consumer prices, in dollars of December 2025. For the comparison with tea I set each price to 100 at its own average of January to June 1975. For the two frosts I counted the months from June 1975 and June 2021, the last months before them, and set those months to 100. Arabica went from $1.23 a kilogram in June 1975 to $7.00 in April 1977, 5.7 times as much, and fell 58% to $2.95 by July 1978. In dollars of December 2025 it cost $7.44 in June 1975, $37.81 in April 1977, $10.85 in October 1980, $9.19 in February 2025 and $8.40 in December 2025.

**Limits:** monthly averages hide the highs of single trading days, which were higher than the monthly figures. No US consumer price index was published for October 2025, so the real price of that month uses the middle of the index of September and November. The figures for trees and bags are estimates from the time. That tea rose because drinkers switched, and that the shift of coffee growing away from Paraná made the frost of 2021 less damaging, is my reading of the data, not something it proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Coffee Organization, "[International Coffee Organization 1963 to 2013: 50 years serving the world coffee community](https://ico.org/documents/history-ico-50-years-e.pdf){:target="_blank"}", for the quota system and its suspensions. FAO, "[Adverse climatic conditions drive coffee prices to highest level in years](https://www.fao.org/newsroom/detail/adverse-climatic-conditions-drive-coffee-prices-to-highest-level-in-years/en){:target="_blank"}" (14 March 2025), on the droughts behind the rise of 2024.

{% include ft-charts-script.html %}

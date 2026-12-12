---
title: "The 2014 Oil Price Crash: Why Brent Fell 72%"
seo_title: "Oil Price Crash 2014 Explained: Why Brent Fell 72%"
date: 2026-11-29 09:00:00 +0100
last_modified_at: 2026-12-12
permalink: /articles/oil-price-crash-2014
excerpt: "Brent crude fell 72% between June 2014 and January 2016, while copper and aluminium fell far less. There was too much oil, and no large producer was willing to cut."
description: "The 2014 oil price crash explained: Brent fell 72% from June 2014 to January 2016 as US shale grew and OPEC refused to cut, with World Bank and BIS data."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In November 2014 OPEC chose not to cut output while US shale oil kept coming. The World Bank's commodity prices show how far oil fell and why it stayed down for so long."
key_points:
  - "Brent fell from $111.90 a barrel in June 2014 to $30.80 in January 2016, a fall of 72%."
  - "Copper fell 34% and aluminium 20% over the same months, against 64% and 52% in the 2008 crash, so this was mostly an oil story."
  - "Brent stayed at half its peak or less for 29 months, against 8 after 2008, and only recovered after OPEC and Russia agreed to cut in late 2016."
cover:
  image: /assets/images/articles/oil-price-crash-2014/cover.jpg
  alt: "A lone red pumpjack in dry grassland in Wyoming, in front of an eroded ridge under a wide sky."
  credit: "A lone pumpjack near Glenrock, Converse County, Wyoming, August 2015, Carol M. Highsmith, Library of Congress, public domain"
  link: "https://commons.wikimedia.org/wiki/File:A_lone_pumpjack,_or_above-ground_drive_for_an_underground_oil_pump,_in_a_remote_section_of_Converse_County,_Wyoming,_near_Glenrock_LCCN2015634116.tiff"
  position: "50% 62%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In June 2014, a barrel of Brent crude oil cost $111.90 on average. In January 2016 it cost $30.80, a fall of 72% in nineteen months, at a time when the world economy kept growing.

Why did the oil price collapse without a recession to cause it? Mostly because there was too much oil: US shale production had grown for years, and in November 2014 OPEC decided not to cut its own output to make room for it. Other commodities fell far less, and the price stayed low until the large producers agreed to cut, two years later. That makes it a clear example of how a supply shock differs from a demand shock in commodity markets. I follow the crash from 2014 to 2016 with the World Bank's monthly commodity prices and the Bank for International Settlements' daily exchange rates.

## Brent Lost 72% in Nineteen Months

Brent is the North Sea crude that serves as the benchmark for most of the world's oil, and WTI (West Texas Intermediate) is its US counterpart. Both in US dollars per barrel, as a monthly average, and in the second tab the same series up to December 2025:

{% capture code_brent %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices()
oil = prices.loc["2010-01":"2025-12", ["Crude oil Brent", "Crude oil WTI"]]

# the first tab: the crash and the years around it
crash_years = oil.loc["2010-01":"2017-12"]
```
{% endcapture %}
{% include ft-chart.html id="oc-brent" src="/assets/data/article-charts.json" label="Brent and WTI crude oil prices, monthly, 2010 to 2017 and 2010 to 2025" code=code_brent mcp="What were the monthly prices of Brent and WTI crude oil from January 2010 to December 2025 in the World Bank commodity price data, how far did Brent fall between June 2014 and January 2016, and in which month was it first back above its price of June 2014?" %}

From 2011 to mid-2014, Brent stayed mostly between $100 and $125 a barrel. The fall began in July 2014 and sped up after 27 November, when OPEC [kept its production ceiling at 30 million barrels a day](https://www.opec.org/pr-detail/84-27-nov-2014.html){:target="_blank"}. Brent averaged $78.40 that month, $62.30 in December and $48.10 in January 2015.

**Brent fell 72% between June 2014 and January 2016, from $111.90 to $30.80 a barrel.** A partial rebound in spring 2015 faded by the summer. As a yearly average, Brent went from $108.90 in 2013 to $52.40 in 2015 and $44.10 in 2016, so for oil producers the income from each barrel roughly halved and stayed there for three years.

It took until March 2022, the month after Russia invaded Ukraine, for Brent to get back above its price of June 2014, with an average of $115.60. It reached $120.10 that June and then gave up most of the gain over the next three years. In December 2025 it was $62.70 a barrel, 44% below its level of June 2014.

## Oil Fell Far More Than Metals

An oil price can fall because the world wants less oil or because there is more of it. If demand is the cause, other commodities that depend on industry fall as well. Copper and aluminium are good examples, as both go into construction, cars and machinery. Brent, copper and aluminium with the month of the oil price peak at 100, for the 2014 crash and, in the second tab, for the crash of 2008:

{% capture code_commodities %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01")

prices = economics.get_commodity_prices()
prices = prices[["Crude oil Brent", "Copper", "Aluminum"]]

# as an index with the month of the oil price peak at 100
recent = prices.loc["2014-01":"2016-12"]
recent = recent / recent.loc["2014-06"] * 100
earlier = prices.loc["2008-01":"2010-12"]
earlier = earlier / earlier.loc["2008-07"] * 100

# the change from the oil price peak to the low, in %
fall_2014 = (prices.loc["2016-01"] / prices.loc["2014-06"] - 1) * 100
fall_2008 = (prices.loc["2008-12"] / prices.loc["2008-07"] - 1) * 100
```
{% endcapture %}
{% include ft-chart.html id="oc-commodities" src="/assets/data/article-charts.json" label="Oil, copper and aluminium prices around the 2014 and 2008 oil price peaks" code=code_commodities mcp="Using the World Bank commodity price data, compare the change in the prices of Brent crude oil, copper and aluminium from June 2014 to January 2016 with their change from July 2008 to December 2008." %}

In the 2008 crash everything fell together. Between July and December 2008, Brent fell 69%, copper 64% and aluminium 52%, because the financial crisis hit demand for all of them at once.

**In 2014 to 2016, copper fell 34% and aluminium 20% while Brent fell 72%.** The world economy did slow, above all in China, and metals fell too, but oil fell more than twice as far as copper. That gap points to something in the oil market itself. Lutz Kilian made this distinction formal in 2009: oil price shocks from supply have different causes and different effects from shocks to global demand, and treating them as one mixes the two up. That the gap comes from supply is my reading, as the chart only shows the size of the moves.

## The US Discount Disappeared

The supply came from the United States. Horizontal drilling and hydraulic fracturing opened up oil in shale rock in North Dakota and Texas, and US crude production grew year after year. For a while, that oil was stuck. US law allowed almost no crude oil exports, and the pipelines out of the main storage hub at Cushing, Oklahoma, could not keep up. The price difference between Brent and WTI shows it, in US dollars per barrel:

{% capture code_spread %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01")

prices = economics.get_commodity_prices()
spread = (prices["Crude oil Brent"] - prices["Crude oil WTI"]).loc["2005-01":"2017-12"]

average_2011_2013 = spread.loc["2011":"2013"].mean()
average_2016_2017 = spread.loc["2016":"2017"].mean()
```
{% endcapture %}
{% include ft-chart.html id="oc-spread" src="/assets/data/article-charts.json" label="Brent minus WTI, 2005 to 2017" code=code_spread mcp="Using the World Bank commodity price data, what was the monthly difference between the Brent and WTI crude oil prices from 2005 to 2017, and what was its average in 2011 to 2013 and in 2016 to 2017?" %}

Before 2011 the two traded at about the same price. From 2011 to 2013, WTI was $14.90 a barrel cheaper than Brent on average, and in September 2011 the gap reached $25.30. US refiners bought cheap domestic crude and needed less from abroad, which pushed the extra supply into the world market indirectly.

**By 2016 to 2017 the discount had shrunk to $2.20 a barrel on average.** New pipelines connected the oil fields to the Gulf Coast, and in December 2015 Congress [lifted the 40-year ban on crude oil exports](https://www.energy.senate.gov/2015/12/murkowski-export-ban-repeal-is-a-victory-for-alaska-america-and-the-world){:target="_blank"}. Once US oil could reach the world market directly, shale competed with OPEC oil on the same market.

## Oil Currencies Fell With It

For countries that live off oil exports, a lower oil price means fewer dollars coming in, and their currencies fall. Units of each currency per US dollar, with the average of June 2014 at 100, so a higher line is a weaker currency:

{% capture code_currencies %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2014-01-01")

fx = economics.get_exchange_rates(period="daily")
fx.index = fx.index.astype(str)
fx = fx.loc["2014-01-01":"2016-12-31", ["Russia", "Kazakhstan", "Norway", "Canada", "Mexico", "Saudi Arabia"]]
fx = fx.dropna(how="all").ffill()

# as an index with the average of June 2014 at 100
fx = fx / fx.loc["2014-06-01":"2014-06-30"].mean() * 100
```
{% endcapture %}
{% include ft-chart.html id="oc-currencies" src="/assets/data/article-charts.json" label="Currencies of oil exporters against the US dollar, 2014 to 2016" code=code_currencies mcp="Using the BIS daily exchange rates, how did the Russian rouble, the Kazakh tenge, the Norwegian krone, the Canadian dollar, the Mexican peso and the Saudi riyal per US dollar change between June 2014 and January 2016?" %}

The rouble fell furthest. On 16 December 2014, the Bank of Russia raised its policy rate from 10.5% to 17% overnight, and the rouble still went from 60.2 to 73.0 per dollar that day. Kazakhstan defended the tenge until August 2015 and then let it float, after which it lost half its value.

**Between June 2014 and January 2016, the rouble went from 34.4 to 77.2 per dollar and lost more than half its value.** The dollar rose 46% against the Norwegian krone, 39% against the Mexican peso and 31% against the Canadian dollar. Part of that is the dollar itself, which also rose 25% against the euro. Saudi Arabia kept its peg at 3.75 riyals per dollar and paid for it from its reserves instead. Norway and Canada cut their policy rates and let their currencies take the strain.

## It Lasted Because No One Cut

Oil had crashed before, but this time the low price lasted much longer. Brent as a percentage of its price in the peak month, for the 48 months after the peaks of November 1985, July 2008 and June 2014:

{% capture code_crashes %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01")

brent = economics.get_commodity_prices()["Crude oil Brent"]


def crash(peak, months=48):
    after = brent.loc[peak:].iloc[: months + 1]
    return pd.Series((after / after.iloc[0] * 100).values)


crashes = pd.DataFrame({"1985": crash("1985-11"), "2008": crash("2008-07"), "2014": crash("2014-06")})
months_at_half_or_less = (crashes <= 50).sum()
```
{% endcapture %}
{% include ft-chart.html id="oc-crashes" src="/assets/data/article-charts.json" label="Brent after the peaks of 1985, 2008 and 2014" code=code_crashes mcp="Using the monthly Brent price in the World Bank commodity price data, for the 48 months after November 1985, July 2008 and June 2014, how low did Brent fall as a percentage of its peak month, and in how many months was it at half its peak or less?" %}

All three fell to about a third of their peak. In 1986, Saudi Arabia stopped holding back its own output to defend the price and Brent bottomed eight months after the peak. In 2008, the low came after five months, and OPEC answered with [cuts totalling 4.2 million barrels a day](https://www.npr.org/2020/04/12/831261657/as-demand-for-oil-dries-up-opec-and-allies-agree-to-historic-cuts-in-output){:target="_blank"}.

**After June 2014, Brent spent 29 months at half its peak or less, against 8 after 2008 and 11 after 1985.** Its low came only after nineteen months, at 27.5% of the peak. OPEC's choice in November 2014 was to keep its market share and let the low price push higher-cost producers, shale among them, out of the market. Only on 30 November 2016 did OPEC [agree to its first cut since 2008](https://www.npr.org/sections/thetwo-way/2016/11/30/503863756/opec-agrees-to-first-cut-in-oil-production-since-2008){:target="_blank"}, 1.2 million barrels a day, joined in December by Russia and other producers outside OPEC.

## Then and Now: 2020 Showed What a Cut Can Do

The same thing happened in 2020, only faster. In March, talks between OPEC and Russia on deeper cuts failed and Saudi Arabia raised its output, just as lockdowns emptied the roads. Brent and WTI in 2019 to 2021 and, in the second tab, the rouble and the krone per dollar, with January 2020 at 100:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01")

prices = economics.get_commodity_prices()
oil = prices.loc["2019-01":"2021-12", ["Crude oil Brent", "Crude oil WTI"]]

fx = economics.get_exchange_rates(period="daily")
fx.index = fx.index.astype(str)
fx = fx.loc["2019-01-01":"2021-12-31", ["Russia", "Norway"]].dropna(how="all").ffill()

# as an index with the average of January 2020 at 100
fx = fx / fx.loc["2020-01-01":"2020-01-31"].mean() * 100
```
{% endcapture %}
{% include ft-chart.html id="oc-then-now" src="/assets/data/article-charts.json" label="Oil prices and oil currencies, 2019 to 2021" code=code_then_now mcp="Using the World Bank commodity price data and the BIS daily exchange rates, how did the Brent and WTI crude oil prices and the Russian rouble and Norwegian krone per US dollar move from 2019 to 2021?" %}

Brent fell from $63.60 in January 2020 to $23.30 in April, and within weeks the dollar rose by close to 30% against both the rouble and the krone. This time the producers cut quickly: on 12 April 2020 OPEC and its partners agreed to a record cut of 9.7 million barrels a day.

**Brent was back at its January 2020 level by March 2021, and spent only two months at half its starting price or less.** Demand came back as well, so the cut explains only part of the recovery. The years after 2014 show how long a glut lasts when no large producer will make room. The series to watch for it are the ones in this article. The oil price against industrial metals helps to tell supply from demand, the Brent-WTI spread shows where the extra oil comes from, and the currencies of the exporters show who pays for it.


### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1960 to 2025, and the Bank for International Settlements' daily US dollar exchange rates and central bank policy rates, 2014 to 2021.

**How the series is built:** the World Bank prices are monthly averages in US dollars: Brent and WTI per barrel, copper and aluminium per metric ton on the London Metal Exchange. The BIS exchange rates are units of each currency per US dollar, as reported by the central banks.

**What I did to it:** I indexed prices to the month of the oil price peak and the exchange rates to the average of June 2014 (or January 2020), and filled the exchange rates forward over weekends and holidays. The spread is Brent minus WTI. For the crash comparison, each line is the monthly Brent price divided by its price in the peak month, and I counted the months at 50% or less.

**Limits:** all prices are in dollars of the time, not adjusted for inflation, which matters little within a few years but more when December 2025 is compared with June 2014. Monthly averages hide the daily extremes, such as the negative WTI price of 20 April 2020. The prices only show the timing and the size of the moves, and the role of shale and OPEC comes from the decisions described in the sources.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Baffes, M. Ayhan Kose, Franziska Ohnsorge and Marc Stocker, "[The Great Plunge in Oil Prices: Causes, Consequences, and Policy Responses](https://openknowledge.worldbank.org/entities/publication/d8fc6b58-62c9-57cc-9dd8-5f9953e40675/full){:target="_blank"}" (World Bank Policy Research Note, 2015), written in the middle of the crash. Lutz Kilian, "[Not All Oil Price Shocks Are Alike: Disentangling Demand and Supply Shocks in the Crude Oil Market](https://econpapers.repec.org/RePEc:aea:aecrev:v:99:y:2009:i:3:p:1053-69){:target="_blank"}" (American Economic Review, 2009), on telling supply from demand.

{% include ft-charts-script.html %}

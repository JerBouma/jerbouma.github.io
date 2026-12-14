---
title: "The 2014 Oil Price Crash: Why Brent Fell 72%"
seo_title: "Oil Price Crash 2014 Explained: Why Brent Fell 72%"
date: 2026-11-29 09:00:00 +0100
last_modified_at: 2026-12-14
permalink: /articles/oil-price-crash-2014
excerpt: "In the autumn of 2014 the world had more oil than it needed, and the one country that used to step in decided to leave the price alone."
description: "The 2014 oil price crash explained: Brent fell 72% from June 2014 to January 2016 as US shale grew and OPEC refused to cut, with World Bank and BIS data."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "American drillers had found a way to get oil out of rock that had hardly been worth drilling. In the autumn of 2014 the ministers of OPEC had to decide what to do about it."
cover:
  image: /assets/images/articles/oil-price-crash-2014/cover.jpg
  alt: "A lone red pumpjack in dry grassland in Wyoming, in front of an eroded ridge under a wide sky."
  credit: "A lone pumpjack near Glenrock, Converse County, Wyoming, August 2015, Carol M. Highsmith, Library of Congress, public domain"
  link: "https://commons.wikimedia.org/wiki/File:A_lone_pumpjack,_or_above-ground_drive_for_an_underground_oil_pump,_in_a_remote_section_of_Converse_County,_Wyoming,_near_Glenrock_LCCN2015634116.tiff"
  position: "50% 62%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the first half of 2014 expensive oil had become normal. A barrel had cost around a hundred dollars or more for over three years, and the countries that export oil had come to count on the income. In the United States it had started a rush. On the plains of North Dakota, where the oil sits in hard shale rock, towns were laying out new streets for the workers and companies that came in.

Over the next two years the price collapsed, and there was no world recession to explain it. This is the story of a group of countries that let the price of oil fall, why they did so, and what it took to change their minds.

## OPEC Met in Vienna and Left the Price Alone

The price was already sliding when the oil ministers of OPEC, the group of exporting countries led by Saudi Arabia, met in Vienna at the end of November 2014. In its [own statement](https://www.opec.org/pr-detail/84-27-nov-2014.html){:target="_blank"} the group described an "extremely well-supplied market". Venezuela and Iran, which needed the money for their state budgets, asked for a cut in production. Saudi Arabia and the other rich Gulf states refused, and [after five hours they had won](https://www.business-standard.com/article/reuters/saudis-win-case-for-no-opec-output-cut-114112701169_1.html){:target="_blank"}. The Saudi minister, Ali al-Naimi, came out smiling and spoke of "a great decision", while Venezuela's Rafael Ramírez left visibly angry. The price of Brent, the North Sea oil that most of the world uses as its benchmark, and of its American counterpart WTI (West Texas Intermediate), with the years up to December 2025 in the second tab:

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

**From its peak in the summer of 2014 to its low in January 2016, Brent lost almost three quarters of its price.**

Saudi Arabia had long been the country that pumped less when there was too much oil. Al-Naimi explained a few weeks later why he would not do that again: "[If I reduce, what happens to my market share?](https://www.jamaicaobserver.com/2014/12/22/opec-wont-cut-oil-output-even-at-us20-a-barrel-saudi){:target="_blank"}" The Russians, the Brazilians and the American shale companies would take his customers, he said. Saudi oil is cheap to produce and the country had large savings, so it could live with a low price for longer than most. Whether the price went to $20 or to $60 was, in his words, "irrelevant".

## Copper and Aluminium Told a Different Story

Oil can become cheaper because the world needs less of it, or because there is more of it. One way to tell the two apart is to look at metals such as copper and aluminium, which go into buildings, cars and machines. When factories and builders slow down, the metals fall as well. That is what happened in 2008, when the financial crisis pushed much of the world into a recession. Oil and the two metals in 2014 to 2016 and, in the second tab, in 2008 to 2010:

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

**This time copper lost about a third, less than half of what oil lost.**

In 2008 all three had lost more than half of their value within months. The smaller fall of the metals after 2014 points to the oil market itself, and that is also where the World Bank ends up. Its economists [put the first part of the fall](https://blogs.worldbank.org/en/developmenttalk/what-triggered-oil-price-plunge-2014-2016-and-why-it-failed-deliver-economic-impetus-eight-charts){:target="_blank"} mainly down to supply, with booming American production, the new course of OPEC and fading worries about wars in oil countries. Demand became a larger part of it from the middle of 2015, when growth disappointed in China and elsewhere. The metals fit that reading, but they can't prove how much each of these counted for.

## Shale Oil Found Its Way Out

Drilling sideways through the rock and then breaking it open with water under high pressure, which is known as fracking, had turned places that were of little use before into oil fields. In 2014 American production [grew by more barrels than in any year since 1900](https://www.eia.gov/todayinenergy/detail.php?id=20572){:target="_blank"}, mostly in North Dakota, Texas and New Mexico.

Getting the oil out was harder. The pipelines at Cushing in Oklahoma, the storage hub where the American price is set, [could not carry it all away](https://www.eia.gov/todayinenergy/detail.php?id=11891){:target="_blank"}. Selling it abroad was mostly forbidden, under a law that Congress had passed in 1975 [in the wake of the Arab oil embargo](https://pillsburylaw.com/en/news-and-insights/us-repeals-longstanding-ban-on-export-of-crude-oil.html){:target="_blank"}. So the oil piled up at home. The gap between Brent and WTI:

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

**From 2011 to 2013 American oil sold for about $15 a barrel less than Brent, and a few years later the gap was almost gone.**

Trapped oil still counts in a world market, since American refineries that use cheap oil from home buy less from abroad, and the barrels they no longer need have to find another buyer. New pipelines to the coast then cleared much of the backlog, and in December 2015 Congress [ended the export ban](https://www.energy.senate.gov/2015/12/murkowski-export-ban-repeal-is-a-victory-for-alaska-america-and-the-world){:target="_blank"}.

For the towns in North Dakota the low price was painful. The small town of Crosby had bought land along the highway for the companies that were going to come, and at the start of 2015 [a single building stood there](https://www.csmonitor.com/USA/2015/0124/Low-oil-prices-chill-a-once-hot-oil-town-in-North-Dakota){:target="_blank"} under the new streetlights. "It's like a street to nowhere," the editor of the local newspaper said. The whole oil region [lost thousands of jobs](https://minneapolisfed.org/article/2016/from-red-hot-to-lukewarm-in-the-bakken){:target="_blank"} in the first half of that year, and by the autumn rents had come down sharply in some places. The oil itself kept flowing, partly because the rigs that stayed had become more productive.

## Russians Rushed to the Shops to Save Their Money

A country that sells oil gets fewer dollars when the price drops, and its currency usually feels it. Russia was in a worse position than most, as it was also under Western sanctions over Ukraine. What a dollar cost in the currencies of six oil exporters, where a higher line means a weaker currency:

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

**By January 2016 the rouble had lost more than half of its value against the dollar.**

The worst of the panic came in the middle of December 2014. The Bank of Russia [raised its interest rate to 17% in the middle of the night](https://www.irishtimes.com/business/economy/russia-ups-key-interest-rate-to-17-in-middle-of-night-surprise-1.2038955){:target="_blank"}, and the rouble still collapsed during the day that followed. People with savings went to the shops to turn their roubles into something that would keep its value. An Ikea in Moscow was [packed with customers for fitted kitchens](https://www.rappler.com/world/78235-russians-shopping-splurge-ruble-plunges/){:target="_blank"} on a weekday afternoon, and one shopper had just bought [a washing machine](https://www.euronews.com/2014/12/17/rouble-s-plummet-send-russians-running-to-the-shops-to-buy-buy-buy-before-){:target="_blank"} that had gone up by about a quarter in price. Apple stopped its online sales in Russia because it no longer knew what to charge.

Kazakhstan, Russia's neighbour, held on to its exchange rate until August 2015 and then had to let go, after which its currency fell almost as far. Norway, Canada and Mexico saw theirs weaken as well, although part of that was the dollar, which was rising against nearly everything. Saudi Arabia kept the riyal fixed to the dollar and [fell back on its savings](https://csmonitor.com/World/2016/0927/Amid-faltering-oil-revenues-Saudi-Arabia-cuts-public-salaries-for-the-first-time){:target="_blank"} to make up for the lost income.

## The Savings Ran Down Before the Price Came Back

Oil had crashed before. In 1986 it was Saudi Arabia as well that set it off, when it was [fed up with pumping less](https://www.csmonitor.com/1986/0220/opec2.html){:target="_blank"} so that other countries could sell more at a good price. In 2008 demand fell away in the financial crisis, and OPEC answered with [large cuts](https://www.npr.org/2020/04/12/831261657/as-demand-for-oil-dries-up-opec-and-allies-agree-to-historic-cuts-in-output){:target="_blank"} within months. Brent after the three peaks, each as a percentage of its price in the peak month:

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

**After 2014 Brent spent almost two and a half years at half its peak price or less, against less than a year in each of the earlier crashes.**

Waiting turned out to be expensive, also for the country that had chosen it. Saudi Arabia had a record budget deficit in 2015, and in September 2016 it [cut the salaries of its ministers by a fifth](https://www.cnbc.com/2016/09/27/saudi-arabia-slashes-ministers-pay-cuts-public-sector-bonuses.html){:target="_blank"} and scaled back the extras of other civil servants. Meanwhile the shale companies had learned to [make money at a lower price](https://blogs.worldbank.org/en/developmenttalk/what-triggered-oil-price-plunge-2014-2016-and-why-it-failed-deliver-economic-impetus-eight-charts){:target="_blank"} than before.

At the end of November 2016 the ministers were back in Vienna, with a new Saudi minister at the table. Khalid al-Falih said his country was prepared to take "[a big hit](https://www.voanews.com/a/opec-oil-output-cut-russia-saudi-big-hit/3617987.html){:target="_blank"}" to get a deal done, and it dropped its demand that its rival Iran should cut as well. OPEC agreed to its [first cut since 2008](https://www.npr.org/sections/thetwo-way/2016/11/30/503863756/opec-agrees-to-first-cut-in-oil-production-since-2008){:target="_blank"}, and in December Russia and other producers from outside the group [joined it](https://www.opec.org/pr-detail/457-10-dec-2016.html){:target="_blank"}.

The price recovered from there, but only part of the way. It took until March 2022, the month after Russia invaded Ukraine, before Brent was back above its level of June 2014, and that did not last either. In December 2025 a barrel cost about $63, far below the peak of 2014.

## Then and Now: In 2020 the Standoff Lasted Five Weeks

The alliance with Russia held for just over three years. In March 2020, with the coronavirus spreading from China to the rest of the world, Saudi Arabia wanted to cut further and Russia [refused](https://www.aljazeera.com/economy/2020/03/06/russia-playing-with-fire-as-opec-talks-collapse/){:target="_blank"}. The Kremlin [reportedly saw](https://www.worldoil.com/news/2020/3/6/putin-dumps-opec-to-start-a-war-with-america-s-shale-oil-industry){:target="_blank"} it much as al-Naimi had in 2014: a higher price would mostly be a gift to the American shale companies. Saudi Arabia raised its production in response, just as planes were grounded and roads emptied. The oil price in 2019 to 2021 and, in the second tab, the rouble and the Norwegian krone:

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

**This time Brent was back at its old level in a little over a year.**

With so many people at home there was hardly anyone to sell the extra oil to. By the middle of April OPEC, Russia and their partners agreed to [the largest cut they had ever made](https://www.npr.org/2020/04/12/831261657/as-demand-for-oil-dries-up-opec-and-allies-agree-to-historic-cuts-in-output){:target="_blank"}. Demand came back later that year as well, so the cut can't take all the credit for the recovery.

What I take from the two episodes is that the length of an oil crash depends a lot on how long the large exporters can afford it, and on whether they are willing to make room for each other. For anyone who follows the oil price, the state budget of Saudi Arabia is worth a look next to the number of rigs in Texas.


### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1960 to 2025, and the Bank for International Settlements' daily US dollar exchange rates and central bank policy rates, 2014 to 2021.

**How the series is built:** the World Bank prices are monthly averages in US dollars: Brent and WTI per barrel, copper and aluminium per metric ton on the London Metal Exchange. The BIS exchange rates are units of each currency per US dollar, as reported by the central banks.

**What I did to it:** I indexed prices to the month of the oil price peak and the exchange rates to the average of June 2014 (or January 2020), and filled the exchange rates forward over weekends and holidays. The spread is Brent minus WTI. For the crash comparison, each line is the monthly Brent price divided by its price in the peak month, and I counted the months at 50% or less.

**Limits:** all prices are in dollars of the time, not adjusted for inflation, which matters little within a few years but more when December 2025 is compared with June 2014. Monthly averages hide the daily extremes, such as the negative WTI price of 20 April 2020. The prices only show the timing and the size of the moves, and the role of shale and OPEC comes from the decisions described in the sources.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Baffes, M. Ayhan Kose, Franziska Ohnsorge and Marc Stocker, "[The Great Plunge in Oil Prices: Causes, Consequences, and Policy Responses](https://openknowledge.worldbank.org/entities/publication/d8fc6b58-62c9-57cc-9dd8-5f9953e40675/full){:target="_blank"}" (World Bank Policy Research Note, 2015), written in the middle of the crash. Lutz Kilian, "[Not All Oil Price Shocks Are Alike: Disentangling Demand and Supply Shocks in the Crude Oil Market](https://econpapers.repec.org/RePEc:aea:aecrev:v:99:y:2009:i:3:p:1053-69){:target="_blank"}" (American Economic Review, 2009), on telling supply from demand.

{% include ft-charts-script.html %}

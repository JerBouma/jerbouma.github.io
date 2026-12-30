---
title: "Russia's 2010 Wheat Export Ban: How a Drought Moved World Prices"
seo_title: "Russia's 2010 Wheat Export Ban and the Rise in World Wheat Prices"
date: 2037-02-24 15:00:00 +0100
last_modified_at: 2037-02-24
permalink: /articles/russia-wheat-export-ban-2010
excerpt: "A drought ruined a third of Russia's grain in 2010 and the government stopped all grain exports for almost a year. By February 2011 a tonne of wheat cost more than twice as much as in June 2010, but most of the first jump came before the ban."
description: "Russia's 2010 wheat export ban in data: how the drought and the ban more than doubled world wheat prices, what it did to Russian inflation, and India's 2023 rice ban."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the summer of 2010 Russia burned and its wheat fields dried out. The government's answer was to keep what was left of the harvest at home, and the rest of the world paid for it."
cover:
  image: /assets/images/articles/russia-wheat-export-ban-2010/cover.jpg
  alt: "A red Russian fire engine stands in a field of dry yellow grass in front of a line of trees, with a huge cloud of dark grey smoke from a forest fire rising behind them."
  credit: "Wildfire in Russia, 22 July 2010, EMERCOM of Russia, CC BY 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Wildfire_2010_in_Russia.jpg"
  position: "50% 70%"
  creator: "EMERCOM of Russia"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

The summer of 2010 was the hottest Russia had seen in more than a century. For weeks the temperature in Moscow stayed above 30 degrees, forests and peat bogs around the city caught fire, and in early August the smoke was so thick that people walked the streets with masks on. Further south, in the black earth regions and along the Volga, the wheat that should have been harvested that summer had dried out in the fields. On 5 August Prime Minister Vladimir Putin told his government that Russia would stop selling grain abroad.[^ban]

How much did that decision raise the price of wheat around the world? The world price more than doubled between June 2010 and February 2011, but most of the first jump came in the weeks before anyone in Moscow talked about a ban, as a reaction to the drought itself. The ban added one wild day and then kept the market short of Russian wheat for almost a year. It shows how an exporter that protects its own shoppers passes the shortage on to the countries that buy from it. I follow it in the World Bank's monthly prices of wheat, maize and rice, daily wheat futures in Kansas City and Russian consumer prices, 2008 to 2012, with the price of wheat up to December 2025.

## The Price Rose Before the Ban

Russia had become one of the largest grain sellers in the world in the years before 2010. A good harvest left it with far more wheat than its own bakers and farms needed, and most of that went by ship from the Black Sea to Egypt, Turkey and the Middle East. In 2010 the drought took more than a third of the crop.[^extended] Traders could see it coming long before the harvest figures were in, and the futures market, where wheat is bought for delivery months ahead, moved first:

{% capture code_daily %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KEUSX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-06-01", end_date="2010-09-30", benchmark_ticker=None)

wheat = toolkit.get_historical_data()["Close"]
wheat.index = wheat.index.astype(str)

# from the low of early June to the day before the ban was announced, and the day itself
june_low = wheat.loc[:"2010-06-30"].min()
before_ban = wheat.loc["2010-08-04"] / june_low - 1
ban_day = wheat.loc["2010-08-05"] / wheat.loc["2010-08-04"] - 1
```
{% endcapture %}
{% include ft-chart.html id="rwb-daily" src="/assets/data/article-charts.json" label="Kansas City hard red winter wheat futures, daily closing price in US cents per bushel, 1 June to 30 September 2010" code=code_daily mcp="What were the daily closing prices of hard red winter wheat futures (KEUSX) from 1 June to 30 September 2010, how much did they rise from their June low to 4 August 2010, and how much on 5 August 2010?" %}

**From early June to the day before the ban was announced, wheat futures rose by more than half.**

Russia's announcement on 5 August added about 7% in a single day, the high of that summer, and the next day the price was already back below where it had been before Putin spoke. The market had counted on Russia selling far less that season anyway. The ban took away the last doubt, as buyers now knew they would get no Russian wheat at all.

## Russia Left the Market for Almost a Year

The ban covered wheat, barley, rye and maize, and it was meant to run from 15 August to the end of the year. Putin explained it with a Russian saying, that what you keep in your pocket just in case never takes up space.[^ban] Next to keeping bread cheap at home, the government wanted enough feed for the country's cattle and pigs and a reserve for the next season. In October it extended the ban to 1 July 2011. By then the US Department of Agriculture expected Russia to sell a fifth of what it had sold a year earlier.[^extended] The world price followed through the winter:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

wheat = economics.get_commodity_prices(commodity="Wheat US HRW")
wheat.index = wheat.index.astype(str)
wheat = wheat.loc["2008-01":"2025-12"]

crisis = wheat.loc["2008-01":"2012-12"]
rise = wheat.loc["2011-02", "Wheat US HRW"] / wheat.loc["2010-06", "Wheat US HRW"]
december_2025 = wheat.loc["2025-12", "Wheat US HRW"]
```
{% endcapture %}
{% include ft-chart.html id="rwb-monthly" src="/assets/data/article-charts.json" label="Price of US hard red winter wheat in US dollars per tonne, monthly, 2008 to 2012 and 2008 to 2025" code=code_monthly mcp="In the World Bank commodity price data, what was the monthly price of US hard red winter wheat from January 2008 to December 2025, how many times higher was February 2011 than June 2010, and what did a tonne cost in December 2025?" %}

**By February 2011 a tonne of wheat cost more than twice as much as in June 2010.**

That was still below the high of the spring of 2008, during the food price crisis in which rice nearly tripled, but buyers had paid less than half as much only eight months before. Countries that buy most of their bread grain abroad felt it most. Egypt, the largest wheat importer in the world and a regular buyer of Russian wheat, had to find its grain elsewhere and pay the higher price.

Where does it stand? In December 2025 a tonne of the same wheat cost about $243, close to its price of August 2010. In between it went through a second peak after Russia invaded Ukraine in 2022, when Ukraine's ports on the Black Sea were closed for months.

## Maize Followed and Rice Stayed Calm

Wheat was not the only grain that became more expensive, and the other two big grains show how far the shock spread. Maize is fed to animals as well as eaten, and where wheat gets too dear, farmers feed more maize instead. Rice is traded in a world of its own, grown and eaten mostly in Asia:

{% capture code_grains %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

grains = economics.get_commodity_prices(commodity=["Wheat US HRW", "Maize", "Rice Thai 5%"])
grains.index = grains.index.astype(str)

# each price against its own price of June 2010
indexed = grains.loc["2010-01":"2011-12"] / grains.loc["2010-06"] * 100
```
{% endcapture %}
{% include ft-chart.html id="rwb-grains" src="/assets/data/article-charts.json" label="Prices of wheat, maize and rice, June 2010 = 100, January 2010 to December 2011" code=code_grains mcp="Using the World Bank commodity price data, what were the monthly prices of US hard red winter wheat, maize and Thai 5 percent rice from January 2010 to December 2011 when the price of June 2010 is set to 100?" %}

**By February 2011 maize had nearly doubled along with wheat, and rice was up by a fifth.**

Russia's ban took barley and maize off the market as well, and with less wheat to go around, buyers of animal feed turned to the other grains. That is my reading; the data shows that the two moved together, not why. Rice was far less affected. Little of the world's rice crosses a border and none of it competes with wheat as feed, so a wheat shortage hardly reaches it. Two years earlier it had been the other way round, when export bans on rice made it the grain that rose most, as told in [the 2008 food price crisis](/articles/food-price-crisis-2008).

## Russians Paid More Anyway

The point of the ban was to protect Russians from dearer bread and meat. Keeping the grain in the country holds down what farmers are paid for it, but the drought had made almost all food scarcer, and that showed in the shops:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries="Russia", period="monthly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["2009-01":"2012-12"]

high = inflation.loc["2010-01":"2011-12", "Russia"].max()
```
{% endcapture %}
{% include ft-chart.html id="rwb-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Russia over twelve months, January 2009 to December 2012" code=code_inflation mcp="What was the monthly year-over-year consumer price inflation rate of Russia from January 2009 to December 2012, and what was its highest value in 2010 and 2011?" %}

**Russian inflation rose from 5.5% in July 2010 to almost 10% in the spring of 2011.**

Inflation counts everything people buy, so this line also carries energy, rents and services, and the drought would have pushed food up with or without a ban. Even so, a study for Oxfam by George Welton concluded that the ban did not bring food prices down in Russia, while it did raise the price of grain everywhere else.[^oxfam] Russian farmers lost much of their crop to the drought, and then could not sell what was left at the world price either. Inflation came down after the ban was lifted and the harvest of 2011 had been brought in, to below 4% in the spring of 2012.

## Then and Now: India's Rice Ban Played Out the Same Way

Thirteen years later the largest rice seller in the world did the same thing with rice. On 20 July 2023 India banned exports of ordinary white rice to keep enough of it at home and its price down, and it kept the ban for more than a year.[^india] Measured from the month before each ban, rice moved much like wheat had:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

grains = economics.get_commodity_prices(commodity=["Wheat US HRW", "Rice Thai 5%"])
grains.index = grains.index.astype(str)

def path(column, start, months=30):
    after = grains.loc[start:, column].iloc[: months + 1]
    return pd.Series((after / after.iloc[0] * 100).values)

# the month before each ban = 100
paths = pd.DataFrame({
    "Wheat from July 2010 (Russia)": path("Wheat US HRW", "2010-07"),
    "Rice from June 2023 (India)": path("Rice Thai 5%", "2023-06"),
})
```
{% endcapture %}
{% include ft-chart.html id="rwb-then-now" src="/assets/data/article-charts.json" label="Wheat after Russia's ban from July 2010 and rice after India's ban from June 2023, last month before the ban = 100, 30 months" code=code_then_now mcp="Using the World Bank commodity price data, how did the monthly price of US hard red winter wheat move in the 30 months after July 2010, and the price of Thai 5 percent rice in the 30 months after June 2023, with the starting month of each set to 100?" %}

**Seven months after India's ban, the world price of rice was more than a quarter higher.**

India lifted the ban in late September 2024, with a minimum export price at first, and the price of rice fell back quickly. By December 2025 a tonne cost $424, almost a fifth less than before the ban. Wheat after 2011 is a less tidy example: it was still about half above its price of July 2010 when Russia lifted its ban, and the drought in the American Midwest of 2012 pushed it up again.

For anyone who follows food prices, both episodes point to the same things to watch: the harvests of the large exporters and what their governments say about selling abroad. A bad harvest in one of them moves the world price by itself. A ban on top of it leaves the importers scrambling for the few sellers left, and in both cases the price came down once the exporter was back in the market.

[^ban]: [The Moscow Times, "Grain Export Ban Ordered by Putin", 5 August 2010](https://www.themoscowtimes.com/2010/08/05/grain-export-ban-ordered-by-putin-a455){:target="_blank"}
[^extended]: [The Moscow Times, "Wheat Export Ban Extended to July 1", 24 October 2010](https://www.themoscowtimes.com/2010/10/24/wheat-export-ban-extended-to-july-1-a2434){:target="_blank"}
[^oxfam]: [George Welton, "The Impact of Russia's 2010 Grain Export Ban", Oxfam Research Report, 28 June 2011](https://www.oxfam.org/en/research/impact-russias-2010-grain-export-ban){:target="_blank"}
[^india]: [The Tribune (PTI), "Government lifts ban on export of non-basmati white rice", 28 September 2024](https://www.tribuneindia.com/news/business/government-lifts-ban-on-export-of-non-basmati-white-rice){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet) for wheat, maize and rice, 2008 to 2025; daily closing prices of the nearest hard red winter wheat futures contract of the Kansas City Board of Trade via FinancialModelingPrep, June to September 2010; and the consumer price index of the Russian statistics office (Rosstat) as republished by the Bank for International Settlements, 2009 to 2012. The events come from the sources listed above.

**How the series is built:** the World Bank prices are monthly averages of export prices in US dollars per tonne: US No. 1 hard red winter wheat, US No. 2 yellow maize and Thai white rice with 5% broken grains. The futures price is in US cents per bushel and follows the contract closest to delivery, moving to the next one before it expires. Inflation is the change in consumer prices over the twelve months to each month, for all items.

**What I did to it:** for the comparison of the three grains, each price is divided by its own price of June 2010 and multiplied by 100. For the comparison of the two bans, wheat is set to 100 in July 2010 and rice in June 2023, the last full month before each ban, and both lines run for 30 months. Nothing else is changed: the prices are in dollars of the day.

**Limits:** these are world export prices in dollars. What a family paid for bread in Cairo or Moscow depended on subsidies, exchange rates and the local harvest, and moved far less. The data shows when prices moved, not how much of a move came from the drought and how much from the ban, and the share given to each in the text is a reading of the timing. The Russian inflation rate covers all items, not food alone.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** George Welton, "[The Impact of Russia's 2010 Grain Export Ban](https://www.oxfam.org/en/research/impact-russias-2010-grain-export-ban){:target="_blank"}" (Oxfam Research Report, 2011), on what the ban did to prices inside Russia and to the countries that bought its grain. Will Martin and Kym Anderson, "[Export Restrictions and Price Insulation During Commodity Price Booms](https://econpapers.repec.org/article/oupajagec/v_3a94_3ay_3a2012_3ai_3a2_3ap_3a422-427.htm){:target="_blank"}" (American Journal of Agricultural Economics, 2012), on how bans by exporters add to a rise in world grain prices. Linde Götz, Thomas Glauben and Bernhard Brümmer, "[Wheat export restrictions and domestic market effects in Russia and Ukraine during the food crisis](https://ideas.repec.org/a/eee/jfpoli/v38y2013icp214-226.html){:target="_blank"}" (Food Policy, 2013), on what export controls did to the prices Russian and Ukrainian farmers were paid.

{% include ft-charts-script.html %}

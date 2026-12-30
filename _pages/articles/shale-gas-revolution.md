---
title: "The Shale Gas Revolution: Why US Gas Got Cheap and Europe's Didn't"
seo_title: "The Shale Gas Revolution and the Split in US, European and Asian Gas Prices"
date: 2037-03-10 15:00:00 +0100
last_modified_at: 2037-03-10
permalink: /articles/shale-gas-revolution
excerpt: "In 2005 American gas was dearer than gas in Europe or Japan. Shale wells turned that around: by 2012 Europe paid four times and Japan six times the US price, because gas can't simply cross an ocean."
description: "The shale gas revolution in data: how fracking cut US natural gas prices from 2008 to 2016, why Europe and Japan kept paying oil-linked prices, and the 2022 Freeport fire."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the middle of the 2000s the United States was getting ready to import gas from the rest of the world. A few years later it had so much of its own that it couldn't get rid of it."
cover:
  image: /assets/images/articles/shale-gas-revolution/cover.jpg
  alt: "A tall drilling rig stands on a gravel well pad behind a field of dry grain, with a wooded hill in autumn colours and a blue sky behind it."
  credit: "Drilling rig for a horizontal well into the Marcellus Shale, Upper Fairfield Township, Pennsylvania, October 2012, Ruhrfisch, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Upper_Fairfield_Township_gas_well_2a.JPG"
  position: "50% 60%"
  creator: "Ruhrfisch"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

For most of the twentieth century the gas locked inside shale, a dense rock a mile or more under the ground, was thought too hard to get out. George Mitchell, an oilman from Galveston, spent close to two decades trying anyway in the Barnett Shale near Fort Worth. His company learned to break the rock open with water, sand and chemicals pumped in under high pressure, which is what fracking means, and others then combined it with wells that turn sideways once they reach the rock. By the late 2000s drilling rigs stood between the farms of Pennsylvania, Arkansas and Louisiana. In 2007 shale wells gave 8% of the gas produced in the United States, and by 2013 it was 40%.[^eia]

What did all that gas do to its price, and why did Europe and Japan not get the same deal? In 2005 American gas was the most expensive of the three, and by 2012 it cost about a quarter of the European price and a sixth of the Japanese one. Gas is hard to move across an ocean, and the gas that Europe and Japan bought was still priced off oil, so the glut stayed in America. That makes it a good example of how far a commodity's price depends on how easily it travels. I follow it in the World Bank's monthly gas and oil prices from 2000 to 2016, the share price of the company that built America's first export terminal for shale gas, and daily gas futures in 2022, with gas prices up to December 2025.

## America Went From Shortage to Glut

In the autumn of 2005 Hurricanes Katrina and Rita shut the gas platforms in the Gulf of Mexico, and gas had its most expensive month on record, as told in [the Katrina article](/articles/hurricane-katrina-gas-prices). The worry at the time was that America was running short. Companies built terminals on the Gulf Coast to bring in liquefied gas by ship from Qatar or Trinidad. The shale wells changed that within a few years:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gas = economics.get_commodity_prices(commodity="Natural gas US")
gas.index = gas.index.astype(str)
gas = gas.loc["2000-01":"2025-12"]

fall = gas.loc["2012-04", "Natural gas US"] / gas.loc["2008-06", "Natural gas US"] - 1
december_2025 = gas.loc["2025-12", "Natural gas US"]
```
{% endcapture %}
{% include ft-chart.html id="sgr-us" src="/assets/data/article-charts.json" label="Price of natural gas at Henry Hub in US dollars per million British thermal units, monthly, 2000 to 2016 and 2000 to 2025" code=code_us mcp="In the World Bank commodity price data, what was the monthly price of US natural gas at Henry Hub from January 2000 to December 2025, how much did it fall from June 2008 to April 2012, and what was it in December 2025?" %}

**From June 2008 to April 2012 the American gas price fell by about 85%, to below $2.**

Part of that fall came from the financial crisis, when factories and power stations used less of everything. However, when the economy recovered the gas price stayed down, because every year more wells came on stream and drillers kept finding more gas than the country could use. The price is in dollars per million British thermal units, a unit of heat roughly equal to the gas a house in a cold climate burns in a week or two of winter.

Where does it stand? In December 2025 the same gas cost $4.25. The highest month since 2009 was August 2022, at less than $9, which is well below the peaks of 2005 and 2008.

## Europe and Japan Did Not Follow

Oil costs roughly the same everywhere because a tanker can take it anywhere. Gas needs either a pipeline or a plant that cools it to minus 162 degrees so it can go by ship as liquefied natural gas (LNG), and another plant on the other side to turn it back into gas. America had built its terminals to bring gas in, not to send it out:

{% capture code_regions %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gas = economics.get_commodity_prices(commodity=["Natural gas US", "Natural gas Europe", "Liquefied natural gas Japan"])
gas.index = gas.index.astype(str)
gas = gas.loc["2005-01":"2025-12"]

yearly = gas.groupby(gas.index.str[:4]).mean()
europe_to_us_2012 = yearly.loc["2012", "Natural gas Europe"] / yearly.loc["2012", "Natural gas US"]
japan_to_us_2012 = yearly.loc["2012", "Liquefied natural gas Japan"] / yearly.loc["2012", "Natural gas US"]
```
{% endcapture %}
{% include ft-chart.html id="sgr-regions" src="/assets/data/article-charts.json" label="Natural gas prices in the United States, Europe and Japan in US dollars per million British thermal units, monthly, 2005 to 2016 and 2005 to 2025" code=code_regions mcp="Using the World Bank commodity price data, what were the monthly natural gas prices in the United States, Europe and Japan (LNG) from January 2005 to December 2025, and how many times the US price did Europe and Japan pay on average in 2012?" %}

**In 2012 gas cost four times as much in Europe and six times as much in Japan as in the United States.**

The three prices had moved roughly together until 2008, and in the recession all three fell. After that Europe and Japan went back up and America stayed down. Japan had an extra reason. After the earthquake and the Fukushima accident of March 2011 it shut down most of its nuclear power stations, and its power companies bought far more LNG to make up for them.[^japan] Its price had been rising with oil before that, though, and Fukushima only added to it.

## American Gas Came Loose From Oil

To see why Europe and Japan stayed expensive, it helps to compare gas with oil. A barrel of oil holds about 5.8 million British thermal units of heat, so one can ask what the same heat cost as gas, as a share of what it cost as oil. At 100% the two were equally expensive. Japan buys most of its LNG on long contracts with a price that follows crude oil a few months later, and in Europe many of the older contracts worked the same way:[^csis]

{% capture code_oil %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Natural gas US", "Liquefied natural gas Japan", "Crude oil average"])
prices.index = prices.index.astype(str)
prices = prices.loc["2000-01":"2016-12"]

# the price of a million British thermal units as oil: a barrel holds about 5.8 of them
oil_per_mmbtu = prices["Crude oil average"] / 5.8
gas_to_oil = prices[["Natural gas US", "Liquefied natural gas Japan"]].div(oil_per_mmbtu, axis=0)
```
{% endcapture %}
{% include ft-chart.html id="sgr-oil" src="/assets/data/article-charts.json" label="Price of gas as a share of the price of the same energy as crude oil, United States and Japan, monthly, 2000 to 2016" code=code_oil mcp="Using the World Bank commodity price data, divide the monthly US natural gas price and the Japanese LNG price by the average crude oil price per barrel divided by 5.8, from January 2000 to December 2016. What were the yearly averages of both in 2005 and 2012?" %}

**By 2012 American gas cost about a sixth of the same energy as oil, while Japan's LNG still cost about nine-tenths.**

Before shale the two had been close in America as well. After it, heat from gas was so much cheaper than heat from oil that drillers moved their rigs to shale fields that also held oil, which in turn helped to bring about [the oil price crash of 2014](/articles/oil-price-crash-2014). In Japan nothing like this happened, because the contracts tied the price of its gas to oil whatever the supply of gas looked like. That is the main reason the gap with America stayed so wide as long as oil was above $90 a barrel.

## An Import Terminal Turned Into an Export Terminal

Cheniere Energy is a good example of how fast the picture changed. It built Sabine Pass on the Louisiana coast to receive LNG from abroad, and the terminal opened in 2008, just as the shale gas came in and made it close to useless.[^sabine] Cheniere then asked for permission to do the opposite, and in 2011 the government allowed it to cool American gas and sell it to any country. From that permit to the first ship took almost five years:

{% capture code_cheniere %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LNG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)

cheniere = toolkit.get_historical_data(period="monthly")["Close"]
cheniere.index = cheniere.index.astype(str)

high = cheniere.loc[:"2008-12"].max()
low = cheniere.loc["2008-01":"2010-12"].min()
fall = low / high - 1
```
{% endcapture %}
{% include ft-chart.html id="sgr-cheniere" src="/assets/data/article-charts.json" label="Share price of Cheniere Energy in US dollars, monthly closing price, log scale, 2005 to 2016 and 2005 to 2025" code=code_cheniere mcp="What was the monthly closing share price of Cheniere Energy (LNG) from January 2005 to December 2025, how far did it fall from its 2006 high to its low of 2009, and what was it in December 2025?" %}

**Cheniere's shares lost more than nine-tenths of their value by 2009, and by 2015 they were worth more than 40 times their low.**

The first cargo of shale gas left Sabine Pass on 24 February 2016, on the ship Asia Vision, bound for Brazil.[^sabine] By then the gap between America and the rest of the world had already narrowed a lot, and the exports had little to do with it. Oil had halved from 2014, and the prices of Europe and Japan came down with it. In 2016 Europe paid less than twice the American price, against four times in 2012. More terminals followed Sabine Pass, and in 2023 the United States sold more LNG abroad than any other country.[^largest] In December 2025 a Cheniere share closed at about $194.

## Then and Now: When Freeport Burned, American Gas Fell

Exports linked the American price to the rest of the world, but only as far as the terminals reach. On 8 June 2022, with Europe already short of gas after Russia's invasion of Ukraine, a fire broke out at Freeport LNG on the Texas coast, which handled about a sixth of America's exports.[^freeport] On 14 June the company said it would not be fully back before the end of the year.[^ogj] The gas that should have gone to Europe stayed in Texas:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NGUSD", "TTF=F"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-05-02", end_date="2022-08-31", benchmark_ticker=None)

futures = toolkit.get_historical_data()["Close"]
futures.index = futures.index.astype(str)

# the last close before the fire = 100
indexed = futures / futures.loc["2022-06-07"] * 100
```
{% endcapture %}
{% include ft-chart.html id="sgr-then-now" src="/assets/data/article-charts.json" label="Henry Hub and Dutch TTF natural gas futures, daily closing price, 7 June 2022 = 100, 2 May to 31 August 2022" code=code_then_now mcp="What were the daily closing prices of Henry Hub natural gas futures (NGUSD) and Dutch TTF gas futures (TTF=F) from 2 May to 31 August 2022 with 7 June 2022 set to 100, and where were both on 30 June 2022?" %}

**Three weeks after the fire, American gas futures were down by more than 40%, and Europe's were up by more than 80%.**

Europe had a second blow that same week, as Russia cut the flow through the Nord Stream pipeline, so not all of its rise came from Texas. The American fall did. With fewer ships to fill, the gas had nowhere to go, the same thing that had kept it cheap before 2016 on a smaller scale. The story of Europe's winter is told in [the 2022 European gas crisis](/articles/europe-gas-prices-2022). Freeport sent its first cargo again in February 2023.

For anyone who follows gas, the series to watch next to the prices is how much the export terminals can ship. While they run at full capacity, a cold winter in Europe or Asia reaches the American price only a little, and an outage cuts America off even further. In December 2025 American gas still cost less than half of the European price, more than a decade after the first cargo left Louisiana.

[^eia]: [U.S. Energy Information Administration, "Shale gas provides largest share of U.S. natural gas production in 2013", 25 November 2014](https://www.eia.gov/todayinenergy/detail.php?id=18951){:target="_blank"}
[^japan]: [U.S. Energy Information Administration, "Japanese power companies using more LNG to generate electricity", 29 July 2011](https://www.eia.gov/todayinenergy/detail.php?id=2430){:target="_blank"}
[^csis]: [Nikos Tsafos, "Oil Still Drives Asian LNG Prices", Center for Strategic and International Studies, 19 June 2019](https://www.csis.org/blogs/energy-headlines-versus-trendlines/oil-still-drives-asian-lng-prices){:target="_blank"}
[^sabine]: [U.S. Energy Information Administration, "Ten years after first Sabine Pass cargo, U.S. LNG exports are still on the rise", 24 February 2026](https://www.eia.gov/todayinenergy/detail.php?id=67224){:target="_blank"}
[^largest]: [U.S. Energy Information Administration, "The United States was the world's largest liquefied natural gas exporter in 2023", 1 April 2024](https://www.eia.gov/todayinenergy/detail.php?id=61683){:target="_blank"}
[^freeport]: [U.S. Energy Information Administration, "Fire causes shutdown of Freeport liquefied natural gas export terminal", 23 June 2022](https://www.eia.gov/todayinenergy/detail.php?id=52859){:target="_blank"}
[^ogj]: [Oil & Gas Journal, "Full return of Freeport LNG operations not expected until late 2022", 14 June 2022](https://www.ogj.com/pipelines-transportation/lng/article/14278199/full-return-of-freeport-lng-operations-not-expected-until-late-2022){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet) for natural gas in the United States, Europe and Japan and for crude oil, 2000 to 2025; monthly closing prices of Cheniere Energy shares via FinancialModelingPrep, 2005 to 2025; and daily closing prices of the nearest Henry Hub natural gas future via FinancialModelingPrep and of the nearest Dutch TTF future via Yahoo Finance, May to August 2022. The events come from the sources listed above.

**How the series is built:** the gas prices are monthly averages in US dollars per million British thermal units. The US price is Henry Hub in Louisiana. The European price is the average price of imported gas at Europe's borders until March 2015 and the Dutch TTF hub from April 2015. The Japanese price is the average import price of LNG, shipping included. The oil price is the World Bank's average of Brent, Dubai and WTI per barrel.

**What I did to it:** to compare gas with oil, the oil price per barrel is divided by 5.8, the heat in a barrel in million British thermal units, and the gas price is divided by the result. The comparisons between regions in the text use the average of each calendar year. For the Freeport chart each future is divided by its close of 7 June 2022 and multiplied by 100, because the American future is in dollars per million British thermal units and the Dutch one in euros per megawatt-hour. All prices are in money of the day, not adjusted for inflation.

**Limits:** the data shows when the prices split, not how much of the split came from shale and how much from the recession, the oil price or Fukushima, and my reading of it rests on the timing. The European series changes its basis in 2015, at the time when the gap with America was closing, so the narrowing of that year is partly a change of measure. In June 2022 the European price moved with the Nord Stream cuts as well as with Freeport. The Cheniere share price is one company's and says nothing about the industry as a whole.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Paul L. Joskow, "[Natural Gas: From Shortages to Abundance in the United States](https://ideas.repec.org/a/aea/aecrev/v103y2013i3p338-43.html){:target="_blank"}" (American Economic Review, 2013), on how American gas went from shortage to plenty. Catherine Hausman and Ryan Kellogg, "[Welfare and Distributional Implications of Shale Gas](https://www.brookings.edu/articles/welfare-and-distributional-implications-of-shale-gas/){:target="_blank"}" (Brookings Papers on Economic Activity, 2015), on who gained and who lost from the lower gas price. Rabah Arezki, Thiemo Fetzer and Frank Pisch, "[On the comparative advantage of U.S. manufacturing: Evidence from the shale gas revolution](https://ideas.repec.org/a/eee/inecon/v107y2017icp34-59.html){:target="_blank"}" (Journal of International Economics, 2017), on what cheap gas did for American factories.

{% include ft-charts-script.html %}

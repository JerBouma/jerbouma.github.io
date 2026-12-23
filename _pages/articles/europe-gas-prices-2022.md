---
title: "Europe's 2022 Gas Price Spike: 23 Times the 2019 Level"
seo_title: "Why Did Gas Prices Rise in Europe in 2022? The Data"
date: 2032-05-18 15:00:00 +0200
last_modified_at: 2030-04-23
permalink: /articles/europe-gas-prices-2022
excerpt: "In 2022 Russia stopped sending most of its gas to Europe and the price went higher than ever before, yet the winter that followed was far milder than that price suggested."
description: "Why gas prices rose in Europe in 2022, in data: TTF at €339.20 on 26 August 2022, 23 times its 2019 average, inflation of 10.6% and a winter that cost 0.3% of output."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For decades much of Europe heated its homes and ran its factories on gas from Russia. In 2022 that gas stopped coming, and nobody knew whether there would be enough to get through the winter."
cover:
  image: /assets/images/articles/europe-gas-prices-2022/cover.jpg
  alt: "A red-hulled ship covered in pipes, cranes and a white bridge is moored behind a fence and dry grass under a grey sky, with wind turbines behind it: the floating gas terminal in the Dutch port of Eemshaven."
  credit: "The floating storage and regasification vessel Eemshaven LNG in Eemshaven, the Netherlands, 29 October 2022, Uberprutser, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lng_terminal_boot.jpg"
  position: "50% 50%"
  creator: "Uberprutser"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

At the end of 2021 few Europeans had ever looked at the price of gas on a trading screen. It was simply part of the bill, and a large part of that gas came by pipeline from Russia, which supplied 45% of the gas the European Union imported that year.[^ec] Then Russia invaded Ukraine, and over the following months it turned off most of that supply. Gas that arrives by pipeline can only be replaced by gas that arrives by ship, and Europe had to outbid the rest of the world for every cargo it could get.

What does a market do when it believes a whole continent might run short of a fuel it heats its homes with? I follow the price from the calm of 2019 to the summer of 2022 and through the winter that everybody feared. For that I use the daily Dutch gas price, the World Bank's monthly gas prices back to 1960 and Eurostat's figures on inflation, output and jobs. The story ends with the closing of the last pipeline route through Ukraine at the start of 2025.

## The Squeeze Began Before the War

In 2021 economies were opening up again after the pandemic, and the demand for gas came back faster than the supply. Europe went into the autumn with little gas in its storage sites, which the European Central Bank names as one of the reasons the price climbed that year.[^ecb] The price everyone quotes is TTF, the Title Transfer Facility, the Dutch trading point where gas for north-west Europe changes hands. Within a year it went from calm to panic, in three steps:

{% capture code_ttf %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TTF=F"], start_date="2017-10-01", end_date="2025-12-31", benchmark_ticker=None)

# the front-month Dutch TTF gas future in euros per megawatt-hour
historical = toolkit.get_historical_data()
historical.index = historical.index.astype(str)
ttf = historical["Close"].squeeze().dropna()

spike = ttf.loc["2021-01-04":"2023-12-29"]

average_2019 = ttf.loc["2019-01-01":"2019-12-31"].mean()
times_the_2019_average = spike.max() / average_2019
largest_daily_rise = spike.pct_change().max()
days_above_100_in_2022 = (ttf.loc["2022-01-01":"2022-12-31"] > 100).sum()
```
{% endcapture %}
{% include ft-chart.html id="gas-ttf" src="/assets/data/article-charts.json" label="Dutch TTF natural gas front-month future, daily settlement, euros per megawatt-hour, 4 January 2021 to 29 December 2023, and from 2 January 2018" code=code_ttf mcp="What was the daily closing price of the Dutch TTF natural gas future (TTF=F) from 4 January 2021 to 29 December 2023, and on which day was it highest?" %}

**At its peak in late August 2022, gas cost more than twenty times what it had cost on average in 2019.**

The first step came in December 2021, two months before the invasion, when the price shot up to many times its level at the start of that year and then fell back over the new year. The second came on the day Russian troops crossed into Ukraine, when the price rose by half. No pipeline had been cut yet, so traders were putting a price on a risk, and by June most of that rise had gone again.

The third step was the cut itself. Gazprom, the Russian state gas company, reduced the flow through Nord Stream 1, the pipeline under the Baltic Sea to Germany, in June 2022 and halted it entirely at the end of August.[^brookings] On 26 August 2022 the price settled at €339.20 per megawatt-hour, the highest of the whole episode.

## Gas Cannot Simply Be Sent Elsewhere

Oil costs roughly the same everywhere because a tanker can take it anywhere, which is why [the fall in the oil price of 2014](/articles/oil-price-crash-2014) reached every importer at once. Gas needs either a pipeline, or a plant that cools it into liquefied natural gas (LNG), a special ship and a terminal that turns it back into gas. The United States produces plenty of its own gas but could only ship abroad as much as its plants could cool, and Europe had too few terminals to land all it now needed. So the world's gas markets drifted apart:

{% capture code_regions %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)

# monthly averages in US dollars per million British thermal units
gas = commodities[["Natural gas Europe", "Natural gas US", "Liquefied natural gas Japan"]]
prices = gas.loc["2019-01":"2024-12"]

europe_over_united_states = gas["Natural gas Europe"] / gas["Natural gas US"]
average_2015_to_2019 = europe_over_united_states.loc["2015-01":"2019-12"].mean()
average_2022 = europe_over_united_states.loc["2022-01":"2022-12"].mean()
months_europe_above_japan = gas["Natural gas Europe"] > gas["Liquefied natural gas Japan"]
```
{% endcapture %}
{% include ft-chart.html id="gas-regions" src="/assets/data/article-charts.json" label="Natural gas prices in Europe, the United States and Japan, monthly average, US dollars per million British thermal units, January 2019 to December 2024, and the European price as a multiple of the American" code=code_regions mcp="What were the monthly World Bank prices of natural gas in Europe and the United States and of liquefied natural gas in Japan from January 2019 to December 2024, and how many times the American price was the European one in August 2022?" %}

**In the summer of 2022 gas in Europe cost about eight times as much as in the United States.**

Before the crisis European gas had cost about twice the American price. The American price rose as well, but far less, because there was no quick way for more of that gas to cross the Atlantic.

Japan shows where the ships went. It buys most of its gas as LNG on long contracts tied to the oil price, and before 2021 it usually paid more than Europe. From the middle of 2021 to the end of 2022 Europe paid more in every single month. The cargoes that could go either way went to the buyer who paid most, and buyers who could not pay that much went without. The data does not show who they were, but any buyer a ship could reach had to compete with the price set in Europe.

## No Month Since 1960 Came Close

Europe had lived through the oil crises of the 1970s and the commodity boom that ended in 2008, and even after allowing for inflation none of them had made gas this expensive:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)
europe = commodities["Natural gas Europe"]

consumer_prices = economics.get_consumer_price_index(countries=["United States"], period="monthly")
consumer_prices.index = consumer_prices.index.astype(str)
consumer_prices = consumer_prices["United States"].interpolate()

# every month in the dollars of August 2022
real = (europe / consumer_prices * consumer_prices.loc["2022-08"]).loc["1960-01":"2024-12"]

# how unusual was August 2022 in the history up to that month?
econometrics = Econometrics(data=pd.DataFrame({"Real European gas price": real.loc[:"2022-08"]}))
significance = econometrics.get_level_significance()

previous_record = real.loc[:"2020-12"].max()
times_the_previous_record = real.loc["2022-08"] / previous_record

# a barrel of oil holds about as much energy as 5.8 million British thermal units of gas
per_barrel = pd.DataFrame({"European gas": europe * 5.8, "Brent": commodities["Crude oil Brent"]}).loc["2000-01":"2024-12"]
```
{% endcapture %}
{% include ft-chart.html id="gas-real" src="/assets/data/article-charts.json" label="European natural gas price, monthly average, US dollars per million British thermal units in prices of August 2022, January 1960 to December 2024, and per barrel of oil equivalent next to Brent crude oil from January 2000" code=code_real mcp="What was the World Bank's monthly European natural gas price from January 1960 to December 2024 deflated with US consumer prices, and how did August 2022 compare with the highest month before 2021?" %}

**After inflation, the price of August 2022 was about three times the highest month before it.**

That old record dates from the end of 2008, when European gas was still sold on long contracts tied to the price of oil, and oil had peaked that summer. Oil also gives a second yardstick. In the 2010s a given amount of energy had been cheaper to buy as gas than as oil, but in August 2022 gas cost about four times as much as oil.

So the war made one fuel in one region extremely expensive, and energy in general far less so. For a company that could switch to oil, or move production to another continent, the price was a strong reason to do so. For a household with a gas boiler it was simply the bill.

## The Bill Reached Every Household

Few households buy gas on an exchange. The wholesale price reached them through their gas and electricity contracts, at a speed that depended on where they lived, and from there it spread to everything that needs energy to be made or moved:

{% capture code_inflation %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

countries = ["Euro Area", "Netherlands", "Italy", "Germany", "Spain", "France"]

# change of the harmonised index on the same month a year earlier
inflation = {}
for measure in ["all", "energy", "core"]:
    rates = economics.get_inflation_rate(countries=countries, period="monthly", measure=measure)
    rates.index = rates.index.astype(str)
    inflation[measure] = rates.loc["2019-01":"2024-12"]

euro_area = pd.DataFrame({measure: inflation[measure]["Euro Area"] for measure in inflation})
energy_by_country = inflation["energy"].drop(columns="Euro Area")

peaks = euro_area.idxmax(), euro_area.max()
gap_to_core = euro_area["all"] - euro_area["core"]
```
{% endcapture %}
{% include ft-chart.html id="gas-inflation" src="/assets/data/article-charts.json" label="Euro area consumer price inflation for all items, energy and the core index, change on a year earlier, January 2019 to December 2024, and energy inflation in the Netherlands, Italy, Germany, Spain and France" code=code_inflation mcp="What was euro area inflation for all items, energy and the core index in each month from January 2019 to December 2024 according to Eurostat, and in which months did each peak?" %}

**Inflation in the euro area reached 10.6% in October 2022, the highest since the series began in the late 1990s.**

Energy prices led. Core inflation, the rate without energy, food, alcohol and tobacco, followed more slowly and only peaked in the spring of 2023, just as energy prices dropped below their level of a year before. That order made the job of the European Central Bank a hard one. A shock that began in one commodity took about a year to work through to other prices, and it was still doing so after its cause had gone.

Next to that, the same wholesale price arrived very differently from one country to the next. Energy prices for households rose far more in Italy and the Netherlands than in France, and the European Central Bank puts such gaps down to how prices are passed on: taxes and network costs in the bill, regulated or market prices, and how long contracts run.[^ecb]

## Europe Used Less and Got Through the Winter

In August 2022 the question was whether there would be enough gas to get through the winter at all. The European Union set itself a voluntary target to use less gas until the end of March, and a minimum level to which its storage had to be filled before the cold set in. It also took in a record amount of LNG.[^iea] Germany alone used a fifth less gas in 2022.[^brookings] The price had already turned before the winter began, and by the summer of 2023 it was more than nine-tenths below its peak. The recession that many had expected was barely one at all:

{% capture code_winter %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

# real GDP, change on the previous quarter
growth = economics.get_gross_domestic_product_growth(countries=["Euro Area", "Germany", "United States"])
growth.index = growth.index.astype(str)
growth = growth.loc["2021Q1":"2023Q4"]

two_quarters = (1 + growth.loc["2022Q4":"2023Q1", "Euro Area"]).prod() - 1
germany_to_end_2023 = (1 + growth.loc["2022Q4":"2023Q4", "Germany"]).prod() - 1

# export prices over import prices, average of January to June 2021 = 100
terms_of_trade = economics.get_terms_of_trade(countries=["Euro Area", "Germany", "Italy"], period="monthly")
terms_of_trade.index = terms_of_trade.index.astype(str)
terms_of_trade = (terms_of_trade / terms_of_trade.loc["2021-01":"2021-06"].mean() * 100).loc["2019-01":"2023-12"]

unemployment = economics.get_unemployment_rate(countries=["Euro Area", "Germany"], period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["2019-01":"2023-12"]
```
{% endcapture %}
{% include ft-chart.html id="gas-winter" src="/assets/data/article-charts.json" label="Real GDP growth on the previous quarter in the euro area and Germany, first quarter of 2021 to fourth quarter of 2023, the terms of trade of the euro area, Germany and Italy, and the unemployment rate, January 2019 to December 2023" code=code_winter mcp="What was quarterly real GDP growth in the euro area and Germany from the first quarter of 2021 to the fourth quarter of 2023, and what were the terms of trade and the unemployment rate of both in August 2022 and June 2023?" %}

**Output in the euro area shrank by a few tenths of a percent over two quarters, while unemployment kept falling.**

By the rule of thumb that two falling quarters make a recession, this was one, and about the mildest one the rule allows. Unemployment even reached its lowest level since the series began in 2000. My reading is that the price did most of the work itself, by making gas too expensive to burn wherever anything else would do. These figures show the outcome, though, and can't tell how much was due to the price, the policy or the weather.

The bill was paid in another way. The terms of trade of the euro area, its export prices divided by its import prices, fell by almost a tenth, so the same exports bought that much less from abroad. That income went to the countries selling the gas, and by the summer of 2023 the terms of trade had almost fully recovered.

Germany is a warning against calling the episode harmless. Its output fell in three quarters in a row and at the end of 2023 it was still lower than before the winter. From these figures I can't say how much of that is down to gas, because interest rates rose in the same quarters.

## Then and Now: The Last Route Through Ukraine Closed on Schedule

Two years later another route for Russian gas closed, this time on a date everybody knew in advance. The agreement under which Russian gas crossed Ukraine by pipeline expired at the end of 2024, and by then Russia had become a much smaller part of Europe's supply.[^ec] The price moved, but only for a few weeks:

{% capture code_transit %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["TTF=F"], start_date="2017-10-01", end_date="2025-12-31", benchmark_ticker=None)

historical = toolkit.get_historical_data()
historical.index = historical.index.astype(str)
ttf = historical["Close"].squeeze().dropna()

later = ttf.loc["2024-01-02":"2025-12-31"]

rise_after_the_transit_ended = later.loc["2025-01-01":].max() / later.loc["2024-12-31"] - 1
share_of_the_2022_peak = later.loc["2025-01-01":].max() / ttf.max()
change_over_2025 = later.iloc[-1] / later.loc["2024-12-31"] - 1

economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

energy_inflation = economics.get_inflation_rate(countries=["Euro Area"], period="monthly", measure="energy")
energy_inflation.index = energy_inflation.index.astype(str)
energy_inflation = energy_inflation.loc["2024-01":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="gas-transit" src="/assets/data/article-charts.json" label="Dutch TTF natural gas front-month future, daily settlement, euros per megawatt-hour, 2 January 2024 to 31 December 2025, and euro area energy inflation, January 2024 to December 2025" code=code_transit mcp="What was the daily closing price of the Dutch TTF natural gas future (TTF=F) from 2 January 2024 to 31 December 2025, and what was euro area energy inflation in each month of 2025?" %}

**The price rose by about a fifth in the weeks after the transit ended, and that was as high as it went.**

Even at that high it was only about a sixth of the peak of 2022. What had changed was what the market knew. In 2022 nobody knew how much gas would be missing or for how long, and there were not enough terminals to land the replacement. This time the date and the volume were known, and the terminals that the first winter lacked had been built or hired. The price ended 2025 at €28.16 per megawatt-hour, about 40% lower than a year before, and in December 2025 energy for households in the euro area cost a little less than a year earlier.

For anyone who has to judge the next supply scare, 2022 leaves two measures worth watching, and both compare one price with another. The first is the European gas price against the American one, which shows whether the cargoes are getting through. The second is gas against oil for the same amount of energy, because a fuel that costs several times its substitute loses every buyer who can switch. Neither can tell how long a shock will last, and in 2022 the market's answer to that question was wrong by a wide margin within a year.

[^ec]: [European Commission, security of gas supply](https://energy.ec.europa.eu/topics/energy-security/security-gas-supply_en){:target="_blank"}
[^ecb]: [Kuik, Adolfsen, Lis and Meyler, ECB Economic Bulletin, Issue 4/2022](https://www.ecb.europa.eu/pub/economic-bulletin/articles/2022/html/ecb.ebart202204_01~7b32d31b29.en.html){:target="_blank"}
[^brookings]: [Moll, Schularick and Zachmann, Brookings Papers on Economic Activity, Fall 2023](https://www.brookings.edu/articles/the-power-of-substitution-the-great-german-gas-debate-in-retrospect/){:target="_blank"}
[^iea]: [International Energy Agency, Gas Market Report Q4 2022](https://www.iea.org/reports/gas-market-report-q4-2022/securing-natural-gas-supply-in-times-of-crisis){:target="_blank"}

### Data and method

**Source:** the front-month Dutch TTF natural gas future of ICE Endex, daily settlement prices from Yahoo Finance, 2 January 2018 to 31 December 2025; the natural gas and Brent prices of the World Bank's [commodity price data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}, monthly, January 1960 to December 2025; the US consumer price index as the Bank for International Settlements republishes it; and Eurostat's harmonised index of consumer prices, quarterly national accounts, industrial producer and import prices and unemployment rate, 2019 to 2025.

**How the series is built:** the TTF price is the settlement of the contract for delivery in the next calendar month, in euros per megawatt-hour. The World Bank's European gas price is the monthly average of TTF in US dollars per million British thermal units, and before the TTF market existed an average import price at the border. Its American price is the spot price at Henry Hub and its Japanese price the average price of LNG at import. Inflation is the change of an index on the same month a year earlier, and GDP growth the change on the previous quarter, seasonally adjusted and not annualised.

**What I did to it:** I divided the European price by the American one to get the multiple. For the real price I divided each month by the US consumer price index and multiplied by the index of August 2022, after filling eight missing months of 1960 and 1961 on a straight line. For the price per barrel of oil I multiplied the gas price by 5.8. The terms of trade are rebased to the average of January to June 2021. Output over several quarters is the product of the quarterly changes. The position of August 2022 in its own history comes from the level significance of the Econometrics module, which gives the percentile and rank of the last value of a series.

**Limits:** the front-month price is what gas for next month cost on the exchange, and few households or companies paid it, because most bought on longer contracts. Before about 2010 the European series followed oil-indexed contracts, so its level compares with later years and its monthly movement does not. A US price index is a rough deflator for a price paid in Europe. The quarterly accounts of 2022 and 2023 have been revised several times and will differ from what was published then.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Benjamin Moll, Moritz Schularick and Georg Zachmann, "[The Power of Substitution: The Great German Gas Debate in Retrospect](https://www.brookings.edu/articles/the-power-of-substitution-the-great-german-gas-debate-in-retrospect/){:target="_blank"}" (Brookings Papers on Economic Activity, Fall 2023), on why the German economy adapted better than was predicted. Gabriel Di Bella and others, "[Natural Gas in Europe: The Potential Impact of Disruptions to Supply](https://www.imf.org/en/Publications/WP/Issues/2022/07/18/Natural-Gas-in-Europe-The-Potential-Impact-of-Disruptions-to-Supply-520934){:target="_blank"}" (IMF Working Paper, July 2022), written before the cut, on how much Russian gas could be replaced. Friderike Kuik, Jakob Feveile Adolfsen, Eliza Magdalena Lis and Aidan Meyler, "[Energy price developments in and out of the COVID-19 pandemic: from commodity prices to consumer prices](https://www.ecb.europa.eu/pub/economic-bulletin/articles/2022/html/ecb.ebart202204_01~7b32d31b29.en.html){:target="_blank"}" (ECB Economic Bulletin, Issue 4/2022), on how wholesale energy prices reach the consumer.

{% include ft-charts-script.html %}

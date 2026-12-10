---
title: "Europe's 2022 Gas Price Spike: 23 Times the 2019 Level"
seo_title: "Why Did Gas Prices Rise in Europe in 2022? The Data"
date: 2030-04-23 15:00:00 +0200
last_modified_at: 2030-04-23
permalink: /articles/europe-gas-prices-2022
excerpt: "On 26 August 2022 European gas settled at €339.20 per megawatt-hour, 23 times its 2019 average. Nine months later it was 93.2% lower, and the euro area had lost 0.3% of output over two quarters."
description: "Why gas prices rose in Europe in 2022, in data: TTF at €339.20 on 26 August 2022, 23 times its 2019 average, inflation of 10.6% and a winter that cost 0.3% of output."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Russia supplied 45% of the gas the European Union imported, and in 2022 most of it stopped coming. The price said a winter without heating was possible. The winter itself turned out differently."
key_points:
  - "The Dutch TTF gas price settled at €339.20 per megawatt-hour on 26 August 2022, 23 times its 2019 average of €14.60, and it had already reached €180.27 on 21 December 2021, two months before Russia invaded Ukraine."
  - "Europe paid $70.04 per million British thermal units in August 2022, eight times the American price and 3.2 times its own previous record after inflation, and energy prices took euro area inflation to 10.6% in October 2022."
  - "The spike ended without a shortage: on 1 June 2023 the price was €23.10, 93.2% below the peak, after euro area output had fallen 0.3% over two quarters and unemployment had gone down to 6.5%."
cover:
  image: /assets/images/articles/europe-gas-prices-2022/cover.jpg
  alt: "A red-hulled ship covered in pipes, cranes and a white bridge is moored behind a fence and dry grass under a grey sky, with wind turbines behind it: the floating gas terminal in the Dutch port of Eemshaven."
  credit: "The floating storage and regasification vessel Eemshaven LNG in Eemshaven, the Netherlands, 29 October 2022, Uberprutser, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lng_terminal_boot.jpg"
  position: "50% 50%"
  creator: "Uberprutser"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On Friday 26 August 2022 the benchmark price of natural gas in Europe, the Dutch TTF contract for delivery in the next month, settled at €339.20 per megawatt-hour. In 2019 the same contract had averaged €14.60, so the price was 23 times as high as three years before.

Why did gas prices rise in Europe in 2022? Russia had supplied [45% of the gas the European Union imported](https://energy.ec.europa.eu/topics/energy-security/security-gas-supply_en){:target="_blank"} in 2021, and during 2022 those flows were cut step by step. Gas that arrives by pipeline can only be replaced by gas that arrives by ship, and Europe had to outbid the rest of the world for it. It matters because a price like this is what a market does when it believes a physical shortage is possible, and the shortage did not come. I follow the episode from 2019 to 2023 with the daily TTF price, the World Bank's monthly gas prices from 1960 and Eurostat's figures on inflation, output and unemployment, and set it next to the end of Russian gas transit through Ukraine in 2025.

## The Price Was Already at €180 Two Months Before the Invasion

The rise came in three steps, and the first had nothing to do with a war. TTF, the Title Transfer Facility, is the Dutch trading point where gas for north-west Europe is priced. Its front-month contract by day:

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

**On 21 December 2021, two months before the invasion of Ukraine, TTF settled at €180.27, nine times the €19.84 of 4 January that year.** The European Central Bank's account of that year names [low gas storage levels in Europe](https://www.ecb.europa.eu/pub/economic-bulletin/articles/2022/html/ecb.ebart202204_01~7b32d31b29.en.html){:target="_blank"} next to demand that came back after the pandemic. The price fell again before the year was over, and on 23 February 2022 it was €88.89, which was still six times the 2019 average.

The second step was the invasion itself. On 24 February 2022 the price rose 51.1% in one day to €134.32, the largest daily rise of these three years, and on 7 March it reached €227.20. The cuts to the pipelines came later, so this step priced a risk. By 13 June the price was back at €83.40.

The third step was the cut that the market had priced in March. Gazprom [reduced the flow through the Nord Stream 1 pipeline by 40% in June 2022 and halted it entirely at the end of August](https://www.brookings.edu/articles/the-power-of-substitution-the-great-german-gas-debate-in-retrospect/){:target="_blank"}. Between 13 June and 26 August the price went up to four times its level, and over the whole of 2022 it settled above €100 on 167 of 251 trading days.

## Europe Paid Eight Times the American Price

Oil costs roughly the same everywhere because a tanker can take it anywhere, which is why [the fall in the oil price of 2014](/articles/oil-price-crash-2014) reached every importer at once. Gas needs a pipeline, or a plant that cools it into liquefied natural gas (LNG), a special ship and a terminal that turns it back into gas. The monthly prices in Europe, the United States and Japan show how far the three markets were apart:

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

**In August 2022 gas cost $70.04 per million British thermal units in Europe and $8.79 in the United States, eight times as much.** Between 2015 and 2019 the European price had averaged 2.2 times the American one, and over 2022 it averaged 6.4 times. The United States produces its own gas and could not export more than its LNG plants could cool, so its price rose to 3.4 times its 2019 average while the European price rose to 14.6 times.

Japan shows where the ships went. Its imports follow long-term contracts tied to the oil price, and before 2021 it had paid more than Europe in most months. From June 2021 to December 2022 Europe paid more than Japan in every month, 19 in a row. That is what replacing a pipeline looks like in prices: the cargoes that could go either way went to the buyer who paid most, and the buyers who could not pay went without. The dataset does not show who those were, but the price that cleared the market was set in Europe and paid everywhere a ship could go.

## After Inflation the Peak Was 3.2 Times the Old Record

How unusual was $70? The World Bank's European series starts in January 1960, so the level can be set against 752 months of its own history. I put every month in the dollars of August 2022, and in the second tab I express the gas price per barrel of oil, by the energy it holds:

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

**August 2022 is the highest of the 752 months, at 3.2 times the previous record: the $15.81 of November 2008, which is $22.04 in the dollars of August 2022.** The price was above that old record in each of the 16 months from September 2021 to December 2022. Over 1960 to 2020 the real price had averaged $7.79.

Oil gives a second yardstick. A barrel of oil holds about as much energy as 5.8 million British thermal units of gas, so $70.04 is $406 for a barrel's worth of energy. Brent crude oil cost $98.60 in that month. Between 2010 and 2019 the same amount of energy had cost 0.6 times as much in European gas as in Brent, and in August 2022 it cost 4.1 times as much.

So the war made one fuel in one region this expensive, and energy in general far less. For a company that could switch to oil or move production to another continent the price was a strong reason to do so, and for a household with a gas boiler it was simply the bill.

## Energy Prices Rose 44.3% and Inflation Reached 10.6%

Wholesale gas reaches consumers through their gas and electricity contracts, with a delay that differs per country. Eurostat's harmonised index splits consumer prices into energy and the rest, and core inflation is the index without energy, food, alcohol and tobacco. Energy led and the core followed:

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

**Energy prices in the euro area were 44.3% higher in March 2022 than a year before, and inflation for all items peaked at 10.6% in October 2022.** Before 2021 the highest rate in a series that starts in 1997 was 4.1%, in July 2008. Core inflation was 5.0% in October 2022, so 5.6 percentage points of the 10.6% came from energy and food.

The order of the peaks is the part a rate setter had to deal with. Energy inflation turned negative in March 2023, and that was the month in which core inflation peaked, at 5.7%. All items were back under 3% in October 2023, with core inflation at 4.2%. A shock that began in one commodity took a year to work through the other prices, and it was still doing so when its cause had gone.

The second tab shows how differently the same wholesale price arrived. Energy inflation peaked at 33.8% in France, 44.2% in Germany, 71.7% in Italy and 113.8% in the Netherlands. The European Central Bank puts such gaps down to [how wholesale prices are passed through](https://www.ecb.europa.eu/pub/economic-bulletin/articles/2022/html/ecb.ebart202204_01~7b32d31b29.en.html){:target="_blank"}: taxes and network costs in the bill, regulated or market prices, and how long contracts run. The Dutch figure is also partly one of measurement, which the chart's note explains.

## The Winter Cost 0.3% of Output and No Jobs

In August 2022 the question was whether there would be enough gas to get through the winter at all. Output, the terms of trade (export prices divided by import prices) and unemployment show what the winter did to the economy:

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

**Euro area output fell 0.1% in the fourth quarter of 2022 and 0.2% in the first quarter of 2023, 0.3% together, and unemployment went from 6.7% in August 2022 to 6.5% in March 2023.** That 6.5% is the lowest rate in a series that starts in 2000. By the rule of thumb of two falling quarters that is a recession, and about the mildest one the rule allows.

The gas price had turned before the winter began. It was €76.31 on the last trading day of 2022 and €23.10 on 1 June 2023, which is 93.2% below the peak. The European Union had set itself [a voluntary target to use 15% less gas](https://www.iea.org/reports/gas-market-report-q4-2022/securing-natural-gas-supply-in-times-of-crisis){:target="_blank"} between 1 August 2022 and 31 March 2023 and a minimum filling level of 80% for its storage at the start of the winter, and it took in a record amount of LNG. Germany alone used 20% less gas in 2022, according to the Brookings paper cited above. My reading is that the price did most of this work itself, by making gas too expensive to burn where anything else would do. These series show the outcome and can't split it between the price, the policy and the weather.

The bill was paid in another way. The terms of trade of the euro area stood at 90.7 in August 2022, with the first half of 2021 as 100, so a given amount of exports bought 9.3% fewer imports. That is income that left for the countries that sold the gas. By June 2023 the index was back at 99.3.

Germany is the caution against calling the episode harmless. Its output fell in three quarters in a row, and at the end of 2023 it was 1.2% lower than in the third quarter of 2022, while American output was 4.1% higher. How much of that gap is gas I can't say from these figures, because interest rates rose in the same quarters.

## Then and Now: The Last Pipeline Through Ukraine Closed and the Price Rose 18.7%

Three years later one of the remaining routes for Russian gas closed as well, on a date everybody knew in advance. The agreement under which Russian gas crossed Ukraine [expired on 31 December 2024](https://energy.ec.europa.eu/topics/energy-security/security-gas-supply_en){:target="_blank"}. The price around that date, with euro area energy inflation in the second tab:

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

**TTF settled at €48.89 on 31 December 2024 and at €58.04 on 10 February 2025, 18.7% higher, and that was the peak.** It is 17% of the peak of August 2022. On 31 December 2025 the price was €28.16, 42.4% lower than a year before, and euro area energy inflation did not get above 1.9% in any month of 2025.

The comparison is not a clean one. Russian gas was a much smaller part of supply by then: the European Commission counts 152 billion cubic metres imported in 2021 and 36 billion in 2025. Next to that, the price had already more than doubled from its low of €22.93 in February 2024 before the agreement ran out. But the mechanism is the same one in reverse. In 2022 nobody knew how much gas would be missing or for how long, and there were not enough terminals to land the replacement. In 2025 the date and the volume were known, and the terminals that the first winter lacked had been built or hired.

For someone who has to judge the next supply scare, 2022 leaves two series worth watching, and both are spreads. The first is the European price as a multiple of the American one. It was 2.2 before the episode and 8.0 at the peak, and in December 2025 it was 2.2 again, which says the cargoes were getting through. The second is gas against oil for the same amount of energy, because a fuel that costs four times its substitute will lose every buyer who can switch. The level of the gas price on its own shows neither. What these two can't tell is how long a shock will last, and in 2022 the market's answer to that question, at €339.20, was wrong by a wide margin within a year.

### Data and method

**Source:** the front-month Dutch TTF natural gas future of ICE Endex, daily settlement prices from Yahoo Finance, 2 January 2018 to 31 December 2025; the natural gas and Brent prices of the World Bank's [commodity price data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}, monthly, January 1960 to December 2025; the US consumer price index as the Bank for International Settlements republishes it; and Eurostat's harmonised index of consumer prices, quarterly national accounts, industrial producer and import prices and unemployment rate, 2019 to 2025.

**How the series is built:** the TTF price is the settlement of the contract for delivery in the next calendar month, in euros per megawatt-hour. The World Bank's European gas price is the monthly average of TTF in US dollars per million British thermal units, and before the TTF market existed an average import price at the border. Its American price is the spot price at Henry Hub and its Japanese price the average price of LNG at import. Inflation is the change of an index on the same month a year earlier, and GDP growth the change on the previous quarter, seasonally adjusted and not annualised.

**What I did to it:** I divided the European price by the American one to get the multiple. For the real price I divided each month by the US consumer price index and multiplied by the index of August 2022, after filling eight missing months of 1960 and 1961 on a straight line. For the price per barrel of oil I multiplied the gas price by 5.8. The terms of trade are rebased to the average of January to June 2021. Output over several quarters is the product of the quarterly changes. The position of August 2022 in its own history comes from the level significance of the Econometrics module, which gives the percentile and rank of the last value of a series.

**Limits:** the front-month price is what gas for next month cost on the exchange, and few households or companies paid it, because most bought on longer contracts. Before about 2010 the European series followed oil-indexed contracts, so its level compares with later years and its monthly movement does not. A US price index is a rough deflator for a price paid in Europe. The quarterly accounts of 2022 and 2023 have been revised several times and will differ from what was published then.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Benjamin Moll, Moritz Schularick and Georg Zachmann, "[The Power of Substitution: The Great German Gas Debate in Retrospect](https://www.brookings.edu/articles/the-power-of-substitution-the-great-german-gas-debate-in-retrospect/){:target="_blank"}" (Brookings Papers on Economic Activity, Fall 2023), on why the German economy adapted better than was predicted. Gabriel Di Bella and others, "[Natural Gas in Europe: The Potential Impact of Disruptions to Supply](https://www.imf.org/en/Publications/WP/Issues/2022/07/18/Natural-Gas-in-Europe-The-Potential-Impact-of-Disruptions-to-Supply-520934){:target="_blank"}" (IMF Working Paper, July 2022), written before the cut, on how much Russian gas could be replaced. Friderike Kuik, Jakob Feveile Adolfsen, Eliza Magdalena Lis and Aidan Meyler, "[Energy price developments in and out of the COVID-19 pandemic: from commodity prices to consumer prices](https://www.ecb.europa.eu/pub/economic-bulletin/articles/2022/html/ecb.ebart202204_01~7b32d31b29.en.html){:target="_blank"}" (ECB Economic Bulletin, Issue 4/2022), on how wholesale energy prices reach the consumer.

{% include ft-charts-script.html %}

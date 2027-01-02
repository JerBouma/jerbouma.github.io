---
title: "Platinum Below Gold: How the Dearer Metal Fell Behind"
seo_title: "Platinum Below Gold: Why It Became Cheaper Than Gold in 2015"
date: 2038-05-04 15:00:00 +0200
last_modified_at: 2038-05-04
permalink: /articles/platinum-below-gold
excerpt: "In the spring of 2008 an ounce of platinum cost more than twice as much as an ounce of gold. From January 2015 it cost less in every month through December 2025, when it bought only 0.44 ounces of gold."
description: "Why platinum fell below gold: from more than twice the gold price in 2008 to below it from January 2015, with the 2014 strike, the weak rand and Dieselgate."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Platinum is rarer than gold and was usually the more expensive of the two. After 2008 gold found buyers of its own while platinum fell with car sales, and then the car industry turned away from diesel."
cover:
  image: /assets/images/articles/platinum-below-gold/cover.jpg
  alt: "Aerial view of a platinum mine and processing plant in South Africa, with green sheds, silos and a conveyor in a valley of green bush, and mountains behind it under a cloudy sky."
  credit: "Platinum mining in South Africa, photo by Ryanj93, 2016, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Platinum_Mining.jpg"
  position: "50% 50%"
  creator: "Ryanj93"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the last week of January 2008 South Africa ran out of electricity. Eskom, the state power company, could no longer promise the mines a steady supply, and Anglo Platinum, the largest platinum producer, stopped production together with the big gold and diamond mines, without knowing when it could start again.[^power] South Africa mines most of the world's platinum, so the price jumped, and in February it averaged $2,000 an ounce for the first time. That spring an ounce of platinum cost more than twice as much as an ounce of gold.

Seven years later it cost less. How did the dearer metal fall below gold, and why did it not climb back? Platinum is mostly an industrial metal, used above all in the catalysts that clean the exhaust of cars, diesel cars in particular, while gold is held as a store of value. After the crisis of 2008 gold rose as investors looked for safety, and platinum fell with the car industry. The monthly prices crossed in January 2015, and later that year the Volkswagen scandal made diesel cars far less popular. I follow the two metals with the World Bank's monthly prices from 1960 to 2025, the rand from the Bank for International Settlements and daily futures prices for 2015.

## After 2008 Gold Rose and Platinum Fell

Car sales collapsed in the financial crisis, and with them the demand for platinum: by the end of 2008 the price had lost more than half of its spring peak. It came back with the recovery, but never to its old height. Gold went the other way. Central banks cut their rates to almost zero and bought bonds with new money, and many investors bought gold as insurance against inflation and a weaker dollar, which I looked at in [Why Did Gold Peak in 2011?](/articles/gold-peak-2011) The two prices met in the summer of 2011, when gold reached its record:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Platinum", "Gold"])
prices.index = prices.index.astype(str)

to_2021 = prices.loc["2000-01":"2021-12"]
to_2025 = prices.loc["2000-01":"2025-12"]

# from platinum's peak month to the month it fell below gold
platinum_change = prices.loc["2015-01", "Platinum"] / prices.loc["2008-05", "Platinum"] - 1
gold_change = prices.loc["2015-01", "Gold"] / prices.loc["2008-05", "Gold"] - 1

# platinum in dollars of December 2025, the peak of May 2008 against December 2025
real = economics.get_commodity_prices(commodity="Platinum", deflate_with="United States")["Platinum"]
real.index = real.index.astype(str)
real_change = real.loc["2025-12"] / real.loc["2008-05"] - 1
```
{% endcapture %}
{% include ft-chart.html id="ptg-prices" src="/assets/data/article-charts.json" label="Platinum and gold prices by month, 2000 to 2021 and 2000 to 2025" code=code_prices mcp="In the World Bank commodity price data, what were the monthly platinum and gold prices from January 2000 to December 2025, and by how much did each change from May 2008 to January 2015?" %}

**From platinum's peak in May 2008 to January 2015 its price fell by about 40%, while gold rose by about 40%.**

So the fall below gold was not only platinum's doing. In dollars, gold's rise closed almost a third of the gap that separated the two in 2008. Platinum dipped below gold in the autumn of 2011, moved back above it in 2013, when gold fell sharply, and then drifted under it again at the start of 2015.

## Platinum Had Usually Been the Dearer Metal

The simplest way to compare the two is to ask how many ounces of gold one ounce of platinum buys. Above one, platinum is the dearer metal. Until August 1971, when President Nixon ended the link between the dollar and gold, the gold price was held near $35 an ounce, so in the 1960s the number mostly follows platinum. After that both prices moved freely:

{% capture code_ratio %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Platinum", "Gold"])
prices.index = prices.index.astype(str)

ratio = prices["Platinum"] / prices["Gold"]

# how often platinum cost more than gold from 1960 to 2014, and on average how much more
share_above = (ratio.loc["1960-01":"2014-12"] > 1).mean()
average_ratio = ratio.loc["1960-01":"2014-12"].mean()

lowest_month = ratio.idxmin()
```
{% endcapture %}
{% include ft-chart.html id="ptg-ratio" src="/assets/data/article-charts.json" label="Price of platinum in ounces of gold by month, 1960 to 2025" code=code_ratio mcp="In the World Bank commodity price data, what was the monthly platinum price divided by the gold price from January 1960 to December 2025, in what share of the months from 1960 to 2014 was it above 1, and in which month was it lowest?" %}

**From 1960 to 2014 an ounce of platinum cost more than an ounce of gold in about nine of every ten months.**

The earlier dips were real, but they did not last. In the early 1980s gold had just had its great run of 1979 and 1980, car sales were weak in the recession that followed, and platinum spent long stretches below gold. Each time the car industry recovered, platinum went back above gold. The dip that started in January 2015 did not end in the same way. Platinum stayed below gold in every month up to December 2025, and the gap grew much wider than in any earlier dip.

## A Weak Rand Kept the Mines Running

A lower price usually brings less supply, as mines close and the price recovers. That did not happen here. In January 2014 about 70,000 workers at Anglo American Platinum, Impala and Lonmin went on strike for higher wages, and they stayed out for five months, the longest and most expensive strike in South Africa's mining history.[^strike] Yet the platinum price hardly moved, partly because buyers could draw on metal held in stock. Next to that, the mines' costs are in rand and their sales in dollars, and the rand lost more than half of its value against the dollar between 2011 and 2016:

{% capture code_rand %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2011-01-01", end_date="2019-12-31")

prices = economics.get_commodity_prices(commodity="Platinum")
prices.index = prices.index.astype(str)
platinum = prices["Platinum"]

rates = economics.get_exchange_rates(countries="South Africa", period="daily")["South Africa"].dropna()
rates.index = pd.PeriodIndex(rates.index).to_timestamp()
rand = rates.resample("ME").mean()
rand.index = rand.index.strftime("%Y-%m")

consumer_prices = economics.get_consumer_price_index(countries="South Africa", period="monthly")["South Africa"]
consumer_prices.index = consumer_prices.index.astype(str)

frame = pd.DataFrame({"Dollars": platinum, "Rand": platinum * rand})
frame["Real rand"] = frame["Rand"] / consumer_prices
frame = frame.loc["2011-01":"2019-12"]
frame = frame / frame.loc["2011-01"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ptg-rand" src="/assets/data/article-charts.json" label="Platinum price in dollars, in rand and in rand after South African inflation by month, 2011 to 2019, January 2011 = 100" code=code_rand mcp="What was the monthly World Bank platinum price in US dollars from January 2011 to December 2019, what was it in South African rand using the monthly average of the BIS daily rand per dollar rate, and what was the rand price divided by South African consumer prices, all with January 2011 = 100?" %}

**By January 2016 platinum had lost about half of its dollar price since 2011, but in rand it cost a little more than in 2011.**

After South African inflation the rand price was about 14% lower, far less than the fall in dollars. A mine that paid its workers and its electricity in rand was hurt, but much less than the dollar price suggests, and most kept digging. My reading is that this is a large part of why the low price did not cure itself by cutting supply. The data shows the prices, not the decisions of each mine. The cushion did not last, though. When the rand steadied after 2016, rand prices fell too, and by the end of 2018 platinum cost about two fifths less in real rand than in 2011.

## Diesel Cars Lost Their Buyers

On Friday 18 September 2015 the US Environmental Protection Agency said that Volkswagen had fitted about half a million diesel cars with software that switched on their full emission controls only when the cars were being tested.[^epa] Volkswagen's shares lost a third in two days, as I described in [Volkswagen's Dieselgate](/articles/volkswagen-dieselgate-2015). Diesel catalysts use mostly platinum, and petrol catalysts mostly palladium, so platinum was the metal most exposed to the damage. Traders saw it that way at once:

{% capture code_diesel %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["PLUSD", "GCUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-08-03", end_date="2015-12-31", benchmark_ticker=None)

futures = toolkit.get_historical_data()["Close"][["PLUSD", "GCUSD"]]
futures.index = pd.PeriodIndex(futures.index).to_timestamp().strftime("%Y-%m-%d")

# the day before the notice to Volkswagen = 100
futures = futures / futures.loc["2015-09-17"] * 100
two_weeks = futures.loc["2015-10-01"]
```
{% endcapture %}
{% include ft-chart.html id="ptg-diesel" src="/assets/data/article-charts.json" label="Platinum and gold futures prices by trading day, 3 August to 31 December 2015, 17 September 2015 = 100" code=code_diesel mcp="What were the daily closing prices of platinum futures (PLUSD) and gold futures (GCUSD) from 3 August to 31 December 2015, and by how much did each change from 17 September to 1 October 2015?" %}

**In the two weeks after the notice platinum lost about 6%, while gold ended where it started.**

That first reaction did not last. By the middle of October platinum was back above its price of the day before the notice, level with gold, and when both fell again from November, platinum fell further. The bigger damage came over the following years. European buyers turned away from diesel, and in the first half of 2017 petrol cars outsold diesel cars in western Europe for the first time since 2009.[^acea] That took away part of the demand that had kept platinum above gold for decades, and by 2019 platinum cost only about three fifths of the gold price. In the same years gold had new reasons to rise, first the rate cuts of 2019 and then the pandemic, so the gap widened from both sides again.

## Then and Now: Platinum Doubled in 2025 and Cost Less Than Half of Gold

By May 2025 an ounce of platinum bought only 0.30 ounces of gold, the lowest in the data since 1960. Gold had risen to records, pushed by central banks buying it in large amounts, while platinum had moved sideways for years. Then platinum started to climb. The World Platinum Investment Council counted a third year in a row in which the world used more platinum than it mined and recycled, and the shortfall of 2025 was the largest in its figures, which start in 2013.[^wpic] Much of the extra demand came from investors, who bought the metal through funds and exchange stocks:

{% capture code_2025 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2024-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Platinum", "Gold"])
prices.index = prices.index.astype(str)

# December 2024 = 100
rebased = prices / prices.loc["2024-12"] * 100

december_2025 = prices.loc["2025-12"]
ounces_of_gold = december_2025["Platinum"] / december_2025["Gold"]
```
{% endcapture %}
{% include ft-chart.html id="ptg-2025" src="/assets/data/article-charts.json" label="Platinum and gold prices by month, 2024 and 2025, December 2024 = 100" code=code_2025 mcp="In the World Bank commodity price data, what were the monthly platinum and gold prices from January 2024 to December 2025, how much did each change from December 2024 to December 2025, and what was platinum divided by gold in December 2025?" %}

**During 2025 platinum doubled, while gold rose by almost two thirds.**

That was platinum's fastest yearly rise since 1980, and it left the metal far below gold. In December 2025 an ounce of platinum cost $1,893 on average and an ounce of gold $4,309, so platinum bought 0.44 ounces of gold, about a fifth of what it bought in the spring of 2008. After inflation, platinum cost about two fifths less than at its peak of 2008. A tight market can lift platinum quickly, but the gap with gold depends on two separate things, how many cars need platinum and how much investors and central banks want gold. For anyone watching it, I would follow the ratio of the two prices, the rand, and the share of new cars with a diesel engine or no engine at all.

[^power]: [Mail & Guardian, "Power crisis halts SA mines for a second day", 27 January 2008](https://mg.co.za/article/2008-01-27-power-crisis-halts-sa-mines-for-a-second-day){:target="_blank"}
[^strike]: [UK government, "South Africa: platinum strike ends, June 2014"](https://www.gov.uk/government/publications/south-africa-platinum-strike-ends-june-2014/south-africa-platinum-strike-ends-june-2014){:target="_blank"}
[^epa]: [US Environmental Protection Agency, "EPA, California Notify Volkswagen of Clean Air Act Violations", 18 September 2015](https://www.epa.gov/archive/epa/newsreleases/epa-california-notify-volkswagen-clean-air-act-violations-carmaker-allegedly-used.html){:target="_blank"}
[^acea]: [ACEA, "Decline in diesel car sales offset by more demand for petrol; implications for climate targets", 28 September 2017](https://www.acea.auto/press-release-ec/decline-in-diesel-car-sales-offset-by-more-demand-for-petrol-implications-for-climate-targets/){:target="_blank"}
[^wpic]: [World Platinum Investment Council, Platinum Quarterly Q4 2025, 4 March 2026](https://platinuminvestment.com/files/473349/WPIC_Platinum_Quarterly_Q4_2025.pdf){:target="_blank"}

### Data and method

**Source:** monthly platinum and gold prices come from the World Bank's Commodity Price Data (The Pink Sheet), 1960 to 2025. The rand per dollar comes from the Bank for International Settlements' daily exchange rates and South African consumer prices from the monthly consumer price index, 2011 to 2019. Daily prices for 2015 are closing prices of platinum and gold futures from FinancialModelingPrep.

**How the series is built:** the World Bank's prices are monthly averages of the London prices in US dollars per troy ounce. Until 1971 the gold price stayed close to the official $35 an ounce. The futures prices are the daily close of the nearest contract in New York, which differs a little from London prices.

**What I did to it:** the ratio is platinum's monthly price divided by gold's. The rand price is the dollar price times the average rand per dollar of each month, and the real rand price divides that by South Africa's consumer price index. The rand chart is set to 100 in January 2011, the futures to 100 on 17 September 2015, the day before the notice to Volkswagen, and the last chart to 100 in December 2024. The comparison with the peak of 2008 after inflation uses platinum deflated with US consumer prices to dollars of December 2025.

**Limits:** monthly averages hide the highest and lowest days, so the peak of 2008 shows as $2,052 rather than the higher prices of single days. The ratio compares prices per ounce, and far less platinum than gold is mined each year. The role of the rand in keeping mines open and of diesel in the wider gap is my reading of the timing. The data shows the prices, not the decisions of mines and car buyers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Dirk Baur and Brian Lucey, "[Is Gold a Hedge or a Safe Haven? An Analysis of Stocks, Bonds and Gold](https://doi.org/10.1111/j.1540-6288.2010.00244.x){:target="_blank"}" (Financial Review, 2010), on why gold behaves so differently from the industrial metals in a crisis. Claude Erb and Campbell Harvey, "[The Golden Dilemma](https://www.nber.org/papers/w18706){:target="_blank"}" (NBER Working Paper 18706, 2013), on what drives the gold price over long periods.

{% include ft-charts-script.html %}

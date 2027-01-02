---
title: "Cotton's 2011 Price Record: How a Pound Passed $2"
seo_title: "Cotton Price 2011: Why Cotton Hit a Record Above $2 a Pound"
date: 2037-05-05 15:00:00 +0200
last_modified_at: 2037-05-05
permalink: /articles/cotton-price-record-2011
excerpt: "Between August 2010 and March 2011 the world price of cotton rose two and a half times, to a record in dollars of the day. In real terms it was about half the high of 1974, and it fell back almost as fast as it rose."
description: "Cotton's 2011 price record in data: how low stocks, floods, India's export cap and Chinese buying took cotton above $2 a pound, the real price since 1960, and 2022."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the winter of 2010 the world ran short of cotton. Spinning mills bought whatever they could find, clothing companies warned of dearer shirts and jeans, and traders watched the price set one record after another."
cover:
  image: /assets/images/articles/cotton-price-record-2011/cover.jpg
  alt: "An aerial view of a cotton field in Texas, with white rows of unpicked cotton and brown stripes where a green cotton picker has already harvested."
  credit: "Cotton harvest in Batesville, Texas, August 2020, U.S. Department of Agriculture, public domain (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Aerial_view_of_cotton_harvester_making_horizontal_stripe_in_Batesville,_Texas_field.jpg"
  position: "85% 35%"
  creator: "U.S. Department of Agriculture"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 17 February 2011 cotton futures in New York closed above $2 a pound for the first time. Traders called it the highest price since the American Civil War, when the blockade of the Southern ports cut Europe off from most of its cotton. In the summer of 2010 the same pound had cost less than 80 cents. Spinning mills were paying whatever it took to keep their machines running, and clothing companies warned that shirts and jeans would cost more.

What took cotton there, and how long did it last? Between August 2010 and March 2011 the world price rose two and a half times, because two weak harvests had left the world with very little cotton in store just as mills were buying again, and then floods, an export cap and a small Chinese crop took away what was left. It fell back almost as fast. The episode shows how a crop with low stocks reacts to news that would hardly move it in a normal year. I follow it in the World Bank's monthly commodity prices from 1960 to 2025 and daily cotton futures from 2010 and 2011.

## The World Had Little Cotton Left

The shortage started well before 2010. After the financial crisis of 2008 clothing sales fell, cotton was cheap, and farmers in the United States and China planted less of it. For two seasons the world's spinning mills used more cotton than its farmers grew. When the economy picked up and the mills started buying again, the world began the 2010 season with less cotton in store than at any time since the season of 1993-94.[^icac] The harvest of 2010 was a good deal larger, but buyers snapped it up almost as soon as it was picked.

Then the news turned bad. In late July and August 2010 the worst floods in decades hit Pakistan, the world's fourth largest grower, and washed away part of its crop.[^pakistan] China's own harvest came in small, so its mills had to buy abroad. In September India, the second largest seller, announced it would let only 5.5 million bales leave the country in the season that began on 1 October.[^india] The futures market moved with each step:

{% capture code_daily %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CTUSX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-06-01", end_date="2011-06-30", benchmark_ticker=None)

cotton = toolkit.get_historical_data()["Close"]
cotton.index = cotton.index.astype(str)

# from the end of July 2010 to the high of March 2011
rise = cotton.loc["2011-03-07"] / cotton.loc["2010-07-30"]
```
{% endcapture %}
{% include ft-chart.html id="cot-daily" src="/assets/data/article-charts.json" label="ICE cotton No. 2 futures, daily closing price in US cents per pound, 1 June 2010 to 30 June 2011" code=code_daily mcp="What were the daily closing prices of cotton futures (CTUSX) from 1 June 2010 to 30 June 2011, and how many times higher was the high of 7 March 2011 than the close of 30 July 2010?" %}

**From the end of July 2010 to its high in early March 2011, cotton futures rose from less than 80 cents a pound to more than $2.10.**

By January the United States, which supplies about two fifths of the cotton traded between countries, had already sold nearly all of its crop for the season, and the cotton from Brazil and Australia would not arrive before April.[^icac] Buyers who still needed cotton had very few sellers left to ask. That kept the price rising long after the floods were over, because the market had no stock to fall back on.

## Cotton Rose Far More Than Other Commodities

The winter of 2010 was a time when almost every raw material became more expensive. The world economy was recovering, China was building at full speed, and the Federal Reserve had started a second round of bond buying in November 2010, which weakened the dollar. Part of cotton's rise belongs to that wider boom, and comparing it with other commodities shows how large that part was:

{% capture code_others %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Cotton A Index", "Maize", "Crude oil Brent"])
prices.index = prices.index.astype(str)

# each price against its own price of August 2010
indexed = prices.loc["2010-01":"2011-12"] / prices.loc["2010-08"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cot-others" src="/assets/data/article-charts.json" label="Prices of cotton, maize and Brent crude oil, August 2010 = 100, January 2010 to December 2011" code=code_others mcp="Using the World Bank commodity price data, what were the monthly prices of the Cotton A Index, maize and Brent crude oil from January 2010 to December 2011 when the price of August 2010 is set to 100?" %}

**Cotton rose more than twice as far as maize or oil.**

Maize rose by about two thirds over the same months and oil by about half. The weak dollar and the cheap money go some way to explain why everything became dearer, but they can't explain the gap. That part came from cotton's own shortage. Mills tried to get around it by mixing more polyester into their yarn, most of all in China, and for a few months polyester became much more expensive too.[^icac]

## A Record in Dollars, Not in Real Terms

The March 2011 price was a record in the World Bank's data, twice the earlier high of 1995. But a dollar of 2011 bought far less than a dollar of the 1970s. Corrected for inflation, it was a long way from the highest cotton had been:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# in dollars of December 2025, deflated with US consumer prices
real = economics.get_commodity_prices(commodity="Cotton A Index", deflate_with="United States")
real.index = real.index.astype(str)

high_of_1974 = real.loc["1974-01", "Cotton A Index"]
record_of_2011 = real.loc["2011-03", "Cotton A Index"]
december_2025 = real.loc["2025-12", "Cotton A Index"]
```
{% endcapture %}
{% include ft-chart.html id="cot-real" src="/assets/data/article-charts.json" label="Real price of cotton in US dollars per kilogram, in dollars of December 2025, 1960 to 2015 and 1960 to 2025" code=code_real mcp="Using the World Bank commodity price data deflated with US consumer prices, what was the monthly real price of the Cotton A Index from 1960 to 2025, and how did March 2011 compare with January 1974 and December 2025?" %}

**In real terms the record of 2011 was only about half the high of January 1974.**

That high came in the commodity boom of 1973, the year of the first oil crisis, when the prices of grain, metals and fibres all rose at once. Measured that way, cotton in March 2011 cost about as much as in 1960. The long trend is down. Farmers grow far more cotton per hectare than they did in 1960, with better seeds, more irrigation and machines that pick it, and polyester has taken over much of what cotton used to be used for.

Where does it stand? In December 2025 a kilogram of cotton cost $1.63, about 74 cents a pound. In real terms that is close to the lowest price since 1960, reached in October 2001.

## China Held the Price Up, Then Let Go

The high did not last. Mills had bought ahead, and at those prices they used less cotton and more polyester. Farmers everywhere planted more cotton for the next season. By the autumn of 2011 the price was back at half its high. Then China stepped in. From September 2011 the Chinese government bought cotton from its own farmers for a state reserve at a fixed price of 19,800 yuan a tonne, well above the world price, and it kept doing so for three seasons:

{% capture code_reserve %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

cotton = economics.get_commodity_prices(commodity="Cotton A Index")
cotton.index = cotton.index.astype(str)
cotton = cotton.loc["2010-01":"2016-12"]

reserve_years = cotton.loc["2012-01":"2014-06", "Cotton A Index"].mean()
after_reserve = cotton.loc["2015-01":"2015-12", "Cotton A Index"].mean()
```
{% endcapture %}
{% include ft-chart.html id="cot-reserve" src="/assets/data/article-charts.json" label="Price of cotton in US dollars per kilogram, monthly, January 2010 to December 2016" code=code_reserve mcp="Using the World Bank commodity price data, what was the monthly price of the Cotton A Index from January 2010 to December 2016, what was its average from January 2012 to June 2014, and what was its average in 2015?" %}

**While China bought for its reserve, the world price stayed close to $2 a kilogram for more than two years.**

Chinese mills could only buy cheaper foreign cotton within import quotas, so China imported a great deal while its own crop went into state warehouses, and it built up the largest stock of cotton in the world. When the reserve buying ended in 2014 and China paid its farmers a subsidy instead, the price fell by about a quarter within months. This is my reading of the timing; the price data alone can't separate China's policy from the larger harvests that followed the record.

## Then and Now: The High of 2022 Faded More Slowly

Eleven years later cotton rose again. Mills were buying again after the pandemic, and in the spring of 2022 the cotton fields of West Texas were in the worst category of drought.[^texas] In May 2022 the World Bank's price reached its highest level since 2011, at about seven tenths of the record. From its high, the price came down more slowly this time:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

cotton = economics.get_commodity_prices(commodity="Cotton A Index")["Cotton A Index"]
cotton.index = cotton.index.astype(str)

def path(start, months=57):
    after = cotton.loc[start:].iloc[: months + 1]
    return pd.Series((after / after.iloc[0] * 100).values)

# the month of each high = 100
paths = pd.DataFrame({"From March 2011": path("2011-03"), "From May 2022": path("2022-05")})
```
{% endcapture %}
{% include ft-chart.html id="cot-then-now" src="/assets/data/article-charts.json" label="Price of cotton after the highs of March 2011 and May 2022, month of the high = 100, 57 months" code=code_then_now mcp="Using the World Bank commodity price data, how did the monthly price of the Cotton A Index move in the 57 months after March 2011 and in the months after May 2022 up to December 2025, with the month of each high set to 100?" %}

**Six months after each high, cotton had lost half its price in 2011 and about two fifths in 2022.**

The fall of 2022 was slower because the rise had been slower, spread over almost two years instead of a single winter, and because the drought in Texas cut the American crop that autumn. In both cases the price drifted back towards where it had started once growers had planted more and the mills had worked through their stocks. By December 2025 it was at less than half of the May 2022 level.

For anyone who follows cotton, the lesson of both episodes is to watch the stocks before the weather. The world's ending stocks compared with what the mills use, published each month by the US Department of Agriculture and the International Cotton Advisory Committee, say how much room the market has. With full warehouses a flood or a drought hardly shows in the price. With empty ones, as in 2010, the same news can almost triple it.

[^icac]: [International Cotton Advisory Committee, "Cotton: Review of the World Situation", Volume 64, Number 3, January-February 2011](https://icac.org/wp-content/uploads/2024/11/erev1-2011.pdf){:target="_blank"}
[^pakistan]: [Just Style, "Sourcing: Pakistan cotton crisis adds to apparel costs", 18 August 2010](https://www.just-style.com/features/sourcing-pakistan-cotton-crisis-adds-to-apparel-costs/){:target="_blank"}
[^india]: [Global Trade Alert, "India: Cap imposed for cotton exports for 2010-11 season"](https://globaltradealert.org/intervention/15485-india-cap-imposed-for-cotton-exports-for-2010-11-season){:target="_blank"}
[^texas]: [Talk Business & Politics, "Cotton prices surge as drought impacts other cotton growing states", 19 May 2022](https://talkbusiness.net/2022/05/cotton-prices-surge-as-drought-impacts-other-cotton-growing-states/){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet) for cotton, maize and Brent crude oil, 1960 to 2025; daily closing prices of the nearest cotton No. 2 futures contract on ICE Futures US via FinancialModelingPrep, June 2010 to June 2011; and the US consumer price index of the Bureau of Labor Statistics, 1960 to 2025. The events come from the sources listed above.

**How the series is built:** the World Bank's cotton price is the Cotlook A Index, the average offering price of several growths of cotton delivered to ports in East Asia, as a monthly average in US dollars per kilogram. The futures price is in US cents per pound and follows the contract closest to delivery, moving to the next one before it expires.

**What I did to it:** the real price multiplies each month's price by the US consumer price index of December 2025 and divides it by the index of that month, so all prices are in dollars of December 2025. October 2025 has no consumer price index and is left empty. For the comparison with maize and oil, each price is divided by its own price of August 2010 and multiplied by 100. For the comparison of the two highs, cotton is set to 100 in March 2011 and in May 2022.

**Limits:** these are prices of raw cotton traded between countries. What a mill in China or a shop in Europe paid depended on contracts, quotas and exchange rates, and moved far less. The data shows when prices moved, not how much of a move came from each cause, and the weight given to the stocks, the floods, the export cap and China's reserve in the text is a reading of the timing.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** the International Cotton Advisory Committee, "[Cotton: Review of the World Situation](https://icac.org/wp-content/uploads/2024/11/erev1-2011.pdf){:target="_blank"}" (January-February 2011), on world stocks, production and mill use in the season of the record. Will Martin and Kym Anderson, "[Export Restrictions and Price Insulation During Commodity Price Booms](https://econpapers.repec.org/article/oupajagec/v_3a94_3ay_3a2012_3ai_3a2_3ap_3a422-427.htm){:target="_blank"}" (American Journal of Agricultural Economics, 2012), on how export curbs add to a rise in world prices.

{% include ft-charts-script.html %}

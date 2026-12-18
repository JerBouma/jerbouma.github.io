---
title: "The Great Grain Robbery of 1972: Why Wheat Tripled"
seo_title: "The Great Grain Robbery: The 1972 Soviet Grain Deal in Data"
date: 2028-01-18 15:00:00 +0100
last_modified_at: 2028-01-18
permalink: /articles/soviet-grain-deal-1972
excerpt: "How a failed Soviet harvest and a few weeks of quiet buying in 1972 tripled the price of American wheat and set off the food inflation of the 1970s."
description: "The great grain robbery of 1972 in data: Soviet purchases took US wheat from $60 to $193 a tonne in thirteen months and US food inflation to 20%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1972 the United States had more wheat than it could sell and the Soviet Union had too little. A few quiet weeks of trading that summer changed the price of food for years."
cover:
  image: /assets/images/articles/soviet-grain-deal-1972/cover.jpg
  alt: "A colour photo of an older farmer with a straw hat, glasses and a red neckerchief standing in a cut wheat field, with a red combine harvester behind him under a clear sky."
  credit: "A wheat farmer during the harvest in the Palo Verde Valley, California, May 1972, photo by Charles O'Rear for DOCUMERICA, US National Archives, public domain (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:HARVESTING_A_PALO_VERDE_VALLEY_WHEAT_FIELD_ON_THE_EDGE_OF_THE_COLORADO_RIVER._OWNER,_HARLAS_PRINE,_HAS_LIVED_IN_THE..._-_NARA_-_547734.jpg"
  position: "45% 8%"
  creator: "Charles O'Rear"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1972 the American government held large stocks of wheat. For years it had paid farmers to leave land unplanted and stored what they grew too much, and the price of wheat had hardly moved in all that time. Half a world away, the Soviet Union had just had a poor harvest. This is the story of what happened when the two met, and it starts with a buying team that came to the United States that June.

## A Bad Harvest and a Quiet Shopping Trip

The Soviet grain harvest of 1972 came in well below that of the year before, and in early July the two governments announced that the Soviet Union could buy American grain on credit.[^gao] What the announcement did not show was how much it was going to buy. The Soviet team talked to each of the large private grain exporters on its own, and none of them knew what the others had sold. Within five weeks the Soviet Union had bought more wheat than the United States had sold abroad commercially in the whole year before, about half of the country's stock, at prices fixed in the contracts.

Those prices were low because the government kept them low. The Department of Agriculture held an export price at the level of the years before and paid the exporters the difference with the price at home, so the more the price at home went up, the more it paid. What the sales did to the price of wheat, and to the crops that feed the animals:

{% capture code_grains %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="1977-12-31")

# monthly average prices in US dollars per tonne
prices = economics.get_commodity_prices(commodity=["Wheat US HRW", "Maize", "Soybeans"]).astype(float)
prices.index = prices.index.astype(str)

wheat = prices["Wheat US HRW"]
range_before = wheat.loc["1960-01":"1972-06"].min(), wheat.loc["1960-01":"1972-06"].max()

# against the price of July 1972
index = prices.loc["1970-01":"1977-12"] / prices.loc["1972-07"] * 100
peaks = index.loc["1972-07":"1976-12"].idxmax(), index.loc["1972-07":"1976-12"].max()
august_1973 = wheat.loc["1973-08"] / wheat.loc["1973-07"] - 1

# the contract price and the quantity in tonnes: a tonne is 36.74 bushels of 60 pounds
dollars_per_tonne = 1.63 * 36.74, 1.65 * 36.74
million_tonnes = 440 / 36.74
share_of_stock = 440 / 865
```
{% endcapture %}
{% include ft-chart.html id="ggr-grains" src="/assets/data/article-charts.json" label="Price of US hard red winter wheat in dollars per tonne, and prices of wheat, maize and soybeans with July 1972 at 100, monthly, 1970 to 1977" code=code_grains mcp="What were the monthly prices of US hard red winter wheat, maize and soybeans in the World Bank commodity price data from July 1972 to February 1974, and how many times its price of July 1972 did wheat cost in August 1973 and in February 1974?" %}

**Wheat that had barely moved in price for twelve years cost three times as much a year later.**

It went up in two steps. The first came in the winter after the sales, the second in the summer of 1973, when the last Soviet wheat was due to leave. Wheat is fed to animals as well as milled into flour, so maize and soybeans went the same way.

The American press soon called it 'the great grain robbery'. The Soviet Union had bought cheaply, and American taxpayers had paid the subsidy that made it cheap, until the department ended it in September. When the General Accounting Office looked into the sales afterwards, it found that the department had not known how much was being sold and had not tried to find out.[^gao] The traders in Chicago were caught out as well. In the middle of August wheat for delivery the next spring still traded at a price far below what farmers got when that spring came.[^luttrell]

## Bread and Meat Went Up First

From the grain elevators it took only a few months to reach the shops: first bread and flour, then meat, poultry, eggs and milk, because the animals behind them eat grain. Food inflation here is the change in the food prices of the US consumer price index on the same month a year earlier. How fast food prices rose, against the rest of the shopping basket:

{% capture code_food %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

# the history of the food, energy and core indices before the last three years needs a free FRED API key:
# Economics(start_date="1971-01-01", end_date="1976-12-31", fred_api_key="...")
economics = Economics(start_date="1971-01-01", end_date="1976-12-31")

# the change in each index on the same month a year earlier
measures = {"All items": "all", "Food": "food", "Energy": "energy", "All items less food and energy": "core"}
inflation = pd.DataFrame(
    {name: economics.get_inflation_rate("United States", measure=measure)["United States"] for name, measure in measures.items()}
).astype(float)
inflation.index = inflation.index.astype(str)

august_1973 = inflation.loc["1973-08"]
peaks = inflation.idxmax(), inflation.max()

# the months in which food inflation was above 10%, and the first month for energy
food_above_10 = inflation.index[inflation["Food"] > 0.10]
energy_above_10 = inflation.index[inflation["Energy"] > 0.10][0]

# the rise of the food index in August 1973 alone
food_index = economics.get_consumer_price_index("United States", period="monthly", measure="food")["United States"].astype(float)
food_index.index = food_index.index.astype(str)
august_alone = food_index.loc["1973-08"] / food_index.loc["1973-07"] - 1
```
{% endcapture %}
{% include ft-chart.html id="ggr-food" src="/assets/data/article-charts.json" label="Inflation of food, energy, all items and all items less food and energy in the United States, monthly, 1971 to 1976" code=code_food mcp="What was the inflation rate of food, of energy, of all items and of all items less food and energy in the consumer price index of the United States in each month from July 1972 to December 1974?" %}

**In the summer of 1973 American families paid about a fifth more for their food than a year earlier.**

Prices without food and energy went up by only about 3% in that same year, so most of the rise in American inflation up to then came from the kitchen.

A note of caution is due on the cause. The Soviet purchases were the first thing to happen and the largest, but they were not the only one. In 1972 the world harvested less grain than the year before for the first time in a decade, with poor harvests in India, China and Australia as well. The catch of Peruvian anchovy, which is made into animal feed, fell sharply, and the dollar was devalued, which made American grain cheaper for foreign buyers.[^schnittker] The data shows the order of events and cannot split the rise among them.

## Grain Came Before Oil

The inflation of the 1970s is usually told as a story about oil, and the moment it starts is October 1973, when Arab oil producers stopped selling to the United States during the war with Israel. In the order of events, grain came first. How wheat and oil moved from the summer of the Soviet purchases:

{% capture code_oil %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1977-12-31")

prices = economics.get_commodity_prices(commodity=["Wheat US HRW", "Crude oil average"]).astype(float)
prices.index = prices.index.astype(str)

# both against their price of July 1972
times = prices / prices.loc["1972-07"]

september_1973 = times.loc["1973-09"]
january_1974 = times.loc["1974-01"]
december_1977 = times.loc["1977-12"]
```
{% endcapture %}
{% include ft-chart.html id="ggr-oil" src="/assets/data/article-charts.json" label="Prices of US hard red winter wheat and crude oil with July 1972 at 100, monthly, 1970 to 1977, on a log scale" code=code_oil mcp="What were the monthly prices of US hard red winter wheat and of crude oil (average) in the World Bank commodity price data from July 1972 to December 1977, and how many times its price of July 1972 did each cost in September 1973, January 1974 and December 1977?" %}

**By the time of the oil embargo, the large price rise had already happened in grain.**

Oil caught up fast after that, and energy prices in the shops rose by a third within a year. So the United States was hit twice in a row, and the first hit had nothing to do with oil. By the time the embargo came, food had already pushed American inflation from about 3% to more than 7%. Inflation without food and energy followed later and peaked only in early 1975.

The two prices also ended differently. A few years later wheat had given up much of its rise, while oil kept almost all of it. Farmers answer a high price by planting more within a season or two, and oil producers that act together don't have to. When OPEC chose not to cut its output in 2014, [the oil price halved](/articles/oil-price-crash-2014).

## The Farmers Planted Again

The price had been so flat before 1972 because the government stood on both sides of it. It supported the price farmers got, paid them to keep a large part of their land idle and stored the surplus, which built up stocks that covered most of a year's use.[^luttrell] That stock is what the Soviet Union bought from, and once it was gone, nothing held the price down. How the wheat price fared before and after the deal, in dollars and after inflation:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# in dollars of the day, and after US inflation (deflated with US consumer prices)
dollars = economics.get_commodity_prices(commodity=["Wheat US HRW"])["Wheat US HRW"].astype(float)
real = economics.get_commodity_prices(commodity=["Wheat US HRW"], deflate_with="United States", rounding=2)["Wheat US HRW"].astype(float)

wheat = pd.DataFrame({"In dollars": dollars, "After inflation": real})
wheat.index = wheat.index.astype(str)

# both against their own average of 1960 to 1971: 1960 to 1977 for the first tab, up to 2025 for the second
index = wheat / wheat.loc["1960-01":"1971-12"].mean() * 100
until_1977 = index.loc["1960-01":"1977-12"]

fall_before = index["After inflation"].loc["1972-07"] / index["After inflation"].loc["1960-01"] - 1
june_1977 = wheat.loc["1977-06"] / wheat.loc["1972-07"] - 1
below_average_again = index.index[(index["After inflation"] < 100) & (index.index > "1974-02")][0]

# the months from August 1973 in which wheat cost at least twice its dollar price of July 1972
double = wheat["In dollars"].loc["1973-08":] >= 2 * wheat["In dollars"].loc["1972-07"]
first_month_below_double = double[~double].index[0]

# where the price stood in December 2025, against July 1972
december_2025 = wheat.loc["2025-12"] / wheat.loc["1972-07"]
```
{% endcapture %}
{% include ft-chart.html id="ggr-real" src="/assets/data/article-charts.json" label="Price of US hard red winter wheat in dollars and deflated with US consumer prices, average of 1960 to 1971 at 100, monthly, 1960 to 1977 and 1960 to 2025" code=code_real mcp="What was the monthly price of US hard red winter wheat in the World Bank commodity price data from January 1960 to December 2025, in US dollars and deflated with the consumer prices of the United States, and how much higher were both in June 1977 and in December 2025 than in July 1972?" %}

**After inflation, the rise was gone within five years.**

It took three years for the price to come down, and my reading is that it came down when the land came back. The farm bill of August 1973 dropped most of the limits on planting, and the Soviet harvest of 1973 was about back on target. The data shows the timing and can't prove the cause.

Over the longer run the deal looks like a short break in a long fall. After inflation, wheat was already getting cheaper in the 1960s, and apart from a few spikes, such as the one of 2008, that went on for the next fifty years. In December 2025 a tonne of American wheat cost about $243, four times its dollar price of July 1972. After inflation it cost about half as much as in the month the Soviet team started buying.

## Then and Now: In 2022 the Grain Was There but Could Not Sail

Fifty years later Russia was on the other side of the wheat market. Russia and Ukraine were both large exporters when Russia invaded Ukraine in February 2022, and Ukraine's ports on the Black Sea closed. That summer an agreement signed in Istanbul, the Black Sea Grain Initiative, opened three of them again for grain.[^bsgi] How the wheat price and American food prices moved after each of the two shocks:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

# US food inflation before the last three years needs a free FRED API key:
# Economics(start_date="1971-01-01", end_date="2023-12-31", fred_api_key="...")
economics = Economics(start_date="1971-01-01", end_date="2023-12-31")

wheat = economics.get_commodity_prices(commodity=["Wheat US HRW"])["Wheat US HRW"].astype(float)
wheat.index = wheat.index.astype(str)

food = economics.get_inflation_rate("United States", measure="food")["United States"].astype(float)
food.index = food.index.astype(str)


def since(series: pd.Series, start: str, steps: int = 23) -> pd.Series:
    """The series from a starting month, for a number of months after it."""
    position = series.index.get_loc(start)
    return series.iloc[position : position + steps + 1].reset_index(drop=True)


# the price by months since the last month before each shock, with that month at 100
price = pd.DataFrame({"From July 1972": since(wheat, "1972-07"), "From January 2022": since(wheat, "2022-01")})
price = price / price.iloc[0] * 100

# food inflation in the same months
food_inflation = pd.DataFrame({"From July 1972": since(food, "1972-07"), "From January 2022": since(food, "2022-01")})

peak_2022 = food.loc["2022-01":"2023-12"].idxmax(), food.loc["2022-01":"2023-12"].max()
```
{% endcapture %}
{% include ft-chart.html id="ggr-then-now" src="/assets/data/article-charts.json" label="Price of US hard red winter wheat by months since July 1972 and since January 2022, first month at 100, and US food inflation in the same months" code=code_then_now mcp="What was the monthly price of US hard red winter wheat in the World Bank commodity price data from July 1972 to June 1974 and from January 2022 to December 2023, and what was the food inflation rate of the United States in the same months?" %}

**In 2022 the price rose by about two fifths and was back where it started within half a year.**

Food prices in the United States rose quickly in 2022 as well, but they were already rising before the war, and the rise stayed well below that of 1973. My reading of the difference is that in 2022 the grain was there and could not sail, and everybody could see that, so the price fell back in the month the agreement was signed. In 1972 the grain left the country for good at the old price, and the people selling it found out the total afterwards. The two price lines can't show that by themselves.

For anyone who follows a commodity that feeds into consumer prices, the price is the last place where a shortage shows. The things to watch are the stocks against a year of use, who holds them, and whether large export sales are reported when they are made. In consumer prices it helps to keep food and energy apart from the rest, because they can move a long way before the rest of the basket follows.

[^gao]: [Elmer B. Staats, statement of the Comptroller General on the Russian wheat sales, 8 March 1973](https://www.gao.gov/products/094557){:target="_blank"}
[^luttrell]: [Clifton B. Luttrell, "The Russian Wheat Deal: Hindsight vs. Foresight", Federal Reserve Bank of St. Louis Review, October 1973](https://fraser.stlouisfed.org/title/review-federal-reserve-bank-st-louis-820/october-1973-24362){:target="_blank"}
[^schnittker]: [John A. Schnittker, "The 1972-73 Food Price Spiral", Brookings Papers on Economic Activity, 1973](https://www.brookings.edu/articles/the-1972-73-food-price-spiral/){:target="_blank"}
[^bsgi]: [United Nations, Black Sea Grain Initiative](https://www.un.org/en/black-sea-grain-initiative){:target="_blank"}

### Data and method

**Source:** the monthly prices of US hard red winter wheat, maize, soybeans and crude oil come from the [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} of the World Bank (The Pink Sheet), January 1960 to December 2025. US inflation of food, energy, all items and all items less food and energy comes from the consumer price index for all urban consumers of the Bureau of Labor Statistics, 1971 to 2023, and the same index deflates the wheat price up to 2025.

**How the series is built:** each price is the average of a month in US dollars per tonne, and per barrel for oil. The oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate. Inflation is the change in an index on the same month a year earlier, on indices that are not seasonally adjusted.

**What I did to it:** prices are divided by their value of July 1972, or of January 2022 in the last chart. The real wheat price is the dollar price deflated with the US consumer price index, and both the real and the dollar price are set to 100 at their average of 1960 to 1971. I converted the contract price and the quantity from bushels to tonnes at 36.74 bushels of 60 pounds a tonne.

**Limits:** the World Bank price is an export quotation at the US Gulf and differs from what a farmer got or what a Soviet contract paid. The quantities, prices and dates of the sales, the subsidy, the stocks, the acreage and the harvests are not in the data. They come from the statement of the General Accounting Office and the two papers listed here, which were written in 1973 with the figures known then. The United States had price controls from 1971 to 1974, which moved some of the rise in food prices between months.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Clifton B. Luttrell, "[The Russian Wheat Deal: Hindsight vs. Foresight](https://fraser.stlouisfed.org/title/review-federal-reserve-bank-st-louis-820/october-1973-24362){:target="_blank"}" (Federal Reserve Bank of St. Louis Review, October 1973), on what the market expected at the time and on the farm policy behind the stocks. John A. Schnittker, "[The 1972-73 Food Price Spiral](https://www.brookings.edu/articles/the-1972-73-food-price-spiral/){:target="_blank"}" (Brookings Papers on Economic Activity, 1973), with the harvests and the other causes of the rise. Elmer B. Staats, "[Russian Wheat Sales and Agriculture's Role in Expanding U.S. Wheat Exports](https://www.gao.gov/products/094557){:target="_blank"}" (statement of the Comptroller General to the Senate Committee on Agriculture and Forestry, 8 March 1973), with the dates, quantities and subsidy rates of the sales.

{% include ft-charts-script.html %}

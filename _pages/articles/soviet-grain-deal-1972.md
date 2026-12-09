---
title: "The Great Grain Robbery of 1972: Why Wheat Tripled"
seo_title: "The Great Grain Robbery: The 1972 Soviet Grain Deal in Data"
date: 2027-07-04 09:00:00 +0200
last_modified_at: 2027-07-04
permalink: /articles/soviet-grain-deal-1972
excerpt: "A tonne of US wheat cost $60 in July 1972 and $193 in August 1973. The Soviet Union had bought about 12 million tonnes in five weeks at the old price, and US food inflation reached 20% before the oil shock."
description: "The great grain robbery of 1972 in data: Soviet purchases took US wheat from $60 to $193 a tonne in thirteen months and US food inflation to 20%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For twelve years the price of American wheat hardly moved. Then one buyer took half of the country's stock in five weeks, at the old price, and none of the sellers knew the total."
key_points:
  - "US hard red winter wheat cost $60.3 a tonne in July 1972, $192.5 in August 1973 and $220.5 in February 1974, after the Soviet Union bought about 440 million bushels in five weeks."
  - "US food inflation went from 3.7% in July 1972 to 19.8% in August 1973. In September 1973, the month before the oil embargo, wheat cost 3.1 times its price of July 1972 and crude oil 1.4 times."
  - "In June 1977 wheat cost 54.2% more in dollars than in July 1972 and 6.5% more after US inflation, so in real terms the rise was gone within five years."
cover:
  image: /assets/images/articles/soviet-grain-deal-1972/cover.jpg
  alt: "A colour photo of an older farmer with a straw hat, glasses and a red neckerchief standing in a cut wheat field, with a red combine harvester behind him under a clear sky."
  credit: "A wheat farmer during the harvest in the Palo Verde Valley, California, May 1972, photo by Charles O'Rear for DOCUMERICA, US National Archives, public domain (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:HARVESTING_A_PALO_VERDE_VALLEY_WHEAT_FIELD_ON_THE_EDGE_OF_THE_COLORADO_RIVER._OWNER,_HARLAS_PRINE,_HAS_LIVED_IN_THE..._-_NARA_-_547734.jpg"
  position: "45% 8%"
  creator: "Charles O'Rear"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In July 1972 a tonne of American wheat cost $60.3, and for twelve years the price had not been below $52 or above $71. In August 1973 a tonne cost $192.5.

What made the price of wheat triple in thirteen months? The Soviet Union had a failed harvest and bought about 440 million bushels of American wheat, close to 12 million tonnes, in five weeks of July and August 1972. It bought from several exporters at the same time and at a fixed price, and the US government paid part of the bill with an export subsidy. It matters because a price that has been flat for years says little about how much is left in store, and because food prices carried the first part of the inflation of the 1970s, before oil did. I follow the prices of wheat, maize, soybeans and crude oil with the [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} of the World Bank and US food prices with the consumer price index of the Bureau of Labor Statistics, from 1960 to 1977.

## Wheat Tripled in Thirteen Months

The Soviet grain harvest of 1972 came in at 168 million tonnes, against 181 million the year before. A Soviet buying team arrived in the United States late in June, and on 8 July 1972 the two governments announced that the Soviet Union could buy grain on credit, up to $750 million over three years. In the same weeks the team negotiated with the private grain exporters, each of them separately. Within five weeks it had contracts for about 440 million bushels of wheat, for roughly $700 million, to be delivered until August 1973. That was more than all the wheat the United States had sold abroad commercially in the year before, and it was half of the 865 million bushels the country had in stock on 1 July 1972.

The contracts had fixed prices at or just under $1.63 to $1.65 a bushel, which is about $60 a tonne. The exporters could offer that because the Department of Agriculture kept an export price at that level and paid them the difference with the price at home. The price of US wheat per month, with maize and soybeans on the second tab:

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

**A tonne of wheat cost $60.3 in July 1972 and $192.5 in August 1973, which is 3.2 times as much, and the peak was $220.5 in February 1974.** The rise came in two steps. By January 1973 the price was $108.4, and until July it stayed between $98 and $115. In August 1973, the month in which the last Soviet wheat was due to leave, it went up 68.0%. Wheat is fed to animals as well as milled, so the feed crops went the same way. Soybeans cost 3.3 times their price of July 1972 in June 1973, and maize 2.8 times in October 1974.

The American press called it 'the great grain robbery', because of what the sales cost the United States. The price at home went from about $1.68 a bushel in July 1972 to $2.49 in September, and the department kept paying the difference with the old export price, at one point 47 cents a bushel, until it ended the subsidy on 22 September. Its subsidy bill for the year went from an expected $67 million to $300 million. The General Accounting Office found afterwards that the department had not known how much was being sold and had not tried to find out. The futures market did not see the rise coming either. On 15 August 1972 wheat for delivery in May 1973 traded at $1.85 a bushel in Chicago, and in May 1973 farmers got $2.71.

## Food Inflation Reached 20% With Energy Under 10%

Grain got into shop prices within a few months, through bread and flour and then through meat, poultry, eggs and dairy, which all depend on feed. Food inflation is measured here as the change in the food part of the US consumer price index on the same month a year earlier. Food against all items and against the index without food and energy, with energy on the second tab:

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

**Food inflation went from 3.7% in July 1972 to 19.8% in August 1973, and it peaked at 20.3% in December 1973.** In that same August, inflation of all items was 7.4% and inflation without food and energy 3.2%, about where it had been a year earlier. Up to then, close to all of the rise in US inflation was food. Food inflation stayed above 10% in every month from April 1973 to July 1974.

A note of caution is due on the cause. The Soviet purchases were the first thing to happen and the largest, but several other things happened in the same year. World grain production fell by 36 million tonnes in 1972, the first fall in a decade, with poor harvests in India, China and Australia. The catch of Peruvian anchovy, which is made into feed, fell sharply, and the dollar was devalued, which made American grain cheaper for foreign buyers. The data shows the order of events and cannot split the rise among them.

## Wheat Had Tripled Before Oil Moved

The inflation of the 1970s is usually told as a story about oil. In the order of events, grain came first. Wheat and crude oil, both against their price of July 1972:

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

**In September 1973, the month before the Arab oil embargo, wheat cost 3.1 times its price of July 1972 and crude oil 1.4 times.** Oil went from $1.9 a barrel in July 1972 to $2.7 in September 1973, and then to $13.0 in January 1974, which is 6.8 times the starting price. Consumer prices show the same order. Energy inflation was first above 10% in November 1973, seven months after food, and peaked at 33.7% in September 1974.

For reading an inflation figure this means that the United States was hit twice in a row, and that the first hit had nothing to do with oil. When the embargo came, food had already taken inflation of all items from 2.9% in August 1972 to 7.4% a year later. Inflation without food and energy followed with a delay and peaked at 11.7% in February 1975, by which time food inflation was back at 8.9%.

The two prices also ended differently. In December 1977 wheat cost 1.9 times its price of July 1972 and oil 6.7 times. Farmers answer a high price within a season or two. Oil producers that act together don't have to, which is also why [the oil price only halved in 2014](/articles/oil-price-crash-2014) when OPEC chose not to cut its output.

## After Inflation the Rise Was Gone by 1977

The price had been so flat before 1972 because the US government stood on both sides of it. It supported the price farmers got, paid them to leave about 50 million acres a year unplanted, roughly a sixth of the cropland, and kept what was grown too much in storage. From 1953 to 1972 the wheat in store at the start of a season was on average 75% of what was used in a year. That stock is what the Soviet Union bought from. The wheat price in dollars and after US inflation, both against their average of 1960 to 1971:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="1977-12-31")

# in dollars of the day, and in the dollars of December 1977 (deflated with US consumer prices)
dollars = economics.get_commodity_prices(commodity=["Wheat US HRW"])["Wheat US HRW"].astype(float)
real = economics.get_commodity_prices(commodity=["Wheat US HRW"], deflate_with="United States", rounding=2)["Wheat US HRW"].astype(float)

wheat = pd.DataFrame({"In dollars": dollars, "After inflation": real})
wheat.index = wheat.index.astype(str)

# both against their own average of 1960 to 1971
index = wheat / wheat.loc["1960-01":"1971-12"].mean() * 100

fall_before = index["After inflation"].loc["1972-07"] / index["After inflation"].loc["1960-01"] - 1
june_1977 = wheat.loc["1977-06"] / wheat.loc["1972-07"] - 1
below_average_again = index.index[(index["After inflation"] < 100) & (index.index > "1974-02")][0]

# the months from August 1973 in which wheat cost at least twice its dollar price of July 1972
double = wheat["In dollars"].loc["1973-08":] >= 2 * wheat["In dollars"].loc["1972-07"]
first_month_below_double = double[~double].index[0]
```
{% endcapture %}
{% include ft-chart.html id="ggr-real" src="/assets/data/article-charts.json" label="Price of US hard red winter wheat in dollars and deflated with US consumer prices, average of 1960 to 1971 at 100, monthly, 1960 to 1977" code=code_real mcp="What was the monthly price of US hard red winter wheat in the World Bank commodity price data from January 1960 to December 1977, in US dollars and deflated with the consumer prices of the United States, and how much higher were both in June 1977 than in July 1972?" %}

**In June 1977 wheat cost 54.2% more in dollars than in July 1972, and 6.5% more after US inflation.** Before the deal the real price had been falling for years, and in July 1972 it was 29.6% lower than in January 1960. At the peak of February 1974 it was 2.5 times its average of 1960 to 1971, and from November 1976 it was below that average again.

It took three years to get there. In every month from August 1973 to August 1976 a tonne cost at least twice as many dollars as in July 1972. My reading is that the price came down when the land came back. The farm bill of August 1973 dropped most of the limits on planting, and the Soviet harvest of 1973 was about back on target. The data shows the timing and can't prove the cause.

## Then and Now: In 2022 Wheat Rose 40% and Was Back in Five Months

Fifty years later Russia was on the other side of the wheat market. Russia and Ukraine were both among the large exporters when Russia invaded Ukraine on 24 February 2022, and Ukraine's ports on the Black Sea closed. On 22 July 2022 an agreement signed in Istanbul, the [Black Sea Grain Initiative](https://www.un.org/en/black-sea-grain-initiative){:target="_blank"}, opened three of them again for grain. The wheat price by months since July 1972 and since January 2022, with US food inflation on the second tab:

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

**Wheat cost 39.6% more in May 2022 than in January 2022 and 2.2% more in July, where in 1973 it stood at 3.2 times its starting price after thirteen months.** In December 2023 a tonne cost 22.2% less than in the month before the invasion. US food inflation peaked at 11.4% in August 2022 and was 2.7% in December 2023. At the same distance from July 1972, in June 1974, it was 14.7%. Food inflation was already 7.0% in January 2022, so wheat was not where it started that time.

My reading of the difference is that in 2022 the grain was there and could not sail, and everybody could see that, so the price was back where it started in the month the agreement was signed. In 1972 the grain left the country for good at the old price, and the people selling it found out the total afterwards. The two price lines can't show that by themselves.

For anyone who follows a commodity that feeds into consumer prices, the price is the last place where a shortage shows. The series to watch are the stocks against a year of use, who holds them, and whether large export sales are reported when they are made. In consumer prices it helps to keep food and energy apart from the rest, because in 1973 the index without them was at 3.2% in the month that food was at 19.8%, and it took another eighteen months before it peaked.


### Data and method

**Source:** the monthly prices of US hard red winter wheat, maize, soybeans and crude oil come from the [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} of the World Bank (The Pink Sheet), January 1960 to December 2023. US inflation of food, energy, all items and all items less food and energy comes from the consumer price index for all urban consumers of the Bureau of Labor Statistics, 1971 to 2023.

**How the series is built:** each price is the average of a month in US dollars per tonne, and per barrel for oil. The oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate. Inflation is the change in an index on the same month a year earlier, on indices that are not seasonally adjusted.

**What I did to it:** prices are divided by their value of July 1972, or of January 2022 in the last chart. The real wheat price is the dollar price deflated with the US consumer price index, and both the real and the dollar price are set to 100 at their average of 1960 to 1971. I converted the contract price and the quantity from bushels to tonnes at 36.74 bushels of 60 pounds a tonne.

**Limits:** the World Bank price is an export quotation at the US Gulf and differs from what a farmer got or what a Soviet contract paid. The quantities, prices and dates of the sales, the subsidy, the stocks, the acreage and the harvests are not in the data. They come from the statement of the General Accounting Office and the two papers listed here, which were written in 1973 with the figures known then. The United States had price controls from 1971 to 1974, which moved some of the rise in food prices between months.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Clifton B. Luttrell, "[The Russian Wheat Deal: Hindsight vs. Foresight](https://fraser.stlouisfed.org/title/review-federal-reserve-bank-st-louis-820/october-1973-24362){:target="_blank"}" (Federal Reserve Bank of St. Louis Review, October 1973), on what the market expected at the time and on the farm policy behind the stocks. John A. Schnittker, "[The 1972-73 Food Price Spiral](https://www.brookings.edu/articles/the-1972-73-food-price-spiral/){:target="_blank"}" (Brookings Papers on Economic Activity, 1973), with the harvests and the other causes of the rise. Elmer B. Staats, "[Russian Wheat Sales and Agriculture's Role in Expanding U.S. Wheat Exports](https://www.gao.gov/products/094557){:target="_blank"}" (statement of the Comptroller General to the Senate Committee on Agriculture and Forestry, 8 March 1973), with the dates, quantities and subsidy rates of the sales.

{% include ft-charts-script.html %}

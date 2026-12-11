---
title: "The 1973 Soybean Embargo: An Export Ban at the Price Peak"
date: 2029-02-06 15:00:00 +0100
last_modified_at: 2029-02-06
permalink: /articles/soybean-embargo-1973
excerpt: "Soybeans averaged $470 a tonne in June 1973, 3.4 times their price of a year earlier. On 27 June the United States stopped exporting them. The soybean embargo of 1973 lasted five days, and the price was 29.8% lower a month later."
description: "The soybean embargo of 1973 in data: soybeans cost 3.4 times as much as a year earlier, the US banned exports on 27 June 1973, and food inflation reached 20.3%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "With food prices rising four times as fast as other prices, the largest soybean grower in the world stopped its exports for five days. Its customers spent the next twenty years finding another supplier."
key_points:
  - "Soybeans averaged $470 a tonne in June 1973 against $138 in June 1972, which is 3.4 times as much, and $330 in July 1973, the month after the United States banned their export."
  - "US food prices were 13.6% higher than a year earlier in June 1973, against 3.2% for prices without food and energy, and the ban did not stop that: food inflation was 20.3% in December 1973."
  - "After inflation the price of June 1973 is the highest of the 62 years from 1962 to 2023, and Japan, which bought 90% of its soybeans from American farmers, set up the agency in 1974 that paid for new soybean land in Brazil."
cover:
  image: /assets/images/articles/soybean-embargo-1973/cover.jpg
  alt: "A faded colour photograph of a cargo ship being loaded at a tall concrete grain elevator on the waterfront of Duluth in June 1973, with dust in the air and sunlight on the water."
  credit: "Dust fills air as ships are loaded from a grain elevator in Duluth, Minnesota, June 1973, photo by Donald Emmerich for DOCUMERICA, US National Archives 551577, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Dust_fills_air_as_ships_are_loaded_from_the_Cargill_grain_elevator_-_NARA_-_551577.jpg"
  position: "50% 50%"
  creator: "Donald Emmerich"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 27 June 1973 the United States stopped all exports of soybeans and cottonseed. Soybeans delivered in Rotterdam averaged $470 a tonne that month. A year earlier, in June 1972, they had cost $138.

Why did the country that grew most of the world's soybeans refuse to sell them abroad, and did it help? The soybean embargo of 1973 was meant to keep animal feed, and with it meat and eggs, affordable for American consumers at a moment when prices in the shops were frozen and prices on the farm were not. It lasted five days in its full form and three months as a system of licences. The price of soybeans fell after it, but food inflation in the United States went on rising for half a year, and the buyers abroad started looking for another supplier. It matters beyond soybeans because an export ban tends to arrive when a price is at its highest, which is also when it costs the exporter the most trust. I use the monthly prices of the World Bank's Pink Sheet from January 1960 to December 2023, the consumer price index of the US Bureau of Labor Statistics for 1972 to 1975, and the papers of the Nixon administration published by the US State Department.

## Soybeans Rose to 3.4 Times Their Price in a Year

For more than a decade soybeans had been a quiet market. The price averaged $110 a tonne over the 1960s and stayed between $107 and $140 from January 1970 to June 1972. Then three things came together. The Soviet Union [bought](https://farmdocdaily.illinois.edu/2019/05/a-brief-review-of-the-consequential-seventies.html){:target="_blank"} about 434 million bushels of American wheat and 37 million bushels of soybeans in July and August 1972, which I describe in [how the Soviet grain deal of 1972 tripled the price of wheat](/articles/soviet-grain-deal-1972). An El Niño off the coast of Peru hurt the anchovy catch in the winter of 1972 to 1973, and fish meal is the other large source of protein in animal feed. And the dollar was devalued, which made American crops cheaper for anyone paying in yen or marks. The price per month, with wheat and maize on the second tab:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

# the average price of each month in US dollars per tonne
prices = economics.get_commodity_prices(commodity=["Soybeans", "Wheat US HRW", "Maize"]).astype(float)
prices.index = prices.index.astype(str)
data = prices.loc["1970-01":"1976-12"]

# each crop against its own price of June 1972
index = data / data.loc["1972-06"] * 100

soybeans = prices["Soybeans"]
times_in_a_year = soybeans["1973-06"] / soybeans["1972-06"]
fall_in_july = soybeans["1973-07"] / soybeans["1973-06"] - 1
first_month_above = soybeans["1973-07":][soybeans["1973-07":] > soybeans["1973-06"]].index[0]
```
{% endcapture %}
{% include ft-chart.html id="soy-prices" src="/assets/data/article-charts.json" label="Price of soybeans in US dollars per tonne, and prices of soybeans, wheat and maize with June 1972 at 100, monthly, January 1970 to December 1976" code=code_prices mcp="What were the monthly prices of soybeans, US hard red winter wheat and maize in the World Bank commodity price data from January 1970 to December 1976, and how many times its price of June 1972 did each cost in June 1973?" %}

**Soybeans averaged $470 a tonne in June 1973 against $138 in June 1972, which is 3.4 times as much.** Most of it came at the end. May 1973 was 37.7% above April and June another 31.3% above May, so the price almost doubled in the two months before the ban.

Soybeans were also far ahead of the grains. With June 1972 at 100, soybeans stood at 341 in June 1973, wheat at 181 and maize at 191. Wheat and maize had their own peaks later, in 1974. In the summer of 1973 the shortage was one of protein for animals, and that is what a soybean is mostly used for.

## Food Inflation Was 13.6% When the Ban Came

The price of feed reached the American shopper through meat, eggs and milk. President Nixon had a re-election behind him and wage and price controls in place since 1971, and food was the part of the price index that the controls did not hold. On 13 June 1973 he [announced](https://www.presidency.ucsb.edu/documents/address-the-nation-announcing-price-control-measures){:target="_blank"} a freeze of all prices for at most 60 days, at the level of the first eight days of June. Rents were left out, and so were unprocessed farm products at the farm. In the same speech he said that he would ask Congress for the authority to limit food exports, and that foreign sales would not be allowed to 'price meat and eggs off the American market'. Food next to the other prices:

{% capture code_food %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

# the history of the food and core indices before the last three years needs a free FRED API key:
# Economics(start_date="1960-01-01", end_date="2023-12-31", fred_api_key="...")
economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

# the change in each index on the same month a year earlier
measures = {"Food": "food", "All items": "all", "All items less food and energy": "core"}
inflation = pd.DataFrame(
    {name: economics.get_inflation_rate("United States", measure=measure)["United States"] for name, measure in measures.items()}
).astype(float)
inflation.index = inflation.index.astype(str)
data = inflation.loc["1972-01":"1975-12"]

month_of_the_ban = data.loc["1973-06"]
highest_food_inflation = data["Food"].idxmax(), data["Food"].max()
months_above_june_1973 = data.index[data["Food"] > data.loc["1973-06", "Food"]]
```
{% endcapture %}
{% include ft-chart.html id="soy-food" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States for food, all items, and all items less food and energy, change on the same month a year earlier, January 1972 to December 1975" code=code_food mcp="What was the monthly year-on-year consumer price inflation in the United States for food, for all items and for all items less food and energy from January 1972 to December 1975, and in which month was food inflation highest?" %}

**Food prices were 13.6% higher than a year earlier in June 1973, while prices without food and energy were 3.2% higher.** A year before, in June 1972, both had been close to 3%. Inflation for all items had gone from 2.7% to 6.0% in that year, and almost all of the rise came from the grocery bill.

The freeze made the feed problem worse before the ban tried to solve it. A farmer who raised chickens or pigs bought soybean meal at a free price and sold into a chain where prices were fixed. The ban of 27 June was the attempt to bring the free price down. According to the [State Department's record](https://history.state.gov/historicaldocuments/frus1969-76v31/d175){:target="_blank"}, the embargo was lifted on 2 July and replaced with controls on exports, and on 5 July the controls were extended to another 41 agricultural goods.

It did not hold food prices. The freeze ended, and food inflation went from 13.5% in July to 19.8% in August and 20.3% in December 1973, the highest month of these four years. In every month from August 1973 to July 1974 food prices rose faster than they had in the month of the ban.

## Meal Reached $582 After the Ban and Lost 63% by September

A soybean is rarely eaten as a bean. It is crushed, and about four fifths of what comes out is meal for animal feed and just under one fifth is oil. The ban covered the beans and their products, so the three prices are worth reading next to each other:

{% capture code_products %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

# the average price of each month in US dollars per tonne
prices = economics.get_commodity_prices(commodity=["Soybeans", "Soybean meal", "Soybean oil"]).astype(float)
prices.index = prices.index.astype(str)
data = prices.loc["1973-01":"1974-12"].copy()

# what the meal and the oil of a tonne of beans sold for, before the cost of crushing
data["Meal and oil from a tonne"] = 0.80 * data["Soybean meal"] + 0.18 * data["Soybean oil"]
gap = data["Meal and oil from a tonne"] - data["Soybeans"]

meal = prices["Soybean meal"]
meal_fall = meal["1973-09"] / meal["1973-07"] - 1
```
{% endcapture %}
{% include ft-chart.html id="soy-products" src="/assets/data/article-charts.json" label="Prices of soybeans, soybean meal and soybean oil in US dollars per tonne, and a tonne of soybeans next to the meal and oil it yields, monthly, January 1973 to December 1974" code=code_products mcp="What were the monthly prices of soybeans, soybean meal and soybean oil in US dollars per tonne in the World Bank commodity price data from January 1973 to December 1974, and in which month was soybean meal most expensive?" %}

**Soybean meal averaged $582 a tonne in July 1973, the month after the ban, and $218 in September, a fall of 62.5% in two months.** The beans had already turned. They averaged $330 in July, 29.8% less than in June, and $239 in November, about half the price of the peak.

In an ordinary month the meal and oil from a tonne of beans sell for about what the tonne costs, with a little over for the crusher. In June 1973 that was $480 against $470. July was different, with $565 against $330, a gap of $235. These are prices in Rotterdam, so they show the buyer's side. I read the gap as a shortage of feed that was ready to use, more than of beans, in the weeks after the ban. That is my reading of two lines. The data shows the gap and says nothing about who paid it.

By September the gap was gone, and the reason was in the fields. The crop of 1973 turned out [larger than expected](https://farmdocdaily.illinois.edu/2025/05/trade-conflicts-and-long-term-consequences-are-soybeans-doomed-to-repeat-history.html){:target="_blank"}, and the administration ended the controls and reinstated the contracts by 1 October 1973. The ban and the fall in price happened in the same weeks, and these prices cannot say more than that. With a harvest of that size the price would probably have come down without a ban.

## After Inflation the June 1973 Price Was Never Reached Again

In dollars of the day, soybeans next cost more than $470 a tonne in November 2007, more than 34 years later. That comparison flatters the later years, because a dollar bought far less by then. The same price corrected for US consumer prices:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

# the average price of each month in US dollars per tonne
nominal = economics.get_commodity_prices(commodity=["Soybeans"])["Soybeans"].astype(float)

# the same price in the dollars of December 2023
real = economics.get_commodity_prices(commodity=["Soybeans"], deflate_with="United States")["Soybeans"].astype(float)

data = pd.DataFrame({"After inflation": real, "In dollars": nominal})
data.index = data.index.astype(str)
data = data.loc["1962-01":"2023-12"]

record = data["After inflation"].idxmax(), data["After inflation"].max()
average_1962_to_1969 = data.loc["1962-01":"1969-12", "After inflation"].mean()
august_2012 = data.loc["2012-08"]
```
{% endcapture %}
{% include ft-chart.html id="soy-real" src="/assets/data/article-charts.json" label="Price of soybeans in US dollars per tonne, in dollars of the day and in dollars of December 2023, monthly, January 1962 to December 2023" code=code_real mcp="What was the monthly price of soybeans in the World Bank commodity price data from January 1962 to December 2023 in real terms, deflated with United States consumer prices, and in which month was the real price highest?" %}

**In dollars of December 2023, soybeans cost $3,262 a tonne in June 1973, the highest month of the 62 years from 1962 to 2023.** The average of 1962 to 1969 in the same dollars was $1,058. The best month of the commodity boom that followed, August 2012 with $684 in dollars of the day, comes to $911, which is 72% below the month of the embargo.

One reason the price never came back is that the buyers made sure of other sellers. Japan was the largest customer. It [imported 97%](https://farmdocdaily.illinois.edu/2025/05/trade-conflicts-and-long-term-consequences-are-soybeans-doomed-to-repeat-history.html){:target="_blank"} of the soybeans it used, for tofu, miso and soy sauce as much as for feed, and 90% came from American farmers. The embassy in Tokyo reported the government's 'deep concern' the day after the ban, and 'increased talk in Japan of need to diversify sources of supply'. A member of the National Security Council staff, Charles Cooper, wrote to Henry Kissinger on 9 July 1973 that Japan and Europe would 'almost certainly take new measures to increase their self sufficiency and to develop new sources'.

Japan did both. In 1974 it set up its agency for development cooperation, which went on to invest in soybean growing in the Cerrado, the savannah of central Brazil, in a programme that ran for about twenty years. Brazil planted 19 million acres of soybeans in 1977, and in 2013 it shipped more soybeans than the United States for the first time. The embargo is one cause of that among several. Brazil had the land, and a price of $470 had shown what the crop could earn. But the five days gave Japan a reason to help.

## Then and Now: Palm Oil Fell 37% in Three Months After Indonesia's 2022 Ban

The same decision was taken in Jakarta 49 years later. Indonesia is the largest producer and exporter of palm oil. In the weeks after Russia invaded Ukraine in February 2022, the prices of all cooking oils went up, and palm oil reached a record monthly average of $1,777 a tonne in March 2022, and cooking oil became expensive in Indonesian shops. On 22 April President Joko Widodo [announced](https://setkab.go.id/en/govt-bans-cooking-oil-export/){:target="_blank"} a ban on exports of cooking oil and its raw materials from 28 April. On 19 May he [announced](https://setkab.go.id/en/govt-to-reopen-cooking-oil-export-starting-may-23/){:target="_blank"} that exports would reopen on 23 May, and named the 17 million people who work in the palm oil industry as one of the reasons. Both prices, counted in months from the month of the ban:

{% capture code_bans %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

prices = economics.get_commodity_prices(commodity=["Soybeans", "Palm oil", "Soybean oil", "Sunflower oil"]).astype(float)
prices.index = prices.index.astype(str)


def since(series: pd.Series, month: str, steps: int = 20) -> list:
    """The series from a month to 20 months after it, with that month at 100."""
    position = series.index.get_loc(month)
    return list(series.iloc[position : position + steps + 1] / series[month] * 100)


data = pd.DataFrame(
    {"Soybeans from June 1973": since(prices["Soybeans"], "1973-06"), "Palm oil from April 2022": since(prices["Palm oil"], "2022-04")}
)

oils = prices.loc["2021-01":"2023-12", ["Palm oil", "Soybean oil", "Sunflower oil"]]
palm = prices["Palm oil"]
fall_to_july_2022 = palm["2022-07"] / palm["2022-04"] - 1
```
{% endcapture %}
{% include ft-chart.html id="soy-then-now" src="/assets/data/article-charts.json" label="Price of soybeans by months since June 1973 and of palm oil by months since April 2022, with the month of the export ban at 100, and prices of palm oil, soybean oil and sunflower oil in US dollars per tonne, January 2021 to December 2023" code=code_bans mcp="What were the monthly prices of palm oil, soybean oil and sunflower oil in US dollars per tonne in the World Bank commodity price data from January 2021 to December 2023, and how far did palm oil fall between April 2022 and July 2022?" %}

**Palm oil averaged $1,683 a tonne in April 2022 and $1,057 in July 2022, a fall of 37.2% in three months.** Soybeans had lost 43.4% three months after their ban. The two lines end close together as well. With the month of the ban at 100, soybeans stood at 49.1 twenty months later and palm oil at 48.4.

The two bans have their timing in common. Each came within a month of the highest price and each was withdrawn within weeks. Each was also followed by a fall that the ban cannot take the credit for. Soybeans fell with a large harvest. Palm oil fell together with soybean oil and sunflower oil, which lost 21.3% and 31.6% over the same three months. A government that bans exports at the top gets the blame abroad for the shortage and little of the relief at home, because the relief was coming anyway.

For a professional there are two things to watch when a food price runs up like this. The first is food inflation in the exporting country against the rest of its price index. With a gap like the 10 percentage points between food and other prices in the United States in June 1973, a government starts to weigh its own consumers against its customers abroad. The second is where the importers put their money afterwards, which shows up years later and in other statistics than prices. The price of $470 lasted one month, and the soybean land that Japan helped to pay for in Brazil was planted over the twenty years after it.


### Data and method

**Source:** monthly prices of soybeans, soybean meal, soybean oil, wheat, maize, palm oil and sunflower oil are from the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), January 1960 to December 2023. US inflation of food, all items and all items less food and energy comes from the consumer price index for all urban consumers of the Bureau of Labor Statistics, 1972 to 1975. The dates of the price freeze and the export controls are from President Nixon's address of 13 June 1973 and from volume XXXI of the State Department's Foreign Relations of the United States, 1969 to 1976. The figures on Soviet buying, Japan's imports, the end of the controls and Brazil are from two articles of the University of Illinois, listed below. The dates of the Indonesian ban are from the statements of the Indonesian cabinet secretariat.

**How the series is built:** the Pink Sheet gives the average price of each month in US dollars per tonne. The soybeans are US soybeans and the meal is soybean meal, both delivered in Rotterdam, and the soybean oil is priced at the mill in the Netherlands. Wheat is US hard red winter and maize US No. 2 yellow, both at the US Gulf. Palm oil is Malaysian palm oil delivered in north-west Europe.

**What I did to it:** for the comparison of crops I set each to 100 at its own price of June 1972. The value of the products of a tonne of soybeans is 0.80 times the price of meal plus 0.18 times the price of oil, without the cost of crushing. The real price is the monthly price corrected with US consumer prices and stated in dollars of December 2023. It starts in January 1962, because the monthly consumer price index I use has gaps in 1960 and 1961. For the two bans I counted the months from June 1973 and April 2022 and set those months to 100. Inflation is the change in each index on the same month a year earlier.

**Limits:** monthly averages hide the days of the ban itself, which fell at the very end of June 1973. The prices are those paid in Europe and not those on an American farm or in Japan. The shares of meal and oil in a bean are round figures and differ by crop and by mill. The prices show what happened around each ban and cannot separate the ban from the harvest or from the other oils. The licence rules of July to September 1973 are not in these sources in detail, so I only give their start and their end.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet and the consumer price index directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Joana Colussi, Jonathan Coppess, Nick Paulson and Gary Schnitkey, "[Trade Conflicts and Long-Term Consequences: Are Soybeans Doomed to Repeat History?](https://farmdocdaily.illinois.edu/2025/05/trade-conflicts-and-long-term-consequences-are-soybeans-doomed-to-repeat-history.html){:target="_blank"}" (farmdoc daily 15:90, University of Illinois, 15 May 2025), on the embargo, Japan and the rise of Brazil. Jonathan Coppess, "[A Brief Review of the Consequential Seventies](https://farmdocdaily.illinois.edu/2019/05/a-brief-review-of-the-consequential-seventies.html){:target="_blank"}" (farmdoc daily 9:99, 30 May 2019), for the farm policy of the decade. Charles Cooper, "[Phase IV: the Opportunity to Minimize Export Controls](https://history.state.gov/historicaldocuments/frus1969-76v31/d175){:target="_blank"}" (memorandum to Henry Kissinger, 9 July 1973, Foreign Relations of the United States, 1969 to 1976, volume XXXI, document 175), written inside the administration twelve days after the ban.

{% include ft-charts-script.html %}

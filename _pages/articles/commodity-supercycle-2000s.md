---
title: "The 2000s Commodity Supercycle: Copper Rose Sixfold"
seo_title: "Commodity Supercycle Explained: The 2000s Metals Boom"
date: 2027-09-28 15:00:00 +0200
last_modified_at: 2027-09-28
permalink: /articles/commodity-supercycle-2000s
excerpt: "Copper cost $1,560 a tonne on average in 2002 and $9,868 in February 2011, 6.3 times as much. China grew 10.7% a year in between, and iron ore lost 78% of its price once that growth slowed."
description: "The commodity supercycle explained: copper rose from $1,560 a tonne in 2002 to $9,868 in February 2011 while China grew 10.7% a year, then iron ore fell 78%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For nine years one country built cities, railways and power lines faster than the world's mines could supply the metal. Metal prices rose all that time, and so did the currencies of the countries that sold it."
key_points:
  - "Copper went from an average of $1,560 a tonne in 2002 to $9,868 in February 2011, 6.3 times as much, and the average of six base metals stood at 483 with 2002 at 100."
  - "China's economy grew 10.7% a year on average from 2002 to 2011 and invested 46.3% of its GDP in 2011, up from 34.1% in 2000."
  - "From 2012 to 2016 China grew 7.4% a year, and iron ore fell 78%, from $187.20 a tonne in February 2011 to $40.50 in December 2015."
cover:
  image: /assets/images/articles/commodity-supercycle-2000s/cover.jpg
  alt: "A large yellow electric shovel loads broken rock into a mining truck on a pale grey bench of the Chuquicamata open-pit copper mine in Chile."
  credit: "Loading of rock at the Chuquicamata copper mine, Chile, 2009, Pierre cb, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Chuquicamata-Chile-2009.JPG"
  position: "55% 50%"
  creator: "Pierre cb"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In February 2011 a tonne of copper cost $9,868 on average. In 2002 it had cost $1,560, so in nine years the price had risen to 6.3 times its old level.

What is a commodity supercycle, and what drove the one of the 2000s? A supercycle is a rise in the prices of many raw materials at once that lasts for a decade or longer, because demand grows faster than mines and wells can be opened. Bilge Erten and José Antonio Ocampo [count four of them since 1865](https://econpapers.repec.org/RePEc:eee:wdevel:v:44:y:2013:i:c:p:14-30){:target="_blank"}. The one that started around 2002 had a single large buyer, which was China, and it ended when China's growth slowed. That matters for anyone who holds mining shares or the bonds and currencies of the countries that export raw materials, because those move with the same demand. I follow the prices, China's growth and the currencies of three exporters from 2000 to 2016, with the World Bank's monthly commodity prices, the OECD's national accounts and exchange rates, and the Global Macro Database.

## Copper Rose to Six Times Its Price of 2002

Copper, iron ore and crude oil are priced in different units, so I set each against its own average price of 2002, the last quiet year before the rise. The three prices with 2002 at 100, and in dollars in the other tabs:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2016-12-31")

prices = economics.get_commodity_prices(commodity=["Copper", "Iron ore cfr spot", "Crude oil average"])
prices.index = prices.index.astype(str)

# each price against its own average of 2002
indexed = prices / prices.loc["2002-01":"2002-12"].mean() * 100
indexed = indexed.loc["2000-01":"2016-12"]

# the fall in the second half of 2008, and from the peak of 2011 to the low that followed
copper_2008 = prices.loc["2008-12", "Copper"] / prices.loc["2008-07", "Copper"] - 1
copper_fall = prices.loc["2016-01", "Copper"] / prices.loc["2011-02", "Copper"] - 1
iron_ore_fall = prices.loc["2015-12", "Iron ore cfr spot"] / prices.loc["2011-02", "Iron ore cfr spot"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cs-prices" src="/assets/data/article-charts.json" label="Copper, iron ore and crude oil prices against their average of 2002, 2000 to 2016" code=code_prices mcp="Using the World Bank commodity price data, what were the monthly prices of copper, iron ore and the average crude oil price from January 2000 to December 2016 when the average price of each in 2002 is set to 100, and in which month did each peak?" %}

**Copper stood at 633 in February 2011, with 2002 at 100.** Iron ore reached 673 in March 2008, and crude oil 533 in July 2008, at $132.80 a barrel.

The rise came in two parts. In the second half of 2008, during the financial crisis, copper lost 63% of its price in five months, from $8,414 a tonne in July to $3,072 in December. Two years later it was above its old peak. A fall that large, undone so quickly, tells me that the demand underneath was still there.

## China Grew 10.7% a Year for a Decade

That demand came from one country more than from any other. China [joined the World Trade Organization on 11 December 2001](/articles/china-wto-accession), and in the decade that followed it built factories, housing, railways and a power grid at a pace no large economy had reached before. All of that takes steel, copper and energy. The growth of China's economy next to that of the United States, and in the second tab the share of each economy that went to investment:

{% capture code_china %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2016-12-31")

# real GDP against the same quarter a year earlier
growth = economics.get_gross_domestic_product_growth(countries=["China", "United States"], year_over_year=True)
growth.index = growth.index.astype(str)
growth = growth.loc["1993Q1":"2016Q4"]

average_2002_2011 = growth.loc["2002Q1":"2011Q4"].mean()
average_2012_2016 = growth.loc["2012Q1":"2016Q4"].mean()

# gross capital formation as a share of GDP
investment = economics.get_investment_to_gdp_ratio(countries=["China", "United States"])
investment.index = investment.index.astype(str)
investment = investment.loc["1990":"2016"]
```
{% endcapture %}
{% include ft-chart.html id="cs-china" src="/assets/data/article-charts.json" label="Real GDP growth and investment as a share of GDP in China and the United States" code=code_china mcp="What was the year over year real GDP growth of China and the United States per quarter from 2002 to 2016, what was the average for each from 2002 to 2011 and from 2012 to 2016, and what was the investment to GDP ratio of both countries in 2000 and 2011 in the Global Macro Database?" %}

**China's economy grew 10.7% a year on average from 2002 to 2011, against 1.8% for the United States.** Next to the speed, it matters what the growth consisted of.

China invested 34.1% of its GDP in 2000 and 46.3% in 2011, while the United States invested 19.0% in that year. An economy that puts almost half of its output into buildings, infrastructure and machines uses far more metal per dollar than one that spends it on services.

The metal statistics show the same thing. According to UNCTAD, China's share of the world's copper use [rose from 10.5% in 1998 to 19.5% in 2003](https://unctad.org/node/13122){:target="_blank"}, and the US Geological Survey put it at [about 43% of world demand for refined copper in 2012](https://apps.usgs.gov/minerals-information-archives/copper/mis/mis-201212-coppe.pdf){:target="_blank"}.

When the crisis of 2008 cut China's growth to 6.4% in the first quarter of 2009, the government answered with a spending programme of [4 trillion yuan, announced in November 2008](https://treasury.gov.au/publication/chinese-macroeconomic-management-through-the-crisis-and-beyond/2011-01-chinese-macroeconomic-management-through-the-crisis-and-beyond/4-chinas-stimulus-package){:target="_blank"}, much of it for infrastructure. A year later growth was back at 12.2%. That the second half of the price rise followed from this programme is my reading. The data shows the timing but can't prove the cause.

## The Average Base Metal Rose to Almost Five Times Its Price

One metal can rise for its own reasons, such as a strike or a mine that floods. A supercycle shows in all of them at once. To check that, I took the six base metals traded in London, set each against its average of 2002 and averaged the six lines. That average, and the six metals in the other tabs:

{% capture code_metals %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2016-12-31")

metals = economics.get_commodity_prices(commodity=["Copper", "Aluminum", "Nickel", "Zinc", "Lead", "Tin"])
metals.index = metals.index.astype(str)

# each metal against its own average of 2002, and the plain average of the six
indexed = metals / metals.loc["2002-01":"2002-12"].mean() * 100
indexed["Average"] = indexed.mean(axis=1)
indexed = indexed.loc["2000-01":"2016-12"]

# the highest value of each line and the month in which it was reached
peaks = indexed.max()
peak_months = indexed.idxmax()
```
{% endcapture %}
{% include ft-chart.html id="cs-metals" src="/assets/data/article-charts.json" label="Prices of six base metals against their average of 2002, 2000 to 2016" code=code_metals mcp="Using the World Bank commodity price data, what were the monthly prices of copper, aluminum, nickel, zinc, lead and tin from January 2000 to December 2016 when the average price of each in 2002 is set to 100, and what was the highest value of each and of their plain average?" %}

**The average of the six metals stood at 483 in February 2011, with 2002 at 100.** It had been at 462 in May 2007 already, and in between it fell to 180 in December 2008.

The six did not rise by the same amount. Lead peaked at 822, tin at 797 and nickel at 771, all above copper, while aluminium never came above 228. The metals that rose most are the ones for which a new mine takes many years to open. Aluminium is made from bauxite, of which there is plenty, in smelters that can be built in a few years where power is cheap. I think that explains most of the difference, but the prices alone can't confirm it.

## In Real Terms Copper Stayed Below 1974 and Oil Did Not

Nine years of rising prices also contain nine years of inflation. The real price takes that out: each month's price is restated in the dollars of one fixed month with US consumer prices. Copper in dollars of the day and in dollars of December 2016, with crude oil in the second tab:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2016-12-31")

nominal = economics.get_commodity_prices(commodity=["Copper", "Crude oil average"])
nominal.index = nominal.index.astype(str)

# in dollars of December 2016, the last month of the period
real = economics.get_commodity_prices(commodity=["Copper", "Crude oil average"], deflate_with="United States", rounding=2)
real.index = real.index.astype(str)
real = real.loc["1962-01":"2016-12"]

# the peak of 2011 as a share of the peak of 1974, and the last month before it with a higher real price
copper_share = real.loc["2011-02", "Copper"] / real.loc["1974-04", "Copper"]
copper = real.loc[:"2011-01", "Copper"]
last_month_above = copper[copper > real.loc["2011-02", "Copper"]].index[-1]

# the average real copper price from 1975 to 2003
average_1975_2003 = real.loc["1975-01":"2003-12", "Copper"].mean()
```
{% endcapture %}
{% include ft-chart.html id="cs-real" src="/assets/data/article-charts.json" label="Copper and crude oil prices in dollars of the day and in dollars of December 2016, 1962 to 2016" code=code_real mcp="Using the World Bank commodity price data with an end date of 31 December 2016, what was the copper price deflated with United States consumer prices in April 1974 and in February 2011, what was the real crude oil price in November 1979 and July 2008, and in which month before 2011 was the real copper price last higher than in February 2011?" %}

**In dollars of December 2016 the copper price of February 2011 was $10,765 a tonne, 71% of the $15,250 of April 1974.** It was the highest real price since June 1974, a stretch of almost 37 years, but copper had been more expensive in many months between 1964 and 1974.

Oil did set a record. In the same dollars a barrel cost $145.76 in July 2008, above the $129.78 of November 1979, the highest price in the series before then. For copper, what made the 2000s unusual is how long the price stayed high. Between 1975 and 2003 the real price averaged $4,015. The earlier peaks were over within months, and this time the price stayed far above that average for years.

## The Exporters' Currencies Rose and Fell With the Prices

A country that sells raw materials earns more dollars for the same shipments when prices rise, and its currency tends to rise with them. Australia is the largest exporter of iron ore, Chile mines more copper than any other country and Brazil sells iron ore, soybeans and oil. The value of their currencies in US dollars, with the average of 2002 at 100:

{% capture code_currencies %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2016-12-31")

# national currency per US dollar, monthly average
rates = economics.get_exchange_rates(countries=["Australia", "Brazil", "Chile"], period="monthly")
rates.index = rates.index.astype(str)

# the value of each currency in US dollars against its own average of 2002
in_dollars = 1 / rates
currencies = in_dollars / in_dollars.loc["2002-01":"2002-12"].mean() * 100
currencies = currencies.loc["2000-01":"2016-12"]
```
{% endcapture %}
{% include ft-chart.html id="cs-currencies" src="/assets/data/article-charts.json" label="Value of the Australian dollar, the Brazilian real and the Chilean peso in US dollars against 2002, 2000 to 2016" code=code_currencies mcp="What were the monthly average exchange rates of Australia, Brazil and Chile against the US dollar from January 2000 to December 2016 according to the OECD, and how much was each currency worth in US dollars in July 2011 and in January 2016 compared with its average of 2002?" %}

**In July 2011 the Australian dollar bought 198% of the US dollars it had bought in 2002, and the Brazilian real 181%.** The Chilean peso had peaked earlier, at 155 in March 2008.

From 2012 to 2016 China's economy grew 7.4% a year on average, which is fast by any other standard but more than 3 percentage points below the decade before. Iron ore fell 78% from February 2011 to December 2015, and copper 55% to January 2016.

In January 2016 the Australian dollar stood at 129 and the peso at 95, and the real, at 70, was worth less than in 2002. Oil held out until the middle of 2014, and its fall is the subject of [the 2014 oil price crash](/articles/oil-price-crash-2014).

## Then and Now: From 2020 Copper Doubled in Two Years and Fell Back

The next large rise in metal prices started in the spring of 2020. Copper cost $5,058 a tonne in April 2020, when the pandemic had closed factories across the world, and $10,231 in March 2022, a month after Russia invaded Ukraine and the World Bank spoke of [one of the largest supply shocks to commodity markets in decades](https://www.worldbank.org/en/news/press-release/2022/04/26/food-and-energy-price-shocks-from-ukraine-war){:target="_blank"}. That was above the $9,868 of February 2011. The prices from 2019 to 2023 and, in the second tab, copper after its low of April 2020 set against copper after its low of October 2001:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Copper", "Iron ore cfr spot", "Crude oil average"])
prices.index = prices.index.astype(str)

# each price against its own average of 2019
later = prices / prices.loc["2019-01":"2019-12"].mean() * 100
later = later.loc["2019-01":"2023-12"]


def path(start, months=44):
    after = prices.loc[start:, "Copper"].iloc[: months + 1]
    return pd.Series((after / after.iloc[0] * 100).values)


# the copper price in the 44 months after each low, with that month at 100
paths = pd.DataFrame({"From October 2001": path("2001-10"), "From April 2020": path("2020-04")})

# China's growth against the same quarter a year earlier, averaged over 2020 to 2023
growth = economics.get_gross_domestic_product_growth(countries="China", year_over_year=True)
growth.index = growth.index.astype(str)
average_2020_2023 = growth.loc["2020Q1":"2023Q4"].mean()

# copper in dollars a tonne from 2000 to the end of 2025
copper_since_2000 = prices.loc["2000-01":"2025-12", "Copper"]

# the same prices in dollars of December 2025, to compare the two highs after inflation
real = economics.get_commodity_prices(commodity=["Copper"], deflate_with="United States", rounding=2)
real.index = real.index.astype(str)
real_highs = real.loc[["2011-02", "2025-12"], "Copper"]
```
{% endcapture %}
{% include ft-chart.html id="cs-then-now" src="/assets/data/article-charts.json" label="Copper, iron ore and crude oil prices from 2019 to 2023, the copper price after October 2001 and April 2020, and the copper price from 2000 to 2025" code=code_then_now mcp="Using the World Bank commodity price data, what was the monthly copper price from April 2020 to December 2023 and from October 2001 to June 2005, and how do the two paths compare when the first month of each is set to 100? What was the monthly copper price from January 2000 to December 2025, and the iron ore price in December 2023 and December 2025?" %}

**After 23 months copper stood at 202% of its price of April 2020, and after 44 months, in December 2023, at 166%.** In the 2000s it went the other way. Copper was at 130% of its price of October 2001 after 23 months and at 256% after 44, and it went on rising until February 2011.

The difference, as I read it, lies in the demand behind the price. The rise that began in 2020 came with the reopening of the world economy and with supply that was cut off, and neither lasts for a decade. China's economy grew 4.9% a year on average from 2020 to 2023, less than half its pace of the 2000s. To tell a supercycle from a spike I would watch the growth of the largest buyer and the share of its economy that goes into investment, then the real price against its own long average, and whether all the metals move or only one.

After 2023 copper rose again. In December 2025 it averaged $11,785 a tonne, above the $9,868 of February 2011 and the highest month in the series in dollars of the day, although after inflation it was still below February 2011. Iron ore did not follow, at $104.60 a dry tonne that month against $137.10 in December 2023.


### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1962 to 2025; quarterly real GDP growth from the OECD's Quarterly National Accounts, 1993 to 2023; monthly average exchange rates from the OECD, 2000 to 2016; investment as a share of GDP from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1990 to 2016; and the monthly US consumer price index of the Bank for International Settlements, 1962 to 2016.

**How the series is built:** every price is the average of a month in US dollars: per tonne for the metals, per dry tonne for iron ore and per barrel for crude oil. The oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude. Growth is the change in real GDP on the same quarter a year earlier. Exchange rates are monthly averages in national currency per US dollar.

**What I did to it:** I divided each price by its own average of 2002, and for the last chart by its average of 2019. The base metal average is the plain mean of the six indexed metals and is my own index. I restated copper and oil in dollars of December 2016 with the US consumer price index, starting in 1962 because the index has gaps before that. I inverted the exchange rates, so that a higher value means a stronger currency, and set them against their average of 2002. Growth over a period is the plain average of the quarterly figures.

**Limits:** monthly averages hide the daily extremes, so the peaks here are lower than the highest prices traded. Iron ore was sold under yearly contracts until the middle of the 2000s, which makes its line a staircase in the first years. An equal weight for each metal gives tin as much say as copper, which no index based on trade would do. The prices and growth rates show that the rise and China's expansion ran together. How much of the rise came from China, from low interest rates, from investors or from a lack of new mines can't be read from them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bilge Erten and José Antonio Ocampo, "[Super Cycles of Commodity Prices Since the Mid-Nineteenth Century](https://econpapers.repec.org/RePEc:eee:wdevel:v:44:y:2013:i:c:p:14-30){:target="_blank"}" (World Development, 2013), which dates four supercycles since 1865 and finds that those of metals follow world GDP. UNCTAD, "[Commodity Atlas: Copper](https://unctad.org/node/13122){:target="_blank"}", a two-page overview of who mines, refines and uses the metal.

{% include ft-charts-script.html %}

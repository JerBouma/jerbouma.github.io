---
title: "The 1973 Oil Crisis: The Embargo and the End of the Boom"
seo_title: "1973 Oil Crisis Explained: The Embargo and the End of the Boom"
date: 2029-10-16 15:00:00 +0200
last_modified_at: 2028-08-01
permalink: /articles/oil-crisis-1973
excerpt: "In the autumn of 1973 a war in the Middle East made oil dear for good, and the long post-war boom of the rich economies ended with it."
description: "The 1973 oil crisis explained: the oil price rose from $2.70 to $13.00 a barrel in four months, inflation passed 10% and the S&P 500 lost 53% in real terms."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the autumn of 1973 the Arab oil producers stopped selling oil to the United States and some of its allies. The embargo was over by the spring, but its effects lasted far longer."
cover:
  image: /assets/images/articles/oil-crisis-1973/cover.jpg
  alt: "A black-and-white photo of a group of young people having a picnic on the lanes of an empty Dutch motorway, with one car passing in the distance."
  credit: "Picnic on a motorway on the first car-free Sunday in the Netherlands, 4 November 1973, Rob Mieremet / Anefo, Nationaal Archief, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Picknicken_op_een_autosnelweg,_Bestanddeelnr_926-8033.jpg"
  position: "50% 55%"
  creator: "Rob Mieremet / Anefo"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On Sunday 4 November 1973 the motorways of the Netherlands were empty. The government had banned driving for the day, the first of the car-free Sundays of that winter, and people used the lanes for a walk or a picnic. The Netherlands was one of the few countries the Arab oil producers had stopped supplying, next to the United States, Portugal and South Africa.

For a quarter of a century the rich economies had grown faster than ever before, on oil that was cheap and that seemed to be there in any amount. This is the story of how a war in the Middle East changed the price of that oil, and of what the new price did to inflation, to share prices and to the long boom.

## A War Turned Oil Into a Weapon

In October 1973 Egypt and Syria attacked Israel on Yom Kippur, the holiest day of the Jewish year. The Arab oil producers agreed to cut their output, and when President Nixon asked Congress for emergency military aid to Israel, they stopped their deliveries to the United States altogether.[^fed] The embargo was soon extended to other countries that supported Israel, the Netherlands among them.[^state] The producers around the Persian Gulf also raised their posted price, the official price of their oil, once in October and again from New Year's Day:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")
oil.index = oil.index.astype(str)
long_run = oil.loc["1970-01":"2025-12"]
oil = oil.loc["1970-01":"1975-12"]

# how many times the price rose between September 1973 and January 1974
times = oil.loc["1974-01"] / oil.loc["1973-09"]

# the price in dollars of December 2025, with the US consumer price index
cpi = economics.get_shiller_stock_market_data()["Consumer Price Index"]
cpi.index = cpi.index.astype(str)
months = ["1973-09", "1974-01", "2025-12"]
in_2025_dollars = long_run.loc[months, "Crude oil average"] * cpi.loc["2025-12"] / cpi.loc[months]

# who received the money: the current account as a share of GDP
account = economics.get_current_account_balance_to_gdp_ratio(
    countries=["Saudi Arabia", "United Kingdom", "Italy", "Japan"]
)
account.index = account.index.astype(str)
account = account.loc["1973":"1975"]
```
{% endcapture %}
{% include ft-chart.html id="o73-price" src="/assets/data/article-charts.json" label="Crude oil price, 1970 to 1975 and 1970 to 2025" code=code_price mcp="What was the monthly average crude oil price in the World Bank commodity price data from January 1970 to December 2025, and how many times did it rise between September 1973 and January 1974?" %}

**In four months a barrel of oil became almost five times as dear.**

The embargo itself did not last. By March 1974 American diplomacy had brought Egypt and Israel to a first agreement, talks with Syria were under way, and the producers lifted the embargo.[^state] The missing barrels came back within half a year, but the price stayed where it was. The producers had found out that they could set it, and during the embargo the United States had been unable to make up for the lost barrels, because its own oil fields had little spare capacity left. Next to that, the Federal Reserve's history of the episode points to a motive of the producers that had little to do with the war: oil was priced in dollars, and the dollar had lost value since its link to gold was cut in 1971, so every barrel bought the producers less than before.[^fed]

A higher price for the same oil moves income from the countries that buy it to the countries that sell it. In 1974 Saudi Arabia earned so much more abroad than it spent that the difference came to about half the size of its whole economy, while importers such as Britain and Italy ran deficits.

In December 2025 a barrel cost about $61 on average. Half a century of inflation sits in that figure, so a fair comparison puts every price in dollars of December 2025. The price before the embargo then comes to about $19 and that of January 1974 to about $90. Oil was far dearer than before the embargo, and cheaper than in that first winter after it.

## Prices Had Started Rising Before the Oil Did

Oil goes into nearly everything that is made or moved, so a dearer barrel reaches the prices in the shops within months. The seven largest market economies all felt it:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2023-12-31")

inflation = economics.get_inflation_rate(
    countries=["United States", "Japan", "Germany", "United Kingdom", "France", "Italy", "Canada"],
    period="yearly",
)
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1965":"1978"]

# the average of the eight years before the shock
before = inflation.loc["1965":"1972"].mean()
```
{% endcapture %}
{% include ft-chart.html id="o73-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States, Japan, Germany, the United Kingdom, France, Italy and Canada, 1965 to 1978" code=code_inflation mcp="What was the yearly consumer price inflation rate of the United States, Japan, Germany, the United Kingdom, France, Italy and Canada from 1965 to 1978, and in which year did each peak?" %}

**In 1974 inflation passed 10% in every one of these economies except West Germany.**

Prices were far from calm when oil went up, though. By the middle of 1973, as Arthur Burns, the chairman of the Federal Reserve, described it, the prices of industrial goods were already rising fast, factories were running at full capacity and materials were in short supply.[^fed] Food and other commodities had become dearer before oil did, and borrowing had been cheap and plentiful in most of these countries since the system of fixed exchange rates agreed at Bretton Woods broke down. Robert Barsky and Lutz Kilian go furthest with that argument: in their reading the inflation of the 1970s comes down to monetary policy, with the oil price as much a result as a cause. I can't settle that with a chart. What the data does show is the order of events, and inflation moved first.

Japan and West Germany are the two to compare. Japan imported nearly all of its oil and had the worst inflation of the seven in 1974, more than a fifth in a single year, yet four years later it was back to about 4%. West Germany kept its inflation far lower, while Britain and Italy still had high inflation five years after the shock. The same oil price left very different inflation behind, which says that the way wages and central banks responded counted for at least as much as the price of a barrel.

## Investors Paid Far Less for the Same Profits

For people who held shares, what counts is what their money would buy, so I set the S&P 500, an index of large American companies, against consumer prices. The slide began early in 1973, months before the war:

{% capture code_stocks %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2023-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# the index in dollars of the day and divided by consumer prices, January 1973 = 100
stocks = pd.DataFrame(
    {"In dollars of the day": shiller["Price"], "In real terms": shiller["Price"] / shiller["Consumer Price Index"]}
)
stocks = stocks / stocks.loc["1973-01"] * 100
stocks = stocks.loc["1965-01":"1987-12"]

# the fall to December 1974, and what prices, earnings and the multiple did
fall = stocks.loc["1974-12"] / 100 - 1
prices = shiller.loc["1974-12", "Consumer Price Index"] / shiller.loc["1973-01", "Consumer Price Index"] - 1
earnings = shiller.loc["1974-12", "Earnings"] / shiller.loc["1973-01", "Earnings"] - 1
multiple = (shiller["Price"] / shiller["Earnings"]).loc[["1973-01", "1974-12"]]

# the first month after January 1973 in which each version was above 100 again
after = stocks.loc["1973-02":]
back = (after > 100).idxmax()
```
{% endcapture %}
{% include ft-chart.html id="o73-stocks" src="/assets/data/article-charts.json" label="S&P 500 in real terms and in dollars of the day, January 1973 = 100, 1965 to 1987" code=code_stocks mcp="Using the Shiller US stock market data, how far did the S&P 500 price fall between January 1973 and December 1974 in nominal terms and after dividing by the consumer price index, and in which month was the real price back above its level of January 1973?" %}

**After inflation, the S&P 500 lost more than half of its value in two years.**

The companies themselves kept earning. Their profits per share were higher at the end of 1974 than at the start of 1973. What collapsed was the price investors were willing to pay for those profits. With inflation above 10% and interest rates going up, a dollar of profit several years away was worth far less to them, and that change of mind did all of the damage.

The recovery was slow, and the index in dollars made it look quicker than it was. In dollars of the day the losses were made good by 1980. Measured in what the money would buy, the index sank lower still in the early 1980s and was only back at its level of the start of 1973 in 1987, some fourteen years later.

## The Long Boom Came to an End

The years from 1950 to 1973 were the fastest period of growth these economies had known. Europe and Japan rebuilt after the war and caught up with American factories and methods, and incomes rose year after year. 1973 turned out to be the last year of it:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2023-12-31")

countries = ["United States", "Japan", "Germany", "United Kingdom", "France", "Italy", "Canada"]

output = economics.get_real_gross_domestic_product_per_capita(countries=countries)
output.index = output.index.astype(str)
indexed = (output / output.loc["1973"] * 100).loc["1960":"1985"]

# average yearly growth per head before and after 1973
growth = output.pct_change()
before = growth.loc["1961":"1973"].mean()
after = growth.loc["1974":"1985"].mean()

unemployment = economics.get_unemployment_rate(countries=countries, period="yearly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1973":"1976"]
```
{% endcapture %}
{% include ft-chart.html id="o73-growth" src="/assets/data/article-charts.json" label="Real GDP per capita of the United States, Japan, Germany, the United Kingdom, France, Italy and Canada, 1973 = 100, 1960 to 1985" code=code_growth mcp="What was the average yearly growth of real GDP per capita in the United States, Japan, Germany, the United Kingdom, France, Italy and Canada from 1961 to 1973 and from 1974 to 1985?" %}

**Every one of the seven economies grew more slowly after 1973 than before, and Japan most of all.**

The first two years brought a recession, and unemployment rose sharply in the United States and West Germany. Prices and unemployment were going up at the same time. The economics of the 1960s had treated the two as a choice, more of one or more of the other, and the word stagflation (stagnation plus inflation) came into common use for having both.

The recession ended in 1975, but growth never returned to its old pace. In Japan output per head had grown by about 8% a year before 1973 and grew by about 3% a year after it. A fivefold oil price can't explain that on its own. Japan, Germany, France and Italy had spent the 1950s and 1960s catching up with American technology, and that source of growth was running out anyway. The United States slowed down as well, though, and nobody was ahead of it to catch up with. My reading is that the oil price set the date of the break and decided how deep the first two years were, while the slower trend had more causes than one. The data shows the timing, not the cause.

## Then and Now: Europe Could Buy Its Gas Elsewhere

Half a century later Europe went through an energy shock of the same kind. Russian pipeline deliveries of natural gas started to fall in the summer of 2021,[^bruegel] and after the invasion of Ukraine in February 2022 Russia cut most of what was left.[^iea-gas] Within little more than a year the price of gas in Europe rose almost eightfold, more than oil had in 1973:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2023-12-31")

commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)
oil = commodities["Crude oil average"]
gas = commodities["Natural gas Europe"]
gas_price = gas.loc["2019-01":"2023-12"]


def path(series, start, months=31):
    after = series.loc[start:].iloc[: months + 1]
    return pd.Series((after / after.iloc[0] * 100).values)


# the price in the 31 months after the month before each shock, with that month at 100
paths = pd.DataFrame({"Oil from September 1973": path(oil, "1973-09"), "Gas from May 2021": path(gas, "2021-05")})

inflation = economics.get_inflation_rate(countries=["Germany", "Netherlands"], period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["2021":"2023"]
```
{% endcapture %}
{% include ft-chart.html id="o73-then-now" src="/assets/data/article-charts.json" label="Natural gas price in Europe from 2019 to 2023, and its path after May 2021 against the oil price after September 1973" code=code_then_now mcp="Using the World Bank commodity price data, what was the monthly European natural gas price from January 2019 to December 2023, and how does its path in the 31 months after May 2021 compare with the average crude oil price in the 31 months after September 1973 when both starting months are set to 100?" %}

**The gas price came back down within a year and a half of its peak, which the oil price of 1974 never did.**

Europe replaced the lost Russian gas by shipping in liquefied gas from other suppliers and by using less gas. Inflation in Germany and the Netherlands was well down a year later, whereas Britain and Italy had double-digit inflation for years in the 1970s. In 1973 nobody could replace the producers of the Gulf, and those producers had no wish to see the old price back.

The importing countries drew a lesson too. In November 1974 they founded the International Energy Agency to share their oil supplies in an emergency.[^iea] In [the 2014 oil price crash](/articles/oil-price-crash-2014) I described what happens to the price when the producers stop holding supply back. So the first thing I would want to know about an energy shock is whether the price can come back, and that depends on who else can supply. After that I would watch inflation in the year before the shock, share prices after inflation instead of in money of the day, and output per head against its earlier trend.

[^fed]: [Federal Reserve History, Oil Shock of 1973-74](https://www.federalreservehistory.org/essays/oil-shock-of-1973-74){:target="_blank"}
[^state]: [US Department of State, Office of the Historian, Oil Embargo, 1973-1974](https://history.state.gov/milestones/1969-1976/oil-embargo){:target="_blank"}
[^bruegel]: [Bruegel, European natural gas imports](https://www.bruegel.org/dataset/european-natural-gas-imports){:target="_blank"}
[^iea-gas]: [International Energy Agency, Gas Market Report Q4 2022](https://www.iea.org/reports/gas-market-report-q4-2022){:target="_blank"}
[^iea]: [International Energy Agency, history](https://www.iea.org/about/history){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1970 to 2025; consumer prices, real GDP per capita and current accounts from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1960 to 2023; Robert Shiller's monthly [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, 1965 to 1987, with its US consumer price index up to December 2025; and the OECD's yearly unemployment rates, 1973 to 1976.

**How the series is built:** the oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude, a monthly average in US dollars per barrel. In the 1970s it follows the prices the producers posted. The gas price is the World Bank's European series in US dollars per million British thermal units. Inflation is the change in the yearly average of consumer prices. Shiller's S&P 500 is the monthly average of daily closes, without dividends, next to the US consumer price index and earnings per share of the same month.

**What I did to it:** I divided the S&P 500 by the consumer price index of the same month and set both versions to 100 in January 1973. Real GDP per head is set to 100 in 1973, and the growth figures are plain averages of the yearly changes from 1961 to 1973 and from 1974 to 1985. The oil prices in dollars of December 2025 are the price of the month times the US consumer price index of December 2025, divided by that of the same month. For the comparison of 1973 and 2021, each line is the monthly price divided by the price of the month before the shock.

**Limits:** posted prices changed a few times a year, and the average of three crudes differs somewhat from the price of Arabian Light that the histories of the embargo quote. Monthly averages of the S&P 500 understate the fall between the highest and the lowest daily close, and the index leaves out dividends. May 2021 as the start of the gas shock is my choice. With a later starting month the rise is smaller and the price ends below where it began. The data shows the timing and the size of the moves. What caused the inflation and the slower growth is debated, and the series can't decide it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all four datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James D. Hamilton, "[Historical Oil Shocks](https://econpapers.repec.org/paper/nbrnberwo/16790.htm){:target="_blank"}" (NBER Working Paper 16790, 2011), which sets the embargo next to the other supply disruptions since 1859. Robert B. Barsky and Lutz Kilian, "[Oil and the Macroeconomy Since the 1970s](https://www.aeaweb.org/articles?id=10.1257/0895330042632708){:target="_blank"}" (Journal of Economic Perspectives, 2004), the case that the stagflation of the 1970s was not mainly the work of oil. Olivier Blanchard and Jordi Galí, "[The Macroeconomic Effects of Oil Shocks: Why are the 2000s So Different from the 1970s?](https://econpapers.repec.org/paper/nbrnberwo/13368.htm){:target="_blank"}" (NBER Working Paper 13368, 2007), on why later oil price rises did less harm.

{% include ft-charts-script.html %}

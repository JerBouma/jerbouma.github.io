---
title: "The 1973 Oil Crisis: The Embargo and the End of the Boom"
seo_title: "1973 Oil Crisis Explained: The Embargo and the End of the Boom"
date: 2028-08-01 15:00:00 +0200
last_modified_at: 2028-08-01
permalink: /articles/oil-crisis-1973
excerpt: "Crude oil cost $2.70 a barrel in September 1973 and $13.00 in January 1974, almost five times as much. The embargo behind it lasted five months. The S&P 500 lost 53% in real terms and growth per head slowed in all seven of the largest economies."
description: "The 1973 oil crisis explained: the oil price rose from $2.70 to $13.00 a barrel in four months, inflation passed 10% and the S&P 500 lost 53% in real terms."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The Arab oil embargo lasted five months and the price it left behind stayed. The data shows what that did to inflation, to share prices and to twenty-five years of fast growth."
key_points:
  - "The average crude oil price rose from $2.70 a barrel in September 1973 to $13.00 in January 1974, almost five times as much, and was $10.50 in December 1975, long after the embargo ended."
  - "Between January 1973 and December 1974 the S&P 500 lost 43% in dollars of the day and 53% after inflation. In real terms it was not back at its level of January 1973 until August 1987."
  - "Growth per head slowed in all seven of the largest economies, in Japan from 8.2% a year to 2.9%, but inflation and share prices had turned months before the embargo, so the oil price was not the only cause."
cover:
  image: /assets/images/articles/oil-crisis-1973/cover.jpg
  alt: "A black-and-white photo of a group of young people having a picnic on the lanes of an empty Dutch motorway, with one car passing in the distance."
  credit: "Picnic on a motorway on the first car-free Sunday in the Netherlands, 4 November 1973, Rob Mieremet / Anefo, Nationaal Archief, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Picknicken_op_een_autosnelweg,_Bestanddeelnr_926-8033.jpg"
  position: "50% 55%"
  creator: "Rob Mieremet / Anefo"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In September 1973 a barrel of crude oil cost $2.70 on average. In January 1974 it cost $13.00, almost five times as much. In January 1970 it had been $1.20.

What did a fivefold oil price do to the economies that bought the oil? Inflation passed 10% in six of the seven largest of them in 1974, the S&P 500 lost 53% of its real value, and growth per head ran at roughly half its earlier pace over the twelve years that followed. The embargo that set it off lasted five months, but the price stayed, and so an importer had to pay for it out of income for years instead of sitting it out. I follow the shock from 1965 to 1987 with the World Bank's monthly commodity prices, the consumer prices, output and current accounts of the Global Macro Database, Robert Shiller's monthly data on the US stock market and the OECD's unemployment rates.

## The Oil Price Rose Almost Fivefold in Four Months

On 6 October 1973 Egypt and Syria attacked Israel. On 17 October the Arab oil producers agreed to cut their output, and from 19 October, after President Nixon asked Congress for military aid to Israel, they [stopped their deliveries to the United States](https://www.federalreservehistory.org/essays/oil-shock-of-1973-74){:target="_blank"}. The embargo was [extended to the Netherlands, Portugal and South Africa](https://history.state.gov/milestones/1969-1976/oil-embargo){:target="_blank"}. In the same weeks the producers around the Persian Gulf raised the price they posted for their oil, twice. The World Bank's average price of the main crude oils, in US dollars per barrel:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2023-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")
oil.index = oil.index.astype(str)
oil = oil.loc["1970-01":"1975-12"]

# how many times the price rose between September 1973 and January 1974
times = oil.loc["1974-01"] / oil.loc["1973-09"]

# who received the money: the current account as a share of GDP
account = economics.get_current_account_balance_to_gdp_ratio(
    countries=["Saudi Arabia", "United Kingdom", "Italy", "Japan"]
)
account.index = account.index.astype(str)
account = account.loc["1973":"1975"]
```
{% endcapture %}
{% include ft-chart.html id="o73-price" src="/assets/data/article-charts.json" label="Crude oil price, 1970 to 1975" code=code_price mcp="What was the monthly average crude oil price in the World Bank commodity price data from January 1970 to December 1975, and how many times did it rise between September 1973 and January 1974?" %}

**The price went from $2.70 a barrel in September 1973 to $13.00 in January 1974, almost five times as much.** It was $4.10 in the last three months of 1973, after the first increase, and the second one took effect on 1 January.

The embargo was lifted in March 1974. The price barely noticed: it was $10.60 in April 1974 and $10.50 in December 1975. That is the part of the episode that matters most for what follows. The missing barrels came back within half a year, and the new price turned out to be permanent. The producers had found out that they could set it, and the Federal Reserve's history adds a motive that had little to do with the war: oil was priced in dollars, and the dollar had lost value since its link to gold was cut in August 1971.

A higher price for the same oil is a transfer of income from the buyers to the sellers, and the current account, a country's balance of trade plus its net income from abroad, shows who paid. Saudi Arabia's surplus went to 50.7% of GDP in 1974 from 15.3% in 1973. In the same year the United Kingdom ran a deficit of 3.6% of GDP and Italy one of 4.2%.

## Inflation Passed 10% in Six of the Seven Largest Economies

Oil goes into nearly everything that is made or moved, so a price that rises fivefold shows up in consumer prices within months. Inflation in the seven largest market economies, in two tabs:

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

**In 1974 inflation was 11.0% in the United States, 23.2% in Japan and 16.0% in the United Kingdom, and only Germany, at 7.0%, stayed below 10%.**

France had 13.7%, Italy 19.2% and Canada 11.0%. In the United Kingdom the worst came a year later, with 24.2% in 1975.

The chart also shows that the oil price landed on inflation that was already rising. The new price applied to less than three months of 1973, and that year's inflation was 6.3% in the United States, against 3.3% in 1972, and 11.6% in Japan, against 4.9%. Food and other commodities had become dearer before oil did, and money had been easy in most of these countries after the fixed exchange rates of Bretton Woods broke down. Robert Barsky and Lutz Kilian go furthest with that argument: in their reading the inflation of the 1970s can be explained by monetary policy, with the oil price as much a result as a cause. I can't settle that with a chart. What the data does show is the order of events, and inflation moved first.

Germany and Japan are the two to compare. Japan imported nearly all of its oil and had the highest inflation of the seven in 1974, yet it was back at 4.2% in 1978. Germany never passed 7.0%. The United Kingdom and Italy were at 8.3% and 12.1% in 1978, five years after the shock. The same oil price left very different inflation behind, which says that the response of wages and central banks counted for at least as much as the price of a barrel.

## The S&P 500 Lost 53% in Real Terms

Share prices more than halved once inflation is counted, and the index in dollars hid part of that. The real index is the S&P 500 divided by US consumer prices, so it shows what the shares would buy. Both versions with January 1973 at 100, and the real one over a longer period in the second tab:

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

**Between January 1973 and December 1974 the S&P 500 fell 43.4% in dollars of the day and 53.5% in real terms.** The difference is inflation: consumer prices rose 21.8% over those 23 months, so every dollar left in the index bought less as well.

The fall was not a fall in profits. Earnings per share were 35.8% higher in December 1974 than in January 1973. What collapsed was the price investors paid for them, from 18.1 times earnings to 7.5 times. With inflation above 10% and bond yields rising, a dollar of future profit was worth much less, and that revaluation did all of the damage.

As with inflation, the timing does not point at the embargo alone. By September 1973, the month before it, the real index had already lost 15.9%. And the recovery took far longer than the chart of 1972 to 1975 suggests. In dollars of the day the index passed its level of January 1973 in July 1980. In real terms it reached a lower low in July 1982, at 40.4, and it was back above 100 in August 1987. An investor who looked only at the index in dollars saw a loss made good in seven and a half years. Measured in what the money would buy, it took fourteen and a half.

## Growth per Head Slowed in All Seven Economies

The years from 1950 to 1973 were the fastest period of growth these economies had known, and 1973 was its last year. Real GDP per head, with 1973 at 100, so that the slope before and after that year can be compared:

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

**Growth per head in Japan averaged 8.2% a year from 1961 to 1973 and 2.9% from 1974 to 1985, and every one of the other six slowed as well.** In the United States it went to 1.9% from 3.1%, in Germany to 2.1% from 3.7% and in France to 1.9% from 4.6%. The United Kingdom, Italy and Canada lost between 1.4 and 2.1 percentage points a year.

The first two years were a recession. Output per head fell 1.5% in the United States in 1974 and 1.2% in 1975, and unemployment there rose to 8.5% in 1975 from 4.9% in 1973. In Germany it went to 4.0% from 1.0%. Prices and unemployment were rising together, which the economics of the 1960s had treated as a trade-off, and the word stagflation came into common use for it.

The recession ended in 1975, but the lines never returned to their old slope, and a fivefold oil price can't explain twelve years of slower growth on its own. Japan, Germany, France and Italy had spent the 1950s and 1960s catching up with American technology, and that source of growth was running out anyway. The United States slowed too, though, and nobody was ahead of it to catch up with. My reading is that the oil price set the date of the break and decided how deep the first two years were, while the slower trend had more causes than one. The data shows the timing, not the cause.

## Then and Now: Europe's Gas Price Rose Eightfold and Came Back

Europe went through an energy shock of the same kind half a century later. Russian pipeline deliveries of natural gas started to fall [in the summer of 2021](https://www.bruegel.org/dataset/european-natural-gas-imports){:target="_blank"}, and after the invasion of Ukraine in February 2022 Russia [steeply curtailed](https://www.iea.org/reports/gas-market-report-q4-2022){:target="_blank"} what was left. The European gas price from 2019 to 2023 and, in the second tab, set against the oil price after September 1973, with the month before each shock at 100:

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

Gas cost $8.91 per million British thermal units in May 2021 and $70.04 in August 2022, almost eight times as much. That is a larger rise than oil's in 1973. Inflation followed here as well, to 8.7% in Germany and 11.6% in the Netherlands in 2022.

**In December 2023, 31 months after the starting month, gas was 29% above where it began, and 31 months after September 1973 oil was at more than four times its starting price.** The gas price fell 84% from its peak in sixteen months. Europe bought liquefied gas from other suppliers by ship and used less, so the lost Russian gas was replaced. In 1973 nobody could replace the producers of the Gulf, and they did not want the old price back. Inflation in Germany and the Netherlands was down to 6.0% and 4.1% in 2023, where the United Kingdom and Italy of the 1970s had double digits for years.

The importers had also prepared for it. In November 1974 they [founded the International Energy Agency](https://www.iea.org/about/history){:target="_blank"} to secure their oil supplies together in an emergency. What happens to the price when the producers stop holding supply back I described in [the 2014 oil price crash](/articles/oil-price-crash-2014). So the first thing I would want to know about an energy shock is whether the price can come back, which depends on who else can supply. The size of the first jump says little about that. After it I would watch the series used here: inflation in the year before the shock, share prices after inflation instead of in money of the day, and output per head against its earlier trend.


### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1970 to 2023; consumer prices, real GDP per capita and current accounts from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1960 to 2023; Robert Shiller's monthly [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, 1965 to 1987; and the OECD's yearly unemployment rates, 1973 to 1976.

**How the series is built:** the oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude, a monthly average in US dollars per barrel. In the 1970s it follows the prices the producers posted. The gas price is the World Bank's European series in US dollars per million British thermal units. Inflation is the change in the yearly average of consumer prices. Shiller's S&P 500 is the monthly average of daily closes, without dividends, next to the US consumer price index and earnings per share of the same month.

**What I did to it:** I divided the S&P 500 by the consumer price index of the same month and set both versions to 100 in January 1973. Real GDP per head is set to 100 in 1973, and the growth figures are plain averages of the yearly changes from 1961 to 1973 and from 1974 to 1985. For the comparison of 1973 and 2021, each line is the monthly price divided by the price of the month before the shock.

**Limits:** posted prices changed a few times a year, and the average of three crudes differs somewhat from the price of Arabian Light that the histories of the embargo quote. Monthly averages of the S&P 500 understate the fall between the highest and the lowest daily close, and the index leaves out dividends. May 2021 as the start of the gas shock is my choice. With a later starting month the rise is smaller and the price ends below where it began. The data shows the timing and the size of the moves. What caused the inflation and the slower growth is debated, and the series can't decide it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all four datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James D. Hamilton, "[Historical Oil Shocks](https://econpapers.repec.org/paper/nbrnberwo/16790.htm){:target="_blank"}" (NBER Working Paper 16790, 2011), which sets the embargo next to the other supply disruptions since 1859. Robert B. Barsky and Lutz Kilian, "[Oil and the Macroeconomy Since the 1970s](https://www.aeaweb.org/articles?id=10.1257/0895330042632708){:target="_blank"}" (Journal of Economic Perspectives, 2004), the case that the stagflation of the 1970s was not mainly the work of oil. Olivier Blanchard and Jordi Galí, "[The Macroeconomic Effects of Oil Shocks: Why are the 2000s So Different from the 1970s?](https://econpapers.repec.org/paper/nbrnberwo/13368.htm){:target="_blank"}" (NBER Working Paper 13368, 2007), on why later oil price rises did less harm.

{% include ft-charts-script.html %}

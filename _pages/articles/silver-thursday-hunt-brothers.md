---
title: "Silver Thursday: The Hunt Brothers and Silver's 67% Fall"
seo_title: "Silver Thursday 1980: The Hunt Brothers and the Silver Market"
date: 2028-03-21 15:00:00 +0100
last_modified_at: 2028-03-21
permalink: /articles/silver-thursday-hunt-brothers
excerpt: "Silver averaged $38.90 an ounce in January 1980, more than six times the $6.20 of a year earlier, and $12.70 in May. On 27 March 1980 the Hunt brothers could not pay their margin call."
description: "Silver Thursday and the Hunt brothers: silver rose sixfold to $38.90 in a year, fell 67% in four months of 1980 and lost 95% in real terms by November 2001."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Two brothers from Texas bought silver with borrowed money until the exchanges stopped new buying. When the price fell they could not pay their broker, and for a day their debts were Wall Street's problem."
key_points:
  - "The monthly average silver price rose from $6.20 an ounce in January 1979 to $38.90 in January 1980, more than six times as much, and was $12.70 in May 1980, a fall of 67% in four months."
  - "One ounce of gold bought 17 ounces of silver in January 1980, against 37 a year earlier and an average of 32 from 1970 to 1978."
  - "The price did not come back: in dollars of December 2015 silver went from $118 in January 1980 to $5.47 in November 2001, a loss of 95%."
cover:
  image: /assets/images/articles/silver-thursday-hunt-brothers/cover.jpg
  alt: "A black-and-white photo of traders in jackets and ties standing on the steps of a trading pit at the Chicago Board of Trade in 1949, two with a raised arm and one with his hand over his mouth."
  credit: "Traders on the floor of the Chicago Board of Trade, 1949, Stanley Kubrick for Look magazine, Library of Congress, public domain"
  link: "https://commons.wikimedia.org/wiki/File:Chicago_Board_of_Trade_traders_cph.3d02368.jpg"
  position: "50% 35%"
  creator: "Stanley Kubrick"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 1980 an ounce of silver cost $38.90 on average, more than six times the $6.20 of January 1979. In May 1980 it cost $12.70.

How did two brothers corner the silver market and lose it? Nelson Bunker Hunt and William Herbert Hunt, sons of the Texas oil man H.L. Hunt, bought silver through 1979 with borrowed money, as bullion and as futures contracts on which they took delivery. In January 1980 the exchanges restricted new buying and the price turned. On Thursday 27 March 1980 the brothers could not pay their broker's margin call, and that day became known as Silver Thursday. A position that is bought with credit and held on margin lasts only while the price stays up, and the exchange sets the rules for margin. I follow the price from 1970 to 2015 with the World Bank's monthly commodity prices, and the weeks around Silver Thursday with the daily closes of the S&P 500 and the federal funds rate as the Bank for International Settlements records it.

## Silver Rose Sixfold in Twelve Months

From 1975 to 1978 silver traded between $4 and $6 an ounce. In 1979 the Hunts and their company International Metals Investment Company bought far more than the market was used to. The monthly average price in US dollars per troy ounce:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

silver = economics.get_commodity_prices(commodity="Silver", rounding=2)["Silver"]
silver.index = silver.index.astype(str)
silver = silver.loc["1978-01":"1982-12"]

# how many times the price rose in twelve months and in the last five
twelve_months = silver.loc["1980-01"] / silver.loc["1979-01"]
five_months = silver.loc["1980-01"] / silver.loc["1979-08"]

# the fall from January to May 1980
fall = silver.loc["1980-05"] / silver.loc["1980-01"] - 1
```
{% endcapture %}
{% include ft-chart.html id="sth-price" src="/assets/data/article-charts.json" label="Silver price, 1978 to 1982" code=code_price mcp="What was the monthly average silver price in the World Bank commodity price data from January 1978 to December 1982, how many times did it rise between January 1979 and January 1980, and how far did it fall between January 1980 and May 1980?" %}

**Silver averaged $6.20 an ounce in January 1979 and $38.90 in January 1980, more than six times as much.** Most of the rise came late. In August 1979 the price was $9.30, so it rose more than four times in the last five months. Daily prices went higher than the monthly average: according to a [staff report of the Securities and Exchange Commission](https://web.archive.org/web/20260310013934/https://www.sechistorical.org/collection/papers/1980/1982_1001_SECSilverCrisis_01.pdf){:target="_blank"}, silver traded above $50 an ounce in mid-January 1980.

The same report counts what the brothers held. At the end of July 1979 they and their company owned or controlled about 123 million ounces, as bullion and as futures contracts, and on 31 December 1979 about 195 million. Most traders sell a futures contract before it expires. The Hunts took delivery of the metal, which took silver out of the exchange warehouses and left the sellers of the remaining contracts with less to deliver.

The brothers said they bought silver as protection against inflation and denied that they had tried to corner the market. A civil jury in New York decided otherwise. On 20 August 1988 it [found them liable](https://www.upi.com/Archives/1988/08/20/Hunts-guilty-in-silver-hoarding-case/2155588052800/){:target="_blank"} for manipulating the silver market and ordered them to pay more than $130 million to Minpeco, a Peruvian minerals company that had lost money on the other side. A month later both brothers filed for bankruptcy.

## One Ounce of Gold Bought 17 Ounces of Silver

Gold rose in the same months, so a part of silver's rise had nothing to do with the Hunts. The gold-silver ratio separates the two. It is the gold price divided by the silver price, or the number of ounces of silver that one ounce of gold buys. The ratio by month:

{% capture code_ratio %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

metals = economics.get_commodity_prices(commodity=["Silver", "Gold"], rounding=2)
metals.index = metals.index.astype(str)

# ounces of silver for one ounce of gold
ratio = (metals["Gold"] / metals["Silver"]).loc["1970-01":"1985-12"]

# the average before the run-up and the lowest month
average_before = ratio.loc["1970-01":"1978-12"].mean()
lowest = ratio.idxmin(), ratio.min()

# how many times gold and silver rose between January 1979 and January 1980
rise = metals.loc["1980-01"] / metals.loc["1979-01"]
```
{% endcapture %}
{% include ft-chart.html id="sth-ratio" src="/assets/data/article-charts.json" label="Gold-silver ratio, 1970 to 1985" code=code_ratio mcp="Using the monthly gold and silver prices in the World Bank commodity price data, what was the gold price divided by the silver price in each month from January 1970 to December 1985, what did it average from 1970 to 1978, and in which month was it lowest?" %}

From 1970 to 1978 the ratio averaged 32. Between January 1979 and January 1980 gold went from $227 to $675 an ounce, close to three times as much, while silver rose more than six times.

**The ratio fell from 37 in January 1979 to 17 in January 1980, the lowest of the 16 years in the chart.** Against gold, silver had become almost twice as expensive as it had been on average in the nine years before. That gap is the part of the rise that a general flight into precious metals does not explain. That it measures the Hunts' buying is my reading: the ratio shows that silver outran gold, and the cause comes from the reports cited here.

The exchanges made the turn. On 7 January 1980 Comex in New York limited the number of contracts a speculator could hold, and on 21 January it allowed only trades that closed an existing position. The Chicago Board of Trade followed a day later. Nobody could open a new position to buy, so the buyers that a rising price needs were gone. By May 1980 the ratio was back above 40.

## On Silver Thursday the S&P 500 Closed 17% Below Its High

The Hunts had borrowed against their silver, so a falling price hit them twice. The collateral for their loans was worth less, and their futures needed more margin, the cash that the holder of a futures contract has to add when the price moves against him. Borrowing had become expensive as well. The S&P 500 and the federal funds rate, the rate at which US banks lend to each other overnight, in the first half of 1980:

{% capture code_stocks %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1979-12-31", end_date="1980-07-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"]
sp500.index = sp500.index.astype(str)
sp500 = sp500.sort_index().loc["1980-01-02":"1980-06-30"]

# the close of 27 March 1980 against the high of 13 February and against the day before
below_high = sp500.loc["1980-03-27"] / sp500.loc[:"1980-03-27"].max() - 1
on_the_day = sp500.loc["1980-03-27"] / sp500.loc["1980-03-26"] - 1

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

policy = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
policy.index = policy.index.astype(str)
policy = policy.loc["1980-01-02":"1980-06-30"]

# the average federal funds rate per month
monthly = policy.groupby(policy.index.str[:7]).mean()

# US consumer price inflation over 12 months
inflation = economics.get_inflation_rate(countries="United States", period="monthly")["United States"]
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1980-01":"1980-06"]
```
{% endcapture %}
{% include ft-chart.html id="sth-stocks" src="/assets/data/article-charts.json" label="S&P 500 and the federal funds rate, January to June 1980" code=code_stocks mcp="What were the daily closes of the S&P 500 from 2 January to 30 June 1980, on which day was the lowest close and how far was it below the close of 13 February 1980, and what was the daily federal funds rate in the BIS central bank policy rates over the same months?" %}

The monthly average silver price fell from $38.90 in January to $24.70 in March and $12.70 in May, which is 67% in four months.

On 25 March the Hunts told their broker Bache Halsey Stuart Shields that they could not pay, and a day later Bache asked for $135 million at once. On Thursday 27 March the spot price on Comex closed at $10.80, after $15.80 the day before. A broker that is not paid has to sell what the customer holds, and the brokers held silver and shares of the Hunts as collateral.

**The S&P 500 closed at 98.22 on 27 March 1980, 17.1% below its high of 118.44 on 13 February and its lowest close of the first half of 1980.** On the day itself the index closed 0.5% lower, and it rose 2.5% the day after.

Most of the fall since February came before Silver Thursday and had another cause. The federal funds rate went from 13.7% on average in January to 19.04% on 27 March, with inflation at 14.8%. The Federal Reserve had also asked banks, in October 1979, not to lend for speculation in commodities.

The damage stayed limited because the debts were refinanced. A group of 13 banks lent $1.1 billion to Placid Oil, a company of the Hunt family, with its oil and gas properties as security. The chairman of the Federal Reserve, Paul Volcker, [told the Senate on 1 May 1980](https://fraser.stlouisfed.org/files/docs/historical/volcker/Volcker_19800501.pdf){:target="_blank"} that the Fed would not object, provided the loan did not pay for new speculation.

By 30 June the S&P 500 was back at 114.24, and the federal funds rate, which had peaked at 19.96% on 3 April, averaged 9.4% in June.

## In Real Terms Silver Lost 95% by November 2001

The price did not come back. To compare prices over decades I restate them in the dollars of one fixed month, December 2015, with US consumer prices. The drawdown is how far a price is below its earlier peak. The price in dollars of the day and of December 2015, with the drawdown of both in the second tab:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

nominal = economics.get_commodity_prices(commodity="Silver", rounding=2)["Silver"]

# in dollars of December 2015, the last month of the period
real = economics.get_commodity_prices(commodity="Silver", deflate_with="United States", rounding=2)["Silver"]

prices = pd.DataFrame({"In dollars of December 2015": real, "In dollars of the day": nominal})
prices.index = prices.index.astype(str)
prices = prices.loc["1970-01":"2015-12"]

# how far each month is below the highest price up to that month
below_peak = prices / prices.cummax() - 1

# the lowest point of each series and its month
largest_fall = below_peak.min()
month_of_low = below_peak.idxmin()

# the first month in which the price of the day was back at its January 1980 level
later = prices.loc["1980-02":, "In dollars of the day"]
back = later[later >= prices.loc["1980-01", "In dollars of the day"]].index[0]
```
{% endcapture %}
{% include ft-chart.html id="sth-real" src="/assets/data/article-charts.json" label="Silver price in dollars of the day and in dollars of December 2015, 1970 to 2015, and its distance below the earlier peak" code=code_real mcp="Using the World Bank commodity price data with an end date of 31 December 2015, what was the silver price deflated with United States consumer prices in January 1980, what was its largest drawdown between 1970 and 2015 with the month of the low, and when did the price in dollars of the day first return to its January 1980 level?" %}

In dollars of the day the lowest monthly average after 1980 was $3.60, in March 1993, which is 91% below January 1980. The monthly average did not reach $38.90 again until April 2011, 31 years later.

**In dollars of December 2015 silver went from $118 in January 1980 to $5.47 in November 2001, a loss of 95%.** Before the run-up, in January 1979, the price in the same dollars was $21. Whoever bought then, before the Hunts' largest purchases, had lost three quarters of the money, after inflation, by the low of 2001.

So the fall went much further than undoing the corner. The corner explains the height of the peak. The two decades after it had their own causes, among them the high interest rates of the early 1980s, and a price series can't separate those.

## Then and Now: The 2011 Peak Stayed 62% Below 1980

Silver had a second run of this kind. In April 2011 it averaged $42.70 an ounce, 2.4 times the price of twelve months earlier and the first monthly average above that of January 1980. The real price around both peaks, with the peak month at 100:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

real = economics.get_commodity_prices(commodity="Silver", deflate_with="United States", rounding=2)["Silver"]
real.index = real.index.astype(str)


def path(peak, before=120, after=56):
    position = list(real.index).index(peak)
    window = real.iloc[position - before : position + after + 1]
    return pd.Series((window / real.loc[peak] * 100).values, index=range(-before, after + 1))


# the real price from ten years before each peak to 56 months after it, with the peak month at 100
paths = pd.DataFrame({"Around January 1980": path("1980-01"), "Around April 2011": path("2011-04")})

# the peak of 2011 against that of 1980, in dollars of December 2015
gap = real.loc["2011-04"] / real.loc["1980-01"] - 1
```
{% endcapture %}
{% include ft-chart.html id="sth-then-now" src="/assets/data/article-charts.json" label="Real silver price around the peaks of January 1980 and April 2011, peak month at 100" code=code_then_now mcp="Using the World Bank commodity price data with an end date of 31 December 2015 and the silver price deflated with United States consumer prices, how did the real silver price of April 2011 compare with that of January 1980, and how far had the real price fallen 56 months after each of those two months?" %}

**In dollars of December 2015 the April 2011 price was $44.91, which is 62% below the $118.26 of January 1980.** It was the highest monthly average in dollars of the day, and less than half the 1980 price in what those dollars bought.

The run-up had been slower too. In the twelve months before the peak the real price rose 2.3 times in 2011 and 5.5 times in 1980.

The end had one thing in common with 1980. The exchange made it more expensive to hold futures: it [raised the margin on silver contracts](https://www.investmentnews.com/industry-news/silver-investors-holding-a-falling-knife/36090){:target="_blank"} by 84% in less than two weeks from 25 April 2011. In the week to 6 May the futures price fell 27.4%, and the monthly average went from $42.70 in April to $37.30 in May.

What came after was milder than in 1980 and went the same way. By December 2015, 56 months after the peak, silver was $14.10 and had lost 69% in real terms. The same number of months after January 1980 the loss was 86%. Silver was not the only commodity that fell in those years, as [the oil price crash of 2014](/articles/oil-price-crash-2014) shows.

For a market like this I would watch four things: who holds the open futures contracts and the stocks in the exchange warehouses, what margin the exchange asks, what it costs to borrow, and where the gold-silver ratio stands against its own history. A price that rests on one buyer with borrowed money can be ended by the exchange with a change of rules, and in January 1980 that took two weeks.


### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), silver and gold, 1970 to 2015; US consumer prices and inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1970 to 2015; the daily closes of the S&P 500 via FinancialModelingPrep and the daily central bank policy rates of the Bank for International Settlements, both from 2 January to 30 June 1980.

**How the series is built:** the silver price is a monthly average in US dollars per troy ounce, which the source rounds to ten cents, and gold to whole dollars. The federal funds rate is the daily effective rate as the BIS records it. Inflation is the change in US consumer prices on the same month a year earlier.

**What I did to it:** I divided the gold price by the silver price for the ratio and restated the silver price in dollars of December 2015 with the US consumer price index. The drawdown is each month's price divided by the highest price up to that month, minus one. For the two peaks, each line is the real price divided by the real price of the peak month.

**Limits:** monthly averages hide the daily extremes, so the $38.90 of January 1980 sits well below the daily high of that month, and the fall of 27 March can't be seen in them at all. The prices of single days, the size of the Hunts' position, the exchange rules and the bank loan come from the reports and news articles cited in the text and under Further reading. The data shows when silver rose and fell and how far it outran gold. It can't show who caused it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jeffrey Williams, "[Manipulation on Trial: Economic Analysis and the Hunt Silver Case](https://www.cambridge.org/core/books/manipulation-on-trial/32ECCE3040D0B1F935130C80883D6684){:target="_blank"}" (Cambridge University Press, 1995), an economist's account of the trial and of what the price data can and can't prove about a corner. The staff of the Securities and Exchange Commission, "[The Silver Crisis of 1980](https://web.archive.org/web/20260310013934/https://www.sechistorical.org/collection/papers/1980/1982_1001_SECSilverCrisis_01.pdf){:target="_blank"}" (October 1982), with the positions, the margin calls and the brokers day by day. Paul Volcker, [statement on the silver market before a Senate subcommittee](https://fraser.stlouisfed.org/files/docs/historical/volcker/Volcker_19800501.pdf){:target="_blank"} (1 May 1980), on the bank loans behind the silver and the Federal Reserve's part in the refinancing.

{% include ft-charts-script.html %}

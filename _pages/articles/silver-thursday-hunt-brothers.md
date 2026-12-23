---
title: "Silver Thursday: The Hunt Brothers and Silver's 67% Fall"
seo_title: "Silver Thursday 1980: The Hunt Brothers and the Silver Market"
date: 2031-02-11 15:00:00 +0100
last_modified_at: 2029-06-19
permalink: /articles/silver-thursday-hunt-brothers
excerpt: "Two brothers from Texas bought so much silver with borrowed money that the exchanges changed their rules. When the price turned, their debts became Wall Street's problem for a few days."
description: "Silver Thursday and the Hunt brothers: silver rose sixfold to $38.90 in a year, fell 67% in four months of 1980 and lost 95% in real terms by November 2001."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Two brothers from Texas spent a year buying silver with borrowed money. Then the exchanges changed the rules."
cover:
  image: /assets/images/articles/silver-thursday-hunt-brothers/cover.jpg
  alt: "A black-and-white photo of traders in jackets and ties standing on the steps of a trading pit at the Chicago Board of Trade in 1949, two with a raised arm and one with his hand over his mouth."
  credit: "Traders on the floor of the Chicago Board of Trade, 1949, Stanley Kubrick for Look magazine, Library of Congress, public domain"
  link: "https://commons.wikimedia.org/wiki/File:Chicago_Board_of_Trade_traders_cph.3d02368.jpg"
  position: "50% 35%"
  creator: "Stanley Kubrick"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1979 prices in America rose faster than most people could remember, and every month a dollar bought a little less. Early that year a revolution in Iran had sent the price of oil up again, and savers looked for something that would keep its value. Many turned to gold and silver. Two brothers from Texas turned to silver on a scale the market had never seen, and they paid for much of it with borrowed money.

This is the story of how Nelson Bunker Hunt and William Herbert Hunt came to hold a large part of the world's silver, how the exchanges took the market out of their hands, and why for a few days in March 1980 their debts worried Wall Street and the Federal Reserve.

## Two Brothers Took Delivery

The Hunts were sons of the Texas oil man H.L. Hunt. Through 1979 they and their company, International Metals Investment Company, bought silver as bars and as futures contracts. A futures contract is a promise to buy or sell at a set price on a set date, and most traders sell theirs before it expires. The Hunts did not. They took delivery of the metal, which took silver out of the exchange warehouses and left the sellers of the remaining contracts with less to deliver. By the end of the year the brothers owned or controlled close to 200 million ounces.[^sec] The monthly average price in US dollars per troy ounce:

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

**In twelve months the price rose more than six times, and most of that came in the last five.**

The monthly average hides how wild the top was. In the middle of January 1980 silver traded above $50 an ounce on some days. Anyone who had sold silver for later delivery without owning it yet now had to find metal in a market where one very large buyer was taking it off the shelves.

## Gold Rose Too, but Silver Ran Much Further

Part of the rise had nothing to do with the Hunts. Gold climbed fast in the same months, and the Soviet invasion of Afghanistan at the end of 1979 only added to the worries. One way to separate that part from the rest is the gold-silver ratio, the number of ounces of silver that one ounce of gold buys. A low ratio means silver is expensive compared with gold. The ratio by month:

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

**Against gold, silver became about twice as expensive as it had been through the 1970s.**

Gold itself roughly tripled in the year to January 1980, which was already a lot. The gap between the two metals is the part of silver's rise that a general flight into precious metals does not explain. That the gap reflects the Hunts' buying is my reading. The ratio shows that silver outran gold, while the cause comes from the reports of the time.

## The Exchanges Changed the Rules

The people who run an exchange can change its rules, and in January 1980 they did. Comex in New York first limited how many contracts a speculator could hold, and two weeks later it allowed only trades that closed an existing position. The Chicago Board of Trade followed a day later.[^sec] Nobody could open a new position to buy, so the buyers that a rising price needs were gone.

Borrowing had become expensive at the same time. Paul Volcker had taken over the Federal Reserve in the summer of 1979, and from October it fought inflation with interest rates higher than the country had ever seen. It also asked banks not to lend for speculation in commodities.

The Hunts had borrowed against their silver, so a falling price hit them twice: the collateral for their loans was worth less, and their futures needed more margin, the cash that the holder of a contract has to add when the price moves against them. The S&P 500, the index of large American companies, and the federal funds rate, at which US banks lend to each other overnight, in the first half of 1980:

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

**By the spring silver had lost two thirds of its price, and in late March 1980 the brothers could no longer pay.**

Things came to a head on Thursday 27 March. Two days earlier the Hunts had told their broker, Bache Halsey Stuart Shields, that they could not meet its call for more margin. A broker that isn't paid has to sell what the customer holds, and Bache held silver and shares of the Hunts as collateral. That Thursday the price of silver fell by about a third in a single day, and the day became known as Silver Thursday. The worry on Wall Street was that a broker could go down with the brothers, and that forced sales would drag other markets with it.

The stock market itself took it rather calmly. The index was already well below its high of February, mostly because of the interest rates, and it hardly moved on the Thursday and rose the day after. The damage stayed limited because the debts were refinanced. A group of banks lent more than a billion dollars to Placid Oil, a company of the Hunt family, against its oil and gas fields, and Volcker told the Senate in May that the Federal Reserve would not object, provided the money did not pay for new speculation.[^volcker]

The lawsuits took far longer. The brothers said they had bought silver to protect themselves against inflation, and they denied that they had tried to corner the market, which means buying up so much of it that sellers have to come to you at your price. A jury in New York saw it differently. In 1988 it found them liable for manipulating the silver market and ordered them to pay Minpeco, a Peruvian minerals company that had lost money on the other side. A month later both brothers filed for bankruptcy.[^jury]

## Silver Did Not Come Back

To compare prices over four decades I restate them in the dollars of one fixed month, December 2015, using US consumer prices, which takes out the effect of inflation. Next to the price, I look at the drawdown: how far the price is below its highest earlier level. Silver in dollars of the day and of December 2015:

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

# both prices up to December 2025, the real one in dollars of December 2025
economics_2025 = Economics(start_date="1960-01-01", end_date="2025-12-31")
since_1970 = pd.DataFrame({
    "In dollars of December 2025": economics_2025.get_commodity_prices(commodity="Silver", deflate_with="United States", rounding=2)["Silver"],
    "In dollars of the day": economics_2025.get_commodity_prices(commodity="Silver", rounding=2)["Silver"],
})
since_1970.index = since_1970.index.astype(str)
since_1970 = since_1970.loc["1970-01":"2025-12"]

# December 2025 against January 1980, after inflation
december_2025 = since_1970.loc["2025-12"] / since_1970.loc["1980-01"] - 1
```
{% endcapture %}
{% include ft-chart.html id="sth-real" src="/assets/data/article-charts.json" label="Silver price in dollars of the day and in dollars of December 2015, 1970 to 2015, its distance below the earlier peak, and the price from 1970 to 2025" code=code_real mcp="Using the World Bank commodity price data with an end date of 31 December 2015, what was the silver price deflated with United States consumer prices in January 1980, what was its largest drawdown between 1970 and 2015 with the month of the low, and when did the price in dollars of the day first return to its January 1980 level? With an end date of 31 December 2025, what were the silver price and the deflated price in January 1980 and December 2025?" %}

**By the end of 2001, after inflation, silver had lost 95% of its value at the peak.**

Even someone who bought in January 1979, before the Hunts' largest purchases, had lost about three quarters of the money by then.

So the price fell much further than the end of the corner alone would explain. The corner explains the height of the peak. The two decades after it had their own causes, among them the high interest rates of the early 1980s, and prices alone can't separate them.

## Then and Now: In 2011 the Exchange Ended the Run Again

Silver had a second run of this kind three decades later. In the years after the financial crisis of 2008 interest rates were close to zero, and in April 2011 the price, after more than doubling in a year, finally averaged more than in January 1980. The real price around both peaks, with the peak month at 100:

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

**After inflation the peak of 2011 was well under half that of 1980.**

The run-up had been slower as well. The end, however, had one thing in common with 1980: the exchange made it more expensive to hold futures. It raised the margin on silver contracts several times in two weeks from late April, and in the first week of May the futures price fell by more than a quarter.[^margin] The fall that followed went the same way, though it was milder than in 1980. Silver was not the only commodity that fell in those years, as [the oil price crash of 2014](/articles/oil-price-crash-2014) shows.

In 2025 silver more than doubled, and in December it averaged $62.30 an ounce, the highest monthly average in the data. After inflation it was about 62% below January 1980, roughly level with the peak of 2011.

For a market like this I would watch who holds the open futures contracts and the stocks in the exchange warehouses, what margin the exchange asks, what it costs to borrow and where the gold-silver ratio stands against its own history. A price that depends on one buyer with borrowed money can be brought down by an exchange that changes its rules.


[^sec]: [Securities and Exchange Commission staff, The Silver Crisis of 1980, October 1982](https://web.archive.org/web/20260310013934/https://www.sechistorical.org/collection/papers/1980/1982_1001_SECSilverCrisis_01.pdf){:target="_blank"}
[^volcker]: [Paul Volcker, statement on the silver market before a Senate subcommittee, 1 May 1980](https://fraser.stlouisfed.org/files/docs/historical/volcker/Volcker_19800501.pdf){:target="_blank"}
[^jury]: [UPI, Hunts guilty in silver hoarding case, 20 August 1988](https://www.upi.com/Archives/1988/08/20/Hunts-guilty-in-silver-hoarding-case/2155588052800/){:target="_blank"}
[^margin]: [InvestmentNews, Silver investors holding a falling knife, May 2011](https://www.investmentnews.com/industry-news/silver-investors-holding-a-falling-knife/36090){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), silver and gold, 1970 to 2015, and silver up to December 2025 for the third tab of the long-run chart; US consumer prices and inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1970 to 2025; the daily closes of the S&P 500 via FinancialModelingPrep and the daily central bank policy rates of the Bank for International Settlements, both from 2 January to 30 June 1980.

**How the series is built:** the silver price is a monthly average in US dollars per troy ounce, which the source rounds to ten cents, and gold to whole dollars. The federal funds rate is the daily effective rate as the BIS records it. Inflation is the change in US consumer prices on the same month a year earlier.

**What I did to it:** I divided the gold price by the silver price for the ratio and restated the silver price in dollars of December 2015 with the US consumer price index, and in dollars of December 2025 for the third tab. October 2025 has no US consumer price figure, so that month is missing from the real price. The drawdown is each month's price divided by the highest price up to that month, minus one. For the two peaks, each line is the real price divided by the real price of the peak month.

**Limits:** monthly averages hide the daily extremes, so the $38.90 of January 1980 sits well below the daily high of that month, and the fall of 27 March can't be seen in them at all. The prices of single days, the size of the Hunts' position, the exchange rules and the bank loan come from the reports and news articles in the notes and under Further reading. The data shows when silver rose and fell and how far it outran gold. It can't show who caused it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jeffrey Williams, "[Manipulation on Trial: Economic Analysis and the Hunt Silver Case](https://www.cambridge.org/core/books/manipulation-on-trial/32ECCE3040D0B1F935130C80883D6684){:target="_blank"}" (Cambridge University Press, 1995), an economist's account of the trial and of what the price data can and can't prove about a corner. The staff of the Securities and Exchange Commission, "[The Silver Crisis of 1980](https://web.archive.org/web/20260310013934/https://www.sechistorical.org/collection/papers/1980/1982_1001_SECSilverCrisis_01.pdf){:target="_blank"}" (October 1982), with the positions, the margin calls and the brokers day by day. Paul Volcker, [statement on the silver market before a Senate subcommittee](https://fraser.stlouisfed.org/files/docs/historical/volcker/Volcker_19800501.pdf){:target="_blank"} (1 May 1980), on the bank loans behind the silver and the Federal Reserve's part in the refinancing.

{% include ft-charts-script.html %}

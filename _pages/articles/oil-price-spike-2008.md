---
title: "Why Did Oil Prices Spike in 2008? $147, Then $34"
date: 2030-01-29 15:00:00 +0100
last_modified_at: 2030-01-29
permalink: /articles/oil-price-spike-2008
excerpt: "A barrel of WTI crude oil traded at $147.27 on 11 July 2008 and closed at $33.87 on 19 December, 76.7% below its highest close. The monthly average had gone from $11.30 to $133.90 in less than ten years."
description: "Why oil prices spiked in 2008: WTI rose from $11.30 in 1998 to $147.27 on 11 July 2008, then fell 76.7% in 118 trading days. What that did to inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "It took almost ten years to get the barrel from $11 to $147 and five months to get it back to $34. The price was already 30% down on the day Lehman Brothers failed."
key_points:
  - "The monthly average of WTI crude oil rose from $11.30 in December 1998 to $133.90 in June 2008, 11.8 times as much, and the nearest futures contract traded at $147.27 on 11 July 2008."
  - "From its highest close of $145.29 on 3 July 2008 the contract fell 76.7% in 118 trading days, to $33.87 on 19 December, and it was already 30.4% down when Lehman Brothers failed."
  - "US inflation went from 5.6% in July 2008 to -2.1% in July 2009, and the measure without food and energy stayed between 1.4% and 2.7%, so the oil price explains the swing and little else."
cover:
  image: /assets/images/articles/oil-price-spike-2008/cover.jpg
  alt: "A yellow and grey offshore oil production platform seen from the air, standing on four columns in a calm blue sea, with a flare boom, a crane and a helicopter on its deck."
  credit: "The Shenzi deepwater production platform in the Gulf of Mexico, 17 October 2008, Bureau of Safety and Environmental Enforcement, public domain (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:BHP-Shenzi_deepwater_offshore_production_platform_(51115227966).jpg"
  position: "55% 45%"
  creator: "Bureau of Safety and Environmental Enforcement"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 11 July 2008 a barrel of West Texas Intermediate (WTI) crude oil traded at $147.27 on the New York Mercantile Exchange, the highest price the contract had reached. On 19 December of the same year it closed at $33.87, which is 76.7% below its highest close of $145.29 on 3 July.

Why did oil prices spike in 2008, and why did they fall so fast afterwards? The rise was the last stretch of a climb that had lasted almost ten years, in which the world used more oil every year and production stopped keeping up. The fall started in July, ten weeks before the banking crisis reached its worst days, and the recession did the rest. It matters beyond the oil market because the barrel carried consumer price inflation up to 5.6% in the United States and then down to -2.1% within a year, and central banks had to decide which of the two to react to. I follow the episode with the World Bank's monthly oil prices from 1998 to 2009, the daily closes of the nearest WTI futures contract, the dollar's exchange rate against the euro and the consumer prices of the United States and the euro area.

## The Barrel Went From $11 to $134 in Under Ten Years

The price of 2008 was the end of a long rise, and most of the decade went by before anybody called it a spike. In December 1998, after the Asian financial crisis had cut demand, WTI averaged $11.30 a barrel. The monthly average from 1998 to 2009, on a scale where equal steps are equal percentage changes:

{% capture code_decade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1998-01-01", end_date="2009-12-31")

prices = economics.get_commodity_prices(commodity=["Crude oil WTI"], rounding=2)
prices.index = prices.index.astype(str)

wti = prices["Crude oil WTI"]

# the rise from December 1998 to June 2008, and over the last twelve months of it
rise = wti.loc["2008-06"] / wti.loc["1998-12"]
last_year = wti.loc["2008-06"] / wti.loc["2007-06"] - 1

# the fall to December 2008, and the average of each year
fall = wti.loc["2008-12"] / wti.loc["2008-06"] - 1
yearly = wti.groupby(wti.index.str[:4]).mean()
```
{% endcapture %}
{% include ft-chart.html id="o08-decade" src="/assets/data/article-charts.json" label="Monthly average price of WTI crude oil, January 1998 to December 2009, logarithmic scale" code=code_decade mcp="What were the World Bank's monthly average prices of WTI crude oil in US dollars in December 1998, June 2007, June 2008 and December 2008, and how many times higher was June 2008 than December 1998?" %}

**In June 2008 the monthly average was $133.90, 11.8 times the $11.30 of December 1998.** The last part went fastest. In June 2007 the barrel had averaged $67.50, so the price doubled once more in the final twelve months.

James Hamilton, who studied the episode for the Brookings Institution in 2009, put the rise down to [strong demand confronting stagnating world production](https://www.brookings.edu/articles/causes-and-consequences-of-the-oil-shock-of-2007-08/){:target="_blank"}. The demand came for a large part from Asia, where [China's exports and factories had grown quickly since it joined the World Trade Organization](/articles/china-wto-accession). Oil is a good that people and firms keep buying when it gets dearer, at least for a year or two, and a new field takes many years to bring into production. With both sides that slow to respond, a small shortfall needs a large price change to clear.

Many people blamed speculators at the time. A task force of US agencies led by the Commodity Futures Trading Commission looked at the trading data in July 2008 and found that [supply and demand gave the best explanation for the rise](https://www.cftc.gov/PressRoom/PressReleases/5520-08){:target="_blank"}. The prices themselves can't settle that argument. They show how far and how fast the barrel moved, and they don't show who bought.

After June the price turned. The average of December 2008 was $41.40, 69.1% below June, a level the barrel had last averaged in July 2004.

## In Euros the Barrel Rose 3.9 Times, in Dollars 6.8 Times

Part of the rise belonged to the dollar. Oil is priced in dollars, and over these years the dollar lost a lot of its value against other currencies, so buyers outside the United States saw a smaller increase. The same barrel in dollars and in euros, both with January 2002 at 100:

{% capture code_euro %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2002-01-01", end_date="2009-12-31")

dollars = economics.get_commodity_prices(commodity=["Crude oil WTI"], rounding=2)
euros = economics.get_commodity_prices(commodity=["Crude oil WTI"], currency="EUR", rounding=2)
dollars.index = dollars.index.astype(str)
euros.index = euros.index.astype(str)

prices = dollars.rename(columns={"Crude oil WTI": "USD"}).join(euros.rename(columns={"Crude oil WTI": "EUR"}))

# as an index with January 2002 at 100
indexed = prices / prices.loc["2002-01"] * 100

# dollars per euro, from the two prices
dollars_per_euro = prices["USD"] / prices["EUR"]

rise = prices.loc["2008-06"] / prices.loc["2002-01"]
fall = prices.loc["2008-12"] / prices.loc["2008-06"] - 1
```
{% endcapture %}
{% include ft-chart.html id="o08-euro" src="/assets/data/article-charts.json" label="Monthly average price of WTI crude oil in US dollars and in euros, January 2002 = 100, to December 2009" code=code_euro mcp="What was the World Bank's monthly average price of WTI crude oil in US dollars and converted into euros in January 2002, June 2008 and December 2008, and how many times higher was June 2008 than January 2002 in each currency?" %}

**From January 2002 to June 2008 the barrel rose 6.8 times in dollars, to $133.90 from $19.70, and 3.9 times in euros, to €86.10 from €22.31.**

The difference is the exchange rate. A euro cost $0.88 on average in January 2002 and $1.56 in June 2008. Almost four times is still a large rise, so the dollar is a smaller part of the story than demand and supply. It does explain why the record felt different in Frankfurt than in Houston. For any commodity price I would make this split first, between the move of the good itself and the move of the currency it is quoted in.

On the way down the two worked against each other. The dollar gained during the autumn of 2008, and from June to December the barrel lost 69.1% in dollars and 64.2% in euros.

## The Barrel Was Down 30% Before Lehman Failed

The fall is usually told as part of the banking crisis, and the daily prices show that it began well before. The close of the nearest futures contract from January 2008 to June 2009, with the change from one close to the next in the second tab:

{% capture code_daily %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CLUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-03-22", end_date="2009-06-30", benchmark_ticker=None)

history = toolkit.get_historical_data()

close = history["Close"].astype(float)
close.index = close.index.astype(str)
change = close.pct_change()

# from the highest close to the Friday before Lehman Brothers failed, and to the lowest close
before_lehman = close.loc["2008-09-12"] / close.loc["2008-07-03"] - 1
to_low = close.loc["2008-12-19"] / close.loc["2008-07-03"] - 1
trading_days = close.index.get_loc("2008-12-19") - close.index.get_loc("2008-07-03")

# days on which the close moved more than 5%
large = change.abs() > 0.05
days = {
    "2 January to 3 July 2008": large.loc["2008-01-02":"2008-07-03"].sum(),
    "4 July to 12 September 2008": large.loc["2008-07-04":"2008-09-12"].sum(),
    "15 September to 19 December 2008": large.loc["2008-09-15":"2008-12-19"].sum(),
}

# each move against the volatility of the year before it
significance = toolkit.econometrics.get_move_significance()
significance.index = significance.index.astype(str)
largest = significance.loc[["2008-09-22", "2008-09-23"]]

close = close.loc["2008-01-02":"2009-06-30"]
change = change.loc["2008-01-02":"2009-06-30"]
```
{% endcapture %}
{% include ft-chart.html id="o08-daily" src="/assets/data/article-charts.json" label="Daily close of the front-month WTI crude oil futures contract and its daily change, January 2008 to June 2009" code=code_daily mcp="What were the daily closes of WTI crude oil futures (CLUSD) on 3 July 2008, 12 September 2008 and 19 December 2008, and on how many trading days between 15 September 2008 and 19 December 2008 did the close change by more than 5 percent?" %}

**On Friday 12 September 2008, the last close before Lehman Brothers filed for bankruptcy, the contract stood at $101.18, which was 30.4% below the high of 3 July.** The whole fall to $33.87 took 118 trading days, and the first 49 of them passed without a bank failing.

What changed after Lehman was how the price moved. I count the days on which the close moved more than 5% in either direction. There were two of those in the 128 trading days of 2008 up to the record, and two more in the ten weeks after it. From 15 September to 19 December there were 30 in 69 trading days. The record itself came quietly, in a market that moved about 2% on an ordinary day.

Those large days went both ways, and of the 32 between the high and the low, ten were rises. The largest was 22 September, when the contract rose 15.7% to $120.92, which was 6.8 times the daily volatility of the year before. It was the last trading day of the October contract, and the next day the series fell 11.8%. A position that is sized on recent volatility would still have been at full size in early September, with the price already 30% down, and would only have been cut after that.

The price came back to that level once, with a close of $33.98 on 12 February 2009. At the end of June 2009 it stood at $69.89, double its lowest close.

## Inflation Went From 5.6% to -2.1% in Twelve Months

Consumer prices followed the barrel both ways. Inflation here is the change of the consumer price index on the same month a year earlier, and core inflation is the same change with food and energy left out. For the United States and the euro area, with the energy part on its own in the third tab:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2007-01-01", end_date="2009-12-31")

countries = ["United States", "Euro Area"]

all_items = economics.get_inflation_rate(countries=countries, measure="all")
core = economics.get_inflation_rate(countries=countries, measure="core")
energy = economics.get_inflation_rate(countries=countries, measure="energy")

for frame in (all_items, core, energy):
    frame.index = frame.index.astype(str)

# the highest and the lowest month, and the months below zero
extremes = all_items.agg(["max", "idxmax", "min", "idxmin"])
below_zero = (all_items < 0).sum()

# the policy rates of the two central banks on the days they changed
rates = economics.get_central_bank_policy_rate(countries=countries)
changes = rates[(rates.diff().abs() > 0).any(axis=1)]
```
{% endcapture %}
{% include ft-chart.html id="o08-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States and the euro area, all items and without food and energy, January 2007 to December 2009" code=code_inflation mcp="What was the year-over-year consumer price inflation of the United States and the euro area in July 2008 and July 2009, for all items, for the core measure without food and energy and for energy alone?" %}

**US inflation was 5.6% in July 2008 and -2.1% in July 2009, a swing of 7.7 percentage points in twelve months.** Core inflation was 2.5% in the first of those months and 1.5% in the second, and over the three years in the chart it never left the range of 1.4% to 2.7%.

So nearly all of the swing was energy. Energy prices in the US index stood 29.3% above a year earlier in July 2008 and 28.1% below a year earlier in July 2009. The euro area shows the same pattern at a smaller size, with inflation of 4.1% in July 2008 and -0.7% a year later. That the barrel moved less in euros is part of the reason, I think, but the data here can't show how large a part.

The two central banks read it differently. The Federal Reserve had cut its rate to 2% by April 2008 and left it there through the summer. The European Central Bank [decided on 3 July 2008](https://www.ecb.europa.eu/press/pr/date/2008/html/pr080703.en.html){:target="_blank"}, the day of the record close, to raise its rate to 4.25% from 4%. Three months later it started cutting, and by May 2009 the rate was 1%.

Nobody knew in July that the barrel would lose three quarters of its price by Christmas, so I don't read the rise as a mistake that was visible at the time. The episode does show what it can cost to react to the full index when one volatile part drives it. Hamilton also concluded that the oil price was one of the reasons the United States was in recession before the banking crisis worsened, which means the high price was already working against the inflation it had caused.

## Then and Now: In 2022 Oil Fell 43% and Inflation Only Fell to 3%

The next time WTI closed above $120 was in March 2022, after Russia invaded Ukraine. The price path after that high looks like a slower copy of 2008, and what happened to inflation afterwards was very different. Both paths over the 250 trading days after the highest close, and US inflation in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit
import pandas as pd

toolkit = Toolkit(["CLUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-03-22", end_date="2023-03-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].astype(float)
close.index = close.index.astype(str)

# the 250 trading days after the highest close, with that close at 100
paths = {}
for peak in ["2008-07-03", "2022-03-08"]:
    start = close.index.get_loc(peak)
    after = close.iloc[start:start + 251]
    paths[peak] = (after / after.iloc[0] * 100).reset_index(drop=True)
paths = pd.DataFrame(paths)

lowest = paths.agg(["min", "idxmin"])

# days on which the close moved more than 5%
large = close.pct_change().abs() > 0.05
days = {"2008": large.loc["2008-07-04":"2009-07-01"].sum(), "2022": large.loc["2022-03-09":"2023-03-07"].sum()}

economics = Economics(start_date="2021-01-01", end_date="2023-06-30")

all_items = economics.get_inflation_rate(countries=["United States"], measure="all")
core = economics.get_inflation_rate(countries=["United States"], measure="core")
```
{% endcapture %}
{% include ft-chart.html id="o08-then-now" src="/assets/data/article-charts.json" label="WTI crude oil over the 250 trading days after its highest close of 2008 and of 2022, and US inflation from January 2021 to June 2023" code=code_then_now mcp="What were the daily closes of WTI crude oil futures (CLUSD) on 8 March 2022, 9 December 2022 and 7 March 2023, and what was US consumer price inflation for all items and for the core measure in June 2022 and June 2023?" %}

**From its close of $123.70 on 8 March 2022 the contract fell 42.6% to $71.02 on 9 December 2022, and US inflation was still 3.0% in June 2023.**

The fall of 2022 was smaller and took longer. After 118 trading days, the point where the price of 2008 had lost 76.7%, the price of 2022 was 25.2% below its high, and its low came after 192 days. The close moved more than 5% on 24 of the 249 days after the high, against 63 of the 250 days after the high of 2008. There was no recession to take the demand away.

The larger difference sits in the second tab. In July 2008 core inflation was 2.5%, so when energy turned, the full index had nothing else holding it up and went below zero for eight months. In June 2022, when US inflation reached 9.1%, core inflation was 5.9%, and a year later it was 4.8%. The barrel had fallen by more than 40% and prices outside energy kept rising at more than twice the pace of 2008.

For a rise in the oil price I would watch two series next to the barrel itself. Core inflation says what is left once energy turns, and in both episodes it barely reacted to the price of oil within the year. The number of days with a move above 5% says whether the market is repricing in an orderly way or being forced. Two episodes don't make a rule, though. In 2008 a deep recession arrived together with the fall, and I can't separate what the oil price did to inflation from what the recession did.

### Data and method

**Source:** the World Bank's "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (The Pink Sheet), monthly averages of WTI from January 1998 to December 2009; the daily closes of the nearest NYMEX contract for WTI crude oil via FinancialModelingPrep, from 22 March 2006 to 31 March 2023; the monthly average exchange rate of the dollar against the euro from the Bank for International Settlements; the consumer price indices of the US Bureau of Labor Statistics and Eurostat, January 2007 to June 2023; and the policy rates of the Federal Reserve and the European Central Bank.

**How the series is built:** the World Bank's prices are monthly averages of spot prices in US dollars per barrel, published with one decimal. A front-month series chains the contracts nearest to delivery, so it changes contract around each expiry. Inflation is the change of the index on the same month a year earlier, for all items, for all items less food and energy, and for energy alone. The euro area index is the harmonised one (HICP).

**What I did to it:** the euro price is the dollar price converted at the average exchange rate of the month, and both are rebased to January 2002. Daily changes are percentage changes from the previous close, and I counted the days on which that change was larger than 5% in either direction. The volatility multiple of a day divides its change by the standard deviation of the 252 daily changes before it. For the comparison with 2022 I set the highest close of each year at 100 and counted trading days from there. All prices are in dollars or euros of the day, not adjusted for inflation.

**Limits:** the daily data has no prices for 2005 and the start of 2006, so I use it from 22 March 2006 and make no claims about daily records before that date. The high of $147.27 is a trade within the day, and every other daily figure is a close. Closes on the last trading day of a contract, such as 22 September and 19 December 2008, can differ from the price of the next contract. The causes of the rise and the link with the recession come from the sources named in the text, and the prices alone can't prove them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James D. Hamilton, "[Causes and Consequences of the Oil Shock of 2007-08](https://www.brookings.edu/articles/causes-and-consequences-of-the-oil-shock-of-2007-08/){:target="_blank"}" (Brookings Papers on Economic Activity, Spring 2009), on demand, stagnating production and the part the oil price played in the recession. Interagency Task Force on Commodity Markets, "[Interim Report on Crude Oil](https://www.cftc.gov/PressRoom/PressReleases/5520-08){:target="_blank"}" (22 July 2008), the US agencies' reading of the trading data while the price was near its high. US Energy Information Administration, "[What drives crude oil prices](https://www.eia.gov/finance/markets/crudeoil/){:target="_blank"}", an overview of the supply, demand and financial factors behind the price.

{% include ft-charts-script.html %}

---
title: "Why Did Oil Prices Spike in 2008? $147, Then $34"
date: 2032-01-13 15:00:00 +0100
last_modified_at: 2030-01-29
permalink: /articles/oil-price-spike-2008
excerpt: "Oil took almost ten years to reach its record in the summer of 2008 and five months to lose three quarters of it, and inflation followed it both ways."
description: "Why oil prices spiked in 2008: WTI rose from $11.30 in 1998 to $147.27 on 11 July 2008. From its highest close it fell 76.7% in 118 trading days. What that did to inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the summer of 2008 the price of oil worried drivers, companies and central banks alike. By Christmas the world had very different worries."
cover:
  image: /assets/images/articles/oil-price-spike-2008/cover.jpg
  alt: "A yellow and grey offshore oil production platform seen from the air, standing on four columns in a calm blue sea, with a flare boom, a crane and a helicopter on its deck."
  credit: "The Shenzi deepwater production platform in the Gulf of Mexico, 17 October 2008, Bureau of Safety and Environmental Enforcement, public domain (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:BHP-Shenzi_deepwater_offshore_production_platform_(51115227966).jpg"
  position: "55% 45%"
  creator: "Bureau of Safety and Environmental Enforcement"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 2008 the price of oil was on the front pages. A barrel of West Texas Intermediate (WTI), the crude oil traded in New York that serves as the American benchmark, cost more than it ever had, and anyone who filled up a car or ran a business on fuel felt it. Central banks worried that it would drag every other price up with it, at a time when the banks they watched over were already in trouble.

Within half a year the same barrel cost less than a quarter of that, and the worry had turned into its opposite. This is the story of how the barrel got that expensive and why it fell so fast, and of what the round trip did to inflation on both sides of the Atlantic.

## Ten Years of Rising Demand

The story starts in a very different market. In 1998 the Asian financial crisis had cut demand in the fastest-growing part of the world, and by the end of that year a barrel of WTI cost little more than $11. Over the next ten years the world used more oil every year, and much of the extra demand came from Asia, where [China's factories and exports had grown quickly since it joined the World Trade Organization](/articles/china-wto-accession). The price climbed with it:

{% capture code_decade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1998-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Crude oil WTI"], rounding=2)
prices.index = prices.index.astype(str)

# the first tab runs to December 2009, the second to December 2025
wti_to_2025 = prices["Crude oil WTI"].loc["1998-01":"2025-12"]
wti = wti_to_2025.loc["1998-01":"2009-12"]

# the rise from December 1998 to June 2008, and over the last twelve months of it
rise = wti.loc["2008-06"] / wti.loc["1998-12"]
last_year = wti.loc["2008-06"] / wti.loc["2007-06"] - 1

# the fall to December 2008, and the average of each year
fall = wti.loc["2008-12"] / wti.loc["2008-06"] - 1
yearly = wti.groupby(wti.index.str[:4]).mean()

# where it stands: the highest month up to December 2025, and December 2025 itself
highest = wti_to_2025.agg(["max", "idxmax"])
december_2025 = wti_to_2025.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="o08-decade" src="/assets/data/article-charts.json" label="Monthly average price of WTI crude oil, January 1998 to December 2009 and to December 2025, logarithmic scale" code=code_decade mcp="What were the World Bank's monthly average prices of WTI crude oil in US dollars in December 1998, June 2007, June 2008 and December 2008, how many times higher was June 2008 than December 1998, and what was the monthly average in December 2025 and the highest monthly average between January 1998 and December 2025?" %}

**By the summer of 2008 the barrel cost about twelve times as much as in 1998, and it had doubled in the last year alone.**

James Hamilton, an economist at the University of California, San Diego, who studied the episode for the Brookings Institution, put the rise down to strong demand running into world oil production that had stopped growing.[^hamilton] Oil is something people and firms keep buying when it gets dearer, at least for a year or two, and a new oil field takes many years to bring into production. When both sides respond that slowly, a small shortfall needs a large change in price before supply and demand match again.

Many people blamed speculators at the time. A task force of US agencies, led by the Commodity Futures Trading Commission, which oversees the futures markets, went through the trading data that July and found that supply and demand gave the best explanation for the rise.[^cftc] The prices themselves can't settle that argument, since they say nothing about who was buying.

The barrel never got back to the prices of that summer. It went above $100 again in the years before the [oil price crash of 2014](/articles/oil-price-crash-2014) and once more after Russia invaded Ukraine in 2022, but no month since has averaged as much as June 2008. In December 2025 the monthly average was $57.90, less than half of that peak, without adjusting for inflation.

## Outside America the Rise Looked Smaller

Oil is priced in dollars, and during these years the dollar lost a lot of its value against other currencies. For a buyer in Europe the barrel got dearer as well, but the weaker dollar took part of the rise away:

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

**From the start of 2002 to the summer of 2008 the barrel rose almost seven times in dollars and about four times in euros.**

The gap between the two comes from the change in the exchange rate over those years. Four times is still a large rise, so the dollar is a smaller part of the story than demand and supply. It does explain why the record felt different in Frankfurt than in Houston. For any commodity I would make this split first, between the move of the good itself and the move of the currency it is priced in.

On the way down the exchange rate worked the other way. The dollar gained in the autumn of 2008, so for buyers in Europe the barrel fell a little less than it did in dollars.

## The Fall Started Before Lehman Brothers Failed

The collapse of the oil price is usually told as part of the banking crisis. On 15 September 2008 Lehman Brothers, one of the large American investment banks, filed for bankruptcy, and in the weeks after it credit dried up around the world. Through that summer the oil price itself still moved calmly, by about 2% up or down on an ordinary day:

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

**By the Friday before Lehman failed, the barrel had already lost almost a third of its price.**

Hamilton's reading is that the high price had started to hurt on its own. Americans cut their spending, and in particular their purchases of cars made at home, and a weaker economy needs less oil.[^hamilton]

What Lehman changed was the way the price moved. Before it, days on which the barrel moved more than 5% were rare. In the three months after it they came on more than two trading days in five, in both directions, as traders tried to work out how deep the recession would be. Take a risk model that sets the size of a position by how much the price has swung lately. In early September, with the price already far down, it would still have allowed a full position, and it would only have cut back once the wild days started.

The low came just before Christmas, and by the summer of 2009 the price had doubled from it.

## Inflation Followed the Barrel Both Ways

For households the oil price showed up in petrol and heating bills, and from there in the inflation rate, which is the rise in consumer prices compared with a year earlier. Economists also look at core inflation, the same measure without food and energy, which shows what is happening to all other prices. In 2008 the two went separate ways:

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

**US inflation went from more than 5% in the summer of 2008 to below zero a year later, while core inflation moved far less.**

So most of the swing came from energy. The euro area went through the same thing on a smaller scale, which fits the smaller rise of the barrel in euros, although the data here can't show how much of the difference that explains.

The two central banks read that summer differently. The Federal Reserve had been cutting its interest rate since the banking trouble began, and it stopped at the end of April.[^fed] The European Central Bank was more worried about inflation and raised its rate on 3 July 2008, the very day of the barrel's highest close.[^ecb] Three months later it started cutting.

Nobody knew in July that the barrel would lose three quarters of its price by Christmas, so I don't see the ECB's rate rise as a mistake anyone could have seen at the time. The episode does show what it can cost to react to the full inflation rate when energy, one volatile part of it, is driving the rate. Hamilton also concluded that without the oil shock the year up to the autumn of 2008 would probably not have counted as a recession in the United States. If that is right, the high price was already slowing the economy and so working against the inflation it had caused.

## Then and Now: In 2022 Inflation Did Not Follow the Barrel Down

The next time WTI rose above $120 was in March 2022, two weeks after Russia invaded Ukraine. The price fell back over the following months, more slowly and by less than in 2008, and without a recession to take the demand away:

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

**This time prices outside energy were already rising fast, and they kept the full index up.**

In the summer of 2008 core inflation was modest, so when energy turned, the full index went below zero. In 2022 the prices of almost everything had been rising for a year, after the economy reopened from the pandemic. Core inflation was still close to 5% in the summer of 2023, although the barrel had lost more than a third of its price by the end of 2022.

When oil jumps, I would watch core inflation next to the oil price, since it shows what is left of inflation once energy prices turn. In both episodes it moved far less than the full index within the year. For the oil market itself, the number of days with a move above 5% says whether prices are adjusting in an orderly way or being forced to. Two episodes don't make a rule, though. In 2008 a deep recession arrived together with the fall, and I can't separate what the oil price did to inflation from what the recession did.

[^hamilton]: [James D. Hamilton, Causes and Consequences of the Oil Shock of 2007-08, Brookings Papers on Economic Activity, Spring 2009](https://www.brookings.edu/articles/causes-and-consequences-of-the-oil-shock-of-2007-08/){:target="_blank"}
[^cftc]: [Commodity Futures Trading Commission, interim report of the Interagency Task Force on crude oil, 22 July 2008](https://www.cftc.gov/PressRoom/PressReleases/5520-08){:target="_blank"}
[^fed]: [Federal Reserve, statement of 30 April 2008](https://www.federalreserve.gov/newsevents/pressreleases/monetary20080430a.htm){:target="_blank"}
[^ecb]: [European Central Bank, monetary policy decisions of 3 July 2008](https://www.ecb.europa.eu/press/pr/date/2008/html/pr080703.en.html){:target="_blank"}

### Data and method

**Source:** the World Bank's "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (The Pink Sheet), monthly averages of WTI from January 1998 to December 2009, and to December 2025 for the second tab of the first chart; the daily closes of the nearest NYMEX contract for WTI crude oil via FinancialModelingPrep, from 22 March 2006 to 31 March 2023; the monthly average exchange rate of the dollar against the euro from the Bank for International Settlements; the consumer price indices of the US Bureau of Labor Statistics and Eurostat, January 2007 to June 2023; and the policy rates of the Federal Reserve and the European Central Bank.

**How the series is built:** the World Bank's prices are monthly averages of spot prices in US dollars per barrel, published with one decimal. A front-month series chains the contracts nearest to delivery, so it changes contract around each expiry. Inflation is the change of the index on the same month a year earlier, for all items, for all items less food and energy, and for energy alone. The euro area index is the harmonised one (HICP).

**What I did to it:** the euro price is the dollar price converted at the average exchange rate of the month, and both are rebased to January 2002. Daily changes are percentage changes from the previous close, and I counted the days on which that change was larger than 5% in either direction. The volatility multiple of a day divides its change by the standard deviation of the 252 daily changes before it. For the comparison with 2022 I set the highest close of each year at 100 and counted trading days from there. All prices are in dollars or euros of the day, not adjusted for inflation.

**Limits:** the daily data has no prices for 2005 and the start of 2006, so I use it from 22 March 2006 and make no claims about daily records before that date. The high of $147.27 is a trade within the day, and every other daily figure is a close. Closes on the last trading day of a contract, such as 22 September and 19 December 2008, can differ from the price of the next contract. The causes of the rise and the link with the recession come from the sources in the notes, and the prices alone can't prove them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James D. Hamilton, "[Causes and Consequences of the Oil Shock of 2007-08](https://www.brookings.edu/articles/causes-and-consequences-of-the-oil-shock-of-2007-08/){:target="_blank"}" (Brookings Papers on Economic Activity, Spring 2009), on demand, stagnating production and the part the oil price played in the recession. Interagency Task Force on Commodity Markets, "[Interim Report on Crude Oil](https://www.cftc.gov/PressRoom/PressReleases/5520-08){:target="_blank"}" (22 July 2008), the US agencies' reading of the trading data while the price was near its high. US Energy Information Administration, "[What drives crude oil prices](https://www.eia.gov/finance/markets/crudeoil/){:target="_blank"}", an overview of the supply, demand and financial factors behind the price.

{% include ft-charts-script.html %}

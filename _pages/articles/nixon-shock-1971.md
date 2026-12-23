---
title: "The Nixon Shock of 1971: How the Dollar Left Gold"
seo_title: "Nixon Shock 1971 Explained: The End of Bretton Woods"
date: 2032-04-27 15:00:00 +0200
last_modified_at: 2030-04-09
permalink: /articles/nixon-shock-1971
excerpt: "In August 1971 Richard Nixon stopped exchanging dollars for gold, and within two years the fixed exchange rates built on that promise were gone."
description: "The Nixon shock of 1971 explained in data: the end of Bretton Woods, a dollar that lost 52.3% against the D-mark by 1979 and gold from $35 to $675."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For a generation the large currencies were tied to the dollar and the dollar was tied to gold. One weekend in the summer of 1971 ended that."
cover:
  image: /assets/images/articles/nixon-shock-1971/cover.jpg
  alt: "A black-and-white photograph of five men in suits talking in the Oval Office: President Richard Nixon in an armchair in front of the fireplace, with Arthur Burns and John Connally on a sofa to the left and Paul McCracken and George Shultz on a sofa to the right."
  credit: "Arthur Burns, John Connally, Richard Nixon, Paul McCracken and George Shultz in the Oval Office, 4 May 1971, Oliver F. Atkins, White House Photo Office, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Richard_M._Nixon_meeting_with_some_cabinet_members_in_the_White_House._-_NARA_-_194717.tif"
  position: "50% 60%"
  creator: "Oliver F. Atkins"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Friday 13 August 1971 Richard Nixon took fifteen advisers to Camp David, the presidential retreat in Maryland, for a weekend of talks. Among them were the Treasury Secretary John Connally, the chairman of the Federal Reserve Arthur Burns and a Treasury official called Paul Volcker, who would run the Fed himself later in the decade. On Sunday evening Nixon went on television and said he had directed Connally "to suspend temporarily the convertibility of the dollar into gold".[^speech] Until that evening a foreign central bank could hand in $35 and receive an ounce of gold. The suspension was never lifted.

Since the end of the Second World War the money of the Western world had rested on that promise. The large currencies were fixed to the dollar, and the dollar was fixed to gold. What happened to exchange rates, to gold and to prices once that anchor was gone? Nobody had designed what came next. It was simply what remained when the promise could no longer be kept.

## A Promise Backed by Less Gold Every Year

The rules were agreed at Bretton Woods, in New Hampshire, in 1944. Each country held its currency at a fixed rate to the dollar by buying and selling dollars, and the United States exchanged the dollars of foreign central banks for gold. Reserves are what a country holds for that purpose, namely gold, foreign currency and its claims on the International Monetary Fund. The reserves of the three largest economies in the system:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2010-12-31")

# total reserves including gold, end of year, in billions of dollars
reserves = economics.get_foreign_exchange_reserves(countries=["United States", "Germany", "Japan"])
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["1960":"1971"] / 1000

change_united_states = reserves.loc["1971", "United States"] / reserves.loc["1960", "United States"] - 1
japan_in_1971 = reserves.loc["1971", "Japan"] / reserves.loc["1970", "Japan"]

# the current account balance as a share of GDP
current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["United States"])
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1960":"1975"]
```
{% endcapture %}
{% include ft-chart.html id="nx-reserves" src="/assets/data/article-charts.json" label="Total reserves including gold of the United States, Germany and Japan, end of year, 1960 to 1971, billions of US dollars" code=code_reserves mcp="What were the total reserves including gold of the United States, Germany and Japan at the end of each year from 1960 to 1971 according to the World Bank?" %}

**In 1971 alone Japan's reserves tripled, while America's had shrunk by a quarter since 1960.**

Dollars left the United States through its spending, lending and investing abroad. Many ended up at foreign central banks, which had to buy them to hold their rates. Already by 1961 there were more dollars abroad than the American government could cover with its gold,[^smithsonian] so the promise could only be kept as long as the holders did not all use it. In the summer of 1971 they started to. Traders sold dollars for D-marks and yen because it looked likely that both would be revalued, meaning fixed at a higher value, and central banks turned dollars into American gold at a fast pace. Nixon blamed "international money speculators", but every dollar a central bank bought was one more claim on a shrinking stock of gold.

A country with ordinary reserves loses a fixed rate when they run out, as [Mexico did in December 1994](/articles/tequila-crisis-1994). The country that issues the reserve currency loses it in another way, when the rest of the world holds more of that currency than it wants.

## Gold Already Had Two Prices

From 1961 eight central banks pooled their gold and sold it in London to keep the price there at the official level. France left this gold pool, and Britain devalued the pound in November 1967. In March 1968 the pool collapsed. From then on gold had two prices: one between central banks and one for everybody else. The two prices of gold, from the years when they were still the same:

{% capture code_gold %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)

# the monthly average of the London price in dollars per troy ounce
gold_to_2025 = commodities["Gold"].loc["1960-01":"2025-12"]
gold = gold_to_2025.loc["1960-01":"1982-12"]

# the official price: $35, $38 from December 1971 and $42.22 from February 1973
official = pd.Series(35.0, index=gold.index)
official.loc["1971-12":] = 38.0
official.loc["1973-02":] = 42.22

above_official = gold["1971-08"] / 35 - 1
times_the_old_price = gold["1980-01"] / 35
december_2025 = gold_to_2025["2025-12"], gold_to_2025["2025-12"] / 35
```
{% endcapture %}
{% include ft-chart.html id="nx-gold" src="/assets/data/article-charts.json" label="Gold price in the London market, monthly average, and the official US price, US dollars per troy ounce, 1960 to 1975, and the market price to 1982 and to 2025" code=code_gold mcp="What was the monthly World Bank gold price in US dollars per troy ounce from January 1960 to December 2025, in which month before 1983 was it highest, and what was it in December 2025?" %}

**Three years before the speech, an ounce in London already cost more than the Treasury asked for it.**

In the month of the speech gold cost about $43 in London. A central bank that could get an ounce for $35 in Washington had every reason to ask for it, and the Treasury had every reason to stop saying yes. After August 1971 the official price was only a number in the books. It was raised twice, and nobody could buy at either level.

Without the link, gold became what people bought when they doubted the dollar. At its peak in January 1980 the monthly price was close to twenty times the old $35. The rise was far larger than American inflation over those years. My reading is that a price held down for decades had catching up to do, and that the last year of the rise, when gold nearly tripled, looks more like a rush than a revaluation.

The rush did not last. Gold spent most of the 1980s and 1990s falling, and in 1999 it was back below $300. It climbed again from the early 2000s, and in December 2025 an ounce cost $4,309 on average, a little over 120 times the price that Nixon stopped paying.

## A Deal at the Smithsonian That Lasted a Year

The speech did more than close the gold window, the place where foreign central banks exchanged their dollars. Nixon also put "an additional tax of 10 percent" on imports, meant to push the trading partners into raising the value of their currencies.[^irwin] D-marks and yen per dollar, with the spring of 1971 set to 100:

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2010-12-31")

exchange_rates = economics.get_exchange_rates(countries=["Germany", "Japan"], period="daily")
exchange_rates.index = exchange_rates.index.astype(str)

# the BIS gives the German series before 1999 in euros: one euro is 1.95583 D-marks
exchange_rates["Germany"] = exchange_rates["Germany"] * 1.95583

dollar = exchange_rates.loc["1971-01-04":"1979-12-31"].dropna(how="all")
indexed = dollar / dollar.loc["1971-04-30"] * 100

change = dollar.ffill().iloc[-1] / dollar.loc["1971-04-30"] - 1
lowest_yen = dollar["Japan"].idxmin(), dollar["Japan"].min()
```
{% endcapture %}
{% include ft-chart.html id="nx-dollar" src="/assets/data/article-charts.json" label="D-marks and yen per US dollar, daily, 4 January 1971 to 31 December 1979, 30 April 1971 = 100, and both rates in their own units" code=code_dollar mcp="What was the BIS daily exchange rate of Germany and Japan against the US dollar on 30 April 1971, 31 December 1971, 19 March 1973 and 31 December 1979, with the German rate multiplied by 1.95583 to get D-marks per dollar?" %}

**By the end of the decade a dollar bought about half as many D-marks as in the spring of 1971.**

Germany had already let the D-mark float in May, after a wave of dollars came in. In December 1971 the finance ministers of the large economies met at the Smithsonian Institution in Washington and fixed the rates again: the dollar was devalued against gold and the others revalued against the dollar, by about a tenth on average. Nixon called it "the most significant monetary agreement in the history of the world".[^state] The surcharge was lifted soon after, once the others had agreed.

The new rates held for little over a year. In February 1973, with the currency markets of Europe and Japan closed, the United States devalued a second time, and when the markets reopened the selling of dollars started again. In March six European countries let their currencies float together against the dollar, and within weeks nearly all the large currencies were floating. Nobody at the Smithsonian had asked for the lasting result, which was that exchange rates were no longer agreed at all.

## Every Day Became a Day for Currency Risk

Under fixed rates the D-mark moved within a narrow band, and larger changes came as a single step every few years. To see what floating meant from day to day, I measured how far each rate moved from one trading day to the next, up or down, and averaged that per year:

{% capture code_moves %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2010-12-31")

exchange_rates = economics.get_exchange_rates(countries=["Germany", "Japan", "United Kingdom"], period="daily")
exchange_rates.index = exchange_rates.index.astype(str)

# the change from one trading day to the next, without its sign, per currency over its own trading days
moves = pd.DataFrame({country: np.log(exchange_rates[country].dropna()).diff().abs() for country in exchange_rates.columns})

by_year = moves.groupby(moves.index.str[:4]).mean().loc["1960":"1982"]

fixed = moves.loc["1960-01-01":"1970-12-31"]
floating = moves.loc["1973-04-01":"1982-12-31"]

average_fixed, average_floating = fixed.mean(), floating.mean()
days_above_one_percent = (fixed > 0.01).sum(), (floating > 0.01).sum()
```
{% endcapture %}
{% include ft-chart.html id="nx-moves" src="/assets/data/article-charts.json" label="Average absolute daily change of the D-mark, the yen and the pound against the US dollar, by year, 1960 to 1982" code=code_moves mcp="What was the daily exchange rate of the German mark, the Japanese yen and the British pound against the US dollar from 1960 to 1982 according to the BIS, and how large was the average absolute daily change in 1960 to 1970 and in April 1973 to 1982?" %}

**On an ordinary day the D-mark moved about fifteen times as much against the dollar as it had in the 1960s.**

For a company or an investor this was the real change of regime. Before 1971 the exchange rate was the government's problem. After 1973 it was a risk in every invoice, every foreign order and every foreign bond, and somebody had to carry that risk or pay to insure against it. The movement did not fade as markets got used to floating either. The D-mark's most restless year in the chart is 1981, eight years after the float started.

## Inflation Became Each Country's Own Choice

The other half of the speech was aimed at prices: "a freeze on all prices and wages throughout the United States for a period of 90 days". It was the first time the American government controlled wages and prices outside a war.[^goldwindow] Consumer prices in the three countries from the month of the speech, and American inflation from the middle of the 1960s:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2010-12-31")

consumer_prices = economics.get_consumer_price_index(
    countries=["United States", "Germany", "Japan"], period="monthly", oecd_source=True
)
consumer_prices.index = consumer_prices.index.astype(str)

prices = (consumer_prices / consumer_prices.loc["1971-08"] * 100).loc["1971-08":"1979-12"]
inflation = consumer_prices["United States"].pct_change(12).loc["1965-01":"1982-12"]

# the dollar in D-marks, before and after the difference in prices
exchange_rates = economics.get_exchange_rates(countries=["Germany"], period="daily")
exchange_rates.index = exchange_rates.index.astype(str)
d_mark = exchange_rates["Germany"].dropna() * 1.95583

nominal = d_mark.loc["1979-12-31"] / d_mark.loc["1971-08-13"] - 1
price_ratio = prices["United States"].iloc[-1] / prices["Germany"].iloc[-1]
real = (1 + nominal) * price_ratio - 1
```
{% endcapture %}
{% include ft-chart.html id="nx-prices" src="/assets/data/article-charts.json" label="Consumer prices in the United States, Germany and Japan, monthly, August 1971 to December 1979, August 1971 = 100, and US consumer price inflation, January 1965 to December 1982" code=code_prices mcp="What was the OECD monthly consumer price index of the United States, Germany and Japan in August 1971 and in December 1979, and what was US consumer price inflation in each month from January 1965 to December 1982?" %}

**By the end of the 1970s American prices had almost doubled, and German prices had risen by half.**

The freeze did slow inflation for a while, but by the end of 1974 it was in double digits, and it went higher still in 1980. My reading is that the freeze moved the timing of price rises and left their size alone. The data can't separate the end of the gold link from the oil crises and the monetary policy of those years.

What the float did change is that inflation became a national choice, and countries chose differently, with Japan's prices rising faster still than American ones. Under fixed rates, differences of that size end in a devaluation crisis every few years. With floating rates they fed into the exchange rate a little every day. Prices explain only part of the dollar's fall, though. Even after allowing for the difference in inflation, a dollar bought more than a third fewer German goods at the end of 1979 than in the week of the speech. That is the revaluation the United States had asked its partners for in 1971, and in the end it came from the market.

## Then and Now: China Chose Its Own Pace

The position of Germany and Japan in 1971 came back three decades later. China held its currency fixed to the dollar, its exports grew quickly after [it joined the World Trade Organization](/articles/china-wto-accession), and its central bank bought the dollars that came in. The yuan, China's reserves and its current account, which sets what a country earns abroad against what it pays:

{% capture code_yuan %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2010-12-31")

exchange_rates = economics.get_exchange_rates(countries=["China"], period="daily")
exchange_rates.index = exchange_rates.index.astype(str)
yuan = exchange_rates["China"].dropna().loc["2005-01-03":"2008-12-31"]

change = yuan / yuan.loc["2005-07-20"] - 1
average_daily_move = np.log(yuan).diff().abs().loc["2005-07-22":].mean()

# total reserves including gold, end of year, in billions of dollars
reserves = economics.get_foreign_exchange_reserves(countries=["China", "Japan"])
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["2000":"2008"] / 1000

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["China", "United States"])
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["2000":"2008"]
```
{% endcapture %}
{% include ft-chart.html id="nx-yuan" src="/assets/data/article-charts.json" label="Yuan per US dollar, daily, 3 January 2005 to 31 December 2008, total reserves including gold of China and Japan, 2000 to 2008, and the current account balance of China and the United States as a share of GDP" code=code_yuan mcp="How many Chinese yuan did a US dollar cost on 20 July 2005, 21 July 2005, 16 July 2008 and 31 December 2008 according to the BIS, and what were the total reserves including gold of China at the end of each year from 2000 to 2008 according to the World Bank?" %}

**From the summer of 2005, China let the yuan rise against the dollar by about a sixth in three years.**

The pressure looked familiar. China ran a large surplus on that balance and the United States a large deficit, and as in 1971 the country with the deficit wanted the country with the surplus to revalue. Members of Congress reached for the same tool as Nixon: early in 2005 a bill in the Senate proposed a duty on Chinese goods until China did.[^senate]

The difference lies in who kept control. In 1973 Germany and Japan gave up buying dollars and the market set the rate. China went on buying them and set the pace itself, a small step at a time, and in the summer of 2008 it held the yuan still again. That is why its reserves more than doubled while its currency rose. Leaving a fixed rate slowly means buying ever more dollars, and that is exactly what Germany and Japan were no longer willing to do.

For anyone who has to judge whether a fixed rate will hold, 1971 gives three things to look at, and none of them is the rate itself. The first is the reserves of the country that holds the peg, because a rate under pressure shows up there long before it shows in the rate. The second is a market price next to the official one, as gold in London was from 1968. The third is the difference in inflation, which sets how far a rate has to move in the end. Two episodes do not make a rule, and the second ends with the yuan fixed again.

[^speech]: [Richard Nixon, address to the nation on the new economic policy, 15 August 1971](https://www.presidency.ucsb.edu/documents/address-the-nation-outlining-new-economic-policy-the-challenge-peace){:target="_blank"}
[^goldwindow]: [Federal Reserve History, Nixon ends convertibility of US dollars to gold](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"}
[^smithsonian]: [Federal Reserve History, the Smithsonian Agreement](https://www.federalreservehistory.org/essays/smithsonian-agreement){:target="_blank"}
[^state]: [US Department of State, Office of the Historian, Nixon and the end of the Bretton Woods system](https://history.state.gov/milestones/1969-1976/nixon-shock){:target="_blank"}
[^irwin]: [Douglas Irwin, The Nixon Shock after Forty Years: The Import Surcharge Revisited (NBER, 2012)](https://ideas.repec.org/p/nbr/nberwo/17749.html){:target="_blank"}
[^senate]: [US Senate, bill S. 295 of the 109th Congress, February 2005](https://www.govinfo.gov/content/pkg/BILLS-109s295is/html/BILLS-109s295is.htm){:target="_blank"}

### Data and method

**Source:** the World Bank's total reserves including gold, which come from the IMF's International Financial Statistics, yearly, 1960 to 1971 and 2000 to 2008; the gold price of the World Bank's [commodity price data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}, monthly, 1960 to 2025; the daily exchange rates of the [Bank for International Settlements](https://data.bis.org/){:target="_blank"}, 1960 to 1982 and 2005 to 2008; the OECD's monthly consumer price indices, 1965 to 1982; and the current account balance from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}.

**How the series is built:** reserves are the stock at the end of a year in US dollars, with gold valued at the London price. The gold price is the monthly average of the London afternoon fixing, rounded to whole dollars by the source. An exchange rate is one quote per trading day in units of the currency per dollar. Inflation is the change of the consumer price index on the same month a year earlier.

**What I did to it:** I converted reserves to billions of dollars and multiplied the German exchange rate, which the source gives in euros before 1999, by 1.95583 to get D-marks. The two rates are rebased to 30 April 1971. The daily move is the absolute change of the logarithm of the rate from one trading day to the next, averaged per year and over 1960 to 1970 and April 1973 to 1982. The official gold price is a step I added myself from the dates of the two devaluations. The real change of the dollar multiplies the change of the exchange rate by the ratio of American to German or Japanese consumer prices, with August 1971 as the base.

**Limits:** gold at the market price flatters the American reserves from 1968, when that price was above $35. One quote a day hides what happened within the day, and the yen has no quotes in the second half of August 1971. Consumer prices are a rough measure of competitiveness, because they hold services that are not traded. The yen series starts in December 1969, so its fixed years are few.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Bordo, "[The Operation and Demise of the Bretton Woods System; 1958 to 1971](https://ideas.repec.org/p/nbr/nberwo/23189.html){:target="_blank"}" (NBER Working Paper 23189, 2017), on why the system worked for a while and why it could not last. Peter Garber, "[The Collapse of the Bretton Woods Fixed Exchange Rate System](https://ideas.repec.org/h/nbr/nberch/6876.html){:target="_blank"}" (in A Retrospective on the Bretton Woods System, NBER, 1993), which treats the end as a run on the American gold stock. Douglas Irwin, "[The Nixon Shock after Forty Years: The Import Surcharge Revisited](https://ideas.repec.org/p/nbr/nberwo/17749.html){:target="_blank"}" (NBER Working Paper 17749, 2012), on the import surcharge as a means of pressure.

{% include ft-charts-script.html %}

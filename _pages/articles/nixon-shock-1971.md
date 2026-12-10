---
title: "The Nixon Shock of 1971: How the Dollar Left Gold"
seo_title: "Nixon Shock 1971 Explained: The End of Bretton Woods"
date: 2028-08-15 15:00:00 +0200
last_modified_at: 2028-08-15
permalink: /articles/nixon-shock-1971
excerpt: "On 15 August 1971 Richard Nixon ended the exchange of dollars for gold at $35 an ounce. By the end of 1979 a dollar bought 52.3% fewer D-marks, and currencies moved 15 times as much on an ordinary day as before."
description: "The Nixon shock of 1971 explained in data: the end of Bretton Woods, a dollar that lost 52.3% against the D-mark by 1979 and gold from $35 to $675."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "After the Second World War the large currencies were fixed to the dollar and the dollar was fixed to gold. One television speech ended the second promise, and within two years the first was gone as well."
key_points:
  - "On 15 August 1971 the United States stopped exchanging dollars for gold at $35 an ounce. Its reserves had fallen to $14.8 billion from $19.7 billion in 1960, while those of Germany and Japan together rose to $34.8 billion from $9.0 billion."
  - "A dollar bought 3.6324 D-marks on 30 April 1971 and 1.7315 at the end of 1979, 52.3% less, and gold went from $35 an ounce to a monthly average of $675 in January 1980."
  - "Floating had a price: the average daily move of the D-mark against the dollar went from 0.03% in 1960 to 1970 to 0.46% between April 1973 and 1982, and US consumer prices rose 88.0% between August 1971 and December 1979."
cover:
  image: /assets/images/articles/nixon-shock-1971/cover.jpg
  alt: "A black-and-white photograph of five men in suits talking in the Oval Office: President Richard Nixon in an armchair in front of the fireplace, with Arthur Burns and John Connally on a sofa to the left and Paul McCracken and George Shultz on a sofa to the right."
  credit: "Arthur Burns, John Connally, Richard Nixon, Paul McCracken and George Shultz in the Oval Office, 4 May 1971, Oliver F. Atkins, White House Photo Office, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Richard_M._Nixon_meeting_with_some_cabinet_members_in_the_White_House._-_NARA_-_194717.tif"
  position: "50% 60%"
  creator: "Oliver F. Atkins"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Sunday 15 August 1971, at nine in the evening, President Richard Nixon told American television viewers that he had [directed his Treasury Secretary](https://www.presidency.ucsb.edu/documents/address-the-nation-outlining-new-economic-policy-the-challenge-peace){:target="_blank"} "to suspend temporarily the convertibility of the dollar into gold". Until that evening a foreign central bank could hand in $35 and receive an ounce of gold. The suspension was never lifted, and at the end of 1979 a dollar bought 1.7315 D-marks, 52.3% fewer than the 3.6324 of April 1971.

What happened when the dollar stopped being convertible into gold? The fixed exchange rates that hung on that promise lasted another 19 months, and after March 1973 the large currencies floated. The dollar lost half its value against the D-mark, gold rose to 19 times its old price, and an exchange rate that had moved 0.03% on an ordinary day moved 0.46%. It matters because the arrangement that replaced Bretton Woods was never designed. It was what remained when the promise could no longer be kept, and from then on a foreign position came with currency risk. I follow the episode from 1960 to 1982 with the reserves data of the World Bank, its gold price, the daily exchange rates of the Bank for International Settlements and the consumer prices of the OECD, and set it next to China's exit from its dollar peg in 2005.

## American Reserves Fell by a Quarter and Japan's Tripled in a Year

Under the rules agreed at Bretton Woods in 1944 a country kept its currency at a par value against the dollar by buying and selling dollars, and the United States exchanged the dollars of foreign central banks for gold at $35 an ounce. Reserves are what a country holds for that purpose: gold, foreign currency and its claims on the International Monetary Fund. The reserves of the three largest economies in the system:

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

**American reserves fell to $14.8 billion at the end of 1971 from $19.7 billion at the end of 1960, a quarter less, while those of Germany and Japan together rose to $34.8 billion from $9.0 billion.** The dollars that left the United States through its spending, lending and investing abroad ended up at the central banks that had to buy them to hold their rates. The Federal Reserve's own history puts the turning point early: [by 1961 the dollar claims outstanding](https://www.federalreservehistory.org/essays/smithsonian-agreement){:target="_blank"} exceeded the government's stock of gold.

So the promise could only be kept as long as the holders did not use it. What broke it in 1971 was speed. Japan's reserves went from $4.9 billion to $15.5 billion in that one year, three times as much, and Germany's from $13.9 billion to $19.3 billion. Traders sold dollars for D-marks and yen because a revaluation looked likely, and every dollar a central bank bought was one more claim on American gold.

The American accounts themselves show little of this. The current account went from a surplus of 1.0% of GDP in 1964 to a deficit of 0.1% in 1971, the first deficit of the series from 1960. A country with ordinary reserves loses a fixed rate when they run out, as [Mexico did in December 1994](/articles/tequila-crisis-1994). The country that issues the reserve currency loses it when the others hold more of that currency than they want.

## Gold in the Market Was Already at $43

The market had stopped believing in $35 before the president gave it up. Until March 1968 a group of central banks sold gold in London to keep the price there, and when [that pool collapsed](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"} there were two prices, one between central banks and one for everybody else. Both of them from 1960:

{% capture code_gold %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2010-12-31")

commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)

# the monthly average of the London price in dollars per troy ounce
gold = commodities["Gold"].loc["1960-01":"1982-12"]

# the official price: $35, $38 from December 1971 and $42.22 from February 1973
official = pd.Series(35.0, index=gold.index)
official.loc["1971-12":] = 38.0
official.loc["1973-02":] = 42.22

above_official = gold["1971-08"] / 35 - 1
times_the_old_price = gold["1980-01"] / 35
```
{% endcapture %}
{% include ft-chart.html id="nx-gold" src="/assets/data/article-charts.json" label="Gold price in the London market, monthly average, and the official US price, US dollars per troy ounce, 1960 to 1975, and the market price to 1982" code=code_gold mcp="What was the monthly World Bank gold price in US dollars per troy ounce from January 1960 to December 1982, and in which month was it highest?" %}

**In August 1971 gold cost $43 an ounce in London on average, 23% above the official $35.** The first month above $35 in the series is January 1968, so the gap had been there for more than three years. A central bank that could get an ounce for $35 in Washington and saw $43 in London had a reason to ask, and the Treasury had a reason to stop answering.

After the suspension the official price was a number in the books. It went to $38 in December 1971 and to [about $42 in February 1973](https://www.federalreservehistory.org/essays/smithsonian-agreement){:target="_blank"}, and nobody could buy at either. The market price was $120 in June 1973 and $184 in December 1974. It peaked at a monthly average of $675 in January 1980, 19 times the old price.

Why so far? Gold had been the anchor of the dollar, and without the link it became the asset people bought when they doubted the dollar. American consumer prices rose 88.0% between August 1971 and December 1979, which is a lot of doubt, but it is far less than a factor of 19. The rest is my reading: a price that had been held down for decades had catching up to do, and the last year of the rise, when gold nearly tripled, looks more like a rush than a revaluation.

## The Dollar Lost 52% Against the D-Mark by the End of 1979

The exchange rates took the same route in three steps. D-marks and yen per dollar, with 30 April 1971, the last Friday before the D-mark left its fixed range, set to 100:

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

**A dollar bought 3.6324 D-marks on 30 April 1971 and 1.7315 on 31 December 1979, 52.3% less.** Against the yen it lost 33.0% over the same years, and 50.6% at the low of 176.70 yen on 31 October 1978.

The first step came before the speech. The D-mark left its range in the first days of May 1971, and by Friday 13 August the dollar was 6.7% lower against it, while the yen had not moved from 357. The second step was the agreement at the Smithsonian Institution in Washington in December 1971, which tried to fix the rates again at new levels. At the end of that year the dollar stood 10.0% lower against the D-mark and 11.9% lower against the yen than in April.

The new rates held for 14 months. Between 9 and 14 February 1973, around a second devaluation, the dollar lost 9.4% against the D-mark, and in March [six European countries let their currencies float together](https://history.state.gov/milestones/1969-1976/nixon-shock){:target="_blank"} against it. The third step was the market's. On 9 July 1973 a dollar bought 2.3310 D-marks, 17.6% fewer than on 19 March and 35.8% fewer than in April 1971.

Along with gold, Nixon had announced "an additional tax of 10 percent on goods imported into the United States". It was a means of pressure, and it was [lifted four months later](https://ideas.repec.org/p/nbr/nberwo/17749.html){:target="_blank"}, once the others had agreed to new rates. The lasting result was one nobody at the Smithsonian had asked for, which is that rates were no longer agreed at all.

## An Ordinary Day Moved the D-Mark 15 Times as Much

A fixed rate moves within its band and a floating rate does not have one. To measure the difference I took the change of each rate from one trading day to the next, without its sign, and averaged that per year:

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

**The D-mark moved 0.03% against the dollar on an average day between 1960 and 1970, and 0.46% between April 1973 and 1982, 15 times as much.** The pound went from 0.03% to 0.38%, and the yen averaged 0.39% in the second period.

The large days tell it better than the average. From 1960 to 1970 the D-mark moved more than 1% against the dollar on three of 2,807 trading days. From April 1973 to 1982 it did so on 265 of 2,448 days, about one in nine.

For a company or an investor this was the real change of regime. Under fixed rates the exchange rate was the government's problem, and it came as one large step every few years. After 1973 it was a risk in every invoice and every foreign bond, on every day, and somebody had to carry or hedge it. The volatility did not fade as markets got used to floating either: the D-mark's most restless year of the period is 1981, at 0.76% a day.

## After Inflation the Dollar Still Lost 36% Against the D-Mark

Part of a falling exchange rate is only prices. If American prices rise faster than German ones, the dollar has to fall to keep goods equally expensive in both countries, and that part is no loss of competitiveness for anyone. Consumer prices in the three countries from the month of the speech, with American inflation since 1965 in the second tab:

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

**Between 13 August 1971 and the end of 1979 the dollar lost 48.9% against the D-mark, and 36.0% after the difference in consumer prices.** American prices rose 88.0% in those years and German prices 50.1%, so part of the fall did nothing more than keep up with inflation. The larger part was a real change in what a dollar bought abroad, which is the revaluation the United States had asked its partners for in 1971 and got from the market.

Japan shows that the two can go opposite ways. Its prices rose 111.9%, more than American ones, and the yen still gained, so that after prices the dollar lost 40.5% against it and 33.0% before.

The second tab holds the other half of the speech, "a freeze on all prices and wages throughout the United States for a period of 90 days". Inflation was 4.6% in August 1971 and 2.7% in June 1972. It was 12.3% in December 1974 and 14.8% in March 1980. My reading is that the freeze moved the timing of price rises and left their size alone. These series can't show more than that, because they don't separate the end of the gold link from the oil prices and the monetary policy of those years.

What the float did change is that inflation became a national choice. Prices rose 5.0% a year in Germany over these years, 7.9% in the United States and 9.4% in Japan. Under fixed rates differences of that size end in a devaluation crisis every few years. With floating rates they ended up in the exchange rate a little every day.

## Then and Now: China Let the Yuan Rise 17.7% From 2005

The position of Germany and Japan in 1971 came back three decades later. China held its currency at 8.2765 yuan per dollar, its exports grew quickly after [it joined the World Trade Organization](/articles/china-wto-accession), and its central bank bought the dollars that came in. The yuan, China's reserves and its current account:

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

**A dollar cost 8.2765 yuan on 20 July 2005 and 6.8113 on 16 July 2008, 17.7% less.** The first step was a revaluation of 2.0% on 21 July 2005, and the rest came in small daily moves that averaged 0.07%, about a sixth of what the D-mark did after 1973.

The pressure behind it looks familiar. China's reserves were $623 billion at the end of 2004 and $1,966 billion at the end of 2008, 3.2 times as much, and its current account surplus went from 3.5% of GDP in 2004 to 9.8% in 2007. The American deficit was 5.9% of GDP in 2006. As in 1971, the country with the deficit wanted the country with the surplus to revalue, and it reached for the same tool. In February 2005 a bill in the American Senate proposed [a duty of 27.5%](https://www.govinfo.gov/content/pkg/BILLS-109s295is/html/BILLS-109s295is.htm){:target="_blank"} on Chinese goods until China did.

The outcome differs in who kept control. In 1973 the surplus countries gave up buying dollars and the market set the rate. China went on buying them and chose the pace itself, and from 17 July to the end of 2008 the yuan stayed between 6.81 and 6.89 per dollar. That is why its reserves tripled while its currency rose. A managed exit costs reserves, which Germany and Japan were no longer willing to pile up.

For someone who has to judge whether a fixed rate will hold, 1971 gives three things to look at, and none of them is the rate itself. The first is the reserves of the country that holds the peg, because a rate that is too low shows up there as dollars bought, long before it shows in the rate. The second is a market price next to the official one, as gold in London was from 1968. The third is the difference in inflation, which sets how far a rate has to move in the end. Two episodes do not make a rule, and the second ends in December 2008 with the yuan fixed again.

### Data and method

**Source:** the World Bank's total reserves including gold, which come from the IMF's International Financial Statistics, yearly, 1960 to 1971 and 2000 to 2008; the gold price of the World Bank's [commodity price data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}, monthly, 1960 to 1982; the daily exchange rates of the [Bank for International Settlements](https://data.bis.org/){:target="_blank"}, 1960 to 1982 and 2005 to 2008; the OECD's monthly consumer price indices, 1965 to 1982; and the current account balance from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}.

**How the series is built:** reserves are the stock at the end of a year in US dollars, with gold valued at the London price. The gold price is the monthly average of the London afternoon fixing, rounded to whole dollars by the source. An exchange rate is one quote per trading day in units of the currency per dollar. Inflation is the change of the consumer price index on the same month a year earlier.

**What I did to it:** I converted reserves to billions of dollars and multiplied the German exchange rate, which the source gives in euros before 1999, by 1.95583 to get D-marks. The two rates are rebased to 30 April 1971. The daily move is the absolute change of the logarithm of the rate from one trading day to the next, averaged per year and over 1960 to 1970 and April 1973 to 1982. The official gold price is a step I added myself from the dates of the two devaluations. The real change of the dollar multiplies the change of the exchange rate by the ratio of American to German or Japanese consumer prices, with August 1971 as the base.

**Limits:** gold at the market price flatters the American reserves from 1968, when that price was above $35. One quote a day hides what happened within the day, and the yen has no quotes in the second half of August 1971. Consumer prices are a rough measure of competitiveness, because they hold services that are not traded. The yen series starts in December 1969, so its fixed years are few.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Bordo, "[The Operation and Demise of the Bretton Woods System; 1958 to 1971](https://ideas.repec.org/p/nbr/nberwo/23189.html){:target="_blank"}" (NBER Working Paper 23189, 2017), on why the system worked for a while and why it could not last. Peter Garber, "[The Collapse of the Bretton Woods Fixed Exchange Rate System](https://ideas.repec.org/h/nbr/nberch/6876.html){:target="_blank"}" (in A Retrospective on the Bretton Woods System, NBER, 1993), which treats the end as a run on the American gold stock. Douglas Irwin, "[The Nixon Shock after Forty Years: The Import Surcharge Revisited](https://ideas.repec.org/p/nbr/nberwo/17749.html){:target="_blank"}" (NBER Working Paper 17749, 2012), on the import surcharge as a means of pressure.

{% include ft-charts-script.html %}

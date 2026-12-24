---
title: "The London Gold Pool: Why $35 Gold Broke in 1968"
seo_title: "London Gold Pool Collapse of 1968: Why $35 Gold Failed"
date: 2035-02-13 15:00:00 +0100
last_modified_at: 2035-02-13
permalink: /articles/london-gold-pool-1968
excerpt: "From 1961 eight central banks sold gold in London to hold it at $35 an ounce. By 1968 that price bought less than two-fifths of what it had in 1934, and after the pound fell the pool lost over $1 billion of gold in a few months."
description: "Why the London gold pool collapsed in March 1968: eight central banks held gold at $35 while US reserves fell by a quarter and the $35 lost three-fifths of its value."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For seven years the central banks of the United States and seven European countries sold gold in London whenever buyers pushed the price above the official rate. In March 1968 they stopped, and gold had two prices."
cover:
  image: /assets/images/articles/london-gold-pool-1968/cover.jpg
  alt: "Black-and-white photograph taken from above of a man in a suit in a gold vault, checking a label on a tall wire cage filled with stacked gold bars, with more bars on low pallets along the floor."
  credit: "Swiss National Bank, Bern, gold bars, January 1975, Hans Krebs, Comet Photo AG, ETH-Bibliothek Zürich, CC BY-SA 4.0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:Schweiz._Nationalbank_-_Goldreserve_-_ETH-Bibliothek_Com_L24-0011-0004-0005.tif"
  position: "50% 45%"
  creator: "Hans Krebs, Comet Photo AG (Zürich)"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

At twenty past three in the morning of Friday 15 March 1968, the Chancellor of the Exchequer, Roy Jenkins, made a statement to the House of Commons. The American authorities had asked the evening before that the London gold market be closed, and it would stay shut that day, with a bank holiday across the country.[^close] That weekend the central bankers who had kept the price of gold at $35 an ounce for seven years met in Washington and decided "no longer to supply gold to the London gold market or any other gold market".[^communique] On Monday Jenkins told the House that "the Gold Pool is now at an end".[^jenkins]

Why could eight of the largest central banks in the world not hold one price? Because that price had been fixed in 1934 while everything else got more expensive, so every year more people wanted gold at $35 than there was gold to sell them. When the pound was devalued in November 1967, buyers bet that the dollar would be next, and the pool ran out of time. A fixed price that the market no longer believes in can only be held for as long as the seller has stock left, and that goes for currency pegs as much as for gold. I follow it in the World Bank's monthly gold prices from 1960, US consumer prices from 1934, the reserves of the United States and France and the daily exchange rates of the Bank for International Settlements.

## $35 Bought Less Every Year

In January 1934 Franklin Roosevelt set the price of gold at $35 an ounce, and after the Second World War that price became the anchor of the Bretton Woods system: other currencies were fixed to the dollar, and the United States promised foreign central banks gold for their dollars at $35.[^bw] Americans themselves were not allowed to own gold bars. The price was meant to stay the same, and it did. What changed was what $35 could buy:

{% capture code_value %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1934-01-01", end_date="1975-12-31", rounding=None)

prices = economics.get_consumer_price_index(countries="United States", period="yearly")
prices.index = prices.index.astype(str)

# the official $35 an ounce in dollars of 1934
value = (35 * prices.loc["1934"] / prices).loc["1934":"1968"]

inflation = economics.get_inflation_rate(countries="United States", period="yearly")
inflation = inflation.loc["1955":"1975"]
```
{% endcapture %}
{% include ft-chart.html id="glp-value" src="/assets/data/article-charts.json" label="The official gold price of $35 an ounce in dollars of 1934, yearly from 1934 to 1968, and US consumer price inflation from 1955 to 1975" code=code_value mcp="What was the yearly consumer price index of the United States from 1934 to 1968, how much was $35 of each year worth in dollars of 1934, and what was US consumer price inflation in each year from 1955 to 1975?" %}

**By 1968 the official price of $35 was worth less than two-fifths of what it had been in 1934.**

For a gold mine that meant the same dollars for every ounce, while wages, machines and power cost more each year. For a buyer in Paris, Zürich or Hong Kong it meant gold got cheaper every year after inflation. Most of that loss came in the years of the Second World War and right after it, and in the mid-1960s it started again. American inflation, at around 1% a year in the early 1960s, rose to above 4% in 1968, the years of the war in Vietnam and of more government spending at home, which made the promise behind $35 harder to believe.

## Eight Central Banks Shared the Selling

London was the largest market where private buyers could get gold, and its price was the one the world watched. On 20 October 1960, a few weeks before John F. Kennedy was elected, a run sent it to $40 an ounce for a day.[^fed] The central banks drew their lesson from that. From November 1961 the United States, the United Kingdom, West Germany, France, Italy, Switzerland, the Netherlands and Belgium put gold into a common pool, and the Bank of England sold from it in London whenever the price rose above the official level. The United States carried half of it, and each of the others a share between about 4% and 11%.[^naef]

For six years the price hardly moved. The cost showed elsewhere, in the reserves of the country that stood behind the $35. Other countries ran surpluses with the United States, received dollars and could turn them into American gold, and France did so more openly than anyone. Its president, Charles de Gaulle, called in February 1965 for a return to the gold standard. The reserves of both countries in the years of the pool:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="1967-12-31")

reserves = economics.get_foreign_exchange_reserves(countries=["United States", "France"])

# in billions of US dollars
reserves = reserves / 1000
```
{% endcapture %}
{% include ft-chart.html id="glp-reserves" src="/assets/data/article-charts.json" label="Total reserves including gold of the United States and France at the end of each year from 1960 to 1967, billions of US dollars" code=code_reserves mcp="What were the total reserves including gold of the United States and France at the end of each year from 1960 to 1967 according to the World Bank, and by how much did each change over those years?" %}

**From 1960 to 1967 the reserves of the United States fell by about a quarter, while those of France tripled.**

Most of the American total was gold, so most of the fall was gold leaving the country. The United States still held far more than France, but its gold now covered a shrinking share of the dollars held abroad that could be turned in for it. In June 1967 France stopped paying into the pool without formally leaving it, and the other members took over its share.[^naef] For what that imbalance led to a few years later, see [how the dollar left gold in 1971](/articles/nixon-shock-1971).

## The Pound Fell and the Rush Began

The pound was the other currency that central banks held as a reserve, and it was the weaker of the two. On 18 November 1967 Britain devalued it from $2.80 to $2.40, after years of trying to avoid it ([the 1967 devaluation](/articles/pound-devaluation-1967) has that story). Buyers of gold concluded that if one of the two reserve currencies could be devalued, so could the other, and gold at $35 would then be cheap. The currencies fixed to the dollar had already started to move:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="1971-12-31")

rates = economics.get_exchange_rates(countries=["United Kingdom", "Germany"], period="daily")

# dollars per pound, and D-marks per dollar (the BIS gives the mark in euros)
dollars_per_pound = 1 / rates["United Kingdom"]
marks_per_dollar = rates["Germany"] * 1.95583
```
{% endcapture %}
{% include ft-chart.html id="glp-pound" src="/assets/data/article-charts.json" label="US dollars per pound and D-marks per US dollar, daily from 2 January 1960 to 31 December 1971" code=code_pound mcp="What were the daily BIS exchange rates of the United Kingdom and Germany against the US dollar from 1 January 1960 to 31 December 1971, expressed as dollars per pound and, with the German rate times 1.95583, D-marks per dollar, and on which days did they change most?" %}

**The pound lost about an eighth of its value against the dollar overnight, and the pool had four months left.**

The German mark, the strongest currency in Europe, moved the other way: it was revalued in 1961 and let float in September 1969. In the week after the devaluation the pool sold more than thirty times as much gold a day as before the crisis, and in the months that followed it lost over $1 billion of gold.[^naef] Each wave of buying ended for a while, after a statement from Washington or a new promise from the central banks, and then started again. In early March 1968 the buying became so heavy that the Americans decided to stop.

## Two Prices, and Gold Stayed Close to $35 at First

What the central bankers agreed in Washington became known as the two-tier market. Among themselves they kept settling in gold at $35 an ounce, and they would neither sell gold to the private market nor buy from it. Everybody else could trade at whatever price the market set, and with no pool selling into it, that price could go as high as buyers took it:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")
gold = gold.loc["1960-01":"1975-12"]

# where it stands: after US inflation, in dollars of December 2025
real_gold = economics.get_commodity_prices(commodity="Gold", deflate_with="United States")
```
{% endcapture %}
{% include ft-chart.html id="glp-price" src="/assets/data/article-charts.json" label="Gold price in the London market, monthly average, US dollars per troy ounce, 1960 to 1975, and after US inflation from 1960 to 2025" code=code_price mcp="What was the monthly World Bank gold price in US dollars per troy ounce from January 1960 to December 1975, in which month before 1971 was it highest, and what was the gold price deflated with US consumer prices from 1960 to December 2025?" %}

**At its highest, in the spring of 1969, the free price was almost a quarter above $35, and by December 1969 it was back at $35.**

The price rose far less than the run of the winter had suggested. My reading is that part of the buying had been a bet against the pool itself, and once there was no pool to bet against, that demand went away. Next to that, South Africa, the largest producer, still had to sell its new gold somewhere. The data shows when the price moved, not why. The lasting rise came only after August 1971, when the United States stopped turning foreign dollars into gold at all and inflation took off, the period of [gold's climb to its peak of 1980](/articles/gold-peak-1980).

In December 2025 an ounce of gold cost about $4,309 on average. After inflation that is about 13 times the $35 of March 1968.

## Then and Now: Central Banks Moved the Price by Selling Less

Thirty years later the official holders of gold were sellers again, and the price was at its lowest in two decades. On 7 May 1999 the British Treasury announced that it would sell part of its gold in auctions every other month from July.[^uk] On 26 September 1999, during the IMF meetings in Washington, fifteen European central banks, including the Bank of England, agreed that their sales over the next five years "will not exceed approximately 400 tons" a year and 2,000 tons in all.[^ecb] The market took it as a promise that the largest holders would not flood it:

{% capture code_1999 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1997-01-01", end_date="2001-12-31")

gold = economics.get_commodity_prices(commodity="Gold")
gold = gold.loc["1997-01":"2001-12"]
```
{% endcapture %}
{% include ft-chart.html id="glp-1999" src="/assets/data/article-charts.json" label="Gold price, monthly average, US dollars per troy ounce, January 1997 to December 2001" code=code_1999 mcp="What was the monthly World Bank gold price in US dollars per troy ounce from January 1997 to December 2001, and by how much did it change from August 1999 to October 1999?" %}

**The monthly average price rose by about a fifth, from $257 in August 1999 to $311 in October.**

In 1968 the central banks sold gold to keep its price down, and the market won once they had sold more than they could afford. In 1999 a promise to sell less was enough to lift the price, even though the gain faded again in the year after. Both episodes show how much the price of gold depends on what the official holders do, far more than for most commodities, because they hold a large part of all the gold above ground. The series I would watch for this are the gold holdings of central banks, which the IMF publishes country by country, and the gap between any price an authority promises to hold and the price the market pays.

[^close]: [House of Commons, London Gold Market (Closing), Hansard, 14 March 1968](https://api.parliament.uk/historic-hansard/commons/1968/mar/14/london-gold-market-closing){:target="_blank"}
[^communique]: [US Department of State, Foreign Relations of the United States, 1964-1968, Volume VIII, Document 191, editorial note on the Washington meeting of 16 and 17 March 1968](https://history.state.gov/historicaldocuments/frus1964-68v08/d191){:target="_blank"}
[^jenkins]: [House of Commons, International Monetary System, Hansard, 18 March 1968](https://api.parliament.uk/historic-hansard/commons/1968/mar/18/international-monetary-system){:target="_blank"}
[^bw]: [Federal Reserve History, Creation of the Bretton Woods System](https://www.federalreservehistory.org/essays/bretton-woods-created){:target="_blank"}
[^fed]: [Federal Reserve History, Nixon Ends Convertibility of US Dollars to Gold and Announces Wage/Price Controls](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"}
[^naef]: [Alain Naef, The 1967 Devaluation and the Fall of the Gold Pool, in An Exchange Rate History of the United Kingdom, 1945-1992, Cambridge University Press, 2022](https://doi.org/10.1017/9781108878333.011){:target="_blank"}
[^uk]: [House of Commons, Government Investments, written answer, Hansard, 7 May 1999](https://api.parliament.uk/historic-hansard/written_answers/1999/may/07/government-investments){:target="_blank"}
[^ecb]: [European Central Bank, Joint statement on gold, 26 September 1999](https://www.ecb.europa.eu/press/pr/date/1999/html/pr990926.en.html){:target="_blank"}

### Data and method

**Source:** the gold price is the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), monthly averages of the London price from January 1960 to December 2025. Yearly US consumer prices and inflation come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), and the monthly US consumer price index used to take out inflation is the Bureau of Labor Statistics' CPI-U. Total reserves are the World Bank's series from the IMF's International Financial Statistics, and the daily exchange rates come from the Bank for International Settlements. The events are from Hansard, the State Department's Foreign Relations of the United States, the European Central Bank and Alain Naef's history of the pound.

**How the series is built:** total reserves are monetary gold, foreign currency, special drawing rights and the reserve position in the IMF, in dollars at the end of each year. The World Bank gives the gold price for these years in whole dollars, so small moves around $35 don't show.

**What I did to it:** the value of $35 in dollars of 1934 is $35 times the US consumer price index of 1934 divided by that of each year. Gold after inflation is each month's price times the index of December 2025 divided by that of the month. I turned the BIS rate for the pound around into dollars per pound, and multiplied the German rate, which the BIS gives in euros, by 1.95583 to get D-marks. The reserves stop at 1967, the last year with a single price of gold.

**Limits:** the reserves are totals and don't split out gold, so the gold that left the United States and the gold France bought are read from the totals, not measured directly. Monthly averages hide the daily swings of the London price, such as the run of October 1960.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Alain Naef, "[The 1967 Devaluation and the Fall of the Gold Pool](https://doi.org/10.1017/9781108878333.011){:target="_blank"}" (chapter 10 of An Exchange Rate History of the United Kingdom, 1945-1992, Cambridge University Press, 2022, open access), with the pool's daily sales from the Bank of England's archives. Michael Bordo, Eric Monnet and Alain Naef, "[The Gold Pool (1961-1968) and the Fall of the Bretton Woods System: Lessons for Central Bank Cooperation](https://www.nber.org/papers/w24016){:target="_blank"}" (NBER Working Paper 24016, November 2017), on why the cooperation held for as long as it did.

{% include ft-charts-script.html %}

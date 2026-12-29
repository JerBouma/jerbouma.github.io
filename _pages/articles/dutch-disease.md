---
title: "The Dutch Disease: How Gas Made the Guilder Too Strong"
seo_title: "Dutch Disease Explained: Groningen Gas, the Guilder and Jobs"
date: 2036-06-17 15:00:00 +0200
last_modified_at: 2036-06-17
permalink: /articles/dutch-disease
excerpt: "After the Groningen gas find, the guilder's real value rose about 40% between 1963 and 1977 while Dutch unemployment went from about 1% to almost 6%. The Economist called it the Dutch disease."
description: "The Dutch disease explained: how the Groningen gas field raised the guilder and hurt Dutch industry from 1959 to 1983, with the gas price, exchange rate and unemployment."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1959 a drilling crew found gas under a farm in Groningen. It made the Netherlands richer, and within twenty years it had also given economics the name for a problem."
cover:
  image: /assets/images/articles/dutch-disease/cover.jpg
  alt: "A black and white photo of a building site in Slochteren in 1963, with a tall pile driver in the background, wide steel pipes lying on sandy ground and a surveyor bent over his instrument in the foreground."
  credit: "Gasbel te Slochteren, Nederlandse Gas Unie werkzaamheden, 15 June 1963, Joop van Bilsen for Anefo, Nationaal Archief, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Gasbel_te_Slochteren_Nederlandse_Gas_Unie_werkzaamheden,_Bestanddeelnr_915-2654.jpg"
  position: "50% 55%"
  creator: "Joop van Bilsen (Anefo)"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 22 July 1959 a well drilled on the land of a farmer near Kolham, in the municipality of Slochteren, hit gas at a depth of about three kilometres.[^find] The well belonged to the Nederlandse Aardolie Maatschappij, a joint company of Shell and Esso, and at first nobody knew how big the find was. It turned out to be the largest gas field in Europe, and for sixty years its gas heated most Dutch homes.

So why does the Netherlands give its name to an economic illness? In the years the gas money came in, the guilder became far more expensive against the currencies of the countries the Dutch traded with, factories lost ground, and unemployment went from about 1% to almost 6% by 1977. Every country with a resource boom runs that risk. When one sector earns a fortune, the currency rises, and the rest of the economy has to compete at that higher price. I follow it with the World Bank's gas prices and the Global Macro Database's exchange rates and unemployment from 1960 to 1985, and up to 2025 where it says where things stand.

## The Gas Was Sold at the Price of Oil

The government took its time to decide what to do with the field. In 1962 the economics minister, Jan de Pous, set out the policy in a gas memorandum: the gas would be sold to households and industry across the country and abroad, and its price would follow that of oil, the fuel it replaced. In 1963 the state, Shell and Esso set up Gasunie to build the pipelines and sell the gas. Within a few years towns across the country were connected, families swapped their coal stoves for gas heaters, and the last Dutch coal mine closed in 1974.[^canon]

Tying gas to oil looked like a sensible choice in the 1960s, when oil was cheap. It became a very profitable one once oil was no longer cheap:

{% capture code_gas %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="1985-12-31")

# World Bank Pink Sheet, monthly, US dollars per million British thermal units
gas = economics.get_commodity_prices(commodity="Natural gas Europe")
gas.index = gas.index.astype(str).str[:4]
gas = gas.groupby(level=0).mean()
```
{% endcapture %}
{% include ft-chart.html id="dds-gas" src="/assets/data/article-charts.json" label="Price of natural gas in Europe, yearly average, 1960 to 1985" code=code_gas mcp="Using the World Bank Pink Sheet, what was the monthly price of natural gas in Europe from 1960 to 1985, in US dollars per million British thermal units?" %}

**Between 1970 and 1981 the price of gas in Europe rose about ten times.**

The first jump came with the oil embargo that Arab producers declared in October 1973, which hit the Netherlands directly and gave the Dutch car-free Sundays that winter. The second came with the revolution in Iran in 1979. Each time, the money that Gasunie earned on its exports to Germany, Belgium, France and Italy went up with it, and the state took a large share of the profits. For a country of thirteen million people, that was a great deal of money arriving in a short time.

## The Guilder Grew Stronger

What a country earns abroad has to be changed into its own currency, and that pushes the currency up. A good way to see this is the real effective exchange rate: the value of the guilder against the currencies of the Netherlands' trading partners, corrected for the difference in inflation. When it rises, Dutch goods become more expensive for foreign buyers and foreign goods cheaper for the Dutch. Once the gas started to flow it rose year after year:

{% capture code_guilder %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="1985-12-31")

# real effective exchange rate, Global Macro Database, 1963 = 100
reer = economics.get_real_effective_exchange_rate(countries=["Netherlands", "Germany"])
reer.index = reer.index.astype(str).str[:4]
reer = (reer / reer.loc["1963"] * 100).loc["1960":"1978"]

# price of a US dollar, given in euros, converted to guilders
guilders = economics.get_exchange_rates(countries="Netherlands", period="yearly") * 2.20371
```
{% endcapture %}
{% include ft-chart.html id="dds-guilder" src="/assets/data/article-charts.json" label="Real effective exchange rate of the Netherlands and West Germany, 1960 to 1978, and guilders per US dollar, 1955 to 1985" code=code_guilder mcp="Using the Global Macro Database, what was the real effective exchange rate of the Netherlands and Germany in each year from 1960 to 1978, rebased to 100 in 1963, and how many guilders did a US dollar cost from 1955 to 1985?" %}

**From 1963 to 1977 the guilder's real value against its trading partners rose about 40%.**

Part of that rise was not about gas at all. West Germany, the Netherlands' largest customer, had no gas boom and its currency also rose in real terms, by about a quarter. The whole of Western Europe was getting dearer against the dollar once the fixed exchange rates of Bretton Woods broke down in the early 1970s, and in 1980 a dollar cost little more than half as many guilders as in 1970. But the Dutch rise was the larger one, and it came on top of fast wage growth at home. A Dutch shipyard, textile mill or chemical plant now had to sell abroad at prices that its German and Belgian rivals could undercut.

## Jobs Went While the Money Came In

For a while the country looked healthy from the outside. The gas exports kept its current account mostly in surplus, and the state had money to spend. Much of it went into the welfare state, which grew fast in those years, with higher benefits and subsidies for companies in trouble. Inside the economy things looked worse. Gas production employs very few people, and the industries that did employ many were losing out:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# unemployment rate, Global Macro Database
unemployment = economics.get_unemployment_rate(countries=["Netherlands", "Germany"], gmdb_source=True)
```
{% endcapture %}
{% include ft-chart.html id="dds-jobs" src="/assets/data/article-charts.json" label="Unemployment in the Netherlands and Germany, 1960 to 1985 and 1960 to 2025" code=code_jobs mcp="Using the Global Macro Database, what was the unemployment rate of the Netherlands and Germany in each year from 1960 to 2025?" %}

**Dutch unemployment rose from about 1% in 1970 to almost 6% in 1977.**

That contrast, a strong currency and a surplus abroad next to closing factories and rising unemployment, is what The Economist described on 26 November 1977 in an article it called "The Dutch Disease".[^economist] The name stuck. In 1982 the economists Max Corden and Peter Neary turned it into a model: a booming sector draws workers and money away from the rest of the economy, and its income is spent at home, which raises wages and prices for everyone else. The industries that compete with foreign goods are squeezed from both sides.

One caution: the gas was not the only thing going on. Unemployment rose across Western Europe after the oil shock of 1973, also in West Germany, and Dutch wages had risen quickly before the gas money was large. Economists have argued ever since about how much of the Dutch problem was the gas and how much was wage policy and the welfare spending. My reading is that the gas made both easier to afford for longer than they should have lasted.

## A Wage Deal Ended the Worst of It

By the early 1980s the Netherlands was in a deep recession. Unemployment reached about 8% in 1983, and the gas income that had paid for the benefits was falling with the oil price after 1981. In November 1982, in Wassenaar, the employers and the unions agreed that wages would rise less in exchange for shorter working hours. The new government of Ruud Lubbers cut spending and benefits. Unemployment came down slowly through the rest of the 1980s, and the Wassenaar agreement became the model for how Dutch wage deals were made in the decades after.

The gas field itself ended badly. Taking so much gas out of the ground made the soil under Groningen settle, and from the 1990s the province had a growing number of earthquakes that damaged tens of thousands of homes. Production was cut step by step, and in April 2024 the Senate passed the law that closed the field for good.[^senate] The jobs had recovered long before that: Dutch unemployment was 3.9% in 2025.

## Then and Now: Australia's Currency Rose but Jobs Held

The closest later case is Australia's mining boom. From the early 2000s China's demand for iron ore and coal raised the prices of Australia's largest exports, mining companies invested heavily, and in 2011 the Australian dollar was worth more than the US dollar. Australian manufacturers complained, as Dutch ones had, that they could not compete at that exchange rate. Over the same number of years after the start of each boom:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

reer = economics.get_real_effective_exchange_rate(countries=["Netherlands", "Australia"])
unemployment = economics.get_unemployment_rate(countries=["Netherlands", "Australia"], gmdb_source=True)
reer.index = reer.index.astype(str).str[:4]
unemployment.index = unemployment.index.astype(str).str[:4]

# 15 years from 1963 (Netherlands) and 2003 (Australia), real exchange rate with the first year = 100
netherlands = reer["Netherlands"].loc["1963":"1978"]
australia = reer["Australia"].loc["2003":"2018"]
real = pd.DataFrame({
    "Netherlands from 1963": (netherlands / netherlands.iloc[0] * 100).to_numpy(),
    "Australia from 2003": (australia / australia.iloc[0] * 100).to_numpy(),
})
rates = pd.DataFrame({
    "Netherlands from 1963": unemployment["Netherlands"].loc["1963":"1978"].to_numpy(),
    "Australia from 2003": unemployment["Australia"].loc["2003":"2018"].to_numpy(),
})
```
{% endcapture %}
{% include ft-chart.html id="dds-then" src="/assets/data/article-charts.json" label="Real effective exchange rate and unemployment of the Netherlands from 1963 and Australia from 2003, 15 years" code=code_then_now mcp="Using the Global Macro Database, what were the real effective exchange rate and the unemployment rate of the Netherlands from 1963 to 1978 and of Australia from 2003 to 2018?" %}

**In the first ten years of each boom the real exchange rate rose about 30%, but Australia's unemployment did not climb.**

It went from about 6% to about 5% over the fifteen years, while Dutch unemployment rose about sevenfold over the same span. Glenn Stevens, then governor of the Reserve Bank of Australia, argued in 2011 that the floating Australian dollar did much of the adjusting, so that wages and prices did not have to.[^stevens] When the boom ended, the currency fell back and other industries could grow again. The Dutch had a mostly fixed guilder, wages that rose quickly, and gas money that was spent rather than saved.

For a professional the two booms say what to watch when a country starts earning far more from one export: the real exchange rate, and what the state does with the income. Norway, which found oil in the North Sea ten years after Groningen, later put most of its oil income into a fund that invests abroad, which keeps that money from pushing up the krone.

[^find]: [GEO ExPro, "The Groningen Gas Field"](https://geoexpro.com/the-groningen-gas-field/){:target="_blank"}
[^canon]: [Canon van Nederland, "The natural gas deposit"](https://www.canonvannederland.nl/en/gasbel){:target="_blank"}
[^economist]: The Economist, "The Dutch Disease", 26 November 1977, pages 82 and 83.
[^senate]: [NL Times, "Senate approves permanent closure of Groningen gas field", 17 April 2024](https://nltimes.nl/2024/04/17/senate-approves-permanent-closure-groningen-gas-field){:target="_blank"}
[^stevens]: [Glenn Stevens, "The Resources Boom", speech, Reserve Bank of Australia, 23 February 2011](https://www.rba.gov.au/speeches/2011/sp-gov-230211.html){:target="_blank"}

### Data and method

**Source:** the World Bank's Commodity Price Data (the Pink Sheet) for the monthly price of natural gas in Europe from 1960 to 1985, and the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"} of Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen for the real effective exchange rate, the exchange rate against the US dollar and the unemployment rate of the Netherlands, Germany and Australia, yearly from 1955 to 2025.

**How the series is built:** the gas price is in US dollars per million British thermal units, in dollars of each year. The real effective exchange rate is the value of a currency against a trade-weighted basket of its partners' currencies, corrected for relative inflation, with 2015 = 100 in the database. The database gives the Dutch exchange rate in euros for the years before the euro, and Germany is West Germany up to 1990.

**What I did to it:** the gas price is the average of the monthly prices of each year. The real effective exchange rate is rebased to 1963 = 100, the first year Gasunie sold gas, and to the first year of each boom in the comparison with Australia. The exchange rate is converted from euros to guilders at the fixed rate of 2.20371 guilders per euro.

**Limits:** the real effective exchange rate is shown only up to 1978 for the Netherlands, because in 1979 the series of the Netherlands and Germany jump in opposite directions, which looks like a change of source rather than a real move. The Dutch unemployment rate drops in 1980 for the same kind of reason. The data shows the timing of the gas boom, the currency and the unemployment, not how much of the unemployment the gas caused. The events and dates in the text come from the sources cited, not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** W. Max Corden and J. Peter Neary, "Booming Sector and De-industrialisation in a Small Open Economy" (The Economic Journal, 1982), the model behind the name. W. Max Corden, "Dutch Disease in Australia: Policy Options for a Three-Speed Economy" (Australian National University, Crawford School working paper, 2012). Christine Ebrahim-zadeh, "Dutch Disease: Wealth Managed Unwisely" (IMF, Finance and Development, 2003).

{% include ft-charts-script.html %}

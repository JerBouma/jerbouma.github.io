---
title: "China's WTO Entry: How Exports Rose to 36% of GDP"
seo_title: "China WTO Accession Economic Impact: Exports to 36% of GDP"
date: 2026-12-09 07:00:00 +0100
last_modified_at: 2026-12-12
permalink: /articles/china-wto-accession
excerpt: "China joined the WTO on 11 December 2001. Within five years its exports rose from 22% to 36% of GDP, and by 2013 it exported more than any other country."
description: "China's WTO accession and its economic impact: exports rose from 22% to 36% of GDP in five years, the surplus reached 10% of GDP and reserves $3.9 trillion."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "After almost fifteen years of negotiations, China joined the World Trade Organization in December 2001. The Global Macro Database shows how fast its exports grew afterwards, and where the money they earned ended up."
key_points:
  - "China's exports rose from 22.1% of GDP in 2001 to 36.0% in 2006, from $299 billion to $1.0 trillion a year."
  - "Its share of the exports of all countries went from 3.9% in 2001 to 10.5% in 2014. It passed Germany in 2008 and the United States in 2013."
  - "The current account surplus peaked at 9.8% of GDP in 2007 and was back at 1.8% in 2011, but reserves kept rising, to $3.9 trillion in 2014."
cover:
  image: /assets/images/articles/china-wto-accession/cover.jpg
  alt: "A row of red dockside cranes along the Huangpu River in Shanghai, with high-rise buildings behind them in the haze."
  credit: "Cranes at the Port of Shanghai on the Huangpu River, October 2004, Tibor Végh, CC BY 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Port_of_Shanghai,_2004.jpg"
  position: "50% 45%"
  creator: "Tibor Végh"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

On 11 December 2001, China became the 143rd member of the World Trade Organization, after almost fifteen years of negotiations. That year, its exports of goods and services were worth 22.1% of its GDP. Five years later they were worth 36.0%.

What did joining the WTO change for China's trade, and for everyone else's? China cut its own tariffs as part of the deal. For its exporters, the bigger change was that access to the US market stopped depending on a yearly vote in Congress. Its exports more than tripled in dollars in five years, and the money they earned piled up as a current account surplus and as central bank reserves. A trade agreement matters for investment as much as for tariffs, because a factory built for export needs years of open markets to pay off. I follow China's trade from 1990 to 2020, and its exports as a share of GDP up to 2025, with the Global Macro Database, the World Bank's reserve data and the Bank for International Settlements' daily exchange rates.

## Exports Rose From 22% to 36% of GDP

Exports as a share of GDP measure how much of what a country produces is sold abroad. For China, Germany and the United States, yearly, and in the second tab the same series up to 2025:

{% capture code_exports_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

exports_to_gdp = economics.get_exports_to_gdp_ratio(countries=["China", "Germany", "United States"])

# the first tab: up to 2020
up_to_2020 = exports_to_gdp.loc["1990":"2020"]
```
{% endcapture %}
{% include ft-chart.html id="wto-exports-gdp" src="/assets/data/article-charts.json" label="Exports as a share of GDP of China, Germany and the United States, 1990 to 2020 and 1990 to 2025" code=code_exports_gdp mcp="Using the Global Macro Database, what were the exports of China, Germany and the United States as a share of their GDP in each year from 1990 to 2025?" %}

China's ratio had jumped once before. On 1 January 1994, China unified its official and market exchange rates, and the official rate went from 5.81 to 8.72 yuan per dollar overnight. Exports went from 13.2% of GDP in 1993 to 20.0% in 1994, and then stayed around 20% until 2001.

**After accession, China's exports rose every year, from 22.1% of GDP in 2001 to 36.0% in 2006, close to Germany's 39.0%.** The United States stayed near 10%.

From 2008 the ratio fell back, to 26.1% in 2009 and 18.5% in 2019, while exports kept growing in dollars, because the rest of China's economy grew even faster.

After 2019 the ratio recovered a little. In 2025 China's exports were worth 21.2% of its GDP, slightly less than in the year it joined the WTO, and Germany's were worth 40.4%.

The data only shows when the rise and the fall happened. China carried out other reforms in the same years, so that WTO membership caused the rise is my reading, which the research below supports for exports to the United States.

## China Passed Germany, Then the United States

The same rise shows up as a change in rank. Exports of goods and services in current US dollars and, in the second tab, China's share of the exports of all countries:

{% capture code_exports_usd %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2020-12-31")

exports = economics.get_exports(usd=True)

# Venezuela's dollar exports jump to over $5 trillion in 2017, a conversion error
world = exports.drop(columns=["Venezuela"]).sum(axis=1, min_count=1)
exports_usd = exports[["China", "Germany", "United States"]]
china_share = exports["China"] / world
```
{% endcapture %}
{% include ft-chart.html id="wto-exports-usd" src="/assets/data/article-charts.json" label="Exports of China, Germany and the United States in US dollars, and China's share of world exports, 1990 to 2020" code=code_exports_usd mcp="Using the Global Macro Database, what were the exports of China, Germany and the United States in US dollars in each year from 1990 to 2020, and in which years did China pass Germany and the United States?" %}

In 2001, China exported $299 billion, half of Germany's $603 billion. In 2006 it exported $1.0 trillion. It passed Germany in 2008 and the United States in 2013, and in 2014 it exported $2.5 trillion.

**China's share of the exports of all countries went from 3.9% in 2001 to 10.5% in 2014.** Before 2001, the low tariffs the United States charged on Chinese goods had to be renewed by Congress every year. Without renewal they would have jumped to the far higher rates the US charges countries without normal trade relations. Kyle Handley and Nuno Limão [estimate](https://www.aeaweb.org/articles?id=10.1257/aer.20141419){:target="_blank"} that removing that threat accounts for over a third of China's export growth to the United States between 2000 and 2005, because firms invested in exporting once they knew the market would stay open.

## The Surplus Reached 10% of GDP

The current account adds up a country's trade and income with the rest of the world. A surplus means a country earns more abroad than it spends there and lends the difference to others. For China and the United States, as a percentage of GDP:

{% capture code_current_account %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2020-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["China", "United States"])
```
{% endcapture %}
{% include ft-chart.html id="wto-current-account" src="/assets/data/article-charts.json" label="Current account balance of China and the United States as a share of GDP, 1990 to 2020" code=code_current_account mcp="Using the Global Macro Database, what was the current account balance of China and the United States as a share of GDP in each year from 1990 to 2020?" %}

China's surplus was small until 2004, after which exports outgrew imports. The US deficit was at its widest in 2006, at 5.9% of GDP.

**China's current account surplus rose from 1.3% of GDP in 2001 to 9.8% in 2007.** In 2005, Ben Bernanke, then a Federal Reserve governor, described the pattern as a "[global saving glut](https://www.federalreserve.gov/boarddocs/speeches/2005/200503102/){:target="_blank"}": countries such as China saved more than they invested and lent the difference to the United States, which helped keep US long-term interest rates low. The surplus fell back faster than it had risen, to 4.7% of GDP in 2009, when world trade collapsed, and 1.8% in 2011.

## Reserves Rose to $3.9 Trillion

In China, much of the surplus ended up at the central bank. To stop the yuan from rising while dollars came in, the People's Bank of China bought them. Total reserves of China and Japan in US dollars and, in the second tab, yuan per dollar:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1993-01-01", end_date="2020-12-31")

reserves = economics.get_foreign_exchange_reserves(countries=["China", "Japan"]).loc["1995":"2020"]

yuan = economics.get_exchange_rates(period="daily")["China"]
yuan.index = yuan.index.astype(str)
yuan = yuan.loc["1993-01-01":"2015-12-31"].dropna()
```
{% endcapture %}
{% include ft-chart.html id="wto-reserves" src="/assets/data/article-charts.json" label="Reserves of China and Japan, and the yuan per US dollar" code=code_reserves mcp="What were the total reserves of China and Japan at the end of each year from 1995 to 2020, and how did the yuan per US dollar move in the BIS daily exchange rates from 1993 to 2015?" %}

From 1998 to July 2005, the yuan barely moved from 8.28 per dollar. Reserves went from $220 billion at the end of 2001 to $1.08 trillion at the end of 2006, when China passed Japan as the largest holder.

On 21 July 2005 the central bank let the yuan rise 2%, to 8.11 per dollar, and then let it climb slowly, to 6.82 at the end of 2008.

**China's reserves grew almost eighteenfold, from $220 billion at the end of 2001 to $3.90 trillion at the end of 2014.** They kept growing after the surplus had shrunk, because money also came in as foreign investment and in bets on a stronger yuan. Next to that, most of the reserves were held in dollar assets such as US Treasuries, so the surplus went back to the United States as lending.

## Then and Now: Vietnam Took the Same Road

Vietnam joined the WTO as its [150th member](https://www.wto.org/english/thewto_e/acc_e/a1_vietnam_e.htm){:target="_blank"} on 11 January 2007, a smaller economy that also built its growth on exports and assembly. Exports as a share of GDP of Vietnam and China:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2020-12-31")

exports_to_gdp = economics.get_exports_to_gdp_ratio(countries=["Vietnam", "China"])
```
{% endcapture %}
{% include ft-chart.html id="wto-then-now" src="/assets/data/article-charts.json" label="Exports as a share of GDP of Vietnam and China, 1995 to 2020" code=code_then_now mcp="Using the Global Macro Database, what were the exports of Vietnam and China as a share of their GDP in each year from 1995 to 2020?" %}

Vietnam's exports were already 63.0% of its GDP in 2006, because much of what it sells abroad is assembled from imported parts. After a fall to 49.6% in 2009, when world trade collapsed, they rose every year until 2019, while China's went the other way.

**Twelve years after joining the WTO, Vietnam's exports were worth 85.2% of its GDP, against 63.0% the year before it joined.** Part of that growth came from factories that moved out of China as Chinese wages rose. To follow a shift like this in another country, I would watch exports to GDP for how far the economy opens up and the current account for whether it spends or lends what it earns. The reserves and the exchange rate then show how hard its central bank leans against a rising currency.


### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for exports and the current account, 1990 to 2020, and exports to GDP, 1990 to 2025; the World Bank's World Development Indicators for total reserves, from the IMF's International Financial Statistics, 1995 to 2020; and the Bank for International Settlements' daily US dollar exchange rates, 1993 to 2015.

**How the series is built:** exports are goods and services sold abroad, in national currency or converted to current US dollars by the Global Macro Database, and divided by GDP for the ratio. The current account balance is a percentage of GDP. Reserves are the stock at the end of each year in current dollars, gold included. The exchange rate is yuan per US dollar, as reported by the People's Bank of China.

**What I did to it:** China's share of world exports is its dollar exports divided by the sum over every country in the database, about 215 to 220 a year. I left out Venezuela, whose dollar exports jump to over $5 trillion in 2017, a conversion error during its hyperinflation. Nothing else is adjusted.

**Limits:** all values are in dollars of the time, so the growth in dollars is larger than the growth in volume. Reserves also change with exchange rates and the gold price. The data shows how large the shifts were and when they happened. Their link to WTO membership comes from the research cited, not from the series themselves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** David Autor, David Dorn and Gordon Hanson, "[The China Syndrome: Local Labor Market Effects of Import Competition in the United States](https://www.aeaweb.org/articles?id=10.1257/aer.103.6.2121){:target="_blank"}" (American Economic Review, 2013), on what the rise in imports from China did to US manufacturing regions. Justin Pierce and Peter Schott, "[The Surprisingly Swift Decline of US Manufacturing Employment](https://www.aeaweb.org/articles?id=10.1257/aer.20131578){:target="_blank"}" (American Economic Review, 2016), on the end of the yearly tariff vote. Kyle Handley and Nuno Limão, "[Policy Uncertainty, Trade, and Welfare: Theory and Evidence for China and the United States](https://www.aeaweb.org/articles?id=10.1257/aer.20141419){:target="_blank"}" (American Economic Review, 2017), on why certainty mattered more than the tariffs themselves.

{% include ft-charts-script.html %}

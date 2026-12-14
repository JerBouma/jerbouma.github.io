---
title: "China's WTO Entry: How Exports Rose to 36% of GDP"
seo_title: "China WTO Accession Economic Impact: Exports to 36% of GDP"
date: 2026-12-09 07:00:00 +0100
last_modified_at: 2026-12-14
permalink: /articles/china-wto-accession
excerpt: "China spent almost fifteen years getting into the World Trade Organization. Once it was in, its factories changed trade for everyone else."
description: "China's WTO accession and its economic impact: exports rose from 22% to 36% of GDP in five years, the surplus reached 10% of GDP and reserves $3.9 trillion."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the late 1990s a Chinese premier who wanted more competition at home tried to get his country into the club that sets the rules of world trade. The deal nearly fell apart twice."
cover:
  image: /assets/images/articles/china-wto-accession/cover.jpg
  alt: "A row of red dockside cranes along the Huangpu River in Shanghai, with high-rise buildings behind them in the haze."
  credit: "Cranes at the Port of Shanghai on the Huangpu River, October 2004, Tibor Végh, CC BY 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Port_of_Shanghai,_2004.jpg"
  position: "50% 45%"
  creator: "Tibor Végh"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

At the end of the 1990s China was an economy halfway through a rebuild. Along the southern coast, factories, many of them foreign-owned, were turning out toys, clothes and electronics for export. In the older industrial cities, state companies that had looked after their workers for life were being sold, merged or closed. Zhu Rongji, who became premier in 1998, pushed that through, and in his first four years [the state sector in the cities lost tens of millions of jobs](https://www.brookings.edu/articles/zhu-rongjis-promise){:target="_blank"}.

Zhu wanted one thing more, which was to get China into the World Trade Organization, the body that sets the rules for trade between countries. He said openly that the competition this would bring [was good for China's own economy](https://www.brookings.edu/articles/issues-in-chinas-wto-accession/){:target="_blank"}. This is the story of how China got in, and of what happened to its trade, and to its trading partners, once it had.

## A Deal Was Turned Down, Then Saved on the Last Day

In April 1999 Zhu flew to Washington with an offer to open up large parts of the Chinese economy. Bill Clinton, who feared that Congress and American business would not support the deal, [turned it down](https://www.cbsnews.com/news/china-inches-closer-to-wto){:target="_blank"}. A month later American planes bombed the Chinese embassy in Belgrade during the Kosovo war, by accident according to Washington, and China broke off the talks in anger. In Beijing, opponents called Zhu's offer a sellout, and [his position in the leadership was badly weakened](https://www.iatp.org/files/China_and_the_WTO_The_Politics_Behind_the_Agre.htm){:target="_blank"}.

It took until November before the American trade negotiator, Charlene Barshefsky, went to Beijing to try again. After six days of hard bargaining her team had given up and packed. By [one account](https://www.ebsco.com/research-starters/history/united-states-and-china-sign-trade-deal){:target="_blank"} she stopped at the trade ministry for a last call on the way to the airport, and found Zhu waiting there to close the deal.

Clinton now had to sell it at home. He called it "[the equivalent of a one-way street](https://www.govinfo.gov/content/pkg/PPP-2000-book1/html/PPP-2000-book1-doc-pg404.htm){:target="_blank"}", since China had to open its markets while the United States only had to keep things as they were. He also expected that a freer economy would lead the Chinese to ask for more say in how they were governed. China formally joined on 11 December 2001, with [some 900 pages of legal text](https://www.wto.org/english/news_e/pres01_e/pr243_e.htm){:target="_blank"} that committed it to lower tariffs and to let foreign companies in. Exports of China, Germany and the United States as a share of their GDP, which shows how much of what a country produces is sold abroad:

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

**Within five years, exports went from just over a fifth of China's economy to more than a third.**

That is close to Germany, a country that has lived off its exports for decades, and very unusual for an economy of China's size. The ratio came down again afterwards, although China sold more and more abroad, because the rest of its economy grew even faster. In 2025 exports were worth about a fifth of GDP, slightly less than in the year China joined.

## Factories Could Finally Plan Ahead

The odd thing about Clinton's one-way street is that he was right about the tariffs. The United States already charged China the same low rates as most other countries, and that did not change. What did change is that the low rates had been [granted for one year at a time](https://www.ebsco.com/research-starters/history/united-states-and-china-sign-trade-deal){:target="_blank"}, with an often bitter debate in Washington before each renewal. Without it, the tariffs would have jumped to a far higher level. From the first of January 2002 the low rates were [permanent](https://georgewbush-whitehouse.archives.gov/news/releases/2001/12/20011227-2.html){:target="_blank"}.

For someone about to build a factory, that makes a great difference. A production line takes years to earn back its cost, and nobody likes to build one for a market that could close next year. The economists Kyle Handley and Nuno Limão [estimate](https://www.aeaweb.org/articles?id=10.1257/aer.20141419){:target="_blank"} that taking away this threat explains over a third of the growth in China's exports to the United States in the first half of the 2000s. Exports in US dollars and, in the second tab, China's share of the exports of all countries:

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

**China's exports more than tripled in five years, and twelve years after joining it had passed both Germany and the United States.**

You could see it in Shenzhen, next to Hong Kong, a fishing village around 1980 that had grown into [a city of millions with miles of factories](https://www.pbs.org/wgbh/pages/frontline/shows/walmart/secrets/wmchina.html){:target="_blank"}. Walmart ran its worldwide buying from there. The people on the production lines had mostly come from the countryside, and by the middle of the decade the factories around the Pearl River [could not find enough of them](https://cecc.gov/publications/commission-analysis/low-wages-and-poor-working-conditions-result-in-migrant-labor){:target="_blank"}, mainly because the pay was so low.

American shoppers got cheaper goods, and American towns that made the same goods paid for it. David Autor, David Dorn and Gordon Hanson [looked at those places](https://www.aeaweb.org/articles?id=10.1257/aer.103.6.2121){:target="_blank"} and found more unemployment, lower wages and higher spending on disability and other benefits. They put about a quarter of the decline in American factory jobs between 1990 and 2007 down to imports from China.

China carried out many other reforms in these years, and it might have become a large exporter without the WTO as well. That membership sped things up is my reading, which the research supports for the trade with the United States.

## China Earned Far More Than It Spent

A country that sells so much can spend the money on goods from elsewhere. China did so only in part. The current account shows the difference, because it adds up what a country earns from the rest of the world and what it spends there. For China and the United States, as a percentage of GDP:

{% capture code_current_account %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2020-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["China", "United States"])
```
{% endcapture %}
{% include ft-chart.html id="wto-current-account" src="/assets/data/article-charts.json" label="Current account balance of China and the United States as a share of GDP, 1990 to 2020" code=code_current_account mcp="Using the Global Macro Database, what was the current account balance of China and the United States as a share of GDP in each year from 1990 to 2020?" %}

**By 2007 China's surplus was close to a tenth of its GDP.**

The United States was the mirror image, with a deficit that was at its largest in 2006. Ben Bernanke, who was then at the Federal Reserve and would soon lead it, gave a speech about this in 2005. Many people blamed the deficit on American overspending. He pointed at the other side, a "[global saving glut](https://www.federalreserve.gov/boarddocs/speeches/2005/200503102/){:target="_blank"}" in which countries such as China saved more than they invested at home and lent out the rest. In his view that also helped to explain why long-term interest rates were so low, and with them American mortgage rates.

Then came the financial crisis of 2008, and customers in the United States and Europe bought far less. By 2009 the surplus was less than half of what it had been two years earlier. In Shenzhen in January 2009 a reporter met [a woman who had lost her job at a DVD factory](https://www.csmonitor.com/World/Asia-Pacific/2009/0128/p04s01-woap.html){:target="_blank"} and was waiting for a train home, one of millions of migrant workers who were sent away. The government answered with an [enormous programme](https://webapps.ilo.org/public/libdoc/jobcrisis/download/g20_china_countrybrief.pdf){:target="_blank"} of railways, roads and housing, partly because it felt the country had come to rely too much on foreign customers.

## The Central Bank Bought Dollars to Hold the Yuan Down

A surplus like this tends to correct itself. Foreigners need yuan to pay for Chinese goods, the yuan becomes more expensive, and the goods with it. China did not let that happen. The central bank kept the yuan at practically the same rate to the dollar for years, and to do so it had to buy the dollars that came in. The total reserves of China and Japan and, in the second tab, the number of yuan per dollar:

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

**Between the end of 2001 and the end of 2014 China's reserves grew almost eighteenfold, to $3.9 trillion.**

That was far more than Japan, which had been the largest holder before, and a large part of it sat in American government bonds. So the Americans bought Chinese goods, and the Chinese central bank lent them the money back.

In Washington many politicians saw the cheap yuan as unfair, and in 2005 Congress was considering [a special tariff on Chinese imports](https://china.usc.edu/node/20719){:target="_blank"} if nothing changed. That July, China let go of the fixed rate and allowed the yuan to rise by about 2%. Senator Charles Schumer, one of the loudest critics, called it a welcome "[first baby step](https://www.dawn.com/news/148818/china-revalues-yuan-by-21pc-decade-old-peg-ends){:target="_blank"}". The yuan did keep climbing slowly in the years after, which you can see in the second tab as a falling line. The reserves went on growing even when the trade surplus had shrunk, since money also came in from foreign companies that built in China and from investors who bet on a stronger yuan.

## Then and Now: Vietnam Took the Same Road

Bac Ninh, just north of Hanoi, was known for its rice fields and its folk songs. Around 2008 [Samsung built a phone factory there](https://finance.yahoo.com/news/vietnamese-town-boomed-factories-left-061255551.html){:target="_blank"}, and it became one of the busiest industrial areas of Vietnam. The country had joined the WTO [in January 2007](https://www.wto.org/english/thewto_e/acc_e/a1_vietnam_e.htm){:target="_blank"}, five years after China. Exports as a share of GDP of both:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2020-12-31")

exports_to_gdp = economics.get_exports_to_gdp_ratio(countries=["Vietnam", "China"])
```
{% endcapture %}
{% include ft-chart.html id="wto-then-now" src="/assets/data/article-charts.json" label="Exports as a share of GDP of Vietnam and China, 1995 to 2020" code=code_then_now mcp="Using the Global Macro Database, what were the exports of Vietnam and China as a share of their GDP in each year from 1995 to 2020?" %}

**Twelve years after joining, Vietnam exported goods and services worth 85% of its GDP.**

That number looks almost impossible next to China's. It is so high because a phone assembled in Vietnam counts in full as an export, including the screens and chips that were imported to make it. China's ratio meanwhile went the other way, because it had become a large economy with its own customers.

To follow a country on this road, I would start with its exports to GDP and then look at the current account, which tells you whether it spends what it earns. If the surplus keeps growing while the currency hardly moves, the central bank is probably buying dollars, and China's experience shows that its trading partners will sooner or later complain.


### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for exports and the current account, 1990 to 2020, and exports to GDP, 1990 to 2025; the World Bank's World Development Indicators for total reserves, from the IMF's International Financial Statistics, 1995 to 2020; and the Bank for International Settlements' daily US dollar exchange rates, 1993 to 2015.

**How the series is built:** exports are goods and services sold abroad, in national currency or converted to current US dollars by the Global Macro Database, and divided by GDP for the ratio. The current account balance is a percentage of GDP. Reserves are the stock at the end of each year in current dollars, gold included. The exchange rate is yuan per US dollar, as reported by the People's Bank of China.

**What I did to it:** China's share of world exports is its dollar exports divided by the sum over every country in the database, about 215 to 220 a year. I left out Venezuela, whose dollar exports jump to over $5 trillion in 2017, a conversion error during its hyperinflation. Nothing else is adjusted.

**Limits:** all values are in dollars of the time, so the growth in dollars is larger than the growth in volume. Reserves also change with exchange rates and the gold price. The data shows how large the shifts were and when they happened. Their link to WTO membership comes from the research cited, not from the series themselves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** David Autor, David Dorn and Gordon Hanson, "[The China Syndrome: Local Labor Market Effects of Import Competition in the United States](https://www.aeaweb.org/articles?id=10.1257/aer.103.6.2121){:target="_blank"}" (American Economic Review, 2013), on what the rise in imports from China did to US manufacturing regions. Justin Pierce and Peter Schott, "[The Surprisingly Swift Decline of US Manufacturing Employment](https://www.aeaweb.org/articles?id=10.1257/aer.20131578){:target="_blank"}" (American Economic Review, 2016), on the end of the yearly tariff vote. Kyle Handley and Nuno Limão, "[Policy Uncertainty, Trade, and Welfare: Theory and Evidence for China and the United States](https://www.aeaweb.org/articles?id=10.1257/aer.20141419){:target="_blank"}" (American Economic Review, 2017), on why certainty mattered more than the tariffs themselves.

{% include ft-charts-script.html %}

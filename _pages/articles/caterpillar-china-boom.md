---
title: "Caterpillar and China's Boom: Nine Years Up, Four Years Down"
seo_title: "Caterpillar and China's Building Boom, 2003 to 2016"
date: 2034-02-28 15:00:00 +0100
last_modified_at: 2034-02-28
permalink: /articles/caterpillar-china-boom
excerpt: "China's building boom sent metal prices up and the world's miners shopping for trucks and shovels. Caterpillar's revenue nearly tripled from 2003 to 2012, then fell by about 40% in four years, and in 2016 it made its first loss since 1992."
description: "How China's building boom and the commodity supercycle drove Caterpillar's sales, the Bucyrus deal, the mining slump of 2013 to 2016, its margins and its shares."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Caterpillar's biggest gain from China's boom came through the miners who dug up what China built with. It made the largest deal in its history to sell them more, close to the top."
cover:
  image: /assets/images/articles/caterpillar-china-boom/cover.jpg
  alt: "Yellow haul trucks loaded with ore drive along a dusty road at the bottom of an open-pit copper mine, with a large excavator at work in the background."
  credit: "Trucks at the Bingham Canyon Mine, Utah, Hermann Luyken, 2012, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:2012.09.29.104651_Trucks_Bingham_Canyon_Mine_Utah.jpg"
  position: "50% 50%"
  creator: "Hermann Luyken"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In November 2010 Caterpillar agreed to buy Bucyrus International, a maker of giant mining shovels and draglines, for $92 a share in cash, about $7.6 billion. It was the largest deal in Caterpillar's history. Mining customers had been asking for a broader range of machines for years, the company said, and it wanted to be ready for "the robust long-term outlook for commodities driven by the trend of rapid growth in emerging markets."[^bucyrus] The emerging market that mattered most was China, which was building roads, railways, flats and power plants at a pace that needed ever more iron ore, coal and copper.

How much did China's building boom do for the world's largest maker of construction and mining machines, and what happened when it slowed? From 2003 to 2012 Caterpillar's revenue nearly tripled, to about $66 billion. Then mining companies stopped buying, revenue fell by about 40% in four years, and in 2016 Caterpillar made its first loss since 1992. The figures are Caterpillar's accounts and share price from 2000 to 2025 and the World Bank's monthly metal prices.

## China Built, the Miners Dug

Caterpillar's link to China ran mostly through other companies. Chinese steel mills needed iron ore and coal, Chinese power lines and buildings needed copper, and the mines that supplied them, in Australia, Brazil, Chile and Indonesia, needed trucks the size of a house to move the rock. When China's economy slowed with the rest of the world in late 2008, Beijing answered with a stimulus of 4 trillion yuan, about $586 billion, of which close to three quarters went to infrastructure.[^stimulus] Metal prices showed what that did to demand:

{% capture code_metals %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

metals = economics.get_commodity_prices(commodity=["Iron ore cfr spot", "Copper"])

# each metal = 100 at its average price of 2003
rebased = metals / metals.loc["2003-01":"2003-12"].mean() * 100
```
{% endcapture %}
{% include ft-chart.html id="cch-metals" src="/assets/data/article-charts.json" label="Prices of iron ore and copper, 2003 average = 100, 2000 to 2016 and 2000 to 2025" code=code_metals mcp="What were the World Bank's monthly prices of iron ore (cfr spot) and copper from January 2000 to December 2025, rebased to 100 at their average of 2003?" %}

**By early 2011 iron ore cost almost six times its average of 2003, and copper five and a half times.** Both had dropped hard in the financial crisis and were back near their highs within two years. High prices meant fat profits for miners, and miners spent them on new pits and on machines to dig them.

That is the chain I would draw: Chinese building, then metal prices, then the miners' spending, then Caterpillar. The data shows that the timing lines up, but not how much of each step was China.

## Sales Nearly Tripled

For Caterpillar this meant nine years of growth with one sharp break. Revenue more than doubled from 2003 to 2008. The financial crisis cut it by more than a third in 2009, when builders in the United States and Europe stopped buying almost overnight. The miners came back within a year:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CAT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()
segments = toolkit.get_revenue_product_segmentation()

revenue = income.loc["Revenue", "2000":"2025"]
mining = segments.loc["Resource Industries", "2011":"2016"]
```
{% endcapture %}
{% include ft-chart.html id="cch-revenue" src="/assets/data/article-charts.json" label="Revenue of Caterpillar, 2000 to 2016 and 2000 to 2025, and sales of its mining segment, 2011 to 2016" code=code_revenue mcp="What was the yearly revenue of Caterpillar (CAT) from 2000 to 2025, and the revenue of its Resource Industries segment from 2011 to 2016?" %}

**In 2012 Caterpillar's revenue reached about $66 billion, nearly three times its level of 2003.** Bucyrus, bought in the summer of 2011, added to it, and in 2012 the mining segment alone sold about $21 billion of machines, a third of the company's revenue.

Then the miners stopped. Metal prices turned down after early 2011, and by 2013 mining customers in every region were cutting their capital spending, while Caterpillar's dealers sold machines from their own stock instead of ordering new ones.[^tenk13] By 2016 the mining segment sold less than $6 billion, more than two thirds less than in 2012, and Caterpillar's revenue had fallen four years in a row, to about $39 billion.

The timing of the deal showed in the accounts as well. In 2016 Caterpillar wrote off $595 million of goodwill in its mining business, which meant that the businesses it had bought there were worth less than it had paid for them.[^tenk16]

## Fewer Sales, Same Costs

A machine maker keeps the factories, engineers and sales staff it built up for the boom when the orders stop. That is where the profit went:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CAT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()

revenue = income.loc["Revenue", "2000":"2025"]
gross_margin = income.loc["Gross Profit", "2000":"2025"] / revenue
operating_margin = income.loc["Operating Income", "2000":"2025"] / revenue
net_income = income.loc["Net Income", "2000":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="cch-margins" src="/assets/data/article-charts.json" label="Gross and operating margin and net income of Caterpillar, 2000 to 2016, and margins 2000 to 2025" code=code_margins mcp="What were the gross margin, operating margin and net income of Caterpillar (CAT) in each year from 2000 to 2025?" %}

**From 2012 to 2016 Caterpillar's operating margin fell from 13% to about 3%, while the gross margin hardly moved.** The operating margin is what is left of revenue after the cost of the machines and after research, selling and administrative costs. On each machine it sold, Caterpillar still kept about a quarter of the price after the cost of making it. What it lost was volume: research, selling and overheads stayed while revenue fell, so they ate up a growing share of what was left. Net income went from almost $6 billion in 2012 to a small loss in 2016, the first yearly loss since 1992.

There was also a costly mistake in China itself. In mid-2012 Caterpillar bought ERA Mining Machinery, whose Siwei business made roof supports for underground coal mines in China. Within months it found what it called "deliberate, multi-year, coordinated accounting misconduct" at Siwei, and in January 2013 it wrote off about $580 million.[^siwei] In September 2015 it announced the cuts that the falling sales made necessary: 4,000 to 5,000 office and management jobs by the end of 2016, possibly more than 10,000 jobs in all, and the closing of factories through 2018.[^cuts]

In 2025 Caterpillar's revenue was just above its record of 2023, and its operating margin, about 16%, was higher than in any year of the boom. From 2020 to 2024 all three of its businesses grew, the one that makes engines and turbines the most and mining machines the least.

## The Shares Turned First

The stock market saw both turns before the accounts did. Investors bid Caterpillar's shares up through the boom and sold them before the sales fell:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CAT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2002-12-31", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# Caterpillar and the S&P 500 = 100 at the close of 31 December 2002
rebased = close / close.loc["2002-12-31"] * 100
to_2016 = rebased.loc[:"2016-12-30"]
```
{% endcapture %}
{% include ft-chart.html id="cch-price" src="/assets/data/article-charts.json" label="Share price of Caterpillar against the S&P 500, 31 December 2002 set to 100, 2003 to 2016 and 2003 to 2025" code=code_price mcp="What were the daily closing prices of Caterpillar (CAT) and the S&P 500 (^GSPC) from 31 December 2002 to 31 December 2025, rebased to 100 on 31 December 2002?" %}

**From the end of 2002 to its peak in February 2012, Caterpillar's share price climbed to about five times its starting level, while the S&P 500 rose by about half.** The peak came a year after metal prices turned, with revenue still on its way to the record of 2012. From there the shares lost half their value by January 2016, the month copper reached its low and a month after iron ore did.

By the end of 2016, with the company about to report its loss, the shares had already risen by more than half from that low, and metal prices were rising again. My reading is that investors looked past the worst year in the accounts to the moment the miners would have to replace their worn-out trucks. At the end of December 2025 a Caterpillar share cost about six times its price at the end of 2016, while the S&P 500 roughly tripled, both without dividends.

## Then and Now: Sany and China's Property Slump

China's own machine makers went through the same cycle a decade later, closer to home. Sany Heavy Industry, from Changsha, makes excavators, cranes and concrete pumps, and led the Chinese market in many of them as the country built new cities, roads and railways in the late 2010s.[^sany] In 2021 the property boom broke: developers ran out of money, and Evergrande, the most indebted of them, defaulted at the end of that year. Building sites went quiet, and by 2022 the demand for construction machines had dried up.[^caixin] Sany's profit started to fall before its revenue did:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["600031.SS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", convert_currency=False)

# in yuan, calendar years
income = toolkit.get_income_statement()
revenue = income.loc["Revenue", "2015":"2025"]
net_income = income.loc["Net Income", "2015":"2025"]

close = toolkit.get_historical_data()["Close"].loc["2016-01-04":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="cch-then-now" src="/assets/data/article-charts.json" label="Revenue and net income of Sany Heavy Industry, 2015 to 2025, and its share price, 2016 to 2025" code=code_then_now mcp="What were the yearly revenue and net income of Sany Heavy Industry (600031.SS) from 2015 to 2025 in yuan, and its daily closing prices from January 2016 to 31 December 2025?" %}

**Sany's net income fell by more than two thirds from 2020 to 2022, and its shares lost about three quarters of their value from their peak in February 2021 to the end of 2023.** Revenue, which in 2021 was more than four times that of 2016, then fell by about 30% in two years. As with Caterpillar, the costs stayed when the sales went, so profit fell much faster than revenue.

Sany turned abroad, and by 2022 overseas sales were close to half of its revenue. In 2025 revenue was still below its peak, and net income a little more than half of what it was in 2020.

Both companies sold machines that customers buy only when they expect years of demand, and stop buying as soon as they no longer do. For a machine maker like this I would watch the capital spending plans of its customers, the prices of what they dig or build, and the stock its dealers hold. Those turn first, and the machine maker's sales follow a year or two later.

[^bucyrus]: [Caterpillar, "Caterpillar to Acquire Bucyrus", press release of 15 November 2010 (Form 8-K, exhibit 99.1)](https://www.sec.gov/Archives/edgar/data/18230/000001823010000534/ex99-1.htm){:target="_blank"}
[^stimulus]: [Australian Treasury, "Chinese macroeconomic management through the crisis and beyond", chapter 4: China's stimulus package](https://treasury.gov.au/publication/chinese-macroeconomic-management-through-the-crisis-and-beyond/2011-01-chinese-macroeconomic-management-through-the-crisis-and-beyond/4-chinas-stimulus-package){:target="_blank"}
[^tenk16]: [Caterpillar, Form 10-K for the year ended 31 December 2016](https://www.sec.gov/Archives/edgar/data/0000018230/000001823017000041/cat_10-kx12312016.htm){:target="_blank"}
[^tenk13]: [Caterpillar, Form 10-K for the year ended 31 December 2013](https://www.sec.gov/Archives/edgar/data/0000018230/000001823014000058/final10k2013pdfwithexhibits.pdf){:target="_blank"}
[^siwei]: [Caterpillar, press release of 18 January 2013 on ERA Mining Machinery and Siwei (Form 8-K, exhibit 99.1)](https://www.sec.gov/Archives/edgar/data/0000018230/000001823013000041/pressrelease_ex9911.htm){:target="_blank"}
[^cuts]: [Caterpillar, Form 8-K on restructuring and cost reduction, September 2015](https://www.sec.gov/Archives/edgar/data/0000018230/000001823015000301/caterpillarform8k_septembe.htm){:target="_blank"}
[^caixin]: [Caixin Global, "Sany Profit Falls 73.85% as Demand for Construction Gear Dries Up", 1 September 2022](https://www.caixinglobal.com/2022-09-01/sany-profit-falls-7385-as-demand-for-construction-gear-dries-up-101933951.html){:target="_blank"}
[^sany]: [Sany Heavy Industry, "Sany Heavy Industry Reports Fiscal Year 2022 Financial Results", PR Newswire, April 2023](https://www.prnewswire.com/news-releases/sany-heavy-industry-reports-fiscal-year-2022-financial-results-overseas-sales-totaled-rmb-36-571-billion-up-47-yoy-301792797.html){:target="_blank"}

### Data and method

**Source:** Caterpillar's (CAT) yearly income statements for 2000 to 2025 and the revenue of its Resource Industries segment for 2011 to 2016; Sany Heavy Industry's (600031.SS) income statements for 2015 to 2025; and daily closing prices of Caterpillar and the S&P 500 (^GSPC) from 31 December 2002 to 31 December 2025 and of Sany from January 2016 to December 2025; all from FinancialModelingPrep. Monthly prices of iron ore and copper for 2000 to 2025 come from the World Bank's Commodity Price Data (The Pink Sheet). The events follow the sources above and Caterpillar's annual reports.

**How the series is built:** Caterpillar's figures are calendar years as reported, including its financing arm. In 2016 it changed how it books pension costs and restated 2012 to 2015, so the years from 2012 include pension gains and losses in the year they arose and the years before do not. Resource Industries is the mining segment; 2011 and 2012 are as first reported, and 2013 to 2016 as recast after Caterpillar moved forestry, paving and other products out of it in 2014. Sany's figures are in yuan. Share prices are adjusted for splits and leave out dividends; the S&P 500 is a price index.

**What I did to it:** the metal prices are set to 100 at their average of 2003 ($32.0 a dry metric ton unit for iron ore and $1,779 a ton for copper); in February 2011 iron ore stood at 585 and copper at 555. Margins are a share of revenue. Revenue was $22.8 billion in 2003, $51.3 billion in 2008, $65.9 billion in 2012, $38.5 billion in 2016 and $67.6 billion in 2025; the operating margin was 13.0% in 2012, 3.0% in 2016 and 16.5% in 2025 and the gross margin between 25.1% and 27.4% from 2012 to 2016. With 31 December 2002 as 100, Caterpillar's highest close was 508.3 on 23 February 2012 ($116.20) and its lowest after it 253.3 on 25 January 2016 ($57.91); at the end of 2016 it stood at 405.7 and the S&P 500 at 254.5, at the end of 2025 at 2,506.0 and 778.1. Sany's highest close was 47.93 yuan on 10 February 2021 and its lowest after it 12.70 on 18 December 2023. The long price charts show the last close of each week.

**Limits:** the accounts don't show Caterpillar's sales by country, so the link to China runs through metal prices and the miners, which is my reading of the timing, not a measured share. Operating income follows the data provider's standard layout: for 2016 it gives $1.2 billion, where Caterpillar reported an operating profit of $498 million, so the 2016 operating margin is about 1% as reported. Part of the fall in mining sales from 2012 to 2013 is the change in what the segment covers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Caterpillar's [Form 10-K for 2016](https://www.sec.gov/Archives/edgar/data/0000018230/000001823017000041/cat_10-kx12312016.htm){:target="_blank"}, which describes the mining downturn and the restructuring from the inside; and the Australian Treasury's [paper on China's macroeconomic management through the crisis](https://treasury.gov.au/publication/chinese-macroeconomic-management-through-the-crisis-and-beyond/2011-01-chinese-macroeconomic-management-through-the-crisis-and-beyond/4-chinas-stimulus-package){:target="_blank"}, on what the 2008 stimulus was spent on.

{% include ft-charts-script.html %}

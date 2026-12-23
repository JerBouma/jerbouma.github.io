---
title: "Sony's Lost Decade: Its Shares Fell 95% From the 2000 Peak"
seo_title: "Sony's Lost Decade: Electronics Losses and the Comeback"
date: 2029-07-17 15:00:00 +0200
last_modified_at: 2028-05-30
permalink: /articles/sony-lost-decades
excerpt: "Between March 2000 and December 2012 Sony's shares lost 95% of their value while its sales hardly moved. The electronics business lost money for a decade, and the recovery came from games, music and image sensors."
description: "Sony's decline after 2000: flat sales, six losses in seven years, a 95% fall in the share price to 2012, and how games and image sensors brought the profits back."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "By the 1990s Sony had given the world the Walkman and the Trinitron television, and the PlayStation followed. Then it spent the better part of fifteen years selling as much as ever and earning almost nothing on it."
cover:
  image: /assets/images/articles/sony-lost-decades/cover.jpg
  alt: "Camera image sensors on clear stands at a trade fair, the one in focus with a pink sensor surface in a dark metal frame, a circuit board blurred behind it."
  credit: "Sony α7R full-frame sensor, photo by 456 Photo, February 2014, CC BY 2.0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Sony_%CE%B17R_sensor.jpg"
  position: "50% 50%"
  creator: "456 Photo"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On Thursday 24 April 2003 Sony reported its results for the year to March and said profits in the new year would be far lower than investors had expected. The next morning nobody in Tokyo wanted to buy the shares. They fell by the most the exchange allowed in a day, did the same on the Monday after, and pulled the whole Japanese market down to its lowest level in twenty years.[^shock] The newspapers called it the Sony shock.

How did the company that made the Walkman and the PlayStation lose almost all of its stock market value? Sony kept selling as much as before, but it earned less and less on it, mostly in televisions and other consumer electronics, where cheaper rivals caught up and prices fell year after year. It took two changes of leadership, the sale of whole businesses and a turn towards games, music and image sensors before the profits came back. The figures here are Sony's accounts from 1996, its share price in Tokyo from 1995 and the Nikkei 225 index.

## Sales Held Up, the Profit Did Not

Sony went into the new century as Japan's best-known brand. Under Nobuyuki Idei, who ran the company from 1995, it wanted to join its electronics with its films, music and games, so that a Sony television, a Sony computer and a PlayStation would all play Sony's films, music and games. That plan needed the electronics to keep earning, and they didn't. Televisions moved from heavy tubes to flat panels, a technology in which Samsung and Sharp were ahead, and once every maker could buy the same panels, prices fell by a large part every year.

Revenue, the money Sony took in from everything it sold, grew in the late 1990s and then barely moved for well over a decade:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["6758.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T

# label each fiscal year by the year in which it ends (31 March)
income.index = [str(int(str(year)) + 1) for year in income.index]

# revenue in trillions of yen per fiscal year
revenue = income["Revenue"] / 1e12
revenue = revenue.loc["1996":"2014"]
```
{% endcapture %}
{% include ft-chart.html id="sny-revenue" src="/assets/data/article-charts.json" label="Revenue of Sony in trillions of yen per fiscal year to 31 March, 1996 to 2014" code=code_revenue mcp="What were the revenue, operating income and net income of Sony (6758.T) in each fiscal year from 1995 to 2024?" %}

**From 2001 to 2014 Sony's revenue stayed around ¥7.5 trillion a year, while the profit on it almost disappeared.** In most of those years less than 3 yen of every 100 in sales was left as operating profit, what remains after the cost of making and selling the products and running the company. In the late 1990s it had been more than twice that. A company of this size can live on thin margins for a while, but it leaves no room for a bad year, and the 2000s had several.

## The Shares Lost 95% in Twelve Years

The share price had already turned before the Sony shock. Sony peaked on 1 March 2000, at the top of the dot-com boom, when investors valued it as a technology company with a games console and a film studio attached. By the end of 2002 more than two thirds of that value was gone, and April 2003 took a large part of what was left.

In March 2005 Sony named Howard Stringer, the head of its American business and a former president of CBS News, as its first chief executive who was not Japanese.[^stringer] He cut jobs and closed factories, but the timing was against him. The PlayStation 3 came out at the end of 2006 and cost far more to build than Sony charged for it, and in 2008 the financial crisis hit demand while a strong yen cut what Sony's sales abroad were worth at home:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Sony and the Nikkei 225 in Tokyo, fetched one year at a time
parts = []
for year in range(1995, 2026):
    daily = Toolkit(["6758.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{year}-12-31", benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(daily.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 30 December 1999, the last close of 1999, set to 100
price = close / close.loc["1999-12-30"] * 100
```
{% endcapture %}
{% include ft-chart.html id="sny-price" src="/assets/data/article-charts.json" label="Daily closing price of Sony and the Nikkei 225 in Tokyo with 30 December 1999 set to 100, 1995 to 2014 and 1995 to 2025" code=code_price mcp="What were the closing prices of Sony (6758.T) and the Nikkei 225 (^N225) on 30 December 1999, 1 March 2000, 5 December 2012 and 30 December 2025?" %}

**At its low in December 2012 Sony's share price was 95% below its peak of March 2000.** The Japanese market as a whole had halved over the same years, so most of the fall was Sony's own. Investors had stopped paying for the idea of a company that joined devices and content, and were valuing it on what it earned, which was very little.

## Six Losses in Seven Years

The accounts show where the money went. Sony's fiscal year ends on 31 March, so the year to March 2009 is the one in which the crisis hit:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["6758.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T

# label each fiscal year by the year in which it ends (31 March)
income.index = [str(int(str(year)) + 1) for year in income.index]

# net income in trillions of yen per fiscal year
net_income = income["Net Income"] / 1e12
net_income = net_income.loc["1996":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="sny-profit" src="/assets/data/article-charts.json" label="Net income of Sony in trillions of yen per fiscal year to 31 March, 1996 to 2014 and 1996 to 2025" code=code_profit mcp="What was the net income of Sony (6758.T) in each fiscal year from 1995 to 2024?" %}

**Sony lost money in six of the seven fiscal years from the one ending in March 2009 to the one ending in March 2015, about ¥1.1 trillion in total.** The worst was the year to March 2012, with a loss of ¥457 billion, the largest in its history.[^loss] Part of that loss was an accounting charge for tax credits that Sony no longer expected to use. But by then the television business alone had also lost money for eight years in a row.

In February 2012 Sony named Kazuo Hirai, who had run the PlayStation business, to take over from Stringer that April.[^hirai] Hirai did what his predecessors had not: he gave up on being everywhere in consumer electronics. In February 2014 Sony agreed to sell its VAIO personal computers to an investment fund and to put its loss-making televisions into a separate company, where they had to pay for themselves.[^vaio] What it kept was what earned money: the PlayStation, music, films, financial services and image sensors, the chips that capture the picture in a large share of the world's smartphone cameras.

In the year to March 2025 Sony earned a net profit of ¥1.14 trillion, the most in its history. Its shares first climbed back above their level of the end of 1999 in January 2022, and on 30 December 2025 they closed about a third above it, after a record high that November. The Nikkei 225 had risen more than two and a half times over those 26 years, so a shareholder who bought Sony at the end of 1999 still did far worse than the market.

## Then and Now: Sharp After Foxconn Bought It

Sharp, Sony's rival in flat-panel televisions, was squeezed by the same falling prices a few years later and came out of it differently. It had borrowed heavily to build one of the largest panel factories in the world, in Sakai near Osaka, just as panel prices fell, and in the two years to March 2013 it lost more than ¥900 billion. Its banks rescued it in 2015, and in 2016 it sold two thirds of itself to Hon Hai Precision, the Taiwanese company better known as Foxconn, which assembles iPhones. Foxconn paid about ¥389 billion and took control in August 2016.[^sharp] Its new boss cut costs hard:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Sharp and the Nikkei 225 in Tokyo, fetched one year at a time
parts = []
for year in range(2015, 2020):
    daily = Toolkit(["6753.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{year}-12-31", benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(daily.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 1 April 2016, the last close before the deal with Foxconn was signed, set to 100
price = close / close.loc["2016-04-01"] * 100

# net income in billions of yen per fiscal year, labelled by the year in which it ends (31 March)
toolkit = Toolkit(["6753.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = toolkit.get_income_statement().T
income.index = [str(int(str(year)) + 1) for year in income.index]
net_income = income["Net Income"].loc["2012":"2020"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="sny-then-now" src="/assets/data/article-charts.json" label="Daily closing price of Sharp and the Nikkei 225 with 1 April 2016 set to 100, January 2015 to December 2019, and Sharp's net income per fiscal year to March 2012 to 2020" code=code_then_now mcp="What were the closing prices of Sharp (6753.T) and the Nikkei 225 (^N225) on 1 April 2016, 4 April 2017 and 30 December 2019, and what was the net income of Sharp in each fiscal year from 2011 to 2019?" %}

**Sharp was back in profit in the year to March 2018, and its shares had quadrupled within a year of the deal.** In December 2017 it returned to the first section of the Tokyo exchange. Cutting costs fixed Sharp's accounts much faster than the slow sale of businesses had fixed Sony's. Sharp still made panels and televisions, the business that had sunk it, and by the end of 2018 the shares had fallen back below their level before the deal. At the end of 2019 they were about a third above it, behind the Nikkei.

Sony recovered once it stopped making the products that lost money and put its weight behind the ones that earned it. Sharp's owner fixed the costs and kept the business, and in the year to March 2023 Sharp lost money again. In a company like this I would watch the profit margin more closely than the size of its sales, and whether the business that keeps losing money is being fixed or left behind.

[^shock]: [The Irish Times, "Sony shares fall on weak profits shock", 25 April 2003](https://www.irishtimes.com/news/sony-shares-fall-on-weak-profits-shock-1.473943){:target="_blank"}
[^stringer]: [NPR, "Sony names new non-Japanese CEO", 7 March 2005](https://www.npr.org/2005/03/07/4524896/sony-names-new-non-japanese-ceo){:target="_blank"}
[^loss]: [Engadget, "Sony's final 2011 report shows a record net loss, optimism for 2012", 10 May 2012](https://www.engadget.com/2012-05-10-sony-fy-2011-results.html){:target="_blank"}
[^hirai]: [Sony, current report on Form 6-K on the appointment of Kazuo Hirai, 1 February 2012 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000313838/000115752312000406/a50153106.htm){:target="_blank"}
[^vaio]: [PCWorld, "Sony sheds Vaio PC business, turns TV unit into subsidiary", 6 February 2014](https://www.pcworld.com/article/2095180/sony-sheds-vaio-pc-business-turns-tv-unit-into-subsidiary.html){:target="_blank"}
[^sharp]: [The Irish Times, "Foxconn completes €3.4bn takeover of Sharp", 12 August 2016](https://www.irishtimes.com/business/technology/foxconn-completes-3-4bn-takeover-of-sharp-1.2754336){:target="_blank"}

### Data and method

**Source:** the daily share prices of Sony (ticker 6758.T), Sharp (6753.T) and the Nikkei 225 (^N225) in Tokyo, and the annual accounts of Sony from the fiscal year to March 1996 and Sharp from the year to March 2012, are from FinancialModelingPrep. The Sony shock follows the Irish Times of 25 April 2003, Stringer's appointment NPR of 7 March 2005, Hirai's appointment Sony's filing of 1 February 2012, the record loss Sony's results of 10 May 2012 as reported by Engadget, the sale of VAIO and the television split Sony's announcement of 6 February 2014, and the Foxconn deal the Irish Times of 12 August 2016.

**How the series is built:** both companies' fiscal years end on 31 March, and every year is labelled here by the year in which it ends (the Finance Toolkit labels it by the year in which it starts, so the code adds one). Revenue is sales and operating revenue of the whole group, operating margin is operating income as a share of revenue, and net income is the profit attributable to shareholders. Prices are in yen and adjusted for share splits and Sharp's one-for-ten consolidation of October 2016. They leave out dividends and the Sony Financial Group shares that Sony handed to its shareholders in September 2025. The Nikkei 225 is a price index.

**What I did to it:** Sony's prices are set to 100 on 30 December 1999 and Sharp's on 1 April 2016, the last close before its deal with Foxconn was signed. Sony peaked at 107.6 on 1 March 2000 and fell to 5.2 on 5 December 2012 (the Nikkei was at 50.0). It closed at 132.8 on 30 December 2025, against 265.9 for the Nikkei, after a high of 155.1 on 14 November 2025. Revenue averaged ¥7.47 trillion a year from the year to March 2001 to the year to March 2014, and the operating margin was below 3% in ten of those fourteen years, against 5.1% to 7.7% from 1996 to 1999. Net income summed to a loss of ¥1.07 trillion over the years to March 2009 to 2015, with a loss of ¥456.7 billion in the year to March 2012, and ¥1,141.6 billion of profit in the year to March 2025. Sharp lost ¥376.1 billion and ¥545.3 billion in the years to March 2012 and 2013, earned ¥70.2 billion in the year to March 2018 and lost ¥260.8 billion in the year to March 2023. Its shares stood at 398.4 on 4 April 2017, 88.2 at the end of 2018 and 134.8 on 30 December 2019 (the Nikkei at 146.4).

**Limits:** the accounts used here do not split revenue and profit by business for these years in a way that can be compared from one year to the next, so the losses of the television and electronics business come from Sony's own statements and the press, not from the data. Revenue from the year to March 2025 on leaves out the financial services business that Sony listed separately in 2025, so the revenue chart stops at 2014. Price lines leave out dividends, which understates what a shareholder earned on both sides of the comparison.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Sony, "[Sony names Kazuo Hirai as President and CEO; Sir Howard Stringer to become Chairman of the Board of Directors](https://www.sec.gov/Archives/edgar/data/0000313838/000115752312000406/a50153106.htm){:target="_blank"}" (2012), the filing on Hirai's appointment. PCWorld, "[Sony sheds Vaio PC business, turns TV unit into subsidiary](https://www.pcworld.com/article/2095180/sony-sheds-vaio-pc-business-turns-tv-unit-into-subsidiary.html){:target="_blank"}" (2014), on the restructuring that ended the long losses.

{% include ft-charts-script.html %}

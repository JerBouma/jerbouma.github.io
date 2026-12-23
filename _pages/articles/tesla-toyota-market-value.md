---
title: "Tesla Passes Toyota: Worth More on a Twentieth of the Cars"
seo_title: "Tesla vs Toyota Market Cap: When Tesla Became Worth More"
date: 2032-07-13 15:00:00 +0200
last_modified_at: 2033-03-08
permalink: /articles/tesla-toyota-market-value
excerpt: "In the summer of 2020 Tesla became worth more than Toyota while delivering half a million cars against Toyota's 9.5 million. By the end of 2025 it was worth five times as much."
description: "How Tesla's market value passed Toyota's in 2020: revenue, price to sales, net income and the market values of both to 2025, with Rivian against Ford and GM."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Ten years earlier Toyota had bought a small stake in Tesla and helped it to a factory. In 2020 the stock market decided the younger company was worth more."
cover:
  image: /assets/images/articles/tesla-toyota-market-value/cover.jpg
  alt: "Unpainted car bodies hang from an overhead line of white steel frames above a bright factory floor with red machines."
  credit: "Car bodies on the line at the Fremont factory, the former NUMMI plant, photo by Maurizio Pesce, October 2011, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Tesla_Factory,_Fremont_(CA,_USA)_(8763129679).jpg"
  position: "50% 50%"
  creator: "Maurizio Pesce"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 1 July 2020 Tesla's shares rose in the first hour of trading in New York, and the maker of electric cars became the most valuable carmaker in the world. It passed Toyota, which had held that place for years and was one of the most profitable carmakers.[^fortune] Tesla delivered about half a million cars that year,[^deliveries] and the Toyota group sold about 9.5 million, close to twenty times as many.[^toyota]

How could a company that made a twentieth of the cars be worth more? Investors were paying for the cars they expected Tesla to sell in later years, so they paid far more for each dollar of its sales than for each dollar of Toyota's. That is worth understanding, because a market value built on expected growth reacts very differently to bad news than one built on profits already made. The figures are the accounts of both companies from 2015 to 2025 and their daily share prices from 2019 to the end of 2025.

## Toyota Once Owned Part of Tesla

The two companies knew each other well. In May 2010, a month before Tesla went public, Toyota agreed to buy $50 million of its shares, and Tesla bought the car factory in Fremont, California, where Toyota and General Motors had built cars together for a quarter of a century until it closed that spring.[^nummi] Tesla went on to build its cars there. Next to that, the two worked together on an electric version of the RAV4, but the partnership faded, and Toyota sold the last of its Tesla shares in 2016.[^sold]

In the middle of 2019 Tesla still looked like a company in trouble. It was losing money, its shares had fallen to their lowest in years and it was worth less than a fifth of Toyota. Then it reported a profit in each of the last two quarters of 2019, opened a factory in Shanghai, and stayed profitable in the spring of 2020, when the pandemic closed its American factory for weeks. Its shares took off:

{% capture code_value %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TSLA", "TM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-06-01", end_date="2025-12-31", quarterly=True, benchmark_ticker=None)

# closing price times the average shares outstanding of the latest quarter, in billions of dollars
market_value = toolkit.ratios.get_market_cap(show_daily=True, diluted=False) / 1e9
market_value = market_value.loc["2019-01-02":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="tvt-value" src="/assets/data/article-charts.json" label="Market value of Tesla and Toyota in billions of dollars, 2019 to 2025" code=code_value mcp="What was the daily market capitalisation of Tesla (TSLA) and Toyota (TM), using quarterly shares outstanding and not diluted, from 2 January 2019 to 31 December 2025?" %}

**In little more than a year Tesla went from being worth less than a fifth of Toyota to being worth more than Toyota.** At the end of 2020, after it had joined the S&P 500 in December, it was worth about three times as much. From late 2021 to the end of 2022 Tesla's shares lost about two thirds of their value, as interest rates rose and investors stopped paying as much for growth. They later recovered. On 31 December 2025 Tesla was worth about $1.45 trillion and Toyota about $280 billion: five times as much for Tesla.

## Tesla Sold a Tenth as Much

Market value shows what investors expected, and the accounts show what the two companies actually sold. In 2019, the last full year before Tesla passed Toyota, its revenue was about a tenth of Toyota's:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TSLA", "TM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker=None)

income_statement = toolkit.get_income_statement()

# revenue in billions of dollars; Toyota's year from April is shown under the year it starts
revenue = income_statement.xs("Revenue", level=1).astype(float) / 1e9
revenue = revenue.loc[:, "2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="tvt-revenue" src="/assets/data/article-charts.json" label="Revenue of Tesla and Toyota in billions of dollars, 2015 to 2025" code=code_revenue mcp="What was the yearly revenue of Tesla (TSLA) and Toyota (TM) from 2015 to 2025, in dollars, from FinancialModelingPrep?" %}

**Between 2019 and 2023 Tesla's revenue grew to about four times its size, nearly $100 billion, while Toyota's rose by little more than a tenth in dollars.** In yen Toyota's revenue grew by about half, but the yen lost much of its value against the dollar from 2022. The Model Y and new factories in Shanghai, Berlin and Texas turned Tesla into a large carmaker in its own right. Even so, at its best Tesla's revenue was only about a third of Toyota's. It stalled in 2024 and fell in 2025, as cheaper electric cars from China and Tesla's own price cuts ate into it. Toyota, which kept selling hybrids next to petrol cars, had its highest revenue yet in the year from April 2024.

## Investors Paid for the Cars Still to Come

One way to measure the gap between value and sales is the price-to-sales ratio, which divides a company's market value by a year's revenue. At 1, investors pay one dollar for each dollar the company sells in a year, and at 10 they pay ten dollars. For Toyota it stayed close to 1. For Tesla it jumped in 2020:

{% capture code_sales %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TSLA", "TM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker=None)

# market value divided by revenue, at the end of each financial year
price_to_sales = toolkit.ratios.get_price_to_sales_ratio()
price_to_sales = price_to_sales.loc[:, "2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="tvt-sales" src="/assets/data/article-charts.json" label="Price-to-sales ratio of Tesla and Toyota, 2015 to 2025" code=code_sales mcp="What was the yearly price-to-sales ratio of Tesla (TSLA) and Toyota (TM) from 2015 to 2025?" %}

**At the end of 2020 investors paid about 24 dollars for each dollar of Tesla's yearly sales, against less than 1 dollar for Toyota's.** By the end of that year Tesla's market value was about nine times what it had been at the start, while its sales had grown by about a quarter. Almost all of the rise was investors paying more for the same sales, which only makes sense if they expected those sales, and the profits on them, to be many times larger in the future.

The ratio is also why Tesla's value could swing so much. The value of a carmaker priced at one times its sales moves with what it earns from one year to the next. The value of one priced at 24 times its sales depends on what investors believe about the next ten years. A change in that belief, or in interest rates, moves the price far more than any single year's results. At the end of 2025 Tesla's ratio was back at about 17.

## The Profits Came, Then Shrank

Did the profits follow? For a few years they did. Tesla's first full year of profit was 2020, helped by the regulatory credits that other carmakers paid it, as told in [Tesla's first profitable year](/articles/tesla-first-profitable-year). After that the cars made money without that help:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TSLA", "TM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker=None)

income_statement = toolkit.get_income_statement()

# net income in billions of dollars; Toyota's year from April is shown under the year it starts
net_income = income_statement.xs("Net Income", level=1).astype(float) / 1e9
net_income = net_income.loc[:, "2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="tvt-profit" src="/assets/data/article-charts.json" label="Net income of Tesla and Toyota in billions of dollars, 2015 to 2025" code=code_profit mcp="What was the yearly net income of Tesla (TSLA) and Toyota (TM) from 2015 to 2025, in dollars, from FinancialModelingPrep?" %}

**Leaving out a one-off tax gain in 2023, Tesla's profit peaked in 2022 and shrank to less than a third of that by 2025.** The reported profit of 2023 looks higher than that of 2022, but more than a third of it was the tax gain.[^tax] The price cuts that Tesla made from 2023 to keep its cars selling left it with less profit on each sale. Toyota earned more than Tesla in every year from 2015 to 2024. In the year from April 2024 it made about four times as much as Tesla did in 2024.

These profits don't say what either company should be worth. They do show that Tesla's market value in 2020 rested on a much larger Tesla still to come. At the end of 2025 investors were still paying for that: Tesla was worth five times as much as Toyota while earning a fraction of its profit.

## Then and Now: Rivian Passed Ford on Its First Day

Rivian, a maker of electric pick-up trucks and vans that Ford had backed with a stake of about an eighth, went public on 10 November 2021, near the top of the market for growth shares. By the end of its first day it was worth more than Ford, and within a week almost twice as much, although it had delivered only about 150 of its pick-up trucks.[^rivian] Within a few months most of Rivian's value was gone:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["RIVN", "F", "GM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-04", end_date="2025-12-31", quarterly=True, benchmark_ticker=None)

# closing price times the average shares outstanding of the latest quarter, in billions of dollars
market_value = toolkit.ratios.get_market_cap(show_daily=True, diluted=False) / 1e9

# Rivian's 2021 share counts average a year it was mostly unlisted: use its first full listed quarter until that count applies
shares = toolkit.get_income_statement().loc[("RIVN", "Weighted Average Shares")]
close = toolkit.get_historical_data()["Close"]["RIVN"]
market_value.loc["2021-11-10":"2022-03-30", "RIVN"] = close.loc["2021-11-10":"2022-03-30"] * shares.iloc[4] / 1e9
market_value = market_value.loc["2021-11-10":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="tvt-then-now" src="/assets/data/article-charts.json" label="Market value of Rivian, Ford and General Motors in billions of dollars, 2021 to 2025" code=code_then_now mcp="What was the daily market capitalisation of Ford (F) and General Motors (GM), and the daily closing price and quarterly weighted shares of Rivian (RIVN), from 10 November 2021 to 31 December 2025?" %}

**Rivian was worth about $155 billion at its peak on 16 November 2021, and about $24 billion at the end of 2025, less than half of Ford.** It did build a business: in 2025 it sold about $5.4 billion worth of vehicles and services. But it lost money in every quarter, and when interest rates rose in 2022, investors stopped paying in advance for profits that were years away.

Tesla and Rivian were both valued on what they might become, and both passed a much larger rival on that expectation alone. The difference is that Tesla went on to make a profit for several years in a row and Rivian did not. For a company valued at many times its sales, I would watch two things: whether its profit grows into the price, and how much of the value would go if investors paid a more ordinary multiple of its sales.

[^fortune]: [Fortune, "Tesla is now the world's most valuable automaker", 1 July 2020](https://fortune.com/2020/07/01/tesla-stock-price-tsla-shares-market-cap-toyota-worlds-most-valuable-automaker-elon-musk/){:target="_blank"}
[^deliveries]: [Tesla, "Tesla Q4 2020 Vehicle Production & Deliveries", 2 January 2021](https://ir.tesla.com/press-release/tesla-q4-2020-vehicle-production-deliveries){:target="_blank"}
[^toyota]: [Toyota, "Sales, Production, and Export Results for December 2020", 28 January 2021](https://global.toyota/en/company/profile/production-sales-figures/202012.html){:target="_blank"}
[^nummi]: [Palo Alto Online, "'Historic' Toyota/Tesla deal will use NUMMI plant", 20 May 2010](https://www.paloaltoonline.com/news/2010/05/20/historic-toyotatesla-deal-will-use-nummi-plant/){:target="_blank"}
[^sold]: [Fortune, "Toyota Has Sold Final Tesla Stake, Bringing EV Collaboration to a Close", 4 June 2017](https://fortune.com/2017/06/04/toyota-tesla-collaboration-sale/){:target="_blank"}
[^tax]: [Tesla, Q4 2023 Update, 24 January 2024](https://www.sec.gov/Archives/edgar/data/1318605/000095017024007073/tsla-ex99_1.htm){:target="_blank"}
[^rivian]: [AP via WJLA, "Electric truck maker Rivian zooms to $86B market value", 10 November 2021](https://wjla.com/news/nation-world/electric-truck-maker-rivian-zooms-to-86b-market-value){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Tesla (TSLA) and Toyota (TM) for 2015 to 2025, the quarterly accounts of Tesla, Toyota, Rivian (RIVN), Ford (F) and General Motors (GM), and their daily closing prices in New York from 2019 (Rivian from its listing on 10 November 2021) to 31 December 2025 are from FinancialModelingPrep. The deliveries and sales of 2020, the 2010 deal, the sale of Toyota's stake, Tesla's 2023 tax gain and Rivian's first day follow the sources above.

**How the series is built:** market value is the daily closing price times the average shares outstanding in the latest quarterly accounts. Toyota's is its American depositary share in New York, in dollars, and its shares outstanding leave out the shares Toyota holds itself, so it comes out lower than the Tokyo figures in the press of July 2020. Toyota's financial year runs from April to March and is shown under the year in which it starts; its accounts are converted from yen to dollars, and the year from April 2025 had not ended by December 2025, so its yearly series stop at the year from April 2024. Tesla, Rivian, Ford and GM report calendar years. The price-to-sales ratio is the share price over revenue per share at the end of each financial year.

**What I did to it:** on this measure Tesla first closed above Toyota on 10 June 2020 ($188 billion against $183 billion), fell back the next day and closed above it every day from 29 June; on 1 July it was worth $208 billion against $173 billion. Tesla was worth $31 billion on 3 June 2019 against Toyota's $169 billion, $671 billion against $216 billion on 31 December 2020, $388 billion on 30 December 2022 and $1,453 billion against $279 billion on 31 December 2025. Tesla's revenue was $24.6 billion in 2019, $96.8 billion in 2023 and $94.8 billion in 2025, against $274.7 billion for Toyota in the year from April 2019 and $315.2 billion in the year from April 2024. The price-to-sales ratio was 3.0 for Tesla at the end of 2019, 24.2 at the end of 2020 and 16.7 at the end of 2025, and 0.9 for Toyota in March 2021 and 0.7 in March 2025. Net income was $12.6 billion for Tesla in 2022, $15.0 billion in 2023 (with a $5.9 billion tax gain), $7.1 billion in 2024 and $3.8 billion in 2025, and $31.3 billion for Toyota in the year from April 2024. Rivian's accounts for 2021 average its shares over a year in which it was not yet listed, so until the end of March 2022 its market value uses the average of 900 million shares of January to March 2022; it was $91 billion on 10 November 2021 against $77 billion for Ford and $86 billion for GM, $155 billion on 16 November 2021 against $79 billion and $91 billion, and $24 billion on 31 December 2025 against $52 billion and $75 billion. Its revenue in 2025 was $5.4 billion and its net loss $3.6 billion. The chart of Tesla and Toyota shows the last trading day of each week, the one of Rivian every trading day.

**Limits:** market value depends on the share count used, and press reports at the time, counting differently or at intraday prices, put the day Tesla passed Toyota on 1 July 2020 and Rivian's first-day value between $86 billion and $100 billion. Toyota's figures in dollars move with the yen, which fell sharply against the dollar from 2022, so part of the gap in revenue and value after that is the exchange rate. Prices leave out dividends, which Toyota pays and Tesla and Rivian do not.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([valuation docs](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Tesla's [annual report on Form 10-K for 2023](https://www.sec.gov/Archives/edgar/data/1318605/000162828024002390/tsla-20231231.htm){:target="_blank"}, with the release of the tax allowance and the price cuts of that year, and Aswath Damodaran's ["A Do-it-yourself (DIY) Valuation of Tesla"](https://aswathdamodaran.blogspot.com/2020/02/a-do-it-yourself-diy-valuation-of-tesla.html){:target="_blank"} (February 2020) on his blog Musings on Markets, which sets out what Tesla's price had to assume about its future sales and margins.

{% include ft-charts-script.html %}

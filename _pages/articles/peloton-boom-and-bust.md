---
title: "Peloton's Boom and Bust: Sales Doubled, Then Bikes Piled Up"
seo_title: "Peloton's Boom and Bust: Revenue, Inventory and Shares"
date: 2031-09-23 15:00:00 +0200
last_modified_at: 2032-05-18
permalink: /articles/peloton-boom-and-bust
excerpt: "Peloton's revenue more than doubled in the first year of the pandemic, and it kept building for that demand after buyers had moved on. By the end of 2021 its unsold stock was six times its level of two years earlier, and at the end of 2025 its shares were worth about a quarter of their first day's close."
description: "Peloton from its 2019 listing through the pandemic boom, the Tread+ recall, the inventory glut and the 2022 restructuring: revenue, inventory, losses and share price to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "When the gyms closed in March 2020, a bike with a screen became one of the things everybody wanted at home. Peloton set out to make sure it would never run short of them again."
cover:
  image: /assets/images/articles/peloton-boom-and-bust/cover.jpg
  alt: "An exercise bike with a small display stands on a tiled floor in a bedroom, next to a daybed and a wardrobe."
  credit: "Cyclette JK 254, photo by Air fans, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Cyclette_JK_254.jpg"
  position: "50% 55%"
  creator: "Air fans"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the spring of 2020 people who had never thought about an exercise bike were waiting weeks for one. Gyms were closed, offices were empty, and Peloton sold a bike with a screen. For a monthly fee, owners could join classes led by an instructor in New York, with thousands of people riding along at the same time. The company had listed on Nasdaq half a year earlier at $29 a share and had been losing money every year. Within a year of the first lockdowns it was worth more than $45 billion, and its founder, John Foley, was planning factories for growth he expected to last for years.

Peloton read the lockdown as the start of a lasting shift to exercising at home, and it built for that. What happened when buyers went back to the gym? The bikes and treadmills it had ordered kept arriving while sales fell, and over the following four years Peloton lost almost $5 billion. When a company sells a product that lasts for years, a boom can pull years of demand into a few months. The bill arrives if it has built its factories for that boom. The figures are Peloton's accounts for its financial years from 2017 to 2025, which end on 30 June, and its share price from its first day of trading in September 2019 to the end of 2025.

## The Lockdown Doubled Its Sales in a Year

Before the pandemic Peloton's sales were already growing quickly, but from a small base and with a loss every year. Then the whole of the United States had to exercise at home at once, and demand for its bikes outran what its suppliers in Taiwan could make. Customers waited weeks for a delivery, and the shortage went on through the autumn and winter:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PTON"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2023-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

# revenue in billions of dollars per calendar quarter
revenue = toolkit.get_income_statement().loc["Revenue"].astype(float) / 1e9

yearly = Toolkit(["PTON"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# revenue in billions of dollars per financial year to 30 June
yearly_revenue = yearly.get_income_statement().loc["Revenue"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="pel-revenue" src="/assets/data/article-charts.json" label="Revenue of Peloton in billions of US dollars, by calendar quarter 2019 to 2023 and by financial year 2017 to 2025" code=code_revenue mcp="What was the quarterly revenue of Peloton (PTON) from 2019 to 2023, and its yearly revenue for the financial years 2017 to 2025, from FinancialModelingPrep?" %}

**In the year to June 2021 Peloton's revenue was about $4 billion, more than twice as much as a year earlier.** Its best quarter was the first three months of 2021, with almost two and a half times the revenue of the same quarter in 2020. What made this look like more than a lockdown purchase was the subscription. Every bike came with a monthly fee for the classes, and few owners cancelled it, so the company argued that each bike sold was the start of years of recurring revenue. Investors who believed that could value Peloton more like a software company than a maker of exercise equipment.

After that quarter, sales fell back. The vaccines arrived in early 2021, gyms reopened, and the people who had wanted a bike at home had mostly bought one.

## It Kept Building After Demand Had Turned

Peloton spent the boom making sure it would never again run out of bikes. Just before Christmas 2020 it agreed to buy Precor, a maker of gym equipment with factories in the United States, for $420 million, and in May 2021 it announced a factory of its own in Ohio, at a cost of about $400 million, to open in 2023.[^pop] The goods it had ordered from its suppliers in Asia during the shortage kept arriving.

May 2021 also brought trouble with the treadmills. On 5 May Peloton recalled its Tread+ treadmill, after one child had died and more than 70 incidents had been reported in which children, pets or objects were pulled under the back of it.[^tread] Meanwhile, unsold goods piled up in its warehouses:

{% capture code_inventory %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PTON"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

# inventory in billions of dollars at the end of each calendar quarter
inventory = toolkit.get_balance_sheet_statement().loc["Inventory"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="pel-inventory" src="/assets/data/article-charts.json" label="Inventory of Peloton in billions of US dollars, by calendar quarter 2019 to 2025" code=code_inventory mcp="What was the inventory of Peloton (PTON) at the end of each quarter from 2019 to 2025, from FinancialModelingPrep?" %}

**By the end of 2021 Peloton held about six times as much stock as two years earlier, and its sales were past their peak.** In November 2021 it cut its forecast for the year to June 2022 and said the end of the pandemic had made demand very hard to predict.[^q1] Even the lower forecast was far too high: Peloton now expected at least $4.4 billion of revenue, and the year ended at about $3.6 billion. To clear the stock it had to sell it for less, so it earned less on every bike than before. Some of what lay in the warehouses could only be written off.

## A $2.8 Billion Loss and a New Chief Executive

In February 2022 Foley handed the running of the company to Barry McCarthy, who had been the chief financial officer of Netflix and later of Spotify.[^ceo] The same day Peloton announced that it would cut about 2,800 jobs and stop building the Ohio factory.[^cuts] That summer it went further and gave up making its own products altogether: a Taiwanese contract manufacturer, Rexon, would build its bikes and treadmills, and its own factory in Taiwan, bought in 2019, stopped work for the rest of the year.[^rexon] The losses showed what the boom had cost:

{% capture code_losses %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PTON"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# billions of dollars per financial year to 30 June
net_income = toolkit.get_income_statement().loc["Net Income"].astype(float) / 1e9
free_cash_flow = toolkit.get_cash_flow_statement().loc["Free Cash Flow"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="pel-losses" src="/assets/data/article-charts.json" label="Net income and free cash flow of Peloton in billions of US dollars, financial years 2017 to 2025" code=code_losses mcp="What were the net income and the free cash flow of Peloton (PTON) in each financial year from 2017 to 2025, from FinancialModelingPrep?" %}

**In the year to June 2022 Peloton lost $2.8 billion, more than in the five years before it together.** Much of it was the cost of undoing the expansion: stock that would not sell above cost, the write-off of goodwill in the bikes and treadmills business (what it had paid for takeovers above the value of their assets), and the money paid to people who lost their jobs. Free cash flow, the cash the business brought in minus what it spent on factories and equipment, was minus $2.4 billion that year, and Peloton borrowed to keep enough cash in hand. By the middle of 2023 its debts were larger than its assets, so its equity in the books was below zero.

The cuts took years to work through. In the year to June 2025 Peloton's revenue was about three fifths of its peak, and the loss had shrunk to about $0.1 billion. What had changed was the margin. With fewer bikes sold at a discount and more of its revenue coming from subscriptions, Peloton kept about half of every dollar after paying for the goods it sold, its best in the years the accounts cover.

## The Shares Gave It All Back

The share price went up with the lockdowns and came down with the forecasts. At its record in January 2021 a Peloton share was worth about six and a half times its first day's close. On 5 November 2021, the day after the forecast cut, the shares fell by about a third, their worst day:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PTON"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-09-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["PTON", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 26 September 2019, Peloton's first day of trading
rebased = close.loc["2019-09-26":].dropna()
rebased = rebased / rebased.iloc[0] * 100
to_2022 = rebased.loc[:"2022-12-30"]
```
{% endcapture %}
{% include ft-chart.html id="pel-price" src="/assets/data/article-charts.json" label="Share price of Peloton against the S&P 500, 26 September 2019 = 100, 2019 to 2022 and 2019 to 2025" code=code_price mcp="What were the closing prices of Peloton (PTON) and the S&P 500 (^GSPC) on 26 September 2019, 13 January 2021, 5 November 2021, 30 December 2022 and 31 December 2025, from FinancialModelingPrep?" %}

**By the end of 2022 Peloton's shares had lost about 95% from their record.** Investors had paid for years of fast growth and a subscription business, and what they got was a maker of exercise equipment with too much stock and sales that kept falling. The S&P 500 ended 2022 almost 30% above its level on Peloton's first day of trading.

The recovery in the accounts did not bring the shares back. On 31 December 2025 a Peloton share closed at $6.16, about a quarter of its first day's close and far below the $29 of its listing. The S&P 500 had more than doubled since that first day. My reading is that the price of 2021 assumed a far larger business than Peloton turned out to be, although the data shows the timing and not the cause.

## Then and Now: Target Was Left With Too Much Stock

Half a year after Peloton, the same problem reached one of the largest retailers in the United States. Through the pandemic Target had sold far more home goods and electronics than usual, and it ordered more for 2022. Then Americans spent their money on travel and restaurants again, and prices of food and fuel rose quickly. On 18 May 2022 Target said its margin had been well below what it expected, because it had to cut prices to get rid of excess stock while it paid more for freight.[^tgt] At the end of April 2022 its inventory was over 40% higher than a year earlier:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TGT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-12-01", end_date="2023-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["TGT", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 31 December 2021
rebased = close.loc["2021-12-31":].dropna()
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="pel-then-now" src="/assets/data/article-charts.json" label="Share price of Target against the S&P 500, 31 December 2021 = 100, 2022 to 2023" code=code_then_now mcp="What were the closing prices of Target (TGT) and the S&P 500 (^GSPC) on 31 December 2021, 17 May 2022, 18 May 2022 and 29 December 2023, and Target's quarterly inventory and operating income from 2021 to 2023, from FinancialModelingPrep?" %}

**Target's shares fell by a quarter on 18 May 2022, and at the end of 2023 they were still almost 40% below their level at the start of 2022.** In the summer quarter of 2022 its operating margin, what is left of revenue after the costs of running the business, fell to about 1%, from close to 10% a year earlier. Target's sales held up far better than Peloton's, because people kept buying food and household goods, and by the end of 2023 its margin had recovered much of that ground. Its problem was a glut of goods to clear, and its buyers had not gone away.

That is the difference I would look for when a company reports a boom in a product people buy once. If the customers come back every week, too much stock costs a few bad quarters. If each customer buys one bike and keeps it for years, a boom mostly brings forward sales that would otherwise have come later, and a company that builds factories for it ends up with capacity it can only write off.

[^pop]: [Peloton Interactive, "Peloton to build first U.S. factory", 24 May 2021](https://www.sec.gov/Archives/edgar/data/1639825/000163982521000174/pton-may24announcement.htm){:target="_blank"}
[^tread]: [U.S. Consumer Product Safety Commission and Peloton, "Peloton recalls Tread+ treadmills after one child died and more than 70 incidents reported", 5 May 2021](https://www.sec.gov/Archives/edgar/data/1639825/000163982521000150/a992jointpressreleaseiss.htm){:target="_blank"}
[^q1]: [Peloton Interactive, Letter to shareholders for the first quarter of the financial year 2022, 4 November 2021](https://www.sec.gov/Archives/edgar/data/1639825/000163982521000320/shareholderletter2022q1.htm){:target="_blank"}
[^ceo]: [Peloton Interactive, Current report on Form 8-K on the appointment of Barry McCarthy, 8 February 2022](https://www.sec.gov/Archives/edgar/data/1639825/000163982522000014/pton-20220205.htm){:target="_blank"}
[^cuts]: [Peloton Interactive, "Peloton announces comprehensive program to reduce costs and drive growth, profitability, and free cash flow", 8 February 2022](https://www.sec.gov/Archives/edgar/data/1639825/000163982522000007/pressreleaseannouncingrest.htm){:target="_blank"}
[^rexon]: [Peloton Interactive, "Peloton exits owned-manufacturing and expands partnership with leading Taiwanese manufacturer Rexon", 12 July 2022](https://www.sec.gov/Archives/edgar/data/1639825/000163982522000091/ex991pressrelease.htm){:target="_blank"}
[^tgt]: [Target Corporation, "Target Corporation reports first quarter earnings", 18 May 2022](https://www.sec.gov/Archives/edgar/data/27419/000002741922000011/a2022q1ex-99.htm){:target="_blank"}

### Data and method

**Source:** Peloton Interactive's (PTON) quarterly and yearly accounts for its financial years 2017 to 2025 and its daily closing prices from 26 September 2019 to 31 December 2025, with the S&P 500 (^GSPC), are from FinancialModelingPrep, as are Target's (TGT) quarterly accounts for 2021 to 2023 and its prices from 31 December 2021 to 29 December 2023. The listing price, the Precor deal, the Ohio factory, the Tread+ recall, the forecast, the change of chief executive, the job cuts, the move to Rexon and Target's first-quarter results follow the company filings above.

**How the series is built:** Peloton's financial year ends on 30 June, so "the year to June 2021" runs from July 2020 to June 2021. Its quarters are shown as calendar quarters (2020Q4 is October to December 2020). Target's quarters are its financial quarters, which end about a month after the calendar quarter: its first quarter of 2022 runs from February to April 2022. Free cash flow is cash from operations minus capital spending. Inventory is as reported, after write-downs.

**What I did to it:** Peloton's revenue was $1.83 billion in the year to June 2020, $4.02 billion in the year to June 2021, $3.58 billion in the year to June 2022 and $2.49 billion in the year to June 2025; its record quarter was January to March 2021 at $1.26 billion, against $0.53 billion a year earlier. Its inventory was $0.24 billion at the end of 2019 and $1.54 billion at the end of 2021. Net income was -$2.83 billion in the year to June 2022 and -$0.12 billion in the year to June 2025, and the losses of the four years to June 2025 add up to $4.76 billion; the earlier financial years, 2017 to 2021, lost $0.72 billion together. Free cash flow was -$2.36 billion in the year to June 2022 and +$0.32 billion in the year to June 2025. Equity was -$0.30 billion at 30 June 2023. Gross margin was 50.9% in the year to June 2025. The share prices are set to 100 at the close of 26 September 2019 ($25.76 for Peloton and 2,977.62 for the S&P 500): Peloton stood at 649.9 at its record close of 13 January 2021 ($167.42), 30.8 on 30 December 2022 and 23.9 on 31 December 2025, the S&P 500 at 229.9; Peloton fell 35.3% on 5 November 2021. Its average number of shares rose from 294 million in the year to June 2021 to 390 million in the year to June 2025. Target is set to 100 at its close of 31 December 2021 ($231.44): it fell 24.9% on 18 May 2022 and stood at 61.5 on 29 December 2023, against 100.1 for the S&P 500. Its inventory was $15.1 billion at the end of April 2022, against $10.5 billion a year earlier, and its operating margin 1.2% in the quarter to July 2022 against 9.8% a year earlier, and 5.8% in the quarter to January 2024. The long price tab shows the last close of each week.

**Limits:** the accounts are those FinancialModelingPrep reports, and Peloton's own adjusted figures differ. The market value of more than $45 billion in the intro is the record close times the roughly 300 million shares in issue at the time, a rough figure. Prices are without dividends. A share price moves with the market and with interest rates as much as with the company, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Peloton Interactive's [Annual report on Form 10-K for the year to June 2022](https://www.sec.gov/Archives/edgar/data/1639825/000163982522000117/pton-20220630.htm){:target="_blank"}, on the write-downs, the restructuring and the recall costs, and its [Annual report on Form 10-K for the year to June 2021](https://www.sec.gov/Archives/edgar/data/1639825/000163982521000256/pton-20210630.htm){:target="_blank"}, written at the height of the boom.

{% include ft-charts-script.html %}

---
title: "Cisco's Dot-Com Peak: A $2.2 Billion Pile of Unsold Gear"
seo_title: "Cisco and the Dot-Com Bubble: Stock Peak and Inventory Write-Down"
date: 2029-11-20 15:00:00 +0100
last_modified_at: 2028-08-22
permalink: /articles/cisco-dot-com-bubble
excerpt: "In March 2000 Cisco was the most valuable company in the world. A year later it wrote off about $2.2 billion of parts it could not use, and its share price needed until December 2025 to get back to the record."
description: "Cisco at the top of the dot-com bubble: its March 2000 stock peak, the $2.2 billion inventory write-down of 2001, revenue and profits from 1996 and 25 years back to the record."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Cisco made the routers and switches that carried the internet's traffic, and in 2000 everyone wanted more of them. It bought parts for the orders it expected, and the orders stopped."
cover:
  image: /assets/images/articles/cisco-dot-com-bubble/cover.jpg
  alt: "A rack of network equipment behind hundreds of tangled blue and grey network cables, with one coiled orange cable in the middle."
  credit: "Cable closet, Brian Hankins, 2005, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Cable_closet_bh.jpg"
  position: "50% 50%"
  creator: "Brian Hankins"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 27 March 2000 Cisco Systems was briefly the most valuable company in the world, worth about $555 billion.[^value] It made the routers and switches that move data between computers, and in the years of the dot-com boom every phone company, internet start-up and large office wanted more of them than it could get. Cisco sold them as fast as it could make them, and it bought parts for the orders it expected to come next.

Most of those orders never came. A year after the record Cisco wrote off about $2.2 billion of parts and equipment it no longer expected to use, and cut about 8,500 jobs. Its sales recovered within a few years and kept growing for two decades, yet its share price only passed the record of March 2000 in December 2025. I use Cisco's accounts from fiscal 1996 (its financial year ends in late July) and its share price from 1995, set against the S&P 500.

## Cisco Became the Most Valuable Company

John Chambers became chief executive in January 1995, when Cisco was a ten-year-old company that sold routers to businesses and universities. The internet was opening to the public, and Cisco grew with it. It bought seventy companies between 1993 and 2000,[^value] most of them small firms with one product it could sell through its own sales force. Sales grew from about $4 billion in fiscal 1996 to almost $19 billion in fiscal 2000.

The share price went up far faster than that:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CSCO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-03", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

history = toolkit.get_historical_data()
close = history["Close"][["CSCO", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# 27 March 2000, Cisco's record close, set to 100
price = close / close.loc["2000-03-27"] * 100

# the low after the record and the first close above it
low = close.loc["2000-03-27":"2003-12-31", "CSCO"].idxmin()
back = close.loc["2000-03-28":, "CSCO"].gt(close.loc["2000-03-27", "CSCO"]).idxmax()
```
{% endcapture %}
{% include ft-chart.html id="csc-price" src="/assets/data/article-charts.json" label="Share price of Cisco and the S&P 500, 27 March 2000 = 100, 1995 to 2003 and 1995 to 2025" code=code_price mcp="What were the closing prices of Cisco (CSCO) and the S&P 500 (^GSPC) on 3 January 1995, 27 March 2000, 16 April 2001, 8 October 2002, 10 December 2025 and 31 December 2025, from Yahoo Finance?" %}

**From the start of 1995 to the record of March 2000 Cisco's share price rose about 42 times, against a bit more than three times for the S&P 500.** At the record a buyer paid about 230 times what Cisco had earned per share over the previous twelve months. That price only made sense if Cisco kept growing at the pace of the late 1990s for many years, and in early 2000 it was growing faster than ever.

## Orders Ran Ahead of Demand

Through 1999 and 2000 the parts Cisco needed, such as chips and optical components, were in short supply. To be sure of getting them, Cisco built up stocks of the ones that took longest to deliver and signed long contracts with its suppliers and the factories that assembled its products.[^annual] Everyone in the chain did the same. "Procurement needs 100 of a part, but they know if they ask for 100, they'll get 80," the chief executive of Solectron, one of those contract manufacturers, told CIO magazine. "So they ask for 120 to get 100."[^cio]

Each of those extra orders looked like more demand. In the summer of 2000 Cisco's sales were still rising every quarter, and so were its stocks of parts and equipment:

{% capture code_quarters %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["CSCO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2003-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
balance = toolkit.get_balance_sheet_statement().T.astype(float)
income.index = income.index.astype(str)
balance.index = balance.index.astype(str)

# revenue and inventory in billions of dollars; "2000Q4" is the fiscal quarter that ended in January 2001
quarters = pd.DataFrame({"Revenue": income["Revenue"], "Inventory": balance["Inventory"]}).loc["1998Q1":"2003Q3"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="csc-quarters" src="/assets/data/article-charts.json" label="Quarterly revenue and inventory of Cisco, quarters ended April 1998 to October 2003" code=code_quarters mcp="What were the quarterly revenue and inventory of Cisco (CSCO) from 1998 to 2003?" %}

**In the year to January 2001 Cisco's inventory, its stock of parts and equipment, more than tripled to about $2.5 billion.** By then its buyers were falling away. Many of them were new telephone companies and internet firms that had lived on money borrowed or raised on the stock market, and when both sources dried up they stopped buying, or went bust. Large companies cut their spending on equipment, and the old phone companies did too.[^cio] In the quarter to April 2001 Cisco's sales fell by almost a third from the quarter before.

On 16 April 2001 Cisco told investors what that meant. Demand had "consistently exceeded expectations through most of calendar 2000, so Cisco increased inventory and capacity," its finance chief said. Jobs would be cut and the excess inventory written off.[^april] In May it reported a loss of about $2.7 billion for the quarter, almost all of it from the write-down of about $2.2 billion and the cost of the job cuts.[^may] "We never built models to anticipate something of this magnitude," Chambers said.[^cio] By the day of that April warning the share price was already almost four fifths below its record.

## Sales Grew Again, the Price Took 25 Years

The business itself came through the crash well. Cisco had almost no debt and billions in cash, and after a year of falling sales its profits came back:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["CSCO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1996-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue and net income in billions of dollars per fiscal year (to late July)
years = pd.DataFrame({"Revenue": income["Revenue"], "Net income": income["Net Income"]}).loc["1996":"2025"] / 1e9

# diluted earnings per share
eps = income["Net Income"] / income["Weighted Average Shares Diluted"]
```
{% endcapture %}
{% include ft-chart.html id="csc-years" src="/assets/data/article-charts.json" label="Revenue and net income of Cisco, fiscal 1996 to 2005 and 1996 to 2025" code=code_years mcp="What were the revenue and net income of Cisco (CSCO) in each fiscal year from 1996 to 2025?" %}

The fiscal year to July 2001 ended with a loss of about $1 billion, and sales fell by about a sixth the year after. They stayed at that level for another year and then grew again. After the April 2001 warning the share price kept falling for another year and a half, along with the rest of the technology market. In October 2002 it stood almost 90% below the record, while the S&P 500 had lost about half.

**Cisco sold about three times as much in fiscal 2025 as in fiscal 2000 and earned almost four times as much, yet at the end of 2025 its share price was about where it had been in March 2000.** The price first closed above that record on 10 December 2025, more than 25 years later, and ended the year just below it. A shareholder who reinvested the dividends, which Cisco paid from 2011, got back there some four years sooner. The S&P 500, meanwhile, ended 2025 at about four and a half times its level of that day in March 2000.

The company as a whole was still worth far less than at the peak. Its market value in December 2025 was about $300 billion, little more than half of what it had been at the record. The share price was almost the same, but Cisco had bought back about two fifths of its shares. All that growth in profit had gone into closing the gap between what investors paid in 2000 and what the business turned out to earn. The same happened, more briefly, to [the Nasdaq as a whole after the dot-com bubble](/articles/dot-com-bubble-2000), and Amazon went through its own version, with a fall of more than 90% ([Amazon after the dot-com crash](/articles/amazon-dot-com-crash)).

## Then and Now: Micron After the Chip Shortage

Micron, which makes memory chips for computers, phones and servers, went through the same cycle two decades later. During the chip shortage of 2021 its customers bought all the memory they could get, and in 2022 they stopped buying while they used up what they had. Micron's shares closed at a record on 14 January 2022 and had lost half their value by September. In March 2023 it wrote down $1.43 billion of inventory and reported a loss for the quarter. Its chief executive said only that "customer inventories are getting better":[^micron]

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["MU"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-04", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["MU", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# 14 January 2022, Micron's record close, set to 100
price = close / close.loc["2022-01-14"] * 100

# revenue and net income in billions of dollars per fiscal year
statements = Toolkit(["MU"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T.astype(float)
income.index = income.index.astype(str)
years = pd.DataFrame({"Revenue": income["Revenue"], "Net income": income["Net Income"]}).loc["2020":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="csc-then-now" src="/assets/data/article-charts.json" label="Share price of Micron and the S&P 500, 14 January 2022 = 100, 2021 to 2025, and its revenue and net income, fiscal 2020 to 2025" code=code_then_now mcp="What were the closing prices of Micron (MU) and the S&P 500 (^GSPC) on 14 January 2022, 26 September 2022, 7 March 2024 and 31 December 2025, and the revenue and net income of Micron in each fiscal year from 2020 to 2025?" %}

**Micron's sales halved in the fiscal year to August 2023, and it lost almost $6 billion.** The difference from Cisco was the price paid at the top. Micron's shares had never been priced for decades of fast growth. Orders then came in for memory for the servers that run artificial intelligence, and in March 2024 the shares were back above their record of January 2022. At the end of 2025 they were almost three times that record.

Both companies bought parts and built more while their customers were queueing, which is what a business is supposed to do. In both cases the warning showed in the balance sheet before it showed in sales, with inventory rising faster than revenue while every customer said it wanted more. That gap between inventory and sales is the series I would watch. Whether the write-down that follows costs shareholders two years or twenty-five depends mostly on what the share price had assumed before it.

[^value]: [EBSCO Research Starters, "Cisco Systems Goes Public"](https://ebsco.com/research-starters/business-and-management/cisco-systems-goes-public){:target="_blank"}
[^annual]: [Cisco Systems, 2001 annual report, management's discussion (exhibit 13 to the Form 10-K, filed with the SEC in October 2001)](https://www.sec.gov/Archives/edgar/data/858877/000109581101505065/f75710ex13.txt){:target="_blank"}
[^cio]: [Scott Berinato, "What Went Wrong at Cisco in 2001", CIO, 1 August 2001](https://www.cio.com/article/2441400/it-organization/what-went-wrong-at-cisco-in-2001.html){:target="_blank"}
[^april]: [Cisco Systems, "Cisco Systems Offers Business and Financial Update", 16 April 2001](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2001/m04/cisco-systems-offers-business-and-financial-update.html){:target="_blank"}
[^may]: [Cisco Systems, "Cisco Systems Reports Third Quarter Earnings", 8 May 2001 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/858877/000089161801500638/f72390ex99-1.txt){:target="_blank"}
[^micron]: [Micron Technology, results for the second quarter of fiscal 2023, 28 March 2023 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/723125/000072312523000018/a2023q2ex991-pressrelease.htm){:target="_blank"}

### Data and method

**Source:** the annual and quarterly accounts of Cisco (ticker CSCO) from fiscal 1996 and of Micron (MU) from fiscal 2020 are from FinancialModelingPrep. Daily closing prices of Cisco and the S&P 500 (^GSPC) from 3 January 1995, and of Micron from 4 January 2021, are from Yahoo Finance. The events follow Cisco's press releases of 16 April and 8 May 2001, its 2001 annual report, CIO magazine and EBSCO, and Micron's results release of 28 March 2023.

**How the series is built:** Cisco's fiscal year ends on the last Saturday of July and its quarters in late October, January, April and July; FinancialModelingPrep labels each quarter by the calendar quarter before the month it ends in, so the chart relabels them by that month. Inventory is the value at the end of each quarter, after write-downs. Share prices are closing prices adjusted for splits, without dividends; the dividend-reinvested date uses Yahoo Finance's adjusted close. The price-to-earnings ratio at the record is the close of 27 March 2000 divided by the diluted earnings per share of the four quarters to January 2000.

**What I did to it:** prices are set to 100 on Cisco's record close of 27 March 2000 ($80.06) and Micron's record close of 14 January 2022. Cisco's price was 42.2 times its level of 3 January 1995 at the record, against 3.3 times for the S&P 500, and its price-to-earnings ratio was about 232. Inventory rose from $0.70 billion in the quarter to January 2000 to $2.53 billion in the quarter to January 2001; revenue fell from $6.75 billion in that quarter to $4.73 billion in the quarter to April 2001. On 16 April 2001 the price was 78.5% below the record, and at the low of 8 October 2002 ($8.60) 89.3% below, while the S&P 500 was 47.6% lower. Revenue was $18.9 billion in fiscal 2000, $22.3 billion in fiscal 2001, $18.9 billion in fiscal 2002 and $56.7 billion in fiscal 2025; net income was $2.7 billion, -$1.0 billion, $1.9 billion and $10.2 billion. The first close above the record was $80.25 on 10 December 2025; the close of 31 December 2025 was $77.03, 0.96 times the record (1.48 times with dividends reinvested, against 4.49 times for the S&P 500) and 30.3 times diluted earnings per share of fiscal 2025. Market values are the price times the average basic share count of the quarter or year: about $553 billion at the record and $306 billion at the end of 2025. Micron fell 49.8% from its record to 26 September 2022 (S&P 500 21.6%), first closed above it again on 7 March 2024 and ended 2025 at 2.93 times it; its revenue was $30.8 billion in fiscal 2022 and $15.5 billion in fiscal 2023, with a net loss of $5.8 billion.

**Limits:** the accounts before fiscal 1996 have inconsistent share counts in the data, so the yearly series starts there. One-off items move single years: the inventory and job-cut charges in fiscal 2001 and a tax charge of about $10 billion in fiscal 2018 after the US tax reform of December 2017. Market values from average share counts differ a little from the figures quoted on the day.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Erica Plambeck and Terry Taylor (2005), ["Sell the Plant? The Impact of Contract Manufacturing on Innovation, Capacity, and Profitability"](https://escholarship.org/uc/item/80b3f1m7){:target="_blank"}, Management Science 51(1), on why makers of electronics sold their factories to contract manufacturers such as Solectron, and what that does to how much each side invests in capacity.

{% include ft-charts-script.html %}

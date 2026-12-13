---
title: "Apple's 1997 Turnaround: Profit Came Back Before Sales Did"
seo_title: "Apple's 1997 Turnaround in Numbers: Losses, Cash and Shares"
date: 2026-12-29 15:00:00 +0100
last_modified_at: 2026-12-29
permalink: /articles/apple-turnaround-1997
excerpt: "Apple lost $1,045 million in its fiscal year 1997 and made $309 million a year later, on revenue that was $1.1 billion lower. Revenue did not pass its 1995 level until 2005."
description: "Apple's 1997 turnaround in numbers: a $1,045 million loss, Microsoft's $150 million, a profit of $309 million in 1998 on lower sales, and no growth until the iPod."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The rescue of Apple is remembered for Microsoft's cheque and the iMac. The accounts show a company that halved its costs and emptied its warehouses first, and then waited six years for growth."
key_points:
  - "Apple's revenue fell 46.3% in three years, to $5,941 million in fiscal 1998 from $11,062 million in 1995, and the losses of 1996 and 1997 added up to $1,861 million."
  - "The profit of $309 million in 1998 came on revenue that was $1,140 million lower than the year before: costs below gross profit halved to $1,218 million and inventory fell to six days of cost of sales from 79 in 1995."
  - "The cuts brought profit and no growth. Revenue in 2003 was below that of 1997 and passed its 1995 level only in 2005, when growth came from the iPod, which sold for $8,305 million in 2007."
cover:
  image: /assets/images/articles/apple-turnaround-1997/cover.jpg
  alt: "Side view of an iMac G3 computer from 1998 with a translucent blue-green and white plastic case, photographed against a white background."
  credit: "The original iMac G3 in Bondi Blue, introduced in August 1998, Stephen Hackett, CC BY-SA 4.0 (Wikimedia Commons, background extended)"
  link: "https://commons.wikimedia.org/wiki/File:Imac_G3_Bondi_Blue_side.jpg"
  position: "50% 50%"
  creator: "Stephen Hackett"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

Apple Computer lost $1,045 million in the fiscal year that ended on 26 September 1997, on revenue of $7,081 million. Two years earlier it had sold $11,062 million of computers and made a profit of $424 million.

How did Apple get from that loss to a profit within a year? The profit of $309 million in fiscal 1998 came on revenue that was another $1,140 million lower, so it came out of costs and inventory. Growth took far longer, and revenue passed its 1995 level only in 2005. A turnaround has two parts, surviving and growing, and the accounts of a company show which of the two is going on. I follow Apple through its annual statements for the fiscal years 1990 to 2007, its daily share price against the S&P 500 from 1997 to 2007, and the annual reports it filed with the Securities and Exchange Commission (SEC).

## Revenue Fell 46% in Three Years

Apple sold its own computers with its own operating system, and in the first half of the 1990s that was a growing business. Revenue doubled between 1990 and 1995. However, it kept less and less of each dollar. Gross margin, revenue less the cost of the products sold as a share of revenue, was 56.8% in 1990 and 25.8% in 1995, because Apple had to follow the prices of the personal computers that ran Microsoft's Windows. Revenue and net income per fiscal year, and in the third tab revenue up to fiscal 2026:

{% capture code_sales %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2026-12-31")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Net Income"], "1990":"2026"]

# the first two tabs: the years around the turnaround
turnaround = income.loc[:, "1990":"2007"]

change_1995_to_1998 = income.loc["Revenue", "1998"] / income.loc["Revenue", "1995"] - 1
losses_1996_and_1997 = income.loc["Net Income", "1996":"1997"].sum()
multiple_of_1995 = income.loc["Revenue", "2026"] / income.loc["Revenue", "1995"]

# what the losses took from the equity of the end of 1995
balance = toolkit.get_balance_sheet_statement()
equity = balance.loc["Total Shareholder Equity", "1995":"1997"]
```
{% endcapture %}
{% include ft-chart.html id="aap-sales" src="/assets/data/article-charts.json" label="Revenue and net income of Apple per fiscal year, 1990 to 2007, and revenue from 1990 to 2026" code=code_sales mcp="What were the revenue and net income of Apple (AAPL) in each fiscal year from 1990 to 2026, and how much did revenue fall between 1995 and 1998?" %}

**Revenue fell to $5,941 million in fiscal 1998 from $11,062 million in 1995, which is 46.3% in three years.** The losses of 1996 and 1997 added up to $1,861 million. Shareholders' equity had been $2,901 million at the end of fiscal 1995 and was $1,200 million two years later.

It took until fiscal 2005 for revenue to get back above its level of 1995. After that it fell in only three years, 2016, 2019 and 2023. In the fiscal year that ended on 26 September 2026 it was $478,834 million, which is 43 times the revenue of 1995, and net income was $132,175 million.

The management changed along the way. In February 1997 Apple bought NeXT, the software company of its co-founder Steve Jobs, for $427 million, to get the operating system it had not managed to build itself. On 9 July 1997 the chief executive, Gilbert Amelio, resigned. Jobs joined the board in August 1997 and led the company from then on, at first as interim chief executive.

## Profit Returned on $1.1 Billion Less Revenue

The first profit arrived while sales were falling. In fiscal 1998 revenue fell another 16.1%, and Apple made $309 million. The explanation is in two lines of the income statement, the gross margin and the costs between gross profit and operating profit, which are research, selling, administration and restructuring charges. The margins, and the inventory at the end of each year:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2007-12-31")

income = toolkit.get_income_statement().loc[:, "1990":"2007"]
balance = toolkit.get_balance_sheet_statement().loc[:, "1990":"2007"]

gross_margin = income.loc["Gross Profit"] / income.loc["Revenue"]
operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]

# research, selling, administration and restructuring charges
costs_below_gross_profit = income.loc["Gross Profit"] - income.loc["Operating Income"]

# inventory at the end of the year in days of that year's cost of sales
days_of_inventory = balance.loc["Inventory"] / income.loc["Cost of Goods Sold"] * 365
```
{% endcapture %}
{% include ft-chart.html id="aap-margins" src="/assets/data/article-charts.json" label="Gross and operating margin of Apple Computer and its inventory in days of cost of sales, fiscal years 1990 to 2007" code=code_margins mcp="What were the gross margin and the operating margin of Apple (AAPL) in each fiscal year from 1990 to 2007, and what were its inventory and cost of goods sold in those years?" %}

**The costs below gross profit halved, to $1,218 million in fiscal 1998 from $2,438 million in 1997, while revenue fell by $1,140 million.** Gross margin rose to 24.9% from 19.3% in the same year. Together that turned an operating loss of $1,070 million into an operating profit of $261 million.

Apple had also become a smaller company. It had 10,896 employees in September 1996 and 6,658 two years later, according to its annual reports. It stopped licensing its operating system to other computer makers, and it cut the product range, in the words of the 1998 report, to the products "perceived as critical to the Company's future success". In November 1997 it began selling directly to customers in the United States.

Next to that, Apple emptied its warehouses, which is shown in the inventory tab. At the end of fiscal 1995 Apple held $1,775 million of inventory, or 79 days of its cost of sales. At the end of 1998 it held $78 million, which is six days, and a year later $20 million.

A computer in a warehouse loses value every week, because the parts in it get cheaper and the next model is on its way. Less inventory means fewer write-downs, which helps the gross margin, and it means cash. Between 1995 and 1998 the fall in inventory alone released about $1.7 billion.

The iMac was introduced in August 1998, a few weeks before the fiscal year closed, so it can explain little of the profit of that year. Its contribution shows in 1999 and 2000, when revenue rose to $7,983 million.

## The $150 Million Was a Tenth of Apple's Cash

The best-known moment of the rescue is 6 August 1997, when Apple announced an agreement with Microsoft. Microsoft bought 150,000 non-voting preferred shares of Apple for $150 million. It also committed to making its Office software for Apple's computers for five years, Apple agreed to ship Microsoft's browser with its operating system, and the two companies licensed their patents to each other. Cash and debt at the end of each fiscal year:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2007-12-31")

balance = toolkit.get_balance_sheet_statement()
balance = balance.loc[["Cash and Short Term Investments", "Total Debt", "Total Shareholder Equity"], "1990":"2007"]

microsoft_share_of_cash = 150_000_000 / balance.loc["Cash and Short Term Investments", "1997"]

# cash in months of that year's revenue
income = toolkit.get_income_statement().loc[:, "1990":"2007"]
months_of_revenue = balance.loc["Cash and Short Term Investments"] / income.loc["Revenue"] * 12

# cash from operations in the year after the agreement
cash_flow = toolkit.get_cash_flow_statement()
cash_from_operations_1998 = cash_flow.loc["Cash Flow from Operations", "1998"]
```
{% endcapture %}
{% include ft-chart.html id="aap-cash" src="/assets/data/article-charts.json" label="Cash and short-term investments and total debt of Apple Computer at the end of each fiscal year, 1990 to 2007" code=code_cash mcp="What were the cash and short-term investments and the total debt of Apple (AAPL) at the end of each fiscal year from 1990 to 2007?" %}

**Apple ended fiscal 1997 with $1,459 million in cash and short-term investments, so Microsoft's $150 million was 10.3% of it.** Against that cash stood $976 million of debt. The cash was worth about two and a half months of revenue. That is thin for a company that had just lost more than $1 billion in a year, and a cheque of a tenth of it could not have decided the matter by itself.

The agreement also gave customers a reason to keep buying. A company or a school that is thinking of buying a computer wants to know that the most used office software will run on it in five years. That is my reading of why the software commitment mattered more than the money, and the accounts can't confirm it because they only show the money.

They also show where the cash came from afterwards. In fiscal 1998 Apple's operations brought in $775 million, five times Microsoft's investment, and cash rose to $2,300 million. By the end of 2000 it was $4,027 million, and debt had come down to $300 million. In September 2000 about half of the preferred shares were converted into 9 million ordinary Apple shares, according to that year's annual report.

## Revenue Passed Its 1995 Level Only in 2005

Profit was back in 1998, and growth stayed away for another six years. Revenue in fiscal 2001 was $5,363 million, lower than in 1998. In 2003 revenue was $6,207 million, below the $7,081 million of 1997, and net income was $69 million. The share price against the S&P 500 shows how long the wait was:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2007-12-31", benchmark_ticker="^GSPC")

prices = toolkit.get_historical_data()["Close"]
prices.index = prices.index.astype(str)
prices = prices.loc["1995-01-03":"2007-12-31"].dropna()

# both set to 100 on the last close before the agreement with Microsoft
rebased = prices.loc["1997-08-05":] / prices.loc["1997-08-05"] * 100

daily_change = prices["AAPL"].pct_change().dropna()
largest_rises = daily_change.sort_values().tail(3)
largest_falls = daily_change.sort_values().head(3)

lowest_close = prices["AAPL"].agg(["min", "idxmin"])
```
{% endcapture %}
{% include ft-chart.html id="aap-shares" src="/assets/data/article-charts.json" label="Share price of Apple and the S&P 500, daily closing prices with 5 August 1997 set to 100, to the end of 2003 and to the end of 2007" code=code_shares mcp="What were the daily closing prices of Apple (AAPL) and the S&P 500 from 5 August 1997 to 31 December 2007 when 5 August 1997 is set to 100, and on which days did Apple rise and fall most?" %}

**On 17 April 2003 Apple's shares closed 32.9% above their level of 5 August 1997, the day before the Microsoft agreement, and 81.8% below their high of 22 March 2000.** The S&P 500 was 6.2% lower than in August 1997 on that day, so Apple had done better than the index over almost six years, with two falls of more than half on the way.

The shares rose 33.2% on 6 August 1997, their largest rise in one day between 1995 and 2007. However, by 23 December 1997 they had lost 50.8% from that close and stood 34.5% below the level of before the agreement, which was their lowest close of the whole period.

From there the shares rose to 11 times that low by 22 March 2000, helped by the iMac and by [the rise of every technology share in those years](/articles/dot-com-bubble-2000). On 29 September 2000 they fell 51.9% in a day, the largest fall of the period, and the fiscal year that started that week ended in a loss.

Growth came from the iPod, a music player that Apple introduced in October 2001. Its online music store followed in April 2003. Sales of the iPod were $345 million in fiscal 2003, $1,306 million in 2004 and $8,305 million in 2007, according to the annual reports.

Total revenue passed the 1995 level in 2005 and reached $24,006 million in 2007, almost four times that of 2003. At the end of 2007 the shares stood at 40 times their level of 5 August 1997, and the S&P 500 at 1.5 times.

The cash on the balance sheet carried Apple through the years in between. From 2001 to 2003 Apple earned next to nothing and held between $4,336 million and $4,566 million in cash, about nine months of revenue. It spent those years on the iPod and on its own shops, which opened from May 2001, and the cuts of 1997 and 1998 paid for that time.

## Then and Now: Nintendo Had 23 Months of Sales in Cash

Nintendo went through the same two parts between 2009 and 2019, with a very different balance sheet. Its Wii console and DS handheld carried revenue to ¥1,839 billion in the year to 31 March 2009. The successors sold far less. Nintendo sold 13.56 million Wii U consoles in total, according to its own sales figures, and its revenue fell for eight years in a row. Revenue, operating income and cash per fiscal year:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["7974.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2019-12-31", convert_currency=False)

income = toolkit.get_income_statement()
balance = toolkit.get_balance_sheet_statement()

# the columns carry the calendar year in which the fiscal year starts: 2008 is the year to 31 March 2009
revenue = income.loc["Revenue"] / 1e9
operating_income = income.loc["Operating Income"] / 1e9
cash = balance.loc["Cash and Short Term Investments"] / 1e9

fall_to_the_low = revenue["2016"] / revenue["2008"] - 1
losses_in_three_years = operating_income["2011":"2013"].sum()
cash_in_months_of_revenue = cash / revenue * 12
```
{% endcapture %}
{% include ft-chart.html id="aap-then-now" src="/assets/data/article-charts.json" label="Revenue, operating income and cash and short-term investments of Nintendo per fiscal year to 31 March, 2006 to 2019, in billions of yen" code=code_then_now mcp="What were the revenue, the operating income and the cash and short-term investments of Nintendo (7974.T) in yen in each fiscal year from the year to March 2006 to the year to March 2019?" %}

**Nintendo's revenue fell 73.4%, to ¥489 billion in the year to 31 March 2017 from ¥1,839 billion in the year to 31 March 2009, and at that low the company held ¥946 billion in cash, which is 23 months of revenue.** It had no debt to speak of. The three years of operating losses, to March 2012, 2013 and 2014, added up to ¥120 billion.

The fall in revenue was larger than Apple's 46.3%, and Nintendo was never close to the edge. It could afford to keep its developers and wait for the next console. The Switch went on sale in March 2017, and revenue more than doubled to ¥1,056 billion in the year to March 2018 and reached ¥1,201 billion in the year to 31 March 2019.

Apple in 1997 had two and a half months of revenue in cash and almost $1 billion of debt, so it had to cut first and build later. In both cases a new product brought the growth, and the cash on hand decided what the company had to give up while it waited. For a company whose sales are falling I would therefore read three lines before the income statement: cash net of debt in months of revenue, inventory in days of cost of sales, and the costs below gross profit against gross profit itself. At Apple the first was under one month in September 1997 and the third was 178%. A year later costs were 82% of gross profit, and the survival part was done. Nothing in those three lines says whether the next product will sell.

### Data and method

**Source:** the annual income statements, balance sheets and cash flow statements of Apple for the fiscal years 1990 to 2007, with its income statements up to fiscal 2026, and of Nintendo for the fiscal years to March 2006 to March 2019, and the daily closing prices of Apple and the S&P 500 from 1995 to 2007, all from FinancialModelingPrep. The dated events, the number of employees, the terms of the agreement with Microsoft and the sales of the iPod come from Apple's annual reports on Form 10-K, listed under Further reading. The number of Wii U consoles comes from Nintendo's [dedicated video game sales units](https://www.nintendo.co.jp/ir/en/finance/hard_soft/index.html){:target="_blank"}.

**How the series is built:** Apple's fiscal year ends on the last Saturday of September, and Nintendo's on 31 March. The statements are as reported at the time. The share prices are adjusted for the later share splits and not for dividends. Apple paid none between 1996 and 2007.

**What I did to it:** margins are gross profit and operating income divided by revenue. The costs below gross profit are gross profit less operating income. Days of inventory is the inventory at the end of the fiscal year divided by that year's cost of sales, times 365. Cash in months of revenue is cash and short-term investments divided by the revenue of that year, times 12. Both share price lines are set to 100 on 5 August 1997. Nintendo's figures are converted to billions of yen, and its fiscal years are named after the year in which they end.

**Limits:** annual statements show the result of the cuts and not which cut did what. The costs below gross profit include restructuring charges and, in 1997, a write-off for the purchase of NeXT, so the fall between 1997 and 1998 overstates the fall in running costs. Inventory at the end of a year is one day's count and can differ from the average of the year. The reason I give for the importance of the Office commitment is a reading and cannot be tested with these numbers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Apple Computer, "[Annual Report on Form 10-K for the fiscal year ended September 26, 1997](https://www.sec.gov/Archives/edgar/data/320193/0001047469-97-006960.txt){:target="_blank"}" (December 1997), with the loss, the agreement with Microsoft, the purchase of NeXT and the change of chief executive. Apple Computer, "[Annual Report on Form 10-K for the fiscal year ended September 25, 1998](https://www.sec.gov/Archives/edgar/data/320193/0001047469-98-044981.txt){:target="_blank"}" (December 1998), for the return to profit, the inventory and the iMac. Apple Inc., "[Annual Report on Form 10-K for the fiscal year ended September 29, 2007](https://www.sec.gov/Archives/edgar/data/320193/000104746907009340/0001047469-07-009340.txt){:target="_blank"}" (November 2007), for the sales of the iPod.

{% include ft-charts-script.html %}

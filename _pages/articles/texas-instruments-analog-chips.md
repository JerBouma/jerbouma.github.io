---
title: "Texas Instruments Bet on Analog: The Margin Nearly Doubled"
seo_title: "Texas Instruments: From Calculators to Analog Chips"
date: 2033-05-31 15:00:00 +0200
last_modified_at: 2034-02-07
permalink: /articles/texas-instruments-analog-chips
excerpt: "Texas Instruments left home computers, defence electronics, memory chips and phone chips to make analog chips. Its gross margin went from about a third of revenue in the mid-1990s to 58% in 2015, on about the same sales."
description: "How Texas Instruments went from calculators and home computers to analog chips: the 1983 exit, the sales of defence and memory, margins, factories and shares."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The company that put a calculator in every school bag lost a price war over home computers in 1983. Over the next thirty years it sold or closed almost everything that made it famous and kept the dullest chips it had."
cover:
  image: /assets/images/articles/texas-instruments-analog-chips/cover.jpg
  alt: "Six Texas Instruments pocket calculators from the 1970s with red LED displays, laid in a half circle on a light wooden table."
  credit: "TI Calculator Spread, Jamie Cox, 2009, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:TI_Calculator_Spread.jpg"
  position: "50% 50%"
  creator: "Jamie Cox"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In 1979 Texas Instruments started selling a home computer, the TI 99/4, for $1,150. Four years later it was selling the successor, the 99/4A, for less than $100, in a price war with Commodore that it could not win. Commodore's machine was newer and cheaper to build, and TI was by then probably losing money on every computer it sold. After an operating loss of $330 million in the third quarter of 1983, TI said in the last week of October that it would leave the home computer market.[^cc]

How does a company that made its name with calculators and gadgets end up as one of the most profitable chipmakers in the world? Texas Instruments did it by leaving almost every business that was not analog chips: home computers in 1983, defence electronics in 1997, memory chips in 1998 and chips for smartphones in 2012. By 2015 it kept 58 cents of every dollar of sales after the cost of making its products, against about 34 cents in the mid-1990s. The figures are TI's accounts from 1985 to 2025 and its share price from 1980 to 2025.

## Investors Cheered the Exit

The price war showed up in the share price long before TI gave up. In June 1983, with the price cuts still going on, the company warned of a loss of about $100 million for the second quarter.[^compute] Four months later it announced the exit:

{% capture code_1983 %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TXN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1981-12-31", end_date="1984-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# Texas Instruments and the S&P 500 = 100 at the close of 31 December 1981
rebased = close / close.loc["1981-12-31"] * 100
```
{% endcapture %}
{% include ft-chart.html id="txn-1983" src="/assets/data/article-charts.json" label="Share price of Texas Instruments against the S&P 500, 1982 to 1984" code=code_1983 mcp="What were the daily closing prices of Texas Instruments (TXN) and the S&P 500 (^GSPC) from 31 December 1981 to 31 December 1984, rebased to 100 on 31 December 1981, and what were TXN's daily returns on 13 June and 31 October 1983?" %}

**The shares lost a quarter of their value on the day after the loss warning, and gained more than a fifth on the day after TI said it would stop selling home computers.** In June the S&P 500 was rising. Within two days TI's shares had lost about a third, and they kept falling through the summer as the price cuts went on. On the last day of October the market clearly saw the exit as good news.

My reading is that investors cared more about the chips than about the computers. TI made chips for other companies' products, and every computer it sold below cost took money away from that business. Leaving the market meant one large loss in the autumn of 1983, while staying in it would have meant more losses for as long as the price war lasted.

## Defence and Memory Went

The real change came in the 1990s. In January 1997 TI agreed to sell its defence electronics business, which made radar and missile guidance systems, to Raytheon for $2.95 billion.[^st] A year and a half later it sold its memory chip business to Micron. Memory chips are a commodity: their prices rise and fall with every swing in supply. When the Micron sale was completed in October 1998, chief executive Tom Engibous said TI was "turning the page on TI history" and becoming a company of digital signal processors and analog chips.[^micron] Revenue from 1994, the first year without defence in TI's restated accounts:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TXN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()
segments = toolkit.get_revenue_product_segmentation()

revenue = income.loc["Revenue", "1994":"2015"]
by_segment = segments.loc[:, "2011":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="txn-revenue" src="/assets/data/article-charts.json" label="Revenue of Texas Instruments, 1994 to 2015, and by product line, 2011 to 2025" code=code_revenue mcp="What was the yearly revenue of Texas Instruments (TXN) from 1994 to 2015, and its revenue by segment (Analog, Embedded Processing, Wireless and other) from 2011 to 2025?" %}

**After twenty years of selling businesses, revenue was about the same: around $13 billion in 2015 against $11 billion in 1995.** TI sold its car and industrial sensors to Bain Capital in 2006, and in 2011 it made its biggest move in the other direction: it bought National Semiconductor, an analog chipmaker, for $6.5 billion in cash.[^nsm] In 2012 it stopped making chips for smartphones and tablets, a market where large customers were starting to design their own.[^tenk12] Analog chips went from under half of TI's revenue in 2011 to about two thirds in 2015.

## Analog Chips Nearly Doubled the Gross Margin

An analog chip deals with the real world: it turns sound, heat, pressure or light into signals, and manages the power in anything from a car to a factory robot. TI sold more than 100,000 different chips, and its high-performance analog products often stay on the market for more than ten years.[^tenk13] A chip that a car maker designs into a model keeps selling for as long as that model is built. The margins show what that is worth:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TXN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()

revenue = income.loc["Revenue", "1985":"2025"]
gross_margin = income.loc["Gross Profit", "1985":"2025"] / revenue
operating_margin = income.loc["Operating Income", "1985":"2025"] / revenue
```
{% endcapture %}
{% include ft-chart.html id="txn-margins" src="/assets/data/article-charts.json" label="Gross and operating margin of Texas Instruments, 1985 to 2015 and 1985 to 2025" code=code_margins mcp="What were the gross margin and the operating margin of Texas Instruments (TXN) in each year from 1985 to 2025?" %}

**In the five years to 1998 TI kept on average about 34 cents of every dollar of sales after the cost of making its products, and in 2015 it kept 58.** The operating margin, which is what is left after research, sales and overheads as well, went from about 7% to 33% over the same years. Before that, with calculators, defence and memory chips under one roof, TI had an operating loss in three of the seven years from 1985 to 1991. The dip in 2011 and 2012 came in the years it took over National Semiconductor and closed down its phone chips.

In 2025 Texas Instruments had revenue of $17.7 billion, of which analog chips were close to four fifths, and a gross margin of 57%. That is well below the record of almost 69% in 2022, when chips were scarce after the pandemic, and about where it was in 2015.

## Old Factories, Then New Ones

The higher margin also came from the factories. A memory chip needs the newest and most expensive production lines to keep up, while most analog chips can be made on older equipment for many years. TI did spend on one new factory: in 2009, in the middle of the financial crisis, it bought the equipment of a bankrupt Qimonda factory in the United States for $172.5 million and put most of it in a new plant in Richardson, Texas. It was the first factory in the world to make analog chips on 300-millimetre silicon wafers, which give more chips per wafer and so a lower cost per chip.[^tenq] Capital spending as a share of revenue:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TXN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()
cash_flow = toolkit.get_cash_flow_statement()

revenue = income.loc["Revenue", "1989":"2025"]
capex_share = -cash_flow.loc["Capital Expenditure", "1989":"2025"] / revenue
free_cash_flow = cash_flow.loc["Free Cash Flow", "1989":"2025"]
paid_out = -(cash_flow.loc["Dividends Paid", "1989":"2025"] + cash_flow.loc["Common Stock Purchased", "1989":"2025"])
```
{% endcapture %}
{% include ft-chart.html id="txn-cash" src="/assets/data/article-charts.json" label="Capital spending of Texas Instruments as a share of revenue and free cash flow, 1989 to 2025" code=code_cash mcp="What were the capital expenditure, free cash flow, dividends paid and share buybacks of Texas Instruments (TXN) in each year from 1989 to 2025, and capital expenditure as a share of revenue?" %}

**From 1989 to 2001 TI spent on average about 14% of its revenue on factories and equipment, and from 2012 to 2020 less than 5%.** In 2015 it had free cash flow, the cash left after that spending, of $3.7 billion, close to 29% of revenue. In most years from 2012 to 2020 it paid out more than its free cash flow to shareholders as dividends and share buybacks.

From 2021 the spending went up again. TI bought a factory from Micron in Lehi, Utah, and started building new ones in Texas, to make more of its chips itself on 300-millimetre wafers. From 2023 to 2025 it spent more than a quarter of its revenue on factories each year. In 2025 its free cash flow was $2.6 billion, less than half of the $6.3 billion of 2021.

## The Shares Beat the Market, Slowly

For a long time the shareholders did not see much of the new strategy. The S&P 500 did better than TI's shares from 1985 to 1997. Then came the internet boom, and TI's chips for mobile phones and modems made it one of the stock market's favourites:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TXN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-12-31", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# Texas Instruments and the S&P 500 = 100 at the close of 31 December 1984
rebased = close / close.loc["1984-12-31"] * 100
to_2015 = rebased.loc[:"2015-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="txn-price" src="/assets/data/article-charts.json" label="Share price of Texas Instruments against the S&P 500, 31 December 1984 set to 100, 1985 to 2015 and 1985 to 2025" code=code_price mcp="What were the daily closing prices of Texas Instruments (TXN) and the S&P 500 (^GSPC) from 31 December 1984 to 31 December 2025, rebased to 100 on 31 December 1984?" %}

**From the end of 1984 to the end of 2015 TI's shares rose about 22 times, against about 12 times for the S&P 500.** Most of that lead came from the boom, and much of it was lost again: from March 2000 to October 2002 the shares fell by more than four fifths. At the end of 2015 they were still more than 40% below their peak of 2000. From the low of 2002 to the end of 2015, the years of the analog strategy, they rose about four times, against two and a half times for the S&P 500.

At the end of December 2025 a TI share cost about $173. Over the ten years from the end of 2015 the shares rose a little more than three times, slightly less than the S&P 500, without counting dividends.

## Then and Now: Infineon Leaves Memory

Infineon, the German chipmaker that Siemens listed in 2000, went down the same road a decade later. It put its memory chips into a separate company, Qimonda, and listed it in New York in August 2006. Qimonda filed for insolvency in January 2009, when memory prices had collapsed. Infineon then sold its phone chip business to Intel and kept chips for cars, power supplies and security, all products with long lives:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IFX.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2020-12-31")

# Infineon's fiscal year ends on 30 September
income = toolkit.get_income_statement()
revenue = income.loc["Revenue", "2007":"2019"]
gross_margin = income.loc["Gross Profit", "2007":"2019"] / revenue
operating_margin = income.loc["Operating Income", "2007":"2019"] / revenue

# share price against the DAX, 9 August 2006 = 100
prices = Toolkit(["IFX.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-08-09", end_date="2019-12-30", benchmark_ticker="^GDAXI")
close = prices.get_historical_data()["Close"]
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="txn-then-now" src="/assets/data/article-charts.json" label="Infineon's gross and operating margin, fiscal years 2007 to 2019, and its share price against the DAX from 9 August 2006 to 30 December 2019" code=code_then_now mcp="What were the gross margin and operating margin of Infineon (IFX.DE) in each fiscal year from 2007 to 2019, and its daily closing prices and those of the DAX (^GDAXI) from 9 August 2006 to 30 December 2019, rebased to 100 on 9 August 2006?" %}

**Infineon's operating margin went from about 3% in the year to September 2007 to between 9% and 19% in every year from 2010 to 2019.** On the way it came close to the edge: in March 2009 its shares had lost about 95% of their value since Qimonda's listing. By the end of 2019 they stood at almost three times their price on the day of that listing, ahead of the DAX, which includes dividends.

Both companies left businesses where they had to win on price every year and kept the chips that customers design in and then buy for years. For a chipmaker like this I would look at the gross margin and at capital spending as a share of revenue first. A falling margin means prices are under pressure, and high spending means the cash for shareholders has to wait.

[^cc]: [David H. Ahl, "Texas Instruments", Creative Computing, vol. 10, no. 3, March 1984, p. 30](https://www.atarimagazines.com/creative/v10n3/30_Texas_Instruments.php){:target="_blank"}
[^compute]: [Editor's Notes, COMPUTE!, issue 39, August 1983, p. 6](https://www.atarimagazines.com/compute/issue39/182_1_EDITORS_NOTES.php){:target="_blank"}
[^st]: [The Seattle Times, "Raytheon to buy TI's defense business: $2.95 billion deal comes amid flurry of takeovers", 6 January 1997](https://archive.seattletimes.com/archive/19970106/2517434/raytheon-to-buy-tis-defense-business----295-billion-deal-comes-amid-flurry-of-takeovers){:target="_blank"}
[^micron]: [Texas Instruments and Micron Technology, "Micron completes acquisition of TI's memory business", 1 October 1998 (Form 8-K)](https://www.sec.gov/Archives/edgar/data/0000097476/000009747698000021/0000097476-98-000021.txt){:target="_blank"}
[^nsm]: [Texas Instruments and National Semiconductor, joint press release, 4 April 2011 (Form 8-K, exhibit 99.1)](https://www.sec.gov/Archives/edgar/data/97476/000119312511088307/dex991.htm){:target="_blank"}
[^tenk12]: [Texas Instruments, Form 10-K for the year ended 31 December 2012](https://www.sec.gov/Archives/edgar/data/97476/000009747613000009/txn-12312012x10xk.htm){:target="_blank"}
[^tenk13]: [Texas Instruments, Form 10-K for the year ended 31 December 2013](https://www.sec.gov/Archives/edgar/data/0000097476/000009747614000007/txn-12312013x10xk.htm){:target="_blank"}
[^tenq]: [Texas Instruments, Form 10-Q for the quarter ended 30 September 2009](https://www.sec.gov/Archives/edgar/data/0000097476/000009747609000041/d10q.htm){:target="_blank"}

### Data and method

**Source:** Texas Instruments' (TXN) yearly income statements for 1985 to 2025, its cash flow statements for 1989 to 2025 and its revenue by segment for 2011 to 2025; Infineon's (IFX.DE) income statements for the fiscal years 2007 to 2019; and daily closing prices of Texas Instruments and the S&P 500 (^GSPC) from 1980 to 2025 and of Infineon and the DAX (^GDAXI) from 9 August 2006 to 30 December 2019; all from FinancialModelingPrep. The events follow the sources above and TI's annual reports.

**How the series is built:** TI's figures are calendar years as reported, except that TI restated 1994 to 1996 without its defence business after selling it, so the figures up to 1993 include defence and those from 1994 don't. The memory business and Sensors & Controls are in the figures until they were sold. Infineon's fiscal year ends on 30 September; its figures leave out Qimonda, and those for 2007 to 2009 still include its phone chips. Prices are adjusted for share splits and leave out dividends; the S&P 500 is a price index and the DAX a total return index.

**What I did to it:** gross margin, operating margin, capital spending and free cash flow are each as a share of revenue. The 34% average gross margin and 7% operating margin are for 1994 to 1998; in 2015 they were 58.2% and 32.9%. Capital spending averaged 13.7% of revenue from 1989 to 2001, 4.5% from 2012 to 2020 and 28.5% from 2023 to 2025. The shares fell 25.0% on 13 June 1983 and 9.5% on 14 June, and rose 22.4% on 31 October 1983. With 31 December 1984 as 100, TI stood at 2,201.6 at the end of 2015 and 6,968.6 at the end of 2025 (close $173.49), the S&P 500 at 1,222.2 and 4,093.2. TI's peak of 3 March 2000 was 3,768.2 and its low of 9 October 2002 was 531.4. With 9 August 2006 as 100, Infineon's lowest close was 4.6 on 9 March 2009 and it stood at 270.5 on 30 December 2019, the DAX at 232.3. The long price charts show the last close of each week, the 1982 to 1984 chart every day.

**Limits:** the accounts in this data start in 1985 and the cash flow statements in 1989, so the calculator years of the 1970s are told from the sources, not the numbers. The margins mix several changes at once: the businesses that were sold, the new factories, the price of chips in each year and, after 2011, the charges for National Semiconductor. The data shows the timing, not how much each one contributed.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** TI's [Form 10-K for 2013](https://www.sec.gov/Archives/edgar/data/0000097476/000009747614000007/txn-12312013x10xk.htm){:target="_blank"}, whose business section explains how analog and embedded chips are sold and made; and Infineon's [quarterly report of May 2009 (Form 6-K)](https://www.sec.gov/Archives/edgar/data/0001107457/000132693209000109/f03077e6vk.htm){:target="_blank"}, written in the months after Qimonda's insolvency.

{% include ft-charts-script.html %}

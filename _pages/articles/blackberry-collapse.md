---
title: "BlackBerry's Collapse: Its Best Year Came After the iPhone"
seo_title: "BlackBerry's Collapse: Revenue, Margins and Share Price"
date: 2031-03-04 15:00:00 +0100
last_modified_at: 2031-03-18
permalink: /articles/blackberry-collapse
excerpt: "BlackBerry's sales kept rising for four years after the iPhone, to almost $20 billion in the year to February 2011. Within six years they had fallen by more than nine tenths, and in 2016 the company stopped designing its own phones."
description: "The fall of BlackBerry (Research In Motion) from 2007 to 2016: what the iPhone did to its revenue, gross margin and share price, and Chegg after ChatGPT as a later case."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For a decade a small company from Waterloo, Ontario, made the phone that bankers, lawyers and politicians could not put down. Then the phone in everyone's pocket became a computer with a screen and no keys."
cover:
  image: /assets/images/articles/blackberry-collapse/cover.jpg
  alt: "Close-up of the keyboard of a grey BlackBerry 957 from around 2000, with small round black keys, orange numbers and symbols, and the bottom of its green screen above them."
  credit: "Blackberry RIM 957, photo by Jarek Tuszyński, CC BY 4.0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Blackberry_RIM_957_-_01.jpg"
  position: "50% 60%"
  creator: "Jarek Tuszyński"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

On 28 September 2016, BlackBerry said it would stop designing its own phones. Other companies could put its name on theirs and pay a fee for it, and BlackBerry itself would sell software to keep phones, cars and company networks secure.[^hardware] Its devices had been so hard to put down that people called them CrackBerries. At the end of 2009 about two in five smartphone users in the United States had a BlackBerry, more than any other make.[^comscore]

How does a company go from the phone everyone in business carried to no phone at all? It did not happen when Apple showed the iPhone in January 2007: BlackBerry's best year came four years later, and its shares tripled in the year and a half after that day. Then the sales fell by more than nine tenths in six years. For anyone who reads company accounts it shows how long the figures can look fine while a product falls behind: the margin went first, the sales later. The figures are the company's yearly accounts for the fiscal years to February 2004 to 2026 and its share price from the day before the iPhone to the end of 2016.

## A Phone Built for Email

Research In Motion, as the company was called until 2013, was founded in 1984 in Waterloo, Ontario, by Mike Lazaridis, an engineering student. In 1999 it brought out the BlackBerry: a pager with a small keyboard that received email the moment it was sent. Jim Balsillie, a business graduate who had joined in 1992 and ran the company together with Lazaridis, sold it to banks, law firms and governments. They liked that the messages were encrypted and that their IT department could control every device from one server in their own office.

The phone got a screen, a trackball and a camera over the years, but the idea stayed the same: email first, with a keyboard you could type on with your thumbs. By the middle of the 2000s it was the phone of Wall Street and Washington, and so important to its users that a patent case nearly switched it off. A small Virginia company, NTP, claimed that the BlackBerry used its patents, and a court in Richmond was weighing an order that could have shut down the service in the United States. In March 2006 RIM paid $612.5 million to settle.[^ntp]

## Sales Kept Rising After the iPhone

On 9 January 2007 Steve Jobs showed the iPhone: a phone that was almost all screen, with a full web browser and no keyboard at all. RIM's shares fell by about 8% that day, but its business hardly noticed. It sold more phones to consumers, BlackBerry Messenger made it popular with teenagers, and in Europe, Latin America and Asia its cheaper models sold well for years:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BB"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2002-01-01", end_date="2026-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# the Toolkit labels a fiscal year by the year it starts in; add one to name it by the
# February it ends in, as BlackBerry does (2011 = the year to 26 February 2011)
income.index = income.index + 1

# revenue and net income in billions of dollars
revenue = income["Revenue"].loc["2004":"2026"] / 1e9
net_income = income["Net Income"].loc["2004":"2017"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="bby-revenue" src="/assets/data/article-charts.json" label="Revenue and net income of BlackBerry per fiscal year to February, 2004 to 2017, and revenue to 2026, in billions of dollars" code=code_revenue mcp="What were the revenue and net income of BlackBerry (BB) in each fiscal year ending February 2004 to February 2026?" %}

**Revenue went from $6 billion in the year to February 2008 to almost $20 billion in the year to February 2011, the best year the company ever had.** Net income more than doubled over the same years, to $3.4 billion. On those figures RIM looked like a company that was winning, at a time when the iPhone had been on sale for more than three years.

The fall came quickly once it started. Revenue was down to under $7 billion in the year to February 2014, when the company lost $5.9 billion, and in the year to February 2017 it was $1.3 billion. In its fiscal year to February 2026 BlackBerry had revenue of about $550 million, less than 3% of its best year, and a small profit of $53 million.

## The Margin Went First

The gross margin is the share of revenue left after the direct cost of what was sold. It says something about pricing power: a company that sells a product people want badly can charge well above what it costs to make. BlackBerry's margin was the first figure in its accounts to show that this was no longer the case:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BB"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2002-01-01", end_date="2026-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index + 1  # name each fiscal year by the February it ends in

# gross profit as a share of revenue, fiscal 2004 to 2026
gross_margin = (income["Gross Profit"] / income["Revenue"]).loc["2004":"2026"]
```
{% endcapture %}
{% include ft-chart.html id="bby-margin" src="/assets/data/article-charts.json" label="Gross margin of BlackBerry per fiscal year to February, 2004 to 2026" code=code_margin mcp="What was the gross margin of BlackBerry (BB), gross profit divided by revenue, in each fiscal year ending February 2004 to February 2026?" %}

**BlackBerry kept about 55% of its revenue after the cost of sales in the year to February 2006, and 31% in the year to February 2013.** In the year to February 2011, its best year for sales, it was already down to 44%. To keep selling against the iPhone and the phones that ran Google's Android, RIM cut prices, moved to cheaper models and sold more of them in countries where people paid less for a phone. The growth in revenue hid a business that earned less on every device.

Its new products did not help either. The PlayBook tablet of 2011 sold poorly, and an outage that autumn left millions of users without email for about three days. In January 2012 Lazaridis and Balsillie stepped down as chief executives, after months of calls from shareholders for new leaders, and Thorsten Heins, a former Siemens manager who had been running its operations, took over.[^ceos] His answer was a new system, BlackBerry 10, with touchscreen phones of its own. It came out in January 2013, when the company also took the name of its phone, but it did not win the customers back. In September 2013 BlackBerry warned that it would take a charge of close to $1 billion on unsold phones, most of them the new Z10, and cut 4,500 jobs, about 40% of its staff.[^writedown] That charge pushed the gross margin of the year to February 2014 just below zero.

Once BlackBerry stopped making phones, the margin went to about three quarters of revenue, the level of a software company. The revenue it applied to was a fraction of what it had been.

## The Shares Lost 95% From Their Record

Investors were slower to change their minds than customers. For a year and a half after the iPhone, they paid more and more for RIM's shares:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BB"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-08", end_date="2016-12-30", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["BB", "Benchmark"]].dropna()

# both = 100 at the close of 8 January 2007, the day before Apple showed the iPhone
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="bby-price" src="/assets/data/article-charts.json" label="Share price of BlackBerry against the S&P 500, 8 January 2007 to 30 December 2016" code=code_price mcp="What were the closing prices of BlackBerry (BB) and the S&P 500 (^GSPC) at the end of each year from 2007 to 2016, set to 100 on 8 January 2007, from Yahoo Finance?" %}

**From their record of 19 June 2008 to the end of 2016, BlackBerry's shares lost about 95% of their value.** On the record day they were worth more than three times as much as the day before the iPhone. The financial crisis took them down with the market that autumn, but in 2009 and 2010 they recovered a good part of it, while the sales were still rising. The large fall came in 2011, the year revenue turned.

There was one more attempt to rescue the company. In September 2013 Fairfax Financial, a Canadian insurer that was already a large shareholder, offered to buy it for $9 a share, about $4.7 billion. In November it gave up the plan, and instead it lent the company $1 billion together with other investors. Heins left, and John Chen, who had run the software company Sybase, took over.[^fairfax] It was Chen who took BlackBerry out of phones in 2016. At the end of 2025 the share price was $3.79, about 97% below its record.

## Then and Now: Chegg After ChatGPT

Chegg, an American company that sells students answers to their homework questions and help with their studies by subscription, did very well during the pandemic. On 30 November 2022 OpenAI made ChatGPT free for anyone to use, and students found out quickly that it could answer the same questions. On the evening of 1 May 2023 Chegg said that ChatGPT was slowing the growth in new customers, and the next day its shares fell by almost half:[^chegg]

{% capture code_chegg %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CHGG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-11-29", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["CHGG", "Benchmark"]].dropna()

# both = 100 at the close of 29 November 2022, the day before ChatGPT went public
rebased = close / close.iloc[0] * 100

# revenue and operating income in millions of dollars, 2019 to 2025
statements = Toolkit(["CHGG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T.astype(float)
results = income[["Revenue", "Operating Income"]].loc["2019":"2025"] / 1e6
```
{% endcapture %}
{% include ft-chart.html id="bby-chegg" src="/assets/data/article-charts.json" label="Share price of Chegg against the S&P 500 from 29 November 2022 to 31 December 2025, and its revenue and operating income per year, 2019 to 2025" code=code_chegg mcp="What were the closing prices of Chegg (CHGG) and the S&P 500 (^GSPC) at the end of each year from 2022 to 2025, set to 100 on 29 November 2022, and the revenue and operating income of Chegg in each year from 2019 to 2025?" %}

**By the end of 2025 Chegg's shares had lost about 97% of their value since the day before ChatGPT went public, while the S&P 500 rose by almost three quarters.** Its revenue had halved, from $767 million in 2022 to $377 million in 2025.

In both stories a new product did the main job of the old one well enough, at a price the old one could not match: the iPhone did email and the web, and ChatGPT did homework answers for free. Chegg's shares fell much faster than BlackBerry's did. Both companies showed the first sign in their own figures before the sales fell: at BlackBerry the gross margin, at Chegg the number of new subscribers. For a company whose product meets a new kind of rival, a professional would watch the margin per unit sold, the growth in new customers next to total revenue, and how much of the revenue comes from customers who signed up years before.

[^hardware]: [Global News (Canadian Press), "BlackBerry to end internal hardware development in strategic shift for tech company", 28 September 2016](https://globalnews.ca/news/2968782/blackberry-to-end-internal-hardware-development-in-strategic-shift-for-tech-company/){:target="_blank"}
[^comscore]: [comScore, "comScore Reports December 2009 U.S. Mobile Subscriber Market Share", 2010](https://www.comscore.com/Insights/Press-Releases/2010/2/comScore-Reports-December-2009-U.S.-Mobile-Subscriber-Market-Share){:target="_blank"}
[^ntp]: [Computerworld, "Shutdown avoided as BlackBerry dispute is settled", 3 March 2006](https://www.computerworld.com/article/1596349/shutdown-avoided-as-blackberry-dispute-is-settled.html){:target="_blank"}
[^ceos]: [CBS News (AP), report on the co-chief executives of Research In Motion stepping down, 23 January 2012](https://www.cbsnews.com/news/blackberry-maker-co-ceos-step-down/){:target="_blank"}
[^writedown]: [BlackBerry, preliminary results for the second quarter of fiscal 2014, press release filed with the SEC, 20 September 2013](https://www.sec.gov/Archives/edgar/data/1070235/000107023513000102/pr092013.htm){:target="_blank"}
[^fairfax]: [NPR, "BlackBerry Abandons Sales Plans, Will Replace CEO", 4 November 2013](https://www.npr.org/sections/thetwo-way/2013/11/04/242946967/blackberry-abandons-sales-plans-replaces-ceo){:target="_blank"}
[^chegg]: [CNBC, report on Chegg's warning about ChatGPT and the fall in its shares, 2 May 2023](https://www.cnbc.com/2023/05/02/chegg-drops-more-than-40percent-after-saying-chatgpt-is-killing-its-business.html){:target="_blank"}

### Data and method

**Source:** the yearly accounts of BlackBerry (ticker BB) for its fiscal years to February 2004 to 2026 and of Chegg (CHGG) for 2019 to 2025 are from FinancialModelingPrep. Daily closing prices of BlackBerry and the S&P 500 (^GSPC) from 8 January 2007 to 31 December 2025, and of Chegg and the S&P 500 from 29 November 2022 to 31 December 2025, are from Yahoo Finance. The market share, the dates of the events and the terms of the deals follow the reports and filings in the sources.

**How the series is built:** BlackBerry's fiscal year runs from March to the end of February, and I name it by the year it ends in, as the company does: fiscal 2011 is the year to 26 February 2011. The Toolkit labels it by the year it starts in, so the code adds one year. Gross margin is gross profit divided by revenue. Chegg's year is the calendar year.

**What I did to it:** the share prices are set to 100 at the close of 8 January 2007 (BlackBerry and the S&P 500) and 29 November 2022 (Chegg and the S&P 500). BlackBerry's revenue was $6.03 billion in fiscal 2008, $19.91 billion in fiscal 2011, $6.81 billion in fiscal 2014, $1.31 billion in fiscal 2017 and $0.55 billion in fiscal 2026; its net income $3.41 billion in fiscal 2011, -$5.87 billion in fiscal 2014 and $0.05 billion in fiscal 2026. Its gross margin was 55.2% in fiscal 2006, 31.0% in fiscal 2013, -0.6% in fiscal 2014 and 76.2% in fiscal 2026. Its shares closed at 92.1 on 9 January 2007, 311.4 on 19 June 2008 and 14.5 at the end of 2016, against 99.9, 95.0 and 158.5 for the S&P 500; the last close of 2025 was $3.79, 97.4% below the record close of $147.55. Chegg's shares fell 48.4% on 2 May 2023 and ended 2025 at 3.3, against 173.0 for the S&P 500.

**Limits:** FinancialModelingPrep's figures can differ a little from the company's own presentation, and they are not restated for businesses BlackBerry bought or sold later. The prices are adjusted for splits and show changes, not the prices traded at the time, and neither company paid dividends. The data shows the timing of the fall, not its cause: how much came from the iPhone, from Android, from BlackBerry's own products or from the way it was run is my reading of the events.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Jacquie McNish and Sean Silcoff (2015), *Losing the Signal: The Untold Story Behind the Extraordinary Rise and Spectacular Fall of BlackBerry*, HarperCollins; Clayton M. Christensen (1997), *The Innovator's Dilemma: When New Technologies Cause Great Firms to Fail*, Harvard Business School Press; and Mary Tripsas and Giovanni Gavetti (2000), "Capabilities, Cognition, and Inertia: Evidence from Digital Imaging", *Strategic Management Journal* 21(10-11), 1147-1161.

{% include ft-charts-script.html %}

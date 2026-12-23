---
title: "Target's Canada Exit: Its Only Yearly Loss Since 1985"
seo_title: "Target Canada: Why Target Left Canada in 2015 and What It Cost"
date: 2033-05-03 15:00:00 +0200
last_modified_at: 2033-12-27
permalink: /articles/target-canada-exit
excerpt: "Target opened 133 stores in Canada in under two years and closed all of them in January 2015. Canada cost it about $5.1 billion after tax and gave Target a net loss of $1.6 billion for the year, its only yearly loss in the accounts since 1985."
description: "Why Target failed in Canada: the Zellers leases, empty shelves, the January 2015 exit and the $5.1 billion it cost, with Target's net income, margins and share price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Target wanted a whole country at once. It bought the leases of a tired discount chain, filled the country with stores in less than two years, and found out what happens when the shelves are empty from the start."
cover:
  image: /assets/images/articles/target-canada-exit/cover.jpg
  alt: "A row of red checkout counters in a brightly lit Target store in Canada, with no customers waiting at any of them."
  credit: "Target Canada, Centrepoint Mall, Raysonho @ Open Grid Scheduler / Grid Engine, 2013, cropped, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:TargetCanada.JPG"
  position: "50% 45%"
  creator: "Raysonho @ Open Grid Scheduler / Grid Engine"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 15 January 2015 Target said it would close every one of its 133 stores in Canada, less than two years after the first three had opened in Ontario. About 17,600 people would lose their jobs. Brian Cornell, chief executive for barely five months, explained the decision in one sentence: "we were unable to find a realistic scenario that would get Target Canada to profitability until at least 2021."[^exit]

How much can a failed expansion cost a company that earns most of its money at home? For Target the bill was about $5 billion after tax over three years. It turned the year of the exit into a net loss, the only yearly loss in its accounts since 1985. The figures are Target's yearly accounts from 2008 to the year to January 2026 and its share price from 2011 to 2025.

## A Whole Country Through One Deal

Most retailers enter a new country slowly, a few stores at a time, to learn what customers there want. Target took a shortcut. In January 2011 it agreed to pay C$1.825 billion for the leases of up to 220 stores of Zellers, a tired Canadian discount chain owned by Hudson's Bay Company.[^zellers] The plan was to open 100 to 150 Target stores in 2013 and 2014, mostly in those buildings.

Canada looked like a safe first step abroad. Many Canadians already knew Target from shopping trips across the border, and the company had no stores outside the United States. Buying a ready-made network of sites in shopping malls meant it could be in every province within a couple of years, instead of the decade it would take to build stores one at a time. Going that fast meant the warehouses and the computer systems had to work from the first day.

## Empty Shelves on Opening Day

The first three stores opened on 5 March 2013, and dozens more followed within months.[^pilot] Shoppers found shelves in some stores empty, because goods were stuck in the supply chain, and prices that were higher than in the American stores they knew.[^pbs] By the end of the year Target was selling off the stock that had piled up in its Canadian warehouses, for hardly more than it had paid for it.

**In its first year Target's Canadian business sold $1.3 billion of goods and lost $941 million before interest and tax, about 70 cents for every dollar it sold.**[^q4] Part of that was the cost of opening so many stores at once. Next to that, stores that sold this little could not carry their rent. Investors drew their own conclusions:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TGT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# Target and the S&P 500 = 100 at the close of 12 January 2011, the day before the Zellers deal
rebased = close.loc["2011-01-12":] / close.loc["2011-01-12"] * 100
to_2015 = rebased.loc[:"2015-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="tgc-price" src="/assets/data/article-charts.json" label="Share price of Target against the S&P 500, 12 January 2011 set to 100, 2011 to 2015 and 2011 to 2025" code=code_price mcp="What were the daily closing prices of Target (TGT) and the S&P 500 (^GSPC) from 12 January 2011 to 31 December 2025, rebased to 100 on 12 January 2011?" %}

From the day the first stores opened to February 2014, Target's shares lost about a sixth of their value while the S&P 500 gained about as much. Canada was not the only reason. In December 2013 Target confirmed that thieves had stolen the payment card data of millions of customers in its American stores, which hit sales at home during the Christmas season. Both problems were on the desk of the chief executive, Gregg Steinhafel. On 5 May 2014 the board announced that he had stepped down, effective immediately, and Cornell, who came from PepsiCo, took over that summer.[^8k]

## Closing Cost More Than Opening

Cornell gave Canada a few more months. Over the summer Target promised to keep its Canadian shelves stocked and its prices in line with its rivals, but the losses kept coming. In January 2015 Target Canada asked an Ontario court for protection from its creditors, and Target wrote off what it had put into the country:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TGT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2017-06-30")

income = toolkit.get_income_statement()

# fiscal years from February to January, shown under the year in which they start; Canada is discontinued operations
rest_of_target = income.loc["Net Income from Continuing Operations", "2008":"2016"] / 1e9
canada = income.loc["Net Income from Discontinued Operations", "2008":"2016"] / 1e9
net_income = income.loc["Net Income", "2008":"2016"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="tgc-income" src="/assets/data/article-charts.json" label="Target's net income from Canada and from the rest of the company, fiscal years 2008 to 2016" code=code_income mcp="What were the net income, net income from continuing operations and net income from discontinued operations of Target (TGT) in each fiscal year from 2008 to 2016?" %}

**In the year to January 2015 Canada cost Target about $4.1 billion after tax, enough to turn $2.4 billion of profit in the rest of the company into a net loss of $1.6 billion.** Over three years, from the costs before opening to the write-off, Canada lost Target about $5.1 billion after tax. That is close to two years of the profit its American stores made at the time.

By the end of 2014, before the announcement, Target's shares had already won back their whole fall since the first stores opened, as investors expected the new chief executive to stop the losses one way or another. On the day of the announcement they closed 1.8% higher, while the S&P 500 fell. The write-off was large, even for a company of Target's size, but the money had already been spent. For shareholders the exit meant that the yearly losses in Canada would stop.

## What Was Left Was the American Business

Leaving Canada stopped the losses there, and the American stores had to carry Target on their own. The operating margin, operating profit as a share of sales, shows what a retailer keeps from its sales after paying for the goods, the staff and the stores:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TGT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2026-06-30")

income = toolkit.get_income_statement()

# the year to January 2026 needs an end date after it; fiscal years are shown under the year in which they start
revenue = income.loc["Revenue", "2008":"2025"]
operating_margin = income.loc["Operating Income", "2008":"2025"] / revenue
revenue_billions = revenue / 1e9
```
{% endcapture %}
{% include ft-chart.html id="tgc-margin" src="/assets/data/article-charts.json" label="Target's operating margin and revenue, fiscal years 2008 to 2025" code=code_margin mcp="What were the revenue and operating income of Target (TGT) in each fiscal year from 2008 to 2025, and its operating margin?" %}

**Target's operating margin was about 6% in the year of the exit and, after two slightly better years, fell to about 5.5% in 2018.** In those years Target cut prices, paid its staff more and spent billions on its stores and its website, while sales hardly grew. The pandemic changed that, as shoppers who stayed close to home bought far more at Target, and in the year to January 2022 its sales passed $100 billion and its margin reached about 8.4%. That did not last: in 2022 Target had to sell off the stock it had built up for that demand at lower prices.

In the year to January 2026 Target sold about $105 billion of goods, with an operating margin of about 4.9% and a net profit of $3.7 billion.

At the end of December 2025 its shares were less than twice as high as on the day before the Zellers deal, while the S&P 500 was more than five times as high. They were also well under half of their peak of November 2021. Canada explains little of that later path. What it did show early on is how much Target's value depends on running its own stores well.

## Then and Now: Walmart Leaves Brazil

Three years after Target's exit, Walmart made a similar decision about Brazil, where it had been since 1995. On 4 June 2018 it agreed to sell 80% of Walmart Brazil to the private equity firm Advent International and to keep the rest. Walmart warned that the sale would cost it about $4.5 billion. Much of that came from the fall of the Brazilian real, an exchange loss that had built up in its accounts over the years and would now be booked.[^brazil] The loss showed up in the next quarter:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2020-06-30", quarterly=True)

# net income per fiscal quarter, in billions of US dollars (Walmart's year runs from February to January)
net_income = toolkit.get_income_statement().loc["Net Income", "2017Q1":"2019Q4"] / 1e9

# Walmart and the S&P 500 = 100 at the close of 31 May 2018
prices = Toolkit(["WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2018-12-31", benchmark_ticker="^GSPC")
close = prices.get_historical_data()["Close"]
rebased = close.loc["2018-05-31":] / close.loc["2018-05-31"] * 100
```
{% endcapture %}
{% include ft-chart.html id="tgc-then-now" src="/assets/data/article-charts.json" label="Walmart's net income per quarter, 2017 to 2019, and its share price against the S&P 500 in 2018, 31 May 2018 set to 100" code=code_then_now mcp="What was the quarterly net income of Walmart (WMT) from the first quarter of fiscal 2017 to the fourth quarter of fiscal 2019, and the daily closing prices of Walmart and the S&P 500 (^GSPC) from 31 May to 31 December 2018, rebased to 100 on 31 May 2018?" %}

**In the quarter to July 2018 Walmart booked a $4.8 billion loss on the Brazil sale before tax and reported a net loss of $861 million, and on the day it did so its shares rose 9%.**[^wmtq2] That rise came from the American stores, where sales in stores open at least a year grew faster than in any quarter for more than ten years. As with Target, investors looked through a large write-off of money that was already gone, and Walmart made a profit in each of the next six quarters. At the end of 2018 its shares were above their level before the sale was announced, while the S&P 500 had fallen over the same months.

There is one important difference. Target's loss came from stores it had just built and could not run, while much of Walmart's was an old currency loss. It had already been taken off the company's equity, the shareholders' part of the balance sheet, and now only moved to the income statement. In both cases the write-off on leaving the country was the bill for years of losses, paid once. With a retailer that expands abroad, I would watch the operating profit or loss of the foreign business from the first year. Target reported Canada separately, and those figures showed the size of the problem a year before the exit.

[^zellers]: [Target, "Target Corporation to Acquire Interest in Canadian Real Estate from Zellers Inc., a Subsidiary of Hudson's Bay Company", 13 January 2011](https://corporate.target.com/press/release/2011/01/target-corporation-to-acquire-interest-in-canadian-real-estate-from-zellers-inc-,-a-subsidiary-of-hu){:target="_blank"}
[^pilot]: [Target, "Target Announces Opening of Three Pilot Stores in Ontario", 4 March 2013](https://corporate.target.com/press/release/2013/03/target-announces-opening-of-three-pilot-stores-in-ontario){:target="_blank"}
[^pbs]: [PBS NewsHour, "Target shutting down in Canada after only two years", 15 January 2015](https://www.pbs.org/newshour/economy/target-shutting-canada-two-years){:target="_blank"}
[^q4]: [Target, "Target Reports Fourth Quarter and Full-Year 2013 Earnings", 26 February 2014](https://corporate.target.com/press/release/2014/02/target-reports-fourth-quarter-and-full-year-2013-earnings){:target="_blank"}
[^8k]: [Target Corporation, Form 8-K, 5 May 2014](https://www.sec.gov/Archives/edgar/data/27419/000110465914034312/a14-11908_18k.htm){:target="_blank"}
[^exit]: [Target, "Target Corporation Announces Plans to Discontinue Canadian Operations", 15 January 2015](https://corporate.target.com/press/release/2015/01/target-corporation-announces-plans-to-discontinue-canadian-operations){:target="_blank"}
[^brazil]: [Walmart, "Advent International to Acquire Majority Stake in Walmart Brazil", 4 June 2018](https://corporate.walmart.com/news/2018/06/04/advent-international-to-acquire-majority-stake-in-walmart-brazil){:target="_blank"}
[^wmtq2]: [Walmart, earnings release for the quarter ended 31 July 2018 (exhibit 99.1 to Form 8-K), 16 August 2018](https://stock.walmart.com/sec-filings/all-sec-filings/content/0000104169-18-000081/earningsrelease-7312018.htm){:target="_blank"}

### Data and method

**Source:** daily closing prices of Target (TGT) and the S&P 500 (^GSPC) from 12 January 2011 to 31 December 2025 and of Walmart (WMT) from 31 May to 31 December 2018; Target's yearly income statements for the fiscal years 2008 to 2025 (and from 1985 for the check on loss years); Walmart's quarterly income statements for its fiscal quarters of 2017 to 2019; all from FinancialModelingPrep. The Canadian segment's sales and operating result for 2013 come from Target's results release of 26 February 2014; the deal, the store openings, the exit and Walmart's Brazil sale follow the sources above.

**How the series is built:** Target's fiscal year ends on the Saturday nearest to 31 January and is shown under the year in which it starts, so 2014 is February 2014 to January 2015; Target itself calls this fiscal 2014. After the exit Target restated its accounts with Canada as discontinued operations, so the earlier years in the net income chart are the restated figures, and operating margin and revenue are those of the business without Canada. Walmart's quarters are named after the year in which its fiscal year starts, so Q2 2018 is May to July 2018 (Walmart's fiscal 2019); its net income is the part attributable to Walmart. Prices are adjusted for share splits and leave out dividends; the S&P 500 is a price index.

**What I did to it:** the share prices are set to 100 at the close of 12 January 2011 for Target and of 31 May 2018 for Walmart; the long tab shows the last close of each week. Target stood at 119.8 on 4 March 2013 and 99.3 at its low of 5 February 2014 (−17.1%), when the S&P 500 had gained 14.8% since 4 March 2013; it was 136.9 at the end of 2014, 176.3 on 31 December 2025 and 480.4 at its peak of 16 November 2021, against 532.3 for the S&P 500 at the end of 2025. It fell 3.45% on 5 May 2014 and rose 1.80% on 15 January 2015, when the S&P 500 fell 0.92%. Canada's losses after tax (discontinued operations) were $0.316 billion in fiscal 2012, $0.723 billion in 2013 and $4.085 billion in 2014, $5.124 billion in total; continuing operations earned $2.449 billion in 2014 and net income was −$1.636 billion, the only negative year from 1985 to 2025 in the data. The 2013 segment figures ($1.3 billion of sales, −$941 million of operating profit) are before tax and before the restatement. In January 2015 Target expected about $5.4 billion of pre-tax losses on discontinued operations for the quarter; in its results for the year it booked a pre-tax impairment loss and other charges of $5.105 billion. The operating margin was 7.61% in fiscal 2012, 6.25% in 2014, 5.45% in 2018, 8.44% in 2021 and 4.88% in 2025, on revenue of $104.8 billion. Walmart's net income was −$0.861 billion in Q2 2018 and between $1.71 billion and $4.14 billion in the other quarters from Q1 2017 to Q4 2019; it rose 9.34% on 16 August 2018 and stood at 112.9 on 31 December 2018, against 92.7 for the S&P 500.

**Limits:** the restated accounts show what Canada cost after tax, not how much of it was rent, stock sold at a loss or the write-off itself. Share prices move on many things at once: the fall in 2013 and early 2014 also carries the card data breach and weak sales in the American stores, and Walmart's rise in August 2018 came from its American sales.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Target's [results for the fourth quarter and full year 2014](https://corporate.target.com/press/release/2015/02/target-reports-fourth-quarter-and-full-year-2014-earnings){:target="_blank"}, with the final charge for Canada and the restated discontinued operations; and Walmart's [results release for the quarter to July 2018](https://corporate.walmart.com/news/2018/08/16/walmart-u-s-q2-comps1-grew-4-5-and-walmart-u-s-ecommerce-sales-grew-40-q2-gaap-net-loss-per-share-of-0-29-adjusted-eps2-of-1-29){:target="_blank"}, with the loss on Walmart Brazil.

{% include ft-charts-script.html %}

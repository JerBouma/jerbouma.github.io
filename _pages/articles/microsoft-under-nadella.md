---
title: "Microsoft Under Nadella: How the Cloud Re-Rated the Shares"
seo_title: "Microsoft Under Nadella: Cloud Growth and the Share Price"
date: 2027-11-30 15:00:00 +0100
last_modified_at: 2027-06-01
permalink: /articles/microsoft-under-nadella
excerpt: "Satya Nadella took over a Microsoft whose shares had gone nowhere since 1999. Ten years later the cloud was the largest part of its business, and investors paid far more for each dollar it earned."
description: "Microsoft under Satya Nadella in numbers: server and cloud grew to 40% of revenue, operating margin reached 45% and the P/E rose from 16 to 38 by June 2024."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "By 2014 people did more and more of their computing on phones and tablets that did not run Windows. Microsoft gave the job of chief executive to the engineer who ran its servers."
cover:
  image: /assets/images/articles/microsoft-under-nadella/cover.jpg
  alt: "A long row of grey and green data centre halls with cooling units and exhaust stacks behind a black steel fence, next to an empty road and a strip of grass under a cloudy sky."
  credit: "Microsoft Data Center Middenmeer, the Netherlands, Hay Kranen, September 2023, CC BY 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Microsoft_Data_Center_Middenmeer,_the_Netherlands_-_2.jpg"
  position: "50% 45%"
  creator: "Hay Kranen"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

By the beginning of 2014 the computer had moved into people's pockets. Almost none of the phones and tablets that people now used ran Windows, and the PC market that Microsoft had been built on had stopped growing. Microsoft's shares were still below their record of December 1999, and in the summer of 2013 Steve Ballmer, chief executive since 2000, had said he would retire once a successor was found.

Early in February 2014 the board chose Satya Nadella. He was an engineer who had joined Microsoft in 1992 and ran its Cloud and Enterprise group, the part of the company that sold server software to businesses and had built the data centres behind Bing, Xbox and Office. Bill Gates stepped down as chairman to advise him on technology.[^nadella] How does a company whose shares have stood still for 14 years get investors to pay for its growth again? I follow that question through Microsoft's share price from 2014 and its annual accounts for the fiscal years ending in June, from 2010 to 2024.

## The Market Took a While to Believe It

Nadella's first months were not a turning point for the shares, and to investors Microsoft still looked like the PC company it had been. Microsoft and the S&P 500, both set to 100 on the last close before his appointment:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# set to 100 on 3 February 2014, the last close before Nadella's appointment
rebased = prices / prices.loc["2014-02-03"] * 100
end_of_fiscal_2024 = rebased.loc["2024-06-28"]

# the first tab stops at the end of the fiscal year to June 2024, the third runs to the end of 2025
to_june_2024 = rebased.loc[:"2024-06-30"]
end_of_2025 = rebased.loc["2025-12-31"]

market_value = toolkit.ratios.get_market_cap().loc[:, :"2024"]
```
{% endcapture %}
{% include ft-chart.html id="msn-price" src="/assets/data/article-charts.json" label="Share price of Microsoft and the S&P 500, weekly closing prices with 3 February 2014 set to 100, January 2014 to June 2024 and to December 2025, and Microsoft's market value per fiscal year to June, 2010 to 2024" code=code_price mcp="What were the daily closing prices of Microsoft (MSFT) and the S&P 500 (^GSPC) from 1 January 2014 to 31 December 2025, how much did each rise between 3 February 2014 and 28 June 2024, where did both stand at the end of 2025 compared with 3 February 2014, and what was Microsoft's market capitalisation at the end of each fiscal year from 2010 to 2024?" %}

**Over his first ten years Microsoft's shares rose about twelvefold, while the S&P 500 roughly tripled.**

For about a year and a half the two lines stayed close together. Most of the gap opened from the second half of 2015, in the years when the cloud grew into the largest part of Microsoft's business, which the next sections follow.

The shares kept rising after June 2024, but more slowly than the market. They set a record late in October 2025, and in December 2025 they ended the year at about 13 times their level of February 2014, against about 4 times for the S&P 500 (the third tab).

## Renting Out Computers Instead of Selling Copies

The old Microsoft sold licences: a copy of Windows with each new PC, a box of Office, a server program that a company installed in its own building. The business Nadella came from worked differently. Through Azure, its cloud platform, companies rented computing power and storage in Microsoft's data centres and paid for what they used, and Office moved the same way to subscriptions under the name Office 365. Microsoft's revenue per product line, as the company has reported it since the fiscal year to June 2017, with servers and cloud as the bottom layer:

{% capture code_mix %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2024-12-31", enforce_source="FinancialModelingPrep")

segments = toolkit.get_revenue_product_segmentation()
revenue = toolkit.get_income_statement().loc["Revenue"]

products = segments.loc[["Server products and cloud services", "Office products and cloud services", "Windows"]]
share_of_revenue = products.div(revenue, axis=1).loc[:, "2017":"2024"]
```
{% endcapture %}
{% include ft-chart.html id="msn-mix" src="/assets/data/article-charts.json" label="Microsoft's revenue by product line per fiscal year to June, 2017 to 2024, in billions of dollars and as a share of revenue" code=code_mix mcp="What was Microsoft's (MSFT) revenue per product segment in each fiscal year from 2017 to 2024, and what share of total revenue did server products and cloud services, Office and Windows have in 2017 and in 2024?" %}

**Servers and cloud went from about a fifth of Microsoft's revenue to two fifths.**

Windows went the other way. It still brought in a quarter more money than in 2017, but its share of revenue halved to less than a tenth, and the product that had defined Microsoft for three decades became one line among several. Next to that, Microsoft bought revenue. It paid $27 billion for LinkedIn, the professional network, at the end of 2016,[^linkedin] and in October 2023 it completed its purchase of the video game maker Activision Blizzard,[^activision] which explains most of the jump in revenue outside cloud, Office and Windows in the last year.

## A Phone Written Off, Data Centres Built

Nadella also inherited a bet on phones. Under Ballmer, Microsoft had agreed to buy Nokia's phone business to give Windows a place on phones, and the purchase was completed in April 2014, a few weeks after Nadella took over. In the summer of 2015 Microsoft wrote off most of it and announced a plan to cut up to 7,800 jobs, a retreat from making phones of its own.[^nokia]

The cloud had a cost of its own. Gross margin is revenue minus the direct cost of delivering it, as a share of revenue, and the operating margin also takes off research, sales and administration. A licence costs almost nothing to copy, while a cloud runs on servers, buildings and electricity. Both margins, with the phone write-off as the deep dip in the operating margin:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2024-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
cash_flow = toolkit.get_cash_flow_statement()

gross_margin = income.loc["Gross Profit", "2010":"2024"] / income.loc["Revenue", "2010":"2024"]
operating_margin = income.loc["Operating Income", "2010":"2024"] / income.loc["Revenue", "2010":"2024"]
capital_spending = -cash_flow.loc["Capital Expenditure", "2010":"2024"] / income.loc["Revenue", "2010":"2024"]
```
{% endcapture %}
{% include ft-chart.html id="msn-margins" src="/assets/data/article-charts.json" label="Microsoft's gross and operating margin and its capital spending as a share of revenue per fiscal year to June, 2010 to 2024" code=code_margins mcp="What were Microsoft's (MSFT) gross margin and operating margin in each fiscal year from 2010 to 2024, and how much did it spend on capital expenditure as a share of revenue in each of those years?" %}

**Over his first ten years the operating margin rose from about 32% of revenue to about 45%.**

The gross margin fell until 2016, as more of what Microsoft sold had to be delivered from its own data centres. By 2024 it was back at about its level of 2014, still well below that of 2010. The operating margin still rose, because research, sales and administration grew far more slowly than revenue: a cloud service, once it is built, can be sold to the next customer at little extra cost. What it took to build is in the second tab. Capital spending, most of it on data centres, roughly tripled as a share of revenue, to almost a fifth in the fiscal year to June 2024.

## Investors Changed Their Minds About Microsoft

A share price can rise for two reasons: the company earns more per share, or investors pay more for each dollar of those earnings. What investors pay for each dollar is measured by the price-to-earnings ratio: the share price divided by the earnings per share of the year. You can read it as the number of years of current earnings a buyer pays for. Under Ballmer that ratio had fallen by two thirds while earnings tripled, which is why the shares went nowhere in those years, as I described in [Microsoft's lost decade](/articles/microsoft-lost-decade). Microsoft's ratio at the end of each fiscal year, and the share price split into its two parts:

{% capture code_pe %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2024-12-31", enforce_source="FinancialModelingPrep")

price_to_earnings = toolkit.ratios.get_price_to_earnings_ratio()
price_to_earnings = price_to_earnings.loc[:, "2010":"2024"]

earnings_per_share = toolkit.get_income_statement().loc["EPS Diluted", "2014":"2024"]

# the share price is the earnings per share times the ratio, so the three can be set to 100 in 2014
split = {
    "earnings per share": earnings_per_share["2024"] / earnings_per_share["2014"],
    "price-to-earnings": price_to_earnings.loc["MSFT", "2024"] / price_to_earnings.loc["MSFT", "2014"],
}
split["share price"] = split["earnings per share"] * split["price-to-earnings"]
```
{% endcapture %}
{% include ft-chart.html id="msn-pe" src="/assets/data/article-charts.json" label="Price-to-earnings ratio of Microsoft at the end of each fiscal year, 2010 to 2024, and the share price, earnings per share and ratio with 2014 set to 100" code=code_pe mcp="What was the price-to-earnings ratio of Microsoft (MSFT) at the end of each fiscal year from 2010 to 2024, and how much did its diluted earnings per share and its share price on the last day of each fiscal year change between 2014 and 2024?" %}

**Earnings per share grew four and a half times in ten years, and the ratio more than doubled to almost 38.**

Together the two make up the rise in the price, about two thirds of it from earnings and a third from the higher ratio. My reading is that investors came to value Microsoft as a company with recurring revenue, paid every month or year under contracts, where in 2014 they had priced it as a seller of PC software in a market that no longer grew. The data shows the ratio rising together with the share of cloud revenue, not which one drove the other.

A higher ratio also means that more of the price depends on investors not changing their mind. Had the ratio at the end of June 2024 been back at its level of 2014, the shares would have been worth less than half as much with the same earnings. I looked at Microsoft's whole history as a listed company in [how Microsoft has changed since its IPO](/articles/microsoft-financial-history-finance-toolkit).

## Then and Now: SAP Warned That the Cloud Would Cost It Margin

SAP, the German maker of the software large companies use for their accounts, purchasing and payroll, made the same move a few years later and said so out loud. On Sunday 25 October 2020, in the middle of the pandemic, it lowered its outlook for the year, and dropped its targets for 2023. Customers were moving to the cloud faster than planned, it said, which would cost SAP several points of operating margin along the way.[^sap] SAP's shares against the DAX, the index of large German companies, from the autumn of 2020 to the end of 2024, and its margins:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SAP.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2024-12-31", benchmark_ticker="^GDAXI", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 23 October 2020, the last close before SAP's new outlook
rebased = prices.loc["2020-09-01":] / prices.loc["2020-10-23"] * 100
next_day = prices.loc["2020-10-26"] / prices.loc["2020-10-23"] - 1
end_of_2024 = rebased.loc["2024-12-30"]

income = toolkit.get_income_statement()
operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]
gross_margin = income.loc["Gross Profit"] / income.loc["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="msn-then-now" src="/assets/data/article-charts.json" label="Share price of SAP and the DAX, weekly closing prices with 23 October 2020 set to 100, September 2020 to December 2024, and SAP's gross and operating margin per year, 2018 to 2024" code=code_then_now mcp="What were the daily closing prices of SAP (SAP.DE) and the DAX (^GDAXI) from 1 September 2020 to 31 December 2024, how much did SAP fall on 26 October 2020, how far was it above its close of 23 October 2020 on 30 December 2024, and what were its gross and operating margins in each year from 2018 to 2024?" %}

**SAP's shares lost more than a fifth of their value the next day, and by the end of 2024 they stood almost 90% above their level before the warning.**

The fall went on for almost two years, to a low in the autumn of 2022 about a third below that level, and from there the shares rose far faster than the DAX. SAP's operating margin was lower at the end than at the start, partly because of a restructuring it announced early in 2024,[^restructuring] so in its case investors paid more for the shares even though the reported margin had not recovered.

In both cases the move to the cloud cost margin first. At Microsoft the cost of its data centres pulled down the gross margin, and SAP warned in advance that its operating margin would suffer. The market paid more for each business once the revenue that comes back every month or year under contract was large enough to see. Based on these two cases, I would read three series together: the share of revenue that recurs under contract, the margin of the new business and the price-to-earnings ratio against its own history. None of them says what the shares are worth.

[^nadella]: [Microsoft, release of 4 February 2014](https://news.microsoft.com/2014/02/04/microsoft-board-names-satya-nadella-as-ceo/){:target="_blank"}
[^linkedin]: [Microsoft, annual report on Form 10-K for the fiscal year to June 2017](https://www.sec.gov/Archives/edgar/data/789019/000156459017014900/msft-10k_20170630.htm){:target="_blank"}
[^activision]: [Microsoft, annual report on Form 10-K for the fiscal year to June 2024](https://www.sec.gov/Archives/edgar/data/789019/000095017024087843/msft-20240630.htm){:target="_blank"}
[^nokia]: [Microsoft, annual report on Form 10-K for the fiscal year to June 2015](https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm){:target="_blank"}
[^sap]: [SAP, ad hoc announcement of 25 October 2020](https://www.sap.com/investors/en/financial-news/ad-hoc-news/2020/10/87bc8870-6f7e-4b2d-8100-6098cf09b0c7.html){:target="_blank"}
[^restructuring]: [SAP, release of 23 January 2024](https://news.sap.com/germany/2024/01/sap-aktualisiert-zielsetzungen-fuer-2025-und-kuendigt-transformationsprogramm-fuer-2024-an/){:target="_blank"}

### Data and method

**Source:** the daily closing prices of Microsoft on Nasdaq, of SAP on Xetra, of the S&P 500 and of the DAX, the annual statements, revenue by product line and price-to-earnings ratios of Microsoft for its fiscal years to June 2010 to 2024, and the annual statements of SAP for 2018 to 2024, all from FinancialModelingPrep. Nadella's appointment is from [Microsoft's release of 4 February 2014](https://news.microsoft.com/2014/02/04/microsoft-board-names-satya-nadella-as-ceo/){:target="_blank"}. The Nokia purchase, the $7.5 billion write-off, the job cuts and the $10.0 billion of impairment, integration and restructuring costs are from Microsoft's [annual report on Form 10-K for the fiscal year to June 2015](https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm){:target="_blank"}, LinkedIn from the [10-K for 2017](https://www.sec.gov/Archives/edgar/data/789019/000156459017014900/msft-10k_20170630.htm){:target="_blank"}, the tax charge from the [10-K for 2018](https://www.sec.gov/Archives/edgar/data/789019/000156459018019062/msft-10k_20180630.htm){:target="_blank"} and Activision Blizzard from the [10-K for 2024](https://www.sec.gov/Archives/edgar/data/789019/000095017024087843/msft-20240630.htm){:target="_blank"}. SAP's outlook is from its [ad hoc announcement of 25 October 2020](https://www.sap.com/investors/en/financial-news/ad-hoc-news/2020/10/87bc8870-6f7e-4b2d-8100-6098cf09b0c7.html){:target="_blank"} and its restructuring from [SAP's release of 23 January 2024](https://news.sap.com/germany/2024/01/sap-aktualisiert-zielsetzungen-fuer-2025-und-kuendigt-transformationsprogramm-fuer-2024-an/){:target="_blank"} (in German).

**How the series is built:** the share prices are in dollars and euros, adjusted for splits and without dividends. The S&P 500 is a price index and the DAX a total return index, which includes dividends. Microsoft's fiscal year ends on 30 June and SAP's on 31 December. Earnings per share are diluted. Revenue by product line follows the lines Microsoft reports in its notes, which in the source start in the fiscal year to June 2017.

**What I did to it:** the share prices are set to 100 on 3 February 2014 for Microsoft and on 23 October 2020 for SAP, and the charts show the last close of each week. The third tab of the first chart runs Microsoft and the S&P 500 on to 31 December 2025. The yearly growth rates compound the change from 3 February 2014 to 28 June 2024. The price-to-earnings ratio divides the share price on the last trading day of the fiscal year by the diluted earnings per share of that year. In the split of the share price, price, earnings per share and ratio are each set to 100 in the fiscal year to June 2014, and the shares of 63% and 37% are the logarithms of the growth in earnings per share and in the ratio, each divided by the logarithm of the growth in the price. Everything else in the revenue chart is total revenue minus the three named product lines.

**Limits:** the price-to-earnings ratio uses the earnings of the year just ended, so one-off charges lift it for a year. Revenue by product line before 2017 is reported in other groupings, so the chart can't show the mix at the start of Nadella's tenure. Capital spending leaves out data centres that Microsoft leases. The reasons I give for the rise in the ratio are readings that these numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit), [price-to-earnings ratio](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Y. Campbell and Robert J. Shiller, "[Stock Prices, Earnings and Expected Dividends](https://www.nber.org/papers/w2511){:target="_blank"}" (NBER working paper 2511, 1988, published in the Journal of Finance the same year), on what the ratio of price to earnings says about the returns that follow. Microsoft, [annual report on Form 10-K for the fiscal year to June 2015](https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm){:target="_blank"}, with the Nokia write-off and the restructuring plan. SAP, [ad hoc announcement of 25 October 2020](https://www.sap.com/investors/en/financial-news/ad-hoc-news/2020/10/87bc8870-6f7e-4b2d-8100-6098cf09b0c7.html){:target="_blank"}, with the outlook that set out the cost of the move to the cloud.

{% include ft-charts-script.html %}

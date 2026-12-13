---
title: "Microsoft Under Nadella: How the Cloud Re-Rated the Shares"
seo_title: "Microsoft Under Nadella: Cloud Growth and the Share Price"
date: 2027-06-01 15:00:00 +0200
last_modified_at: 2027-06-01
permalink: /articles/microsoft-under-nadella
excerpt: "Microsoft's shares rose 12.3 times between Satya Nadella's appointment in February 2014 and the end of June 2024. Earnings per share grew 4.5 times, and the price-to-earnings ratio rose from 16 to 38."
description: "Microsoft under Satya Nadella in numbers: server and cloud grew to 40% of revenue, operating margin reached 45% and the P/E rose from 16 to 38 by June 2024."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Satya Nadella took over a company whose shares had gone nowhere for 14 years. Ten years later the market paid more than twice as much for each dollar of its earnings."
key_points:
  - "Microsoft's shares closed at $36.48 on 3 February 2014, the day before Satya Nadella became chief executive, and at $446.95 on 28 June 2024, 12.3 times as much, against 3.1 times for the S&P 500."
  - "Server products and cloud services grew from $21.6 billion in the fiscal year to June 2017 to $97.7 billion in the year to June 2024, from 22% to 40% of revenue, while Windows fell from 19% to 9.5%."
  - "Almost two thirds of the rise came from earnings per share, which grew 4.5 times, and the rest from a price-to-earnings ratio that went from 15.9 to 37.9, the part of the price that can fall again without any change in profit."
cover:
  image: /assets/images/articles/microsoft-under-nadella/cover.jpg
  alt: "A long row of grey and green data centre halls with cooling units and exhaust stacks behind a black steel fence, next to an empty road and a strip of grass under a cloudy sky."
  credit: "Microsoft Data Center Middenmeer, the Netherlands, Hay Kranen, September 2023, CC BY 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Microsoft_Data_Center_Middenmeer,_the_Netherlands_-_2.jpg"
  position: "50% 45%"
  creator: "Hay Kranen"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

On 3 February 2014 Microsoft's shares closed at $36.48. The next day Satya Nadella became its chief executive, and on 28 June 2024, the last trading day of its fiscal year, the shares closed at $446.95, 12.3 times as much.

Where did that rise come from? Earnings per share grew 4.5 times over those ten fiscal years, and the price the market paid for each dollar of earnings rose from 16 times to 38 times. The earnings came from the business, where revenue moved from Windows licences to servers and cloud services and the operating margin went from 32% to 45%. The higher multiple is the market's view of that business, and since that view can change without any change in profit, I keep the two apart. I follow it through Microsoft's daily share price against the S&P 500 from January 2014 to June 2024 and its annual statements for the fiscal years to June 2010 to 2024.

## The Shares Rose Twelvefold in Ten Years

Nadella took over a company whose earnings had grown for years while its share price stood still. Microsoft and the S&P 500, both set to 100 on the last close before his appointment, where the two lines part ways from the second half of 2015:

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

**Between 3 February 2014 and 28 June 2024 Microsoft's shares rose 12.3 times, while the S&P 500 rose 3.1 times.** That is 27% a year against 12%, both without dividends. Until the middle of 2015 Microsoft stayed within a few points of the index, and most of the gap opened in the years after that.

From June 2024 to the end of 2025 the shares rose less than the index. They reached a closing high of $542.07 on 28 October 2025, and in December 2025 they ended the year at $483.62, 13.3 times their close of 3 February 2014, while the S&P 500 stood at 3.9 times its level of that day, both without dividends.

Microsoft's market value went from $350 billion at the end of the fiscal year to June 2014 to $3.3 trillion at the end of the year to June 2024. That is a little less than the rise in the share price, because Microsoft bought back shares over these years and the number of shares fell by about 11%.

## Server and Cloud Grew to 40% of Revenue

Microsoft splits its revenue into product lines, and the one that carried the growth is server products and cloud services, which holds Azure, its cloud platform, next to the server software it sells to companies. Its revenue per product line for the fiscal years to June 2017 to 2024, where the bottom layer grows far faster than the rest:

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

**Server products and cloud services grew from $21.6 billion in the fiscal year to June 2017 to $97.7 billion in the year to June 2024, from 22% of revenue to 40%.** Over the same years Office went from $25.6 billion to $54.9 billion, while Windows grew by only a quarter, to $23.2 billion, and its share of revenue halved from 19% to 9.5%.

Next to that, Microsoft bought revenue. LinkedIn joined on 8 December 2016 for $27.0 billion, and Activision Blizzard followed in October 2023, which explains most of the jump in everything else in the last year. Total revenue grew from $86.8 billion in the year to June 2014 to $245.1 billion in the year to June 2024, 2.8 times as much.

## The Operating Margin Rose From 32% to 45%

A cloud business runs on data centres, servers and power, which a licence business doesn't need, so moving to the cloud cost Microsoft margin before it added any. Gross margin is revenue minus the direct cost of delivering it, as a share of revenue, and operating margin also takes off research, sales and administration. Both for the fiscal years to June 2010 to 2024, with the gross margin falling first and the operating margin rising later:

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

**The operating margin was 32.0% in the fiscal year to June 2014 and 44.6% in the year to June 2024, while the gross margin fell from 80.2% in 2010 to a low of 64.0% in 2016.** The deepest dip in the operating margin came from a purchase agreed before Nadella started. Microsoft completed the purchase of Nokia's phone business on 25 April 2014, and in the fiscal year to June 2015 it wrote off $7.5 billion of it and set out a plan to cut up to 7,800 jobs. With integration and restructuring costs, that took $10.0 billion off operating income and the margin down to 19.4%.

After 2016 the gross margin came back to 69.8%, and the operating margin rose further, because research, sales and administration grew much more slowly than revenue. What the cloud cost in investment is in the second tab: capital spending, most of it on data centres, went from $5.5 billion, or 6.3% of revenue, in the year to June 2014 to $44.5 billion, or 18.1%, in the year to June 2024.

## The Multiple More Than Doubled

The price-to-earnings ratio is the share price divided by earnings per share, here the price on the last trading day of June divided by the diluted earnings of the fiscal year that ended that day. It shows how many years of current earnings the market pays for a share. Microsoft's ratio for the fiscal years 2010 to 2024, and the share price split into its two parts:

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

**Diluted earnings per share went from $2.63 in the fiscal year to June 2014 to $11.80 in the year to June 2024, 4.5 times as much, and the price-to-earnings ratio went from 15.9 to 37.9, 2.4 times as much.** Multiply the two and the share price at the end of the fiscal year comes out 10.7 times higher, from $41.70 to $446.95. Measured in log terms, which lets the two parts add up, earnings explain 63% of the rise and the higher multiple 37%. The spikes in 2015 and 2018 are one-off charges that pushed earnings down for a year, the Nokia write-off and a $13.7 billion charge for the US tax reform of December 2017.

My reading is that the market came to value Microsoft as a company with recurring revenue, paid every month or year under contracts, where in 2014 it had priced it as a seller of PC software in a PC market that had stopped growing. The data shows the ratio rising together with the share of cloud revenue, not which one drove the other. A multiple of 38 also leaves the shares more exposed to a change in that view than a multiple of 16 did: if the ratio had gone back to 15.9 at the end of June 2024, the share price would have been $188 with the same earnings.

I looked at Microsoft's whole history as a listed company, from the IPO onwards, in [how Microsoft has changed since its IPO](/articles/microsoft-financial-history-finance-toolkit).

## Then and Now: SAP Fell 22% in a Day and Ended 2024 89% Higher

SAP made the same move from licences to cloud subscriptions, and said so in a warning. On Sunday 25 October 2020 it lowered its outlook for 2020, dropped its targets for 2023 and said customers were moving to the cloud faster than planned, which would take 4 to 5 percentage points off its operating margin for 2023 compared with its earlier ambition. SAP's shares against the DAX from September 2020 to the end of 2024, and its margins per year:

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

**SAP's shares fell 21.9% on 26 October 2020, while the DAX fell 3.7%, and they closed 2024 89.2% above their level of 23 October 2020, against 57.4% for the DAX.** The low came on 23 September 2022, 35.1% below the level before the warning. From there the shares rose 2.9 times by the end of 2024. Over the same years SAP's operating margin went from 24.2% in 2020 to 13.6% in 2024, which includes the restructuring it announced in January 2024, and its gross margin rose from 71.2% to 73.0%.

The two cases share the order of events. The move to the cloud first cost margin, at Microsoft through the gross margin and at SAP through its operating margin and a warning that said so, and the market paid more for the business once the recurring revenue was large enough to see. SAP's re-rating came faster, and with a reported margin that was still lower at the end than at the start. From these two cases, the series I would read together are the share of revenue that recurs under contract, the gross margin of the new business and the price-to-earnings ratio against its own history, though none of them says what the shares are worth.

### Data and method

**Source:** the daily closing prices of Microsoft on Nasdaq, of SAP on Xetra, of the S&P 500 and of the DAX, the annual statements, revenue by product line and price-to-earnings ratios of Microsoft for its fiscal years to June 2010 to 2024, and the annual statements of SAP for 2018 to 2024, all from FinancialModelingPrep. Nadella's appointment is from [Microsoft's release of 4 February 2014](https://news.microsoft.com/2014/02/04/microsoft-board-names-satya-nadella-as-ceo/){:target="_blank"}. The Nokia purchase, the $7.5 billion write-off, the job cuts and the $10.0 billion of impairment, integration and restructuring costs are from Microsoft's [annual report on Form 10-K for the fiscal year to June 2015](https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm){:target="_blank"}, LinkedIn from the [10-K for 2017](https://www.sec.gov/Archives/edgar/data/789019/000156459017014900/msft-10k_20170630.htm){:target="_blank"}, the tax charge from the [10-K for 2018](https://www.sec.gov/Archives/edgar/data/789019/000156459018019062/msft-10k_20180630.htm){:target="_blank"} and Activision Blizzard from the [10-K for 2024](https://www.sec.gov/Archives/edgar/data/789019/000095017024087843/msft-20240630.htm){:target="_blank"}. SAP's outlook is from its [ad hoc announcement of 25 October 2020](https://www.sap.com/investors/en/financial-news/ad-hoc-news/2020/10/87bc8870-6f7e-4b2d-8100-6098cf09b0c7.html){:target="_blank"} and its restructuring from [SAP's release of 23 January 2024](https://news.sap.com/germany/2024/01/sap-aktualisiert-zielsetzungen-fuer-2025-und-kuendigt-transformationsprogramm-fuer-2024-an/){:target="_blank"} (in German).

**How the series is built:** the share prices are in dollars and euros, adjusted for splits and without dividends. The S&P 500 is a price index and the DAX a total return index, which includes dividends. Microsoft's fiscal year ends on 30 June and SAP's on 31 December. Earnings per share are diluted. Revenue by product line follows the lines Microsoft reports in its notes, which in the source start in the fiscal year to June 2017.

**What I did to it:** the share prices are set to 100 on 3 February 2014 for Microsoft and on 23 October 2020 for SAP, and the charts show the last close of each week. The third tab of the first chart runs Microsoft and the S&P 500 on to 31 December 2025. The yearly growth rates compound the change from 3 February 2014 to 28 June 2024. The price-to-earnings ratio divides the share price on the last trading day of the fiscal year by the diluted earnings per share of that year. In the split of the share price, price, earnings per share and ratio are each set to 100 in the fiscal year to June 2014, and the shares of 63% and 37% are the logarithms of the growth in earnings per share and in the ratio, each divided by the logarithm of the growth in the price. Everything else in the revenue chart is total revenue minus the three named product lines.

**Limits:** the price-to-earnings ratio uses the earnings of the year just ended, so one-off charges lift it for a year. Revenue by product line before 2017 is reported in other groupings, so the chart can't show the mix at the start of Nadella's tenure. Capital spending leaves out data centres that Microsoft leases. The reasons I give for the rise in the ratio are readings that these numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit), [price-to-earnings ratio](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Y. Campbell and Robert J. Shiller, "[Stock Prices, Earnings and Expected Dividends](https://www.nber.org/papers/w2511){:target="_blank"}" (NBER working paper 2511, 1988, published in the Journal of Finance the same year), on what the ratio of price to earnings says about the returns that follow. Microsoft, [annual report on Form 10-K for the fiscal year to June 2015](https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm){:target="_blank"}, with the Nokia write-off and the restructuring plan. SAP, [ad hoc announcement of 25 October 2020](https://www.sap.com/investors/en/financial-news/ad-hoc-news/2020/10/87bc8870-6f7e-4b2d-8100-6098cf09b0c7.html){:target="_blank"}, with the outlook that set out the cost of the move to the cloud.

{% include ft-charts-script.html %}

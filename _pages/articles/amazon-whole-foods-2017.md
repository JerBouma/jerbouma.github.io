---
title: "Amazon Buys Whole Foods: Grocers Fell, Its Stores Stayed Small"
seo_title: "Amazon Buys Whole Foods (2017): Grocery Stocks, Kroger and Physical Stores"
date: 2033-03-01 15:00:00 +0100
last_modified_at: 2033-10-25
permalink: /articles/amazon-whole-foods-2017
excerpt: "On 16 June 2017 Amazon agreed to buy Whole Foods Market for $13.7 billion, and America's grocers lost more market value that day than Amazon paid. Eight years later its physical stores were about 3% of Amazon's revenue."
description: "Amazon's $13.7 billion purchase of Whole Foods in 2017: why grocery shares fell on the day, what happened to Kroger and Costco, and how small the stores stayed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The online shop that had emptied bookstores and malls bought a chain of 460 supermarkets. Investors in every other grocer had to decide, in one morning, what that meant for them."
cover:
  image: /assets/images/articles/amazon-whole-foods-2017/cover.jpg
  alt: "A long refrigerated wall of vegetables in a supermarket, with cauliflower, carrots, broccoli and leafy greens under a wooden canopy."
  credit: "Produce section of a Whole Foods Market in Crystal City, Virginia, Carol M. Highsmith, 2019, cropped, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Produce_section_of_a_Whole_Foods_Market_in_Crystal_City,_Virginia,_in_2019.jpg"
  position: "50% 50%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Before the market opened on Friday 16 June 2017, Amazon said it would buy Whole Foods Market, the American chain of organic supermarkets, for $42 a share in cash. Including Whole Foods' net debt, the deal was worth about $13.7 billion, by far the largest purchase Amazon had ever made.[^deal] Within minutes the shares of America's grocers were falling, and by the close Kroger, Costco, Walmart and Target were together worth about $20 billion less than the day before.

Was the fear justified? On the day, investors acted as if Amazon would do to food what it had done to books. Over the next eight years that didn't happen. Kroger's sales went on to grow, and Amazon's own stores never made up more than a small part of its business. When a company with a large balance sheet enters a low-margin industry, the threat gets priced in on the first day, while the damage depends on what the newcomer does next. To check this I use the share prices of Amazon and its rivals, the accounts of Kroger and Costco, and Amazon's revenue from its physical stores, up to 2025.

## Whole Foods Was Looking for a Way Out

Whole Foods had grown for almost four decades by selling organic food at prices its customers were willing to pay. By 2016 that had become harder. Conventional supermarkets, Costco and Walmart had added organic ranges of their own, often at lower prices. Sales in Whole Foods stores open at least a year had been falling, quarter after quarter, for more than a year. In April 2017 the activist fund Jana Partners disclosed a stake of more than 8% and said it wanted to talk about the company's future, including a possible sale.[^jana]

In May Whole Foods replaced part of its board and promised lower prices, and a few weeks later it had agreed to sell to Amazon instead. For Amazon the deal brought more than 460 stores in the United States, Canada and the United Kingdom, a brand that well-off shoppers trusted, and about $16 billion of yearly sales.[^deal] Amazon had sold groceries online for a decade without making much of a dent, as most people still wanted to pick their own fruit and meat.

## Grocers Lost More Than Amazon Paid

Kroger, the largest supermarket chain in America, had already had a bad week. On Thursday it cut its profit forecast, blaming falling food prices and competition from discounters, and its shares lost almost a fifth in a day.[^kroger] The next morning came the deal:

{% capture code_day %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMZN", "KR", "COST", "WMT", "TGT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# all lines = 100 at the close of 15 June 2017, the day before the deal
rebased = close.loc["2017-01-03":] / close.loc["2017-06-15"] * 100
to_september = rebased.loc["2017-06-01":"2017-09-29"]

# market value gained or lost on 16 June 2017, in billions of US dollars
quarterly = Toolkit(["AMZN", "KR", "COST", "WMT", "TGT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2018-12-31", quarterly=True)
shares = quarterly.get_income_statement().xs("Weighted Average Shares Diluted", level=1)["2017Q2"]
moved = shares * (close.loc["2017-06-16"] - close.loc["2017-06-15"]).reindex(shares.index) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="wfm-day" src="/assets/data/article-charts.json" label="Share prices of Amazon, Kroger and Costco, 15 June 2017 set to 100, June to September 2017 and 2017 to 2025" code=code_day mcp="What were the daily closing prices of Amazon (AMZN), Kroger (KR), Costco (COST), Walmart (WMT), Target (TGT) and the S&P 500 (^GSPC) from 1 June to 29 September 2017, rebased to 100 on 15 June 2017?" %}

**On 16 June 2017 Amazon's shares rose 2.4%, adding about $12 billion to its market value, close to the price it had agreed to pay.** The shares of its rivals dropped, with Kroger down another 9%. Investors had in effect handed Amazon the shop for free and charged its rivals for it.

The second blow came in August. On the 24th Amazon said the deal would close the following Monday and that Whole Foods would cut its prices on bananas, eggs, salmon and other staples from that day. Prime, Amazon's paid membership, was to become the stores' loyalty scheme.[^close] Kroger fell 8% and Costco 5%. By the end of September Kroger's shares were a third below their level before its own warning.

The fear faded slowly. Only in the spring of 2020 did Kroger's shares get back, for good, to where they stood before its own warning. By December 2025 they had about doubled from that level. Over the same years the S&P 500 had almost tripled, and Costco had done as well as Amazon.

## Kroger Kept Selling, at a Thinner Margin

A supermarket earns a few cents on each dollar of sales, so a price war shows up in the operating margin, the operating profit as a share of revenue, long before it shows in sales. Kroger was already cutting prices to keep up with the discounters before Amazon arrived, and the deal gave it every reason to go on:

{% capture code_grocers %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KR", "COST"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()

# operating margin and revenue per fiscal year, 2013 to 2024
revenue = income.xs("Revenue", level=1).loc[:, "2013":"2024"]
operating_income = income.xs("Operating Income", level=1).loc[:, "2013":"2024"]
operating_margin = operating_income / revenue
revenue_billions = revenue / 1e9
```
{% endcapture %}
{% include ft-chart.html id="wfm-grocers" src="/assets/data/article-charts.json" label="Operating margin and revenue of Kroger and Costco, fiscal years 2013 to 2024" code=code_grocers mcp="What were the yearly revenue and operating income of Kroger (KR) and Costco (COST) from fiscal 2013 to 2024, and their operating margin?" %}

**Kroger's operating margin fell from 3% in the year before the deal to below 2% in 2019, even though it was selling more than before.** Costco, which sells in bulk to members who pay a yearly fee, kept its margin above 3% in the years after the deal and grew far faster.

The accounts show when Kroger's margin fell, not why. Part of the fall came from one-off charges, and the price cuts had started before Amazon made its offer. My reading is that the deal made Kroger spend more, and sooner, on lower prices and on online orders than it would have done otherwise. That spending cost Kroger more than any loss of customers did. By 2024 its margin was back above 2.5%, on sales more than a quarter higher than in 2016.

## Whole Foods Stayed a Small Part of Amazon

Amazon reports the sales in its own shops under the heading 'physical stores', and most of those sales come from Whole Foods. Groceries ordered online and delivered from a Whole Foods count as online sales, so the figure misses part of what the stores did for Amazon:

{% capture code_stores %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31")

products = toolkit.get_revenue_product_segmentation()
income = toolkit.get_income_statement()

# revenue from physical stores in billions of US dollars, and as a share of Amazon's revenue
stores = products.loc["Physical Stores", "2017":"2025"] / 1e9
share = products.loc["Physical Stores", "2018":"2025"] / income.loc["Revenue", "2018":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="wfm-stores" src="/assets/data/article-charts.json" label="Amazon's revenue from physical stores, 2017 to 2025, and as a share of its revenue" code=code_stores mcp="What was Amazon's (AMZN) yearly revenue from physical stores from 2017 to 2025, and what share of its total revenue was that?" %}

**In 2025 Amazon's physical stores brought in $22.6 billion, about 3% of its revenue, against 7% in 2018, their first full year.** Sales in the stores grew by about a third in seven years, while Amazon as a whole grew more than threefold.

Amazon did cut prices, but never deep enough to start the price war the market had feared on the first day. Running supermarkets turned out to be a slow business, even for Amazon. What it did get was a network of shops close to well-off customers, which it used to handle deliveries and returns and to sign people up for Prime. For Kroger and Costco the competitor that mattered most was still Walmart.

## Then and Now: PillPack and the Drugstores

A year later the same thing happened to the drugstores. On 28 June 2018 Amazon said it would buy PillPack, a small online pharmacy that sent prescriptions by post, for an amount it did not disclose. Walgreens fell 10% that day and CVS 6%, although Walgreens had also reported weak pharmacy sales that morning:[^pillpack]

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CVS", "WBA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# CVS, Walgreens and the S&P 500 = 100 at their close of 27 June 2018, the day before the PillPack deal
rebased = close.loc["2018-06-01":"2025-12-31"] / close.loc["2018-06-27"] * 100
june_july = rebased.loc[:"2018-07-31"]
```
{% endcapture %}
{% include ft-chart.html id="wfm-then-now" src="/assets/data/article-charts.json" label="Share prices of CVS and Walgreens against the S&P 500, 27 June 2018 set to 100, June and July 2018 and 2018 to 2025" code=code_then_now mcp="What were the closing prices of CVS Health (CVS), Walgreens Boots Alliance (WBA) and the S&P 500 (^GSPC) from 1 June 2018 to 31 December 2025, rebased to 100 on 27 June 2018?" %}

**By the time Walgreens was taken private in August 2025, its shares had lost more than four fifths of their value since the day before the PillPack deal.**[^sycamore] CVS ended 2025 about an eighth higher, while the S&P 500 had more than doubled. The two drugstores both fell on the same morning and then went very different ways. Amazon's pharmacy, which never grew large enough to be reported on its own, had little to do with either. Walgreens' fall came mostly from its own business, with thinner margins on prescriptions and large losses on VillageMD, a chain of doctors' clinics it had bought into.

Both deals went the same way. The market marked down every incumbent on the day Amazon arrived, and Amazon then found the business about as hard as they did. For a company facing such a newcomer I would watch the incumbent's operating margin, which shows how much it gives up to defend itself, and the newcomer's own segment revenue, which shows whether it is winning customers at all.

[^deal]: [Amazon, "Amazon to Acquire Whole Foods Market", 16 June 2017](https://press.aboutamazon.com/news-releases/news-release-details/amazon-acquire-whole-foods-market){:target="_blank"}
[^jana]: [Fortune, "Whole Foods Under Pressure From an Activist Jana to Sell Itself", 10 April 2017](https://fortune.com/2017/04/10/wholefoods-jana){:target="_blank"}
[^kroger]: [CNBC, "Kroger sinks 13% on outlook warning; CFO blames deflation and competition", 15 June 2017](https://www.cnbc.com/2017/06/15/kroger-sinks-13-percent-on-outlook-warning-cfo-blames-deflation-and-competition.html){:target="_blank"}
[^close]: [Amazon, "Amazon and Whole Foods Market Announce Acquisition to Close This Monday", 24 August 2017](https://press.aboutamazon.com/news-releases/news-release-details/amazon-and-whole-foods-market-announce-acquisition-close-monday){:target="_blank"}
[^pillpack]: [Fortune, "Amazon Buys Online Druggist PillPack In Threat to CVS, Walgreens", 28 June 2018](https://fortune.com/2018/06/28/amazon-pillpack-walgreens-cvs-shares/){:target="_blank"}
[^sycamore]: [Business Wire, "Sycamore Partners Completes Acquisition of Walgreens Boots Alliance", 28 August 2025](https://www.businesswire.com/news/home/20250827891313/en){:target="_blank"}
[^tenk]: [Amazon, Form 10-K for the year ended 31 December 2017](https://www.sec.gov/Archives/edgar/data/1018724/000101872418000005/amzn-20171231x10k.htm){:target="_blank"}

### Data and method

**Source:** daily closing prices of Amazon (AMZN), Kroger (KR), Costco (COST), Walmart (WMT), Target (TGT) and the S&P 500 (^GSPC) from 2017 to 2025 and of CVS Health (CVS) and Walgreens Boots Alliance (WBA) from 2018 to 2025; Amazon's yearly revenue by product line for 2017 to 2025 and its income statements; Kroger's and Costco's yearly income statements for fiscal 2013 to 2024; quarterly diluted share counts for the quarter to June 2017; all from FinancialModelingPrep. The deal terms, the price cuts, Kroger's warning, Jana's stake and the PillPack and Walgreens deals follow the sources above; Amazon's results include Whole Foods from 28 August 2017.[^tenk]

**How the series is built:** prices are adjusted for share splits and leave out dividends. Physical stores are Amazon's sales where customers pick the items in a shop, mostly Whole Foods, and also Amazon Fresh, Amazon Go and its bookstores; 2017 holds about four months of Whole Foods. Kroger's fiscal year ends in late January or early February (fiscal 2017 had 53 weeks and ended on 3 February 2018, and Kroger sold its convenience stores in 2018), Costco's on the Sunday nearest to 31 August. Operating profit is as reported, after one-off charges.

**What I did to it:** the prices are set to 100 at the close of 15 June 2017, the day before the deal, and for the Then and Now at the close of 27 June 2018. On 15 June 2017 Kroger closed 18.9% lower; on 16 June Amazon rose 2.45%, Kroger fell 9.24%, Costco 7.19%, Walmart 4.64% and Target 5.14%, and on 24 August 2017 Kroger fell 8.10% and Costco 5.04%. The change in market value on 16 June is the change in price times the diluted share count of the quarter to June 2017: Amazon +$11.6 billion, Walmart -$11.1 billion, Costco -$5.7 billion, Kroger -$2.1 billion and Target -$1.6 billion. With 14 June 2017 as 100, Kroger stood at 66.2 on 29 September 2017 and 206.3 on 31 December 2025, against 474.7 for Costco, 472.8 for Amazon and 280.8 for the S&P 500. Kroger's operating margin was 2.99% in fiscal 2016, 2.12% in 2017, 1.84% in 2019 and 2.62% in 2024; its revenue $115.3 billion in 2016 and $147.1 billion in 2024. Costco's margin ran between 3.09% and 3.65% from 2016 to 2024. Physical stores brought in $17.2 billion in 2018 (7.4% of revenue) and $22.6 billion in 2025 (3.1%), when Amazon's revenue was $716.9 billion against $232.9 billion in 2018. On 28 June 2018 Walgreens closed 9.9% lower and CVS 6.1% lower; on 28 August 2025 Walgreens stood at 18.1 with 27 June 2018 as 100, and on 31 December 2025 CVS at 113.3 and the S&P 500 at 253.6. The long price tabs show the last close of each week.

**Limits:** share prices move on many things at once, and Kroger's warning the day before makes its fall around the deal hard to split. The accounts show when margins moved, not why. Amazon doesn't report Whole Foods on its own, and online grocery orders filled from its stores are not in physical stores.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Whole Foods Market's [proxy statement for the merger](https://www.sec.gov/Archives/edgar/data/865436/000157104917006849/t1702075-defm14a.htm){:target="_blank"}, with the background of the talks with Amazon; and Amazon's [annual report for 2017](https://www.sec.gov/Archives/edgar/data/1018724/000101872418000005/amzn-20171231x10k.htm){:target="_blank"}, with the purchase price and the first split of physical stores.

{% include ft-charts-script.html %}

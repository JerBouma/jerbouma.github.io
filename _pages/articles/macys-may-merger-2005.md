---
title: "Macy's and the May Merger: Bigger, but Never Growing Again"
seo_title: "Macy's and the 2005 May Merger: Revenue, Margins and Shares"
date: 2030-09-10 15:00:00 +0200
last_modified_at: 2031-06-10
permalink: /articles/macys-may-merger-2005
excerpt: "In 2005 Federated bought May Department Stores and put the Macy's name on more than 400 of its stores. Twenty years later Macy's had less revenue than in its first full year with May, and its shares were about a third below where they stood when the deal closed."
description: "How Federated's 2005 purchase of May made Macy's the largest US department store chain: revenue, goodwill, operating margin and share price from 1992 to 2025, and Kohl's after 2022."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Marshall Field's, Filene's, Hecht's and Foley's had been the department stores of their cities for generations. In one weekend in 2006 they all became Macy's, in the hope that one national name could do what the local ones no longer did."
cover:
  image: /assets/images/articles/macys-may-merger-2005/cover.jpg
  alt: "A row of children in winter coats and caps, seen from behind, pressing up against a Macy's Christmas window full of dolls, a pram and doll's furniture, with a woman in a fur hat and muff standing at the right."
  credit: "Small children gazing at Macy's Christmas window display, New York City, 1908, George Grantham Bain Collection, Library of Congress, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Small_children_gazing_at_Macy%27s_Christmas_window_display,_New_York_City._LCCN2017658563.jpg"
  position: "50% 55%"
  creator: "George Grantham Bain Collection"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Saturday 9 September 2006 about a hundred people marched outside Marshall Field's on State Street in Chicago, carrying signs and the store's green shopping bags. The store had just been renamed Macy's. One shopper said she would cut up her Field's credit card.[^field] Across the country about 400 other stores were taking the same name, among them Filene's in Boston, Kaufmann's in Pittsburgh, Famous-Barr in St. Louis, Hecht's in Washington and Foley's in Houston, each of them the main department store in its city for most of a century.

Can buying your largest rival save a kind of store that shoppers are slowly leaving? Federated Department Stores, the owner of Macy's and Bloomingdale's, bought the May Department Stores Company in 2005 and became by far the largest department store chain in America. Its revenue jumped, but it never grew much after that. In the year to January 2026 Macy's took in less than in its first full year with May, and at the end of 2025 its shares were about a third below where they stood on the day the deal closed. The accounts also show how long the effect of a deal can stay in a company's figures after the extra revenue has arrived. The figures are Macy's yearly accounts from 1992 and its share price against the S&P 500 from 2005 to 2025.

## Federated Grew by Buying Its Rivals

Federated was itself put together from old city stores: Lazarus in Columbus, Abraham & Straus in Brooklyn and Bloomingdale's in New York. In 1988 the Canadian property developer Robert Campeau bought it with borrowed money, and less than two years later, unable to pay the interest, Federated filed for bankruptcy. It came out of bankruptcy in February 1992 with new shares on the stock exchange and much less debt.

Its next deal was R.H. Macy & Co., the owner of the store on Herald Square in New York, which had gone bankrupt after a buyout of its own. Federated took it over in December 1994 and made Macy's its main name. Then, on 28 February 2005, it agreed to buy May for about $11 billion, or about $17 billion with May's debt.[^may] May owned most of the old downtown stores that Federated did not, from Marshall Field's to Robinsons-May in California, and the deal closed at the end of August 2005.

Each deal shows up as a step in the revenue:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["M"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1992-01-01", end_date="2026-06-30", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue in billions of dollars, fiscal years 1992 to 2025 (2025 is the year to 31 January 2026)
revenue = income["Revenue"].loc["1992":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="mcy-revenue" src="/assets/data/article-charts.json" label="Revenue of Federated and Macy's, fiscal years 1992 to 2007 and 1992 to 2025" code=code_revenue mcp="What was the yearly revenue of Macy's (M) for each fiscal year from 1992 to 2025, from FinancialModelingPrep?" %}

**Federated's revenue went from about $7 billion in 1992 to $27 billion in 2006, and almost all of the growth was bought.** Between the two big deals, from 1995 to 2004, it hardly moved at all. The stores Federated already owned were not winning new customers. Department stores had been losing shoppers to discount chains such as Walmart and Target, to specialty stores and to the malls' other tenants since the 1980s, and buying more of them did not change that.

## One Name for 400 Stores, and a Write-Down for Most of the Price

The case for the deal rested on costs. One company could buy from suppliers in larger volumes, run one set of warehouses, one credit card and one advertising budget, and close the stores that sat in the same malls. Putting one national name on all of them was part of the same idea: Macy's could advertise its Thanksgiving Day Parade and its sales across the country at once. Where it now had two stores in the same place, Federated sold one, about 65 in all. It also sold Lord & Taylor and May's bridal shops, and in June 2007 renamed itself Macy's, Inc.[^name]

What Federated paid above the value of May's stores and the goods in them went onto the balance sheet as goodwill, the part of a purchase price that stands for future profits. In the financial crisis that followed, Macy's shares fell so far that the price paid for May could no longer be defended. At the end of its 2008 financial year it wrote off about $5.4 billion of goodwill and reported a net loss of about $4.8 billion:[^10k]

{% capture code_goodwill %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["M"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1992-01-01", end_date="2026-06-30", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
balance.index = balance.index.astype(str)
income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# goodwill and net income in billions of dollars, fiscal years 1992 to 2025
goodwill = balance["Goodwill"].loc["1992":"2025"] / 1e9
net_income = income["Net Income"].loc["1992":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="mcy-goodwill" src="/assets/data/article-charts.json" label="Goodwill and net income of Federated and Macy's, fiscal years 1992 to 2025" code=code_goodwill mcp="What were the goodwill on the balance sheet and the net income of Macy's (M) in each fiscal year from 1992 to 2025, from FinancialModelingPrep?" %}

**Goodwill went from almost nothing before the deal to about $9.5 billion after it, and more than half of it was written off three years later.** The write-down cost no cash, but it was the company's own admission that May would not earn what Federated had expected when it paid for it.

The shares told the same story sooner. They reached a peak in March 2007, and by November 2008, in the worst weeks of the crisis, they were worth about a sixth of what they had been on the day the May deal closed.

## The Shares Came Back, Then Online Shopping Took Over

The years after the crisis were good ones for Macy's. It cut costs and grew its online store, which was cheap to run next to stores that were already paid for. Its shares recovered with them:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["M"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-08-30", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["M", "Benchmark"]].dropna()

# both = 100 at the close of 30 August 2005, the day the May deal closed
rebased = close / close.iloc[0] * 100
to_2015 = rebased.loc[:"2015-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="mcy-price" src="/assets/data/article-charts.json" label="Share price of Macy's against the S&P 500 from 30 August 2005, to 2015 and to 2025" code=code_price mcp="What were the closing prices of Macy's (M) and the S&P 500 (^GSPC) at the end of each year from 2005 to 2025, from Yahoo Finance?" %}

**At their record in July 2015, Macy's shares were about twice their level of August 2005, well ahead of the S&P 500.** That same month the activist investor Starboard Value argued that the land and buildings under Macy's stores were worth more than the shares, and that the company should put them into a separate property company.[^starboard] Investors were starting to value the buildings more than the shops inside them.

Sales fell again from 2015, as shoppers bought more of their clothes online and visited malls less often. In August 2016 Macy's said it would close about 100 of its stores. In the spring of 2020 the pandemic shut all of its stores for weeks, and the shares fell to about an eighth of their level of 2005. By the end of 2025 they were about a third below it, while the S&P 500 stood at more than five times its 2005 level, without counting dividends.

## A Smaller Chain on a Thin Margin

The operating margin, operating profit as a share of revenue, shows how much of each dollar of sales was left after paying for the goods, the staff, the stores and the write-downs. For Macy's it rose back to about 10% in the good years after the crisis, about as high as in the year of the deal, and fell from there:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["M"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1992-01-01", end_date="2026-06-30", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# operating income as a share of revenue, fiscal years 1992 to 2025
operating_margin = (income["Operating Income"] / income["Revenue"]).loc["1992":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="mcy-margin" src="/assets/data/article-charts.json" label="Operating margin of Federated and Macy's, fiscal years 1992 to 2025" code=code_margin mcp="What was the operating margin, operating income divided by revenue, of Macy's (M) in each fiscal year from 1992 to 2025, from FinancialModelingPrep?" %}

**From 2022 to 2025 the margin averaged about 4%, less than half its level in the early 2010s.** Macy's answered by getting smaller on purpose. In February 2024 it said it would close about 150 more of its weakest stores by 2026 and put more money into Bloomingdale's, its beauty chain Bluemercury and the best Macy's stores.[^bold] Two investment firms, Arkhouse and Brigade, had offered $21 a share for the whole company in December 2023 and later raised their offer. Macy's ended the talks in July 2024, saying the buyers had shown neither certain financing nor a compelling price.[^arkhouse]

In the fiscal year to 31 January 2026, Macy's had revenue of about $22.6 billion and an operating margin of about 4.6%. Its revenue was about a sixth lower than in 2006, the first full year with May, and its shares closed 2025 at about $22, close to a third of their record of July 2015.

## Then and Now: Kohl's After the Buyout Talks Ended

Kohl's, a chain of department stores in strip malls, went through a version of the same story later. In 2022, pressed by activist investors, it invited offers for the whole company. Franchise Group offered $60 a share and then lowered its offer to $53, and on 1 July 2022 Kohl's ended the talks, blaming the financing and retail environment.[^kohls] Its shares fell by about a fifth that day.

{% capture code_kohls %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KSS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-06-30", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["KSS", "Benchmark"]].dropna()

# both = 100 at the close of 30 June 2022, the day before the talks ended
rebased = close / close.iloc[0] * 100

statements = Toolkit(["KSS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2026-06-30", convert_currency=False, enforce_source="FinancialModelingPrep")

income = statements.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# operating income as a share of revenue, fiscal years 2015 to 2025
operating_margin = (income["Operating Income"] / income["Revenue"]).loc["2015":"2025"]
```
{% endcapture %}

Without a buyer, the shares depended on how the business itself did:

{% include ft-chart.html id="mcy-kohls" src="/assets/data/article-charts.json" label="Kohl's share price against the S&P 500, 30 June 2022 to 31 December 2025, and its operating margin, fiscal years 2015 to 2025" code=code_kohls mcp="What were the closing prices of Kohl's (KSS) and the S&P 500 (^GSPC) at the end of each year from 2022 to 2025, and Kohl's operating margin, operating income divided by revenue, for fiscal 2015 to 2025?" %}

**From the day before the talks ended to the end of 2025, Kohl's shares lost about two fifths of their value, while the S&P 500 rose by about four fifths.** Its revenue fell in every year after 2021. Its operating margin, between about 6% and 8% in the years before the pandemic, was about 3% in 2025.

Both companies drew investors who looked at their stores as property, and in both cases the bids came to nothing once financing got harder and sales kept falling. For a retailer in that position, a professional would watch sales at stores open for more than a year, the operating margin after write-downs are taken out, and how much of its value depends on the buildings rather than the business inside them.

[^field]: [Carla K. Johnson, "Fans are sore at Macy's store", Associated Press in The Spokesman-Review, 10 September 2006](https://www.spokesman.com/stories/2006/sep/10/fans-are-sore-at-macys-store){:target="_blank"}
[^may]: [Federated Department Stores and The May Department Stores Company, "Federated and May Announce Merger", press release of 28 February 2005 (SEC filing)](https://www.sec.gov/Archives/edgar/data/794367/000095015205001609/l12456aexv99w1.htm){:target="_blank"}
[^name]: [Federated Department Stores, annual report on Form 10-K for the fiscal year ended 3 February 2007](https://www.sec.gov/Archives/edgar/data/794367/000095015207003009/l25203ae10vk.htm){:target="_blank"}
[^10k]: [Macy's, Inc., annual report on Form 10-K for the fiscal year ended 31 January 2009](https://www.sec.gov/Archives/edgar/data/0000794367/000119312509070344/d10k.htm){:target="_blank"}
[^starboard]: [Phil Wahba, "Macy's real estate is worth billions. But there are a few caveats.", Fortune, 17 July 2015](https://fortune.com/2015/07/17/macys-real-estate/){:target="_blank"}
[^bold]: [Macy's, Inc., "A Bold New Chapter", press release of 27 February 2024 (SEC filing)](https://www.sec.gov/Archives/edgar/data/794367/000162828024007023/macysaboldnewchapterreleas.htm){:target="_blank"}
[^arkhouse]: [Macy's, Inc., press release of 15 July 2024 on ending the discussions with Arkhouse and Brigade (SEC filing)](https://www.sec.gov/Archives/edgar/data/794367/000110465924079708/tm2419448d1_ex99-1.htm){:target="_blank"}
[^kohls]: [Lauren Thomas, "Kohl's ends sale talks with Franchise Group, lowers outlook", CNBC, 1 July 2022](https://www.cnbc.com/2022/06/30/kohls-terminates-sale-talks-with-franchise-group.html){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Macy's (M) for fiscal 1992 to 2025 and of Kohl's (KSS) for fiscal 2015 to 2025 are from FinancialModelingPrep. Daily closing prices of Macy's, Kohl's and the S&P 500 (^GSPC) from 30 August 2005 and 30 June 2022 to 31 December 2025 are from Yahoo Finance. The dates and terms of the deals, the store closures and the bids follow the sources above.

**How the series is built:** both companies end their fiscal year on the Saturday nearest the end of January, and each year is labelled by the calendar year it mostly covers, so 2025 is the year to 31 January 2026. Until 1 June 2007 the company was Federated Department Stores; the accounts start with the year after it came out of bankruptcy. R.H. Macy & Co. is in the figures from December 1994 and May from 30 August 2005, so 2006 is the first full year with May. The prices are adjusted for share splits. Operating margin is operating income divided by revenue, with write-downs included.

**What I did to it:** the share prices are set to 100 at the close of 30 August 2005 (Macy's) and 30 June 2022 (Kohl's), each with the S&P 500. The chart to 2025 shows the last close of each week; the numbers in the text come from daily closes. Revenue was $7.08 billion in 1992, $15.78 billion in 2004, $26.97 billion in 2006, a peak of $28.10 billion in 2014 and $22.62 billion in 2025. Goodwill was $0.26 billion at the end of fiscal 2004, $9.52 billion at the end of 2005 and $3.74 billion at the end of 2008, with a net loss of $4.80 billion in 2008. The operating margin was 10.8% in 2005, 10.0% in 2014, -24.7% in 2020 and 4.6% in 2025. Macy's closed at $34.74 on 30 August 2005, $46.51 at the peak of 23 March 2007, $5.85 on 20 November 2008 (16.8, S&P 500 62.3), $72.80 at the record of 16 July 2015 (209.6, S&P 500 175.8), $4.43 on 1 April 2020 (12.8) and $22.05 on 31 December 2025 (63.5, S&P 500 566.5), 69.7% below the record. Kohl's closed at $35.69 on 30 June 2022, $28.68 on 1 July 2022 (-19.6%) and $20.41 on 31 December 2025 (57.2, S&P 500 180.8); its operating margin was 5.5% in 2019, 8.6% in 2021 and 3.3% in 2025.

**Limits:** none of the price lines includes dividends, which Macy's paid until 2020 and again from 2022, so they understate what a shareholder earned. The 2008 and 2020 losses are mostly write-downs, which cost no cash in the year they were booked. The data has no store counts or sales per store, so the store numbers come from the company's announcements. How much of the fall in sales came from online shopping, from discount chains or from the merger itself is my reading of the events: the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Steven N. Kaplan (1989), ["Campeau's Acquisition of Federated: Value Destroyed or Value Added"](https://doi.org/10.1016/0304-405X(89)90081-0){:target="_blank"}, *Journal of Financial Economics* 25(2), 191-212, on the buyout that sent Federated into bankruptcy; and Emek Basker (2007), ["The Causes and Consequences of Wal-Mart's Growth"](https://www.aeaweb.org/articles?id=10.1257/jep.21.3.177){:target="_blank"}, *Journal of Economic Perspectives* 21(3), 177-198, on the discount chain that took many of the department stores' shoppers.

{% include ft-charts-script.html %}

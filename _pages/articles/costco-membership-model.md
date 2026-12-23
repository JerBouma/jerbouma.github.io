---
title: "Costco's Membership Model: The Fees Were Most of the Profit"
seo_title: "Costco's Membership Model: Fees, Margins and Share Price"
date: 2033-04-12 15:00:00 +0200
last_modified_at: 2033-12-06
permalink: /articles/costco-membership-model
excerpt: "Costco keeps about half the gross margin of Walmart on what it sells, and its membership fees were equal to more than half of its operating profit in every year from 2019 to 2025. Its shares rose about ninetyfold from 1993 to 2025."
description: "How Costco's membership model works: thin margins on goods, profits from fees, the 2004 Wall Street criticism and what the shares did against Walmart."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A warehouse that charges you to walk in, sells you a limited range in bulk and adds as little as it can to the price. Analysts thought it was too generous to its customers. The accounts show where the profit came from instead."
cover:
  image: /assets/images/articles/costco-membership-model/cover.jpg
  alt: "A new, low warehouse building at dusk behind a gravel lot that is still being laid out as a car park, with orange posts and a mobile phone mast."
  credit: "Costco II construction, UpdateNerd, 2024, cropped, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Costco_II_construction.jpg"
  position: "50% 55%"
  creator: "UpdateNerd"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1976 Sol Price opened a store in a converted aircraft hangar on Morena Boulevard in San Diego. He called it Price Club, and only members could shop there. Seven years later Jim Sinegal, who had worked for Price, opened the first Costco warehouse in Seattle on the same idea. In 1993 the two companies merged into PriceCostco, with about 200 warehouses and $16 billion of yearly sales, and a few years later the combined company took the Costco name.[^about]

How does a retailer make money when it hardly marks up what it sells? Costco's answer is the card at the door. Of every dollar of sales it keeps only about half as much as Walmart after paying for the goods. In every year from 2019 to 2025, the fees its members paid were worth more than half of its operating profit, which is what is left after the goods and all running costs are paid. Investors were not always convinced, but from the end of 1993 to the end of 2025 the shares rose about ninety times. I use Costco's yearly accounts for the fiscal years 1994 to 2025, set against Walmart's, and the share price from the end of 1993 to the end of 2025.

## Half the Margin of Walmart

A warehouse club works differently from a supermarket. A Costco carries about 4,000 different products, against some 30,000 in a typical supermarket,[^about] often in large packs and stacked on pallets. Each product sells in large volumes, the stores are simple, and the price is set close to what the goods cost Costco. The gross margin, the share of sales left after paying for the goods, shows how close:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["COST", "WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2026-06-30")

income = toolkit.get_income_statement()

# Costco's fiscal year ends around 31 August, Walmart's in January (shown under the year in which it starts)
for ticker in ["COST", "WMT"]:
    statement = income.loc[ticker]
    revenue = statement.loc["Revenue", "1994":"2025"]
    gross_margin = statement.loc["Gross Profit", "1994":"2025"] / revenue
    running_costs = statement.loc["Selling, General and Administrative Expenses", "1994":"2025"] / revenue
    operating_margin = statement.loc["Operating Income", "1994":"2025"] / revenue
    print(ticker, gross_margin.round(4).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="cmm-margins" src="/assets/data/article-charts.json" label="Gross margin, running costs and operating margin of Costco and Walmart, fiscal years 1994 to 2025" code=code_margins mcp="What were the revenue, gross profit, selling, general and administrative expenses and operating income of Costco (COST) and Walmart (WMT) in each fiscal year from 1994 to 2025, and the gross margin, expenses and operating margin as a share of revenue?" %}

**From 1996 to 2025 Costco kept about 13 cents of every dollar of sales after paying for its goods, while Walmart kept about 24.** The gap even widened over those years, because Walmart's margin rose while Costco's stayed between 12% and 13.5% in every year from the late 1990s.

What makes this possible is low costs. Costco's running costs, the wages, rent and other costs of keeping the warehouses open, took about a tenth of its sales, half the share at Walmart. It does not get there by paying its staff less. In 2004 BusinessWeek found that a full-time Costco worker earned about $16 an hour, against less than $12 at Walmart's own warehouse club, Sam's Club.[^bw] The savings came from the format: few products, big packs, plain buildings and fast-moving stock. Even so, after its running costs Costco kept only about 3 cents of every dollar of sales, against about 5 at Walmart.

## The Fees Were Most of the Profit

Those 3 cents include something Walmart's stores don't have: the membership fee. Every member pays once a year for a card, $65 for the basic one in the United States from September 2024, and in the year to August 2025 Costco had 81 million paying members. In the United States and Canada more than nine in ten renewed.[^tenk] The fees are almost pure profit, because the goods and the staff are already paid for out of the sales:

{% capture code_fees %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["COST"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31")

segments = toolkit.get_revenue_product_segmentation()
income = toolkit.get_income_statement()

# fiscal years ending around 31 August
fees = segments.loc["Membership", "2019":"2025"]
operating_profit = income.loc["Operating Income", "2019":"2025"]
share_of_profit = fees / operating_profit
```
{% endcapture %}
{% include ft-chart.html id="cmm-fees" src="/assets/data/article-charts.json" label="Costco's membership fees and operating profit, fiscal years 2019 to 2025" code=code_fees mcp="What were the membership fee revenue and the operating income of Costco (COST) in each fiscal year from 2019 to 2025, and the membership fees as a share of operating income?" %}

**In the year to August 2019 Costco's membership fees were equal to about seven tenths of its operating profit, and in the year to August 2025 to about half.** Put differently, if the fees had stopped and nothing else had changed, Costco would have made around 1 to 2 cents on each dollar of goods it sold. The warehouses run close to break-even on their goods, and the card brings in much of the profit.

The share fell because the rest of the business grew faster. Operating profit more than doubled between 2019 and 2025, while the fees grew by about three fifths, with each new member and with the price rise of September 2024, the first since 2017.[^cbs] Even so, the fees are the part of the profit that is there before a single product is sold. That is why I would read the renewal rate and the number of paying members before anything else in Costco's results.

## Wall Street Wanted a Bigger Margin

Not every investor liked the model. In March 2004 Costco reported a quarter that was better than analysts expected, and its shares still fell by about 3.5% that day on worries that its costs were getting out of hand. "At Costco, it's better to be an employee or a customer than a shareholder," a Deutsche Bank analyst, Bill Dreher, told BusinessWeek.[^bw] The complaint was that Costco paid its staff too much and could easily charge its members more. Sinegal did neither. "Wall Street is in the business of making money between now and next Tuesday," he said on television in 2005.[^abc] This is what the shares did from the end of 1993:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["COST", "WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# Costco, Walmart and the S&P 500 = 100 at the close of 31 December 1993
rebased = close.loc["1993-12-31":] / close.loc["1993-12-31"] * 100
to_2020 = rebased.loc[:"2020-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="cmm-price" src="/assets/data/article-charts.json" label="Share price of Costco against Walmart and the S&P 500, 31 December 1993 set to 100, 1994 to 2020 and 1994 to 2025" code=code_price mcp="What were the daily closing prices of Costco (COST), Walmart (WMT) and the S&P 500 (^GSPC) from 31 December 1993 to 31 December 2025, rebased to 100 on 31 December 1993?" %}

**From the end of 2003 to the end of 2025 Costco's shares rose about 23 times, against about 6 times for both Walmart and the S&P 500.** Keeping prices low and pay high did not cost the shareholders in the end. The ride was not always calm, though: in the financial crisis the shares lost close to half their value between the summer of 2008 and March 2009, about as much as the S&P 500.

By the year to August 2025 Costco sold $275 billion of goods and services a year, and its operating margin was 3.8%, the highest in the data from 1994.

At the end of December 2025 a share cost close to ninety times its price at the end of 1993. Walmart's shares rose about 27 times over the same years and the S&P 500 about 15 times, all without dividends. Costco also paid several special dividends on top, so the gap in total return is wider still.

## Then and Now: BJ's Wholesale Club

BJ's Wholesale Club runs the same kind of warehouse club, mostly in the eastern United States. It listed on the New York Stock Exchange on 28 June 2018 at $17 a share,[^bj] and its first annual reports as a listed company made its dependence on the card very plain:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BJ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2026-06-30")

# BJ's fiscal year ends around 31 January and is shown under the year in which it starts
segments = toolkit.get_revenue_product_segmentation()
income = toolkit.get_income_statement()
fees = segments.loc["Membership", "2018":"2025"]
operating_profit = income.loc["Operating Income", "2018":"2025"]

# share price against the S&P 500, 28 June 2018 = 100
prices = Toolkit(["BJ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-06-28", end_date="2025-12-31", benchmark_ticker="^GSPC")
close = prices.get_historical_data()["Close"]
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="cmm-then-now" src="/assets/data/article-charts.json" label="BJ's Wholesale Club's membership fees and operating profit, fiscal years 2018 to 2025, and its share price against the S&P 500 from 28 June 2018 to 31 December 2025" code=code_then_now mcp="What were the membership fee revenue and operating income of BJ's Wholesale Club (BJ) in each fiscal year from 2018 to 2025, and its daily closing prices and those of the S&P 500 (^GSPC) from 28 June 2018 to 31 December 2025, rebased to 100 on 28 June 2018?" %}

**In its first year as a listed company, the year to January 2019, BJ's membership fees were equal to more than nine tenths of its operating profit.** The rest of the business barely broke even. When the pandemic brought more shoppers, BJ's operating margin rose and that share fell to about half. In the year to January 2026 it was about 60%.

From its first day of trading to the end of December 2025 the shares rose about fourfold, against about two and a half times for the S&P 500.

BJ's is a much smaller version of the same business. Most of the margin on the goods goes back to the customer, the card earns it back, and the profit depends on how many people decide each year that the card is still worth paying for. For a company like this I would look at the number of paying members and the renewal rate first, because a drop in either one hits profit directly.

[^about]: [Costco Wholesale, About us: company history](https://www.costco.com/f/-/about){:target="_blank"}
[^bw]: [Stanley Holmes and Wendy Zellner, "The Costco Way: Higher wages mean higher profits. But try telling Wall Street", BusinessWeek, 12 April 2004 (reprinted by LaborNet)](https://labornet.igc.org/news/0404/costco.htm){:target="_blank"}
[^abc]: [Alan B. Goldberg and Bill Ritter, "Costco CEO Finds Pro-Worker Means Profitability", ABC News 20/20, 1 December 2005](https://abcnews.com/2020/Business/story?id=1362779){:target="_blank"}
[^tenk]: [Costco Wholesale, Form 10-K for the fiscal year ended 31 August 2025](https://www.sec.gov/Archives/edgar/data/909832/000090983225000101/cost-20250831.htm){:target="_blank"}
[^cbs]: [CBS News, "Costco raises its annual membership fees for the first time in 7 years", September 2024](https://www.cbsnews.com/news/costco-membership-fee-rising-2024){:target="_blank"}
[^bj]: [BJ's Wholesale Club Holdings, "BJ's Wholesale Club Holdings, Inc. Announces Pricing of Initial Public Offering", 27 June 2018](https://investors.bjs.com/press-releases/press-release-details/2018/BJs-Wholesale-Club-Holdings-Inc-Announces-Pricing-of-Initial-Public-Offering/default.aspx){:target="_blank"}

### Data and method

**Source:** Costco's (COST) and Walmart's (WMT) yearly income statements for the fiscal years 1994 to 2025, Costco's membership fee revenue for the fiscal years 2019 to 2025, BJ's Wholesale Club's (BJ) income statements and membership fee revenue for the fiscal years 2018 to 2025, and daily closing prices of Costco, Walmart and the S&P 500 (^GSPC) from 31 December 1993 and of BJ's from 28 June 2018, to 31 December 2025; all from FinancialModelingPrep. The company history, the 2004 criticism, the 2024 fee rise and BJ's listing follow the sources above.

**How the series is built:** Costco's fiscal year ends on the Sunday nearest to 31 August and carries the name of the year in which it ends, so 2025 is the year to 31 August 2025. Walmart's runs from February to January and BJ's ends on the Saturday nearest to 31 January; both are shown under the year in which they start. Costco's revenue and gross profit include the membership fees. Running costs are selling, general and administrative expenses. Operating profit is as reported. Prices are adjusted for share splits and leave out dividends, including Costco's special dividends; the S&P 500 is a price index.

**What I did to it:** gross margin, running costs and operating margin are each as a share of revenue. Costco's figures start with fiscal 1994, the first full year after the merger with the Price Company; the earlier years in the data cover Costco alone. From 1996 to 2025 Costco's gross margin averaged 12.63% and Walmart's 24.10%, running costs 9.48% against 18.88% and the operating margin 2.99% against 5.06%. Membership fees were $3.352 billion in fiscal 2019 against operating profit of $4.74 billion (70.8%) and $5.323 billion in 2025 against $10.38 billion (51.3%); without the fees, operating profit was 0.93% of the remaining revenue in 2019 and 1.87% in 2025. Costco fell 3.53% on 3 March 2004. With 31 December 1993 as 100, Costco stood at 386.1 at the end of 2003, 724.4 at the end of 2007, 399.2 on 9 March 2009 (48.5% below its close of 8 July 2008, while the S&P 500 fell 46.9% over the same days) and 8,954.7 on 31 December 2025 (close $862.34); Walmart at 2,671.7 and the S&P 500 at 1,467.6. From 31 December 2003 to 31 December 2025 Costco rose 23.2 times, Walmart 6.3 times and the S&P 500 6.2 times. The share prices are shown as the last close of each week. BJ's first close was $22.00 on 28 June 2018; its fees were $0.283 billion against operating profit of $0.303 billion in fiscal 2018 (93.2%) and $0.500 billion against $0.846 billion in 2025 (59.1%), and its operating margin went from 2.33% to 3.94%. With 28 June 2018 as 100, BJ's stood at 409.2 on 31 December 2025, against 252.0 for the S&P 500.

**Limits:** the split of revenue that shows Costco's membership fees starts with fiscal 2019 in this data, so the fee share for earlier years is not charted. Setting fees against operating profit is a way to show their weight, not a split of the profit: the fees also pay for part of the running costs, and without them Costco would price its goods differently. A share price moves on many things at once; the fall of 3 March 2004 also reflected the quarter's results.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Costco's [Form 10-K for the fiscal year ended 31 August 2025](https://www.sec.gov/Archives/edgar/data/909832/000090983225000101/cost-20250831.htm){:target="_blank"}, with the membership numbers, renewal rates and fee structure in its business section; and BJ's Wholesale Club's [final prospectus of June 2018](https://www.sec.gov/Archives/edgar/data/1531152/000119312518207533/d494927d424b4.htm){:target="_blank"}, which explains the warehouse club model and the role of membership fees from the point of view of a company about to list.

{% include ft-charts-script.html %}

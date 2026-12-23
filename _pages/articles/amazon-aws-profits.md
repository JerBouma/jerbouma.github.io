---
title: "AWS: 14% of Amazon's Sales, 72% of Its Operating Income"
seo_title: "AWS Profit Share: 72% of Amazon's Operating Income"
date: 2028-01-25 15:00:00 +0100
last_modified_at: 2027-06-29
permalink: /articles/amazon-aws-profits
excerpt: "Amazon was known as a shop that hardly made a profit, until a report in 2015 showed how much its business of renting out computers earned."
description: "AWS's profit share at Amazon in numbers: 14% of revenue and 72% of operating income from 2014 to 2024, a 37% margin in 2024 and $191 billion of investment."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Amazon spent the 2000s and early 2010s building one of the largest shops in the world. Somewhere inside it was a second business, and investors could only guess what it earned."
cover:
  image: /assets/images/articles/amazon-aws-profits/cover.jpg
  alt: "An aerial view of long, pale data centre halls with rows of cooling units on their roofs and a fourth hall under construction, between a dark access road and dry brown fields."
  credit: "AWS data centres near Boardman, Oregon, Tedder, August 2023, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Amazon_AWS_us-west-2_morrow_east_AZ_01.jpg"
  position: "50% 50%"
  creator: "Tedder"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the spring of 2015 Amazon was growing fast and earning very little. It spent heavily on low prices, warehouses and new ventures, and in 2014 the whole company's operating income, what is left of sales after the costs of running the business, was less than $200 million on almost $89 billion of sales. Somewhere in those figures was a business that had little to do with selling goods: Amazon Web Services, which rented out storage and computing power to other companies.

This is the story of what happened when Amazon showed what that business earned, and of how much the company came to lean on what was inside it. I follow it through the segment notes, which split the results by business, in Amazon's annual reports for 2014 to 2024, its cash flow statements and its share price over the same years.

## A Business Hidden in a Line Called 'Other'

Amazon launched AWS in the spring of 2006. In Amazon's own words, the idea was that "even a kid in a college dorm room" could use the same computing power as the largest companies.[^origins] It started with storage and, a few months later, added computers that customers could use over the internet. For nine years Amazon gave no profit figure for it. AWS was part of the North America segment, and its sales sat in a line called 'Other' together with advertising and credit card agreements. In its annual report for 2014 the company said that it would report AWS on its own from the first quarter of 2015.[^10k2014] Amazon and the S&P 500 around that first report, both set to 100 on the last close before it:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# set to 100 on 23 April 2015, the last close before the results
rebased = prices / prices.loc["2015-04-23"] * 100

next_day = prices.loc["2015-04-24"] / prices.loc["2015-04-23"] - 1
largest_rises = prices["AMZN"].pct_change().nlargest(5)
end_of_year = rebased.loc[["2015-12-31", "2024-12-31"]]
```
{% endcapture %}
{% include ft-chart.html id="aws-price" src="/assets/data/article-charts.json" label="Share price of Amazon and the S&P 500, closing prices with 23 April 2015 set to 100, daily for 2015 and weekly from January 2014 to December 2024" code=code_price mcp="What were the daily closing prices of Amazon (AMZN) and the S&P 500 (^GSPC) from 1 January 2014 to 31 December 2024, how much did each change on 24 April 2015, and how far above their close of 23 April 2015 were they on 31 December 2015 and on 31 December 2024?" %}

**The next day Amazon's shares rose 14%, their largest one-day rise in the eleven years shown.**

The figures came out after the market closed on 23 April 2015, and they showed that AWS was clearly profitable.[^q1] It kept about one dollar in six of its sales as operating income, counted before the cost of the shares it paid its staff with. It also earned a large part of the company's profit on a small part of its sales. That also meant the rest of Amazon made less than the total had suggested. The S&P 500 hardly moved that day. The same report had better results for the North American stores as well, so the cloud was not the only news. By the end of the year Amazon's shares were far above their level before the report, while the index had lost a little.

## The Cloud Carried the Stores Through Their Bad Years

Amazon reports three segments: North America and International, which hold the stores, and AWS. Operating income per segment shows how unevenly the profit was spread:

{% capture code_segments %}
```python
# pip install financetoolkit pandas
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

revenue = toolkit.get_income_statement().loc["Revenue"].astype(float) / 1e6
revenue.index = revenue.index.astype(str)

# millions of dollars, segment information in Amazon's 10-K for 2016, 2019, 2022, 2024 and 2025
years = [str(year) for year in range(2014, 2026)]
operating_income = pd.DataFrame(
    {
        "AWS": [458, 1507, 3108, 4331, 7296, 9201, 13531, 18532, 22841, 24631, 39834, 45606],
        "North America": [360, 1425, 2361, 2837, 7267, 7033, 8651, 7271, -2847, 14877, 24967, 29619],
        "International": [-640, -699, -1283, -3062, -2142, -1693, 717, -924, -7746, -2656, 3792, 4750],
    },
    index=years,
)
aws_revenue = pd.Series([4644, 7880, 12219, 17459, 25655, 35026, 45370, 62202, 80096, 90757, 107556, 128725], index=years)

total = operating_income.sum(axis=1)
share_of_operating_income = operating_income["AWS"] / total
share_of_revenue = aws_revenue / revenue

# the period of the text and of the second chart tab; the third tab runs to 2025
share_to_2024 = share_of_operating_income.loc["2015":"2024"]
whole_period = (
    operating_income.loc[:"2024", "AWS"].sum() / total.loc[:"2024"].sum(),
    aws_revenue.loc[:"2024"].sum() / revenue.loc[:"2024"].sum(),
)
```
{% endcapture %}
{% include ft-chart.html id="aws-segments" src="/assets/data/article-charts.json" label="Amazon's operating income by segment per year, 2014 to 2024, in billions of dollars, and AWS as a share of Amazon's operating income and revenue, 2015 to 2024 and 2015 to 2025" code=code_segments mcp="What was Amazon's (AMZN) revenue per product segment in each year from 2015 to 2025, what share of total revenue came from Amazon Web Services, and what was the operating income of the whole company in each of those years?" %}

**Over eleven years AWS earned 72% of Amazon's operating income, on a seventh of its sales.**

In three of those years, 2014, 2017 and 2022, it earned more than the whole company. In 2017 the stores outside North America lost more than the ones in it made. In 2022 the strain was larger. During the pandemic people had bought far more online and Amazon had expanded its warehouses to keep up. When sales growth slowed, it still had to pay for that capacity, together with higher transport costs and wages, and both store segments lost money. Without AWS, Amazon would have made an operating loss in 2022.

Then the stores recovered. In 2024 they earned more than in any year before, and the cloud's share of operating income fell below three fifths, even though its own profit was the highest it had been. Without 2024 the share over the period comes closer to four fifths, so the number depends quite a bit on where you stop counting.

In 2025 the balance hardly changed. AWS earned 57% of Amazon's operating income, a little less than the year before, on 18% of its revenue. The cloud's share slipped because the profit of the stores grew faster than that of the cloud.

## Renting Out Computers Paid Better Than Selling Goods

The operating margin, operating income as a share of revenue, shows why the split was so uneven. I put the two store segments together as 'the rest of Amazon':

{% capture code_margins %}
```python
# pip install pandas
import pandas as pd

# millions of dollars, segment information in Amazon's 10-K for 2016, 2019, 2022 and 2024
years = [str(year) for year in range(2014, 2025)]
revenue = pd.DataFrame(
    {
        "AWS": [4644, 7880, 12219, 17459, 25655, 35026, 45370, 62202, 80096, 90757, 107556],
        "Amazon": [88988, 107006, 135987, 177866, 232887, 280522, 386064, 469822, 513983, 574785, 637959],
    },
    index=years,
)
operating_income = pd.DataFrame(
    {
        "AWS": [458, 1507, 3108, 4331, 7296, 9201, 13531, 18532, 22841, 24631, 39834],
        "Amazon": [178, 2233, 4186, 4106, 12421, 14541, 22899, 24879, 12248, 36852, 68593],
    },
    index=years,
)
for frame in (revenue, operating_income):
    frame["Rest of Amazon"] = frame["Amazon"] - frame["AWS"]

margins = operating_income / revenue

# percentage points each part adds to the margin of the whole company
contribution = operating_income[["AWS", "Rest of Amazon"]].div(revenue["Amazon"], axis=0) * 100
change = contribution.loc["2024"] - contribution.loc["2015"]

# the longer life of servers lowered depreciation by $3.2 billion in 2024
margin_before_change = (operating_income.loc["2024", "AWS"] - 3200) / revenue.loc["2024", "AWS"]
```
{% endcapture %}
{% include ft-chart.html id="aws-margins" src="/assets/data/article-charts.json" label="Operating margin of AWS and of the rest of Amazon per year, 2014 to 2024, and the revenue of both in billions of dollars" code=code_margins mcp="What were Amazon's (AMZN) total revenue, operating income and operating margin in each year from 2014 to 2024, and how much revenue did Amazon Web Services bring in per year from 2015 to 2024?" %}

**AWS kept about 30 cents of every dollar of sales as operating income, the rest of Amazon about 2 cents.**

A shop has to buy what it sells, store it and bring it to the door, and those costs come back with every order. AWS rents out the use of its data centres to many customers at the same time. Its revenue also grew far faster than that of the stores, so the more profitable business became a larger part of the whole. Even so, the stores did almost as much as the cloud to lift Amazon's margin over these years. Much of that came from services to other sellers and from advertising, for which Amazon publishes revenue but no profit. That is easy to miss when only the cloud's share is quoted.

Part of the jump in the AWS margin in 2024 came from the accounting. A company spreads the cost of a server over the years it is expected to last, which is called depreciation, and from January 2024 Amazon set that at six years instead of five.[^10k2024] That lowered depreciation by $3.2 billion in 2024, mostly at AWS. Amazon had made similar changes in 2020 and 2022, and in the same report it partly reversed the last one, going back to five years for some of its equipment from 2025.

## Most of the Cloud's Profit Went Into New Data Centres

A high margin says nothing yet about the money needed to earn it. Amazon also reports how much property and equipment each segment added:

{% capture code_capex %}
```python
# pip install financetoolkit pandas
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2024-12-31", enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement()
cash_from_operations = cash_flow.loc["Cash Flow from Operations"]
capital_expenditure = -cash_flow.loc["Capital Expenditure"]

# millions of dollars, segment information in Amazon's 10-K for 2016, 2019, 2022 and 2024
years = [str(year) for year in range(2014, 2025)]
additions = pd.DataFrame(
    {
        "AWS": [4295, 4681, 5193, 9190, 9783, 13058, 16530, 22047, 27755, 24843, 53267],
        "North America": [2833, 2485, 5132, 13200, 10749, 11752, 29889, 37397, 23682, 17529, 24348],
        "International": [767, 658, 1680, 5196, 2476, 3298, 8072, 10259, 6711, 4144, 6643],
        "Corporate": [1586, 1801, 1580, 2197, 2060, 1910, 3485, 2622, 2688, 1828, 1494],
    },
    index=years,
)
aws = pd.DataFrame(
    {
        "revenue": [4644, 7880, 12219, 17459, 25655, 35026, 45370, 62202, 80096, 90757, 107556],
        "operating income": [458, 1507, 3108, 4331, 7296, 9201, 13531, 18532, 22841, 24631, 39834],
        "depreciation": [1673, 2576, 3461, 4524, 6095, 8158, 7603, 10653, 9876, 12531, 13320],
    },
    index=years,
)

additions["Rest of Amazon"] = additions["North America"] + additions["International"]

additions_per_dollar_of_revenue = additions["AWS"] / aws["revenue"]
left_after_investment = aws["operating income"] + aws["depreciation"] - additions["AWS"]
total_left = left_after_investment.sum()
```
{% endcapture %}
{% include ft-chart.html id="aws-capex" src="/assets/data/article-charts.json" label="Amazon's additions to property and equipment by segment, and its cash from operations and capital expenditure, per year, 2014 to 2024, in billions of dollars" code=code_capex mcp="What were Amazon's (AMZN) cash flow from operations, capital expenditure and free cash flow in each year from 2014 to 2024?" %}

**AWS added more property and equipment from 2014 to 2024 than it earned in operating income.**

Depreciation is a cost that takes no cash in the year it is booked, so to see what was left I add it back and subtract the new property and equipment. Over the eleven years that leaves about a quarter of the reported operating income, before tax. For most of the period the business grew into its capacity, and each dollar of revenue needed less new equipment than the one before. In 2024 that turned. AWS had its most profitable year so far and put all of it back into equipment. Most of what Amazon spent on technology infrastructure was meant for the growth of AWS.

The stores had their own wave of building during the pandemic, larger than that of the cloud, and in 2021 and 2022 Amazon spent more on property and equipment than its business brought in. Amazon had been through a time of heavy spending and thin profits before, as I wrote in [how Amazon's shares fell 94% while its sales doubled](/articles/amazon-dot-com-crash). This time one segment earned enough to carry the other two.

## Then and Now: Google Cloud Started With a Loss

On 2 February 2021 Jeff Bezos told Amazon's staff that Andy Jassy, who had run AWS since 2006, would take over as chief executive later that year.[^jassy] After the close of the same day Alphabet, the parent of Google, showed for the first time what its own cloud business earned, and for 2020 that was a loss of more than $5 billion.[^alphabet] The operating income of Google Cloud from 2018 to 2024, with Alphabet's share price in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit pandas
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["GOOGL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-06-01", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# set to 100 on 2 February 2021, the last close before the results
rebased = prices / prices.loc["2021-02-02"] * 100
next_day = prices.loc["2021-02-03"] / prices.loc["2021-02-02"] - 1
end_of_2024 = rebased.loc["2024-12-31"]

# millions of dollars, segment information in Alphabet's 10-K for 2020, 2023 and 2024
google_cloud = pd.DataFrame(
    {
        "revenue": [5838, 8918, 13059, 19206, 26280, 33088, 43229],
        "operating income": [-4348, -4645, -5607, -2282, -1922, 1716, 6112],
        "Alphabet": [27524, 34231, 41224, 78714, 74842, 84293, 112390],
    },
    index=[str(year) for year in range(2018, 2025)],
)
margin = google_cloud["operating income"] / google_cloud["revenue"]
share_of_alphabet = google_cloud["operating income"] / google_cloud["Alphabet"]
```
{% endcapture %}
{% include ft-chart.html id="aws-then-now" src="/assets/data/article-charts.json" label="Operating income of Google Cloud per year, 2018 to 2024, in billions of dollars, and the share price of Alphabet and the S&P 500, weekly closing prices with 2 February 2021 set to 100, June 2020 to December 2024" code=code_then_now mcp="What were the daily closing prices of Alphabet (GOOGL) and the S&P 500 (^GSPC) from 1 June 2020 to 31 December 2024, how much did each change on 3 February 2021, and how much revenue did Google Cloud bring in per year from 2018 to 2024?" %}

**Google Cloud first made a profit in 2023, and in 2024 it earned 5% of Alphabet's operating income.**

Alphabet's shares still rose 7% the next day, when the same report showed strong advertising sales, and by the end of 2024 they had almost doubled, well ahead of the S&P 500.

In both companies the segment figures showed two businesses with very different margins behind one profit. At Amazon the new business carried the old one, and at Alphabet advertising paid for the cloud for years. At about the same size, Google Cloud in 2024 kept some 14 cents of each dollar of sales and AWS in 2020 about 30. So size alone doesn't explain the margin of AWS. My reading is that the head start of AWS, and its customers' use of more of its services, count as well, but the segment notes can't show that.

For a company built this way, I would read three series next to the group's profit: each segment's share of operating income, its additions to property and equipment per dollar of revenue, and the number of years over which it writes off its servers. The last one is in the notes on accounting estimates, and at AWS a change in it was worth up to 3 percentage points of margin in one year.

[^origins]: [Amazon Web Services, our origins](https://aws.amazon.com/about-aws/our-origins/){:target="_blank"}
[^10k2014]: [Amazon, annual report on Form 10-K for 2014](https://www.sec.gov/Archives/edgar/data/1018724/000101872415000006/amzn-20141231x10k.htm){:target="_blank"}
[^q1]: [Amazon, results for the first quarter of 2015, 23 April 2015](https://www.sec.gov/Archives/edgar/data/1018724/000101872415000036/amzn-20150331xex991.htm){:target="_blank"}
[^10k2024]: [Amazon, annual report on Form 10-K for 2024](https://www.sec.gov/Archives/edgar/data/1018724/000101872425000004/amzn-20241231.htm){:target="_blank"}
[^jassy]: [Jeff Bezos, email to Amazon employees, 2 February 2021](https://www.aboutamazon.com/news/company-news/email-from-jeff-bezos-to-employees){:target="_blank"}, and Amazon's [annual report on Form 10-K for 2020](https://www.sec.gov/Archives/edgar/data/1018724/000101872421000004/amzn-20201231.htm){:target="_blank"}, executive officers
[^alphabet]: [Alphabet, results for the fourth quarter of 2020, 2 February 2021](https://www.sec.gov/Archives/edgar/data/1652044/000165204421000006/googexhibit991q420.htm){:target="_blank"}

### Data and method

**Source:** revenue, operating income, additions to property and equipment and depreciation by segment are from the segment information in Amazon's annual reports on Form 10-K for [2016](https://www.sec.gov/Archives/edgar/data/1018724/000101872417000011/amzn-20161231x10k.htm){:target="_blank"}, [2019](https://www.sec.gov/Archives/edgar/data/1018724/000101872420000004/amzn-20191231x10k.htm){:target="_blank"}, [2022](https://www.sec.gov/Archives/edgar/data/1018724/000101872423000004/amzn-20221231.htm){:target="_blank"} and [2024](https://www.sec.gov/Archives/edgar/data/1018724/000101872425000004/amzn-20241231.htm){:target="_blank"}, which together cover 2014 to 2024, and 2025 is from the [10-K for 2025](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm){:target="_blank"}. The first quarter of 2015 is from [Amazon's release of 23 April 2015](https://www.sec.gov/Archives/edgar/data/1018724/000101872415000036/amzn-20150331xex991.htm){:target="_blank"} and the earlier treatment of AWS from the [10-K for 2014](https://www.sec.gov/Archives/edgar/data/1018724/000101872415000006/amzn-20141231x10k.htm){:target="_blank"}. Google Cloud is from [Alphabet's release of 2 February 2021](https://www.sec.gov/Archives/edgar/data/1652044/000165204421000006/googexhibit991q420.htm){:target="_blank"} and its 10-K for [2020](https://www.sec.gov/Archives/edgar/data/1652044/000165204421000010/goog-20201231.htm){:target="_blank"}, [2023](https://www.sec.gov/Archives/edgar/data/1652044/000165204424000022/goog-20231231.htm){:target="_blank"} and [2024](https://www.sec.gov/Archives/edgar/data/1652044/000165204425000014/goog-20241231.htm){:target="_blank"}. Daily closing prices and Amazon's cash flow statements are from FinancialModelingPrep.

**How the series is built:** the segments add up to Amazon's consolidated revenue and operating income in every year. Costs that the segments share, such as data centres, are divided by Amazon according to use, so a segment's profit also depends on that division. Segment operating income is after stock-based compensation, except in the figures for the first quarter of 2015, which Amazon reported before it. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** the rest of Amazon is the North America and International segments added together. The contributions to the company's margin divide the operating income of each part by the revenue of the whole company, and the two changes don't add up exactly to the total because of rounding. What is left after investment is operating income plus depreciation minus additions to property and equipment, before tax and working capital. The share prices are set to 100 on 23 April 2015 for Amazon and on 2 February 2021 for Alphabet.

**Limits:** Amazon gives no operating income for advertising, subscriptions or services to sellers, so the rest of Amazon hides large differences. Additions include leased equipment and aren't the same as cash paid. The margin of 34.1% for 2024 assumes that the whole effect of the longer server life landed in AWS, where Amazon says most of it did. FinancialModelingPrep has $4.35 billion of operating income for Amazon in 2016 and the 10-K $4.19 billion, and I use the 10-K.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, with the segment figures from the filings written out in it. The MCP button has a question that returns the prices, revenue and cash flows, but not the operating income by segment, which only the filings have.

**Further reading:** Philip G. Berger and Rebecca Hann, "[The Impact of SFAS No. 131 on Information and Monitoring](https://ideas.repec.org/a/bla/joares/v41y2003i2p163-223.html){:target="_blank"}" (Journal of Accounting Research, 2003), on what investors learned when US companies had to report their segments the way management sees them. Amazon, [annual report on Form 10-K for 2024](https://www.sec.gov/Archives/edgar/data/1018724/000101872425000004/amzn-20241231.htm){:target="_blank"}, with the segment note and the change in the life of its servers.

{% include ft-charts-script.html %}

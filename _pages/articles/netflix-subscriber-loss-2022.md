---
title: "Netflix's 2022 Subscriber Loss: Only the Multiple Fell"
date: 2027-07-27 15:00:00 +0200
last_modified_at: 2027-07-27
permalink: /articles/netflix-subscriber-loss-2022
excerpt: "Netflix lost 0.2 million of its 222 million memberships in the first quarter of 2022 and 35% of its share price in a day. From the peak to the low the shares fell 76%, while earnings per share over four quarters hardly changed."
description: "Netflix's 2022 subscriber loss in numbers: 0.2 million members, a 35% fall in one day and a price-to-earnings ratio that went from 62 to 15 in six months."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Netflix lost fewer than one in a thousand members and more than a third of its market value overnight. Its profit was about the same as before, so it was the price investors would pay for that profit which fell."
key_points:
  - "Netflix's shares fell 35% on 20 April 2022, the day after it reported a loss of 0.2 million memberships out of 222 million and forecast a loss of another 2 million."
  - "Between 17 November 2021 and 11 May 2022 the shares lost 76%, the price-to-earnings ratio went from 62 to 15, and earnings per share over four quarters only moved from $11.09 to $11.02."
  - "The shares passed their 2021 record on 20 August 2024, but 72% of the rise from the low to the end of 2024 was a higher ratio, so most of the recovery rested on expectations as well."
cover:
  image: /assets/images/articles/netflix-subscriber-loss-2022/cover.jpg
  alt: "A modern office building in Los Gatos, California, with a long glass balcony floor above beige walls, conifers in front and a green traffic light."
  credit: "One of Netflix's office buildings in Los Gatos, California, cropped from a photo by Coolcaesar, July 2018, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:101_Albright_Way.jpg"
  position: "50% 50%"
  creator: "Coolcaesar"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

Netflix lost 0.2 million memberships in the first quarter of 2022, on a total of 222 million. It reported this after the close on 19 April, and the next day its shares fell 35%, from $349 to $226.

What was lost that was worth so much? In terms of profit, hardly anything. Between their record of 17 November 2021 and their low of 11 May 2022 the shares fell 76%, and the earnings per share of the last four published quarters went from $11.09 to $11.02. What changed was the price paid for each dollar of those earnings, from 62 times to 15 times. That makes it a useful case for anyone who values a growing company, because the two parts of a share price, the earnings and the multiple, can rarely be told apart this clearly. I follow them through Netflix's daily share price, its quarterly statements and the membership numbers in its letters to shareholders, from 2020 to 2024.

## Half the Fall Came Before the First Lost Member

The 35% is the number people remember, but it was the second large fall of that year. Netflix and the S&P 500, both set to 100 on 17 November 2021, with a first step down in January and a second in April:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NFLX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 17 November 2021, Netflix's highest close before the fall
rebased = prices / prices.loc["2021-11-17"] * 100

before_the_loss = rebased.loc["2022-04-19"]
lowest = rebased.loc["2022-05-11"]
daily_change = prices["NFLX"].pct_change().loc[["2022-01-21", "2022-04-20"]]
back_above_record = prices["NFLX"].loc["2022":].gt(prices.loc["2021-11-17", "NFLX"]).idxmax()
```
{% endcapture %}
{% include ft-chart.html id="n22-price" src="/assets/data/article-charts.json" label="Share price of Netflix and the S&P 500, closing prices with 17 November 2021 set to 100, daily from October 2021 to December 2022 and weekly from January 2021 to December 2024" code=code_price mcp="What were the daily closing prices of Netflix (NFLX) and the S&P 500 (^GSPC) from 1 October 2021 to 31 December 2022, how far was Netflix below its close of 17 November 2021 on 19 April, 20 April and 11 May 2022, and how much did it fall on 21 January 2022?" %}

**By 19 April 2022, hours before the loss was published, the shares were already 50% below their record, against 5% for the S&P 500.** On 20 January Netflix had reported 8.3 million new memberships for the last quarter of 2021, close to its own forecast. But for the first quarter of 2022 it expected only 2.5 million, against 4.0 million a year earlier, and the shares fell 22% the next day.

So in January investors learned that growth was slowing, and in April that it had stopped. In the letter of 19 April Netflix forecast that it would lose another 2 million memberships in the second quarter. Pershing Square, a hedge fund that had bought about 3.1 million shares in January, sold all of them and wrote to its investors that it had lost confidence in its ability to predict the company's prospects. The low came three weeks later, at $166, when the S&P 500 was 16% below its level of November.

## The Loss Was Small and Over in Two Quarters

Netflix had lost customers before. After a price rise in 2011 it [lost 800,000 US subscribers in one quarter](/articles/netflix-qwikster-2011), and its total hadn't fallen since. The memberships it added in each quarter from 2020 to 2024, with two small bars below zero in the middle:

{% capture code_members %}
```python
# pip install pandas
import pandas as pd

# paid memberships in millions at the end of each quarter, Netflix letters to shareholders
quarters = [f"{year}Q{quarter}" for year in range(2020, 2025) for quarter in range(1, 5)]
total = [182.86, 192.95, 195.15, 203.66, 207.64, 209.18, 213.56, 221.84, 221.64, 220.67,
         223.09, 230.75, 232.50, 238.39, 247.15, 260.28, 269.60, 277.65, 282.72, 301.63]
added = [15.77, 10.09, 2.20, 8.51, 3.98, 1.54, 4.38, 8.28, -0.20, -0.97,
         2.41, 7.66, 1.75, 5.89, 8.76, 13.12, 9.33, 8.05, 5.07, 18.91]
members = pd.DataFrame({"Total": total, "Added": added}, index=quarters)

added_per_year = members["Added"].groupby(members.index.str[:4]).sum()
lost = members.loc[["2022Q1", "2022Q2"], "Added"].sum()
share_of_total = lost / members.loc["2021Q4", "Total"]
```
{% endcapture %}
{% include ft-chart.html id="n22-members" src="/assets/data/article-charts.json" label="Paid memberships Netflix added in each quarter and its total at the end of it, in millions, first quarter of 2020 to fourth quarter of 2024" code=code_members mcp="What was Netflix's (NFLX) revenue in each quarter from the first quarter of 2020 to the fourth quarter of 2024, and how much did it grow compared with the same quarter a year earlier?" %}

**Over the two quarters together Netflix lost 1.2 million memberships, 0.5% of the total, and by the end of September 2022 it had more than at the start of the year.** The first quarter would even have been a gain of 0.5 million without Russia, where Netflix stopped its service after the invasion of Ukraine and gave up 0.7 million memberships. The second quarter ended with a loss of 1.0 million, half of what it had forecast.

The slowdown behind it was real, though. Netflix added 37 million memberships in 2020, 18 million in 2021 and 9 million in 2022. In its April letter the company wrote that the pandemic had "obscured the picture". It had read the weak growth of 2021 as the bill for the rush of 2020, and now believed that something more lasting was going on. One cause it named was account sharing: next to the 222 million households that paid, more than 100 million were watching on an account that someone else paid for.

## Earnings Stayed at $11 While the Multiple Fell From 62 to 15

A share price is the earnings per share times the price-to-earnings ratio, so a fall can be split between the two. I use the trailing ratio, on the diluted earnings of the last four quarters that had been published on the day. The ratio per week, with the earnings per share in the second tab and the ratio up to the end of 2025 in the third:

{% capture code_multiple %}
```python
# pip install financetoolkit numpy
import numpy as np
from financetoolkit import Toolkit

toolkit = Toolkit(["NFLX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2025-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"]["NFLX"].dropna() * 10
prices.index = prices.index.astype(str)

# earnings per share over four quarters, in dollars of before the 10-for-1 split of 2025
income = toolkit.get_income_statement()
earnings_per_share = income.loc["Net Income"] / income.loc["Weighted Average Shares Diluted"] * 10
trailing = earnings_per_share.rolling(4).sum()
trailing.index = trailing.index.astype(str)

# the last quarter that had been published on each day
last_quarter = {"2021-11-17": "2021Q3", "2022-04-19": "2021Q4", "2022-04-20": "2022Q1", "2022-05-11": "2022Q1", "2024-12-31": "2024Q3", "2025-12-31": "2025Q3"}
ratio = {day: prices[day] / trailing[quarter] for day, quarter in last_quarter.items()}

# how much of the fall and of the recovery came from the ratio, in logarithms
fall = np.log(ratio["2022-05-11"] / ratio["2021-11-17"]) / np.log(prices["2022-05-11"] / prices["2021-11-17"])
recovery = np.log(ratio["2024-12-31"] / ratio["2022-05-11"]) / np.log(prices["2024-12-31"] / prices["2022-05-11"])
```
{% endcapture %}
{% include ft-chart.html id="n22-multiple" src="/assets/data/article-charts.json" label="Netflix's share price divided by the earnings per share of the last four published quarters, weekly, January 2021 to December 2024 and, in the third tab, to December 2025, and its diluted earnings per share over four quarters in dollars, fourth quarter of 2020 to fourth quarter of 2024" code=code_multiple mcp="What were Netflix's (NFLX) net income and diluted weighted average shares in each quarter from the first quarter of 2020 to the third quarter of 2025, and what were its closing prices on 17 November 2021, 11 May 2022, 31 December 2024 and 31 December 2025?" %}

**More than 99% of the fall came from the ratio, which went from 62 to 15, and less than 1% from earnings.** On 20 April alone it dropped from 31 to 21. Earnings per share did fall later, to $9.31 over the four quarters to March 2023. By the time that was published the shares were at twice their low.

A trailing ratio puts everything investors expect about the future into the multiple, so this doesn't say they were irrational. At 62 times earnings most of the value sits in profits that are many years away. If those are expected to grow more slowly, the price can fall a lot without any profit having been lost. Interest rates were going up in the same months, which lowers the value of distant profits too, and the numbers here can't separate that effect from the members.

The ratio climbed back later, as the next section shows, and in December 2025 it was 39, after 51 at the end of 2024. Earnings per share over the last four published quarters had grown from $17.65 to $23.94 in that year, so the share price ended only a little higher.

## Growth Came Back After Netflix Charged for Sharing

The other number that slowed was revenue, and it did so for longer than the memberships. Revenue growth against the year before, the operating margin and the free cash flow, where growth bottoms out at the end of 2022 and the cash follows in 2023:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NFLX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2024-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)
revenue_growth = income["Revenue"].pct_change(4)
operating_margin = income["Operating Income"] / income["Revenue"]

cash_flow = toolkit.get_cash_flow_statement().T / 1e9
cash_flow.index = cash_flow.index.astype(str)
per_year = cash_flow[["Free Cash Flow", "Common Stock Purchased"]].groupby(cash_flow.index.str[:4]).sum()

yearly = income[["Revenue", "Operating Income"]].groupby(income.index.str[:4]).sum()
margin_per_year = yearly["Operating Income"] / yearly["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="n22-growth" src="/assets/data/article-charts.json" label="Netflix's revenue growth against the same quarter a year earlier and its operating margin, first quarter of 2020 to fourth quarter of 2024, and its free cash flow and share buybacks in billions of dollars per year, 2019 to 2024" code=code_growth mcp="What were Netflix's (NFLX) revenue growth against the same quarter a year earlier and its operating margin in each quarter from 2020 to 2024, and what were its free cash flow and its spending on share buybacks in each year from 2019 to 2024?" %}

**Revenue growth fell from 24% in the first quarter of 2021 to 2% in the last quarter of 2022, and was back at 16% two years later.** The 2% looks worse than it was. Netflix earns a large part of its revenue outside the US, and at constant exchange rates it would have been 10%.

The answer to the slowdown was to charge for what people were already using. A cheaper plan with advertising started in 12 countries in November 2022. In May 2023 Netflix began to charge for sharing an account with another household in more than 100 countries. It had expected cancellations, as in 2011, and called them low in its next letter. It added 30 million memberships in 2023 and 41 million in 2024, which was more than in 2020, the first year of the pandemic.

Next to that, it kept its costs in hand. The April letter promised to hold the operating margin at around 20%, and after 18% in 2022 it rose to 27% in 2024. Free cash flow, the cash from operations minus capital spending, went from about zero in 2021 to $6.9 billion in 2023. Part of that was one-off, because the strikes of writers and actors in 2023 took about $1 billion out of that year's spending on content.

I also find the buybacks telling. Netflix bought none of its own shares in 2022, when they were at their lowest, and in the April letter it pointed to its acquisitions, its debt and the cash it wanted to keep. It bought $6.0 billion in 2023 and $6.3 billion in 2024, at much higher prices.

The shares closed above their old record on 20 August 2024 and ended that year at $891, 5.4 times their low. Here too the ratio did most of the work. It went back from 15 to 51, which explains 72% of the rise, and the growth in earnings per share to $17.65 explains the other 28%.

## Then and Now: Charter Earned More and Fell as Far

Charter sells internet connections in the US under the name Spectrum. It is an older kind of subscription business, and its customer count stopped growing as well. On 25 July 2025 it reported that it had lost 117,000 internet customers in the second quarter, and its shares fell 18% that day. Charter from its record close of 2 September 2021 to the end of 2025, with earnings per share that go the other way in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit numpy
import numpy as np
from financetoolkit import Toolkit

toolkit = Toolkit(["CHTR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2025-12-31", quarterly=True, benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)
rebased = prices.loc["2021-09-02":] / prices.loc["2021-09-02"] * 100
day_of_the_results = prices["CHTR"].pct_change()["2025-07-25"]

income = toolkit.get_income_statement()
earnings_per_share = income.loc["Net Income"] / income.loc["Weighted Average Shares Diluted"]
trailing = earnings_per_share.rolling(4).sum()
trailing.index = trailing.index.astype(str)

ratio_at_the_peak = prices.loc["2021-09-02", "CHTR"] / trailing["2021Q2"]
ratio_at_the_end = prices.loc["2025-12-31", "CHTR"] / trailing["2025Q3"]

net_income = income.loc["Net Income"].rolling(4).sum() / 1e9
shares = income.loc["Weighted Average Shares Diluted"] / 1e6
```
{% endcapture %}
{% include ft-chart.html id="n22-then-now" src="/assets/data/article-charts.json" label="Share price of Charter Communications and the S&P 500, weekly closing prices with 2 September 2021 set to 100, and Charter's earnings per share over four quarters and price-to-earnings ratio, September 2021 to December 2025" code=code_then_now mcp="What were the closing prices of Charter Communications (CHTR) and the S&P 500 (^GSPC) on 2 September 2021, 24 July 2025, 25 July 2025 and 31 December 2025, and what were Charter's net income and diluted weighted average shares in each quarter from the third quarter of 2020 to the third quarter of 2025?" %}

**Charter's shares lost 75% in a little over four years, about as much as Netflix's in six months, while its earnings per share rose 91%, from $18.82 to $36.02.** The price-to-earnings ratio went from 44 to 6. Two things lifted the earnings per share: net income over four quarters rose 32%, and buybacks cut the number of shares by 31%. In terms of customers there was little change, with 30.1 million internet customers at the end of 2021 and 29.7 million at the end of 2025.

In both cases a small loss of customers came with a much lower multiple, and the earnings at the time gave no warning. The difference is that Netflix could do something about it. It had 100 million households watching without paying, and after it started to charge them both the member count and the ratio recovered. Charter's losses went on: 119,000 customers in the last quarter of 2025, and revenue of $54.8 billion that year against $55.1 billion in 2024.

For a subscription business I would therefore put the yearly number of added customers next to the price-to-earnings ratio, and look at both before the total turns negative. Netflix's additions had halved in 2021 while the shares still cost 62 times earnings. A company whose customer count stops growing while its ratio holds, because it earns more from each customer it has, would prove this reading wrong.

### Data and method

**Source:** the daily closing prices of Netflix, Charter and the S&P 500 and the quarterly statements of both companies are from FinancialModelingPrep. Memberships, forecasts and the growth at constant exchange rates are from Netflix's letters to shareholders, mainly those of [20 January 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2021/q4/FINAL-Q4-21-Shareholder-Letter.pdf){:target="_blank"}, [19 April 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q1/FINAL-Q1-22-Shareholder-Letter.pdf){:target="_blank"}, [19 July 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q2/FINAL-Q2-22-Shareholder-Letter.pdf){:target="_blank"}, [18 October 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q3/FINAL-Q3-22-Shareholder-Letter.pdf){:target="_blank"}, [19 January 2023](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q4/FINAL-Q4-22-Shareholder-Letter.pdf){:target="_blank"}, [19 July 2023](https://s22.q4cdn.com/959853165/files/doc_financials/2023/q2/FINAL-Q2-23-Shareholder-Letter.pdf){:target="_blank"}, [18 October 2023](https://s22.q4cdn.com/959853165/files/doc_financials/2023/q3/FINAL-Q3-23-Shareholder-Letter.pdf){:target="_blank"} and [21 January 2025](https://s22.q4cdn.com/959853165/files/doc_financials/2024/q4/FINAL-Q4-24-Shareholder-Letter.pdf){:target="_blank"}. The sale by Pershing Square is from [Fortune](https://fortune.com/2022/04/21/bill-ackman-netflix-nflx-fang-loss/){:target="_blank"} and [Variety](https://variety.com/2022/biz/news/bill-ackman-sells-netflix-stake-loss-1235237715){:target="_blank"} (21 April 2022). Charter's internet customers are from its results for the [fourth quarter of 2021](https://corporate.charter.com/newsroom/charter-announces-fourth-quarter-and-full-year-2021-results){:target="_blank"}, the [second quarter of 2025](https://corporate.charter.com/newsroom/charter-announces-second-quarter-2025-results){:target="_blank"} and the [fourth quarter of 2025](https://corporate.charter.com/newsroom/charter-announces-fourth-quarter-and-full-year-2025-results){:target="_blank"}.

**How the series is built:** a membership is an account that pays for streaming, anywhere in the world. Share prices are adjusted for splits and leave out dividends, which neither company paid. The S&P 500 is a price index.

**What I did to it:** the share prices are set to 100 on 17 November 2021 for Netflix and on 2 September 2021 for Charter. Netflix's amounts per share are in dollars of before its 10-for-1 split of November 2025, which is the adjusted price times 10. Earnings per share are net income divided by the diluted number of shares, added up over the last four quarters that had been published on the day. The parts of a fall or rise are the logarithms of the change in the ratio and in those earnings, each divided by the logarithm of the change in the price. Yearly figures are the sum of four quarters.

**Limits:** a trailing ratio can't show what analysts expected for later years, and those estimates came down in 2022 too, so a ratio on expected earnings would put more of the fall on earnings. Net income includes currency gains and losses on Netflix's debt in euros. Charter changed the way it counts small business customers in 2025, so its totals for 2021 and 2025 are close to each other but not exactly comparable.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit), [price-to-earnings ratio](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code, with the memberships from the letters written out in it. The MCP button has a question that returns the prices and the statements, but not the memberships, which only the letters have.

**Further reading:** Daniel McCarthy, Peter Fader and Bruce Hardie, "[Valuing Subscription-Based Businesses Using Publicly Disclosed Customer Data](https://lbsresearch.london.edu/id/eprint/586){:target="_blank"}" (Journal of Marketing, 2017), on how to get from customer numbers in company reports to the value of the shares. Netflix, [letter to shareholders of 19 April 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q1/FINAL-Q1-22-Shareholder-Letter.pdf){:target="_blank"}, with the company's own four reasons for the slowdown.

{% include ft-charts-script.html %}

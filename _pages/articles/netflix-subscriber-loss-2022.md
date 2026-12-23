---
title: "Netflix's 2022 Subscriber Loss: Only the Multiple Fell"
date: 2028-03-21 15:00:00 +0100
last_modified_at: 2027-07-27
permalink: /articles/netflix-subscriber-loss-2022
excerpt: "In April 2022 Netflix reported its first loss of members in more than ten years, and its shares lost a third in a day while its profit hardly moved."
description: "Netflix's 2022 subscriber loss in numbers: 0.2 million members, a 35% fall in one day and a price-to-earnings ratio that went from 62 to 15 in six months."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the spring of 2022 Netflix, which had kept much of the world entertained through the pandemic, told its investors that it was losing members. This is how its shares took that news, and what the company did about it."
cover:
  image: /assets/images/articles/netflix-subscriber-loss-2022/cover.jpg
  alt: "A modern office building in Los Gatos, California, with a long glass balcony floor above beige walls, conifers in front and a green traffic light."
  credit: "One of Netflix's office buildings in Los Gatos, California, cropped from a photo by Coolcaesar, July 2018, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:101_Albright_Way.jpg"
  position: "50% 50%"
  creator: "Coolcaesar"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the autumn of 2021 Netflix was having one of the best years in its history. Squid Game, a South Korean drama about people in debt who play children's games for a cash prize, became the biggest series of the year, and the last months of 2021 brought the two biggest film releases in Netflix's history.[^january] A year and a half of the pandemic had made streaming part of daily life, and new rivals such as Disney+ were competing for the same evenings. On 17 November 2021 Netflix's shares closed at the highest price they had ever reached.

Five months later Netflix told its shareholders that it had fewer paying members than at the start of the year. What had investors really lost when its shares collapsed that spring?

## The Warning Came in January

In January Netflix reported a good end to 2021, but it expected far fewer new members in the first months of 2022 than a year earlier. It put that down to a quiet start of its release schedule, with the big titles only due in March.[^january] The shares fell by more than a fifth the next day. Through 2022 the shares fell far further than the stock market as a whole:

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

**By the time the loss of members was published, the shares had already halved.**

The whole stock market had a difficult start to the year. Prices in the shops were rising faster than at any time in forty years, and in March the Federal Reserve raised its interest rate for the first time since before the pandemic, with more rises to come. Still, the S&P 500 had lost far less by the spring, so most of Netflix's fall was its own.

## Netflix Said It Was Losing Members

On the evening of 19 April Netflix published its results for the first three months of 2022. It had lost 200,000 paying members, where it had expected to gain millions, and it forecast that it would lose another two million in the quarter that had just started.[^april] The next day the shares lost about a third of their value. Pershing Square, the hedge fund of Bill Ackman, had bought a large stake in January and sold all of it that week. Ackman wrote to his investors that "we have lost confidence in our ability to predict the company's future prospects with a sufficient degree of certainty."[^ackman] The low came three weeks later.

The loss itself was small next to the more than 220 million members Netflix had, and Russia alone accounted for more than the whole of it. After the invasion of Ukraine in February Netflix had suspended its service there, and without Russia the quarter would have been a small gain. Netflix had lost customers before, when a price rise in 2011 cost it [800,000 US subscribers in one quarter](/articles/netflix-qwikster-2011). From 2020 to 2024 it lost members in only two quarters, both in 2022:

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

**The loss was over within two quarters, but growth had been slowing for two years.**

In 2020, with cinemas closed and people at home, Netflix signed up more members than in any year before, and then the number it added roughly halved in 2021 and again in 2022. The April letter was rather frank about it: "The big COVID boost to streaming obscured the picture until recently."[^april] Netflix gave four reasons for the slowdown. Connected TVs and broadband were spreading more slowly in many countries than it had hoped. YouTube, Amazon, Hulu and ordinary television competed for the same viewers, and inflation and the war weighed on households. The fourth reason was one it could do something about. Next to its 222 million paying households, Netflix estimated that more than 100 million others were watching on an account someone else paid for.

## Investors Paid Less for Each Dollar of Profit

A share price is the profit per share times what investors are willing to pay for each dollar of that profit, the price-to-earnings ratio. When a share falls, one of the two has fallen. I use the profit of the last four quarters that had been published on each day. For Netflix, that ratio collapsed in the months after the record:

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

**At the low Netflix earned about as much per share as at the record, while the price investors paid for it fell from 62 times those earnings to 15.**

At 62 times earnings most of what a share is worth lies in profits many years away, and those depend on how long the company keeps growing. Once Netflix said its growth had stalled, those distant profits looked smaller and less certain, and the price could fall a long way without any profit having been lost. Higher interest rates lower the value of distant profits too, and the numbers here can't separate that effect from the news about members. The profit per share did dip later, for a while, but by the time that was published the shares were already well above their low.

## Netflix Charged the Households That Watched for Free

Revenue growth kept slowing for longer than the growth in members did, partly because a strong dollar made the money Netflix earns abroad worth less. It took until 2023 for growth to pick up again:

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

**Growth returned once Netflix found ways to earn more from the people already watching.**

In November 2022, six months after Netflix first announced the idea, a cheaper plan with advertising started in 12 countries.[^ads] In May 2023 the company began to charge for sharing an account with another household, in more than 100 countries at once. After 2011 it had reason to fear a wave of cancellations, but this time it reported that "the cancel reaction was low".[^sharing] In 2024 it added more members than in 2020, the first year of the pandemic.

Next to that, it kept its costs in hand. The April letter had promised to protect the operating margin, and by 2024 the margin was well above where it had been in 2022. Free cash flow, the cash from operations minus capital spending, went from about zero in 2021 to several billion dollars a year. I also find the buybacks telling. Netflix bought none of its own shares in 2022, when they were cheapest, giving its acquisitions, its debt and the cash it wanted to keep as reasons. In each of the next two years it bought about $6 billion worth, at much higher prices.

The shares passed their old record in the summer of 2024. As on the way down, the ratio did most of the work, around seven tenths of the rise from the low, with the growing profit per share doing the rest. The year 2025 went the other way. By December 2025 the ratio was 39, against 51 a year earlier, because the profit per share grew by about a third while the share price ended only a little higher.

## Then and Now: Charter Earned More and Fell as Far

Charter sells internet connections in the US under the name Spectrum, an older kind of subscription business, and its customer count stopped growing as well. In the summer of 2025 it reported that it had lost more than 100,000 internet customers in the spring, and its shares fell by almost a fifth that day.[^charter] The fall had begun after the record close of September 2021, and it went on to the end of 2025:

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

**Charter's shares lost three quarters of their value while its earnings per share almost doubled.**

Part of that came from a higher profit, and part from buybacks, which cut the number of shares by almost a third over those four years. The number of internet customers hardly changed in that time, but investors were no longer paying for growth.

In both cases a small loss of customers came with a much lower price-to-earnings ratio, and the earnings at the time gave no warning. Netflix, though, had households watching on someone else's account that it could start to charge, and once it did, both its members and its ratio came back. Charter's customers kept leaving up to the end of 2025, and its revenue that year was a little lower than the year before.

For a subscription business I would therefore put the yearly number of added customers next to the price-to-earnings ratio, and look at both before the total turns negative. Netflix's additions had halved in 2021 while its shares were still priced for fast growth. A company whose customer count stops growing while its ratio holds, because it earns more from each customer it has, would prove this reading wrong.

[^january]: [Netflix, letter to shareholders of 20 January 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2021/q4/FINAL-Q4-21-Shareholder-Letter.pdf){:target="_blank"}
[^april]: [Netflix, letter to shareholders of 19 April 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q1/FINAL-Q1-22-Shareholder-Letter.pdf){:target="_blank"}
[^ackman]: [Fortune on Pershing Square's sale of its Netflix stake, 21 April 2022](https://fortune.com/2022/04/21/bill-ackman-netflix-nflx-fang-loss/){:target="_blank"}
[^ads]: [Netflix, letter to shareholders of 18 October 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q3/FINAL-Q3-22-Shareholder-Letter.pdf){:target="_blank"}
[^sharing]: [Netflix, letter to shareholders of 19 July 2023](https://s22.q4cdn.com/959853165/files/doc_financials/2023/q2/FINAL-Q2-23-Shareholder-Letter.pdf){:target="_blank"}
[^charter]: [Charter, results for the second quarter of 2025](https://corporate.charter.com/newsroom/charter-announces-second-quarter-2025-results){:target="_blank"}

### Data and method

**Source:** the daily closing prices of Netflix, Charter and the S&P 500 and the quarterly statements of both companies are from FinancialModelingPrep. Memberships, forecasts and the growth at constant exchange rates are from Netflix's letters to shareholders, mainly those of [20 January 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2021/q4/FINAL-Q4-21-Shareholder-Letter.pdf){:target="_blank"}, [19 April 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q1/FINAL-Q1-22-Shareholder-Letter.pdf){:target="_blank"}, [19 July 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q2/FINAL-Q2-22-Shareholder-Letter.pdf){:target="_blank"}, [18 October 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q3/FINAL-Q3-22-Shareholder-Letter.pdf){:target="_blank"}, [19 January 2023](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q4/FINAL-Q4-22-Shareholder-Letter.pdf){:target="_blank"}, [19 July 2023](https://s22.q4cdn.com/959853165/files/doc_financials/2023/q2/FINAL-Q2-23-Shareholder-Letter.pdf){:target="_blank"}, [18 October 2023](https://s22.q4cdn.com/959853165/files/doc_financials/2023/q3/FINAL-Q3-23-Shareholder-Letter.pdf){:target="_blank"} and [21 January 2025](https://s22.q4cdn.com/959853165/files/doc_financials/2024/q4/FINAL-Q4-24-Shareholder-Letter.pdf){:target="_blank"}. The sale by Pershing Square is from [Fortune](https://fortune.com/2022/04/21/bill-ackman-netflix-nflx-fang-loss/){:target="_blank"} and [Variety](https://variety.com/2022/biz/news/bill-ackman-sells-netflix-stake-loss-1235237715){:target="_blank"} (21 April 2022). Charter's internet customers are from its results for the [fourth quarter of 2021](https://corporate.charter.com/newsroom/charter-announces-fourth-quarter-and-full-year-2021-results){:target="_blank"}, the [second quarter of 2025](https://corporate.charter.com/newsroom/charter-announces-second-quarter-2025-results){:target="_blank"} and the [fourth quarter of 2025](https://corporate.charter.com/newsroom/charter-announces-fourth-quarter-and-full-year-2025-results){:target="_blank"}.

**How the series is built:** a membership is an account that pays for streaming, anywhere in the world. Share prices are adjusted for splits and leave out dividends, which neither company paid. The S&P 500 is a price index.

**What I did to it:** the share prices are set to 100 on 17 November 2021 for Netflix and on 2 September 2021 for Charter. Netflix's amounts per share are in dollars from before its 10-for-1 split of November 2025, which is the adjusted price times 10. Earnings per share are net income divided by the diluted number of shares, added up over the last four quarters that had been published on the day. To split a fall or rise into its two parts, I divide the logarithm of the change in the ratio, and that of the change in those earnings, by the logarithm of the change in the price. Yearly figures are the sum of four quarters.

**Limits:** a trailing ratio can't show what analysts expected for later years, and those estimates came down in 2022 too, so a ratio on expected earnings would put more of the fall on earnings. Net income includes currency gains and losses on Netflix's debt in euros. Charter changed the way it counts small business customers in 2025, so its totals for 2021 and 2025 are close to each other but not exactly comparable.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit), [price-to-earnings ratio](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code, with the memberships from the letters written out in it. The MCP button has a question that returns the prices and the statements, but not the memberships, which only the letters have.

**Further reading:** Daniel McCarthy, Peter Fader and Bruce Hardie, "[Valuing Subscription-Based Businesses Using Publicly Disclosed Customer Data](https://lbsresearch.london.edu/id/eprint/586){:target="_blank"}" (Journal of Marketing, 2017), on how to get from customer numbers in company reports to the value of the shares. Netflix, [letter to shareholders of 19 April 2022](https://s22.q4cdn.com/959853165/files/doc_financials/2022/q1/FINAL-Q1-22-Shareholder-Letter.pdf){:target="_blank"}, with the company's own four reasons for the slowdown.

{% include ft-charts-script.html %}

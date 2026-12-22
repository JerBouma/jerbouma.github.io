---
title: "Apple's Buybacks: Borrowing $17 Billion to Shrink Its Shares"
seo_title: "Apple Buybacks History: The 2013 Bond and Two Fifths Fewer Shares"
date: 2030-05-07 15:00:00 +0200
last_modified_at: 2030-12-24
permalink: /articles/apple-buybacks-2013
excerpt: "In 2013 Apple held more than $140 billion in cash and still borrowed $17 billion to buy back its own shares. Over the next thirteen years it spent about $816 billion on them, and the number of Apple shares fell by more than two fifths."
description: "Apple's buybacks from the 2013 bond to 2025: why a company with $147 billion in cash borrowed, what $816 billion of buybacks did to its shares, debt and earnings per share."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Apple went into 2013 with a huge pile of cash, no debt and a share price that had fallen hard. It answered with a debt sale and a buyback plan that never really stopped."
cover:
  image: /assets/images/articles/apple-buybacks-2013/cover.jpg
  alt: "View straight up through the round glass entrance of the Apple store on Fifth Avenue in New York, with the white office tower behind it seen through the glass panels and steel joints."
  credit: "Apple Store looking up, photo by TenSafeFrogs, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Apple_Store_looking_up.jpg"
  position: "50% 45%"
  creator: "TenSafeFrogs"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In the spring of 2013 Apple was in an odd position. It made a very large profit but no longer grew as fast as investors expected, and its shares had lost more than two fifths of their value since their record in September 2012. On 23 April it told shareholders it would hand them $100 billion by the end of 2015, most of it by buying back its own shares, and its board raised the amount it could spend on them from $10 billion to $60 billion.[^10k13] A week later Apple, which owed nothing at that point, sold $17 billion of bonds.

Why would a company with well over $100 billion in cash and investments borrow money to buy back shares? The cash was mostly abroad, and bringing it home would have cost US tax. What followed went far beyond the first plan: from fiscal 2013 to 2025 Apple spent about $816 billion on its own shares, and the number of shares fell by more than two fifths. That matters for anyone who reads earnings per share, because a falling share count makes them grow faster than the profit itself. The figures here are Apple's yearly accounts for its fiscal years from 2010 to 2025 and its share price from the day before the plan, set against the S&P 500.

## The Cash Was Abroad, So Apple Borrowed

Most of Apple's cash was earned outside the United States and stayed there. At the end of September 2013 its foreign subsidiaries held $111 billion of the $147 billion Apple had in cash and investments.[^10k13] Under the US tax rules of the time, that money was taxed when it was brought home, so Apple left it where it was. Borrowing in the United States, at the low interest rates that followed the financial crisis, was cheaper than paying that tax. The pile abroad kept growing while the debt at home grew next to it:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)

# cash and marketable securities against debt without leases, in billions of dollars
cash = (balance["Cash and Short Term Investments"] + balance["Long Term Investments"]).loc["2010":"2025"] / 1e9
debt = (balance["Total Debt"] - balance["Capital Lease Obligations"].fillna(0)).loc["2010":"2025"] / 1e9
net_cash = cash - debt
```
{% endcapture %}
{% include ft-chart.html id="abb-cash" src="/assets/data/article-charts.json" label="Cash and investments and debt of Apple at the end of each fiscal year, 2010 to 2023 and 2010 to 2025, in billions of dollars" code=code_cash mcp="What were the cash and short term investments, long term investments, total debt and capital lease obligations of Apple (AAPL) at the end of each fiscal year from 2010 to 2025?" %}

**By September 2017 Apple owed about $116 billion and held about $269 billion.** In four years it had gone from no debt at all to more than $100 billion, without ever needing the money. In December 2017 the tax law changed: money held abroad was taxed once, wherever it was kept, and could then be brought home without more US tax. A month later Apple said it expected to pay about $38 billion of that tax.[^tax]

From then on the cash pile shrank instead of the debt. In February 2018 Apple's finance chief said the company was aiming to become "approximately net cash neutral over time", which means holding about as much cash as it owed.[^neutral] At the end of fiscal 2025 Apple held about $34 billion more in cash and investments than it owed, down from a peak of about $153 billion in 2017.

## Apple Paid Out Everything It Made

The first plan was meant to run to the end of 2015. Apple raised it every year instead, and after the tax law it doubled the pace: in May 2018 its board approved another $100 billion of buybacks in one go.[^100bn] The money came from the business itself. Free cash flow, the cash from operations left after spending on factories, data centres and shops, is what a company can hand out without borrowing or selling something:

{% capture code_return %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement().T.astype(float)

# buybacks and dividends paid against free cash flow, in billions of dollars
returned = -(cash_flow["Common Stock Purchased"] + cash_flow["Dividends Paid"]).loc["2012":"2025"] / 1e9
free_cash_flow = cash_flow["Free Cash Flow"].loc["2012":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="abb-return" src="/assets/data/article-charts.json" label="Buybacks and dividends of Apple against its free cash flow per fiscal year, 2012 to 2023 and 2012 to 2025, in billions of dollars" code=code_return mcp="What were the common stock purchased, dividends paid and free cash flow of Apple (AAPL) in each fiscal year from 2012 to 2025?" %}

**From fiscal 2013 to 2025 Apple paid out about $990 billion in buybacks and dividends, a little more than the $976 billion of free cash flow it made in those years.** About four fifths of it went into buying shares. Before the tax law the payouts stayed below free cash flow, and the borrowed money went onto the pile. After it Apple paid out more than it made in most years, and the difference came out of the cash pile.

In fiscal 2025 Apple bought back about $91 billion of its shares and paid about $15 billion in dividends, against about $99 billion of free cash flow. A company that hands out everything it makes keeps nothing for a bad year or a large purchase. Apple could do it because its sales were steady and because it still held more cash than it owed.

## Two Fifths of the Shares Are Gone

A buyback takes shares off the market. The profit is then split over fewer shares, so each remaining share gets a larger part of it. Earnings per share, the profit for the year divided by the number of shares, then grows faster than the profit itself:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# diluted shares in billions, and net income and earnings per share with fiscal 2013 = 100
shares = income["Weighted Average Shares Diluted"].loc["2012":"2025"] / 1e9
net_income = (income["Net Income"] / income.loc["2013", "Net Income"] * 100).loc["2013":"2025"]
eps = (income["EPS Diluted"] / income.loc["2013", "EPS Diluted"] * 100).loc["2013":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="abb-shares" src="/assets/data/article-charts.json" label="Diluted shares of Apple per fiscal year, 2012 to 2025, and its net income and earnings per share with fiscal 2013 = 100" code=code_shares mcp="What were the weighted average diluted shares, net income and diluted earnings per share of Apple (AAPL) in each fiscal year from 2012 to 2025?" %}

**Between fiscal 2012 and 2023 the number of Apple shares fell by about two fifths, and from fiscal 2013 to 2023 its earnings per share grew more than four times while its profit grew about two and a half times.** The gap between those two lines is the buybacks. By fiscal 2025 the share count was about 43% lower than in 2012.

The buybacks did not create that extra value by themselves. A shareholder who sold shares to Apple got the cash, and one who kept them owned a larger part of the same company. Whether the ones who stayed came out ahead depends on the price Apple paid. In 2013 that price was low compared with Apple's profit, and in later years it was much higher.

## The Shares Beat the Market by Far

The buyback plan came when investors had little faith left in Apple, and it worked at first because the shares were cheap. A week after the plan they were about a tenth higher. Over the following years they left the market far behind:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-04-22", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["AAPL", "Benchmark"]].dropna()

# both = 100 at the close of 22 April 2013, the day before the buyback plan
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="abb-price" src="/assets/data/article-charts.json" label="Share price of Apple against the S&P 500, 22 April 2013 to 29 December 2023 and to 31 December 2025" code=code_price mcp="What were the closing prices of Apple (AAPL) and the S&P 500 (^GSPC) on 22 April 2013, 29 December 2023 and 31 December 2025, from Yahoo Finance?" %}

**At the end of 2023 a share of Apple was worth about 13 times its price on the day before the plan, while the S&P 500 had about tripled.** Earnings per share explain only part of that. They grew a little more than four times, so most of the rise came from investors paying far more for each dollar of Apple's profit than they did in the gloomy spring of 2013. My reading is that the steady payouts helped that change, but the data shows the timing, not the cause.

At the end of 2025 the shares stood at about 19 times their price of 22 April 2013, against about four and a half times for the S&P 500, both without dividends. Apple's revenue in fiscal 2025 was $416 billion and its profit $112 billion, about three times the profit of fiscal 2013. Apple had been [the company that nearly ran out of cash in 1997](/articles/apple-turnaround-1997). After [the iPhone](/articles/apple-iphone-2007) it became the one that had too much of it, and the buybacks were how it gave the cash back.

## Then and Now: Lowe's Borrowed Without a Pile of Cash

Lowe's, the second-largest home improvement chain in the United States, started buying back its shares on a large scale after Marvin Ellison became its chief executive in 2018. It had no cash pile abroad to borrow against. It paid for its buybacks with profit and new debt, and kept buying even when the shareholders' stake on its balance sheet, its equity, went below zero:

{% capture code_lowes %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LOW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2026-03-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
balance = toolkit.get_balance_sheet_statement().T.astype(float)

# diluted shares in millions, debt and equity in billions of dollars, fiscal 2017 to 2025
shares = income["Weighted Average Shares Diluted"].loc["2017":"2025"] / 1e6
debt = balance["Total Debt"].loc["2017":"2025"] / 1e9
equity = balance["Total Shareholder Equity"].loc["2017":"2025"] / 1e9

# daily share price against the S&P 500, both = 100 at the close of 29 June 2018
prices = Toolkit(["LOW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-06-29", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"][["LOW", "Benchmark"]].dropna()
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="abb-lowes" src="/assets/data/article-charts.json" label="Diluted shares, debt and equity of Lowe's per fiscal year, 2017 to 2025, and its share price against the S&P 500 from 29 June 2018 to 31 December 2025" code=code_lowes mcp="What were the weighted average diluted shares, total debt, total shareholder equity and common stock purchased of Lowe's (LOW) in each fiscal year from 2017 to 2025?" %}

**Between fiscal 2018 and 2025 Lowe's cut its share count by almost a third, while its debt rose from about $16 billion to $45 billion.** Its buybacks peaked during the home improvement boom of the pandemic years, at about $14 billion in fiscal 2022. In fiscal 2025, the year to January 2026, they almost stopped. In August 2025 Lowe's agreed to buy Foundation Building Materials, a supplier to builders, for $8.8 billion in cash, paid for with new debt.[^fbm] From the end of June 2018 to the end of 2025 its shares rose about as much as the S&P 500.

Both companies shrank their share count by borrowing. Apple borrowed against a pile of cash it could not bring home cheaply, and could have paid its debt back at any time. Lowe's borrowed against its future profit, and once it wanted to buy a company the buybacks had to wait. For a company that buys back its own shares, a professional would follow buybacks and dividends against free cash flow, the debt net of cash, the share count, and the price paid for each share compared with the profit behind it.

[^10k13]: [Apple, Form 10-K for the fiscal year ended 28 September 2013 (SEC filing)](https://www.sec.gov/Archives/edgar/data/320193/000119312513416534/d590790d10k.htm){:target="_blank"}
[^tax]: [Apple, "Apple accelerates US investment and job creation", press release, 17 January 2018](https://www.apple.com/newsroom/2018/01/apple-accelerates-us-investment-and-job-creation/){:target="_blank"}
[^neutral]: [CNBC, "Apple earnings Q1 2018", 1 February 2018](https://www.cnbc.com/2018/02/01/apple-earnings-q1-2018.html){:target="_blank"}
[^100bn]: [Apple, "Apple Reports Second Quarter Results", press release, 1 May 2018](https://www.apple.com/newsroom/2018/05/apple-reports-second-quarter-results/){:target="_blank"}
[^fbm]: [Lowe's, agreement to acquire Foundation Building Materials, press release, 20 August 2025](https://corporate.lowes.com/newsroom/press-releases/lowes-announces-agreement-acquire-foundation-building-materials-leading-north-american-distributor-interior-building-products-08-20-25){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Apple (ticker AAPL) for fiscal 2010 to 2025 and of Lowe's (LOW) for fiscal 2017 to 2025 are from FinancialModelingPrep. Daily closing prices of Apple from 22 April 2013 and of Lowe's from 29 June 2018, both to 31 December 2025, and of the S&P 500 (^GSPC) over the same periods, are from Yahoo Finance. The buyback plans, the cash held abroad and the bonds of 2013 follow Apple's annual report for fiscal 2013 and its press releases.

**How the series is built:** Apple's fiscal year ends on the last Saturday of September; that of Lowe's on the Friday closest to 31 January, so its fiscal 2025 ends on 30 January 2026. Cash and investments are cash and short-term and long-term marketable securities. Apple's debt is its bonds and commercial paper, without the leases that are counted as debt from fiscal 2020; Lowe's debt includes its leases from fiscal 2019. Buybacks and dividends are the cash paid in the year from the cash flow statement, and free cash flow is cash from operations minus capital spending. The share count is the diluted weighted average for the year, adjusted for Apple's splits of 2014 and 2020.

**What I did to it:** net cash is cash and investments minus debt. Net income and earnings per share are set to 100 in fiscal 2013, and the share prices to 100 at the close of 22 April 2013 (Apple) and 29 June 2018 (Lowe's), each with the S&P 500 on the same day. Apple held $121.3 billion in cash and investments and no debt at the end of fiscal 2012, $146.8 billion against $17.0 billion of debt in 2013, $268.9 billion against $115.7 billion in 2017 (net $153.2 billion) and $132.4 billion against $98.7 billion in 2025 (net $33.8 billion). Buybacks were $22.9 billion in fiscal 2013, $72.7 billion in 2018 and $90.7 billion in 2025, and came to $630.7 billion from 2013 to 2023 and $816.3 billion from 2013 to 2025; with dividends Apple paid out $991.4 billion from 2013 to 2025, against $976.3 billion of free cash flow ($98.8 billion in 2025). Diluted shares were 26.47 billion in fiscal 2012, 15.81 billion in 2023 (40.3% fewer) and 15.00 billion in 2025 (43.3% fewer). From fiscal 2013 to 2023 net income rose from $37.04 billion to $97.00 billion (2.6 times) and diluted earnings per share from $1.42 to $6.13 (4.3 times); net income was $112.01 billion and revenue $416.16 billion in 2025. Apple's shares had fallen 43% from the close of 19 September 2012 to that of 22 April 2013 and were 11% higher on 30 April 2013; they ended 2023 at 13.5 times and 2025 at 19.1 times the start, against 3.1 and 4.4 times for the S&P 500. Lowe's diluted shares fell from 812 million in fiscal 2018 to 560 million in 2025 (31% fewer), its debt rose from $16.2 billion to $44.7 billion, its equity was negative from fiscal 2021 ($-9.9 billion in 2025), its buybacks were $14.1 billion in 2022 and $0.2 billion in 2025, and its shares ended 2025 at 2.52 times their close of 29 June 2018, against 2.52 times for the S&P 500.

**Limits:** FinancialModelingPrep's figures can differ a little from the companies' own presentation; Apple's own net cash figure may differ slightly from the one here. The diluted share count also moves with shares handed to employees, which Apple's buybacks partly offset. Prices without dividends understate the return of all three. Why investors paid more for Apple's profit after 2013 is my reading of the timing; the data does not show the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Gustavo Grullon and Roni Michaely (2002), "[Dividends, Share Repurchases, and the Substitution Hypothesis](https://doi.org/10.1111/1540-6261.00474){:target="_blank"}", The Journal of Finance 57(4), on how US companies moved from dividends to buybacks; William Lazonick (2014), "[Profits Without Prosperity](https://hbr.org/2014/09/profits-without-prosperity){:target="_blank"}", Harvard Business Review, the case against large buybacks; and Jesse Fried and Charles Wang (2018), "[Are Buybacks Really Shortchanging Investment?](https://hbr.org/2018/03/are-buybacks-really-shortchanging-investment){:target="_blank"}", Harvard Business Review, the reply.

{% include ft-charts-script.html %}

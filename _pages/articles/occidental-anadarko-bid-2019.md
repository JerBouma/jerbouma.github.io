---
title: "Occidental's Anadarko Deal: The Winner Lost Three Quarters"
seo_title: "Occidental Petroleum's Anadarko Deal, 2019 to 2025"
date: 2034-02-14 15:00:00 +0100
last_modified_at: 2034-02-14
permalink: /articles/occidental-anadarko-bid-2019
excerpt: "Occidental outbid Chevron for Anadarko in May 2019 and borrowed to pay for it. By the end of 2020 its shares were worth about a quarter of their price before the bidding began, while Chevron, which lost, had kept two thirds."
description: "Occidental beat Chevron to Anadarko in 2019 and quadrupled its debt to $40 billion. By the end of 2020 its shares had lost three quarters, Chevron's a third."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the spring of 2019 two American oil companies fought over the same shale fields in West Texas. The one that won had borrowed to do it, and the oil price turned within a year."
cover:
  image: /assets/images/articles/occidental-anadarko-bid-2019/cover.jpg
  alt: "The silhouette of two oil pumpjacks and a row of power poles against an orange sky, with the sun setting behind them."
  credit: "Pump jack near Midland, Texas, by the National Institute for Occupational Safety and Health, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Pump_Jack_(8744524982).jpg"
  position: "50% 45%"
  creator: "National Institute for Occupational Safety and Health (NIOSH)"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 9 May 2019 Chevron gave up. Four weeks earlier it had agreed to buy Anadarko Petroleum, an American oil and gas producer with a large piece of the Permian Basin, the shale field of West Texas and New Mexico. Then Occidental Petroleum, a smaller rival led by Vicki Hollub, offered more and offered it mostly in cash. Chevron decided not to raise its own bid and walked away with a $1 billion break-up fee, which Anadarko paid.

What did winning cost Occidental? Within a year the oil price had collapsed, and by the end of 2020 Occidental's shares were worth about a quarter of what they had been before the bidding began. Chevron, which had lost the contest but lived through the same oil crash, had kept about two thirds. That makes it a clear case of what borrowed money does to a company when the price of what it sells falls. The figures are Occidental's yearly accounts from 2014 to 2025 and the share prices of both companies against the S&P 500 from the last day before Chevron's agreement.

## Occidental Borrowed Most of the Price

Shale wells, drilled sideways through the rock and opened up with water and sand under pressure, had turned the Permian into the place every large oil company wanted more of. Occidental already pumped there and argued it could run Anadarko's land next to its own for less. When the deal was completed in August, Occidental paid about $36 billion for Anadarko's shares, about four fifths of it in cash, and took over Anadarko's debt as well, for a deal valued at $55 billion.[^close] The activist investor Carl Icahn, who held Occidental shares, wrote to its shareholders that the board was "paying way too much" for a deal done "without a stockholder vote", and he fought the board until he was given two seats on it in March 2020.[^icahn]

The cash came from two places. Berkshire Hathaway put in $10 billion for preferred shares, a kind of share that pays a fixed dividend before the ordinary shareholders get anything, at 8% a year, with warrants to buy Occidental's ordinary shares later.[^brk] The rest, about $22 billion, was borrowed from banks and bond investors, on top of the roughly $12 billion of Anadarko's own debt that Occidental took over. The balance sheet showed the result at the end of the year:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["OXY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement()

debt = balance.loc[["Total Debt", "Preferred Stock"]] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="oxa-debt" src="/assets/data/article-charts.json" label="Total debt and preferred shares of Occidental Petroleum, 2014 to 2025" code=code_debt mcp="What were the total debt and preferred stock of Occidental Petroleum (OXY) at the end of each year from 2014 to 2025, from the balance sheets of FinancialModelingPrep?" %}

**In one year Occidental's debt went from about $10 billion to $40 billion, with Berkshire's $10 billion of preferred shares on top.** Its interest bill rose from about $0.4 billion in 2018 to more than $1 billion in 2019, before Anadarko had been part of the company for half a year. That is a lot of fixed payments for a business whose income moves with the oil price. In August 2019, when the deal was completed, a barrel of American crude cost about $55, and paying the debt back depended on selling assets and on that price holding up.

## A Year Later the Oil Price Fell Below Zero

In early March 2020 Saudi Arabia and Russia failed to agree on cutting their output while the pandemic was shutting down travel around the world, and Saudi Arabia answered by pumping more and cutting its prices. On Monday 9 March Occidental's shares lost more than half of their value in a single day. The next morning the company said it would cut its quarterly dividend to 11 cents a share from 79 cents.[^div] On 20 April the price of American crude for delivery in May fell below zero, as the storage tanks at the delivery point in Oklahoma filled up, a day told in [the article on negative oil prices](/articles/negative-oil-prices-2020). Chevron, which faced the same oil price without Anadarko, makes the comparison:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["OXY", "CVX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-04-11", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["OXY", "CVX", "Benchmark"]].dropna()

# all = 100 at the close of 11 April 2019, the last day before Chevron's agreement
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="oxa-price" src="/assets/data/article-charts.json" label="Share prices of Occidental Petroleum and Chevron against the S&P 500, 11 April 2019 = 100, to 2020 and to 2025" code=code_price mcp="What were the daily closing prices of Occidental Petroleum (OXY), Chevron (CVX) and the S&P 500 (^GSPC) from 11 April 2019 to 31 December 2025, from Yahoo Finance, rebased to 100 on 11 April 2019?" %}

**At the end of 2020 Occidental's shares were worth about a quarter of their price before the bidding, Chevron's about two thirds.** Occidental's slide had begun well before the crash: the market marked its shares down on the day Chevron walked away, and by the end of 2019 they had lost about two fifths, in a year when the S&P 500 rose. The crash then hit a company that owed four times as much as a year before. Both companies sold oil at the same price, so most of the gap between the two lines is the deal and the way it was paid for. That is my reading. Occidental also had a chemicals business and Chevron its refineries, which moved in their own ways.

## The Loss Was Mostly Write-Downs, and the Cash Kept Coming

Occidental lost about $15.7 billion in 2020. The largest part of that was not cash going out of the door. When the oil price fell, the oil fields it had just paid for were worth less, so it wrote down their value in its accounts, and it did the same with its stake in Western Midstream, a pipeline company that came with Anadarko. Before tax the write-downs came to about $13 billion.[^tenk] The cash the business brought in held up far better:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["OXY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
cash_flow = toolkit.get_cash_flow_statement()

net_income = income.loc["Net Income"] / 1e9
operating_cash_flow = cash_flow.loc["Operating Cash Flow"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="oxa-income" src="/assets/data/article-charts.json" label="Net income and operating cash flow of Occidental Petroleum, 2014 to 2025" code=code_income mcp="What were the yearly net income and operating cash flow of Occidental Petroleum (OXY) from 2014 to 2025, from the income and cash flow statements of FinancialModelingPrep?" %}

**Even in 2020 Occidental's operations brought in about $4 billion of cash.** That covered an investment budget it had cut by more than half, and the dividend, which it lowered further to a single cent a quarter, but it left little to pay down debt. The company sold assets, handed its shareholders warrants to buy more shares, and paid back what it could. Then the oil price turned. After Russia invaded Ukraine in February 2022 a barrel cost more than $100 for a while, and Occidental earned about $12.4 billion that year. Its shares more than doubled, Berkshire Hathaway began buying its ordinary shares as well, and by the end of 2022 the debt was about half of its peak.

At the end of 2022 its shares were back near their price before the bidding. From there they slid again as oil came down, and the debt rose again in 2024 with the purchase of CrownRock, another Permian producer. In 2025 Occidental earned about $1.6 billion. On 31 December 2025 its shares were worth about three fifths of their price in April 2019, while Chevron's were about a fifth higher and the S&P 500 had more than doubled, all before dividends.

## Then and Now: Baxter Borrowed for Hillrom

Baxter International, a maker of hospital products from drips to dialysis machines, made the same kind of bet in a different industry. On 2 September 2021 it agreed to buy Hillrom, a maker of hospital beds and patient monitors, for about $10.5 billion in cash, or about $12.4 billion with Hillrom's debt, and paid for it almost entirely with borrowed money.[^bax] The deal was completed that December. What followed looks much like Occidental's years after Anadarko, only slower:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BAX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-09-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["BAX", "Benchmark"]].dropna()

# both = 100 at the close of 1 September 2021, the last day before the Hillrom agreement
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="oxa-then-now" src="/assets/data/article-charts.json" label="Share price of Baxter International against the S&P 500, 1 September 2021 = 100, to 31 December 2025" code=code_then_now mcp="What were the weekly closing prices of Baxter International (BAX) and the S&P 500 (^GSPC) from 1 September 2021 to 31 December 2025, from Yahoo Finance, rebased to 100 on 1 September 2021?" %}

**By 31 December 2025 Baxter's shares were worth about a quarter of their price before the deal, while the S&P 500 had risen by half.** Less than a year after buying Hillrom, Baxter wrote down its value by about $3 billion and lost money for 2022.[^baxq3] Its debt had almost tripled with the purchase, and in early 2025 Baxter sold its kidney care business to the investment firm Carlyle to bring it down. Along the way it cut its dividend twice, to a single cent a quarter by the end of 2025.[^baxk]

No oil price was involved, which is what makes the comparison useful. In both cases a company borrowed most of the price of a large purchase at a moment when the business it bought was earning well, and in both cases the earnings fell soon after, while the debt stayed. The difference is that oil came back for Occidental in 2022, and nothing like it came back for Baxter. For a deal like this I would look at what share of the price is paid with debt, at the debt against the cash the combined company brought in during its weakest recent year, and at how much of the plan to pay it back rests on selling parts of the business, because those show how much room the buyer has when the income turns.

[^close]: [Occidental Petroleum, Form 8-K of 8 August 2019 on the completion of the Anadarko acquisition, with press release (SEC filing)](https://www.sec.gov/Archives/edgar/data/797468/000095015719000864/form8-k.htm){:target="_blank"}
[^brk]: [Occidental Petroleum, Form 8-K of 3 May 2019 on the Berkshire Hathaway financing (SEC filing)](https://www.sec.gov/Archives/edgar/data/797468/000095015719000529/form8k.htm){:target="_blank"}
[^icahn]: [Carl C. Icahn, letter to Occidental stockholders of 13 August 2019, Schedule 14A (SEC filing)](https://www.sec.gov/Archives/edgar/data/797468/000092846419000073/oxydfan14a081319.htm){:target="_blank"}
[^div]: [Occidental Petroleum, quarterly report on Form 10-Q for the first quarter of 2020 (SEC filing)](https://www.sec.gov/Archives/edgar/data/797468/000079746820000010/oxy-20200331.htm){:target="_blank"}
[^tenk]: [Occidental Petroleum, annual report on Form 10-K for 2020 (SEC filing)](https://www.sec.gov/Archives/edgar/data/797468/000079746821000009/oxy-20201231.htm){:target="_blank"}
[^bax]: [Baxter International, "Baxter to Acquire Hillrom, Expanding Connected Care and Medical Innovation Globally", press release of 2 September 2021, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/10456/000119312521263688/d222750dex991.htm){:target="_blank"}
[^baxq3]: [Baxter International, third-quarter 2022 results, press release of 27 October 2022, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/10456/000162828022027148/bax-20220930xex991.htm){:target="_blank"}
[^baxk]: [Baxter International, annual report on Form 10-K for 2025 (SEC filing)](https://www.sec.gov/Archives/edgar/data/10456/000162828026007733/bax-20251231.htm){:target="_blank"}

### Data and method

**Source:** yearly balance sheets, income statements and cash flow statements of Occidental Petroleum (OXY) from 2014 to 2025, from FinancialModelingPrep; daily closing prices of Occidental, Chevron (CVX) and the S&P 500 (^GSPC) from 11 April 2019 to 31 December 2025, and of Baxter International (BAX) and the S&P 500 from 1 September 2021 to 31 December 2025, from Yahoo Finance; monthly WTI prices from the World Bank's commodity price data. The terms and dates of the deals, the write-downs and the dividend cuts are from the companies' SEC filings, Icahn's words from his letter to Occidental's shareholders.

**How the series is built:** total debt is short- and long-term borrowing at the end of each year as FinancialModelingPrep reports it; Occidental's own filings put its debt and finance leases at $38.6 billion at the end of 2019; to pay for Anadarko it issued $21.8 billion of new debt and took over $11.9 billion of Anadarko's. Net income is the profit attributable to common shareholders, after the dividends on Berkshire's preferred shares. FinancialModelingPrep restates Occidental's revenue for 2024 and 2025 without OxyChem, its chemicals business, which it agreed to sell in 2025, so I left revenue out. Prices leave out dividends and the warrants Occidental handed out in August 2020.

**What I did to it:** prices are rebased to 100 at the close of 11 April 2019, the last trading day before Chevron's agreement, and of 1 September 2021, the last before Baxter's. The longer tab and the Baxter chart show the close of each week. Occidental's total debt was $10.32 billion at the end of 2018, $40.04 billion at the end of 2019, $20.77 billion at the end of 2022 and $23.96 billion at the end of 2025; its preferred shares $9.76 billion from 2019 to 2022 and $8.29 billion from 2023. Interest expense was $0.39 billion in 2018, $1.07 billion in 2019 and $1.42 billion in 2020. Net income was -$15.68 billion in 2020 (a pre-tax loss of $15.7 billion, with $11.1 billion of impairments in continuing operations and $2.2 billion for Ghana in discontinued operations), $12.43 billion in 2022 and $1.61 billion in 2025; operating cash flow $3.96 billion in 2020. Against 11 April 2019, Occidental stood at 83.8 on 9 May 2019, 61.3 at the end of 2019, 18.6 on 9 March 2020 (a fall of 53.4% that day), 25.8 at the end of 2020, 93.8 at the end of 2022 and 61.2 on 31 December 2025; Chevron at 96.2, 95.7, 64.0, 67.0, 142.5 and 121.0; the S&P 500 at 99.4, 111.9, 95.1, 130.0, 132.9 and 237.0. WTI averaged $54.8 a barrel in August 2019 and $16.5 in April 2020. Baxter stood at 110.6 at the end of 2021 and 24.6 on 31 December 2025, the S&P 500 at 105.4 and 151.3; Baxter's total debt was $6.80 billion at the end of 2020, $18.31 billion at the end of 2021 and $10.00 billion at the end of 2025.

**Limits:** the gap between Occidental and Chevron is not all the deal: the two companies differ in size, in their chemicals and refining businesses and in where they pump. Prices without dividends understate what owners of both earned, Chevron's owners more so after 2020. That the debt explains most of the gap is my reading; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Sara B. Moeller, Frederik P. Schlingemann and René M. Stulz (2005), [*Wealth Destruction on a Massive Scale? A Study of Acquiring-Firm Returns in the Recent Merger Wave*](https://doi.org/10.1111/j.1540-6261.2005.00745.x){:target="_blank"}, Journal of Finance 60(2), on how much large acquisitions cost the buyers' shareholders; Ulrike Malmendier and Geoffrey Tate (2008), [*Who makes acquisitions? CEO overconfidence and the market's reaction*](https://doi.org/10.1016/j.jfineco.2007.07.002){:target="_blank"}, Journal of Financial Economics 89(1); and [Exxon's merger with Mobil](/articles/exxon-mobil-merger-1999), an oil deal paid in shares at the bottom of the oil price.

{% include ft-charts-script.html %}

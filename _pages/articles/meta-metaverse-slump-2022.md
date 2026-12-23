---
title: "Meta's Metaverse Slump: Three Quarters Gone, Then the Cuts"
seo_title: "Meta Stock Crash of 2022: Metaverse Losses and the Recovery"
date: 2030-02-12 15:00:00 +0100
last_modified_at: 2028-10-17
permalink: /articles/meta-metaverse-slump-2022
excerpt: "In 2022 Meta's revenue barely moved while its costs rose by almost a quarter, and its shares lost about three quarters of their value. A year of job cuts later the profit was back, and the shares had almost quadrupled from the low."
description: "The Meta stock crash of 2022: Reality Labs losses, a capital spending plan and a 77% fall, then the 'year of efficiency', and how the shares and margins recovered by 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Facebook renamed itself after a world that did not exist yet and promised to spend whatever it took to build it. Within a year its shareholders had seen enough."
cover:
  image: /assets/images/articles/meta-metaverse-slump-2022/cover.jpg
  alt: "A white virtual reality headset lying on its side on a grey surface, with its fabric head strap looped up behind it."
  credit: "Meta Quest 2, Wasiul Bahar, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Meta_quest_2_2.jpg"
  position: "50% 50%"
  creator: "Wasiul Bahar"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 3 February 2022 shares in Meta Platforms fell by about a quarter in one day. The evening before, the company had said that Facebook had fewer daily users than in the quarter before, for the first time in its history. It also said that Apple's new privacy rules would cost it about $10 billion of advertising in the coming year, and that the business building its headsets and the metaverse had lost more than $10 billion in 2021.[^q4-2021] More than $230 billion of market value was gone by the close, the largest loss for any listed company in a single day up to then.[^cbs]

What happens when a company that earns a fortune from one business decides to spend a good part of it on the next one, before anyone knows whether that next one will exist? For Meta, 2022 was the year its revenue stood still while its costs kept rising, and by November its shares had lost about three quarters of their value since the record of September 2021. Then the company cut its staff by a fifth, and in 2023 the shares almost tripled. The figures here are Meta's accounts from 2017 and its share price from the end of 2020, set against the S&P 500.

## A New Name for a Bet on Headsets

In October 2021, at its yearly event for developers, Facebook said it would from then on be called Meta. Mark Zuckerberg, its founder and chief executive, spent more than an hour describing the metaverse: a world of virtual offices, concerts and games that people would enter through a headset. Facebook, Instagram and WhatsApp would pay for it.

A few months later Meta showed for the first time what the bet cost. It split its accounts in two: Family of Apps, which holds the social networks and almost all of the advertising, and Reality Labs, the headsets and the software behind them. In 2021 Reality Labs had sold about $2 billion of headsets and apps and spent more than five times as much. Next to that, the advertising business had a problem of its own. Apple now asked iPhone users whether they wanted apps to track them, most said no, and the ads Meta sold became harder to aim and to measure.

In 2022 the two came together:

{% capture code_costs %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["META"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# billions of dollars per year; costs are revenue minus operating income
years = income[["Revenue", "Operating Income"]].loc["2017":"2023"] / 1e9
years["Costs"] = years["Revenue"] - years["Operating Income"]
```
{% endcapture %}
{% include ft-chart.html id="mvs-costs" src="/assets/data/article-charts.json" label="Revenue, costs and operating income of Meta, 2017 to 2023" code=code_costs mcp="What were the revenue and operating income of Meta Platforms (META) in each year from 2017 to 2023?" %}

**Meta's revenue fell by 1% in 2022, its first fall since it listed, while its costs rose by almost a quarter.** Operating income, what is left of revenue after all the costs of running the business, dropped by close to 40%. Much of the extra spending went to research and development, which rose by more than 40% in one year, and a large part of that was Reality Labs. By Meta's own figures that business lost about $13.7 billion in 2022, while its revenue hardly moved.

## Investors Took Three Quarters of the Value

The fall of February was only the start. Every set of results that year showed the same thing: advertising that grew slowly or not at all, and costs that did not slow down with it. In October 2022 Meta said that it would spend even more the next year, mostly on servers and data centres, and that Reality Labs would lose more as well. The shares fell by a quarter again the next day:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["META"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-12-31", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["META", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# 31 December 2020 set to 100
price = close / close.iloc[0] * 100

# the record close of 2021 and the low of 2022
peak = close.loc[:"2021-12-31", "META"].idxmax()
low = close.loc["2022-01-01":"2022-12-31", "META"].idxmin()
```
{% endcapture %}
{% include ft-chart.html id="mvs-price" src="/assets/data/article-charts.json" label="Share price of Meta and the S&P 500, 31 December 2020 = 100, 2021 to 2023 and 2021 to 2025" code=code_price mcp="What were the closing prices of Meta Platforms (META) and the S&P 500 (^GSPC) on 31 December 2020, 7 September 2021, 3 November 2022, 29 December 2023 and 31 December 2025, from Yahoo Finance?" %}

**From its record in September 2021 to its low on 3 November 2022, Meta's share price fell by 77%.** The company had been worth about $1.1 trillion at the top and about $240 billion at the bottom. The S&P 500 also had a bad year in 2022, as inflation and rising interest rates pushed share prices down across the market, but it fell far less.

Meta was still very profitable through all of this, with more than $20 billion of net income in 2022, so nobody expected it to run out of money. The worry was what management would do with the money, and since Zuckerberg holds the majority of the votes, shareholders who disagreed could only sell.

## Servers While Sales Stood Still

The largest increase in spending had little to do with headsets. In 2022 Meta raised what it spent on buildings and equipment by more than two thirds, mostly data centres and the servers in them. Part of that went to the artificial intelligence that chooses which posts and ads each user sees, which Meta needed to compete with TikTok's short videos and to win back some of what Apple's rules had cost. For an investor, all of this spending came out of the same cash:

{% capture code_capex %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["META"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash = toolkit.get_cash_flow_statement().T.astype(float)

# billions of dollars per year
years = pd.DataFrame({
    "Capital spending": -cash["Capital Expenditure"],
    "Free cash flow": cash["Free Cash Flow"],
    "Buybacks": -cash["Common Stock Purchased"],
}).loc["2017":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="mvs-capex" src="/assets/data/article-charts.json" label="Capital spending, free cash flow and buybacks of Meta, 2017 to 2023 and 2017 to 2025" code=code_capex mcp="What were the capital expenditure, free cash flow and share buybacks of Meta Platforms (META) in each year from 2017 to 2025?" %}

**Meta's free cash flow, the cash left after paying for buildings and equipment, halved in 2022, to about $19 billion.** Meta spent even more than that on buying back its own shares, so the buybacks were partly paid for out of cash saved in earlier years. Until it sold its first bonds in August 2022, the company also had no debt to speak of. A company with this much cash coming in was in no danger, but the gap between what it spent and what it brought in had become very visible.

## The Year of Efficiency

Meta changed course in November 2022. Zuckerberg wrote to his staff that he had expected the growth of the pandemic years to last, that he had been wrong, and that about 11,000 people, some 13% of the company, would lose their jobs.[^layoffs] In February 2023 he called the new year the "year of efficiency": fewer layers of managers, fewer projects, and $40 billion more for share buybacks.[^efficiency] The shares rose by almost a quarter that day. In March another 10,000 jobs went:

{% capture code_efficiency %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["META"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
employees = toolkit.get_employee_count()

# employees at the end of each year and the operating margin
years = pd.DataFrame({
    "Employees": employees["META"],
    "Operating margin": income["Operating Income"] / income["Revenue"],
}).loc["2017":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="mvs-efficiency" src="/assets/data/article-charts.json" label="Employees and operating margin of Meta, 2017 to 2023 and 2017 to 2025" code=code_efficiency mcp="How many employees did Meta Platforms (META) have at the end of each year from 2017 to 2025, and what was its operating margin in each of those years?" %}

**At the end of 2023 Meta had about a fifth fewer employees than a year earlier, and its operating margin had recovered from about 25% to 35%.** The operating margin is the share of every dollar of sales left after all the costs of running the business. Revenue grew again in 2023 as the advertising market recovered and the new ad tools started to work, and with costs held flat almost all of that extra revenue became profit. The shares almost tripled over the year and passed their old record in January 2024.

Reality Labs was hardly touched by the cuts, and its loss grew every year after 2022.[^fy2025] The rest of the company grew fast enough to carry it. At the end of 2025 the company was worth about $1.7 trillion. The spending came back too, this time mostly on data centres for artificial intelligence, and in 2025 Meta spent more than twice as much on buildings and equipment as in 2022, the year that had frightened investors.

## Then and Now: Ford Showed the Cost, Then Pulled Back

Ford, the carmaker, went through the same thing with electric cars. In March 2023 it began to report the results of Model e, its electric car business, separately from those of its petrol and hybrid cars and of its vans and trucks for businesses. Model e had lost about $2 billion in 2022, and Ford expected it to lose more in 2023.[^ford-segments] It did, losing more than twice as much that year[^ford-2023] and more again in 2024, while the rest of the company stayed profitable.

Ford's shares kept up with the market for a few months, and then fell behind for good:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["F"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# net income and operating income in billions of dollars per year
profit = income[["Net Income", "Operating Income"]].loc["2021":"2025"] / 1e9

# daily share price against the S&P 500, 22 March 2023 = 100
prices = Toolkit(["F"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-03-22", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"][["F", "Benchmark"]].dropna()
price = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="mvs-then-now" src="/assets/data/article-charts.json" label="Share price of Ford against the S&P 500, 22 March 2023 to 31 December 2025, and its net income, 2021 to 2025" code=code_then_now mcp="What were the net income and operating income of Ford (F) in each year from 2021 to 2025, and its closing price and that of the S&P 500 (^GSPC) on 22 March 2023 and 31 December 2025?" %}

**From the day before Ford first showed the losses of Model e to the end of 2025, its shares rose by about 14%, while the S&P 500 rose by about 74%.** There was no year of efficiency to follow. In December 2025 Ford gave up on most of its large electric cars, including the fully electric F-150 pickup, and said it would take about $19.5 billion of one-off charges. A large part of them fell in the last quarter of 2025, which turned the year into Ford's first net loss since 2022.[^ford-charges]

Both companies began to show what a bet on the future cost, next to the results of the business that paid for it, so investors could follow both every quarter. Meta kept its bet and cut everything around it. Ford's revenue kept growing too, but a carmaker keeps only a few cents of every dollar of sales, against more than a third at Meta. So the same kind of loss weighed far more heavily on Ford, and in the end it gave up most of its bet. As I read it, the profit of the business that had to carry the loss mattered more than the size of the loss itself. The data shows how the shares moved, not why. A professional watching such a company would put the loss of the new segment next to the profit of the old one, year by year, and see which of the two grows faster.

[^q4-2021]: [The Register, "Grab some tissues: Meta's share price tanks after Facebook emits latest figures", 3 February 2022](https://www.theregister.com/2022/02/03/facebook_q4_2021/){:target="_blank"}
[^cbs]: [CBS News, "Stocks tumble amid Facebook's record $237 billion rout", 3 February 2022](https://www.cbsnews.com/amp/news/stock-market-down-meta-facebook-earnings){:target="_blank"}
[^layoffs]: [Meta, "Mark Zuckerberg's Message to Meta Employees", 9 November 2022](https://about.fb.com/news/2022/11/mark-zuckerberg-layoff-message-to-employees/){:target="_blank"}
[^efficiency]: [Meta, "Meta Reports Fourth Quarter and Full Year 2022 Results", 1 February 2023](https://investor.atmeta.com/investor-news/press-release-details/2023/Meta-Reports-Fourth-Quarter-and-Full-Year-2022-Results/default.aspx){:target="_blank"}
[^fy2025]: [Meta, "Meta Reports Fourth Quarter and Full Year 2025 Results", 28 January 2026](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx){:target="_blank"}
[^ford-segments]: [CNBC, "Ford's EV business lost $2 billion in 2022, offset by big profits in fleet and legacy units", 23 March 2023](https://www.cnbc.com/2023/03/23/ford-2022-unit-financials.html){:target="_blank"}
[^ford-2023]: [Ford, "Fourth-quarter and full-year 2023 earnings", February 2024](https://www.fromtheroad.ford.com/us/en/articles/2024/fourth-quarter-and-full-year-2023-earnings.html){:target="_blank"}
[^ford-charges]: [Electrek, "Ford's EV shakeup leads to worst quarterly loss since 2008", 10 February 2026](https://electrek.co/2026/02/10/fords-ev-shakeup-leads-to-worst-quarterly-loss-since-2008/){:target="_blank"}

### Data and method

**Source:** the annual accounts of Meta Platforms (ticker META) for 2017 to 2025, with its revenue by segment and its number of employees at the end of each year, are from FinancialModelingPrep, as are the annual accounts of Ford (F) for 2021 to 2025. Daily closing prices of Meta and the S&P 500 (^GSPC) from 31 December 2020 to 31 December 2025, and of Ford from 22 March 2023 to 31 December 2025, are from Yahoo Finance. The operating losses of Reality Labs and of Ford's Model e are the companies' own segment figures, from their results releases; the events follow Meta, The Register, CBS News, CNBC, Ford and Electrek.

**How the series is built:** both companies' years are calendar years. Costs are revenue minus operating income, so they hold the cost of revenue, research and development, marketing and administration, Reality Labs included. Free cash flow is cash from operations minus capital spending, and buybacks are the cash paid for Meta's own shares in the year. Prices are closing prices adjusted for splits and without dividends; Meta paid its first dividend in March 2024.

**What I did to it:** Meta's revenue was $117.9 billion in 2021 and $116.6 billion in 2022 (-1.1%); its costs rose from $71.2 billion to $87.7 billion (+23.2%), research and development from $24.7 billion to $35.3 billion (+43.3%), and operating income fell from $46.8 billion to $28.9 billion (-38.1%). Net income was $23.2 billion in 2022. Reality Labs had $2.27 billion of revenue in 2021 and $2.16 billion in 2022, and by Meta's figures an operating loss of $10.2 billion in 2021, $13.7 billion in 2022 and $19.2 billion in 2025. Prices are set to 100 on 31 December 2020 ($273.16). The record close of 2021 was $382.18 on 7 September and the low $88.91 on 3 November 2022 (-76.7%). Meta fell 26.4% on 3 February 2022 and 24.6% on 27 October 2022, and rose 23.3% on 2 February 2023. Over 2022 it fell 64.2% and the S&P 500 19.4%; over 2023 Meta rose 194.1%. It first closed above its 2021 record on 19 January 2024 and closed 2025 at $660.09. Market values use the diluted share count of the year: about $1,093 billion at the 2021 record, $240 billion at the low and $1,699 billion at the end of 2025. Capital spending was $18.6 billion in 2021, $31.4 billion in 2022 and $69.7 billion in 2025; free cash flow $39.1 billion in 2021 and $19.0 billion in 2022; buybacks $28.0 billion in 2022. Meta had 86,482 employees at the end of 2022 and 67,317 at the end of 2023 (-22%); its operating margin was 24.8% in 2022, 34.7% in 2023 and 41.4% in 2025, on revenue of $201.0 billion. Ford's shares closed at $11.48 on 22 March 2023 and $13.12 on 31 December 2025 (+14.3%, S&P 500 +73.9%); its net income was -$2.0 billion in 2022, $4.3 billion in 2023, $5.9 billion in 2024 and -$8.2 billion in 2025. Model e lost $2.1 billion in 2022, $4.7 billion in 2023 and $5.1 billion in 2024 on Ford's EBIT measure.

**Limits:** FinancialModelingPrep's figures can differ a little from the companies' own presentation. The segment losses are as the companies report them, after their own allocation of shared costs. The costs of 2022 and 2023 include severance and the closing of office space, so part of the swing in the margin is one-off. The market loss of 3 February 2022 differs between sources, depending on the share count used.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Meta, [results for the fourth quarter and full year of 2022](https://investor.atmeta.com/investor-news/press-release-details/2023/Meta-Reports-Fourth-Quarter-and-Full-Year-2022-Results/default.aspx){:target="_blank"}, with the segment table of Family of Apps and Reality Labs and the first mention of the year of efficiency; and Zuckerberg's [letter to employees of 9 November 2022](https://about.fb.com/news/2022/11/mark-zuckerberg-layoff-message-to-employees/){:target="_blank"}, in which he explains what he got wrong.

{% include ft-charts-script.html %}

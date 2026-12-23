---
title: "Nvidia's AI Boom: Profit Grew Faster Than the Share Price"
date: 2028-07-25 15:00:00 +0200
last_modified_at: 2027-10-05
permalink: /articles/nvidia-ai-boom-2023
excerpt: "In May 2023 the AI rush showed up in Nvidia's forecast, and in the years after it the profits grew even faster than the share price."
description: "Nvidia's AI revenue growth in numbers: data centre sales went from $15.0 billion to $115.2 billion in two years, and profit grew faster than the share price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the spring of 2023 every large technology company wanted to build AI, and nearly all of them needed the same chips. This is what that did to the company that designed them, and to one that built them into servers."
cover:
  image: /assets/images/articles/nvidia-ai-boom-2023/cover.jpg
  alt: "A long corridor between two rows of black server cabinets with blue lines on their doors, under a lit ceiling."
  credit: "The Sierra supercomputer of Lawrence Livermore National Laboratory, which was built with Nvidia V100 chips, cropped from a photo by the U.S. Department of Energy, July 2018, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Sierra_Supercomputer_(48002385338).jpg"
  position: "50% 40%"
  creator: "U.S. Department of Energy"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the spring of 2023 AI was what the technology world talked about. ChatGPT, which OpenAI had released at the end of November 2022, had shown millions of people what a large language model could do, and every large technology company now wanted to build and run one of its own. That takes thousands of chips that can do a great many calculations at the same time, and the chips most of them wanted came from Nvidia. On 24 May 2023 the company told investors that it expected about $11 billion of revenue in the quarter that had just started, where analysts had counted on about $7 billion.[^outlook] The next day its shares rose by almost a quarter.

A jump like that often looks like enthusiasm running ahead of the business, and the shares kept rising after it. Was the price running ahead of the profits, or the other way round? And who, next to Nvidia, got to keep the money that customers poured into AI? I follow that through Nvidia's quarterly accounts from 2022 to January 2026, its share price, the investments of its largest customers and the story of a server maker that sold into the same boom.

## A Chip Maker for Gamers Became One for Data Centres

Nvidia designs graphics chips. They were made to draw video games on a screen, but they turned out to be very good at the arithmetic behind AI models, so the company also sells them, with the networking equipment around them, to the owners of large data centres. For most of its history gamers were the bigger customers.

In 2022 that business was not going well. After the pandemic, during which many people had bought a new computer, far fewer of them bought a graphics card. In August Nvidia warned that its quarter had come in well below its own forecast and that it had to lower the value of chips it no longer expected to sell.[^warning] A few months later ChatGPT came out, and every company that wanted to keep up with it needed Nvidia's chips. It took until the summer of 2023 before that showed in the accounts, and then it showed all at once:

{% capture code_segments %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2026-01-31", quarterly=True, enforce_source="FinancialModelingPrep")

# billions of dollars per quarter
segments = toolkit.get_revenue_product_segmentation().T / 1e9

# this table names each quarter one later than the income statement does, so move it back:
# 2023Q1 is then Nvidia's quarter to 30 April 2023 in both
segments.index = segments.index - 1
segments = segments.loc["2022Q1":"2025Q4"]

# the segments add up to total revenue
revenue = toolkit.get_income_statement().T["Revenue"] / 1e9
difference = segments.sum(axis=1) - revenue.loc["2022Q1":"2025Q4"]

data_centre = segments["Data Center"]
per_fiscal_year = data_centre.groupby(data_centre.index.year).sum()
share = data_centre / segments.sum(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="nai-segments" src="/assets/data/article-charts.json" label="Nvidia's revenue from data centres, gaming and other segments in billions of dollars per quarter, April 2022 to January 2026" code=code_segments mcp="What was the revenue of Nvidia (NVDA) from Data Center and Gaming in each quarter from 2022 to January 2026?" %}

**In the quarter that the forecast of May 2023 was about, sales to data centres more than doubled.** They kept growing in every quarter after it, while gaming grew far more slowly, and by early 2025 data centres brought in about nine tenths of the company's revenue.

## Sales Rose Far Faster Than the Costs

A company that sells far more of something does not automatically earn far more on each dollar of it. Nvidia did, and the price of the chips explains only part of that. The gross margin, the share of revenue that is left after the cost of the chips themselves, rose. The operating margin, what is left after research, marketing and administration as well, rose a lot more:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2026-01-31", quarterly=True, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
margins = income[["Gross Profit", "Operating Income", "Operating Expenses"]].div(income["Revenue"], axis=0).loc["2022Q1":"2025Q4"]

# per fiscal year: 2022 is the year to January 2023 and 2024 the year to January 2025
yearly = income.groupby(income.index.year).sum()
yearly_margins = yearly[["Gross Profit", "Operating Income", "Operating Expenses"]].div(yearly["Revenue"], axis=0)
change = yearly_margins.loc[2024] - yearly_margins.loc[2022]

# without the $1.35 billion that Nvidia wrote off on the purchase of Arm
without_arm = (yearly.loc[2022, "Operating Expenses"] - 1.353e9) / yearly.loc[2022, "Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="nai-margin" src="/assets/data/article-charts.json" label="Nvidia's gross margin, operating margin and operating expenses as a share of revenue per quarter, April 2022 to January 2026" code=code_margin mcp="What were the revenue, gross profit, operating expenses and operating income of Nvidia (NVDA) in each quarter from 2022 to January 2026?" %}

**Most of the rise in Nvidia's profit margin came from costs that grew far more slowly than its sales.** Its main expense is the engineers who design the next generation of chips, and that work costs about the same whether a chip sells a million times or ten million times. So while revenue multiplied in two years, the costs of running the company went up by about half, and the operating margin went from about a sixth of revenue to well over half of it.

This also works because Nvidia doesn't make its own chips. TSMC in Taiwan does, so the factories, and the money they cost in a bad year, sit on somebody else's balance sheet. [Intel went through the opposite](/articles/intel-manufacturing-decline) in almost the same years, with falling sales and factories that cost just as much as before.

The model has a weak spot too. Nvidia orders its chips at TSMC long before it sells them, so it carries the risk when a sale falls through. That happened in the spring of 2025, when new American export rules stopped the sale of the H20, a chip Nvidia had designed for China, and the company had to write off the stock it had built up. The margin dropped for one quarter and was back where it had been by the summer.

## Profits Rose Faster Than the Share Price

From outside, the share price was what people noticed. Nvidia joined the small club of companies worth more than a trillion dollars within weeks of the forecast and kept climbing from there. From the end of April 2023, just before the forecast, to January 2026 the shares rose almost sevenfold:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2026-01-31", quarterly=True, enforce_source="FinancialModelingPrep")

# diluted earnings per share over the last four quarters
earnings = toolkit.get_income_statement().T["EPS Diluted"].rolling(4).sum()

# the closing price and the market value at the end of each of Nvidia's quarters
value = toolkit.models.get_enterprise_value_breakdown().T
price = value["Share Price"]
market_value = value["Market Capitalization"] / 1e12

# 2023Q1 is the quarter to 30 April 2023
price_index = price.loc["2023Q1":] / price.loc["2023Q1"] * 100
earnings_index = earnings.loc["2023Q1":] / earnings.loc["2023Q1"] * 100
price_to_earnings = (price / earnings).loc["2021Q4":]

# the same comparison from January 2022, before the bad year
from_2022 = price.loc["2025Q4"] / price.loc["2021Q4"], earnings.loc["2025Q4"] / earnings.loc["2021Q4"]
```
{% endcapture %}
{% include ft-chart.html id="nai-price" src="/assets/data/article-charts.json" label="Nvidia's share price and earnings per share with the end of April 2023 set to 100, its price-to-earnings ratio, and its market value in trillions of dollars, to January 2026" code=code_price mcp="What were the price-to-earnings ratio and the market cap of Nvidia (NVDA) at the end of each quarter from 2022 to January 2026?" %}

The price-to-earnings ratio, the share price divided by the profit per share of the last four quarters, says how much investors pay for each dollar of profit. **For Nvidia it fell from about 144 at the end of April 2023 to 38 in January 2026.** Most of that fall had happened within six months of the forecast, as the profits of the new quarters came in.

Part of it comes from the starting point. The profits in that first ratio still included the poor quarters of 2022, which makes it look extreme. When I start in January 2022 instead, before the trouble, the gap between price and profit is a lot smaller, but the profit still grew faster. Next to that, a lower ratio doesn't make a share cheap. For a company whose profits rise and fall with the investments of its customers, the ratio is often lowest when the profits are near their top, so the fall can also mean that investors didn't count on the growth going on for long.

## The Customers Found the Money Elsewhere First

Nvidia's revenue is somebody else's investment. Large cloud companies, which rent out computing power to others, brought in more than half of its data centre revenue in the quarter to January 2024, and still slightly more than half two years later.[^cloud] Nvidia doesn't name them, but the four largest American ones are Amazon, Microsoft, Alphabet and Meta, and they all report what they spend on buildings and equipment. In the first year of the boom that spending did not go up with Nvidia's sales:

{% capture code_capex %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

companies = Toolkit(["AMZN", "MSFT", "GOOGL", "META"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

# billions of dollars, quarters added up to calendar years
capex = -companies.get_cash_flow_statement().xs("Capital Expenditure", level=1).T / 1e9
per_year = capex.groupby(capex.index.year).sum()
total = per_year.sum(axis=1)

# Nvidia's data centre revenue, with its quarters moved to those of the income statement
nvidia = Toolkit(["NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2026-01-31", quarterly=True, enforce_source="FinancialModelingPrep")
segments = nvidia.get_revenue_product_segmentation().T / 1e9
segments.index = segments.index - 1

four_companies = capex.sum(axis=1).loc["2022Q1":"2025Q4"]
data_centre = segments["Data Center"].loc["2022Q1":"2025Q4"]
```
{% endcapture %}
{% include ft-chart.html id="nai-capex" src="/assets/data/article-charts.json" label="Capital expenditure of Amazon, Microsoft, Alphabet and Meta in billions of dollars per year, 2021 to 2025, and per quarter next to Nvidia's data centre revenue" code=code_capex mcp="What was the capital expenditure of Amazon (AMZN), Microsoft (MSFT), Alphabet (GOOGL) and Meta (META) in each quarter from 2022 to 2025?" %}

In 2023 the four together invested slightly less than in 2022, while Nvidia's sales to data centres more than tripled. **My reading is that the boom started with money that customers moved from other equipment to Nvidia's chips, and that the larger budgets only came a year later.** My reading fits with the research firm Dell'Oro, which counted fewer servers shipped in 2023.[^delloro] Dell'Oro gave another reason for that drop, namely that customers had bought too many in 2022, so the two explanations can't be separated. Nvidia also sells to many other companies, so these four tell only part of it.

From 2024 the budgets did go up, and in 2025 the four spent about two and a half times as much as in 2023. That changed the risk. Moving money around within a budget has a limit, and from then on Nvidia's growth depended on customers that were willing to invest more than the year before, and that had to earn it back from their own users.

## Then and Now: Super Micro Sold More but Kept Less

Super Micro, an American maker of servers, shows what the same demand did for a company that customers could replace more easily. It builds Nvidia's chips into complete machines, and on the day after Nvidia's forecast its shares rose almost as much as Nvidia's own. Its sales rose in every year after the forecast:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SMCI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# fiscal years to the end of June
income = toolkit.get_income_statement().T
revenue = income["Revenue"] / 1e9
gross_margin = income["Gross Profit"] / income["Revenue"]
net_income = income["Net Income"] / 1e9

# both share prices with the day of Nvidia's forecast at 100
both = Toolkit(["SMCI", "NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-05-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
prices = both.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)
rebased = prices.loc["2023-05-24":] / prices.loc["2023-05-24"] * 100
daily_change = prices.pct_change().loc[["2023-05-25", "2024-08-07", "2024-10-30"]]
```
{% endcapture %}
{% include ft-chart.html id="nai-then-now" src="/assets/data/article-charts.json" label="Super Micro's revenue and gross margin per fiscal year to the end of June, 2021 to 2025, and its share price next to that of Nvidia with 24 May 2023 set to 100" code=code_then_now mcp="What were the revenue, gross profit and net income of Super Micro Computer (SMCI) in each fiscal year from 2021 to 2025?" %}

**While Super Micro's revenue tripled in two years, its gross margin fell from about 18% to 11%.** The company explained it mainly with lower prices to win market share.[^smci] Other server makers build machines with the same Nvidia chips, so a customer can always ask somebody else for a better price, while there was no second Nvidia to turn to.

The share price followed that margin to a large extent. By the spring of 2024 the shares had risen far more than Nvidia's, and by the end of that year they had given most of it back. They fell sharply in the summer, when the company reported a thinner margin, and again in the autumn, when its auditor resigned and wrote that it could no longer rely on what management and the audit committee told it.[^auditor] A committee of the board reported a month later that it had found no evidence of fraud.[^review] At the end of December 2025 Nvidia's shares were about six times their price on the day of the forecast, and Super Micro's not even twice.

Both companies sold into the same boom, so fast growth of revenue doesn't tell you who keeps the money. For that I would look at the gross margin while sales are growing: at Nvidia it went up with every quarter of 2023, and at Super Micro it was already falling in the year that its revenue doubled. Next to that I would follow the capital expenditure of the large cloud companies, as it is reported every quarter and says a lot about how long such growth can last. These are only two companies though, and I picked them knowing how it went.

[^outlook]: [Nvidia, results for the first quarter of fiscal 2024, 24 May 2023](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2024){:target="_blank"}, and [CNBC on the estimate of analysts](https://www.cnbc.com/2023/05/24/nvidia-nvda-earnings-report-q1-2024.html){:target="_blank"}
[^warning]: [Nvidia, preliminary results for the second quarter of fiscal 2023, 8 August 2022](https://nvidianews.nvidia.com/news/nvidia-announces-preliminary-financial-resultsfor-second-quarter-fiscal-2023){:target="_blank"}
[^cloud]: Nvidia, comments of the chief financial officer on the quarters to [January 2024](https://www.sec.gov/Archives/edgar/data/1045810/000104581024000028/q4fy24cfocommentary.htm){:target="_blank"} and [January 2026](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000019/q4fy26cfocommentary.htm){:target="_blank"}
[^delloro]: [Dell'Oro Group, 2023 data center infrastructure recap](https://www.delloro.com/2023-data-center-infrastructure-recap-navigating-ai-accelerated-growth-paths/){:target="_blank"}
[^smci]: [Super Micro Computer, annual report for fiscal 2024](https://www.sec.gov/Archives/edgar/data/1375365/000137536525000004/smci-20240630.htm){:target="_blank"}
[^auditor]: [SiliconANGLE on the resignation of the auditor, 30 October 2024](https://siliconangle.com/2024/10/30/supermicro-shares-plummet-31-auditor-resigns/){:target="_blank"}
[^review]: [Super Micro Computer, completion of the review by the special committee](https://ir.supermicro.com/news/news-details/2024/Supermicro-Announces-Completion-of-Review-by-Independent-Special-Committee/default.aspx){:target="_blank"}

### Data and method

**Source:** the quarterly statements, segment revenue and share prices of Nvidia, Amazon, Microsoft, Alphabet, Meta and Super Micro are from FinancialModelingPrep, from 2021 to January 2026. What the companies said and did comes from the sources at the foot of the page. The write-off on the purchase of Arm is in Nvidia's [results of May 2022](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2023){:target="_blank"} and the charge for the H20 in those of [May 2025](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2026){:target="_blank"}.

**How the series is built:** Nvidia's fiscal year ends on the last Sunday of January, and its quarters end in April, July, October and January. Prices and earnings per share are adjusted for share splits and leave out dividends.

**What I did to it:** the segment table of the database names every quarter one later than the income statement, so I moved it back and checked that the segments add up to total revenue in all 16 quarters. Earnings per share are the diluted earnings of four quarters added up. The split of the operating margin takes the change in the gross margin and the change in operating expenses, both as a share of revenue: over the two fiscal years to January 2025 the operating margin went from 16% to 62%, of which 18 percentage points came from the gross margin and 29 from operating expenses, which went from $11.1 billion to $16.4 billion. That still holds without the $1.35 billion written off on Arm. Measured from January 2022 instead of April 2023, the share price went up 8 times and earnings per share 13 times.

**Limits:** the capital expenditure of the four companies includes buildings, and at Amazon also warehouses, and leaves out leased equipment. They don't publish how much of it goes to Nvidia. That budgets were moved in 2023 is my reading of the totals.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit), [price-to-earnings docs](/projects/financetoolkit/docs/ratios/price-to-earnings-ratio-pe)). The Python button on each chart shows the code, and the MCP button has a question that returns the same statements and ratios. How Nvidia compares with five other American chip companies over a longer period is in my article on [how Nvidia overtook Intel](/articles/semiconductor-sector-analysis-finance-toolkit).

**Further reading:** Iñaki Aldasoro, Sebastian Doerr and Daniel Rees, "[Financing the AI boom: from cash flows to debt](https://www.bis.org/publ/bisbull120.htm){:target="_blank"}" (BIS Bulletin 120, January 2026), on how technology companies pay for these investments. The BIS Quarterly Review of March 2026, "[Financing the AI infrastructure boom: on- and off-balance sheet borrowing](https://www.bis.org/publications/qr-202603/financing-ai-infrastructure-boom-on-and-off-balance-sheet-borrowing){:target="_blank"}", explains why part of that spending doesn't show up as capital expenditure.

{% include ft-charts-script.html %}

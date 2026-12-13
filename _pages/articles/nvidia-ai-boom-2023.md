---
title: "Nvidia's AI Boom: Profit Grew Faster Than the Share Price"
date: 2027-10-05 15:00:00 +0200
last_modified_at: 2027-10-05
permalink: /articles/nvidia-ai-boom-2023
excerpt: "Nvidia's data centre revenue went from $15.0 billion to $115.2 billion in two years. The share price rose almost sevenfold from April 2023 to January 2026, and earnings per share went up 25 times."
description: "Nvidia's AI revenue growth in numbers: data centre sales went from $15.0 billion to $115.2 billion in two years, and profit grew faster than the share price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "One forecast in May 2023 changed how investors looked at Nvidia. The accounts show where the profit came from, and how much of it depended on the investments of a few customers."
key_points:
  - "Nvidia's data centre revenue went from $15.0 billion in the fiscal year to January 2023 to $115.2 billion two years later, while its operating expenses went from $11.1 billion to $16.4 billion."
  - "From the end of April 2023 to January 2026 the share price went up 6.8 times and earnings per share about 25 times, so the price-to-earnings ratio fell from 144 to 38."
  - "The capital expenditure of Amazon, Microsoft, Alphabet and Meta went from $147 billion in 2023 to $376 billion in 2025, and large cloud companies were slightly over half of Nvidia's data centre revenue in the quarter to January 2026."
cover:
  image: /assets/images/articles/nvidia-ai-boom-2023/cover.jpg
  alt: "A long corridor between two rows of black server cabinets with blue lines on their doors, under a lit ceiling."
  credit: "The Sierra supercomputer of Lawrence Livermore National Laboratory, which was built with Nvidia V100 chips, cropped from a photo by the U.S. Department of Energy, July 2018, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Sierra_Supercomputer_(48002385338).jpg"
  position: "50% 40%"
  creator: "U.S. Department of Energy"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 24 May 2023 Nvidia told investors that it expected $11 billion of revenue in the quarter that had just started. Analysts had counted on $7.15 billion, and the company had never sold more than $8.3 billion in a quarter before. The next day its shares rose 24%.

Was that only enthusiasm about AI? The share price kept rising afterwards, but the profit rose a lot faster. From the end of April 2023 to January 2026 the shares went up 6.8 times and earnings per share about 25 times. Anyone who only followed the price would think that investors kept paying more for the same profit, while they paid far less for each dollar of it. I use Nvidia's quarterly statements from 2022 to January 2026, its share price, and the investments of its largest customers.

## Data Centre Revenue More Than Doubled in One Quarter

Nvidia designs graphics chips. These were made for video games, but they turned out to be very good at the calculations that train and run AI models. The company sells them to gamers and, with the networking equipment around them, to the owners of data centres.

In 2022 that was not going well. After the pandemic fewer people bought a new graphics card, and in August Nvidia reported a quarter with $6.7 billion of revenue where it had expected $8.1 billion, together with about $1.3 billion of charges, mostly for chips it no longer expected to sell. ChatGPT came out on 30 November of that year. It took until the summer of 2023 before the demand showed in the accounts:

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

In the quarter to July 2023, for which Nvidia had given that forecast, data centre revenue went to $10.3 billion from $4.3 billion. **Over the fiscal year to January 2023 it was $15.0 billion, and two years later it was $115.2 billion.** Gaming grew by about a quarter in the same time, so nearly all the growth came from one segment. In the quarter to January 2025 data centres were about 90% of total revenue.

The second tab goes on to January 2026. In that fiscal year Nvidia had $215.9 billion of revenue in total, eight times as much as three years earlier.

## Costs That Stayed Behind Did Most of the Work

The gross margin is the share of revenue that is left after the cost of the chips. It gets most of the attention, as it shows how much a company can charge, but the operating margin moved far more:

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

Over the two fiscal years to January 2025 the operating margin went from 16% to 62%. The gross margin explains 18 percentage points of that. The other 29 points come from operating expenses, which are mostly for research. These went from $11.1 billion to $16.4 billion, while revenue went up almost five times. **More than half of the gain in margin therefore comes from spreading the same kind of costs over far more sales.** That is still the case without the $1.35 billion that Nvidia wrote off in 2022, when it had to give up on buying the chip designer Arm.

This also works because Nvidia doesn't make its own chips. TSMC in Taiwan does, so the factories are on somebody else's balance sheet. [Intel went through the opposite](/articles/intel-manufacturing-decline) in almost the same years, with lower sales and factories that cost just as much as before.

The margin has its weak spots too. Orders at suppliers are placed long before the sale, and in the quarter to April 2025 that cost Nvidia $4.5 billion, when new American export rules stopped the sale of its H20 chip to China. The gross margin was 61% in that quarter, after 73% in the one before. Over the whole fiscal year to January 2026 it came to 71%.

## Earnings Per Share Outran the Price

With profit growing at that speed, a higher share price says very little by itself. Both are set to 100 at the end of April 2023, the last quarter before the forecast, and the second tab has the ratio between the two:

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

**The price-to-earnings ratio went from 144 in April 2023 to 38 in January 2026.** Most of that fall had already happened by October 2023, when the ratio was 53. In those six months the shares went up 46%, while earnings per share went up almost four times.

A part of this is due to the starting point. The earnings of April 2023 still included the bad quarters of 2022, which makes that 144 look extreme. When I start in January 2022 instead, before the trouble, the price went up 8 times and earnings per share 13 times. The gap is a lot smaller, but the order stays the same.

From April 2023 to January 2026 the market value of Nvidia went from $0.7 trillion to $4.6 trillion. On the last day of 2025 the shares closed at $186.50, about six times the price on the day of the forecast. A lower ratio doesn't make a share cheap, though. For a company with a strong cycle the ratio is often lowest when profits are near their top, so a fall like this can also mean that investors don't count on the growth to go on.

## The Budgets of the Customers Only Grew a Year Later

Nvidia's revenue is somebody else's investment. The company says that large cloud companies were more than half of its data centre revenue in the quarter to January 2024, and slightly over half two years later. It doesn't name them, but the capital expenditure of the four largest American technology groups gives an idea:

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

You would expect both to go up together, but in the first year they didn't. The four companies together invested $147 billion in 2023, which is 3% less than in 2022, while Nvidia's data centre revenue more than tripled. **My reading is that the boom started with money that was moved from other equipment to Nvidia's chips, and that the larger budgets only came later.** It fits with figures of the research firm Dell'Oro, which counted 8% fewer servers shipped in 2023. It gives another reason for that, namely that customers had ordered too many in 2022, so the two can't be separated. Next to that, Nvidia sells to many other companies.

From 2024 the budgets did go up, to $228 billion in that year and $376 billion in 2025. This makes a difference for the risk. Moving a budget around has a limit, and from that year Nvidia's growth depended much more on customers that were willing to invest more than the year before. They had to earn that back from their own users.

## Then and Now: Super Micro Sold More at a Thinner Margin

Super Micro, an American maker of servers, shows what the same demand does for a company that others can replace more easily. It builds Nvidia's chips into complete machines. On the day after Nvidia's forecast its shares rose 23%, nearly as much as those of Nvidia. Its fiscal years run to the end of June:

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

From fiscal 2023 to 2025 its revenue tripled, from $7.1 billion to $22.0 billion. **The gross margin went the other way, from 18% to 11%, so net income rose by only 65%.** Super Micro explains this mainly with lower prices to win market share. Other companies build servers with the same Nvidia chips, so a customer has a choice.

The share price followed that margin for a large part. By 13 March 2024 the shares were seven times as high as on the day of Nvidia's forecast, and by the end of that year they had lost 74% of that peak. They fell 20% on 7 August 2024, the day after the company reported a gross margin of 11.2% for its last quarter, and 33% on 30 October, when it disclosed that its auditor had resigned. The auditor wrote that it could no longer rely on what management and the audit committee told it. A committee of the board reported on 2 December that it had found no evidence of fraud.

Both companies sold into the same boom, so fast growth of revenue doesn't tell you who keeps the money. For that I would look at the gross margin while sales are growing: at Nvidia it went up with every quarter of 2023, and at Super Micro it was already falling in the year that revenue doubled. Next to that I would follow the capital expenditure of the customers, as that is reported every quarter and says a lot about how long such growth can last. These are only two companies though, and I picked them knowing how it went.

### Data and method

**Source:** the statements, segment revenue and share prices are from FinancialModelingPrep. The forecast is in Nvidia's [results of 24 May 2023](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2024){:target="_blank"} and the estimate of analysts in [CNBC's report](https://www.cnbc.com/2023/05/24/nvidia-nvda-earnings-report-q1-2024.html){:target="_blank"}. The weak quarter of 2022 is in its [announcement of 8 August 2022](https://nvidianews.nvidia.com/news/nvidia-announces-preliminary-financial-resultsfor-second-quarter-fiscal-2023){:target="_blank"}, the write-off on Arm in the [results of May 2022](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2023){:target="_blank"} and the charge for the H20 in those of [May 2025](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2026){:target="_blank"}. The share of cloud companies is from the comments of its chief financial officer on the quarters to [January 2024](https://www.sec.gov/Archives/edgar/data/1045810/000104581024000028/q4fy24cfocommentary.htm){:target="_blank"} and [January 2026](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000019/q4fy26cfocommentary.htm){:target="_blank"}. The server figures for 2023 are from [Dell'Oro](https://www.delloro.com/2023-data-center-infrastructure-recap-navigating-ai-accelerated-growth-paths/){:target="_blank"}. For Super Micro I used its [annual report for fiscal 2024](https://www.sec.gov/Archives/edgar/data/1375365/000137536525000004/smci-20240630.htm){:target="_blank"}, the [results of August 2024](https://ir.supermicro.com/news/news-details/2024/Supermicro-Announces-Fourth-Quarter-and-Full-Fiscal-Year-2024-Financial-Results/default.aspx){:target="_blank"}, [SiliconANGLE](https://siliconangle.com/2024/10/30/supermicro-shares-plummet-31-auditor-resigns/){:target="_blank"} for the auditor and its [statement on the review](https://ir.supermicro.com/news/news-details/2024/Supermicro-Announces-Completion-of-Review-by-Independent-Special-Committee/default.aspx){:target="_blank"}.

**How the series is built:** Nvidia's fiscal year ends on the last Sunday of January, and its quarters end in April, July, October and January. Prices and earnings per share are adjusted for share splits and leave out dividends.

**What I did to it:** the segment table of the database names every quarter one later than the income statement, so I moved it back and checked that the segments add up to total revenue in all 16 quarters. Earnings per share are the diluted earnings of four quarters added up. The split of the operating margin takes the change in the gross margin and the change in operating expenses, both as a share of revenue.

**Limits:** the capital expenditure of the four companies includes buildings, and at Amazon also warehouses, and leaves out leased equipment. They don't publish how much of it goes to Nvidia. That budgets were moved in 2023 is my reading of the totals.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit), [price-to-earnings docs](/projects/financetoolkit/docs/ratios/price-to-earnings-ratio-pe)). The Python button on each chart shows the code, and the MCP button has a question that returns the same statements and ratios. How Nvidia compares with five other American chip companies over a longer period is in my article on [how Nvidia overtook Intel](/articles/semiconductor-sector-analysis-finance-toolkit).

**Further reading:** Iñaki Aldasoro, Sebastian Doerr and Daniel Rees, "[Financing the AI boom: from cash flows to debt](https://www.bis.org/publ/bisbull120.htm){:target="_blank"}" (BIS Bulletin 120, January 2026), on how technology companies pay for these investments. The BIS Quarterly Review of March 2026, "[Financing the AI infrastructure boom: on- and off-balance sheet borrowing](https://www.bis.org/publications/qr-202603/financing-ai-infrastructure-boom-on-and-off-balance-sheet-borrowing){:target="_blank"}", explains why part of that spending doesn't show up as capital expenditure.

{% include ft-charts-script.html %}

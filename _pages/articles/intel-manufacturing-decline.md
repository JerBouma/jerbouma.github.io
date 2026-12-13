---
title: "Intel's Manufacturing Decline: Record Profits Came First"
date: 2027-09-21 15:00:00 +0200
last_modified_at: 2027-09-21
permalink: /articles/intel-manufacturing-decline
excerpt: "Intel first admitted a delay in its factories in 2015 and earned a record operating income of $23.7 billion in 2020. By 2024 sales were a third lower at the same cost, and the gross margin had fallen from 55% to 33%."
description: "Intel's decline in manufacturing began with a delay in 2015, yet operating income peaked at $23.7 billion in 2020. By 2024 gross margin had fallen to 33%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Intel fell behind in making chips years before its profit showed it. When the bill arrived, the company had to pay for new factories with a business that had become a third smaller."
key_points:
  - "Intel reported delays in its new generations of chips in 2015, 2018 and 2020. Its operating income was $14.0 billion in the first of those years and a record $23.7 billion in the last."
  - "The gross margin went from 55% in 2021 to 33% in 2024. Revenue fell by 33% in those years, while the cost of making the chips stayed at about $35 billion."
  - "Intel invested $74.5 billion from 2022 to 2024, as much as in the six years before 2021. Lower demand for computers explains part of the fall in revenue, so not all of it comes from the delays."
cover:
  image: /assets/images/articles/intel-manufacturing-decline/cover.jpg
  alt: "A large blue crane and several smaller ones above the steel frame of a chip factory under construction, behind a field and a pond."
  credit: "Construction of Intel's D1X factory in Hillsboro, Oregon, cropped from a photo by Intel Free Press, October 2011, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Takes_Big_Cranes_to_Build_Cutting_Edge_Chip_Fab.jpg"
  position: "50% 62%"
  creator: "Intel Free Press"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In 2020 Intel earned an operating income of $23.7 billion, more than in any year before it. In July of that same year it told investors that its next generation of chips was running a year behind plan, the third delay it had to report in five years.

How can a chipmaker fall behind in its factories and have its best year? Because profit follows with a long lag. Customers keep buying what is available, and the old factories are largely paid for. At Intel the large fall only came in 2022, and then it went quickly. The gross margin went from 55% in 2021 to 33% in 2024, and that last year ended with an operating loss of $11.7 billion. For anyone who analyses companies with large factories it is a reason to be careful with a record profit, as it says little about whether the next generation is on schedule. I use Intel's yearly statements from 2010 to 2025, its share price and its own reports.

## Three Delays and Still a Record

A new generation of chips has smaller transistors, which makes a chip faster, more efficient and cheaper per transistor. The generations are named in nanometers, although that number is more of a brand than a measurement. Intel used to introduce one every two years.

In July 2015 Intel said that its chips of 10 nanometer, planned for 2016, would arrive in the second half of 2017. In April 2018 it moved production in volume to 2019. Too many chips came out of the factory with defects, and Intel's chief executive said the company "bit off a little too much" by making the step so large. In July 2020 the generation after that, 7 nanometer, was delayed by another six months, again because of defects. What Intel earned in the meantime, with its revenue in the second tab:

{% capture code_results %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# billions of dollars per fiscal year
income = toolkit.get_income_statement().T / 1e9
income.index = income.index.astype(str)
results = income[["Operating Income", "Revenue"]]
```
{% endcapture %}
{% include ft-chart.html id="ims-results" src="/assets/data/article-charts.json" label="Intel's operating income and revenue in billions of dollars per fiscal year, 2010 to 2025" code=code_results mcp="What were the revenue and operating income of Intel (INTC) in each year from 2010 to 2025?" %}

**Operating income went from $14.0 billion in 2015 to $23.7 billion in 2020, with all three delays in between.** Intel kept improving its chips of 14 nanometer and sold a lot of them, as data centres were growing quickly and people bought laptops to work from home.

In the meantime the competition no longer had to wait for Intel. AMD, its main rival in processors, doesn't own factories and has its best chips made by TSMC in Taiwan. In August 2019 it introduced server chips made at TSMC's 7 nanometer, which is roughly comparable to Intel's 10. Intel's server chips were made at 14 nanometer at that time.

## Investors Only Reacted to the Third Delay

On 16 July 2015, the day after the first delay, Intel's shares rose 0.7%. After the second, in April 2018, they fell 0.6%. The third time was very different, and the second tab starts there:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INTC", "AMD", "TSM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-07-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# the last closes before the delays of 10 and 7 nanometer could reach the share price
from_2015 = prices.loc["2015-07-15":] / prices.loc["2015-07-15"] * 100
from_2020 = prices.loc["2020-07-23":] / prices.loc["2020-07-23"] * 100

# the day after each announcement, and after the results of 1 August 2024
daily_change = prices.pct_change().loc[["2015-07-16", "2018-04-27", "2020-07-24", "2024-08-02"]]
change_to_2025 = prices.loc["2025-12-31"] / prices.loc["2020-07-23"] - 1
```
{% endcapture %}
{% include ft-chart.html id="ims-price" src="/assets/data/article-charts.json" label="Weekly closing prices of Intel and the S&P 500 with 15 July 2015 set to 100, and of Intel, AMD and TSMC with 23 July 2020 set to 100, to 31 December 2025" code=code_price mcp="What were the closing prices of Intel (INTC), AMD (AMD) and TSMC (TSM) on 23 July 2020, 24 July 2020, 31 December 2024 and 31 December 2025?" %}

On 24 July 2020 Intel fell 16%, while AMD rose 17% and TSMC 10%. Up to that day Intel's shares had doubled since the first delay, which was better than the S&P 500. **My reading is that investors took the first two delays for a temporary problem, and needed a third one, five years later, to change their minds.** The accounts gave them little reason to worry earlier, with operating income higher every time.

At the end of 2024 the shares were 67% below their price of 23 July 2020. On the last day of 2025 they closed at $36.90, after a year in which the American government took a stake of 9.9% in Intel. That was 84% higher than a year earlier but 39% below the price before the third delay, while the S&P 500 had more than doubled since then.

## Sales Fell by a Third and the Costs Stayed

The gross margin is the part of revenue that is left after the cost of making the product. It had been close to 60% or above it for ten years, and TSMC's was around 50%. The two trade places in 2022, and the second tab shows why:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INTC", "TSM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

gross_margin = toolkit.ratios.get_gross_margin().loc[["INTC", "TSM"]].T
gross_margin.index = gross_margin.index.astype(str)

# Intel's revenue and cost of sales in billions of dollars
intel = toolkit.get_income_statement().loc["INTC"].T / 1e9
intel.index = intel.index.astype(str)
revenue, cost = intel["Revenue"], intel["Cost of Goods Sold"]

# the margin of 2024 if only revenue had changed since 2021
only_revenue = 1 - cost["2021"] / revenue["2024"]

# Intel's Form 10-K for 2024: a longer useful life added $2.5 billion in 2023, charges cost $3.3 billion in 2024
without_longer_life = gross_margin.loc["2023", "INTC"] - 2.5 / revenue["2023"]
without_charges = gross_margin.loc["2024", "INTC"] + 3.3 / revenue["2024"]
```
{% endcapture %}
{% include ft-chart.html id="ims-margin" src="/assets/data/article-charts.json" label="Gross margin of Intel and TSMC per year, and Intel's revenue and cost of sales in billions of dollars, 2010 to 2025" code=code_margin mcp="What was the gross margin of Intel (INTC) and TSMC (TSM) in each year from 2010 to 2025?" %}

There was an early sign. From 2018 to 2021 the cost of sales rose by 30% and revenue by 12%, so the margin went from 62% to 55% while the profit was still close to its record.

After that it went much faster. Revenue went from $79.0 billion in 2021 to $53.1 billion in 2024, while the cost of sales stayed at about $35 billion. **Nearly the whole fall of the margin, 22 percentage points of it, comes from selling less at the same total cost.** Most of the costs of a chip factory are for the building and the machines, and these don't get lower when fewer chips are sold. Intel also names the higher cost per chip of its newest generations.

Two entries in the accounts make the years hard to compare. From 2023 Intel spread the cost of certain machines over eight years instead of five, which made the gross profit of that year higher. Without it the margin would have been about 35% instead of 40%. In 2024 it booked large charges on factories and machines, mostly for the last version of its 10 nanometer, which it calls Intel 7. Without those the margin would have been 39% instead of 33%. So the reported margins show a steady fall, while most of the damage was already there in 2023.

Not all of the lost revenue has to do with the delays. After the pandemic fewer people needed a new computer, and Intel's own reports mention that first. It also sold its memory business. But TSMC had to deal with the same weak market, and its margin was higher in 2022 to 2024 than in any of the ten years before 2020.

## Six Years of Investment Done in Three

In March 2021 a new chief executive, Pat Gelsinger, announced that Intel would catch up and also start making chips for other companies, beginning with two factories in Arizona for about $20 billion. The investments and the cash that was left, with the payments to shareholders in the second tab:

{% capture code_capex %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# billions of dollars per fiscal year
cash_flow = toolkit.get_cash_flow_statement().T / 1e9
cash_flow.index = cash_flow.index.astype(str)
investment = -cash_flow["Capital Expenditure"]
free_cash_flow = cash_flow["Free Cash Flow"]
buybacks = -cash_flow["Common Stock Purchased"]
dividends = -cash_flow["Dividends Paid"]

six_years = investment.loc["2015":"2020"].sum()
three_years = investment.loc["2022":"2024"].sum()
paid_out = (buybacks + dividends).loc["2015":"2020"].sum()
```
{% endcapture %}
{% include ft-chart.html id="ims-capex" src="/assets/data/article-charts.json" label="Intel's capital expenditure and free cash flow, and its share buybacks and dividends, in billions of dollars per fiscal year, 2010 to 2025" code=code_capex mcp="What were the capital expenditure, free cash flow, share buybacks and dividends paid of Intel (INTC) in each year from 2010 to 2025?" %}

From 2022 to 2024 Intel invested $74.5 billion, which is about the same as from 2015 to 2020. **In 2023 that was 47% of revenue, against 19% in 2020.** The free cash flow, which is the cash from operations minus these investments, was negative by $39 billion over those three years.

The second tab shows how unfortunate the timing was. From 2015 to 2020, the years of the delays, Intel spent $48 billion on buying back its own shares and $31 billion on dividends. Together that is 92% of its free cash flow of that time. I don't think that more money would have solved the defects, as those were a technical problem, but it would have paid for the new factories. Intel stopped the buybacks in 2021, lowered its dividend in 2023 and suspended it from the last quarter of 2024.

That suspension came on 1 August 2024, together with the plan to let go of more than 15% of its employees. The shares fell 26% the next day, the largest fall in one day since at least 1980. In 2025 the investments were down to $14.6 billion and the free cash flow was still negative, by $4.9 billion.

Intel had gone through a shorter version of this before. In the 1990s [its gross margin fell by 11 percentage points around the Pentium bug](/articles/intel-pentium-bug-1994), partly because of the start-up costs of new factories, and that margin recovered within two years because sales kept growing.

## Then and Now: Wolfspeed Built Before the Demand Came

Wolfspeed, an American maker of chips from silicon carbide, opened a large new factory in the state of New York in April 2022. These chips are used in electric cars, among other things, and the company expected a lot of demand. Its revenue and investments per fiscal year, with the gross margin in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["WOLF"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# billions of dollars, fiscal years to the end of June
income = toolkit.get_income_statement().T / 1e9
cash_flow = toolkit.get_cash_flow_statement().T / 1e9
balance = toolkit.get_balance_sheet_statement().T / 1e9

revenue = income["Revenue"]
investment = -cash_flow["Capital Expenditure"]
gross_margin = income["Gross Profit"] / revenue
debt = balance["Total Debt"]
```
{% endcapture %}
{% include ft-chart.html id="ims-then-now" src="/assets/data/article-charts.json" label="Wolfspeed's revenue and capital expenditure in billions of dollars, and its gross margin, per fiscal year to the end of June, 2020 to 2025" code=code_then_now mcp="What were the revenue, gross profit, capital expenditure and total debt of Wolfspeed (WOLF) in each fiscal year from 2020 to 2025?" %}

Over six years Wolfspeed invested $5.9 billion, against a total revenue of $3.9 billion. Its sales stayed around $0.8 billion a year from 2023, so a large part of the new factory stood unused. **The gross margin went from 36% in fiscal 2022 to -16% in fiscal 2025, which means that the chips cost more to make than they sold for.**

Intel also borrowed for its factories, but it had an older business with more than $50 billion of sales to fall back on. Wolfspeed had very little next to the new factory, and its debt went from $1.0 billion to $6.5 billion in three years. It filed for Chapter 11, the American protection from creditors, on 30 June 2025. When it came out on 29 September its debt was about 70% lower, and the old shareholders were left with less than one new share for every hundred they had.

In both cases the costs of a factory were fixed long before the sales were known. For a company like this I would first compare the growth of the cost of sales with that of revenue, because at Intel that gap opened three years before the profit fell. Next to that I would look at the investments as a share of revenue, and at the number of years over which the machines are written off. A change in that last one can lift the margin in exactly the year that you want to judge. This is based on two companies that got into trouble, and TSMC also invests a lot without that happening, so a large investment by itself is no warning.

### Data and method

**Source:** the share prices and the statements of Intel, TSMC, AMD and Wolfspeed are from FinancialModelingPrep. The delays are described by [SiliconANGLE](https://siliconangle.com/2015/07/16/intels-tick-tock-strategy-goes-awry-as-10nm-cannonlake-is-delayed/){:target="_blank"} and [eWeek](https://www.eweek.com/pc-hardware/intel-confirms-delay-in-10nm-processors-to-2017/){:target="_blank"} (July 2015), [Tom's Hardware](https://www.tomshardware.com/news/intel-cpu-10nm-earnings-amd,36967.html){:target="_blank"} (April 2018, with the quote) and Intel's results of [23 July 2020](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-20-000025/q220earningsrelease.htm){:target="_blank"}. The change in useful life, the charges of 2024 and the reasons for the lower revenue and margin are in Intel's annual reports for [2023](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-24-000010/intc-20231230.htm){:target="_blank"} and [2024](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-25-000009/intc-20241228.htm){:target="_blank"}. The plan of [March 2021](https://www.intc.com/news-events/press-releases/detail/1451/intel-ceo-pat-gelsinger-announces-idm-2-0-strategy){:target="_blank"}, the new names of [July 2021](https://www.intc.com/news-events/press-releases/detail/1486/intel-accelerates-process-and-packaging-innovations){:target="_blank"}, the results of [1 August 2024](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-24-000122/q224_earningsrelease.htm){:target="_blank"} and the [government's stake](https://www.intc.com/news-events/press-releases/detail/1748/intel-and-trump-administration-reach-historic-agreement){:target="_blank"} of August 2025 are from Intel's press releases. AMD's server chips are described by [The Register](https://www.theregister.com/2019/08/07/amd_rome_epyc_processor_launch/){:target="_blank"}. For Wolfspeed I used its announcements of the [new factory](https://www.wolfspeed.com/company/news-events/news/wolfspeed-opens-the-worlds-largest-200mm-silicon-carbide-fab-enabling-highly-anticipated-device-production/){:target="_blank"}, its [results for fiscal 2025](https://www.wolfspeed.com/company/news-events/news/wolfspeed-reports-financial-results-for-the-fourth-quarter-and-full-fiscal-year-2025){:target="_blank"} its [Chapter 11 filing](https://www.nasdaq.com/press-release/wolfspeed-takes-next-step-implement-restructuring-support-agreement-and-proactively){:target="_blank"} and the [end of the restructuring](https://www.nasdaq.com/press-release/wolfspeed-successfully-completes-financial-restructuring-emerges-financially-stronger){:target="_blank"}, and [Reuters](https://finance.yahoo.com/news/wolfspeed-shares-rally-chipmaker-exits-113149062.html){:target="_blank"} for the exchange of the old shares.

**How the series is built:** all years are fiscal years. Those of Intel end in the last days of December and those of Wolfspeed at the end of June. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** the share prices are set to 100 on the last close before the first and the third delay were announced. The split of the margin keeps the cost of sales of 2021 and only changes revenue to that of 2024, which gives 33.7% instead of the 32.7% that Intel reported. The margins without the longer useful life and without the charges move the amounts from Intel's annual report to the gross profit.

**Limits:** that split is arithmetic and doesn't show why sales fell, and Intel doesn't say how much of it is due to the delays. The estimate of $2.5 billion for the useful life was made at the start of 2023, and the effect on later years was not published. Wolfspeed's old shares were cancelled in September 2025 and their prices are not in the database, so the chart only has its statements. The largest fall in one day is based on daily prices from 1980.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit), [gross margin docs](/projects/financetoolkit/docs/ratios/gross-margin)). The Python button on each chart shows the code, and the MCP button has a question that returns the same prices and statements.

**Further reading:** Intel, "[Form 10-K for 2024](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-25-000009/intc-20241228.htm){:target="_blank"}", which gives the results of its factories as a separate business. Pinelopi Goldberg, Réka Juhász, Nathan Lane, Giulia Lo Forte and Jeff Thurk, "[Industrial Policy in the Global Semiconductor Sector](https://www.nber.org/papers/w32651){:target="_blank"}" (NBER, 2024), which measures how much governments have supported chip factories in different countries.

{% include ft-charts-script.html %}

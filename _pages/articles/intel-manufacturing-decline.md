---
title: "Intel's Manufacturing Decline: Record Profits Came First"
date: 2028-07-04 15:00:00 +0200
last_modified_at: 2027-09-21
permalink: /articles/intel-manufacturing-decline
excerpt: "Intel fell behind in making chips years before its profit showed it, and when the bill came it had to pay for new factories out of a smaller business."
description: "Intel's decline in manufacturing began with a delay in 2015, yet operating income peaked at $23.7 billion in 2020. By 2024 gross margin had fallen to 33%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For half a century Intel designed the chips inside most computers and made them in its own factories. Then the factories started to run late, and for years almost nobody could see it in the accounts."
cover:
  image: /assets/images/articles/intel-manufacturing-decline/cover.jpg
  alt: "A large blue crane and several smaller ones above the steel frame of a chip factory under construction, behind a field and a pond."
  credit: "Construction of Intel's D1X factory in Hillsboro, Oregon, cropped from a photo by Intel Free Press, October 2011, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Takes_Big_Cranes_to_Build_Cutting_Edge_Chip_Fab.jpg"
  position: "50% 62%"
  creator: "Intel Free Press"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In the summer of 2020 Intel's business was doing better than ever. People who worked from home were buying laptops, companies were renting more and more space in data centres, and most of the processors in both came from Intel, which designed its chips and also made them in its own factories, as it had done for half a century. On 23 July, with its quarterly results, it told investors that its next generation of chips would come about six months later than planned, because too many of them came out of the factory with defects.[^q2] It was the third delay of that kind in five years.

How can a chipmaker fall behind in its factories and still have its best year, and what happens when the profit finally shows it? I follow Intel through its yearly statements from 2010 to 2025, its share price and its own reports, and end with a much smaller American chipmaker that went through a quicker version of the same thing.

## A Two-Year Rhythm Broke Down

Each new generation of chips has smaller transistors, which makes a chip faster, more efficient and cheaper per transistor. The generations are named in nanometers (billionths of a metre), although by now that number is more of a brand than a measurement. For a long time Intel brought out a new one about every two years, a rhythm it called tick-tock, and the rest of the industry measured itself against that pace.

The rhythm broke in the summer of 2015, when Intel said that its 10 nanometer chips, planned for 2016, would not arrive until the second half of 2017.[^tick] In the spring of 2018 it pushed them back again, to 2019, because too many chips had defects. Brian Krzanich, its chief executive at the time, said that the company "bit off a little too much" by making the step from the previous generation so large.[^bit] Two years later the generation after that was delayed as well. Through all of it, the money kept coming in:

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

**Profit held up through all three delays and reached a record of almost $24 billion in 2020.** Intel kept improving its older 14 nanometer chips and sold a lot of them. Data centres were growing quickly, and in 2020 millions of people suddenly needed a computer at home. Customers bought what was available, and the factories that made those chips had largely been paid for years earlier, so every extra chip sold added a lot to the profit.

## Rivals Stopped Waiting, and So Did Investors

In the meantime the competition no longer had to wait for Intel. AMD, its main rival in processors, doesn't own factories and has its best chips made by TSMC in Taiwan, a company that makes chips for others and doesn't design its own. In the summer of 2019 AMD brought out server chips (the processors for data centres) that TSMC made with its 7 nanometer process, which is roughly comparable to Intel's 10 nanometer. Intel's own server chips were still made at 14.

Investors were slow to see it. After the first two delays Intel's shares hardly moved, and up to the summer of 2020 they had done better than the market as a whole. The third time was different:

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

**The day after Intel announced the third delay, its shares lost about a sixth of their value, while those of AMD and TSMC rose.** My reading is that investors took the first two delays for a temporary problem, and needed a third one to believe that Intel had lost its lead in making chips. The accounts had given them little reason to worry earlier, since the profit was higher at each new delay than at the one before.

At the end of December 2025 Intel's shares were still about two fifths below their price just before the third delay, while AMD's and TSMC's shares were worth several times as much as they were then.

## Sales Shrank and the Factory Bills Stayed

The gross margin is the part of revenue that is left after the cost of making the product. For a decade Intel had kept about three fifths of every dollar of sales as gross profit, more than TSMC did. The first sign of trouble came while the profit was still close to its record, when the cost of making the chips grew much faster than the sales. From 2022 the sales themselves started to fall:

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

**In three years revenue fell by a third, while the cost of making the chips stayed about where it was.** Most of the costs of a chip factory are for the building and the machines, and these don't get lower when fewer chips are sold. Nearly the whole fall of the margin, from about 55% in 2021 to a third in 2024, comes from selling less at the same total cost. Intel itself also points to the higher cost per chip of its newest generations.[^tenk] Two items in its accounts, spreading the cost of some machines over more years from 2023 and large charges on its factories in 2024, move the margin of single years up or down, but not its direction.

Not all of the lost revenue has to do with the delays. After the pandemic fewer people needed a new computer, and Intel's own reports mention that first. It also sold its memory business. TSMC dealt with the same weak market, though, and its margin in those years was higher than in any of the ten years before 2020.

## The Plan to Catch Up Came Without the Cash

In March 2021 Intel's new chief executive, Pat Gelsinger, set out a plan to win back the lead in making chips and to start making chips for other companies as well, beginning with two new factories in Arizona for about $20 billion.[^idm] Plans like that are paid for long before they bring anything in, and Intel had to pay for this one out of a business that was about to shrink:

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

**From 2022 to 2024 Intel invested about as much in its factories as in the six years before 2021.** In 2023 alone, investment came to almost half of revenue. The free cash flow, which is the cash from the business minus these investments, turned negative and stayed negative.

In the years of the delays, 2015 to 2020, Intel had paid out about nine tenths of its free cash flow to its shareholders, mostly by buying back its own shares. I don't think that more money would have solved the defects, as those were a technical problem, but the money it paid out would have covered a good part of the new factories. Intel stopped the buybacks in 2021 and lowered its dividend in 2023.

On 1 August 2024 Intel suspended the dividend altogether and said that it would let go of more than 15% of its employees.[^aug] The shares fell by about a quarter the next day, the largest fall in one day since at least 1980. In August 2025 the American government took a stake of almost a tenth in the company.[^stake] By then Intel had cut its investments well below their peak, and the free cash flow was still negative.

Intel had been through a short version of this before. In the 1990s [its margin fell around the Pentium bug](/articles/intel-pentium-bug-1994), partly because of the start-up costs of new factories, but sales kept growing then and the margin came back within two years.

## Then and Now: Wolfspeed Built Before the Demand Came

Wolfspeed, an American maker of chips from silicon carbide, made a similar bet on a far smaller scale. Its chips are used in electric cars, among other things, and in the spring of 2022 it opened a large new factory in the state of New York, expecting a lot of demand. That demand came much more slowly than planned:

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

**Over six years Wolfspeed invested more than all of its sales added together, and by 2025 its chips cost more to make than they sold for.** Its sales stopped growing at well under a billion dollars a year, so a large part of the new factory stood unused, while the cost of the building and the machines still had to be carried.

Intel also borrowed for its factories, but it had an older business with more than $50 billion of sales to fall back on. Wolfspeed had very little besides the new factory, and its debt grew more than sixfold in three years. It filed for Chapter 11, the American protection from creditors, at the end of June 2025 and came out three months later with most of its debt gone.[^wolf] Its old shareholders were left with less than one new share for every hundred old ones.

In both cases the costs of a factory were fixed long before the sales were known. For a company like this I would first compare how fast the cost of sales grows with how fast revenue grows, because at Intel costs started to outpace sales three years before the profit fell. Next to that I would look at investment as a share of revenue, and at the number of years over which the machines are written off, since a change there can lift the margin in exactly the year you want to judge. All this rests on two companies that got into trouble, and TSMC also invests a great deal without it going wrong, so a large investment by itself is no warning.

[^q2]: [Intel, results for the second quarter of 2020, 23 July 2020](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-20-000025/q220earningsrelease.htm){:target="_blank"}
[^tick]: [SiliconANGLE, Intel's tick-tock strategy goes awry as 10nm Cannonlake is delayed, 16 July 2015](https://siliconangle.com/2015/07/16/intels-tick-tock-strategy-goes-awry-as-10nm-cannonlake-is-delayed/){:target="_blank"}
[^bit]: [Tom's Hardware on Intel's results and the 10 nanometer delay, April 2018](https://www.tomshardware.com/news/intel-cpu-10nm-earnings-amd,36967.html){:target="_blank"}
[^tenk]: [Intel, Form 10-K for 2024](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-25-000009/intc-20241228.htm){:target="_blank"}
[^idm]: [Intel, Pat Gelsinger announces the IDM 2.0 strategy, 23 March 2021](https://www.intc.com/news-events/press-releases/detail/1451/intel-ceo-pat-gelsinger-announces-idm-2-0-strategy){:target="_blank"}
[^aug]: [Intel, results for the second quarter of 2024, 1 August 2024](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-24-000122/q224_earningsrelease.htm){:target="_blank"}
[^stake]: [Intel, agreement with the US government, August 2025](https://www.intc.com/news-events/press-releases/detail/1748/intel-and-trump-administration-reach-historic-agreement){:target="_blank"}
[^wolf]: [Wolfspeed, completion of its financial restructuring, September 2025](https://www.nasdaq.com/press-release/wolfspeed-successfully-completes-financial-restructuring-emerges-financially-stronger){:target="_blank"}

### Data and method

**Source:** the share prices and the statements of Intel, TSMC, AMD and Wolfspeed are from FinancialModelingPrep. The delays are described by [SiliconANGLE](https://siliconangle.com/2015/07/16/intels-tick-tock-strategy-goes-awry-as-10nm-cannonlake-is-delayed/){:target="_blank"} and [eWeek](https://www.eweek.com/pc-hardware/intel-confirms-delay-in-10nm-processors-to-2017/){:target="_blank"} (July 2015), [Tom's Hardware](https://www.tomshardware.com/news/intel-cpu-10nm-earnings-amd,36967.html){:target="_blank"} (April 2018, with the quote) and Intel's results of [23 July 2020](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-20-000025/q220earningsrelease.htm){:target="_blank"}. The change in useful life, the charges of 2024 and the reasons for the lower revenue and margin are in Intel's annual reports for [2023](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-24-000010/intc-20231230.htm){:target="_blank"} and [2024](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-25-000009/intc-20241228.htm){:target="_blank"}. The plan of [March 2021](https://www.intc.com/news-events/press-releases/detail/1451/intel-ceo-pat-gelsinger-announces-idm-2-0-strategy){:target="_blank"}, the new names of [July 2021](https://www.intc.com/news-events/press-releases/detail/1486/intel-accelerates-process-and-packaging-innovations){:target="_blank"}, the results of [1 August 2024](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-24-000122/q224_earningsrelease.htm){:target="_blank"} and the [government's stake](https://www.intc.com/news-events/press-releases/detail/1748/intel-and-trump-administration-reach-historic-agreement){:target="_blank"} of August 2025 are from Intel's press releases. AMD's server chips are described by [The Register](https://www.theregister.com/2019/08/07/amd_rome_epyc_processor_launch/){:target="_blank"}. For Wolfspeed I used its announcements of the [new factory](https://www.wolfspeed.com/company/news-events/news/wolfspeed-opens-the-worlds-largest-200mm-silicon-carbide-fab-enabling-highly-anticipated-device-production/){:target="_blank"}, its [results for fiscal 2025](https://www.wolfspeed.com/company/news-events/news/wolfspeed-reports-financial-results-for-the-fourth-quarter-and-full-fiscal-year-2025){:target="_blank"}, its [Chapter 11 filing](https://www.nasdaq.com/press-release/wolfspeed-takes-next-step-implement-restructuring-support-agreement-and-proactively){:target="_blank"} and the [end of the restructuring](https://www.nasdaq.com/press-release/wolfspeed-successfully-completes-financial-restructuring-emerges-financially-stronger){:target="_blank"}, and [Reuters](https://finance.yahoo.com/news/wolfspeed-shares-rally-chipmaker-exits-113149062.html){:target="_blank"} for the exchange of the old shares.

**How the series is built:** all years are fiscal years. Those of Intel end in the last days of December and those of Wolfspeed at the end of June. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** the share prices are set to 100 on the last close before the first and the third delay were announced. The split of the margin keeps the cost of sales of 2021 and only changes revenue to that of 2024, which gives 33.7% instead of the 32.7% that Intel reported. The margins without the longer useful life and without the charges move the amounts from Intel's annual report to the gross profit.

**Limits:** that split is arithmetic and doesn't show why sales fell, and Intel doesn't say how much of it is due to the delays. The estimate of $2.5 billion for the useful life was made at the start of 2023, and the effect on later years was not published. Wolfspeed's old shares were cancelled in September 2025 and their prices are not in the database, so the chart only has its statements. The largest fall in one day is based on daily prices from 1980.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit), [gross margin docs](/projects/financetoolkit/docs/ratios/gross-margin)). The Python button on each chart shows the code, and the MCP button has a question that returns the same prices and statements.

**Further reading:** Intel, "[Form 10-K for 2024](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-25-000009/intc-20241228.htm){:target="_blank"}", which gives the results of its factories as a separate business. Pinelopi Goldberg, Réka Juhász, Nathan Lane, Giulia Lo Forte and Jeff Thurk, "[Industrial Policy in the Global Semiconductor Sector](https://www.nber.org/papers/w32651){:target="_blank"}" (NBER, 2024), which measures how much governments have supported chip factories in different countries.

{% include ft-charts-script.html %}

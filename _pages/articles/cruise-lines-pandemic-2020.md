---
title: "Cruise Lines in the Pandemic: Carnival's Debt Tripled"
seo_title: "Cruise Lines in the Pandemic: Carnival and Royal Caribbean"
date: 2031-09-02 15:00:00 +0200
last_modified_at: 2032-04-27
permalink: /articles/cruise-lines-pandemic-2020
excerpt: "Carnival and Royal Caribbean sailed almost no passengers for more than a year after March 2020. Carnival's debt tripled to $36 billion and its share count nearly doubled, and at the end of 2025 its shares were still about 40% below their level before the pandemic."
description: "Carnival and Royal Caribbean in the Covid-19 pandemic: revenue, debt, new shares and share prices from 2019 to 2025, and Melco's Macau shutdown of 2022."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In March 2020 the cruise industry tied up its ships and waited. Every month at anchor cost money, and the money had to come from somewhere."
cover:
  image: /assets/images/articles/cruise-lines-pandemic-2020/cover.jpg
  alt: "Four cruise ships lie at anchor far out on a grey, still sea under a heavy, cloudy sky."
  credit: "Weymouth Bay Cruise Ships, Grey sky Morning, November 2020, photo by Andrew Bone, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Weymouth_Bay_Cruise_Ships,_Grey_sky_Morning_(50637570562).jpg"
  position: "50% 25%"
  creator: "Andrew Bone"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 3 February 2020 the Diamond Princess, a ship of Carnival's Princess Cruises, was held in quarantine in the port of Yokohama after a passenger who had left the ship in Hong Kong tested positive for the new coronavirus. Over the following weeks 712 of the 3,711 people on board were infected.[^mmwr] By the middle of March outbreaks had been found on other ships and the industry had stopped sailing from American ports. On 14 March the Centers for Disease Control and Prevention (CDC) ordered cruise ships not to take on any more passengers.[^nosail]

How did the two largest listed cruise companies, Carnival and Royal Caribbean, get through more than a year with almost no passengers? They borrowed, at high interest and against their ships, and they sold new shares. The two came out of it in very different shape. At the end of 2025 Royal Caribbean's shares had kept pace with the S&P 500 since the end of 2019, while Carnival's were still about 40% below their level before the pandemic. A cruise ship costs money whether it sails or not, and how a company pays for the months it can't sail decides what is left for its shareholders afterwards. I use the accounts of Carnival Corporation & plc and Royal Caribbean Group from 2019 to 2025 and their share prices from the end of 2019 to the end of 2025.

## For More Than a Year the Ships Earned Almost Nothing

A ship that doesn't sail still needs a crew to keep it running, fuel for its generators, insurance, repairs and a place to anchor. The companies sent most of their crews home and moved the ships into a few quiet bays, such as Weymouth Bay on the south coast of England, where several stayed for months. For more than a year almost nothing came in:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CCL", "RCL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2022-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

# revenue in billions of dollars per quarter
revenue = toolkit.get_income_statement().xs("Revenue", level=1).astype(float) / 1e9

yearly = Toolkit(["CCL", "RCL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = yearly.get_income_statement()

# yearly revenue and net income in billions of dollars, and the operating margin
yearly_revenue = income.xs("Revenue", level=1).astype(float) / 1e9
net_income = income.xs("Net Income", level=1).astype(float) / 1e9
operating_margin = income.xs("Operating Income", level=1).astype(float) / 1e9 / yearly_revenue
```
{% endcapture %}
{% include ft-chart.html id="crz-revenue" src="/assets/data/article-charts.json" label="Revenue of Carnival and Royal Caribbean in billions of US dollars, by quarter 2019 to 2022 and by year 2019 to 2025" code=code_revenue mcp="What was the quarterly revenue of Carnival (CCL) and Royal Caribbean (RCL) from 2019 to 2022, and their yearly revenue, operating income and net income from 2019 to 2025, from FinancialModelingPrep?" %}

**In 2021 the two companies together took in about a tenth of their revenue of 2019.** The ships started sailing from American ports again in the summer of 2021, under conditions the CDC had set for vaccination, testing and the number of passengers. Those conditions ended in January 2022.[^rcl] By the end of 2021 Royal Caribbean had most of its fleet back at sea, but with far fewer people on board, and the Omicron variant cancelled sailings again that winter. Over 2020, 2021 and 2022 the two lost about $39 billion between them, two thirds of it at Carnival.

## They Borrowed Against the Ships

Unlike the airlines, which [got payroll grants from Washington](/articles/airlines-pandemic-2020), the cruise lines had to find the money in the markets. On 1 April 2020, two weeks after the ships stopped, Carnival sold $4 billion of bonds with its ships as security at an interest rate of 11.5%, convertible bonds (loans that can be turned into shares) for another $1.75 billion and about $500 million of new shares at $8 each.[^ccl] A year earlier Carnival could borrow at a few percent, so the rate says quite clearly how close the lenders thought it was to running out of money. Royal Caribbean borrowed as well, and both kept borrowing for as long as the ships stayed in port:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CCL", "RCL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement()
income = toolkit.get_income_statement()

# billions of dollars at the end of each financial year
debt = balance.xs("Total Debt", level=1).astype(float) / 1e9
cash = balance.xs("Cash and Short Term Investments", level=1).astype(float) / 1e9
interest = income.xs("Interest Expense", level=1).astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="crz-debt" src="/assets/data/article-charts.json" label="Total debt of Carnival and Royal Caribbean in billions of US dollars, 2019 to 2025" code=code_debt mcp="What were the total debt, the cash and short-term investments and the interest expense of Carnival (CCL) and Royal Caribbean (RCL) in each financial year from 2019 to 2025, from FinancialModelingPrep?" %}

**By the end of 2022 Carnival owed about three times as much as in 2019, and Royal Caribbean about twice as much.** The new debt was also expensive. Carnival's yearly interest bill rose from about $200 million before the pandemic to about $2 billion in 2023, and that money was still going to the lenders when the ships were full again. A rescue paid for with debt keeps costing money after the business has recovered, because the interest takes a large part of what it earns.

## Carnival Also Paid With New Shares

Next to the bonds, both companies sold new shares in 2020 and 2021, often at prices far below where they had been before the pandemic. Carnival needed far more money than Royal Caribbean and sold far more of them:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CCL", "RCL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

shares = toolkit.get_income_statement().xs("Weighted Average Shares", level=1).astype(float)

# each company's average number of shares, 2019 = 100
shares = shares.div(shares[shares.columns[0]], axis=0) * 100
```
{% endcapture %}
{% include ft-chart.html id="crz-shares" src="/assets/data/article-charts.json" label="Average number of shares of Carnival and Royal Caribbean, 2019 = 100, 2019 to 2025" code=code_shares mcp="What was the weighted average number of shares of Carnival (CCL) and Royal Caribbean (RCL) in each financial year from 2019 to 2025, from FinancialModelingPrep?" %}

**By 2025 Carnival had almost twice as many shares as in 2019, and Royal Caribbean about 30% more.** For anyone who already owned the shares before the pandemic, this is a loss that stays when the ships fill up again. Every dollar Carnival earns afterwards is split over almost twice as many shares, so its total profit has to be about twice as high as in 2019 before an old shareholder earns the same per share.

## The Passengers Came Back Before Carnival's Shares Did

Both share prices fell by about four fifths in the first weeks of the pandemic, and recovered a good part of that by the middle of 2021, when vaccines arrived and the first ships sailed again. After that they went separate ways. In 2022 interest rates rose quickly, which made a large pile of debt more expensive to carry and to replace with new loans. Although its ships were sailing again, Carnival's shares fell even lower than in 2020:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CCL", "RCL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-12-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["CCL", "RCL", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# all three set to 100 at their close on 31 December 2019
rebased = close.loc["2019-12-31":].dropna()
rebased = rebased / rebased.iloc[0] * 100
to_2022 = rebased.loc[:"2022-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="crz-price" src="/assets/data/article-charts.json" label="Share prices of Carnival and Royal Caribbean against the S&P 500, 31 December 2019 = 100, 2020 to 2022 and 2020 to 2025" code=code_price mcp="What were the closing prices of Carnival (CCL), Royal Caribbean (RCL) and the S&P 500 (^GSPC) on 31 December 2019, 10 October 2022 and at the end of each year from 2020 to 2025, from FinancialModelingPrep?" %}

**On 10 October 2022 Carnival's shares were worth about an eighth of their price at the end of 2019.** By then the ships had been sailing for more than a year, but the company still lost money, owed almost $36 billion and had to pay it back or replace it with new loans at the new, higher rates. Royal Caribbean's low had come in March 2020, and by the end of 2023 its shares were almost back at their level before the pandemic.

In 2025 both companies took in more than ever before. At the end of that year Royal Caribbean's shares were about twice as high as at the end of 2019, in line with the S&P 500. Carnival's were still about 40% lower, with almost twice as many shares and about two and a half times the debt of 2019. My reading is that the extra shares and the cost of the debt explain much of that gap, although the data shows the timing and not the cause.

Royal Caribbean also turned more of each dollar of revenue into profit than before the pandemic. Its operating margin, the part of revenue left after running the ships, was 27% in 2025, against 19% in 2019, while Carnival's margin was about where it had been.

## Then and Now: Macau's Casinos Waited Another Year

When the cruise ships were sailing again, Macau's casinos were still almost empty. China kept its zero-Covid policy, which aimed to stamp out every outbreak, through 2022. Most of Macau's business comes from visitors from mainland China, and quarantine rules kept most of them at home. In July 2022 an outbreak led the Macau government to close almost every business in the city, the casinos included, for 12 days. Travel rules were only dropped at the start of 2023.[^melco] Melco Resorts, which earns most of its money in Macau, took in about a sixth as much in the third quarter of 2022 as in the same quarter of 2019. By the end of 2022 it owed about 80% more than at the end of 2019. Its shares turned before its casinos did:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MLCO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-12-01", end_date="2023-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["MLCO", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 31 December 2021
rebased = close.loc["2021-12-31":].dropna()
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="crz-then-now" src="/assets/data/article-charts.json" label="Share price of Melco Resorts against the S&P 500, 31 December 2021 = 100, 2022 to 2023" code=code_then_now mcp="What were the closing prices of Melco Resorts (MLCO) and the S&P 500 (^GSPC) on 31 December 2021, 11 July 2022, 31 October 2022, 30 December 2022 and 29 December 2023, and Melco's quarterly revenue from 2019 to 2023, from FinancialModelingPrep?" %}

**Melco's shares doubled in the last two months of 2022, before the travel rules were dropped, and ended 2023 about 13% below their level at the end of 2021.** Investors bought into the reopening early, and over 2023 the price came down again while the revenue was still recovering. Melco did not sell new shares, but by the end of 2023 it still owed more than half as much again as before the pandemic, and its revenue in 2023 was about two thirds of what it had been in 2019.

When a business with large fixed costs loses its revenue overnight, what I would look at first is how many months its cash lasts, at what interest rate it can borrow, and how much of the gap it has to fill by selling shares at a low price. In each of these cases the revenue came back, and what the shareholders kept depended on how the months without it were paid for.

[^mmwr]: [Moriarty and others, "Public Health Responses to COVID-19 Outbreaks on Cruise Ships, Worldwide, February to March 2020", CDC Morbidity and Mortality Weekly Report, 27 March 2020](https://www.cdc.gov/mmwr/volumes/69/wr/mm6912e3.htm){:target="_blank"}
[^nosail]: [Centers for Disease Control and Prevention, "No Sail Order and Suspension of Further Embarkation", Federal Register, 24 March 2020](https://www.federalregister.gov/documents/2020/03/24/2020-06166/no-sail-order-and-suspension-of-further-embarkation){:target="_blank"}
[^rcl]: [Royal Caribbean Group, Annual report on Form 10-K for 2021](https://www.sec.gov/Archives/edgar/data/884887/000088488722000008/rcl-20211231.htm){:target="_blank"}
[^ccl]: [Carnival Corporation & plc, pricing of the secured notes, convertible notes and common stock, 1 April 2020](https://www.sec.gov/Archives/edgar/data/815097/000095014220000972/eh2000564_ex9902.htm){:target="_blank"}
[^melco]: [Melco Resorts & Entertainment, Annual report on Form 20-F for 2022](https://www.sec.gov/Archives/edgar/data/1381640/000119312523086859/d396630d20f.htm){:target="_blank"}

### Data and method

**Source:** the quarterly and yearly accounts of Carnival Corporation & plc (CCL) and Royal Caribbean Group (RCL) for 2019 to 2025, and the daily closing prices of the two and of the S&P 500 (^GSPC) from 31 December 2019 to 31 December 2025, are from FinancialModelingPrep, as are Melco Resorts & Entertainment's (MLCO) accounts for 2019 to 2023 and its prices from 31 December 2021 to 29 December 2023. The Diamond Princess figures, the No Sail Order, the restart, Carnival's financing of April 2020 and Macau's closures follow the sources above.

**How the series is built:** Carnival's financial year ends on 30 November and Royal Caribbean's on 31 December, so Carnival's 2020 runs from December 2019 to November 2020 and its quarters are a month ahead of Royal Caribbean's. Debt is total debt including leases, at the end of each financial year. Shares are the average number in issue during each year; Carnival's count covers Carnival Corporation and Carnival plc together. Royal Caribbean reported negative revenue of $34 million in the third quarter of 2020, when adjustments to earlier bookings outweighed what came in.

**What I did to it:** the two companies' revenue together was $31.8 billion in 2019, $7.8 billion in 2020, $3.4 billion in 2021 and $44.6 billion in 2025. Their net losses for 2020 to 2022 were $25.8 billion at Carnival and $13.2 billion at Royal Caribbean. Carnival's debt was $11.5 billion at the end of its 2019 year, $35.9 billion at the end of 2022 and $28.0 billion at the end of 2025; Royal Caribbean's $11.7 billion, $24.0 billion and $22.6 billion. Carnival's interest expense was $0.21 billion in 2019 and $2.07 billion in 2023. Share counts are set to 100 in 2019: 190 at Carnival and 129 at Royal Caribbean in 2025. The share prices are set to 100 at the close of 31 December 2019 ($50.83 for Carnival, $133.51 for Royal Caribbean and 3,230.78 for the S&P 500); Carnival stood at 12.6 on 10 October 2022 and the three at 60, 209 and 212 on 31 December 2025. Melco is set to 100 at its close of 31 December 2021 ($10.18): it stood at 54 on 31 October 2022, 113 on 30 December 2022 and 87 on 29 December 2023, against 100 for the S&P 500. Its revenue was $1.44 billion in the third quarter of 2019 and $0.24 billion in the third quarter of 2022, and its total debt $4.8 billion at the end of 2019, $8.7 billion at the end of 2022 and $7.8 billion at the end of 2023. The long price tab shows the last close of each week.

**Limits:** the two companies are not the whole industry: Norwegian Cruise Line Holdings went through the same years and is left out, and so are the cruise lines that are not listed, such as MSC. Debt in these figures includes leases, and the companies' own figures may differ slightly. Prices are without dividends. A share price moves with the market and with interest rates as much as with the company, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Carnival Corporation & plc's [Annual report on Form 10-K for 2020](https://www.sec.gov/Archives/edgar/data/815097/000081509721000027/ccl-20201130.htm){:target="_blank"}, on how it raised money while the ships stayed in port, and Royal Caribbean Group's [results for the third quarter of 2020](https://www.sec.gov/Archives/edgar/data/884887/000088488720000043/a2020q3earningsrelease.htm){:target="_blank"}, on what a fleet costs when it is laid up and how many guests asked for their money back.

{% include ft-charts-script.html %}

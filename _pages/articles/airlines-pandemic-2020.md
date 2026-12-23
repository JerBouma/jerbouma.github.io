---
title: "Airlines in the 2020 Pandemic: Two Thirds of Revenue Gone"
seo_title: "Airlines in the 2020 Pandemic: Revenue, Debt and Shares"
date: 2031-08-12 15:00:00 +0200
last_modified_at: 2032-04-06
permalink: /articles/airlines-pandemic-2020
excerpt: "In 2020 American, Delta and United took in almost two thirds less than in 2019. They got through on government grants, about $49 billion of extra debt and new shares, and by 2025 only Delta's and United's shares were back above their level of before the pandemic."
description: "US airlines in the Covid-19 pandemic: revenue, cash, debt, new shares and share prices of American, Delta and United from 2019 to 2025, and Boeing's 2024 share sale."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the spring of 2020 the large American airlines kept paying for planes, staff and debt while almost nobody bought a ticket. Someone had to pay for the months in between."
cover:
  image: /assets/images/articles/airlines-pandemic-2020/cover.jpg
  alt: "Seen from above through broken cloud, rows of white airliners stand parked wingtip to wingtip on a desert airfield."
  credit: "Parked planes at Southern California Logistics Airport, March 2020, photo by Doc Searls, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Parked_planes_at_Southern_California_Logistics_Airport.jpg"
  position: "50% 60%"
  creator: "Doc Searls"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 14 April 2020 the Transportation Security Administration screened about 113,000 people at American airports. On the same date a year earlier it had been about 2.4 million.[^tsa] Countries had closed their borders, offices had sent their staff home, and the airlines flew mostly empty planes on the routes they kept. The rest of their fleets stood parked on runways and on desert airfields in California and Arizona, where dry air keeps a stored plane from corroding.

How did the three largest US airlines get through a year in which their revenue fell by almost two thirds? They kept going on government grants, on far more debt and, at American and United, on new shares, and none of them went bankrupt. Whenever the revenue of a business with high fixed costs (costs that carry on whether it sells anything or not) stops, someone has to pay for the gap, and who pays decides what is left for the shareholders afterwards. The figures are the quarterly and yearly accounts of American Airlines Group, Delta Air Lines and United Airlines Holdings from 2019 to 2025, and their share prices from the end of 2019 to the end of 2025.

## In One Quarter Revenue Fell by Almost Nine Tenths

Airline shares had already crashed in March, along with the rest of the market, which is the subject of [a separate article on the stock market crash of 2020](/articles/covid-stock-market-crash-2020). The accounts showed the damage a few weeks later, once the lockdowns had emptied the planes for a full quarter:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAL", "DAL", "UAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2021-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

revenue = toolkit.get_income_statement().xs("Revenue", level=1).astype(float) / 1e9

# billions of dollars per quarter, and the three added together
total = revenue.sum()
second_quarter = total["2020Q2"] / total["2019Q2"]

yearly = Toolkit(["AAL", "DAL", "UAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = yearly.get_income_statement()

# yearly revenue in billions of dollars, and the operating margin of the three together
yearly_revenue = income.xs("Revenue", level=1).astype(float) / 1e9
operating_income = income.xs("Operating Income", level=1).astype(float) / 1e9
operating_margin = operating_income.sum() / yearly_revenue.sum()
```
{% endcapture %}
{% include ft-chart.html id="apd-revenue" src="/assets/data/article-charts.json" label="Revenue of American, Delta and United in billions of US dollars, by quarter 2019 to 2021 and by year 2019 to 2025" code=code_revenue mcp="What was the quarterly revenue of American Airlines (AAL), Delta Air Lines (DAL) and United Airlines (UAL) from the first quarter of 2019 to the fourth quarter of 2021, and their yearly revenue and operating income from 2019 to 2025, from FinancialModelingPrep?" %}

**In the second quarter of 2020 the three airlines together took in about an eighth of what they had a year earlier.** Most of their costs did not shrink with it. The planes still had to be paid for or leased, the debt still carried interest, and the staff stayed on the payroll, partly because the government made that a condition of its help. The recovery was slow as well. Holiday travel within the United States came back in 2021, but business trips and long flights abroad, which pay the highest fares, came back last. At the end of 2021 quarterly revenue was still about a fifth below the level of 2019.

## Washington Paid the Wages, Lenders Paid the Rest

Congress stepped in first. The CARES Act of 27 March 2020 set up a Payroll Support Program, and Treasury gave passenger airlines grants to keep paying their staff, in three rounds from the spring of 2020 to the spring of 2021.[^psp] In return the airlines could not lay off staff or cut pay until the autumn, could not buy back shares or pay dividends, and had to give Treasury warrants, which are rights to buy their shares later at a set price. American, Delta and United booked about $25 billion of these grants over 2020 and 2021 as a reduction of their costs. Even with that money they lost about $29 billion on their operations over the two years.[^grants]

Next to the grants, they borrowed. They sold bonds, took loans against planes and, for the first time, pledged their frequent flyer programmes, which lenders valued more than the planes. United went first in the summer of 2020, [pledging MileagePlus](/articles/ford-2006-loan), Delta followed with SkyMiles in September 2020, and American with AAdvantage in March 2021, each for several billion dollars.[^skymiles] [^aadvantage] They held on to most of the money as cash, in case the planes stayed empty for longer:

{% capture code_cash_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAL", "DAL", "UAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement()

# billions of dollars at the end of each year, the three airlines added together
cash = balance.xs("Cash and Short Term Investments", level=1).astype(float).sum() / 1e9
debt = balance.xs("Total Debt", level=1).astype(float).sum() / 1e9
```
{% endcapture %}
{% include ft-chart.html id="apd-cash-debt" src="/assets/data/article-charts.json" label="Cash and debt of American, Delta and United together in billions of US dollars, 2019 to 2025" code=code_cash_debt mcp="What were the cash and short-term investments and the total debt of American Airlines (AAL), Delta Air Lines (DAL) and United Airlines (UAL) at the end of each year from 2019 to 2025, from FinancialModelingPrep?" %}

**By the end of 2021 the three owed about $49 billion more than two years earlier.** They kept so much of the borrowed money as cash because an airline that loses money every day is safe for as long as its cash lasts, and in 2020 nobody knew how long that would be. After 9/11 the weakest large airlines ran out of money and [went bankrupt one after the other](/articles/airlines-after-9-11). This time the bond market and the government were open to them, and none of the three had to go bankrupt.

## Shareholders Paid With New Shares

There was a third way to raise money, which was to sell new shares, and here the three airlines went different ways. American sold new shares in 2020, including about $1 billion worth in June 2020 at $13.50 each, less than half their price at the start of the year.[^aalshares] United's share count rose too, though less than American's. Delta, which entered the crisis with the least debt of the three, hardly sold any:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAL", "DAL", "UAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

shares = toolkit.get_income_statement().xs("Weighted Average Shares", level=1).astype(float)

# each airline's average number of shares, 2019 = 100
shares = shares.div(shares[shares.columns[0]], axis=0) * 100
```
{% endcapture %}
{% include ft-chart.html id="apd-shares" src="/assets/data/article-charts.json" label="Average number of shares of American, Delta and United, 2019 = 100, 2019 to 2025" code=code_shares mcp="What was the weighted average number of shares of American Airlines (AAL), Delta Air Lines (DAL) and United Airlines (UAL) in each year from 2019 to 2025, from FinancialModelingPrep?" %}

**By 2021 American had about 45% more shares than in 2019, and United about 30% more.** For the existing owners that is a lasting cost, because every dollar the airline earns later is split over more shares. Shares sold at the bottom are the most expensive way to raise money, because the company has to give away a larger part of itself for each dollar. American went into the crisis with the largest debts of the three, so it had the least choice.

## The Revenue Came Back, the Share Prices Lagged the Market

The share prices turned well before the accounts did. The shares hit their low in the middle of May 2020 and recovered much of the loss within a year, as vaccines came closer and people started to book holidays again:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAL", "DAL", "UAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-12-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["AAL", "DAL", "UAL", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# all four set to 100 at their close on 31 December 2019
rebased = close.loc["2019-12-31":].dropna()
rebased = rebased / rebased.iloc[0] * 100
to_2021 = rebased.loc[:"2021-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="apd-price" src="/assets/data/article-charts.json" label="Share prices of American, Delta and United against the S&P 500, 31 December 2019 = 100, 2020 to 2021 and 2020 to 2025" code=code_price mcp="What were the closing prices of American Airlines (AAL), Delta Air Lines (DAL), United Airlines (UAL) and the S&P 500 (^GSPC) on 31 December 2019, 15 May 2020 and at the end of each year from 2020 to 2025, from FinancialModelingPrep?" %}

**At the end of 2025 American's shares were worth about half as much as at the end of 2019, while the S&P 500 had more than doubled.** Delta's and United's shares were about a fifth and a quarter higher. In 2025 the three together took in about 30% more than in 2019 but kept less of each dollar of revenue as operating profit, and their debt was still about a quarter higher than at the end of 2019. My reading is that the extra debt and, at American, the extra shares explain much of the gap with the market, but the data shows the timing, not the cause. Fuel prices, wages and the market's view of airlines in general moved the shares as well.

## Then and Now: Boeing Sold Shares to Keep Going

In 2024 Boeing, the plane maker, had a different problem with the same ending. In January a door panel blew out of a 737 MAX of Alaska Airlines during a flight, and the Federal Aviation Administration said it would not let Boeing build more than 38 of them a month until its quality was in order. In September its machinists in the Seattle area went on strike, and Boeing stopped building most of its commercial planes until they voted for a new contract on 4 November.[^strike]

Boeing was already carrying more than $50 billion of debt and was at risk of losing its investment-grade credit rating (the mark of a fairly safe borrower), which would have made every new loan more expensive. On 28 October it sold new shares and preferred shares that convert into shares, for about $24 billion in total.[^boeing] The shares had lost about two fifths of their value by then, and they kept falling for a while after the sale:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-12-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["BA", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 29 December 2023, the last trading day of 2023
rebased = close.loc["2023-12-29":].dropna()
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="apd-then-now" src="/assets/data/article-charts.json" label="Share price of Boeing against the S&P 500, 29 December 2023 = 100, to 31 December 2025" code=code_then_now mcp="What were the closing prices of Boeing (BA) and the S&P 500 (^GSPC) on 29 December 2023, 28 October 2024, 31 December 2024 and 31 December 2025, and Boeing's weighted average number of shares in each quarter from 2024 to 2025, from FinancialModelingPrep?" %}

**At the end of 2025 Boeing's shares were about 17% below their level at the end of 2023, while the S&P 500 was more than 40% higher.** The sale left Boeing with about a fifth more shares than before. As at American, every future dollar of profit is now split over that larger number.

In both cases the business kept its customers and its revenue came back, and the shareholders paid for the time in between. When revenue stops at a company with large fixed costs, I would first look at how many months its cash lasts at the rate it is losing money, and at how much debt it already has. Together they show whether the next dollar it raises can be borrowed or has to come from new shares. In 2020 Delta could borrow, while American had to do both.

[^tsa]: [Transportation Security Administration, TSA checkpoint travel numbers for 2020](https://www.tsa.gov/travel/passenger-volumes/2020){:target="_blank"} and [for 2019](https://www.tsa.gov/travel/passenger-volumes/2019){:target="_blank"}
[^psp]: [US Department of the Treasury, Payroll Support Program payments](https://home.treasury.gov/policy-issues/coronavirus/assisting-american-industry/payroll-support-program-payments){:target="_blank"} and [extension payments](https://home.treasury.gov/policy-issues/coronavirus/assisting-american-industry/payroll-support-program-extension-payments){:target="_blank"}
[^grants]: Annual reports on Form 10-K for 2021 of [Delta Air Lines](https://www.sec.gov/Archives/edgar/data/27904/000002790422000003/dal-20211231.htm){:target="_blank"}, [United Airlines Holdings](https://www.sec.gov/Archives/edgar/data/100517/000010051722000009/ual-20211231.htm){:target="_blank"} and [American Airlines Group](https://www.sec.gov/Archives/edgar/data/6201/000000620122000026/aal-20211231.htm){:target="_blank"}
[^skymiles]: [Delta Air Lines, "Delta Air Lines Announces Upsize of SkyMiles Financing to $9 Billion", 17 September 2020](https://www.sec.gov/Archives/edgar/data/27904/000168316820003165/delta_ex9901.htm){:target="_blank"}
[^aadvantage]: [American Airlines Group, "American Airlines Announces Upsize of AAdvantage Financing to $10.0 Billion", 10 March 2021](https://www.sec.gov/Archives/edgar/data/6201/000000620121000024/aex991securednotespricingp.htm){:target="_blank"}
[^aalshares]: [American Airlines Group, pricing of offerings of common stock and convertible notes, 23 June 2020](https://www.sec.gov/Archives/edgar/data/6201/000119312520176149/d949741dex991.htm){:target="_blank"}
[^strike]: [Boeing, Annual report on Form 10-K for 2024](https://www.sec.gov/Archives/edgar/data/12927/000001292725000015/ba-20241231.htm){:target="_blank"}
[^boeing]: [Boeing, "Boeing Announces Pricing of Upsized Concurrent Offerings of Common Stock and Depositary Shares", 28 October 2024](https://www.sec.gov/Archives/edgar/data/12927/000119312524247611/d709270dex992.htm){:target="_blank"}

### Data and method

**Source:** the quarterly and yearly accounts of American Airlines Group (AAL), Delta Air Lines (DAL) and United Airlines Holdings (UAL) for 2019 to 2025, and the daily closing prices of the three and of the S&P 500 (^GSPC) from 31 December 2019 to 31 December 2025, are from FinancialModelingPrep, as are Boeing's (BA) prices from 29 December 2023 to 31 December 2025 and its quarterly share count. The checkpoint numbers, the government support, the loyalty loans, the share sales and the Boeing strike follow the sources above.

**How the series is built:** the accounts are in US dollars by calendar quarter and year. Operating income includes the payroll grants, which the airlines booked as a reduction of their costs: $3.9 billion in 2020 and $4.5 billion in 2021 at Delta, $3.5 billion and $4.0 billion at United, and $4.2 billion and $4.7 billion at American, about $11.6 billion and $13.2 billion for the three. Cash is cash, cash equivalents and short-term investments, and debt is total debt including leases. Shares are the average number in issue during each year.

**What I did to it:** I added the revenue, operating income, cash and debt of the three airlines together. Their revenue was $136.0 billion in 2019, $49.8 billion in 2020 (63% less) and $177.1 billion in 2025, and their operating income $14.0 billion, -$29.3 billion, -$0.2 billion in 2021 and $12.0 billion in 2025, margins of 10.3% in 2019 and 6.8% in 2025. In the second quarter of 2020 they took in $4.6 billion, against $35.9 billion a year earlier. The share counts are set to 100 in 2019 and the share prices to 100 at the close of 31 December 2019 ($28.68 for American, $58.48 for Delta, $88.09 for United and 3,230.78 for the S&P 500). On 15 May 2020 they stood at 32, 33 and 23 and on 31 December 2025 at 54, 119, 127 and 212. Boeing is set to 100 at its close of 29 December 2023 ($260.66) and stood at 83 on 31 December 2025, against 143 for the S&P 500, and its lowest close was 52, on 4 April 2025. The long price tab shows the last close of each week.

**Limits:** the three airlines are not the whole industry: Southwest, Alaska and the low-cost airlines are left out, and so are the cargo carriers, whose business grew in the pandemic. The grants make the operating income of 2020 and 2021 look better than the flying itself was. Prices are without dividends. A share price moves with the market as much as with the company, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the US Government Accountability Office (2021), "[COVID-19 Pandemic: Observations on the Ongoing Recovery of the Aviation Industry](https://www.gao.gov/products/gao-22-104429){:target="_blank"}" (GAO-22-104429), on how the pandemic hit airlines and how they responded, and the same office (2024), "[Commercial Aviation: Key Lessons from COVID-19 Preparedness and Emergency Financial Assistance to the Industry](https://www.gao.gov/products/gao-24-106754){:target="_blank"}" (GAO-24-106754), on the payroll support, the loans and what they taught.

{% include ft-charts-script.html %}

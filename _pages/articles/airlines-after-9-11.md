---
title: "Airlines After 9/11: Southwest Kept Earning, Its Rivals Went Bust"
seo_title: "Airlines After 9/11: Southwest, the Losses and the Bankruptcies"
date: 2031-07-01 15:00:00 +0200
last_modified_at: 2032-02-24
permalink: /articles/airlines-after-9-11
excerpt: "After 11 September 2001 American, United and Delta lost about $25 billion on their flying in five years, and United, Delta and US Airways went bankrupt. Southwest made an operating profit in every one of those years."
description: "US airlines after 9/11: revenue, operating margins and equity of Southwest, American, United and Delta from 2000 to 2006, the bankruptcies and the share price, to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For two days after the attacks no passenger plane flew in American airspace. When they flew again, fewer people wanted a seat, and the airlines found out which of them could live with that."
cover:
  image: /assets/images/articles/airlines-after-9-11/cover.jpg
  alt: "Long queues of travellers wind through the security checkpoint under the white tent roof of Denver International Airport, with an American flag hanging in front of the glass wall."
  credit: "Airport security lines at Denver International Airport, photo by Kitt Hodsden, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Airport_security_lines.jpg"
  position: "50% 55%"
  creator: "Kitt Hodsden"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the morning of 11 September 2001 the Federal Aviation Administration ordered every plane over the United States to land at the nearest airport. Civil flights only started again two days later, and the stock market stayed closed until the following Monday. Within a week American and United had each announced about 20,000 job cuts, and analysts expected the industry to lose as many as 100,000.[^layoffs] Southwest Airlines, the low-fare carrier from Dallas, said it would not lay anyone off, as it had never done in its 30 years.

Which airlines could carry on when far fewer people wanted to fly? The big network carriers, which fly passengers through central hubs to destinations around the world, struggled badly: American, United and Delta lost money on their flying for five years in a row, and United and Delta ended up in bankruptcy. Southwest earned an operating profit in each of those years. The story shows how much the cost of a seat and the strength of the balance sheet decide who survives a shock that hits every company in an industry at once. The figures are the yearly accounts of Southwest and of the parent companies of American, United and Delta from 2000 to 2006, and Southwest's share price from the day before the attacks to the end of 2025.

## A Fifth of the Big Airlines' Revenue Disappeared

People stopped flying for weeks after the attacks, and when they came back they found long queues at new security checks and fewer flights to choose from. Business travellers, who paid the highest fares, held back the longest, while the economy was already in a recession that had started in the spring. Airline shares fell hard as soon as the stock market reopened. There is more on those weeks in [a separate article on the stock market after 9/11](/articles/stock-market-after-9-11).

What followed lasted much longer than the fall in the shares. The large airlines saw their revenue fall for two years, while Southwest's hardly moved:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LUV", "AAL", "UAL", "DAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2006-12-31", enforce_source="FinancialModelingPrep")

revenue = toolkit.get_income_statement().xs("Revenue", level=1).astype(float)
revenue.columns = revenue.columns.astype(str)

# Southwest, and American, United and Delta added together, both 2000 = 100
southwest = revenue.loc["LUV"] / revenue.loc["LUV", "2000"] * 100
majors = revenue.loc[["AAL", "UAL", "DAL"]].sum()
majors = majors / majors["2000"] * 100
```
{% endcapture %}
{% include ft-chart.html id="a911-revenue" src="/assets/data/article-charts.json" label="Revenue of Southwest and of American, United and Delta, 2000 to 2006, 2000 = 100" code=code_revenue mcp="What was the yearly revenue of Southwest Airlines (LUV), American Airlines (AAL), United Airlines (UAL) and Delta Air Lines (DAL) from 2000 to 2006, from FinancialModelingPrep?" %}

**In 2002 American, United and Delta together took in about a fifth less than in 2000.** Southwest's revenue was about the same as before the attacks, and from 2003 it grew quickly again. The difference was in what they sold. The large airlines lived on long-haul and business fares through their hubs, the trips that were cut first. Southwest flew short routes between cities at low fares, which became more attractive to travellers who had started to look at the price. It also had room to add flights where its rivals pulled back.

## Five Years of Losses at the Big Three

Operating margin is what an airline keeps from each dollar of tickets after paying for fuel, staff, planes and airports, before interest and tax. It shows whether the flying itself pays. For the large airlines it stopped paying at once:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LUV", "AAL", "UAL", "DAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
revenue = income.xs("Revenue", level=1).astype(float)
operating = income.xs("Operating Income", level=1).astype(float)
revenue.columns = revenue.columns.astype(str)
operating.columns = operating.columns.astype(str)

# operating income as a share of revenue, for Southwest and for the three larger airlines together
majors = ["AAL", "UAL", "DAL"]
southwest_margin = operating.loc["LUV"] / revenue.loc["LUV"]
majors_margin = operating.loc[majors].sum() / revenue.loc[majors].sum()
```
{% endcapture %}
{% include ft-chart.html id="a911-margin" src="/assets/data/article-charts.json" label="Operating margin of Southwest and of American, United and Delta, 2000 to 2006 and 2000 to 2025" code=code_margin mcp="What was the operating margin of Southwest Airlines (LUV), American Airlines (AAL), United Airlines (UAL) and Delta Air Lines (DAL) in each year from 2000 to 2025, from FinancialModelingPrep?" %}

**From 2001 to 2005 American, United and Delta lost about $25 billion on their flying, before interest.** Their costs were built for the fares of 2000: union wages negotiated in the good years, pension promises, and large fleets of planes that flew half empty or stood parked. Fuel became more expensive from 2003 as well. Southwest's margin fell by more than half from 2000 to 2002, but it stayed above zero every year, even without the federal grants that Congress gave all airlines after the attacks, which Southwest did not count as operating income.[^grants]

The low cost of a Southwest seat had been built over decades. It flew one type of plane, the Boeing 737, which kept training and maintenance simple, it used smaller airports, and its planes spent less time on the ground between flights. It also entered the crisis with little debt, which let it borrow more, and its cash roughly quadrupled during 2001. At the end of 2002 its shares were worth more than those of all the other large US airlines together, as it pointed out to its own shareholders.[^proxy]

## Bankruptcy Became the Way to Cut Costs

Shareholders' equity is what the books say is left for the owners after all debts. Year after year of losses ate it away at the three larger airlines, while Southwest's kept growing:

{% capture code_equity %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LUV", "AAL", "UAL", "DAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2004-12-31", enforce_source="FinancialModelingPrep")

equity = toolkit.get_balance_sheet_statement().xs("Total Equity", level=1).astype(float)
equity.columns = equity.columns.astype(str)

# billions of dollars at the end of each year, Southwest and the three larger airlines together
southwest = equity.loc["LUV"] / 1e9
majors = equity.loc[["AAL", "UAL", "DAL"]].sum() / 1e9
```
{% endcapture %}
{% include ft-chart.html id="a911-equity" src="/assets/data/article-charts.json" label="Shareholders' equity of Southwest and of American, United and Delta in billions of dollars, 2000 to 2004" code=code_equity mcp="What was the total equity of Southwest Airlines (LUV), American Airlines (AAL), United Airlines (UAL) and Delta Air Lines (DAL) at the end of each year from 2000 to 2004, from FinancialModelingPrep?" %}

**At the end of 2004 the three larger airlines together owed about $14 billion more than their assets were worth on their books.** Four years earlier their equity had been about $18 billion. US Airways was the first to file, in August 2002, for Chapter 11, the form of American bankruptcy that lets a company keep operating while it reorganises.[^usair] United followed in December 2002, after the government refused to guarantee a loan for it, and stayed in bankruptcy for more than three years. Delta and Northwest filed on the same day in September 2005, after Hurricane Katrina had knocked out refineries and pushed the price of jet fuel up again.[^delta] American came closest to the edge in 2003, won pay cuts from its unions under that threat, and held out until 2011.

Bankruptcy let the airlines do what they could not do outside it: tear up contracts with unions, lessors and suppliers, and hand back planes. United went furthest. In 2005 its pension plans were taken over by the Pension Benefit Guaranty Corporation, the federal agency that insures company pensions, with $9.8 billion less in them than they had promised to pay.[^pbgc] Its retired staff lost part of their pensions, and the shareholders of the old United and Delta lost everything.

## The Market Saw It, and Then Priced It In

Investors were quick to see which airline would get through. Southwest's shares dropped by about a quarter when the market reopened, then recovered and ended 2001 above their price of the day before the attacks. Over the four years after that, they fell behind the market:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LUV"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-09-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["LUV", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 10 September 2001, the day before the attacks
rebased = close.loc["2001-09-10":].dropna()
rebased = rebased / rebased.iloc[0] * 100
to_2005 = rebased.loc[:"2005-12-30"]
```
{% endcapture %}
{% include ft-chart.html id="a911-price" src="/assets/data/article-charts.json" label="Share price of Southwest Airlines against the S&P 500, 10 September 2001 = 100, 2001 to 2005 and 2001 to 2025" code=code_price mcp="What were the closing prices of Southwest Airlines (LUV) and the S&P 500 (^GSPC) on 10 September 2001, 17 September 2001 and at the end of each year from 2001 to 2025, from FinancialModelingPrep?" %}

**At the end of 2005 Southwest's shares were about 4% below their price of the day before the attacks, while the S&P 500 was about 14% above it.** The company had come through the worst years the industry had seen with a profit in every one of them, and its revenue was about a third higher than in 2000. My reading is that investors had already expected this by the end of 2001, when the shares were back above where they had been before the attacks, so getting through the crisis did not make them beat the market afterwards. The data shows the timing, not the cause.

The advantage did not last. In 2025 Southwest's operating margin was about 1.5%, against about 7% for the three larger airlines, which had merged into fewer and bigger groups after their bankruptcies (Delta with Northwest, United with Continental, American with US Airways). Over the whole period since the day before the attacks, its shares fell far behind the S&P 500.

## Then and Now: Thomas Cook and Jet2

Something similar happened to British package holidays in 2019. Thomas Cook, the oldest travel company in the world, had carried large debts for years, and a hot summer in 2018 and the uncertainty about Brexit kept British families at home. When a rescue deal fell through, it went into liquidation on 23 September 2019, and the government started the largest peacetime repatriation in British history to fly home more than 150,000 of its customers.[^cook]

Jet2, a smaller holiday airline and tour operator from Leeds, was profitable and had plenty of cash. Within weeks it added hundreds of thousands of seats from Manchester and Birmingham, where Thomas Cook had flown.[^jet2] The shares of its owner, then called Dart Group, moved with it:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JET2.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-09-01", end_date="2020-02-21", benchmark_ticker="^FTSE", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["JET2.L", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 20 September 2019, the last trading day before Thomas Cook collapsed
rebased = close.loc["2019-09-20":].dropna()
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="a911-then-now" src="/assets/data/article-charts.json" label="Share price of Jet2 against the FTSE 100, 20 September 2019 = 100, to 21 February 2020" code=code_then_now mcp="What were the closing prices of Jet2 (JET2.L) and the FTSE 100 (^FTSE) on 20 and 23 September 2019, 31 December 2019 and 21 February 2020, from FinancialModelingPrep?" %}

**By 21 February 2020 the shares had more than doubled since the last trading day before Thomas Cook collapsed, while the FTSE 100 was about where it had started.** A few weeks later the pandemic grounded every holiday airline.

In both cases the shock hit every company in the industry, and it finished off those whose costs and debts only worked in good years. When a shock like that comes, I would first look at how far revenue can fall before the operating margin drops below zero. Then I would look at how much cash there is, compared with the debt, to get through the time the margin stays there. In the autumn of 2001 Southwest's answers were different from those of every one of its larger rivals.

[^layoffs]: [PBS NewsHour, "American, United Airlines Each Lay Off at Least 20,000 Employees", 19 September 2001](https://www.pbs.org/newshour/economy/business-july-dec01-airlines_09-19){:target="_blank"}
[^grants]: [Southwest Airlines, Annual report on Form 10-K for 2001](https://www.sec.gov/Archives/edgar/data/0000092380/000095013402000776/d93658e10-k.txt){:target="_blank"} and [for 2003](https://www.sec.gov/Archives/edgar/data/0000092380/000095013404000842/d11818e10vk.htm){:target="_blank"}
[^proxy]: [Southwest Airlines, letter to shareholders in the 2003 proxy statement, 20 January 2003](https://investors.southwest.com/sec-filings/all-sec-filings/content/0000950134-03-005714/d04103ddef14a.txt){:target="_blank"}
[^usair]: [US Airways Group, quarterly report on Form 10-Q for the third quarter of 2002](https://www.sec.gov/Archives/edgar/data/714560/000071456002000004/sept0210q.htm){:target="_blank"}
[^delta]: [PBS NewsHour, "Delta, Northwest File for Bankruptcy Protection", 14 September 2005](https://www.pbs.org/newshour/nation/transportation-july-dec05-airlines_09-14){:target="_blank"}
[^pbgc]: [US Government Accountability Office, "Commercial Aviation: Preliminary Observations on Legacy Airlines' Financial Condition, Bankruptcy, and Pension Issues" (GAO-05-835T), 22 June 2005](https://www.gao.gov/assets/a111824.html){:target="_blank"}
[^cook]: [UK Government, "Government and UK CAA launches largest repatriation in peacetime history after collapse of Thomas Cook", 23 September 2019](https://www.gov.uk/government/news/government-and-uk-caa-launches-largest-repatriation-in-peacetime-history-after-collapse-of-thomas-cook){:target="_blank"}
[^jet2]: [Travel Weekly, "Jet2 jumps in to plug Thomas Cook gap at Manchester and Birmingham", 17 October 2019](https://travelweekly.co.uk/articles/346822/jet2-jumps-in-to-plug-thomas-cook-gap-at-manchester-and-birmingham){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Southwest Airlines (LUV) and of the parent companies of American (AMR Corporation, since 2013 American Airlines Group, AAL), United (UAL) and Delta (DAL) for 2000 to 2025, the daily closing prices of Southwest and the S&P 500 (^GSPC) from 10 September 2001 to 31 December 2025, and those of Jet2 (JET2.L) and the FTSE 100 (^FTSE) from 20 September 2019 to 21 February 2020, are from FinancialModelingPrep. The layoffs, the grants, the bankruptcies, the pension takeover and the Thomas Cook collapse follow the sources above.

**How the series is built:** the accounts are in US dollars by calendar year. Operating income is before interest, tax and the reorganisation gains and losses of the bankruptcies, and Southwest's excludes its federal grants. Shareholders' equity is total equity on the balance sheet. From 2008 the three larger airlines are bigger groups after their mergers with Northwest, Continental and US Airways.

**What I did to it:** I added the revenue, operating income and equity of American, United and Delta together and treated them as one group, and set revenue to 100 in 2000. The operating margin is operating income divided by revenue: 18.1% in 2000, 6.2% in 2002 (7.6% on the operating income in its own annual report for 2003) and 1.5% in 2025 for Southwest, and 6.6%, -16.4% and 6.8% for the three together. Their summed operating income from 2001 to 2005 is -$24.9 billion. The share prices are set to 100 at the close of 10 September 2001 ($17.12 for Southwest on FinancialModelingPrep's split-adjusted basis, 1,092.54 for the S&P 500) and stood at 96 and 114 on 30 December 2005 and at 241 and 627 on 31 December 2025. Jet2 is set to 100 at its close of 20 September 2019 (845.5 pence) and stood at 224 on 21 February 2020, against 101 for the FTSE 100. The long price tab shows the last close of each week.

**Limits:** the old shares of AMR, UAL Corporation and Delta from before their bankruptcies are not in the data, so the share price chart shows Southwest alone. The equity chart ends in 2004 because the accounting for the bankruptcies moves United's and Delta's equity by tens of billions in 2005 and 2006, and the figures for those years mean little. Prices are without dividends. A share price moves with the market as much as with the company, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Severin Borenstein and Nancy Rose (2014), "[How Airline Markets Work... or Do They? Regulatory Reform in the Airline Industry](https://www.nber.org/papers/w13452){:target="_blank"}", in Economic Regulation and Its Reform, NBER, on why US airlines have so often lost money since deregulation; and the US Government Accountability Office (2005), "[Commercial Aviation: Bankruptcy and Pension Problems Are Symptoms of Underlying Structural Issues](https://www.gao.gov/products/gao-05-945){:target="_blank"}" (GAO-05-945), on the legacy carriers' costs and bankruptcies after 2001.

{% include ft-charts-script.html %}

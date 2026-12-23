---
title: "Tesla's First Profitable Year: Credits Were Twice the Profit"
date: 2028-09-26 15:00:00 +0200
last_modified_at: 2027-11-16
permalink: /articles/tesla-first-profitable-year
excerpt: "Tesla lost money for 17 years and nearly ran out of cash building the Model 3. Its first profitable year came in 2020, with a lot of help from its rivals."
description: "Tesla's first profitable year was 2020, with $721 million of net income against $1.58 billion of regulatory credits. From 2021 the profit came from its cars."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Tesla spent its first 17 years losing money and nearly ran out of cash along the way. When a profitable year finally came, part of the money came from an unexpected place."
cover:
  image: /assets/images/articles/tesla-first-profitable-year/cover.jpg
  alt: "A large red robot arm stands behind the bare metal body of a car without wheels or windows, on a white factory floor."
  credit: "A robot fits the glass roof of a Model S at Tesla's factory in Fremont, photo by Steve Jurvetson, October 2011, CC BY 2.0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Tesla_auto_bots.jpg"
  position: "50% 45%"
  creator: "Steve Jurvetson"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In the summer of 2017 Tesla handed the first Model 3s to their buyers. The car was meant to turn Tesla from a maker of expensive electric cars for a few into a carmaker for the general public, with a starting price of $35,000. Tesla had been founded in 2003 and had not made a profit over a full year since. The Model 3 had to change that, and for a while it looked as if it might take the company down with it.

Three years later, in 2020, Tesla did report its first profitable year. Where did that money come from, and did that profit say anything about the business behind it? I follow that question through Tesla's statements from 2015 to 2025, the credits it sold to other carmakers, as reported in its own filings, and its share price, and end with a younger company that went through the same thing.

## The Model 3 Nearly Ran Tesla Out of Cash

The factory in California couldn't build the new car at anything like the speed Tesla had planned, and while production stayed low the company kept paying for the factory, its staff and its suppliers. Free cash flow, the cash from running the business minus what is spent on factories and equipment, shows what those months cost:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2020-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

# billions of dollars per quarter, and at the end of each quarter
cash_flow = toolkit.get_cash_flow_statement().T / 1e9
balance = toolkit.get_balance_sheet_statement().T / 1e9
free_cash_flow = cash_flow["Free Cash Flow"]
cash = balance["Cash and Short Term Investments"]

free_cash_flow.index = free_cash_flow.index.astype(str)
model_3 = free_cash_flow.loc["2017Q1":"2018Q2"].sum()
```
{% endcapture %}
{% include ft-chart.html id="tes-cash" src="/assets/data/article-charts.json" label="Tesla's free cash flow per quarter and its cash at the end of each quarter, in billions of dollars, 2017 to 2020" code=code_cash mcp="What were the free cash flow and the cash and short-term investments of Tesla in each quarter from 2017 to 2020?" %}

**For a year and a half far more cash went out than came in, about $6 billion in total.** By the middle of 2018 what was left would have lasted for roughly two more quarters like that. Elon Musk later wrote that Tesla came within "about a month" of bankruptcy while it was ramping up the Model 3, a time he called "production & logistics hell".[^musk]

Then production caught up quite suddenly. Tesla delivered far more cars in 2018 than a year earlier, and in the third quarter of that year it had both a profit and more cash coming in than going out. The relief didn't last long. Early in 2019 it made a loss again and had to repay a convertible bond (a loan that lenders could also have turned into shares), which brought its cash back to the low of a year before. From the summer of 2019, though, Tesla made a small profit in every quarter, and the question became whether those small profits would add up to a full year.

## Other Carmakers Paid for Tesla's Clean Cars

Part of the answer lay with Tesla's rivals. In California, in the European Union and in China, carmakers have to stay below a limit on the emissions of all the cars they sell together. A company that stays far below it earns credits, and one that goes over can buy credits from another. Tesla only makes electric cars, so it always has credits to spare. Fiat Chrysler, which had hardly any electric cars of its own, agreed in 2019 to pay Tesla close to €2 billion so that Tesla's cars would count together with its own in Europe.[^fca]

Those credits come with cars Tesla sells anyway, so almost every dollar they bring in ends up in the profit. Tesla's profit and its credits next to each other:

{% capture code_credits %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# millions of dollars, from Tesla's annual reports and quarterly updates
credits = pd.Series({"2017": 360, "2018": 419, "2019": 594, "2020": 1580, "2021": 1465, "2022": 1776, "2023": 1790, "2024": 2763, "2025": 1993})
quarterly_credits = pd.Series({"2019Q3": 134, "2019Q4": 133, "2020Q1": 354, "2020Q2": 428, "2020Q3": 397, "2020Q4": 401, "2021Q1": 518, "2021Q2": 354, "2021Q3": 279, "2021Q4": 314})

yearly = Toolkit(["TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")
net_income = yearly.get_income_statement().loc["Net Income"] / 1e6
net_income.index = net_income.index.astype(str)
net_income["2020"] = 721  # as reported, before $31 million for buying out minority investors

quarters = Toolkit(["TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-07-01", end_date="2021-12-31", quarterly=True, enforce_source="FinancialModelingPrep")
quarterly_income = quarters.get_income_statement().loc["Net Income"] / 1e6
quarterly_income.index = quarterly_income.index.astype(str)
quarterly_income["2020Q3"], quarterly_income["2020Q4"] = 331, 270  # as reported

per_year = pd.DataFrame({"Net income": net_income, "Regulatory credits": credits}).dropna()
per_quarter = pd.DataFrame({"Net income": quarterly_income, "Regulatory credits": quarterly_credits}).dropna()
four_quarters = per_quarter.loc["2019Q3":"2020Q2"].sum()
```
{% endcapture %}
{% include ft-chart.html id="tes-credits" src="/assets/data/article-charts.json" label="Tesla's net income and its sales of regulatory credits, per year from 2017 to 2025 and per quarter from 2019 to 2021" code=code_credits mcp="What was the net income of Tesla in each year from 2017 to 2025?" %}

**In every quarter of 2020 Tesla earned more from selling credits than it made in profit.** Over the year the credits were more than twice the profit, and without them Tesla would have made a loss before tax.

Still, I think it is too simple to say that the profit wasn't real. Credits are a sale like any other, and the buyers paid cash for them. Next to that, Tesla's costs that year included a large charge for Musk's pay package, which was paid in stock options and not in cash. Take out both the credits and that charge, and Tesla was still a little above zero before tax. To me the credits mostly say that this first profit depended on rules that Tesla doesn't set.

## A Small Profit Opened the Door to the S&P 500

For one group of investors even a small profit mattered a lot. A company can only join the S&P 500, the index of large American companies that many funds copy, once its latest quarter, and its last four quarters added together, show a profit, and Tesla got there with its results for the spring of 2020. The committee that picks the companies first passed it over in September. In mid-November it announced that Tesla would join just before Christmas, so funds that follow the index would have to buy the shares.[^sp] The share price against the index that year:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)
rebased = close.loc["2019-12-31":] / close.loc["2019-12-31"] * 100

# billions of dollars per year
cash_flow = toolkit.get_cash_flow_statement().T / 1e9
cash_flow.index = cash_flow.index.astype(str)
funding = cash_flow[["Common Stock Issued", "Free Cash Flow"]].loc["2015":"2021"]

# the rise of the price in 2020 as the rise of sales per share times that of the price-to-sales ratio
income = toolkit.get_income_statement().T
income.index = income.index.astype(str)
sales_per_share = income["Revenue"] / income["Weighted Average Shares Diluted"]
price = close.loc["2020-12-31", "TSLA"] / close.loc["2019-12-31", "TSLA"]
from_sales = sales_per_share["2020"] / sales_per_share["2019"]
from_valuation = price / from_sales
```
{% endcapture %}
{% include ft-chart.html id="tes-price" src="/assets/data/article-charts.json" label="Tesla's share price and the S&P 500 with 31 December 2019 set to 100, to December 2020 and to December 2025, and Tesla's sales of new shares and free cash flow per year from 2015 to 2021" code=code_price mcp="What were the closing prices of Tesla and the S&P 500 (^GSPC) on 31 December 2019, 16 November 2020, 31 December 2020 and 31 December 2025?" %}

**In 2020 Tesla's share price rose more than eightfold, while its sales per share grew by only about 5%.** Almost all of the rise came from investors paying more for the same sales. At the start of the year the shares were worth about three times a year's revenue, at the end about 24 times. I saw the same split at [AMD, whose shares rose 100-fold in six years](/articles/amd-turnaround-lisa-su), except that at Tesla it happened in one year.

Tesla made good use of that price. It sold new shares three times that year and raised about $12 billion, more than four times its free cash flow. Because the price was so high, it had to give up only a small part of the company for that money. A company that had nearly run out of cash two years earlier ended 2020 with about three times as much cash as a year before, and it paid off part of its debt as well.

The road from there was rough, and the shares lost about two thirds of their value in 2022. In December 2025 they were still about 16 times their price at the end of 2019.

## In 2021 the Cars Paid Their Own Way

What changed after that first year is easiest to see in the operating margin, which is the part of revenue left after all the costs of running the company. Here it is with and without the credits:

{% capture code_margin %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# billions of dollars, from Tesla's annual reports
credits = pd.Series({"2017": 360, "2018": 419, "2019": 594, "2020": 1580, "2021": 1465, "2022": 1776, "2023": 1790, "2024": 2763, "2025": 1993}) / 1e3

toolkit = Toolkit(["TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")
income = toolkit.get_income_statement().T / 1e9
income.index = income.index.astype(str)

revenue, operating_income = income["Revenue"], income["Operating Income"]
margin = operating_income / revenue
margin_without_credits = (operating_income - credits) / (revenue - credits)

# what the higher operating income of 2021 consists of
gross_profit = income["Gross Profit"]
expenses = gross_profit - operating_income
change = gross_profit["2021"] - gross_profit["2020"], expenses["2021"] - expenses["2020"]
```
{% endcapture %}
{% include ft-chart.html id="tes-margin" src="/assets/data/article-charts.json" label="Tesla's operating margin with and without regulatory credits, and its revenue in billions of dollars, per year, 2017 to 2025" code=code_margin mcp="What were the operating margin and the revenue of Tesla in each year from 2017 to 2025?" %}

**Without credits, Tesla's operating margin went from about 1% in 2020 to almost 10% in 2021.** It delivered almost twice as many cars, and its new factory in Shanghai built a large part of the extra ones. A factory and a team of engineers cost about the same whether they turn out half a million cars or close to a million, so a larger part of each sale ended up as profit. That year net income rose more than sevenfold, while the credits went slightly down.

The margin peaked in 2022, when the credits were only a small part of the profit. From then on Tesla cut its prices and spent far more on research, and the margin fell every year.

In 2025 Tesla's revenue was about $95 billion, a little lower than a year earlier, and the profit was about $3.8 billion, with the credits worth about half as much. The credits were also worth less to the buyers, because an American law of July 2025 set the fine for missing the fuel economy standards to zero.[^cafe] Without credits the operating margin was about 2.5%, closer to 2020 than to 2022.

## Then and Now: Carvana's First Profit Came From Its Lenders

Carvana sells used cars online in the United States and had lost money every year since it went public. In 2022 it nearly went under. It lost close to $3 billion that year, and by late December its shares were 99% below their peak in the summer of 2021. A year later it reported its first profit over a full year:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CVNA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-05-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

# billions of dollars per year, for the whole company
net_income = toolkit.get_cash_flow_statement().loc["Net Income"] / 1e9
net_income.index = net_income.index.astype(str)
without_gain = net_income.copy()
without_gain["2023"] -= 0.878  # the gain on the exchange of debt, from the annual report

close = toolkit.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)
rebased = close.loc["2022-12-27":] / close.loc["2022-12-27"] * 100
```
{% endcapture %}
{% include ft-chart.html id="tes-then-now" src="/assets/data/article-charts.json" label="Carvana's net income per year with and without the gain on the exchange of debt, 2017 to 2025, and its share price and the S&P 500 with 27 December 2022 set to 100" code=code_then_now mcp="What was the net income of Carvana (CVNA) in the cash flow statement of each year from 2017 to 2025?" %}

The help came from its lenders this time. In September 2023 they agreed to swap their bonds for new ones with a lower face value (the amount to be repaid) and some cash, and Carvana could book most of that difference as a gain.[^carvana] **Without that gain on its debt, Carvana's first profitable year would have been a loss of about $0.7 billion.**

As at Tesla, a profit without that help came a year later. It grew again in 2025, although part of the growth was a tax benefit that won't come back every year. In December 2025 Carvana joined the S&P 500, five years and a day after Tesla.[^cvna-sp] By the end of that month its shares were worth more than a hundred times their low.

In both cases the first profit said little about the business, and the second said a lot more. I did pick two companies that made it, and there are plenty of others where the second profit never came. So with a first profit I would look for an item that is larger than the profit itself, and check a year later whether the company still needs it. For Tesla that item is easy to follow, since the credits have their own line in every annual report.

[^musk]: [CNBC on Musk's message about the Model 3 years, 3 November 2020](https://www.cnbc.com/amp/2020/11/03/musk-tesla-was-about-a-month-from-bankruptcy-during-model-3-ramp.html){:target="_blank"}
[^fca]: [Electrek on the agreement with Fiat Chrysler, 7 May 2019](https://electrek.co/2019/05/07/tesla-tsla-2-billion-fiat-chrysler-emission-standards/){:target="_blank"}
[^sp]: [Fortune on Tesla joining the S&P 500, 16 November 2020](https://fortune.com/2020/11/16/tesla-joining-sp-500-tsla-stock-market-profits-spx-index/){:target="_blank"}
[^cafe]: [Sidley on the end of the fuel economy penalties, 8 July 2025](https://environmentalhealthsafetybrief.sidley.com/2025/07/08/congress-eliminates-corporate-average-fuel-economy-cafe-penalties-for-passenger-cars-and-light-trucks/){:target="_blank"}
[^carvana]: [Carvana, annual report for 2023](https://www.sec.gov/Archives/edgar/data/1690820/000169082024000093/cvna-20231231.htm){:target="_blank"}
[^cvna-sp]: [S&P Dow Jones Indices, Carvana set to join the S&P 500](https://www.nasdaq.com/press-release/crh-carvana-and-comfort-systems-usa-set-join-sp-500-others-join-sp-midcap-400-and-sp){:target="_blank"}

### Data and method

**Source:** the share prices, the index and the statements of Tesla and Carvana are from FinancialModelingPrep. The credits, the number of cars, the share sales and the cost of Musk's pay package are in Tesla's annual reports for [2018](https://www.sec.gov/Archives/edgar/data/1318605/000156459019003165/tsla-10k_20181231.htm){:target="_blank"}, [2020](https://www.sec.gov/Archives/edgar/data/1318605/000156459021004599/tsla-10k_20201231.htm){:target="_blank"}, [2021](https://www.sec.gov/Archives/edgar/data/1318605/000095017022000796/tsla-20211231.htm){:target="_blank"}, [2022](https://www.sec.gov/Archives/edgar/data/1318605/000095017023001409/tsla-20221231.htm){:target="_blank"}, [2023](https://www.sec.gov/Archives/edgar/data/1318605/000162828024002390/tsla-20231231.htm){:target="_blank"} and [2025](https://www.sec.gov/Archives/edgar/data/1318605/000162828026003952/tsla-20251231.htm){:target="_blank"}, and the credits per quarter in its updates for the fourth quarter of [2020](https://digitalassets.tesla.com/tesla-contents/image/upload/IR/TSLA-Q4-2020-Update){:target="_blank"} and [2021](https://digitalassets.tesla.com/tesla-contents/image/upload/IR/TSLA-Q4-2021-Update){:target="_blank"}. For Carvana I used its annual report for 2023 and its [results for 2025](https://www.businesswire.com/news/home/20260218365089/en/Carvana-Announces-Record-Fourth-Quarter-and-Full-Year-2025-Results){:target="_blank"}.

**How the series is built:** the fiscal years of both companies end on 31 December. Share prices are adjusted for splits and neither company paid a dividend. Tesla's net income is the part for its shareholders, and that of 2020 is the $721 million it reported. Carvana's is for the whole company, as a part of it belongs to holders of another class of units.

**What I did to it:** prices are set to 100 on a start date and shown per week or per month. The rise of Tesla's price in 2020 (8.43) is the rise of revenue per diluted share (1.05) times that of the price-to-sales ratio (8.04). For the margin without credits I took the credits off both revenue and operating income.

**Limits:** taking out the credits assumes that they cost nothing to make and that Tesla would have done everything else the same, and with less money coming in it might have charged more or spent less. The same goes for the gain at Carvana. The split of the share price is arithmetic and doesn't show why investors paid more.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit), [operating margin docs](/projects/financetoolkit/docs/ratios/operating-margin)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Robin Greenwood and Marco Sammon, "[The Disappearing Index Effect](https://www.nber.org/papers/w30748){:target="_blank"}" (Journal of Finance, 2025), on what joining the S&P 500 does to a share price. Tesla, "[Form 10-K for 2020](https://www.sec.gov/Archives/edgar/data/1318605/000156459021004599/tsla-10k_20201231.htm){:target="_blank"}", for how the company described the credits in its first profitable year.

{% include ft-charts-script.html %}

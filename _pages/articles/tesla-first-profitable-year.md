---
title: "Tesla's First Profitable Year: Credits Were Twice the Profit"
date: 2027-11-16 15:00:00 +0100
last_modified_at: 2027-11-16
permalink: /articles/tesla-first-profitable-year
excerpt: "Tesla earned $721 million in 2020, its first profit over a full year. It sold $1.58 billion of regulatory credits to other carmakers in the same year, and $12.3 billion of new shares."
description: "Tesla's first profitable year was 2020, with $721 million of net income against $1.58 billion of regulatory credits. From 2021 the profit came from its cars."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "After 17 years of losses Tesla made a profit, helped by carmakers that had to pay it for their own emissions. A year later it no longer needed them."
key_points:
  - "Tesla reported a net profit of $721 million for 2020, its first over a full year. Its sales of regulatory credits to other carmakers were $1.58 billion, or 2.2 times as much."
  - "It also sold $12.3 billion of new shares in 2020, more than four times its free cash flow. The share price became 8.4 times as high that year, while sales per share grew by 5%."
  - "In 2021 net income was $5.5 billion with fewer credits than the year before. By 2025 it was down to $3.8 billion, and the credits were equal to about half of it again."
cover:
  image: /assets/images/articles/tesla-first-profitable-year/cover.jpg
  alt: "A large red robot arm stands behind the bare metal body of a car without wheels or windows, on a white factory floor."
  credit: "A robot fits the glass roof of a Model S at Tesla's factory in Fremont, photo by Steve Jurvetson, October 2011, CC BY 2.0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Tesla_auto_bots.jpg"
  position: "50% 45%"
  creator: "Steve Jurvetson"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

Tesla earned $721 million in 2020, its first profit over a full year since it was founded in 2003. In the same year it sold $1.58 billion of regulatory credits to other carmakers.

So did Tesla make money on its cars? In 2020 hardly, as without the credits the $1.15 billion it earned before tax would have been a loss of about $0.4 billion. In 2021 it did, because net income rose to $5.5 billion while the credits went down. I use Tesla's statements from 2015 to 2025, the credits from its own reports and its share price, to see where the money came from before and after that first profit.

## The Model 3 Took $6 Billion in Six Quarters

The Model 3 was supposed to turn Tesla into a carmaker for a large public, at a starting price of $35,000. The first ones were delivered in July 2017, but the factory couldn't build them at the speed Tesla had planned. Free cash flow, the cash from operations minus what is spent on factories and equipment, shows what that did:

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

**From January 2017 to June 2018 Tesla spent $6.1 billion more than came in.** At the end of that period it had $2.2 billion left, or about two quarters at the rate of those 18 months. Elon Musk wrote in November 2020 that the closest Tesla got to bankruptcy was "about a month", and he called the period from mid-2017 to mid-2019 "production & logistics hell".

It then went better quite suddenly. Tesla delivered 245,506 cars in 2018, 138% more than a year earlier, and in the third quarter it had both a profit and a positive free cash flow. The profit didn't last, with a loss of $702 million in the first quarter of 2019. In that quarter Tesla also repaid a convertible bond of $920 million, which brought its cash back to $2.2 billion. One more quarter with a loss followed, and from July 2019 Tesla made a small profit in every quarter.

## Other Carmakers Paid $1.58 Billion in 2020

Carmakers have to stay below certain emissions over all the cars they sell, in California, in the European Union and in China, for example. A company that stays far below the limit earns credits, and one that doesn't can buy them. Tesla only makes electric cars, so it always has credits left. Fiat Chrysler said in 2019 that it would pay Tesla close to €2 billion to count Tesla's cars together with its own in Europe.

The credits come with cars that Tesla sells anyway, so almost all of that revenue ends up in the profit. The two next to each other:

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

The credits were larger than the profit in every quarter of 2020. **Over the whole year they were 2.2 times the net income.** They had also grown by almost $1 billion in one year, which is more than the profit itself.

But it is a bit too simple to say that the profit wasn't real. The credits are a sale like any other and the buyers paid for them in cash. Next to that, the costs of 2020 include $838 million for Musk's pay package, which Tesla paid in stock options and not in cash. Leave out both and Tesla was above zero before tax, by about $0.4 billion. To me the credits mostly say that this profit depended on rules that Tesla doesn't set.

## A Small Profit Opened the Door to the S&P 500

For the S&P 500 even a small profit counts. A company can only join when its last quarter was profitable and its last four quarters together were as well, and Tesla got there with the results of June 2020. Those four quarters had $368 million of profit in total, and $1,049 million of credits.

The index committee first passed over Tesla in September. On 16 November 2020 it announced that Tesla would join on 21 December, and the shares rose 8% the next day. In the chart you can see how far they had come by then:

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

The price became 8.4 times as high in 2020, against a rise of 16% for the index. Sales per share only grew by 5%, so nearly all of it came from the price-to-sales ratio, the market value divided by a year of revenue. That went from 3 to 24. It is the same split as for [AMD, whose shares rose 100-fold in six years](/articles/amd-turnaround-lisa-su), only here it took one.

Tesla made good use of that price. It sold new shares in February, September and December, and **the $12.3 billion they brought in was more than four times the free cash flow of $2.7 billion.** The shares issued in September and December were about 2% of the total, which is what makes a high share price so useful for a company that still has factories to build. Cash went from $6.3 billion to $19.4 billion, and Tesla paid off $2.5 billion more debt than it took on.

At the end of 2025 the shares closed at $449.72, or 16 times the price at the end of 2019. The road there was rough, as they lost 65% in 2022.

## In 2021 the Cars Made the Money

What changed in 2021 is easiest to see in the operating margin, the part of revenue that is left after all costs of running the company. The second line leaves the credits out:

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

**Without credits the operating margin went from 1.4% in 2020 to 9.7% in 2021.** Tesla delivered 936,222 cars that year, against 499,647 in 2020, and the factory in Shanghai did a large part of the extra work. Gross profit rose by $7.0 billion and the expenses for research, sales and administration by only $2.4 billion. That is what you hope for with a factory, as the cost of the building and of the engineers hardly changes with the number of cars.

The best year was 2022, with an operating margin of 16.8% and credits that were only 14% of net income. After that Tesla cut its prices and spent much more on research, and the margin came down every year.

In 2025 Tesla had $94.8 billion of revenue, which was 3% less than in 2024, and a net income of $3.8 billion. Its credits brought in $2.0 billion, so they were equal to about half of the profit. They are also worth less to the buyers, because an American law of July 2025 set the fine for missing the fuel economy standards to zero. Without credits the operating margin was 2.5%, closer to 2020 than to 2022.

## Then and Now: Carvana's First Profit Came From Its Lenders

Carvana sells used cars online in the United States and had lost money every year up to 2022. In that year alone it lost $2.9 billion, and its shares fell to $3.72 on 27 December, 99% below the top of August 2021. A year later it reported its first profit over a full year:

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

In September 2023 its lenders exchanged $5.5 billion of bonds for $4.2 billion of new ones and some cash. Most of that difference is booked as a gain, which was $878 million here. **Carvana's profit for 2023 was $150 million, so without that gain it would have lost about $0.7 billion.**

The profit without help came a year later, just like at Tesla: $404 million in 2024. In 2025 it was $1.9 billion, although about $0.7 billion of that was a tax benefit that doesn't come back every year. Carvana joined the S&P 500 on 22 December 2025, five years and a day after Tesla. By the end of that month its shares were at 113 times their low.

In both cases the first profit said little about the business, and the second said a lot more. I did pick two companies that made it, and there are plenty where the second profit never came. So with a first profit I would look for the one item that is larger than the profit itself, and check in the next year whether the company still needs it. For Tesla that item is easy to follow, since it is on a separate line in every annual report.

### Data and method

**Source:** the share prices, the index and the statements of Tesla and Carvana are from FinancialModelingPrep. The credits, the number of cars, the share sales and the cost of Musk's pay package are in Tesla's annual reports for [2018](https://www.sec.gov/Archives/edgar/data/1318605/000156459019003165/tsla-10k_20181231.htm){:target="_blank"}, [2020](https://www.sec.gov/Archives/edgar/data/1318605/000156459021004599/tsla-10k_20201231.htm){:target="_blank"}, [2021](https://www.sec.gov/Archives/edgar/data/1318605/000095017022000796/tsla-20211231.htm){:target="_blank"}, [2022](https://www.sec.gov/Archives/edgar/data/1318605/000095017023001409/tsla-20221231.htm){:target="_blank"}, [2023](https://www.sec.gov/Archives/edgar/data/1318605/000162828024002390/tsla-20231231.htm){:target="_blank"} and [2025](https://www.sec.gov/Archives/edgar/data/1318605/000162828026003952/tsla-20251231.htm){:target="_blank"}, and the credits per quarter in its updates for the fourth quarter of [2020](https://digitalassets.tesla.com/tesla-contents/image/upload/IR/TSLA-Q4-2020-Update){:target="_blank"} and [2021](https://digitalassets.tesla.com/tesla-contents/image/upload/IR/TSLA-Q4-2021-Update){:target="_blank"}. Musk's message is quoted by [CNBC](https://www.cnbc.com/amp/2020/11/03/musk-tesla-was-about-a-month-from-bankruptcy-during-model-3-ramp.html){:target="_blank"}, the agreement with Fiat Chrysler is described by [Electrek](https://electrek.co/2019/05/07/tesla-tsla-2-billion-fiat-chrysler-emission-standards/){:target="_blank"} and the admission to the S&P 500 by [Fortune](https://fortune.com/2020/11/16/tesla-joining-sp-500-tsla-stock-market-profits-spx-index/){:target="_blank"}. The American law of 2025 is explained by [Sidley](https://environmentalhealthsafetybrief.sidley.com/2025/07/08/congress-eliminates-corporate-average-fuel-economy-cafe-penalties-for-passenger-cars-and-light-trucks/){:target="_blank"}. For Carvana I used its annual report for [2023](https://www.sec.gov/Archives/edgar/data/1690820/000169082024000093/cvna-20231231.htm){:target="_blank"}, its [results for 2025](https://www.businesswire.com/news/home/20260218365089/en/Carvana-Announces-Record-Fourth-Quarter-and-Full-Year-2025-Results){:target="_blank"} and the [announcement of the index change](https://www.nasdaq.com/press-release/crh-carvana-and-comfort-systems-usa-set-join-sp-500-others-join-sp-midcap-400-and-sp){:target="_blank"}.

**How the series is built:** the fiscal years of both companies end on 31 December. Share prices are adjusted for splits and neither company paid a dividend. Tesla's net income is the part for its shareholders, and that of 2020 is the $721 million it reported. Carvana's is for the whole company, as a part of it belongs to holders of another class of units.

**What I did to it:** prices are set to 100 on a start date and shown per week or per month. The rise of Tesla's price in 2020 (8.43) is the rise of revenue per diluted share (1.05) times that of the price-to-sales ratio (8.04). For the margin without credits I took the credits off both revenue and operating income.

**Limits:** taking out the credits assumes that they cost nothing to make and that Tesla would have done everything else the same, and with less money coming in it might have charged more or spent less. The same goes for the gain at Carvana. The split of the share price is arithmetic and doesn't show why investors paid more.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit), [operating margin docs](/projects/financetoolkit/docs/ratios/operating-margin)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Robin Greenwood and Marco Sammon, "[The Disappearing Index Effect](https://www.nber.org/papers/w30748){:target="_blank"}" (Journal of Finance, 2025), on what joining the S&P 500 does to a share price. Tesla, "[Form 10-K for 2020](https://www.sec.gov/Archives/edgar/data/1318605/000156459021004599/tsla-10k_20201231.htm){:target="_blank"}", for how the company described the credits in its first profitable year.

{% include ft-charts-script.html %}

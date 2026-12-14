---
title: "AMD's Turnaround: How the Shares Rose 100-Fold in Six Years"
date: 2027-11-02 15:00:00 +0100
last_modified_at: 2027-11-02
permalink: /articles/amd-turnaround-lisa-su
excerpt: "AMD's shares went from $1.62 in July 2015 to $161.91 in November 2021. Sales per share only doubled in that time, so almost all of it came from what investors were willing to pay for each dollar of sales."
description: "AMD's turnaround under Lisa Su in numbers: the shares rose 100-fold from 2015 to 2021 while sales per share doubled, and AMD passed Intel in market value."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In 2015 AMD owed more than it owned and investors paid 27 cents for a dollar of its sales. Six years later they paid more than 13 dollars, and a few months after that AMD was worth more than Intel."
key_points:
  - "AMD's shares closed at $1.62 on 27 July 2015 and at $161.91 on 29 November 2021. Sales per share doubled in between, and the price-to-sales ratio became 49 times as high."
  - "The shares had already risen more than ninefold on 1 March 2017, the day before the first Ryzen processor went on sale and after five years of losses."
  - "AMD passed Intel in market value on 15 February 2022, one day after it had issued 429 million new shares to buy Xilinx. Without those it would have been worth about a quarter less than Intel."
cover:
  image: /assets/images/articles/amd-turnaround-lisa-su/cover.jpg
  alt: "The bare chip of a first-generation Ryzen processor on a black background, with two bright blue blocks of four processor cores between purple and gold circuits."
  credit: "The chip of a Ryzen 3 1200, from the first Ryzen generation, photo by Fritzchens Fritz, August 2017, CC0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:AMD@14nm@Zen(Zeppelin)@Summit_Ridge@Ryzen_3_1200@YD1200BBM4KAE_UA_1724PGT_9GW9105S70241_Stack-DSC01648-DSC01698_-_ZS-retouched_(35711406973).jpg"
  position: "50% 48%"
  creator: "Fritzchens Fritz"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 27 July 2015 one share of AMD cost $1.62, the lowest close in at least 27 years. On 29 November 2021 it closed at $161.91, which is 100 times as much. The S&P 500 a little more than doubled in that time.

How does a company's share price get that far? AMD's sales tripled in those years, but as it also issued a lot of new shares, the sales per share only doubled. The rest came from the price that investors put on those sales, which became 49 times as high. In 2015 that price allowed for a real chance that AMD wouldn't survive, as far as I can tell. I use AMD's statements from 2010 to 2025, its share price and the market value of Intel, its large rival in processors.

## In 2015 AMD Owed More Than It Owned

AMD designs processors and graphics chips and has others make them. Lisa Su became its chief executive on 8 October 2014, in a year that ended with a loss of $403 million. The next one was worse, with a loss of $660 million and 28% less revenue. You can see in the equity, which is what the company owns minus what it owes, how little was left:

{% capture code_balance %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# billions of dollars at the end of each fiscal year
balance = toolkit.get_balance_sheet_statement().T / 1e9
balance.index = balance.index.astype(str)
health = balance[["Total Equity", "Cash and Short Term Investments", "Total Debt"]].loc["2010":"2021"]
```
{% endcapture %}
{% include ft-chart.html id="amd-balance" src="/assets/data/article-charts.json" label="AMD's equity, and its cash and debt, in billions of dollars at the end of each fiscal year, 2010 to 2021" code=code_balance mcp="What were the total equity, cash and short-term investments and total debt of AMD at the end of each year from 2010 to 2021?" %}

**At the end of 2015 AMD's equity was negative by $412 million.** It had $785 million in cash against a debt of $2.2 billion, and it was still losing money.

Two things bought it time. The first was the PlayStation 4 and the Xbox One, as AMD makes the main chip of both. Sony and Microsoft each accounted for more than 10% of its revenue in 2015. A manager at AMD later wrote that the chip for the PlayStation had helped the company avoid bankruptcy. The second was that its bonds were spread out well, with none of them due before 2019.

In 2016 it raised money wherever it could. It sold 85% of its two factories for testing and packaging to a Chinese partner for $371 million, and agreed to license its technology to a Chinese joint venture for up to $293 million over several years. In September it sold 115 million new shares at $6.00 each, together with a convertible bond, and used the proceeds to pay off more expensive debt. Equity was positive again at the end of that year, and by 2019 AMD had more cash than debt.

## One New Design Brought the Margin Back

There wasn't much money to spend on new products. In 2015 AMD's budget for research and development was $0.9 billion, against $12.1 billion at Intel. A large part of the plan was one new processor design, called Zen, that had been in development for years. Its first product, the Ryzen 7 for desktop computers, went on sale on 2 March 2017, and chips for servers and laptops followed in the same year. The gross margin, the part of revenue left after the cost of making the chips, shows what it did:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMD", "INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

gross_margin = toolkit.ratios.get_gross_margin().loc[["AMD", "INTC"]].T
gross_margin.index = gross_margin.index.astype(str)

# billions of dollars per fiscal year
income = toolkit.get_income_statement()
amd, intel = income.loc["AMD"].T / 1e9, income.loc["INTC"].T / 1e9
amd.index, intel.index = amd.index.astype(str), intel.index.astype(str)
results = amd[["Revenue", "Operating Income", "Net Income"]]
research = amd["Research and Development Expenses"], intel["Research and Development Expenses"]

# 2016 without the charge of $340 million for the contract with GlobalFoundries
without_charge = gross_margin.loc["2016", "AMD"] + 0.340 / amd.loc["2016", "Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="amd-margin" src="/assets/data/article-charts.json" label="Gross margin of AMD and Intel, and AMD's revenue and operating income in billions of dollars, per fiscal year, 2012 to 2025" code=code_margin mcp="What was the gross margin of AMD and Intel (INTC) in each year from 2012 to 2025?" %}

**AMD kept 27 cents of every dollar of sales after production costs in 2015, and 48 cents in 2021.** Revenue was four times as high by then. Together that turned an operating loss of $0.5 billion into a profit of $3.6 billion. It did take a while, as 2018 was the first year since 2011 in which AMD had a net profit.

Intel helped as well. It was late with its new generations of chips, and [its margin fell from 55% to 33% in three years](/articles/intel-manufacturing-decline). From 2022 AMD had the higher margin of the two.

In 2025 AMD's gross margin was almost 50%, on revenue of $34.6 billion. Operating income was $3.7 billion, about the same as in 2021 on less than half of those sales. A large part of that gap has to do with Xilinx, a chip company that AMD bought in 2022. AMD writes off what it paid for the technology and customers of the companies it bought, and in 2025 that alone took $2.3 billion off the profit. Next to that it spent almost three times as much on research as in 2021.

## The Shares Were Ninefold Before Ryzen Was Sold

Investors didn't wait for any of this to show up in the accounts. The share price and the index both start at 100 on 27 July 2015, on a scale where each step is ten times the one before it:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

prices = Toolkit(["AMD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1988-03-07", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = prices.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)
rebased = close.loc["2015-07-27":] / close.loc["2015-07-27"] * 100
before_ryzen = rebased.loc["2017-03-01", "AMD"]

# the price-to-sales ratio at the end of each quarter, with the revenue of four quarters
statements = Toolkit(["AMD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2025-12-31", quarterly=True, enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T
sales = income["Revenue"].rolling(4).sum()
market_value = statements.models.get_enterprise_value_breakdown().T["Market Capitalization"]
price_to_sales = (market_value / sales).loc["2014Q4":]

# the rise of the price as the rise of sales per share times that of the ratio
sales_per_share = sales / income["Weighted Average Shares Diluted"]
low = close.loc["2015-07-27", "AMD"] / sales_per_share.loc["2015Q2"]
high = close.loc["2021-11-29", "AMD"] / sales_per_share.loc["2021Q3"]
from_sales = sales_per_share.loc["2021Q3"] / sales_per_share.loc["2015Q2"]
from_valuation = high / low
```
{% endcapture %}
{% include ft-chart.html id="amd-price" src="/assets/data/article-charts.json" label="AMD's share price and the S&P 500 with 27 July 2015 set to 100, to December 2021 and to December 2025, and AMD's price-to-sales ratio per quarter" code=code_price mcp="What were the closing prices of AMD and the S&P 500 (^GSPC) on 27 July 2015, 1 March 2017, 29 November 2021 and 31 December 2025?" %}

On 1 March 2017, the day before the first Ryzen was sold, AMD closed at $14.96. That is more than nine times the low, after five years in a row with a net loss. My reading is that the first part of the rise was about survival. The money raised in 2016 made it much less likely that shareholders would be left with nothing, and that is worth a lot for a share that is priced for it.

You can split the whole 100-fold in two. Sales went from $4.6 billion to $14.9 billion over four quarters, and the number of shares grew by 58%, so every share had twice the sales behind it. **The other factor is the price-to-sales ratio, the market value divided by a year of revenue, which went from 0.27 to 13.4.**

A higher ratio makes sense when the margin on a dollar of sales almost doubles, but that only explains a small part of it. In November 2021 investors also paid 50 times the profit of the last four quarters, and that profit included a one-off tax benefit of $1.3 billion.

That price left little room. By 14 October 2022 the shares had lost 65%. At the end of 2025 they were at $214.16, or 32% above the price of November 2021. Sales per share rose by 74% in those four years, so this time the valuation worked against the shareholder, and the S&P 500 did better than AMD.

## AMD Passed Intel With 429 Million New Shares

At the end of September 2015 Intel was worth about a hundred times as much as AMD. The two lines meet in 2022, and the second tab goes on to the end of 2025:

{% capture code_value %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMD", "INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

# billions of dollars at the end of each quarter, with the average diluted shares of that quarter
breakdown = toolkit.models.get_enterprise_value_breakdown()
market_value = breakdown.xs("Market Capitalization", level=1).T.loc["2014Q4":"2025Q4"] / 1e9

# 15 February 2022: the close times the shares after and before the purchase of Xilinx, in billions
with_xilinx = 121.47 * 1.628
without_xilinx = 121.47 * 1.199
```
{% endcapture %}
{% include ft-chart.html id="amd-value" src="/assets/data/article-charts.json" label="Market value of AMD and Intel in billions of dollars at the end of each quarter, 2014 to 2022 and to 2025" code=code_value mcp="What was the market capitalization of AMD and Intel (INTC) at the end of each quarter from 2014 to 2025, from the enterprise value breakdown?" %}

AMD closed above Intel for the first time on 15 February 2022, at $197.8 billion against $197.2 billion. One day earlier it had completed the purchase of Xilinx, which it paid for completely in shares. The 429 million new ones took the total from 1.2 billion to more than 1.6 billion. **With only the old shares AMD would have been worth $146 billion, about a quarter less than Intel.**

AMD did get a whole company for those shares. Even so, the first time says more about a takeover than about processors, and Intel was ahead again at the end of March.

The second time had nothing to do with new shares. Intel reported a loss on 28 July 2022 and its shares fell 9% the next day, after which AMD was worth $153 billion and Intel $148 billion. The two traded places again around the end of that year, and from the first quarter of 2023 AMD was ahead at the end of every quarter. At the end of 2025 it was worth about $355 billion, twice as much as Intel.

## Then and Now: Rolls-Royce Made Investors Wait

Rolls-Royce, the British maker of aircraft engines, is paid for the hours that its engines fly. When the planes stayed on the ground in 2020 it lost £3.2 billion. Like AMD it had negative equity and sold new shares to get through, but many more of them, as their number went from 1.9 billion to 8.4 billion. The share price after that, with the margin and the equity in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

prices = Toolkit(["RR.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-04", end_date="2025-12-31", benchmark_ticker="^FTSE", enforce_source="FinancialModelingPrep")
close = prices.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)
rebased = close / close.iloc[0] * 100

# the statements are in pence, so 1e11 gives billions of pounds
statements = Toolkit(["RR.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T
income.index = income.index.astype(str)
gross_margin = income["Gross Profit"] / income["Revenue"]
equity = statements.get_balance_sheet_statement().T["Total Equity"] / 1e11

# the rise from the end of 2022 to the end of 2025, split as for AMD
sales_per_share = income["Revenue"] / income["Weighted Average Shares Diluted"]
price = close.loc["2025-12-31", "RR.L"] / close.loc["2022-12-30", "RR.L"]
from_sales = sales_per_share["2025"] / sales_per_share["2022"]
from_valuation = price / from_sales
```
{% endcapture %}
{% include ft-chart.html id="amd-then-now" src="/assets/data/article-charts.json" label="Rolls-Royce's share price and the FTSE 100 with 4 January 2021 set to 100, to December 2025, and Rolls-Royce's gross margin and equity per year, 2017 to 2025" code=code_then_now mcp="What were the gross margin and the share price of Rolls-Royce (RR.L) at the end of each year from 2020 to 2025?" %}

Two years after the rescue there was little to see of a recovery. At the end of 2022 the shares were 10% lower than at the start of 2021, and the equity was negative by £6.0 billion. They tripled in 2023, when a new chief executive raised prices and cut costs and the operating margin went from 6% to 12%. The equity was only positive again in 2025.

**From the end of 2022 to the end of 2025 the price became 12 times as high, with 1.6 times the sales per share and 8 times the valuation.** So the split looks a lot like that of AMD. The timing doesn't, because at Rolls-Royce the shares went up together with the margin, and at AMD long before it.

I picked these two because I know how they ended, so they say nothing about the average company with negative equity. Three economists, Campbell, Hilscher and Szilagyi, followed American companies in trouble from 1981 to 2003 and found that their shares had very low returns on average. For a company like this I would first look at when its debt is due and at how many new shares it needs, as that decides whether the old shareholders are there for the recovery. After that comes the gross margin, which at both companies had to rise before the higher valuation could last.

### Data and method

**Source:** the share prices, the indices and the statements of AMD, Intel and Rolls-Royce are from FinancialModelingPrep. The appointment of Lisa Su is in AMD's [press release of 8 October 2014](https://ir.amd.com/news-events/press-releases/detail/568/amd-appoints-dr-lisa-su-as-president-and-chief-executive-officer){:target="_blank"}. Its largest customers, the dates of its bonds and the sale of the test and packaging factories are in the [annual report for 2015](https://www.sec.gov/Archives/edgar/data/2488/000000248816000111/amd-12262015x10k.htm){:target="_blank"}, and the licences in [the one for 2016](https://www.sec.gov/Archives/edgar/data/2488/000000248817000043/amd-12312016x10k.htm){:target="_blank"}. The manager's remark about the PlayStation is quoted by [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/sony-playstation-4-chip-helped-amd-avoid-bankruptcy-exec-recounts-how-jaguar-chips-fueled-companys-historic-turnaround){:target="_blank"}. The new shares of 2016 and the charge for the contract with GlobalFoundries are in the [comments on the third quarter of 2016](https://www.sec.gov/Archives/edgar/data/0000002488/000000248816000258/cfocommentary.htm){:target="_blank"}, and the first Ryzen in AMD's [announcement](https://ir.amd.com/news-events/press-releases/detail/750/innovation-and-competition-return-to-high-performance-pcs-march-2nd-with-worldwide-amd-ryzen-7-availability){:target="_blank"} and its [annual report for 2017](https://www.sec.gov/Archives/edgar/data/2488/000000248818000042/amd-12302017x10k.htm){:target="_blank"}. The tax benefit is in the report for [2020](https://www.sec.gov/Archives/edgar/data/2488/000162828021001185/amd-20201226.htm){:target="_blank"}, the number of shares before Xilinx in that for [2021](https://www.sec.gov/Archives/edgar/data/2488/000000248822000016/amd-20211225.htm){:target="_blank"}, the 429 million new ones in that for [2022](https://www.sec.gov/Archives/edgar/data/2488/000000248823000047/amd-20221231.htm){:target="_blank"} and the write-offs of 2025 in that for [2025](https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm){:target="_blank"}. The market values of February 2022 are from [Tom's Hardware](https://www.tomshardware.com/news/amds-market-cap-surpasses-intel){:target="_blank"} and those of July 2022 from [NBC](https://www.nbcboston.com/news/business/money-report/amd-passes-intel-in-market-cap-for-the-first-time/2793879/){:target="_blank"}. For Rolls-Royce I used its results for [2020](https://www.rolls-royce.com/media/press-releases/2021/11-03-2021-rr-holdings-plc-2020-full-year-results.aspx){:target="_blank"} and [2023](https://www.rolls-royce.com/media/press-releases/2024/22-02-2024-rr-holdings-plc-2023-full-year-results){:target="_blank"}, and the explanation of its share sale by [Interactive Investor](https://ii.co.uk/analysis-commentary/rolls-royce-rights-issue-all-you-need-know-ii513777){:target="_blank"}.

**How the series is built:** AMD's fiscal years end on the last Saturday of December and those of Rolls-Royce on 31 December. Share prices are adjusted for splits and leave out dividends. The prices of AMD start in March 1988.

**What I did to it:** prices are set to 100 on a start date and shown per week, or per month in the long tab. The price-to-sales ratio on a single day is the share price divided by the revenue per diluted share over the last four quarters that had ended, so June 2015 for the low and September 2021 for the high. The rise of the price is then exactly the rise of sales per share (2.02) times that of the ratio (49.4). For Rolls-Royce I used the revenue of the full years 2022 and 2025.

**Limits:** that split is arithmetic and doesn't show why investors paid more. The part about survival is my own explanation, and the shares were also helped by low interest rates and by a market that liked chip companies. AMD's equity is an accounting figure, and the company said in its report for 2015 that it had enough cash for the next twelve months.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit), [gross margin docs](/projects/financetoolkit/docs/ratios/gross-margin)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** John Campbell, Jens Hilscher and Jan Szilagyi, "[In Search of Distress Risk](https://www.nber.org/papers/w12362){:target="_blank"}" (Journal of Finance, 2008), on which companies fail and what their shares return. AMD, "[Form 10-K for 2015](https://www.sec.gov/Archives/edgar/data/2488/000000248816000111/amd-12262015x10k.htm){:target="_blank"}", for how the company described its own risks at the lowest point.

{% include ft-charts-script.html %}

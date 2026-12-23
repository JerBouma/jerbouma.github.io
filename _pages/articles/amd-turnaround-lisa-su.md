---
title: "AMD's Turnaround: How the Shares Rose 100-Fold in Six Years"
date: 2028-09-05 15:00:00 +0200
last_modified_at: 2027-11-02
permalink: /articles/amd-turnaround-lisa-su
excerpt: "In 2015 AMD was losing money and owed more than it owned. This is how it got through those years, and why its shares rose so much faster than its business."
description: "AMD's turnaround under Lisa Su in numbers: the shares rose 100-fold from 2015 to 2021 while sales per share doubled, and AMD passed Intel in market value."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In 2015 AMD, Intel's smaller rival in computer processors, had lost money for years and was running short of time. The six years that followed went very differently."
cover:
  image: /assets/images/articles/amd-turnaround-lisa-su/cover.jpg
  alt: "The bare chip of a first-generation Ryzen processor on a black background, with two bright blue blocks of four processor cores between purple and gold circuits."
  credit: "The chip of a Ryzen 3 1200, from the first Ryzen generation, photo by Fritzchens Fritz, August 2017, CC0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:AMD@14nm@Zen(Zeppelin)@Summit_Ridge@Ryzen_3_1200@YD1200BBM4KAE_UA_1724PGT_9GW9105S70241_Stack-DSC01648-DSC01698_-_ZS-retouched_(35711406973).jpg"
  position: "50% 48%"
  creator: "Fritzchens Fritz"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the summer of 2015 few investors wanted anything to do with AMD. For decades it had been the smaller of the two American companies that design the processors inside most personal computers and servers, always in the shadow of Intel. Now its sales were falling fast, it was losing money for the fourth year in a row, and in July a share cost less than two dollars, less than at any time since at least the late 1980s. It was far from obvious that the company would still be around a few years later.

Lisa Su, an engineer who had been AMD's chief operating officer, had taken over as chief executive the October before.[^su] Her first years were mostly about keeping the company alive. How did AMD get through those years, and what made its shares worth so much more? I follow the company through its accounts from 2010 to 2025, its share price and the market value of Intel.

## AMD Was Running Out of Room

AMD designs its chips and has other companies make most of them. It had debt from better years, about two billion dollars of it, and no profit to pay it from. Equity is what a company owns minus what it owes, and after 2011 AMD's shrank quickly:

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

**At the end of 2015 AMD owed more than it owned.**

What kept it going was a business that had little to do with personal computers. AMD makes the main chip inside both the PlayStation 4 and the Xbox One, and Sony and Microsoft each paid for more than a tenth of its sales in 2015.[^ar2015] A manager at AMD later recalled that the PlayStation chip had helped the company avoid bankruptcy.[^ps4] Next to that, its bonds were spread out well, with none of them due before 2019, so the lenders could not demand their money back soon.

In 2016 AMD raised money wherever it could. It sold most of its factories for testing and packaging chips to a Chinese partner, licensed its technology to a Chinese joint venture, and in September sold new shares at six dollars each, using the money to pay off its most expensive debt.[^q3] That was painful for the shareholders, whose part of the company became smaller, but it took away the immediate danger. By the end of that year the equity was positive again.

## One Chip Design Carried the Plan

There was not much money to work with. AMD's budget for research in 2015 was less than a tenth of Intel's, so it put a large part of it into one new processor design, called Zen, on which it had started work four years before the launch.[^ryzen] The first Zen chips, sold as Ryzen, reached the shops in March 2017, and versions for servers and laptops followed within the year. Gross margin is the part of each dollar of sales that is left after the cost of making the chips, and it tells how well a chip company can price what it sells:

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

**AMD kept about a quarter of each dollar of sales in 2015, and almost half of it in 2021.**

With Zen, AMD again had chips that buyers would pay more for. It still took time for this to show up in profit, as 2018 was the first year since 2011 in which AMD made a net profit. Intel helped as well, as it was late with its new generations of chips and its own margin went into a long decline, a story of its own in [how Intel lost its lead in manufacturing](/articles/intel-manufacturing-decline). From 2022 AMD's margin was the higher of the two.

By 2025 AMD sold more than twice as much as in 2021 and still kept almost half of every dollar after production costs. Its operating profit, however, was about the same as in 2021. AMD spent far more on research by then, and it writes off what it paid for the technology and customers of Xilinx, a maker of programmable chips that it bought in 2022. In 2025 alone that write-off took more than two billion dollars off its profit.

## The Shares Moved Long Before the Profits

From its low in the summer of 2015 AMD's share price left the S&P 500, the index of large American companies, far behind:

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

The day before the first Ryzen went on sale, the shares were already worth more than nine times their low, while the company had not made a profit in five years. My reading is that the first part of the rise was about survival. Once the money of 2016 was in, it became much less likely that shareholders would be left with nothing, and for a share priced as if they might be, that is worth a great deal.

After that, the price ran ahead of the business. By the autumn of 2021 each share stood for about twice the sales it had in 2015. The company as a whole had grown much more, but that growth was now spread over many more shares. **The price-to-sales ratio, the market value divided by a year of sales, went from about a quarter to more than 13.** A margin that almost doubled can justify a higher price for a dollar of sales, but not one that is almost 50 times as high. Investors were paying for years of growth that had not happened yet.

That left little room for disappointment. In 2022, a year of rising interest rates in which the whole market fell, AMD's shares lost more than half of their value. In December 2025 they were about a third above their level of November 2021, which was a smaller gain than the S&P 500 made in those four years.

## AMD Passed Intel, at First on Paper

For most of AMD's history Intel's market value, what all its shares together are worth, was many times AMD's, about a hundred times in the autumn of 2015. Then the gap closed:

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
{% include ft-chart.html id="amd-value" src="/assets/data/article-charts.json" label="Market value of AMD and Intel in billions of dollars at the end of each quarter, 2014 to 2025" code=code_value mcp="What was the market capitalization of AMD and Intel (INTC) at the end of each quarter from 2014 to 2025, from the enterprise value breakdown?" %}

AMD paid for Xilinx entirely with new shares, and the deal was completed in February 2022. One day later AMD closed above Intel in market value for the first time.[^feb] **Without the new shares AMD would still have been worth about a quarter less than Intel.** It did get a whole company for them, but that first crossing said more about the takeover than about processors, and Intel was ahead again at the end of March.

The second time had nothing to do with new shares. At the end of July 2022 Intel reported a loss and falling revenue, its shares dropped by almost a tenth the next day, and AMD was worth more again.[^jul] Intel was ahead once more around the end of that year, and from the first quarter of 2023 AMD was ahead at the end of every quarter. At the end of 2025 it was worth about twice as much as Intel.

## Then and Now: Rolls-Royce Made Investors Wait

Rolls-Royce, the British maker of aircraft engines, went through a crisis of its own a few years later. It is paid for the hours that its engines fly, and when the planes stayed on the ground in 2020 it lost £3.2 billion. Like AMD it had negative equity, in its case already before the pandemic, and it sold new shares to get through. It sold far more of them than AMD did, and its number of shares more than quadrupled. Its shareholders needed patience after that rescue:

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

For two years there was little to see of a recovery. At the end of 2022 the shares were still below their level at the start of 2021. Then a new chief executive raised prices and cut costs, the operating margin (the part of sales left as operating profit) doubled in 2023, and the shares tripled that year.[^rr] **From the end of 2022 to the end of 2025 the price of a Rolls-Royce share became twelve times as high, and as at AMD, most of that came from a higher valuation rather than from more sales per share.** The timing was different. At Rolls-Royce the shares rose together with the margin, while at AMD they rose long before it.

I picked these two because I know how they ended, so they say nothing about the average company that owes more than it owns. Three economists, Campbell, Hilscher and Szilagyi, followed American companies in trouble from 1981 to 2003 and found that their shares returned very little on average. For a company like this I would first look at when its debt is due and how many new shares it needs, as that decides whether the old shareholders are still there for the recovery. After that comes the gross margin, which at both companies had to rise before the higher valuation could last.

[^su]: [AMD, press release on the appointment of Lisa Su, 8 October 2014](https://ir.amd.com/news-events/press-releases/detail/568/amd-appoints-dr-lisa-su-as-president-and-chief-executive-officer){:target="_blank"}
[^ar2015]: [AMD, annual report on Form 10-K for 2015](https://www.sec.gov/Archives/edgar/data/2488/000000248816000111/amd-12262015x10k.htm){:target="_blank"}
[^ps4]: [Tom's Hardware on the PlayStation 4 chip and AMD's turnaround](https://www.tomshardware.com/pc-components/cpus/sony-playstation-4-chip-helped-amd-avoid-bankruptcy-exec-recounts-how-jaguar-chips-fueled-companys-historic-turnaround){:target="_blank"}
[^q3]: [AMD, CFO commentary on the third quarter of 2016](https://www.sec.gov/Archives/edgar/data/0000002488/000000248816000258/cfocommentary.htm){:target="_blank"}
[^ryzen]: [AMD, announcement of Ryzen 7, 22 February 2017](https://ir.amd.com/news-events/press-releases/detail/750/innovation-and-competition-return-to-high-performance-pcs-march-2nd-with-worldwide-amd-ryzen-7-availability){:target="_blank"}
[^feb]: [Tom's Hardware on AMD's market value passing Intel's, February 2022](https://www.tomshardware.com/news/amds-market-cap-surpasses-intel){:target="_blank"}
[^jul]: [CNBC via NBC Boston, 29 July 2022](https://www.nbcboston.com/news/business/money-report/amd-passes-intel-in-market-cap-for-the-first-time/2793879/){:target="_blank"}
[^rr]: [Rolls-Royce, results for 2023](https://www.rolls-royce.com/media/press-releases/2024/22-02-2024-rr-holdings-plc-2023-full-year-results){:target="_blank"}

### Data and method

**Source:** the share prices, the indices and the statements of AMD, Intel and Rolls-Royce are from FinancialModelingPrep. The appointment of Lisa Su is in AMD's [press release of 8 October 2014](https://ir.amd.com/news-events/press-releases/detail/568/amd-appoints-dr-lisa-su-as-president-and-chief-executive-officer){:target="_blank"}. Its largest customers, the dates of its bonds and the sale of the test and packaging factories are in the [annual report for 2015](https://www.sec.gov/Archives/edgar/data/2488/000000248816000111/amd-12262015x10k.htm){:target="_blank"}, and the licences in [the one for 2016](https://www.sec.gov/Archives/edgar/data/2488/000000248817000043/amd-12312016x10k.htm){:target="_blank"}. The manager's remark about the PlayStation is quoted by [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/sony-playstation-4-chip-helped-amd-avoid-bankruptcy-exec-recounts-how-jaguar-chips-fueled-companys-historic-turnaround){:target="_blank"}. The new shares of 2016 and the charge for the contract with GlobalFoundries are in the [comments on the third quarter of 2016](https://www.sec.gov/Archives/edgar/data/0000002488/000000248816000258/cfocommentary.htm){:target="_blank"}, and the first Ryzen in AMD's [announcement](https://ir.amd.com/news-events/press-releases/detail/750/innovation-and-competition-return-to-high-performance-pcs-march-2nd-with-worldwide-amd-ryzen-7-availability){:target="_blank"} and its [annual report for 2017](https://www.sec.gov/Archives/edgar/data/2488/000000248818000042/amd-12302017x10k.htm){:target="_blank"}. The tax benefit is in the report for [2020](https://www.sec.gov/Archives/edgar/data/2488/000162828021001185/amd-20201226.htm){:target="_blank"}, the number of shares before Xilinx in that for [2021](https://www.sec.gov/Archives/edgar/data/2488/000000248822000016/amd-20211225.htm){:target="_blank"}, the 429 million new ones in that for [2022](https://www.sec.gov/Archives/edgar/data/2488/000000248823000047/amd-20221231.htm){:target="_blank"} and the write-offs of 2025 in that for [2025](https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm){:target="_blank"}. The market values of February 2022 are from [Tom's Hardware](https://www.tomshardware.com/news/amds-market-cap-surpasses-intel){:target="_blank"} and those of July 2022 from [NBC](https://www.nbcboston.com/news/business/money-report/amd-passes-intel-in-market-cap-for-the-first-time/2793879/){:target="_blank"}. For Rolls-Royce I used its results for [2020](https://www.rolls-royce.com/media/press-releases/2021/11-03-2021-rr-holdings-plc-2020-full-year-results.aspx){:target="_blank"} and [2023](https://www.rolls-royce.com/media/press-releases/2024/22-02-2024-rr-holdings-plc-2023-full-year-results){:target="_blank"}, and the explanation of its share sale by [Interactive Investor](https://ii.co.uk/analysis-commentary/rolls-royce-rights-issue-all-you-need-know-ii513777){:target="_blank"}.

**How the series is built:** AMD's fiscal years end on the last Saturday of December and those of Rolls-Royce on 31 December. Share prices are adjusted for splits and leave out dividends. The prices of AMD start in March 1988.

**What I did to it:** prices are set to 100 on a start date and shown per week, or per month in the long tab. The price-to-sales ratio on a single day is the share price divided by the revenue per diluted share over the last four quarters that had ended, so June 2015 for the low and September 2021 for the high. The rise of the price is then exactly the rise of sales per share (2.02) times that of the ratio (49.4). For Rolls-Royce I used the revenue of the full years 2022 and 2025.

**Limits:** that split is arithmetic and doesn't show why investors paid more. The part about survival is my own explanation, and the shares were also helped by low interest rates and by a market that liked chip companies. AMD's equity is an accounting figure, and the company said in its report for 2015 that it had enough cash for the next twelve months.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit), [gross margin docs](/projects/financetoolkit/docs/ratios/gross-margin)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** John Campbell, Jens Hilscher and Jan Szilagyi, "[In Search of Distress Risk](https://www.nber.org/papers/w12362){:target="_blank"}" (Journal of Finance, 2008), on which companies fail and what their shares return. AMD, "[Form 10-K for 2015](https://www.sec.gov/Archives/edgar/data/2488/000000248816000111/amd-12262015x10k.htm){:target="_blank"}", for how the company described its own risks at the lowest point.

{% include ft-charts-script.html %}

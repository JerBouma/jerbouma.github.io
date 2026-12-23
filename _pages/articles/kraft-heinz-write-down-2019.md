---
title: "Kraft Heinz's 2019 Write-Down: The Brands Were Worth Less"
seo_title: "Kraft Heinz's $15.4 Billion Write-Down of 2019 Explained"
date: 2032-03-09 15:00:00 +0100
last_modified_at: 2032-11-02
permalink: /articles/kraft-heinz-write-down-2019
excerpt: "In February 2019 Kraft Heinz wrote down brands such as Kraft and Oscar Mayer, and parts of its business, by $15.4 billion and cut its dividend. Its shares lost 27% the next day, and at the end of 2025 they were worth a third of their first price."
description: "Kraft Heinz's $15.4 billion write-down of February 2019: goodwill and brands on the balance sheet, the dividend cut, the SEC case and the share price to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Most of what Kraft Heinz owned was the value of its brands, set at the price paid for them in 2015. Four years later it had to say what they were really worth."
cover:
  image: /assets/images/articles/kraft-heinz-write-down-2019/cover.jpg
  alt: "A black and white photograph of a large factory hall with wooden beams, where women in white caps and long aprons sit on stools at rows of can making machines, with crates of tin parts beside them."
  credit: "Interior of the H. J. Heinz can factory, published 1909, Seattle Public Library, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Can_factory_interior,_published_1909.jpg"
  position: "50% 60%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the evening of Thursday 21 February 2019 Kraft Heinz, the maker of Heinz ketchup, Kraft macaroni and cheese and Oscar Mayer hot dogs, published its results for 2018. They held three pieces of bad news at once. It wrote down the value of its Kraft and Oscar Mayer brands and of some of its businesses by $15.4 billion, it said that the US Securities and Exchange Commission was looking into its purchasing accounts,[^results] and it cut its dividend by more than a third.[^dividend] The next day its shares lost 27%.

A write-down lowers the value of something in a company's accounts and costs no cash. So why did this one cost the shareholders a quarter of their money in a day? Because with it the company admitted that its brands would earn less than it had paid for them, and that the plan behind the merger of 2015, cutting costs to grow profits, had run out of room. It is a useful case for anyone reading a balance sheet full of brands and goodwill, because those numbers only show the price that was once paid. I use Kraft Heinz's accounts from 2015 to 2025 and its share price from its first day of trading in July 2015 to the end of 2025, next to the S&P 500.

## A Merger Built on Cutting Costs

The story starts in 2013, when Berkshire Hathaway, Warren Buffett's company, and 3G Capital, a Brazilian investment firm, bought H.J. Heinz for about $28 billion including its debt.[^heinz] 3G was known for zero-based budgeting: every cost has to be justified again from zero each year, from factories down to the travel budget. In March 2015 Heinz agreed to merge with Kraft Foods Group, and Kraft's shareholders received a special dividend of $16.50 a share, paid for by Berkshire and 3G.[^merger] The merged company started trading in New York in July 2015.

Kraft and Heinz sold old, well-known brands that grew slowly, so any extra profit had to come from running them for less. For two years that raised profits, while sales did not move at all:

{% capture code_sales %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KHC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().astype(float)

# revenue in billions of dollars and operating income as a share of revenue, 2016 to 2025
revenue = income.loc["Revenue", "2016":"2025"] / 1e9
operating_margin = (income.loc["Operating Income"] / income.loc["Revenue"]).loc["2016":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="khw-sales" src="/assets/data/article-charts.json" label="Operating margin and revenue of Kraft Heinz, 2016 to 2025" code=code_sales mcp="What were the yearly revenue and operating income of Kraft Heinz (KHC) from 2016 to 2025, from FinancialModelingPrep?" %}

**Kraft Heinz kept about 21 cents of operating profit from every dollar of sales in 2016 and about 26 cents in 2017, on the same $26 billion of sales.** The operating margin is what is left of each dollar of sales after the costs of making and selling its products and running the business. Unilever, a far larger maker of food and soap, kept about 15 cents. Investors rewarded that difference: the highest close of the shares came on 17 February 2017, the day Kraft Heinz made its offer for Unilever. Unilever said no, and Kraft Heinz withdrew two days later (see [the article on that bid](/articles/unilever-kraft-heinz-bid-2017)).

Without Unilever to take over, there was nothing new to cut. My reading is that the cuts had also reached the spending that keeps a brand alive, such as advertising and new products, at a time when shoppers in the US were moving to fresher food and to the cheaper own brands of the supermarkets. The data shows that sales stood still, but not why.

## Nearly Nine Tenths of Its Assets Were Brands

When one company buys another, it puts the brands it bought on its balance sheet at what they were worth on the day of the deal, as intangible assets. Whatever it paid on top of everything it can name becomes goodwill. Neither is written down year by year like a factory. Instead the company has to test them each year against the cash the brands are expected to earn, and write them down when that falls short. For a merger as large as this one, the result was a balance sheet made almost entirely of the price paid in 2015:

{% capture code_brands %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KHC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance_sheet = toolkit.get_balance_sheet_statement().astype(float)

# goodwill and intangible assets in billions of dollars at the end of each year, 2015 to 2025
goodwill = balance_sheet.loc["Goodwill", "2015":"2025"] / 1e9
intangibles = balance_sheet.loc["Intangible Assets", "2015":"2025"] / 1e9
share_of_assets = (goodwill + intangibles) / (balance_sheet.loc["Total Assets", "2015":"2025"] / 1e9)
```
{% endcapture %}
{% include ft-chart.html id="khw-brands" src="/assets/data/article-charts.json" label="Goodwill and intangible assets of Kraft Heinz in billions of dollars, 2015 to 2025" code=code_brands mcp="What were the yearly goodwill, intangible assets and total assets of Kraft Heinz (KHC) from 2015 to 2025, from FinancialModelingPrep?" %}

**At the end of 2017 goodwill and brands were about $104 billion, close to 87% of everything Kraft Heinz owned.** The factories, the stock in its warehouses and its cash were the small part. With so much of the balance sheet in brands, the yearly test of their value carried a lot of weight: if the brands earned a little less than was assumed in 2015, a large part of the balance sheet would have to go.

That is what happened at the end of 2018. Kraft Heinz lowered the value of its Kraft and Oscar Mayer trademarks and the goodwill of its refrigerated foods business in the US and its Canadian grocery business. That brought goodwill and brands down to about $86 billion. The figure kept falling after that, and at the end of 2025 goodwill and brands were about $60 billion, still almost three quarters of the company's assets.

## The Shares Fell 27% in a Day

The results came out after the market had closed. Next to the write-down, Kraft Heinz lowered its quarterly dividend from 62.5 cents to 40 cents a share and said that it had received a subpoena from the SEC in October 2018 about the accounts of its purchasing department. It also had to correct its costs by $25 million.[^results] The shares opened the next morning far lower:

{% capture code_day %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KHC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-11-01", end_date="2019-06-30", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["KHC", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 21 February 2019, the day the results came out after the close
rebased = close.loc["2018-12-03":"2019-06-28"]
rebased = rebased / rebased.loc["2019-02-21"] * 100
```
{% endcapture %}
{% include ft-chart.html id="khw-day" src="/assets/data/article-charts.json" label="Share price of Kraft Heinz against the S&P 500, 21 February 2019 = 100, December 2018 to June 2019" code=code_day mcp="What were the daily closing prices of Kraft Heinz (KHC) and the S&P 500 (^GSPC) from 3 December 2018 to 28 June 2019?" %}

**Kraft Heinz's shares fell 27% on Friday 22 February 2019, from about $48 to about $35, on a day the S&P 500 rose.** They kept falling in the weeks after. On the Monday Buffett told CNBC: "We overpaid for Kraft."[^buffett]

The money for the brands had been spent in 2015, so what changed on that Friday was that shareholders stopped believing the brands would grow into their price. The lower dividend said the same thing in cash, and the SEC subpoena raised doubts about the cost savings behind the margin. In my view the three together explain the fall better than the size of the write-down alone, though a share price can't say which of them weighed most.

## The Write-Down Did Not End It

The SEC case took two more years. In June 2019 Kraft Heinz corrected its earlier accounts to take out $208 million of cost savings that should not have been booked, spread over nearly 300 deals with suppliers. In September 2021 it paid a $62 million penalty to settle the charges.[^sec] The savings at issue were small next to the write-down, but the case showed that part of the savings had been on paper.

Sales did not grow over the following years. Kraft Heinz had about $26 billion of revenue in 2016 and about $25 billion in 2025. In the middle of 2025 it wrote down its brands and goodwill again, by about $9 billion this time. In September it said it would split itself into two companies. One would get Heinz ketchup, Philadelphia cream cheese and Kraft macaroni and cheese, the other North American groceries such as Oscar Mayer and Kraft Singles.[^split] The shares never came back to their price before the results:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KHC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-06-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["KHC", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 6 July 2015, the first trading day of the merged company
rebased = close.loc["2015-07-06":"2025-12-31"].dropna()
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="khw-price" src="/assets/data/article-charts.json" label="Share price of Kraft Heinz against the S&P 500, 6 July 2015 = 100" code=code_price mcp="What were the daily closing prices of Kraft Heinz (KHC) and the S&P 500 (^GSPC) from 6 July 2015 to 31 December 2025?" %}

**On 31 December 2025 Kraft Heinz's shares closed at about $24, a third of their first close in July 2015, while the S&P 500 had more than tripled.** These are prices without dividends, which Kraft Heinz kept paying at the lower rate of 2019. A shareholder who bought at that first close and received the roughly $20 a share paid since then was still down about two fifths at the end of 2025.

What I take from it is that goodwill and brand values are the price of a past deal. They are only lowered once the company accepts that the price was too high, often years after the sales have stopped growing. At Kraft Heinz the flat sales were visible from 2016, while the write-down came at the end of 2018.

## Then and Now: Warner Bros. Discovery Wrote Down Its TV Networks

Warner Bros. Discovery went through the same thing in 2024. It was formed in April 2022, when AT&T's WarnerMedia, the owner of HBO, CNN and the Warner Bros. film studio, merged with Discovery, the owner of cable channels such as Discovery and Food Network. Like Kraft Heinz, it came out of the deal with a balance sheet full of goodwill and brands, a lot of debt, and businesses that were not growing, in this case television channels that were losing viewers to streaming. On 7 August 2024 it wrote down the goodwill of its TV networks by $9.1 billion. It pointed to the gap between what the stock market said the company was worth and the value in its own accounts (its book value), to the weak market for TV advertising and to the uncertain renewal of sports rights such as those of the NBA.[^wbd] By then the shares had already done most of the falling:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["WBD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-04-01", end_date="2024-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["WBD", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 11 April 2022, the first trading day of Warner Bros. Discovery
rebased = close.loc["2022-04-11":"2024-12-31"].dropna()
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="khw-then-now" src="/assets/data/article-charts.json" label="Share price of Warner Bros. Discovery against the S&P 500, 11 April 2022 = 100, to December 2024" code=code_then_now mcp="What were the daily closing prices of Warner Bros. Discovery (WBD) and the S&P 500 (^GSPC) from 11 April 2022 to 31 December 2024?" %}

**On the day before the write-down Warner Bros. Discovery's shares were about 69% below their first close, and the next day they lost another 9%.** That is a much smaller fall than Kraft Heinz's, and my reading is that the market had marked down the value of the networks long before the accounts did. There was no dividend to cut. By the end of 2024 the shares had risen again, after the company said in December that it would put its cable channels and its streaming and studio businesses into two separate divisions. They were still worth less than half of their first price.

What I would watch at companies like these is goodwill and brands as a share of total assets next to the growth of sales, and the company's market value next to its book value. When the brands make up most of the assets, sales stay flat and the market values the whole company at less than its book value, a write-down usually follows, and often after the share price has already fallen.

[^results]: [Kraft Heinz, "Kraft Heinz Reports Fourth Quarter and Full Year 2018 Results", 21 February 2019](https://news.kraftheinzcompany.com/press-releases-details/2019/Kraft-Heinz-Reports-Fourth-Quarter-and-Full-Year-2018-Results/default.aspx){:target="_blank"}
[^dividend]: [Fortune, "Kraft Heinz stock plunges after SEC probe and $15 billion write-down", 21 February 2019](https://fortune.com/2019/02/21/kraft-heinz-stock-sec-probe/){:target="_blank"}
[^heinz]: [Berkshire Hathaway, 3G Capital and H.J. Heinz, press release on the agreement to buy Heinz, 14 February 2013, filed with the US Securities and Exchange Commission](https://www.sec.gov/Archives/edgar/data/0001067983/000119312513060036/d487537dex991.htm){:target="_blank"}
[^merger]: [H.J. Heinz and Kraft Foods Group, press release on the merger, 25 March 2015, filed with the US Securities and Exchange Commission](https://www.sec.gov/Archives/edgar/data/0001545158/000119312515104004/d895300dex991.htm){:target="_blank"}
[^buffett]: [CNBC, "Buffett says Berkshire Hathaway overpaid for Kraft following last week's stock plunge", 25 February 2019](https://www.cnbc.com/2019/02/25/buffett-says-berkshire-hathaway-overpaid-for-kraft-following-last-weeks-stock-plunge.html){:target="_blank"}
[^sec]: [US Securities and Exchange Commission, "SEC Charges The Kraft Heinz Company and Two Former Executives for Engaging in Years-Long Accounting Scheme", 3 September 2021](https://www.sec.gov/news/press-release/2021-174){:target="_blank"}
[^split]: [Al Jazeera, "Kraft Heinz to split into two companies as financial struggles mount", 2 September 2025](https://www.aljazeera.com/economy/2025/9/2/kraft-heinz-to-split-into-two-companies-as-financial-struggles-mount){:target="_blank"}
[^wbd]: [Warner Bros. Discovery, "Warner Bros. Discovery Reports Second-Quarter 2024 Results", 7 August 2024](https://wbd.com/warner-bros-discovery-reports-second-quarter-2024-results){:target="_blank"}

### Data and method

**Source:** Kraft Heinz's (KHC) yearly accounts for 2015 to 2025 and its daily closing prices from 6 July 2015 to 31 December 2025, with the S&P 500 (^GSPC), are from FinancialModelingPrep, as are Kraft Heinz's dividends and the daily closing prices of Warner Bros. Discovery (WBD) from 11 April 2022 to 31 December 2024. The merger, the results of February 2019, the SEC case, the split and the Warner Bros. Discovery events follow the sources above.

**How the series is built:** Kraft Heinz reports in dollars, and its financial year ends on the last Saturday of December. Its accounts before July 2015 are those of Heinz alone, which was the buyer in the merger for accounting purposes, so the balance sheet starts at the end of 2015 and the income statement in 2016, the first full year of the merged company. The operating margin is reported operating income divided by revenue, after write-downs. Goodwill and intangible assets are the values at the end of each year. Prices are without dividends, as adjusted by FinancialModelingPrep, and there is no price for Kraft Heinz before 6 July 2015, as Heinz was privately owned from 2013.

**What I did to it:** the price series are set to 100 at a stated close: 21 February 2019 for the day of the results, 6 July 2015 for the whole history and 11 April 2022 for Warner Bros. Discovery. Kraft Heinz closed at $48.18 on 21 February 2019 and $34.95 on 22 February (-27.5%; S&P 500 +0.6%), and at $72.96 on 6 July 2015, $96.65 on 17 February 2017 (its highest close) and $24.25 on 31 December 2025, when the S&P 500 stood at 330.9 on the same base. Dividends after 6 July 2015 came to $20.20 a share up to the end of 2025; with the last price that is $44.45, or 39% less than the first close, without reinvesting them. Goodwill and intangible assets were $104.3 billion of $120.1 billion of total assets at the end of 2017 (86.8%), $86.0 billion at the end of 2018 and $59.7 billion of $81.8 billion at the end of 2025 (73.0%). Revenue was $26.3 billion in 2016 and $24.9 billion in 2025; the operating margin was 21.3% in 2016, 25.8% in 2017 and 12.3% in 2019. The write-down of 2025 is estimated from the fall in goodwill and intangible assets between the end of 2024 and the end of 2025. Warner Bros. Discovery stood at 31.1 on 7 August 2024, fell 9.0% on 8 August and stood at 42.7 on 31 December 2024; the long price charts show the last close of each week.

**Limits:** the accounts are those FinancialModelingPrep reports, and Kraft Heinz restated its earlier years in June 2019; the $208 million involved is small next to the figures shown. Write-downs are judgements by the company and its auditors, so their timing says as much about when the company chose to accept a lower value as about when the value fell. A share price moves with the market and interest rates as much as with one announcement, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Kevin K. Li and Richard G. Sloan (2017), ["Has goodwill accounting gone bad?"](https://doi.org/10.1007/s11142-017-9401-7){:target="_blank"}, Review of Accounting Studies, on how late goodwill write-downs come after the value has fallen, and Ray Ball and Philip Brown (1968), ["An Empirical Evaluation of Accounting Income Numbers"](https://doi.org/10.2307/2490232){:target="_blank"}, Journal of Accounting Research, the classic study showing that share prices move before the accounts report the news.

{% include ft-charts-script.html %}

---
title: "Walmart's Growth Decades: How It Passed Sears"
seo_title: "Walmart's Rise to the Largest Retailer: Sales, Margins, Shares"
date: 2029-08-28 15:00:00 +0200
last_modified_at: 2028-06-27
permalink: /articles/walmart-growth-decades
excerpt: "Walmart passed Sears as the largest retailer in America in the year to January 1991, with sales of $32.6 billion. It kept less of every dollar than its rivals, sold its goods faster, and its shares rose more than a thousandfold from 1976 to 1999."
description: "How Walmart became the largest retailer: sales from 1985, thin gross margins and high return on equity against Dayton Hudson, and its share price from 1976."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For a hundred years Sears was where America went shopping. A discounter that started in the small towns of Arkansas, where the big chains did not bother to build, took over that role in less than three decades."
cover:
  image: /assets/images/articles/walmart-growth-decades/cover.jpg
  alt: "A brick corner building and a white shopfront with the sign Walton's 5-10 on a town square at dusk, with cars parked along the street."
  credit: "Terry Block Building and Walton's 5&10 on the square in Bentonville, Arkansas, photo by Brandonrush, October 2026, CC0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Downtown_Bentonville_at_Blue_Hour.jpg"
  position: "50% 55%"
  creator: "Brandonrush"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In February 1991 Time magazine told its readers that Sears, for a century the giant of American retailing, was no longer the largest retailer in the country. Walmart had passed it, "a onetime backwoods bargain barn" from Arkansas whose sales ten years earlier had been less than an eighth of those of Sears.[^time]

How does a discounter from small towns outgrow Sears in a decade? Walmart charged less than its rivals and kept less of every dollar it took in, but it sold its goods so quickly that it earned far more on its shareholders' money than they did, and that money paid for the next stores. The figures here are Walmart's accounts from the year to January 1986, those of Dayton Hudson, the company that later became Target, and Walmart's share price from 1976.

## Stores Where Nobody Else Would Build

Sam Walton ran a variety store, Walton's 5-10, on the square in Bentonville, Arkansas, before he opened the first Walmart in the nearby town of Rogers on 2 July 1962.[^history] The large chains built their stores in cities and suburbs. Walton went to towns of a few thousand people, where a big discount store had no competition at all, and then to the next town down the road.

The stores came in clusters. Each one stood no more than a day's drive from a large warehouse, so the company's own trucks could keep the shelves full. In 1987 the company put up a satellite network that linked every store to the head office, which meant that Bentonville knew each day what had sold and what had to be sent. Around 1990 it ran the business with overhead costs of about 16 cents for every dollar of sales, where Sears needed 29 cents.[^time] Low costs allowed low prices, and low prices brought in shoppers from all the towns around.

## Past Sears in Five Years

Walmart went public in 1970 to pay for new stores, and in 1983 it added Sam's Club, a warehouse club that sold in bulk to small businesses and families. Sales grew every year, and until the middle of the 1990s each year added more than the one before:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# Walmart's fiscal year ends on 31 January, so the year to January 2026 needs an end date after it
toolkit = Toolkit(["WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2026-01-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue in billions of dollars per fiscal year from February to January, labelled by the year in which it starts
revenue = income["Revenue"].loc["1985":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="wmt-revenue" src="/assets/data/article-charts.json" label="Revenue of Walmart in billions of dollars per fiscal year from February to January, 1985 to 2000 and 1985 to 2025" code=code_revenue mcp="What was the revenue of Walmart (WMT) in each fiscal year from 1985 to 2025?" %}

**In the year to January 1991 Walmart sold $32.6 billion of goods, almost four times as much as five years earlier, and enough to pass Sears.** By then the company was moving past its small towns. In 1988 it opened its first Supercenter, a discount store and a supermarket under one roof, and in 1991 it went abroad with a Sam's Club in Mexico City, together with a Mexican retailer.[^history] Groceries are bought every week, so they brought the same shoppers back far more often than clothes or garden tools did.

The growth did not stop at Sears. In the year to January 2026 Walmart's revenue was $713 billion, about 22 times what it sold in the year it took the top place.

## Less on Every Sale, More on the Capital

The gross margin is what a retailer keeps of each dollar of sales after paying for the goods it sold. It has to cover the stores, the wages and the trucks, and what is left of it is profit. Walmart kept less of each sale than Dayton Hudson, which ran the Target discount stores next to its department stores, in every one of these years:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["WMT", "TGT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2026-01-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# gross margin and return on equity (on average equity) per fiscal year, tickers as columns
gross = toolkit.ratios.get_gross_margin().T
roe = toolkit.ratios.get_return_on_equity().T
gross.index = gross.index.astype(str)
roe.index = roe.index.astype(str)

gross = gross.loc["1985":"2000"]
roe = roe.loc["1985":"2000"]
```
{% endcapture %}
{% include ft-chart.html id="wmt-margin" src="/assets/data/article-charts.json" label="Gross margin and return on equity of Walmart and Dayton Hudson (Target) per fiscal year, 1985 to 2000" code=code_margin mcp="What were the gross margin and return on equity of Walmart (WMT) and Target (TGT) in each fiscal year from 1985 to 2000?" %}

The return on equity is a company's profit as a share of the money its shareholders have put in and left in the business. On this measure Dayton Hudson came out behind. Every dollar that Walmart had in stores, stock and trucks brought in about $2.80 of sales a year, against less than $1.90 at Dayton Hudson, because its shelves emptied and were refilled so much faster.

**From 1985 to 2000 Walmart kept about 5 cents less of each dollar of sales than Dayton Hudson, and it still earned more than half as much again on its shareholders' money.** Walmart's own gross margin also slipped over these years, as it kept its prices low while it grew, and most of the profit it held on to went into new stores. Part of the gap with Dayton Hudson comes from the department stores that it also owned, which charge more and sell more slowly than any discount chain.

## Growth Slowed After Walton

Sam Walton died in April 1992, shortly after President Bush had given him the Medal of Freedom.[^bush] He had handed the day-to-day running of the company to David Glass in 1988, and after his death his eldest son Rob became chairman. Investors had paid for growth all through the 1980s, and they did not take it well when it slowed:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Walmart and the S&P 500, fetched ten years at a time
parts = []
for first in range(1976, 2026, 10):
    daily = Toolkit(["WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{first}-01-01", end_date=f"{first + 9}-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(daily.get_historical_data()["Close"][["WMT", "Benchmark"]])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)
close = close.loc[:"2025-12-31"]

# 2 January 1976, the first close in the data, set to 100
price = close / close.loc["1976-01-02"] * 100
```
{% endcapture %}
{% include ft-chart.html id="wmt-price" src="/assets/data/article-charts.json" label="Daily closing price of Walmart and the S&P 500 with 2 January 1976 set to 100, 1976 to 2000 and 1976 to 2025" code=code_price mcp="What were the closing prices of Walmart (WMT) and the S&P 500 (^GSPC) on 2 January 1976, 18 December 1992, 3 January 1995, 28 December 1999 and 31 December 2025?" %}

In the middle of the 1990s Walmart's sales grew far more slowly than before. Its operating profit, what is left after the costs of running the business, fell to about 4 cents on each dollar of sales. The shares lost more than a third of their value between the end of 1992 and the start of 1995, in years when the S&P 500 went up. The Supercenters and the stores abroad got growth going again, and from the end of 1996 to the end of 1999 the share price rose about sixfold.

**At its peak on 28 December 1999 a Walmart share was worth about 1,400 times its price at the start of 1976, against 16 times for the S&P 500.**

That price had run ahead of the business. Walmart's sales kept rising after 2000, but the shares did not close above their 1999 peak again until the summer of 2012. On 31 December 2025 a share was worth about 6,600 times its 1976 price, and the S&P 500 about 75 times, both without dividends.

## Then and Now: Amazon Passed Walmart

Three decades later Walmart was the one being caught. Amazon started out selling books online in 1995. Like Walmart before it, the company sold for less, built its own warehouses and delivery network, and put its profits back into growth for many years. Its revenue came closer every year:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# Walmart's fiscal year ends on 31 January, Amazon's on 31 December
walmart = Toolkit(["WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2026-01-31", convert_currency=False, enforce_source="FinancialModelingPrep")
amazon = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

walmart_income = walmart.get_income_statement().T.astype(float)
amazon_income = amazon.get_income_statement().T.astype(float)

# revenue in billions of dollars, 2015 to 2025
revenue = pd.DataFrame({"Amazon": amazon_income["Revenue"] / 1e9, "Walmart": walmart_income["Revenue"] / 1e9})
revenue.index = revenue.index.astype(str)
revenue = revenue.loc["2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="wmt-then-now" src="/assets/data/article-charts.json" label="Revenue of Amazon and Walmart in billions of dollars per fiscal year, 2015 to 2025" code=code_then_now mcp="What was the revenue of Amazon (AMZN) and Walmart (WMT) in each fiscal year from 2015 to 2025?" %}

**Amazon's revenue of $716.9 billion in 2025 passed Walmart's $713.2 billion for the year to January 2026, the first time it was the larger of the two.**[^npr] Much of that lead came from Amazon's cloud computing business, which rents out computing power to other companies and has nothing to do with shops. Walmart itself kept about 4 cents of every dollar of sales as operating profit in the year to January 2026, close to what it earned in the middle of the 1990s.

Both times, the sales figures crossed only after years in which the challenger grew far faster than the leader. Walmart paid for its growth with a thin margin on goods that sold quickly, and Amazon with a cloud business that earned the money its shops did not. When I look at a retailer, I would watch the return on its shareholders' money next to the gross margin, because a low margin is only a weakness when the goods sit on the shelves.

[^time]: [Time, "Mr. Sam Stuns Goliath", by Janice Castro, 25 February 1991](https://content.time.com/time/subscriber/article/0,33009,972405-1,00.html){:target="_blank"}
[^history]: [Walmart, "Walmart History"](https://corporate.walmart.com/about/history){:target="_blank"}
[^bush]: [The American Presidency Project, George Bush, "Statement on the Death of Samuel M. Walton", 6 April 1992](https://www.presidency.ucsb.edu/documents/statement-the-death-samuel-m-walton){:target="_blank"}
[^npr]: [NPR via OPB, "Amazon dethrones Walmart as the world's biggest company by sales", by Alina Selyukh, 19 February 2026](https://www.opb.org/article/2026/02/19/amazon-dethrones-walmart-as-the-world-s-biggest-company-by-sales/){:target="_blank"}

### Data and method

**Source:** the annual accounts of Walmart (ticker WMT) and Dayton Hudson, later Target (TGT), from the fiscal year to January 1986, the accounts of Amazon (AMZN) from 2015, and the daily share prices of Walmart and the S&P 500 (^GSPC) from 2 January 1976 are from FinancialModelingPrep. Walmart passing Sears follows Time of 25 February 1991. The company's early history and the year David Glass became chief executive (1988) are from Walmart's own history page, Sam Walton's death from President Bush's statement of 6 April 1992, and Amazon passing Walmart from NPR of 19 February 2026.

**How the series is built:** Walmart's and Dayton Hudson's fiscal years run from February to January and are shown under the year in which they start, so 1990 is February 1990 to January 1991 and 2025 is the year to January 2026; Amazon reports calendar years. Gross margin is revenue minus the cost of the goods sold, as a share of revenue; return on equity is net income as a share of the average of shareholders' equity at the start and end of the year, so it starts in the year to January 1987; sales per dollar of assets is revenue divided by total assets at the end of the year. Prices are adjusted for splits and leave out dividends; the S&P 500 is a price index.

**What I did to it:** revenue is in billions of dollars. Walmart's revenue was $8.46 billion in the year to January 1986, $32.60 billion in the year to January 1991, $193.30 billion in the year to January 2001 and $713.16 billion in the year to January 2026. Its revenue grew 13.6%, 12.0% and 12.4% in the three years from February 1995. Its operating margin was 7.3% in the year to January 1986, 4.2% in the year to January 1997 and 4.2% in the year to January 2026. From 1985 to 2000 its gross margin averaged 22.6% against 27.8% for Dayton Hudson and its sales per dollar of assets 2.76 against 1.86, and from 1986 to 2000 its return on equity averaged 25.1% against 16.0%. Prices are set to 100 on 2 January 1976: Walmart stood at 32,367 on 18 December 1992, 20,592 on 3 January 1995 (36.4% lower), 22,426 at the end of 1996, 137,456 on 28 December 1999 and 659,231 on 31 December 2025; the S&P 500 at 1,604 and 7,531 on those last two days. Walmart first closed above its 1999 peak on 29 June 2012. Amazon's revenue was $716.92 billion in 2025.

**Limits:** Sears and Kmart are not in the data, because their shares are no longer listed, so the race with Sears rests on Time's figures. The accounts start with the year to January 1986, so Walmart's growth from its first store to $8 billion of sales is not shown. Dayton Hudson owned department stores until 2000, so its margins are not those of a pure discount chain. Price lines leave out dividends, which understates what a shareholder earned on both lines.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Emek Basker (2007), "[The Causes and Consequences of Wal-Mart's Growth](https://www.aeaweb.org/articles?id=10.1257/jep.21.3.177){:target="_blank"}", Journal of Economic Perspectives 21(3), on what Walmart's spread did to prices, wages and rival stores. John Huey (1989), "[Will Wal-Mart take over the world?](https://fortune.com/1989/01/30/will-walmart-take-over-the-world/){:target="_blank"}", Fortune, 30 January 1989, a profile of the company at the height of its growth, with its distribution centres and its technology.

{% include ft-charts-script.html %}

---
title: "Coca-Cola's 1998 Peak: 16 Years to Get the Price Back"
seo_title: "Coca-Cola's 1998 Stock Peak: Valuation and the Lost Decade"
date: 2029-10-30 15:00:00 +0100
last_modified_at: 2028-08-08
permalink: /articles/coca-cola-1998-peak
excerpt: "In July 1998 investors paid about 53 times earnings for a Coca-Cola share. Its earnings per share more than doubled by 2012, and the share price still needed until October 2014 to pass that record."
description: "Coca-Cola's 1998 stock peak at about 53 times earnings: the share price against the S&P 500, earnings per share from 1990 and why it took 16 years to recover."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "By the summer of 1998 Coca-Cola was the company every investor wanted to own, run for sixteen years by a chief executive who had made shareholders rich. He had died the autumn before."
cover:
  image: /assets/images/articles/coca-cola-1998-peak/cover.jpg
  alt: "The side of a white factory building shaped like an ocean liner, with round porthole windows, a ship's door with rivets, a railing like a deck and a bridge on the roof, behind two trees on an empty street."
  credit: "Coca-Cola Bottling Company, 1334 South Central Avenue, Los Angeles, Historic American Buildings Survey, 1972 to 1977, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:DETAIL-_SHIP_DOORS_AND_PORTHOLE_WINDOWS_-_Coca-Cola_Bottling_Company,_1334_South_Central_Avenue,_Los_Angeles,_Los_Angeles_County,_CA_HABS_CAL,19-LOSAN,31-2.tif"
  position: "50% 55%"
  creator: "Historic American Buildings Survey"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 14 July 1998 Coca-Cola's shares closed at a record. The company was worth about $220 billion, and investors were paying more than fifty times what it had earned per share the year before. Nine months earlier Roberto Goizueta, its chief executive since 1981, had died of lung cancer.[^goizueta] His successor, Douglas Ivester, had been his second in command for years and was expected to carry on in the same way.

What happens to someone who buys a wonderful business at that price? Coca-Cola kept selling more drinks, and by 2012 it earned well over twice as much per share as in 1997. Its share price needed sixteen years to get back to the record. The figures here are Coca-Cola's accounts and its share price from 1990, set against the S&P 500.

## Goizueta Made Shareholders Rich

Goizueta, a chemical engineer who had left Cuba after Fidel Castro came to power, ran Coca-Cola with one aim: to make its shares worth more. In 1986 he put most of the company's American bottling plants into a separate company, Coca-Cola Enterprises, and sold the public a majority of it. Bottling, which means filling and delivering the drinks, needs factories, trucks and a lot of debt. Selling the syrup to the bottlers needs little of either. What stayed with Coca-Cola earned a high return on very little capital, and it grew fast as the company pushed into China, India and Eastern Europe after the fall of the Berlin Wall.

Investors loved it. Warren Buffett's Berkshire Hathaway started buying in 1988 and became its largest shareholder (more on that in [Berkshire Hathaway's long record](/articles/berkshire-hathaway-long-record)). Through the 1990s the shares rose much faster than the market:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

history = toolkit.get_historical_data()
close = history["Close"][["KO", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# 14 July 1998, Coca-Cola's record close, set to 100
price = close / close.loc["1998-07-14"] * 100

# the first close above the record, without and with dividends reinvested
with_dividends = history["Adj Close"]["KO"].dropna()
with_dividends.index = with_dividends.index.astype(str)
back = close.loc["1998-07-15":, "KO"].gt(close.loc["1998-07-14", "KO"]).idxmax()
back_with_dividends = with_dividends.loc["1998-07-15":].gt(with_dividends.loc["1998-07-14"]).idxmax()
```
{% endcapture %}
{% include ft-chart.html id="kop-price" src="/assets/data/article-charts.json" label="Share price of Coca-Cola and the S&P 500, 14 July 1998 = 100, 1990 to 2014 and 1990 to 2025" code=code_price mcp="What were the closing prices of Coca-Cola (KO) and the S&P 500 (^GSPC) on 2 January 1990, 14 July 1998, 10 March 2003, 8 October 2014 and 31 December 2025, from Yahoo Finance?" %}

**From the start of 1990 to the record of July 1998 Coca-Cola's share price rose about nine times, against a bit more than three times for the S&P 500.** Only part of that came from higher profits. The rest came from what investors were willing to pay for them.

That willingness is measured by the price-to-earnings ratio: the share price divided by the profit per share of the last full year. At the end of 1990 it was about 23 for Coca-Cola. At the record of 1998 it was about 53. A buyer at that price would have needed 53 years of the 1997 profit to earn back what the share cost, and was counting on that profit to grow fast for a long time.

## Everything Went Wrong at Once

The profit stopped growing almost as soon as Ivester took over. The Asian financial crisis had begun in the summer of 1997, and in 1998 trouble reached Russia and Brazil. People in the countries hit bought fewer drinks. A strong dollar also made what Coca-Cola earned abroad worth less once it was turned back into dollars, and the company later put that loss at about 9% of its operating income in 1998.[^1999] Profits fell for the first time in years:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2005-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue and net income in billions of dollars
profit = income[["Revenue", "Net Income"]].loc["1990":"2005"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="kop-profit" src="/assets/data/article-charts.json" label="Net income and revenue of Coca-Cola, 1990 to 2005" code=code_profit mcp="What were the revenue and net income of Coca-Cola (KO) in each year from 1990 to 2005?" %}

Then came June 1999. About a hundred schoolchildren in Belgium fell ill after drinking Coke, and Belgium and France stopped the sale of drinks from several of its plants. Some 14 million cases were taken back across five countries.[^belgium] At the end of the year the company cut the value of bottling plants and other assets in its books by $813 million, most of them at bottlers in Russia, the Caribbean and the Middle and Far East, where it no longer expected the sales it had planned for.[^1999]

In December 1999 Ivester told the board he would step down, a few days after Buffett and Herbert Allen, two of its most powerful directors, had told him they had lost confidence in him.[^ivester] His successor, Douglas Daft, announced in January 2000 that about 6,000 jobs would go, 2,500 of them at the head office in Atlanta.[^jobs] **Net income fell from about $4.1 billion in 1997 to $2.2 billion in 2000, while revenue barely moved.** Much of the drop in 1999 and 2000 came from such write-downs and the cost of the job cuts. The business underneath still sold more drinks each year, just not as fast as the share price had assumed.

## Sixteen Years Back to the Record

From 2001 the profits came back, and they kept growing for a decade. The share price did not follow:

{% capture code_eps %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["KO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# diluted earnings per share
eps = income["Net Income"] / income["Weighted Average Shares Diluted"]

# last closing price of each year
prices = Toolkit(["KO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-02", end_date="2025-12-31", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"]["KO"].dropna()
close.index = close.index.astype(str)
year_end = close.groupby(close.index.str[:4]).last()

# both set to 100 in 1997
both = pd.DataFrame({"Earnings per share": eps / eps["1997"] * 100, "Share price": year_end / year_end["1997"] * 100}).loc["1990":"2025"]

# price to earnings: price divided by the earnings per share of the last full year
pe_peak = close.loc["1998-07-14"] / eps["1997"]
pe_2012 = year_end["2012"] / eps["2012"]
pe_2025 = year_end["2025"] / eps["2025"]
```
{% endcapture %}
{% include ft-chart.html id="kop-eps" src="/assets/data/article-charts.json" label="Earnings per share and year-end share price of Coca-Cola, 1997 = 100, 1990 to 2012 and 1990 to 2025" code=code_eps mcp="What were the net income, diluted weighted average shares and last closing price of each year of Coca-Cola (KO) from 1990 to 2025?" %}

**By 2012 Coca-Cola earned about 2.4 times as much per share as in 1997, and its share price was about where it had been at the end of 1997.** All of that growth in profit was cancelled out by a falling price-to-earnings ratio. At the record it had been about 53, and at the end of 2012 it was about 18. In March 2003, at its lowest, the share was worth less than half of its 1998 price.

The price passed the record of July 1998 on 8 October 2014, more than sixteen years later. Coca-Cola paid a dividend all that time, and a shareholder who put it back into the shares was back at the record value in March 2011, three and a half years sooner. Over the same sixteen years the S&P 500, without its dividends, ended about two thirds higher than in July 1998. Microsoft went through the same thing in the same years, with earnings that tripled and a share price that stood still ([Microsoft's lost decade](/articles/microsoft-lost-decade)).

At the end of 2025 a Coca-Cola share cost about 23 times its earnings of that year, far closer to the ratio of 1990 than to that of the record. The company was worth about $300 billion. Its share price was about 60% above the record of 1998, while the S&P 500 was almost six times its level of that day.

## Then and Now: Novo Nordisk After 2024

The same thing happened to Novo Nordisk, the Danish maker of the diabetes and obesity drugs Ozempic and Wegovy. It had become the most valuable company in Europe in September 2023,[^novo] and on 25 June 2024 its shares closed at a record of about 55 times its earnings of 2023. In December 2024 a new obesity drug, CagriSema, did less well in a trial than the company had promised,[^cagrisema] and in July 2025 it cut its forecast for the year and named a new chief executive.[^outlook] Each time the shares lost about a fifth in a day:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NOVO-B.CO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-01-02", end_date="2025-12-31", benchmark_ticker="^OMXC25", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["NOVO-B.CO", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# 25 June 2024, Novo Nordisk's record close, set to 100
price = close / close.loc["2024-06-25"] * 100

# diluted earnings per share in Danish kroner
statements = Toolkit(["NOVO-B.CO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T.astype(float)
income.index = income.index.astype(str)
eps = (income["Net Income"] / income["Weighted Average Shares Diluted"]).loc["2019":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="kop-then-now" src="/assets/data/article-charts.json" label="Share price of Novo Nordisk and the OMX Copenhagen 25, 25 June 2024 = 100, 2023 to 2025, and its earnings per share, 2019 to 2025" code=code_then_now mcp="What were the closing prices of Novo Nordisk (NOVO-B.CO) and the OMX Copenhagen 25 (^OMXC25) on 25 June 2024 and 30 December 2025, and Novo Nordisk's net income and diluted weighted average shares in each year from 2019 to 2025?" %}

**From its record of June 2024 to the end of 2025 Novo Nordisk's share price fell by about two thirds, while its earnings per share rose by about a quarter from 2023 to 2025.** At the end of 2025 the shares cost about 14 times that year's earnings. The Danish market as a whole was less than a tenth lower over the same months.

Neither company stopped making money. In both cases the price assumed that fast growth would last many more years than it did. When growth slowed, the price-to-earnings ratio came down, and new profit could not quickly make up for that. The number I would watch for this is the price-to-earnings ratio next to the growth that would justify it: at 50 times earnings, a company has to grow fast for a long time just to keep its share price where it is.

[^goizueta]: [Deseret News, "Coca-Cola chairman Goizueta dies at 65", 19 October 1997](https://www.deseret.com/1997/10/19/19340386/coca-cola-chairman-goizueta-dies-at-65/){:target="_blank"}
[^1999]: [The Coca-Cola Company, 1999 annual report, financial review (exhibit 13.1 to the Form 10-K, filed with the SEC on 9 March 2000)](https://www.sec.gov/Archives/edgar/data/21344/000002134400000009/0000021344-00-000009-index.html){:target="_blank"}
[^belgium]: [The Wall Street Journal, report on the recall in Europe, 29 June 1999 (copy at the University of Pittsburgh)](https://sites.pitt.edu/~mitnick/EBEweb/ColastainsWSJ6_29_99.html){:target="_blank"}
[^ivester]: [Fortune, "What really happened at Coke", 21 November 2012](https://fortune.com/2012/11/21/what-really-happened-at-coke){:target="_blank"}
[^jobs]: [Computerworld, "IT Projects Part of Coca-Cola Realignment", 31 January 2000](https://www.computerworld.com/article/1368538/it-projects-part-of-coca-cola-realignment.html){:target="_blank"}
[^novo]: [Fortune, "Ozempic maker Novo passes LVMH as Europe's biggest firm", 1 September 2023](https://fortune.com/2023/09/01/ozempic-novo-nordisks-lvmh-most-valuable-european-company/){:target="_blank"}
[^cagrisema]: [Pharmaphorum, "Novo Nordisk sheds billions in value on obesity data", 22 December 2024](https://pharmaphorum.com/news/novo-nordisk-sheds-billions-value-obesity-data){:target="_blank"}
[^outlook]: [Euronews, report on the lowered outlook of Novo Nordisk, 29 July 2025](https://www.euronews.com/2025/07/29/novo-nordisk-shares-plummet-over-20-on-weight-loss-drug-sale-slump){:target="_blank"}

### Data and method

**Source:** the annual accounts of Coca-Cola (ticker KO) from 1990 and of Novo Nordisk (NOVO-B.CO) from 2019 are from FinancialModelingPrep. Daily closing prices of Coca-Cola and the S&P 500 (^GSPC) from 2 January 1990, and of Novo Nordisk and the OMX Copenhagen 25 (^OMXC25) from January 2023, are from Yahoo Finance. The events follow Coca-Cola's 1999 annual report, Deseret News, The Wall Street Journal, Fortune and Computerworld, and for Novo Nordisk Fortune, Pharmaphorum and Euronews.

**How the series is built:** earnings per share are net income divided by the average number of diluted shares in the year. The price-to-earnings ratio is the share price divided by the diluted earnings per share of the last full year. Share prices are closing prices adjusted for later splits, without dividends, on both sides of each comparison; the dividend-reinvested date uses Yahoo Finance's adjusted close.

**What I did to it:** prices are set to 100 on Coca-Cola's record close of 14 July 1998 and Novo Nordisk's record close of 25 June 2024; earnings per share and year-end price to 100 in 1997. Coca-Cola's price was 9.0 times its level of 2 January 1990 at the record, against 3.3 times for the S&P 500. At the low of 10 March 2003 it was 57.8% below the record, while the S&P 500 was 31.4% lower. At the end of 2012 it was 17.6% below the record and the S&P 500 21.1% above. Diluted earnings per share were $0.82 in 1997, $1.97 in 2012 and $3.04 in 2025; the price-to-earnings ratio was 23.2 at the end of 1990, 53.6 at the record, 18.4 at the end of 2012 and 23.0 at the end of 2025. At the end of 2025 the price was 1.59 times the record, 3.34 times with dividends reinvested, and the S&P 500 5.81 times. Novo Nordisk's earnings per share were DKK 18.62 in 2023 and DKK 23.03 in 2025; its price-to-earnings ratio was 55.2 at the record and 14.1 at the end of 2025, when its share was 68.4% below the record and the OMX Copenhagen 25 8.6% lower.

**Limits:** Coca-Cola's share counts before 1990 are inconsistent in the data, so the accounts start in 1990. One-off items move single years of earnings: charges in 1999, 2000, 2002 and 2017 and a gain in 2010, so the ratios in the text use years without large one-off items where possible and the chart's note names them. Market values are the price times the average diluted share count of the year.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Jeremy Siegel (1998), "Valuing Growth Stocks: Revisiting the Nifty-Fifty", AAII Journal, on what the most loved growth stocks of the early 1970s returned to those who bought them at the top.

{% include ft-charts-script.html %}

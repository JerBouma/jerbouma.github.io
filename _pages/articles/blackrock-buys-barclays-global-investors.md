---
title: "BlackRock Buys Barclays Global Investors: Revenue Up 70%"
seo_title: "BlackRock Buys Barclays Global Investors, 2009 to 2025"
date: 2034-08-08 15:00:00 +0200
last_modified_at: 2034-08-08
permalink: /articles/blackrock-buys-barclays-global-investors
excerpt: "In 2009 BlackRock bought Barclays Global Investors and its iShares funds. The money it managed rose two and a half times, yet its revenue rose by about 70%, because index funds charge so little."
description: "How BlackRock's purchase of Barclays Global Investors and iShares in 2009 changed its assets, revenue, earnings per share and share price, with data to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the spring of 2009 Barclays needed capital and put its fund business up for sale. BlackRock, a firm then known for bond funds, bought all of it, including the iShares funds that track an index."
cover:
  image: /assets/images/articles/blackrock-buys-barclays-global-investors/cover.jpg
  alt: "A pale office tower with rows of dark windows against a deep blue sky in downtown San Francisco, seen from the street."
  credit: "45 Fremont Center, San Francisco, long-time headquarters of Barclays Global Investors, photo by Minesweeper, CC0 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:45_Fremont_Center,_San_Francisco.jpg"
  position: "50% 40%"
  creator: "Minesweeper"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 9 April 2009, half a year after the collapse of Lehman Brothers, Barclays agreed to sell iShares, its family of exchange-traded funds, to the private equity firm CVC Capital Partners for about $4.4 billion. The bank wanted to strengthen its capital without asking the British government for help, and iShares was one of the few parts of it that buyers wanted. For a few weeks, though, Barclays was still allowed to look for a better offer,[^cvc] and on 11 June BlackRock agreed to buy all of Barclays Global Investors (BGI), iShares included, for $6.6 billion in cash and 37.8 million of its own shares, which left Barclays owning a fifth of BlackRock. Together the two firms managed about $2.7 trillion.[^deal]

What does buying the world's largest index fund manager do to an asset manager's accounts? From 2008 to 2010 the money BlackRock managed rose more than two and a half times, while its revenue rose by about 70%, because index funds charge a fraction of the fees of the funds BlackRock already ran. Any manager that grows through index funds earns less on every dollar it manages, and needs far more dollars to make up for it. The figures are BlackRock's yearly accounts from 2008 to 2025, those of Franklin Resources as a comparison, and both firms' share prices from the end of 2008 to the end of 2025.

## Barclays Sold While Every Fund Manager Recovered

BGI grew out of the team at Wells Fargo in San Francisco that started the first index fund in 1971, for the pension fund of the luggage maker Samsonite. Under Barclays it had launched iShares in 2000, and by 2009 it ran index funds for pension funds and other institutions around the world. BlackRock, run by Larry Fink, was a smaller firm built on bond funds, which had grown by buying Merrill Lynch's fund business in 2006. Its shares had fallen with the market in 2008, and they climbed with it in 2009:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BLK", "BEN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-12-01", end_date="2009-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["BLK", "BEN", "Benchmark"]]

# all = 100 on 31 December 2008
close = close.loc["2008-12-31":]
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="bgi-price" src="/assets/data/article-charts.json" label="Share price of BlackRock against Franklin Resources and the S&P 500, 31 December 2008 = 100, 2009" code=code_price mcp="What were the daily closing prices of BlackRock (BLK), Franklin Resources (BEN) and the S&P 500 (^GSPC) from Yahoo Finance from 31 December 2008 to 31 December 2009, rebased to 100 on 31 December 2008?" %}

**By the day the deal was completed, on 1 December 2009, BlackRock's shares had risen by almost 70% that year, about the same as those of Franklin Resources.** Investors did like the deal at first. When the talks came out in early June, BlackRock's shares rose by about a tenth in two days and pulled ahead of Franklin's, a large manager of stock and bond funds that made no such deal. That lead was gone by the autumn. In 2009 any firm that lived off fees on stocks and bonds gained as markets came back from their lows of March, so the share price says little about the deal itself. From the day it was completed BlackRock was the largest fund manager in the world.[^close]

## Assets Rose Two and a Half Times, Revenue 70%

BlackRock managed $1.3 trillion at the end of 2008 and $3.6 trillion at the end of 2010.[^k10] For a fund manager, revenue is mostly a fee on those assets, so one would expect revenue to follow. It did, but at a slower pace:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BLK", "BEN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# revenue in billions of US dollars; Franklin's fiscal year ends on 30 September
revenue = income.loc[(["BLK", "BEN"], "Revenue"), "2008":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="bgi-revenue" src="/assets/data/article-charts.json" label="Revenue of BlackRock against Franklin Resources, 2008 to 2015 and 2008 to 2025" code=code_revenue mcp="What was the yearly revenue of BlackRock (BLK) and Franklin Resources (BEN) from 2008 to 2025, from FinancialModelingPrep?" %}

**BlackRock's revenue rose by 70% from 2008 to 2010, the first full year with BGI, while Franklin's was about flat.** Revenue grew slower than assets because of what BlackRock bought. An index fund only has to follow a list of shares, so it charges a small part of what an actively managed fund does. In 2008 BlackRock earned about 39 cents for every $100 it managed; in 2010 that had fallen to about 24 cents.

Next to that, the mix of the business changed. Most of the new assets sat in index funds for pension funds and in iShares, and clients keep those for the market they track rather than for a fund manager's results, which makes the revenue steadier as long as the money keeps coming in.

## Half Paid in Shares, Yet Earnings Per Share Rose

The deal was paid for partly with BlackRock's own stock: the shares for Barclays and those sold to other investors to raise the cash. That raised the number of shares by almost half. For the existing owners, the question was whether profit grew faster than the number of shares it had to be split over:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BLK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2015-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# average diluted shares in millions and diluted earnings per share in US dollars
shares = income.loc["Weighted Average Shares Diluted", "2008":"2015"] / 1e6
eps = income.loc["EPS Diluted", "2008":"2015"]
```
{% endcapture %}
{% include ft-chart.html id="bgi-shares" src="/assets/data/article-charts.json" label="Diluted shares and diluted earnings per share of BlackRock, 2008 to 2015" code=code_shares mcp="What were the yearly weighted average diluted shares and diluted earnings per share of BlackRock (BLK) from 2008 to 2015, from FinancialModelingPrep?" %}

**From 2008 to 2010 BlackRock's earnings per share rose by almost 80%, against almost 50% more shares.** Profit grew faster than the share count, most likely because the costs of running index funds do not rise much with their size, and because 2008 had been a weak year for fees. After 2010 BlackRock bought back shares every year, and its earnings per share kept rising.

Barclays did not wait for that. In May 2012 it sold all its BlackRock shares at $160 each, part of them back to BlackRock itself.[^exit] That was almost a third below the price on the day the deal was completed, and the shares did not get back to that level until January 2013, so the bank sold the stake it got for its fund business close to a low.

## Owners Did About as Well as the Market

Counting dividends, of which BlackRock paid more than the average company in the S&P 500, an owner of BlackRock shares before the deal ended up with roughly what the market as a whole returned:

{% capture code_return %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BLK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-05-01", end_date="2025-12-31", benchmark_ticker="SPY", convert_currency=False, enforce_source="YahooFinance")

# prices adjusted for dividends, = 100 on 5 June 2009, month-end values
adjusted = toolkit.get_historical_data()["Adj Close"][["BLK", "Benchmark"]]
adjusted = adjusted.loc["2009-06-05":]
total_return = adjusted / adjusted.iloc[0] * 100
month_end = total_return.groupby(total_return.index.asfreq("M")).last()
```
{% endcapture %}
{% include ft-chart.html id="bgi-return" src="/assets/data/article-charts.json" label="Return of BlackRock shares with dividends against the S&P 500 (SPY), 5 June 2009 = 100, to December 2025" code=code_return mcp="What were the daily dividend-adjusted closing prices of BlackRock (BLK) and the SPDR S&P 500 ETF (SPY) from Yahoo Finance from 5 June 2009 to 31 December 2025, rebased to 100 on 5 June 2009?" %}

**With dividends reinvested, $100 in BlackRock shares before the deal had grown to about $990 by the end of 2025, against about $980 in the S&P 500.** Becoming the largest fund manager did not make BlackRock's shares beat the market, which fits the business it bought: a firm that earns a small fee on a large share of the market's assets grows roughly with the market, plus the money that moves into its funds.

In December 2025 BlackRock managed about $14 trillion,[^aum25] and its revenue for 2025 was $24.2 billion, about 17 cents for every $100 it managed. The shares closed the year at $1,070. Part of the growth in 2024 and 2025 came from new purchases, of the infrastructure investor Global Infrastructure Partners and the private credit firm HPS, which charge far more per dollar than iShares does.

## Then and Now: Franklin's Legg Mason Deal Cut Its Profit

Franklin Resources went the other way. In February 2020 it agreed to buy Legg Mason, another manager of actively run stock and bond funds, for $50 a share in cash, and it completed the deal at the end of July.[^lm] Both firms had been losing clients to index funds for years, and Legg Mason's funds came into Franklin's accounts as the money kept leaving:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BEN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-10-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# fiscal years to 30 September, in billions of US dollars
revenue = income.loc["Revenue", "2015":"2025"] / 1e9
operating_income = income.loc["Operating Income", "2015":"2025"] / 1e9

# share price against the S&P 500, = 100 on 14 February 2020, the last trading day before the deal
prices = Toolkit(["BEN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = prices.get_historical_data()["Close"][["BEN", "Benchmark"]]
close = close.loc["2020-02-14":]
rebased = close / close.iloc[0] * 100
month_end = rebased.groupby(rebased.index.asfreq("M")).last()
```
{% endcapture %}
{% include ft-chart.html id="bgi-ben" src="/assets/data/article-charts.json" label="Revenue and operating income of Franklin Resources, fiscal years 2015 to 2025, and its share price against the S&P 500 from 14 February 2020" code=code_then_now mcp="What were the yearly revenue and operating income of Franklin Resources (BEN) for fiscal years 2015 to 2025 from FinancialModelingPrep, and its daily closing price against the S&P 500 (^GSPC) from 14 February 2020 to 31 December 2025?" %}

**In fiscal 2025 Franklin's revenue was about half higher than before the deal, while its operating income was less than half what it had been.** Legg Mason brought Western Asset, a large bond manager, and in the year to September 2025 clients took about $140 billion out of Western Asset alone, after a difficult 2024 at the firm.[^fy25] At the end of December 2025 Franklin's shares stood about where they had been the day before the deal was announced, while the S&P 500 had doubled.

BlackRock accepted a lower fee on each dollar in return for funds that clients kept adding to, and Franklin paid for higher fees on funds that clients were leaving. For a fund manager after a takeover, I would watch two numbers: the fee it earns per dollar it manages, and the net flow of new money into its funds, which decides whether the assets it bought stay.

[^cvc]: [RTE News, report on the sale of iShares to CVC Capital Partners and its go-shop clause, 9 April 2009](https://www.rte.ie/news/business/2009/0409/116167-barclays-business){:target="_blank"}
[^deal]: [BlackRock, "Introducing BlackRock Global Investors", investor presentation, June 2009 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1364742/000134100409001192/blackrock_ex99-2.htm){:target="_blank"}
[^close]: [Asia Asset Management, "BlackRock completes merger with Barclays Global Investors", 2 December 2009](https://www.asiaasset.com/press-release/blackrock-completes-merger-with-barclays-global-investors/){:target="_blank"}
[^k10]: [BlackRock, annual report on Form 10-K for 2010, assets under management 2006 to 2010 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1364742/000119312511050218/d10k.htm){:target="_blank"}
[^exit]: [BlackRock, "BlackRock Completes Secondary Offering of Common Stock", press release, 29 May 2012](https://ir.blackrock.com/news-and-events/press-releases/press-releases-details/2012/BlackRock-Completes-Secondary-Offering-of-Common-Stock/default.aspx){:target="_blank"}
[^aum25]: [Reuters, "BlackRock's assets hit record US$14 trillion on fourth-quarter markets rally", 15 January 2026 (via BNN Bloomberg)](https://www.bnnbloomberg.ca/business/2026/01/15/blackrocks-assets-hit-record-us14-trillion-on-fourth-quarter-markets-rally/){:target="_blank"}
[^lm]: [Franklin Resources, press release on the closing date of the Legg Mason acquisition, 17 July 2020 (SEC filing)](https://www.sec.gov/Archives/edgar/data/38777/000119312520194433/d942152dex991.htm){:target="_blank"}
[^fy25]: [Franklin Resources, "Franklin Resources, Inc. Announces Preliminary Fourth Quarter and Fiscal Year Results", fiscal year to 30 September 2025](https://s201.q4cdn.com/562074409/files/doc_financials/2025/q4/Earnings-press-release-09_2025.pdf){:target="_blank"}

### Data and method

**Source:** yearly income statements of BlackRock (BLK) for 2008 to 2025 and of Franklin Resources (BEN) for fiscal years 2008 to 2025, from FinancialModelingPrep. Daily closing prices of BlackRock, Franklin Resources and the S&P 500 (^GSPC), and dividend-adjusted prices of BlackRock and the SPDR S&P 500 ETF (SPY), from Yahoo Finance, from December 2008 to 31 December 2025. Assets under management are from BlackRock's annual reports and its results for 2025, and the terms and dates of the deals from the filings in the sources.

**How the series is built:** revenue is total revenue as reported. Barclays Global Investors is in BlackRock's figures from 1 December 2009 and Legg Mason in Franklin's from 31 July 2020; Franklin's fiscal year ends on 30 September. Diluted shares are the average for the year. Operating income of Franklin is as reported. The return chart uses prices adjusted for dividends, which assumes every dividend is reinvested on the day it is paid; the other price charts leave dividends out.

**What I did to it:** the 2009 prices are rebased to 100 on 31 December 2008, the return chart to 5 June 2009, the last trading day before the first reports of the deal, and Franklin's price to 14 February 2020, the last trading day before its deal was announced; the long charts use month-end values. BlackRock closed at $134.15 on 31 December 2008, $163.74 on 5 June 2009, $182.14 on 9 June (11.2% higher than on 5 June) and $226.74 on 1 December 2009, when it stood at 169.0 against 170.0 for Franklin and 122.8 for the S&P 500. Assets under management rose 2.72 times from the end of 2008 to the end of 2010. Revenue per $100 managed is revenue divided by assets under management at the end of the year: $5.06 billion over $1.307 trillion in 2008 (38.7 cents), $8.61 billion over $3.561 trillion in 2010 (24.2 cents) and $24.22 billion over about $14.04 trillion in 2025 (17.2 cents). BlackRock's revenue rose 70.1% from 2008 to 2010 and Franklin's fell 3.0% from fiscal 2008 to fiscal 2010. Diluted shares rose from 131.9 million in 2008 to 193.5 million in 2010 (46.7%) and diluted earnings per share from $5.89 to $10.51 (78.4%). With dividends, BlackRock stood at 992.2 and SPY at 976.6 at the end of December 2025; on price alone BlackRock stood at 653.7. Franklin's revenue was $5.67 billion in fiscal 2019 and $8.77 billion in fiscal 2025, its operating income $1.47 billion and $0.60 billion; its shares closed at $24.36 on 14 February 2020 and $23.89 on 31 December 2025, 98.1 against 202.5 for the S&P 500.

**Limits:** FinancialModelingPrep's figures for BlackRock's 2007 revenue and its operating income before 2010 differ from those in its annual reports, so the charts start in 2008 and use revenue, shares and earnings per share, which match them within a few cents. The revenue per $100 uses assets at the end of each year rather than the average over it, which flatters 2009 and understates the fee in a year of fast growth. 2008 was a weak year for BlackRock's fees, which makes the growth to 2010 look larger. That index funds drove the lower fee per dollar is my reading of the mix of assets BGI brought; the accounts show the totals, not the fee on each fund.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Sushko and Turner (2018), [*The implications of passive investing for securities markets*](https://www.bis.org/publ/qtrpdf/r_qt1803j.htm){:target="_blank"}, BIS Quarterly Review, on the move from active to index funds; [Charles Schwab's zero commissions](/articles/schwab-zero-commissions), on another firm that gave up fees to gather assets; and [Morgan Stanley's turn to wealth management](/articles/morgan-stanley-wealth-management), on a bank that bought steadier fee income.

{% include ft-charts-script.html %}

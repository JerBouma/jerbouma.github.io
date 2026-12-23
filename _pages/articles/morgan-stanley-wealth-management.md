---
title: "Morgan Stanley's Turn to Wealth: From Below Book to 2.8 Times"
seo_title: "Morgan Stanley's Turn to Wealth Management, 2009 to 2025"
date: 2034-06-27 15:00:00 +0200
last_modified_at: 2034-06-27
permalink: /articles/morgan-stanley-wealth-management
excerpt: "After the 2008 crisis Morgan Stanley bought Smith Barney's brokers and made wealth management its core. In 2011 the market valued it at less than half its book value, and in 2025 at 2.8 times, above Goldman Sachs."
description: "How Morgan Stanley's move from trading to wealth management after 2009 changed its revenue, return on equity, price to book and share price against Goldman Sachs."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the autumn of 2008 Morgan Stanley nearly went under as a trading house. Its answer was to buy an army of brokers and build the bank around the savings of their clients."
cover:
  image: /assets/images/articles/morgan-stanley-wealth-management/cover.jpg
  alt: "The round steel door of a bank's safe deposit vault standing open, with the barred gate of the vault behind it."
  credit: "Safe deposit vault of the Cleveland Trust Company, 1908, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Safe_deposit_vault_1908.jpg"
  position: "50% 50%"
  creator: "The Cleveland Trust Company"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the weeks after Lehman Brothers failed in September 2008, Morgan Stanley came close to following it. Its shares collapsed and clients pulled their money. It survived by becoming a bank holding company under the Federal Reserve and by selling a fifth of itself to Mitsubishi UFJ for $9 billion.[^10k] Three months later, on 13 January 2009, it agreed to pay Citigroup $2.7 billion for 51% of a new firm that joined its own brokers with Citi's Smith Barney: more than 20,000 financial advisers looking after $1.7 trillion of their clients' money.[^jv]

What does a trading house gain by turning itself into a firm of brokers? For Morgan Stanley it took almost a decade to show. In 2011 the market valued the bank at less than half of the equity in its own books, and by 2025 at almost three times that equity, a higher multiple than Goldman Sachs had. That matters beyond one bank, because investors pay more for revenue that comes back every year than for revenue that depends on a good year in the markets. The figures are Morgan Stanley's yearly accounts for 2005 to 2025 and its share price against Goldman Sachs and the S&P 500 from the end of 2009 to the end of 2025.

## Smith Barney Came First, the Payoff Later

Morgan Stanley had owned a large network of brokers since it merged with Dean Witter in 1997, yet in 2006 they brought in less than a fifth of its revenue, and trading and investment banking more than two thirds. The joint venture made that part of the firm far larger overnight. James Gorman, who had run Merrill Lynch's brokers before he came to run Morgan Stanley's in 2006, became chief executive on 1 January 2010,[^gorman] and over the next three and a half years he bought out Citigroup step by step. In June 2013, with the last approvals in hand, Morgan Stanley paid $4.7 billion for the remaining 35% and owned the whole firm.[^buy]

Investors took a long time to believe in the plan. The first years under Gorman were the years of the euro crisis, new capital rules for trading and slow trading in bonds:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MS", "GS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-12-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["MS", "GS", "Benchmark"]]
close = close.loc["2009-12-31":]

# all = 100 on 31 December 2009, the last day before James Gorman became chief executive
rebased = close / close.iloc[0] * 100
month_end = rebased.groupby(rebased.index.asfreq("M")).last()
```
{% endcapture %}
{% include ft-chart.html id="msw-price" src="/assets/data/article-charts.json" label="Share price of Morgan Stanley against Goldman Sachs and the S&P 500, 31 December 2009 = 100, to 2020 and to 2025" code=code_price mcp="What were the daily closing prices of Morgan Stanley (MS), Goldman Sachs (GS) and the S&P 500 (^GSPC) from Yahoo Finance from 31 December 2009 to 31 December 2025, each rebased to 100 on 31 December 2009?" %}

**By June 2012 Morgan Stanley's shares had lost almost three fifths of their value since Gorman took over.** Goldman Sachs had lost a little under half over the same time, while the S&P 500 had risen. Investors still saw a trading house that might need more capital, and the brokers did not yet earn enough to change that view.

The shares turned in the summer of 2012 and had doubled by the time the last part of Smith Barney was bought a year later. Measured from the end of 2009, they passed Goldman's for good in the summer of 2016 and stayed ahead to the end of 2025, when they closed at $177.53, six times their level at the end of 2009. That was about as much as the S&P 500 had gained, with dividends left out of both.

## Wealth Revenue Rose Every Year

A broker who looks after a client's savings is mostly paid a fee on the assets, a percentage of the money each year, whatever the markets do that month. Trading earns from how much clients buy and sell and from the bank's own positions, and that swings with the markets. Morgan Stanley's two halves moved very differently:

{% capture code_mix %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

segments = toolkit.get_revenue_product_segmentation()

# net revenues per business, in billions of US dollars
net_revenues = segments.loc[["Wealth Management Segment", "Investment Management Segment", "Institutional Securities Segment"], "2015":"2025"] / 1e9

# change from the year before
change = net_revenues.T.pct_change().T
```
{% endcapture %}
{% include ft-chart.html id="msw-mix" src="/assets/data/article-charts.json" label="Net revenues of Morgan Stanley by business, change from a year before and billions of US dollars, 2015 to 2025" code=code_mix mcp="What were the yearly revenues of Morgan Stanley (MS) by product segment from 2015 to 2025, from FinancialModelingPrep?" %}

**From 2016 to 2025 the revenue of wealth management rose every year, while trading and investment banking fell in four of those ten years.** The worst of them was 2022, when markets fell and the trading side lost almost a fifth of its revenue. Wealth management grew a little that year: the fees on clients' assets hardly moved, and higher interest rates on clients' cash and loans made up for losses on investments the bank held for its employees' deferred pay.[^k22]

In 2020 Gorman made the business larger again. In February Morgan Stanley agreed to buy E\*TRADE, the online broker with more than 5 million client accounts, for about $13 billion in shares, and in October Eaton Vance, a fund manager, for about $7 billion.[^etrade] [^ev] Wealth revenue rose by more than a quarter in 2021, the first full year with E\*TRADE. In 2025 wealth management brought in $31.8 billion of Morgan Stanley's net revenues of about $71 billion. That was more than two fifths, about the same share as in 2015, because trading grew too. With the fund business it was more than half.

## Investors Paid More for Each Dollar of Equity

Two measures show what investors made of the change. Return on equity is the profit for shareholders as a share of the equity they have in the bank: it says how well the bank uses their money. Price to book compares the market value of the shares with that equity in the books. Below 1, the market thinks the bank's assets are worth less than its accounts say, or that it will earn too little on them. The two moved together:

{% capture code_roe %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MS", "GS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# net income for common shareholders over average shareholders' equity
return_on_equity = toolkit.ratios.get_return_on_equity().loc[:, "2005":"2025"]

# share price at the end of the year over book value per share
price_to_book = toolkit.ratios.get_price_to_book_ratio().loc[:, "2005":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="msw-roe" src="/assets/data/article-charts.json" label="Return on equity and price to book of Morgan Stanley and Goldman Sachs per year, 2005 to 2025" code=code_roe mcp="What were the yearly return on equity and price-to-book ratio of Morgan Stanley (MS) and Goldman Sachs (GS) from 2005 to 2025, from FinancialModelingPrep?" %}

**From 2018 to 2025 the market valued Morgan Stanley higher than Goldman Sachs against its book in every year, after more than a decade below it.** At the end of 2011 Morgan Stanley's shares were worth less than half of its book value, and by 2014 more than its book value, while it still earned only about 5% on its equity, less than Goldman. From 2017 Morgan Stanley earned more than Goldman in most years, and a year later the market began to value it higher too.

My reading is that investors were paying for steadier profit. From 2018 to 2025 both banks earned between 11% and 12% a year on average, but Morgan Stanley's return moved about half as much from year to year as Goldman's, which earned far more in 2021 and far less in 2023. In 2025 it earned 15% on its equity and the shares stood at 2.8 times book value. Goldman's price to book also rose sharply in 2024 and 2025, so part of that last step was a rally in bank shares as a whole.

## Then and Now: UBS Made the Same Turn

In the autumn of 2012 UBS decided the same thing. On 30 October it said it would leave most of its fixed income trading, which new rules had made too costly, cut its staff to about 54,000 by 2015 and build the bank around wealth management, the business it had been known for.[^ubs] Its shares jumped by more than a tenth in two days:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UBSG.SW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-10-01", end_date="2019-12-31", benchmark_ticker="^SSMI", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["UBSG.SW", "Benchmark"]].dropna()
close = close.loc["2012-10-26":]

# both = 100 on 26 October 2012, the last trading day before the shares jumped
rebased = close / close.iloc[0] * 100

# return on equity of UBS and Morgan Stanley, 2012 to 2019
banks = Toolkit(["UBS", "MS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

return_on_equity = banks.ratios.get_return_on_equity().loc[:, "2012":"2019"]

# Morgan Stanley and the S&P 500 over the same years
us = Toolkit(["MS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-10-01", end_date="2019-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

us_close = us.get_historical_data()["Close"][["MS", "Benchmark"]].loc["2012-10-26":]
us_rebased = us_close / us_close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="msw-then-now" src="/assets/data/article-charts.json" label="Share price of UBS against the SMI, 26 October 2012 = 100, and return on equity of UBS and Morgan Stanley, to 2019" code=code_then_now mcp="What were the daily closing prices of UBS Group (UBSG.SW) and the SMI (^SSMI) from Yahoo Finance from 26 October 2012 to 30 December 2019, rebased to 100 on 26 October 2012?" %}

**At the end of 2019 UBS's shares were back where they had been before the plan, while the Swiss market had risen by three fifths.** The shares did well until the summer of 2015 and then gave it all back. Over the same seven years Morgan Stanley's shares tripled, more than the S&P 500. The return on equity shows part of the difference. From 2016 Morgan Stanley earned more on its equity each year, above 10% by 2018, while UBS stayed below 10% and in 2017, after writing down tax assets when the United States cut its corporate tax rate, earned almost nothing.

Both banks made the same turn, and over these seven years only one was paid for it. That a steadier mix of revenue lifts the price for good only when the return on equity rises with it is my reading; the data shows the timing, not the cause. For a bank that says it is moving from trading to fees, I would watch two things: the share of revenue from fees on clients' assets, and whether the return on equity climbs above that of its trading rivals.

[^jv]: [Morgan Stanley and Citi, "Morgan Stanley and Citi to Form Industry-Leading Wealth Management Business Through Joint Venture", press release, 13 January 2009 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000895421/000089882209000027/exhibit991.htm){:target="_blank"}
[^10k]: [Morgan Stanley, annual report on Form 10-K for the fiscal year 2008, on the alliance with Mitsubishi UFJ and net revenues by segment for 2006 to 2008 (SEC filing)](https://www.sec.gov/Archives/edgar/data/895421/000119312509013429/d10k.htm){:target="_blank"}
[^gorman]: [Morgan Stanley, annual report on Form 10-K for 2009, executive officers (SEC filing)](https://www.sec.gov/Archives/edgar/data/895421/000119312510042763/d10k.htm){:target="_blank"}
[^buy]: [Morgan Stanley, "Morgan Stanley Receives Final Regulatory Approvals to Purchase Remaining 35% Interest in MSSB Wealth Management Joint Venture", press release, 21 June 2013 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000895421/000089882213000266/a991.htm){:target="_blank"}
[^etrade]: [Morgan Stanley and E\*TRADE, "Morgan Stanley to Acquire E\*TRADE, Creating a Leader in all Major Wealth Management Channels", press release, 20 February 2020 (SEC filing)](https://www.sec.gov/Archives/edgar/data/895421/000095010320003007/dp121635_ex9901.htm){:target="_blank"}
[^ev]: [Morgan Stanley, "Morgan Stanley to Acquire Eaton Vance", press release, 8 October 2020 (SEC filing)](https://www.sec.gov/Archives/edgar/data/895421/000095010320019839/dp138497_ex9901.htm){:target="_blank"}
[^k22]: [Morgan Stanley, annual report on Form 10-K for 2022, Wealth Management results (SEC filing)](https://www.sec.gov/Archives/edgar/data/895421/000089542123000284/ms-20221231.htm){:target="_blank"}
[^ubs]: [UBS, "UBS Announces Strategic Acceleration From A Position Of Strength", press release, 30 October 2012 (Mondo Visione)](https://mondovisione.com/media-and-resources/news/ubs-announces-strategic-acceleration-from-a-position-of-strength-20121030/){:target="_blank"}

### Data and method

**Source:** yearly income statements, balance sheets and net revenues by segment of Morgan Stanley (MS) for 2005 to 2025, and of Goldman Sachs (GS) and UBS Group (UBS) for the same ratios, from FinancialModelingPrep; daily closing prices of Morgan Stanley, Goldman Sachs and the S&P 500 (^GSPC) from 31 December 2009 to 31 December 2025, and of UBS Group in Zurich (UBSG.SW) and the SMI (^SSMI) from 26 October 2012 to 30 December 2019, from Yahoo Finance. The split of revenue in 2006 is from Morgan Stanley's annual report for 2008; the terms of the deals are from the press releases in the sources.

**How the series is built:** net revenues by segment are Morgan Stanley's reported figures for Wealth Management, Investment Management and Institutional Securities, available in this data from 2015; their sum is used as total net revenues, before small eliminations between segments, because the total revenue in the database includes gross interest income. Return on equity is net income for common shareholders divided by the average shareholders' equity of the year, preferred shares included; price to book is the share price at the end of the year divided by book value per share. Morgan Stanley's fiscal year ended on 30 November up to 2008 and on 31 December from 2009. Prices leave out dividends.

**What I did to it:** the share prices are rebased to 100 on 31 December 2009, the last trading day before Gorman became chief executive, and on 26 October 2012 for UBS; the long tab of the first chart uses month-end closes. Morgan Stanley closed at $29.60 on 31 December 2009, $12.36 on 4 June 2012 (its low in this period), $24.43 on 28 June 2013 and $177.53 on 31 December 2025. On 4 June 2012 it stood at 41.8, Goldman Sachs at 53.9 and the S&P 500 at 114.6 (31 December 2009 = 100); on 31 December 2025 at 599.8, 520.6 and 613.9. In fiscal 2006 Institutional Securities had net revenues of $21.07 billion, Global Wealth Management $5.51 billion and Asset Management $3.45 billion, out of $29.80 billion. Wealth Management's net revenues were $15.10 billion in 2015, $24.42 billion in 2022 and $31.75 billion in 2025, out of a segment total of $71.36 billion; Institutional Securities fell 2.8% in 2016, 1.0% in 2019, 18.2% in 2022 and 5.5% in 2023. Return on equity averaged 4.9% for Morgan Stanley and 8.4% for Goldman Sachs over 2010 to 2016, and 11.6% and 11.4% over 2018 to 2025; it was 15.0% for Morgan Stanley in 2025. Over 2018 to 2025 the standard deviation of the yearly return was 2.0 percentage points for Morgan Stanley and 3.9 for Goldman Sachs; over 2010 to 2025, with Morgan Stanley's rise included, the two were about equal (3.9 and 3.8). Price to book was 0.42 at the end of 2011, 0.96 against Goldman's 0.83 at the end of 2018, and 2.78 against 2.54 at the end of 2025. UBS closed at CHF 12.23 on 26 October 2012, rose 7.3% on 29 October and 5.9% on 30 October, and closed at CHF 12.22 on 30 December 2019 (100.0, against 160.8 for the SMI); Morgan Stanley stood at 300.0 and the S&P 500 at 228.8 on 31 December 2019 (26 October 2012 = 100). UBS's return on equity was 6.3% in 2016, 1.8% in 2017, 8.4% in 2018 and 7.9% in 2019, against 7.3%, 7.3%, 10.4% and 10.5% for Morgan Stanley.

**Limits:** the segment data starts in 2015, when wealth management was already 43% of net revenues (44% in 2025), so the shift from trading to wealth before then rests on the 2006 split in the annual report rather than on a yearly series. The share price comparison depends on the start: from 12 January 2009, the day before the Smith Barney agreement, Goldman Sachs was ahead at the end of 2025 (1,132 against 945, 12 January 2009 = 100). Morgan Stanley's 2017 figure, like Goldman's and UBS's, includes a charge for the US tax reform of December 2017. Price to book also moves with interest rates and with the market's view of all banks, as in 2024 and 2025. That the steadier revenue explains the higher valuation is my reading; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Roengpitya, Tarashev and Tsatsaronis (2014), [*Bank business models*](https://www.bis.org/publ/qtrpdf/r_qt1412g.htm){:target="_blank"}, BIS Quarterly Review, on how banks that rely on trading earn less stable returns than those funded by retail clients; [Goldman Sachs' IPO and the Crisis](/articles/goldman-sachs-ipo-crisis), on the rival that stayed with trading; and [UBS's 2008 Write-Downs](/articles/ubs-2008-write-downs), on the losses that came before UBS's turn.

{% include ft-charts-script.html %}

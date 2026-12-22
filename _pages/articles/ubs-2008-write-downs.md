---
title: "UBS's 2008 Write-Downs: Rescued by the Swiss State"
seo_title: "UBS in the 2008 Crisis: Write-Downs, Losses and the Rescue"
date: 2031-03-18 15:00:00 +0100
last_modified_at: 2031-11-11
permalink: /articles/ubs-2008-write-downs
excerpt: "UBS lost more than 20 billion francs in 2008 on American mortgage securities it had kept as safe. From its record in June 2007 to March 2009 its shares lost almost nine tenths, and the Swiss state had to step in."
description: "UBS in the 2008 financial crisis: subprime write-downs, a loss of more than 20 billion francs, the Swiss rescue of October 2008 and shares down 89% from the record."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Switzerland's largest bank was known for looking after the money of rich families. In 2007 and 2008 it wrote off far more on American mortgages than most of its rivals, and the state had to take part of the bill."
cover:
  image: /assets/images/articles/ubs-2008-write-downs/cover.jpg
  alt: "Black and white photograph of the Swiss National Bank's stone office building in Zurich, with arched windows on the ground floor and awnings above, as it looked in about 1922."
  credit: "Nationalbank Zürich 1922, Adolf Moser, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Nationalbank_Z%C3%BCrich_1922.jpg"
  position: "50% 45%"
  creator: "Adolf Moser"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Thursday 16 October 2008 the Swiss government and the Swiss National Bank announced a rescue of UBS, the country's largest bank. The state would put 6 billion francs into the bank, and the central bank would finance a fund that took over up to $60 billion of securities UBS could no longer sell.[^package] Only a year and a half earlier UBS had been one of the most valuable banks in Europe.

How did a bank built on looking after the savings of rich families end up there, and what did it cost its shareholders? UBS had grown an investment bank that bought and kept American mortgage securities on a very large scale, and when the American housing market turned, those securities lost much of their value. In 2008 alone UBS lost more than 20 billion francs. From its record in June 2007 to its low in March 2009 the share lost almost nine tenths of its value, against just over half for the Swiss stock market. For anyone who reads a bank's accounts, it shows how a position that looks safe can still bring down a bank when it is large enough. The figures are UBS's yearly accounts from 1999 to 2025 and its share price against the Swiss Market Index from its record in 2007.

## A Balance Sheet Built on Very Little Equity

UBS in its current form was born in 1998, when Union Bank of Switzerland and Swiss Bank Corporation merged. It had the largest business in the world in managing the money of rich clients, and next to that an investment bank that wanted to compete with the largest banks of Wall Street. In the years up to 2007 the investment bank grew quickly, above all in bonds built from American mortgages. In 2005 UBS even set up a hedge fund of its own inside the bank, Dillon Read Capital Management, which put much of its money into the same kind of securities.

The bank's balance sheet grew far faster than the capital of its shareholders. One way to see this is to divide the total assets by the equity, which says how many francs of loans, securities and derivatives stand on each franc of the shareholders' own money:

{% capture code_leverage %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UBS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
balance.index = balance.index.astype(str)

# total assets per franc of equity at the end of each year, 1999 to 2012
leverage = (balance["Total Assets"] / balance["Total Equity"]).loc["1999":"2012"]
```
{% endcapture %}
{% include ft-chart.html id="ubs-leverage" src="/assets/data/article-charts.json" label="Total assets of UBS per franc of equity at the end of each year, 1999 to 2012" code=code_leverage mcp="What were the total assets and total equity of UBS at the end of each year from 1999 to 2012 in Swiss francs, from FinancialModelingPrep?" %}

**At the end of 2007 UBS held about 62 francs of assets for each franc of equity, twice as many as in 1999.** A fall of less than 2% in the value of its assets would have been enough to wipe out its shareholders. For a bank whose name stood for caution with other people's money, that was a lot of risk to carry on very little capital.

## The Losses Came From the Securities It Thought Safe

The first trouble came in the spring of 2007, when UBS closed Dillon Read Capital Management after losses on American subprime mortgages, the loans to borrowers with a weak credit record. In October it warned of a loss for the third quarter, and in December it raised 13 billion francs from GIC, the Singapore government's investment company, and an investor from the Middle East.[^gic] On 1 April 2008 its chairman Marcel Ospel announced that he would step down.[^ospel]

About half of the write-downs came from what bankers called super senior positions. These were the top slices of bonds built from pools of American mortgages, the part that would be paid first and that carried a AAA rating. UBS made such bonds and sold the lower slices to investors, but it kept the top slices on its own books, because they were seen as virtually risk-free and still paid a little more than the bank's own cost of borrowing. The Swiss banking regulator, which checked UBS's own report on the losses, found that UBS did not see the size of these risks until August 2007, and that its write-downs were far higher than those of most other banks.[^ebk] When American house prices fell, buyers for such bonds disappeared, and the bank's profit went with them:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UBS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# net income in billions of francs, 2003 to 2012
net_income = (income["Net Income"] / 1e9).loc["2003":"2012"]

# diluted shares in billions, 2006 to 2010
shares = (income["Weighted Average Shares Diluted"] / 1e9).loc["2006":"2010"]
```
{% endcapture %}
{% include ft-chart.html id="ubs-net-income" src="/assets/data/article-charts.json" label="Net income of UBS, 2003 to 2012" code=code_income mcp="What was the yearly net income of UBS from 2003 to 2012 in Swiss francs, from FinancialModelingPrep?" %}

**In 2008 UBS lost more than 20 billion francs, after a loss of almost 6 billion in 2007.** It was the largest yearly loss a Swiss company had ever reported.[^results] The losses of the investment bank also reached the part of UBS that had always paid the bills. Rich clients began to take their money elsewhere, and in the last three months of 2008 they withdrew about 58 billion francs from its wealth management business alone.

## The State Took the Worst Assets

UBS first tried to repair itself with its shareholders' money. In June 2008 it held a rights issue, an offer of new shares to its existing shareholders below the market price. After Lehman Brothers collapsed in September 2008, banks stopped trusting each other, the market for mortgage bonds froze and the new money was no longer enough.

The Swiss package of October 2008 had two parts. The state bought 6 billion francs of bonds that would turn into UBS shares. And the central bank lent the money for a fund, the StabFund, that took over the bonds UBS could not sell, so the losses on them no longer ran through UBS's accounts. In the end about $39 billion of assets went into it. The state did well out of the deal: it sold its stake less than a year later, at a profit. UBS bought back the StabFund in November 2013, and the central bank ended with a gain of about $5.4 billion, interest included.[^stabfund]

The share price had been falling since the summer of 2007, and the rescue did not stop it at once:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UBSG.SW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", benchmark_ticker="^SSMI", convert_currency=False, enforce_source="YahooFinance")

# closing prices without dividends
close = toolkit.get_historical_data()["Close"][["UBSG.SW", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at UBS's record close of 1 June 2007
rebased = close.loc["2007-06-01":] / close.loc["2007-06-01"] * 100
to_2009 = rebased.loc[:"2009-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="ubs-price" src="/assets/data/article-charts.json" label="Share price of UBS against the SMI with its record close of 1 June 2007 set to 100, 2007 to 2009 and 2007 to 2025" code=code_price mcp="What were the closing prices of UBS (UBSG.SW) and the SMI (^SSMI) on 1 June 2007, 9 March 2009 and at the end of each year from 2007 to 2025, from Yahoo Finance?" %}

**From its record of 80 francs on 1 June 2007 to its low on 9 March 2009, the UBS share lost about 89% of its value, while the SMI lost about 55%.** The whole Swiss market fell hard in the crisis, but UBS fell much further. Next to that, every step of the repair brought new shares, and the number of UBS shares almost doubled from 2006 to 2010. A shareholder who held on through it all owned a smaller part of a bank that had lost most of its profit.

The bank came back slowly, and in a different shape. From 2012 it cut back its investment bank and turned to managing wealth, the business it had been known for, and in 2023 it took over Credit Suisse, its old rival in Zurich. In 2025 UBS earned about $7.8 billion, in the dollars it has reported in since 2018. At the end of 2025 its share price was about 37 francs, more than four times its low of 2009 but still more than half below the record of 2007. The SMI stood about 39% above its level of June 2007.

## Then and Now: First Republic Bank

First Republic Bank in San Francisco also lived on rich clients. It lent them mortgages on their homes and held their deposits, and at the end of 2022 about two thirds of those deposits were above the $250,000 that American deposit insurance covers. When [Silicon Valley Bank failed](/articles/silicon-valley-bank-collapse-2023) on 10 March 2023, those clients feared the same at First Republic and moved their money. A week later eleven large American banks put $30 billion of deposits into First Republic to calm things down. It held out for a few weeks, but its results of 24 April showed how much it had lost, and a second run followed.[^oig]

First Republic against the S&P 500, to its last day on the New York Stock Exchange:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["FRC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-12-01", end_date="2023-04-28", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["FRC", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the last close of 2022
rebased = close.loc["2022-12-30":] / close.loc["2022-12-30"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ubs-then-now" src="/assets/data/article-charts.json" label="Share price of First Republic Bank against the S&P 500 with 30 December 2022 set to 100, to 28 April 2023" code=code_then_now mcp="What were the daily closing prices of First Republic Bank (FRC) and the S&P 500 (^GSPC) from 30 December 2022 to 28 April 2023, from FinancialModelingPrep?" %}

**From the end of 2022 to its last day of trading on 28 April 2023, First Republic's shares lost about 97% of their value, while the S&P 500 rose by about 9%.** On 1 May 2023 the bank was closed and JPMorgan Chase took over its deposits and nearly all its assets.[^fdic] Like UBS, First Republic had built its business on assets it saw as safe, in its case long loans at low interest rates, which lost value when rates rose in 2022. UBS had the Swiss state behind it, which wanted to keep its largest bank alive and could afford to. First Republic had no such backer, and its shareholders lost everything.

For a bank that lives on rich clients, the figures I would watch are the assets against the equity, which say how large a loss the bank can carry, and the money that clients bring in or take out each quarter. At UBS in 2008 the clients only left once the losses had already been made.

[^package]: [swissinfo.ch, "Shareholders approve UBS bailout plan", 27 November 2008](https://www.swissinfo.ch/eng/banking-fintech/shareholders-approve-ubs-bailout-plan/678608){:target="_blank"}
[^gic]: [GIC, statement by Dr Tony Tan Keng Yam on GIC's investment in UBS, 10 December 2007](https://www.gic.com.sg/newsroom/news/statement-by-dr-tony-tan-keng-yam-deputy-chairman-and-executive-director-gic-at-gics-media-conference-on-its-investment-in-ubs/){:target="_blank"}
[^ospel]: [swissinfo.ch, "A top banker falls", 1 April 2008](https://www.swissinfo.ch/eng/archive-banking-fintech/a-top-banker-falls/6551246){:target="_blank"}
[^ebk]: [Swiss Federal Banking Commission, "Subprime Crisis: SFBC Investigation Into the Causes of the Write-downs of UBS AG", 30 September 2008](https://finma.ch/finmaarchiv/ebk/e/publik/medienmit/20081016/ubs-subprime-bericht-ebk-e.pdf){:target="_blank"}
[^results]: [swissinfo.ch, "UBS makes record SFr20 billion loss in 2008", 10 February 2009](https://www.swissinfo.ch/eng/archive-banking-fintech/ubs-makes-record-sfr20-billion-loss-in-2008/4838){:target="_blank"}
[^stabfund]: [swissinfo.ch, "UBS buys back StabFund", 8 November 2013](https://www.swissinfo.ch/eng/business/ubs-buys-back-stabfund/37289204){:target="_blank"}
[^oig]: [FDIC Office of Inspector General, "Material Loss Review of First Republic Bank", EVAL-24-03, 28 November 2023](https://fdicoig.gov/reports-publications/bank-failures/material-loss-review-first-republic-bank){:target="_blank"}
[^fdic]: [FDIC, "JPMorgan Chase Bank, National Association, Columbus, Ohio Assumes All the Deposits of First Republic Bank, San Francisco, California", 1 May 2023](https://www.fdic.gov/news/press-releases/2023/pr23034.html){:target="_blank"}

### Data and method

**Source:** the yearly accounts of UBS for 1999 to 2025 are from FinancialModelingPrep, under the ticker of its New York listing (UBS). Daily closing prices of UBS on the SIX Swiss Exchange (UBSG.SW) and of the Swiss Market Index (^SSMI) from 3 January 2007 to 30 December 2025 are from Yahoo Finance, and those of First Republic Bank (FRC) and the S&P 500 (^GSPC) from 1 December 2022 to 28 April 2023 from FinancialModelingPrep. The rescue, the capital raised, the chairman's departure, the regulator's findings, the client outflows and the failure of First Republic follow the sources above.

**How the series is built:** UBS's fiscal year is the calendar year. Its accounts are in Swiss francs up to 2017 and in US dollars from 2018, so the charts stop at 2012 and the dollar figure for 2025 appears only in the text. Net income is the figure FinancialModelingPrep reports; UBS first reported a net loss attributable to shareholders of 19.7 billion francs for 2008, and this series shows 21.7 billion. The number of shares is the diluted average for each year.

**What I did to it:** prices are set to 100 at UBS's record close of 1 June 2007 and at the last close of 2022 for First Republic. All prices are without dividends, and UBS's are not adjusted for its rights issue of June 2008. The long UBS chart shows the last close of each week plus the low of 9 March 2009; the numbers in the text come from daily closes. UBS closed at 80.00 francs on 1 June 2007, at 8.57 on 9 March 2009 (10.7 against the record, the SMI 45.2) and at 36.96 on 30 December 2025 (46.2, the SMI 139.2). Total assets were 29.3 times equity at the end of 1999 and 61.7 times at the end of 2007. Net income was 11.54 billion francs in 2006, -5.71 billion in 2007, -21.74 billion in 2008 and -2.74 billion in 2009, and 7.77 billion dollars in 2025. Diluted shares rose from 2.06 billion in 2006 to 3.84 billion in 2010. First Republic closed at $121.89 on 30 December 2022 and at $3.51 on 28 April 2023, when the S&P 500 stood at 108.6 against the end of 2022.

**Limits:** total assets per franc of equity is a simple accounting measure; it includes derivatives at their full replacement value and is not the regulatory leverage ratio. The share price of a bank moves with the economy and the rest of the sector as much as with its own news, so the chart shows the timing of the events, not what each one cost. The Swiss share price before 2014 is that of UBS AG; UBS Group AG took its place on the exchange in 2014, one share for one.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Swiss Federal Banking Commission (2008), "[Subprime crisis: SFBC investigation into the causes of the write-downs of UBS AG](https://finma.ch/finmaarchiv/ebk/e/publik/medienmit/20081016/ubs-subprime-bericht-ebk-e.pdf){:target="_blank"}", the regulator's account of how the losses arose; and Gary Gorton (2008), "[The Panic of 2007](https://www.nber.org/papers/w14358){:target="_blank"}", NBER Working Paper 14358, on how the losses on subprime mortgages spread through the securities built from them.

{% include ft-charts-script.html %}

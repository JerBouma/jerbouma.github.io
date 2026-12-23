---
title: "JPMorgan's London Whale: A $6 Billion Loss in a Record Year"
seo_title: "JPMorgan London Whale Loss of 2012: Profit and Share Price"
date: 2030-12-24 15:00:00 +0100
last_modified_at: 2031-11-25
permalink: /articles/jpmorgan-london-whale
excerpt: "In 2012 a few London traders lost JPMorgan about $6.2 billion on credit derivatives. The bank still earned more that year than ever before, but its shares lost almost a third in two months."
description: "How JPMorgan's London Whale trades of 2012 lost $6.2 billion, and what the loss did to its quarterly profit, its share price against the S&P 500 and its fines."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "JPMorgan came through the financial crisis with a reputation for managing risk better than any other large bank. In the spring of 2012 a desk in London that was meant to protect the bank turned out to be making one very large bet."
cover:
  image: /assets/images/articles/jpmorgan-london-whale/cover.jpg
  alt: "Office towers of Canary Wharf in London lit up at dusk, seen across the River Thames with a row of houses on the far bank."
  credit: "Canary Wharf from Greenwich, 25 November 2012, Donnchadh H, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Canary_Wharf_from_Greenwich_-_8248934929.jpg"
  position: "50% 25%"
  creator: "Donnchadh H"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 6 April 2012 Bloomberg and the Wall Street Journal reported on a trader in JPMorgan's London office whose bets on credit derivatives, contracts that pay out when companies default, had grown so large that he was moving the market on his own. Other traders had a name for him: the London Whale. A week later Jamie Dimon, JPMorgan's chief executive, called the story "a complete tempest in a teapot". On 10 May he had to tell investors that the same trades had lost the bank at least $2 billion in six weeks, and that the strategy behind them had been "flawed, complex, poorly reviewed, poorly executed and poorly monitored".[^crs]

How much does a trading loss of that size hurt a bank as large as JPMorgan? In the end the trades cost about $6.2 billion, and yet the bank's profit for the year hardly showed it. The damage showed elsewhere: in the share price, in fines, and in how far investors and regulators were willing to trust the bank's own risk figures. For anyone who reads a bank's accounts, the case shows that a loss the profit can absorb can still be expensive. The figures are JPMorgan's quarterly and yearly accounts from 2005 to 2025 and its share price against the S&P 500 from 2012.

## A Hedge That Turned Into a Bet

The trades came from the Chief Investment Office, a unit that had nothing to do with serving clients. Its job was to invest the deposits JPMorgan did not lend out, several hundred billion dollars, mostly in safe bonds. Next to that it ran a smaller book of these credit derivatives, which was supposed to protect the bank if the economy turned bad.

Over 2011 and early 2012 that book changed character. Instead of simply buying protection, the traders in London started to sell it on a large scale, which means being paid to carry the loss if companies default. They did so mostly through an index of large American companies, and the positions grew until other banks and hedge funds could see them and trade against them. The Senate's investigation later found that the bank's risk limits were broken hundreds of times in early 2012, and that a new model introduced in January roughly halved the risk the book seemed to carry.[^psi] When the positions started to lose money, part of the losses was hidden by valuing them more kindly than the market did.

**A unit that was meant to make the bank safer had become one of the largest traders in its own market.** Ina Drew, who had run the Chief Investment Office for years, left within days of the announcement in May. Bruno Iksil, the trader the press called the Whale, and his managers left later that year.

## The Shares Lost Almost a Third

Investors took the news far more seriously than the size of the loss alone would suggest. JPMorgan's shares fell more than 9% on the day after Dimon's call, while the rest of the market hardly moved:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JPM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-03", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["JPM", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the close of 5 April 2012, the last before the first press reports
rebased = close / close.loc["2012-04-05"] * 100
to_2013 = rebased.loc[:"2013-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="jpw-price" src="/assets/data/article-charts.json" label="Share price of JPMorgan against the S&P 500 with 5 April 2012 set to 100, 2012 to 2013 and 2012 to 2025" code=code_price mcp="What were the closing prices of JPMorgan (JPM) and the S&P 500 (^GSPC) on 5 April 2012, 10 May 2012, 11 May 2012, 4 June 2012, 31 December 2012 and 31 December 2025, from Yahoo Finance?" %}

**By early June 2012 JPMorgan's shares were about 30% below their level before the first reports, while the S&P 500 had lost less than a tenth.** Part of that was Europe: the euro crisis was at its worst that spring and every bank share suffered. But the gap with the market widened sharply the day after the announcement, as investors started to wonder how big the loss would get and what else the bank's risk reports might have missed.

The shares only got back to their level of early April just before Christmas 2012, five months after the second-quarter results had shown how large the loss was. Over the longer run the episode left little trace in the price. At the end of 2025 JPMorgan's shares were about seven times their level of April 2012, while the S&P 500 had grown about fivefold.

## A Profit Even in the Worst Quarter

When JPMorgan reported its second quarter on 13 July 2012, the trades had lost $4.4 billion in that quarter alone and $5.8 billion in the first half of the year. The bank also restated its first quarter, because the traders had valued the positions higher than they were worth. Even so, the quarterly profit hardly shows it:

{% capture code_quarters %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JPM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2013-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# net income applicable to common stock in billions of dollars, 2011 to mid-2013
net_income = income["Net Income"].loc["2011Q1":"2013Q2"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="jpw-quarters" src="/assets/data/article-charts.json" label="Quarterly net income of JPMorgan, 2011 to mid-2013" code=code_quarters mcp="What was the quarterly net income of JPMorgan (JPM) from the first quarter of 2011 to the second quarter of 2013, from FinancialModelingPrep?" %}

**In the quarter with the largest loss, JPMorgan still earned about $4.6 billion for its shareholders.** The rest of the bank was simply too big and too profitable for one portfolio to sink it. Gains elsewhere also made up part of the loss: the Chief Investment Office sold bonds from its large investment portfolio at a profit, and the bank released money it had set aside for bad loans as American borrowers repaid more of their debt.

A bank with a smaller cushion would have reported a loss for the quarter, and investors would have had to ask whether it had enough capital, rather than how good its controls were. At JPMorgan the trades cost a little more than one normal quarter's profit, and that was something the bank could carry.

## The Regulators Sent Their Bill a Year Later

The questions that followed were less about the money lost than about how the loss had been handled. In March 2013 a Senate subcommittee published a 300-page report and held a hearing, concluding that the bank had ignored its own limits, changed its risk model to make the book look smaller and misinformed investors and its regulators in the first weeks.[^psi] In September 2013 JPMorgan agreed to pay about $920 million to the Securities and Exchange Commission, two American bank regulators and the British Financial Conduct Authority. Unusually for a settlement with the SEC, it also admitted the facts behind the charges.[^sec13]

Over the longer run the profits moved on:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JPM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# yearly net income applicable to common stock in billions of dollars, 2005 to 2025
net_income = income["Net Income"].loc["2005":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="jpw-years" src="/assets/data/article-charts.json" label="Yearly net income of JPMorgan, 2005 to 2025" code=code_years mcp="What was the yearly net income of JPMorgan (JPM) from 2005 to 2025, from FinancialModelingPrep?" %}

**In 2012, the year of the loss, JPMorgan earned about $20 billion for its shareholders, more than in any year before.** The dip in 2013 had little to do with the Whale: that year the bank set aside billions for lawsuits over mortgage securities sold before the financial crisis. The fines for the London trades were only a small part of that.

The loss did shape how banks were watched. The Chief Investment Office was cut back, and its credit derivatives were moved to the investment bank and wound down. In Washington the case was used as an example of the kind of trading the Volcker rule, then still being written, should keep out of banks that hold insured deposits.[^crs] In 2025 JPMorgan earned about $56 billion for its shareholders, almost three times what it earned in 2012.

## Then and Now: Allianz and Its Structured Alpha Funds

Eight years later a hedge turned into a bet again, this time at an insurer. Allianz Global Investors U.S., the American fund arm of the German insurer Allianz, ran a set of funds called Structured Alpha that sold options and told pension funds and other investors that they were protected against a market crash. The managers had quietly cut that protection back. When markets fell in March 2020 the funds lost more than $7 billion, and some were wound down.[^doj]

Allianz said on 1 August 2021 that the American investigations into the funds could cost it a great deal of money.[^allianz] Its shares in Frankfurt against the German market, from the last close before that notice:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ALV.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-04", end_date="2022-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["ALV.DE", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the close of 30 July 2021, the last before Allianz's notice of 1 August 2021
rebased = close / close.loc["2021-07-30"] * 100
```
{% endcapture %}
{% include ft-chart.html id="jpw-then-now" src="/assets/data/article-charts.json" label="Share price of Allianz against the DAX with 30 July 2021 set to 100, 2021 to 2022" code=code_then_now mcp="What were the closing prices of Allianz (ALV.DE) and the DAX (^GDAXI) on 30 July 2021, 2 August 2021, 17 May 2022 and 30 December 2022, from Yahoo Finance?" %}

**Allianz's shares fell almost 8% on the first trading day after the notice, while the DAX hardly moved.** On 17 May 2022 the American fund arm pleaded guilty to securities fraud, and Allianz agreed to pay about $6 billion in restitution, fines and penalties, close to what the London trades had cost JPMorgan.[^sec22] As at JPMorgan, the group's profit could take the bill: Allianz earned about €6.5 billion in 2021, only a little less than the year before, and by the end of 2022 its shares had done better than the German market. What it lost was a business, as its American fund arm was no longer allowed to advise American mutual funds for ten years.

For a large financial group with a trading or fund loss of this kind, the figures I would watch are the loss against a normal quarter's profit, the share price against its own market in the days after, and what the regulators decide. JPMorgan lost its money in the trades and Allianz paid most of its bill to the funds' investors, but in both cases the profit of the whole group was big enough to carry it.

[^crs]: [Congressional Research Service, "JP Morgan Trading Losses: Implications for the Volcker Rule and Other Regulation", R42665, 2012](https://www.congress.gov/crs_external_products/R/PDF/R42665/R42665.3.pdf){:target="_blank"}
[^psi]: [US Senate Permanent Subcommittee on Investigations, "JPMorgan Chase Whale Trades: A Case History of Derivatives Risks and Abuses", 15 March 2013](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/REPORT%20-%20JPMorgan%20Chase%20Whale%20Trades%20(3-15-13).pdf){:target="_blank"}
[^sec13]: [US Securities and Exchange Commission, "JPMorgan Chase Agrees to Pay $200 Million and Admits Wrongdoing to Settle SEC Charges", 19 September 2013](https://www.sec.gov/news/press-release/2013-187){:target="_blank"}
[^doj]: [US Department of Justice, "Three Portfolio Managers and Allianz Global Investors U.S. Charged in Connection with Multibillion-Dollar Fraud Scheme", 17 May 2022](https://www.justice.gov/archives/opa/pr/three-portfolio-managers-and-allianz-global-investors-us-charged-connection-multibillion){:target="_blank"}
[^allianz]: [Allianz, "Allianz reassessment of risks relating to Structured Alpha Funds", 1 August 2021](https://www.allianz.com/en/press/news/business/asset_management/210801_Allianz-reassessment-of-risks-relating-to-Structured-Alpha-Funds.html){:target="_blank"}
[^sec22]: [US Securities and Exchange Commission, "SEC Charges Allianz Global Investors and Three Former Senior Portfolio Managers with Multibillion Dollar Securities Fraud", 17 May 2022](https://www.sec.gov/news/press-release/2022-84){:target="_blank"}

### Data and method

**Source:** JPMorgan Chase's (ticker JPM) quarterly accounts for 2011 to mid-2013 and yearly accounts for 2005 to 2025 are from FinancialModelingPrep. Daily closing prices of JPMorgan and the S&P 500 (^GSPC) from January 2012 to 31 December 2025, and of Allianz (ALV.DE) and the DAX (^GDAXI) for 2021 and 2022, are from Yahoo Finance. The size of the losses, the fines and the course of events follow the Senate report, the regulators' releases and the sources above.

**How the series is built:** JPMorgan's fiscal year is the calendar year. Net income is net income applicable to common stock, after the dividends on preferred shares, so it is a little lower than the headline net income in JPMorgan's results ($21.3 billion for 2012). The first quarter of 2012 is shown as restated.

**What I did to it:** prices are set to 100 at the last close before each event: 5 April 2012 for JPMorgan, the day before the first reports (6 April was Good Friday), and 30 July 2021 for Allianz. The first price tab shows daily closes, the second the last close of each week; the numbers in the text come from daily closes. JPMorgan closed at $44.34 on 5 April 2012, fell 9.3% on 11 May 2012 (S&P 500 -0.3%) and reached its low of the year at $31.00 on 4 June 2012, 30.1% lower, when the S&P 500 stood at 91.4. It first closed above its 5 April level again on 20 December 2012. At the end of 2025 JPMorgan stood at 727 ($322.22) and the S&P 500 at 490. Net income applicable to common stock was $4.63 billion in the second quarter of 2012, $17.57 billion in 2011, $19.88 billion in 2012 and $55.68 billion in 2025. Allianz fell 7.8% on 2 August 2021 (DAX +0.2%) and stood at 95.7 on 30 December 2022, against 89.6 for the DAX; its net income was €6.76 billion in 2020 and €6.52 billion in 2021.

**Limits:** the accounts show the loss net of everything else the bank did in the same quarters, including bond sales at a gain by the same office, so the cost of the trades can't be read from the profit alone. The share prices leave out dividends, and in 2012 they also moved with the euro crisis. Allianz's shares and profit moved with its insurance business and with interest rates, which can't be separated from the fund case.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the Senate subcommittee's [report on the whale trades](https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/REPORT%20-%20JPMorgan%20Chase%20Whale%20Trades%20(3-15-13).pdf){:target="_blank"} (2013), the most complete account of how the positions grew and how the risk model was changed; and the Congressional Research Service's [note on the losses and the Volcker rule](https://www.congress.gov/crs_external_products/R/PDF/R42665/R42665.3.pdf){:target="_blank"} (2012).

{% include ft-charts-script.html %}

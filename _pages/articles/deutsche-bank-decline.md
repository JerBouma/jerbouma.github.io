---
title: "Deutsche Bank's Long Decline: Nine Tenths Gone by 2019"
seo_title: "Deutsche Bank's Decline 2007-2019: Losses, Fines and Shares"
date: 2031-02-25 15:00:00 +0100
last_modified_at: 2031-10-21
permalink: /articles/deutsche-bank-decline
excerpt: "In May 2007 Deutsche Bank's shares stood at a record. Twelve years of thin capital, legal bills, losses and new shares later, they had lost about nine tenths of their value, while the DAX had risen by three quarters."
description: "Deutsche Bank from its 2007 record to the 2019 restructuring: thin capital, fines, a 7 billion euro loss, almost four times as many shares and shares down 90%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Germany's largest bank set out in the 1990s to compete with the investment banks of Wall Street. It got through the financial crisis without help from the state, and then spent a decade paying for the years before it."
cover:
  image: /assets/images/articles/deutsche-bank-decline/cover.jpg
  alt: "One of the two glass towers of Deutsche Bank's head office in Frankfurt during its renovation in 2009, with work platforms on its sides and a red crane beside it under a grey sky."
  credit: "DB, Umbau Taunusanlage 12, Stand Mai 2009, Duhon, cropped, CC BY 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:DB,_Umbau_Taunusanlage_12,_Stand_Mai_2009.jpg"
  position: "50% 45%"
  creator: "Duhon"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

On Sunday 7 July 2019 Deutsche Bank told its staff and shareholders that it would stop trading shares for its clients altogether. It would cut about 18,000 jobs, move assets carrying about 74 billion euros of risk into a separate unit to be run down, and book about 7.4 billion euros of costs for all of it.[^transform] Deutsche Bank had spent twenty years building an investment bank to match those of Wall Street, and this was a retreat from much of it.

How did Germany's largest bank get there, and what did it cost its shareholders? Deutsche Bank went into the financial crisis with very little capital of its own behind a very large balance sheet. It got through 2008 without money from the state, but then came the legal bills of the years before 2008, a string of losses and three large share issues. From its record in May 2007 to the end of 2019 its shares lost about nine tenths of their value, dividends included, while the German stock market rose by three quarters. For anyone who reads a bank's accounts, it shows how slowly a bank recovers when its capital is thin and its past keeps sending bills. The figures are Deutsche Bank's yearly accounts from 2006 to 2025 and its share price against the DAX from its record in 2007.

## A Balance Sheet Built to Compete With Wall Street

Deutsche Bank was founded in Berlin in 1870 to finance German trade, and for most of the 20th century it was a German lender to German industry. In 1989 it bought Morgan Grenfell in London and in 1999 Bankers Trust in New York, and its investment bank grew into the largest part of the business. Josef Ackermann, who led the bank from 2002 to 2012, set it the goal of a 25% return on equity before tax: 25 cents of profit a year on each euro of the shareholders' money. Few European banks came close to that.[^ackermann]

A return like that is far easier to reach when a bank has little equity against a lot of assets. One way to see this is to divide the bank's total assets by its equity, which says how many euros of loans, securities and derivatives stand on each euro of the shareholders' own money. In the years up to the crisis that number only grew:

{% capture code_leverage %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DBK.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
balance.index = balance.index.astype(str)

# total assets per euro of equity at the end of each year, 2006 to 2019
leverage = (balance["Total Assets"] / balance["Total Equity"]).loc["2006":"2019"]
```
{% endcapture %}
{% include ft-chart.html id="dbk-leverage" src="/assets/data/article-charts.json" label="Total assets of Deutsche Bank per euro of equity at the end of each year, 2006 to 2019" code=code_leverage mcp="What were the total assets and total equity of Deutsche Bank (DBK.DE) at the end of each year from 2006 to 2019, from FinancialModelingPrep?" %}

**At the end of 2008 Deutsche Bank held about 69 euros of assets for each euro of equity.** A fall of less than 1.5% in the value of its assets would have wiped out its shareholders. Part of that high ratio came from derivatives, contracts whose value depends on the price of something else. Their value swelled in the crisis, and the accounts show them in full on both sides of the balance sheet, but the equity behind them was thin either way.

The bank lost almost 4 billion euros in 2008. Unlike Commerzbank, the second largest German bank, it took no capital from the German state, and in 2009 it was back in profit. For a while it looked like one of the winners of the crisis, the bank that had come through [the collapse of Lehman Brothers](/articles/lehman-brothers-2008-financial-crisis) on its own.

## The Bills of the Boom Years Came Later

The costs of the years before 2008 arrived slowly, through courts and regulators. In April 2015 Deutsche Bank agreed to pay about $2.5 billion to American and British authorities over the manipulation of Libor, the interest rate that banks charged each other and on which loans worth trillions were priced.[^libor] Mortgage securities that it had sold to investors before the crisis were next. In September 2016 the US Department of Justice opened its talks over them with a demand for $14 billion.[^doj14] The bank settled in January 2017 for $7.2 billion, more than half of it as relief for American homeowners.[^doj]

The bills showed up in the profit:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DBK.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# net income in billions of euros, 2006 to 2019 and 2006 to 2025
net_income = income["Net Income"].loc["2006":"2025"] / 1e9
to_2019 = net_income.loc["2006":"2019"]
```
{% endcapture %}
{% include ft-chart.html id="dbk-net-income" src="/assets/data/article-charts.json" label="Net income of Deutsche Bank, 2006 to 2019 and 2006 to 2025" code=code_income mcp="What was the yearly net income of Deutsche Bank (DBK.DE) from 2006 to 2025, from FinancialModelingPrep?" %}

**In 2015 Deutsche Bank lost about 7 billion euros, and from 2015 to 2019 it lost more than 15 billion euros in total.** John Cryan, a British banker who became co-chief executive in the summer of 2015, wrote down the value of businesses the bank had bought and set aside more money for the legal cases. Next to the fines, the investment bank itself was earning less. New rules after the crisis made trading more expensive in capital, and low interest rates in Europe squeezed what the bank earned on its loans and deposits.

## Shareholders Paid for the Repairs

A bank that loses money while it has to hold more capital can only turn to its shareholders. Deutsche Bank asked them for large amounts of new money three times in seven years: about 10 billion euros in 2010 to pay for the takeover of Postbank, about 8.5 billion in 2014 and about 8 billion in 2017, the last at 11.65 euros a share.[^capital] Shareholders who did not buy the new shares saw their part of the bank shrink, and the steps add up:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DBK.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
balance.index = balance.index.astype(str)

# shares issued at the end of each year in billions: share capital over the 2.56 euros each share stands for
shares = (balance["Common Stock"] / 2.56 / 1e9).loc["2006":"2019"]
```
{% endcapture %}
{% include ft-chart.html id="dbk-shares" src="/assets/data/article-charts.json" label="Shares issued by Deutsche Bank at the end of each year, 2006 to 2019" code=code_shares mcp="What was the common stock on the balance sheet of Deutsche Bank (DBK.DE) at the end of each year from 2006 to 2019, from FinancialModelingPrep?" %}

**By 2017 Deutsche Bank had almost four times as many shares as in 2007.** A profit of a billion euros had to be shared over nearly four times as many shares, so even a full recovery of the bank's earnings would have left each share with far less than before. Next to that, an issue of new shares tells the market something. Investors tend to read it as a sign that the bank needs the money more than it would like to admit, and the shares usually fall when one is announced.

## The Retreat of 2019

In March 2019 Deutsche Bank and Commerzbank began talks about a merger, encouraged by the German finance ministry. Six weeks later, on 25 April, the two banks said a merger would not be worth its costs and risks.[^cmz] Christian Sewing, chief executive since April 2018, chose to shrink instead, and the announcement of July 2019 followed.

Over those years the shares lost most of their value:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DBK.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="YahooFinance")

# closing prices adjusted for the capital increases and with dividends reinvested
close = toolkit.get_historical_data()["Adj Close"][["DBK.DE", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at Deutsche Bank's record close of 11 May 2007
rebased = close.loc["2007-05-11":] / close.loc["2007-05-11"] * 100
to_2019 = rebased.loc[:"2019-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="dbk-price" src="/assets/data/article-charts.json" label="Share price of Deutsche Bank with dividends against the DAX with its record close of 11 May 2007 set to 100, 2007 to 2019 and 2007 to 2025" code=code_price mcp="What were the adjusted closing prices of Deutsche Bank (DBK.DE) and the DAX (^GDAXI) on 11 May 2007 and at the end of each year from 2007 to 2025, from Yahoo Finance?" %}

**From its record in May 2007 to the end of 2019, Deutsche Bank's shares lost about 90% of their value with dividends included, while the DAX rose by about three quarters.** The fall came in steps. The crisis of 2008 took away most of it, the Justice Department's demand sent the shares down by about 8% the next day, and in 2018 they halved again as profit stayed out of reach. A bank with more capital could have absorbed each of these blows. Deutsche Bank, with little to spare, took them one after another for more than a decade.

The retreat did work, slowly. Deutsche Bank made a small profit in 2020 and about 5 billion euros in 2022. In 2025 its net income was about 6.2 billion euros, the highest since 2007, and it held about 18 euros of assets for each euro of equity. At the end of 2025 its shares, with dividends, were worth more than five times their level at the end of 2019, and still almost half below their 2007 record. The DAX had more than tripled since that record.

## Then and Now: Credit Suisse

Credit Suisse, the second largest Swiss bank, went down the same road and did not come back. In March 2021 the finance company Greensill collapsed, and investment funds that Credit Suisse had sold to its clients, and that had lent to Greensill, were frozen. A few weeks later Archegos, a family office (a private firm that invests a family's money), could not pay its debts, and Credit Suisse lost about 5 billion Swiss francs on it, more than any other bank. In 2022 a new chief executive came with a new strategy. The bank lost about 7.3 billion francs that year, and in October its clients began to take their money out.

Credit Suisse against the Swiss stock market, to its last day of trading:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CSGN.SW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-12-01", end_date="2023-06-12", benchmark_ticker="^SSMI", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["CSGN.SW", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the last close of 2020
rebased = close.loc["2020-12-30":] / close.loc["2020-12-30"] * 100
```
{% endcapture %}
{% include ft-chart.html id="dbk-then-now" src="/assets/data/article-charts.json" label="Share price of Credit Suisse against the SMI with 30 December 2020 set to 100, to 12 June 2023" code=code_then_now mcp="What were the closing prices of Credit Suisse (CSGN.SW) and the SMI (^SSMI) on 30 December 2020, 29 March 2021, 30 December 2022, 17 March 2023, 20 March 2023 and 12 June 2023, from FinancialModelingPrep?" %}

**By its last day of trading in June 2023 Credit Suisse's shares had lost about 93% of their value since the end of 2020, while the Swiss market was up about 6%.** After [the collapse of Silicon Valley Bank](/articles/silicon-valley-bank-collapse-2023) in March 2023, clients took their money out of Credit Suisse even faster. On Sunday 19 March the Swiss government, its central bank and its regulator arranged a takeover by UBS for about 3 billion francs, in UBS shares. The holders of about 16 billion francs of its riskiest bonds got nothing.[^ubs] The shares fell by more than half the next day. Deutsche Bank had years to repair itself, paid for by its shareholders, and its depositors never ran. Credit Suisse lost its clients' trust before the repairs were done.

For a bank in a long decline, the figures I would watch are the legal costs against the profit before them, the equity against the total assets, and the number of shares, which shows how often the shareholders were asked to pay. Of these, the equity against the assets says the most about how much time a bank has left to repair itself.

[^transform]: [Deutsche Bank, "Deutsche Bank announces radical transformation", 7 July 2019](https://www.db.com/news/detail/20190707-deutsche-bank-announces-radical-transformation?language_id=1){:target="_blank"}
[^ackermann]: [The Irish Times, "Deutsche Bank profits beat CEO target"](https://www.irishtimes.com/news/deutsche-bank-profits-beat-ceo-target-1.770631){:target="_blank"}
[^libor]: [Deutsche Bank, "Deutsche Bank agrees to joint settlement of all remaining investigations with US and UK regulators over interbank offered rates benchmarks", 23 April 2015](https://www.db.com/news/detail/20150423-deutsche-bank-agrees-to-joint-settlement-of-all-remaining-investigations-with-us-and-uk-regulators-over-interbank-offered-rates-benchmarks){:target="_blank"}
[^doj14]: [Deutsche Bank, "Deutsche Bank confirms negotiations with DoJ regarding RMBS", 15 September 2016](https://www.db.com/news/detail/20160915-deutsche-bank-confirms-negotiations-with-doj-regarding-rmbs){:target="_blank"}
[^doj]: [US Department of Justice, "Deutsche Bank Agrees to Pay $7.2 Billion for Misleading Investors in its Sale of Residential Mortgage-Backed Securities", 17 January 2017](https://www.justice.gov/opa/pr/deutsche-bank-agrees-pay-72-billion-misleading-investors-its-sale-residential-mortgage-backed){:target="_blank"}
[^capital]: [Deutsche Bank, "Deutsche Bank successfully completes capital increase", 7 April 2017](https://www.db.com/news/detail/20170407-deutsche-bank-successfully-completes-capital-increase?language_id=1){:target="_blank"}
[^cmz]: [Deutsche Bank, "Deutsche Bank and Commerzbank discontinue discussions", 25 April 2019](https://www.db.com/news/detail/20190425-deutsche-bank-and-commerzbank-discontinue-discussions){:target="_blank"}
[^ubs]: [FINMA, "FINMA approves merger of UBS and Credit Suisse", 19 March 2023](https://www.finma.ch/en/news/2023/03/20230319-mm-cs-ubs/){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Deutsche Bank (ticker DBK.DE) for 2006 to 2025 are from FinancialModelingPrep. Daily closing prices of Deutsche Bank on Xetra and of the DAX (^GDAXI) from 2 January 2007 to 30 December 2025 are from Yahoo Finance, and those of Credit Suisse (CSGN.SW) and the SMI (^SSMI) from 1 December 2020 to 12 June 2023 from FinancialModelingPrep. The restructuring, the fines, the capital increases, the merger talks and the takeover of Credit Suisse follow the releases above; Credit Suisse's losses come from its accounts and results.

**How the series is built:** Deutsche Bank's fiscal year is the calendar year and its accounts are in euros under IFRS; 2006 is the year as restated in the 2007 accounts, its first under IFRS, and the years before follow US GAAP, which nets derivatives, so they are left out. Net income is after the share of minority shareholders and the coupons on the bank's additional tier 1 bonds. The number of shares is the share capital divided by 2.56 euros, the amount each of its no-par shares stands for.

**What I did to it:** prices are set to 100 at Deutsche Bank's record close of 11 May 2007 and at the last close of 2020 for Credit Suisse. Deutsche Bank's prices are adjusted for its capital increases and include dividends, like the DAX, which is a performance index; Credit Suisse and the SMI are prices without dividends, and Credit Suisse's are not adjusted for its rights issue of late 2022. The long charts show the last close of each week; the numbers in the text come from daily closes. Against 11 May 2007, Deutsche Bank stood at 27 and the DAX at 64 on 30 December 2008, at 10.4 and 177 on 30 December 2019, and at 55 and 327 on 30 December 2025. The shares fell 8.5% on 16 September 2016 and 5.4% on 8 July 2019. Total assets were 69.0 times equity at the end of 2008, 20.9 times at the end of 2019 and 17.9 times at the end of 2025. Net income was 6.47 billion euros in 2007, -3.84 billion in 2008, -7.02 billion in 2015, -5.72 billion in 2019 and 6.17 billion in 2025; the losses from 2015 to 2019 add up to 15.5 billion. Shares issued rose from 0.53 billion at the end of 2007 to 2.07 billion at the end of 2017. Against 30 December 2020, Credit Suisse closed at 16.3 on 17 March 2023, at 7.2 on 20 March 2023 (55.8% lower in a day) and at 7.2 on 12 June 2023, when the SMI stood at 105.6; its net loss was 7.31 billion francs in 2022.

**Limits:** total assets per euro of equity is a simple accounting measure; regulators weigh assets by their risk and count derivatives differently, so the level is not the bank's regulatory leverage ratio. The share price of a bank moves with interest rates, the economy and the rest of the sector as much as with its own news, so the chart shows the timing of the events, not how much each one cost. Credit Suisse's prices around its rights issue of late 2022 fall by more than its value did.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Anat Admati, Peter DeMarzo, Martin Hellwig and Paul Pfleiderer (2013), "[Fallacies, Irrelevant Facts, and Myths in the Discussion of Capital Regulation: Why Bank Equity is Not Socially Expensive](https://www.gsb.stanford.edu/faculty-research/working-papers/fallacies-irrelevant-facts-myths-discussion-capital-regulation-why){:target="_blank"}", Stanford Graduate School of Business, on why banks with more equity are safer without being much more expensive; and Stewart Myers and Nicholas Majluf (1984), "[Corporate Financing and Investment Decisions When Firms Have Information That Investors Do Not Have](https://doi.org/10.1016/0304-405X(84)90023-0){:target="_blank"}", Journal of Financial Economics, on why share prices tend to fall when a company issues new shares.

{% include ft-charts-script.html %}

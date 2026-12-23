---
title: "ING's 2008 Rescue: Ten Billion From the State, Then a Split"
seo_title: "ING in the 2008 Crisis: State Aid, the Split and the Shares"
date: 2031-04-08 15:00:00 +0200
last_modified_at: 2031-12-02
permalink: /articles/ing-2008-rescue
excerpt: "In October 2008 the Dutch state put 10 billion euros into ING. The bank paid it back with a premium, but Brussels made it sell its insurers, and from its 2007 high to March 2009 the share lost 93%."
description: "ING in the 2008 financial crisis: 10 billion euros of Dutch state capital, the Alt-A mortgage deal, the split of bank and insurer and a share price down 93%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "ING was a bank and an insurer in one, with savers in many countries. In the autumn of 2008 it needed the Dutch state, and the price of that help was the end of the combination."
cover:
  image: /assets/images/articles/ing-2008-rescue/cover.jpg
  alt: "Black and white photograph of a woman in a white coat working a machine at the Dutch postal giro service in The Hague in 1935, with a colleague and filing cabinets behind her."
  credit: "Medewerker Postcheque en Girodienst in Den Haag aan het werk, Wiel van der Randen, 1935, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Medewerker_Postcheque_en_Girodienst_in_Den_Haag_aan_het_werk,_SFA002011959.jpg"
  position: "60% 15%"
  creator: "Wiel van der Randen"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Sunday 19 October 2008 the Dutch government announced that it would put 10 billion euros into ING, the largest financial group in the Netherlands.[^oct2008] On the Friday before, its shares had lost more than a quarter of their value in a single day.

How did a group with savers and policyholders in dozens of countries end up needing the state, and what did the rescue cost its shareholders? ING carried a very large balance sheet on a thin layer of equity, the shareholders' own money. Part of what it owned was American mortgage bonds, which lost value when the housing market in the United States turned. The state got its money back with a premium, but to have the aid approved by the European Commission, ING had to give up its insurance businesses.

From its highest point of 2007, in February, to its low in March 2009 the share lost 93% of its value. For anyone who reads the accounts of a financial group, ING shows that state aid saves the company first, and its shareholders only much later, if at all. The figures are ING's yearly accounts from 2000 to 2025 and its share price against the Amsterdam AEX index from its high of 2007.

## A Bank and an Insurer on Thin Equity

ING was formed in 1991, when a Dutch insurer merged with NMB Postbank. The Postbank part came from the state's own postal savings bank and giro service, which millions of Dutch households used for their payments. The idea was bancassurance: one group that sells savings accounts, mortgages, life insurance and pensions to the same customers. In the years after, ING bought Barings, the British bank that had collapsed in 1995, and opened online savings banks under the name ING Direct in the United States, Canada, Germany, Spain and other countries. Those savings banks paid a good rate on deposits and had to put the money somewhere. In the United States a large part went into bonds built from American mortgages.

The group's balance sheet, everything it owned and had lent out, grew to well over a trillion euros. One way to see how much risk that carried is to divide the total assets by the equity, which says how many euros of loans, bonds and other assets stand on each euro of the shareholders' own money:

{% capture code_leverage %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ING"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
balance.index = balance.index.astype(str)

# total assets per euro of equity at the end of each year, 2000 to 2012
leverage = (balance["Total Assets"] / balance["Total Equity"]).loc["2000":"2012"]
```
{% endcapture %}
{% include ft-chart.html id="ing-leverage" src="/assets/data/article-charts.json" label="Total assets of ING per euro of equity at the end of each year, 2000 to 2012" code=code_leverage mcp="What were the total assets and total equity of ING at the end of each year from 2000 to 2012 in euros, from FinancialModelingPrep?" %}

**At the end of 2007 ING held about 33 euros of assets for each euro of equity, and a year later about 46, even after the state's money had come in.** The jump in 2008 came from the equity, which shrank. The loss of the year, the fall in value of the insurer's shares and bonds and the write-downs on the mortgage bonds took a large bite out of the shareholders' money, while the balance sheet stayed as large as it was. For a group that looked after the savings and pensions of millions of clients, that left very little room for losses.

## The Weekend the State Stepped In

October 2008 was the month in which European governments rescued one bank after another, a few weeks after Lehman Brothers collapsed in New York. In the Netherlands the state had already taken over the Dutch parts of Fortis, including ABN AMRO. ING's own trouble came from the falling value of its investments and from American mortgage bonds of the Alt-A kind, built from loans to borrowers who were a step above subprime but often had to show little proof of income.

The state did not buy ordinary shares. It bought special securities for 10 billion euros, which counted as core capital, the strongest kind of capital a bank can hold, and which ING could buy back at any time for 150% of what the state had paid. In January 2009 a second deal followed: the state took over most of the risk on ING's American Alt-A mortgage bonds.[^iabf] On the same day ING's chief executive Michel Tilmant stepped down, and Jan Hommen, the chairman of the supervisory board, took his place.[^ceo]

The share had been falling since early 2007, and it moved wildly on each step of the rescue:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INGA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", benchmark_ticker="^AEX", convert_currency=False, enforce_source="YahooFinance")

# closing prices without dividends
close = toolkit.get_historical_data()["Close"][["INGA.AS", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at ING's highest close of 2007, on 9 February
rebased = close.loc["2007-02-09":] / close.loc["2007-02-09"] * 100
to_2009 = rebased.loc[:"2009-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="ing-price" src="/assets/data/article-charts.json" label="Share price of ING against the AEX with its highest close of 2007, on 9 February, set to 100, 2007 to 2009 and 2007 to 2025" code=code_price mcp="What were the closing prices of ING (INGA.AS) and the AEX (^AEX) on 9 February 2007, 6 March 2009 and at the end of each year from 2007 to 2025, from Yahoo Finance?" %}

**From its high of 9 February 2007 to its low on 6 March 2009, the ING share lost about 93% of its value, while the AEX lost about 61%.** On the Monday after the rescue the share rose by more than a quarter, and it did the same on the day of the mortgage deal in January. Neither jump stopped the fall for long. Once the state had settled that ING would survive, the open question for investors in the winter of 2008 and 2009 was how much of it would still belong to its shareholders.

## Brussels Asked for a Split

State aid in the European Union needs the approval of the European Commission, which asks a rescued company to give something up, so that it does not compete with its rivals on taxpayers' money. ING gave up its whole insurance side. In October 2009 it announced that it would split off its insurance and investment management businesses and sell them, sell ING Direct in the United States, and raise 7.5 billion euros from its own shareholders to pay back half of the state's money. In return the state agreed that ING would pay at most 13% extra on that half, instead of the 50% of the original deal.[^plan] On the day of the announcement the share fell by almost a fifth.

The sales took until 2016. ING Direct USA went to Capital One in 2012, the American insurance business was listed in New York in 2013 and the European one in Amsterdam in 2014, after which ING sold its remaining shares in both. What was left was a bank:

{% capture code_assets %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ING"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2016-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
balance.index = balance.index.astype(str)

# total assets in billions of euros, 2005 to 2016
assets = (balance["Total Assets"] / 1e9).loc["2005":"2016"]
```
{% endcapture %}
{% include ft-chart.html id="ing-assets" src="/assets/data/article-charts.json" label="Total assets of ING at the end of each year in billions of euros, 2005 to 2016" code=code_assets mcp="What were the total assets of ING at the end of each year from 2005 to 2016 in euros, from FinancialModelingPrep?" %}

**By the end of 2016 ING's balance sheet was about 845 billion euros, more than a third smaller than at the end of 2008.** The state was paid back in steps, and the last payment came in November 2014. In total ING paid 13.5 billion euros, interest and premiums included, for the 10 billion it had received.[^repay] The shareholders did far less well. In the rights issue of December 2009, ING sold new shares to its existing shareholders below the market price, so those who did not pay in more owned a smaller part of the bank afterwards.

The bank that remained did well. In 2025 ING earned about 6.3 billion euros. A shareholder who bought in February 2007 and took up the new shares of 2009 was still about 10% down at the end of 2025, before dividends, while the AEX stood almost twice as high as it did then. Dividends narrow that gap. Even so, what the shareholders of 2007 held at the end was a stake in a smaller company.

## Then and Now: TUI

In the spring of 2020 the pandemic stopped travel, and TUI, the German tour operator with its own airlines, hotels and cruise ships, had almost no income for months. The German state helped in three rounds in 2020, with loans from the state bank KfW and money from the Economic Stabilisation Fund, partly in securities that could later be turned into shares.[^tui] As with ING, the state wanted its money back, and TUI paid it back largely by selling new shares to its own shareholders.

TUI's shares did not recover the way the DAX, Germany's main share index, did:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TUI1.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-12-01", end_date="2025-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["TUI1.DE", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the last close of 2019
rebased = close.loc["2019-12-30":] / close.loc["2019-12-30"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ing-then-now" src="/assets/data/article-charts.json" label="Share price of TUI against the DAX with the last close of 2019 set to 100, to 30 December 2025" code=code_then_now mcp="What were the closing prices of TUI (TUI1.DE) and the DAX (^GDAXI) at the end of each year from 2019 to 2025, from Yahoo Finance?" %}

**From the end of 2019 to the end of 2025 TUI's shares lost about 72% of their value, while the DAX rose by about 85%.** In the spring of 2023 TUI sold about 1.8 billion euros of new shares to its shareholders, and with that money it paid back the last of the state's support.[^tuirepay] The company came through, and its shareholders from before the pandemic paid for that with a much smaller share of it, as ING's had a decade earlier.

For a company that takes state aid, the figures I would watch are the terms on which the state can be paid back, which set what the company owes before shareholders see anything, and the number of shares, which shows how much of the company the old shareholders give up to pay for it. At ING the state's terms were set in one weekend in October 2008, and the new shares that paid for them were sold a year later, after the share price had lost most of its value.

[^oct2008]: [ING Groep, Form 6-K with the press release "ING to strengthen core capital by EUR 10 billion" of 19 October 2008, filed 21 October 2008](https://www.sec.gov/Archives/edgar/data/1039765/000095012308013061/y72011ae6vk.htm){:target="_blank"}
[^iabf]: [ING Groep, Form 6-K on the Illiquid Assets Back-up Facility with the Dutch State, 2009](https://www.sec.gov/Archives/edgar/data/0001039765/000095012309009000/y77200ae6vk.htm){:target="_blank"}
[^ceo]: [ING Groep, Form 6-K with the press release "Michel Tilmant to step down as CEO of ING Group; Jan Hommen to be appointed as new CEO" of 26 January 2009](https://www.sec.gov/Archives/edgar/data/1039765/000095012309001294/y74070be6vk.htm){:target="_blank"}
[^plan]: [ING Groep, "Accelerating the Journey Back to Basics", presentation of 26 October 2009 filed with the SEC](https://www.sec.gov/Archives/edgar/data/1039765/000095012309053155/u07803fwp.htm){:target="_blank"}
[^repay]: [DutchNews, "ING to repay last of state loan on Friday", 5 November 2014](https://www.dutchnews.nl/2014/11/ing-to-repay-last-of-state-loan-on-friday){:target="_blank"}
[^tui]: [TUI Group, "TUI agrees further financing package", ad hoc announcement of 2 December 2020](https://www.tuigroup.com/en-en/investors/news/2020/ad-hoc-announcements/20201202){:target="_blank"}
[^tuirepay]: [TUI Group, investor news of 28 April 2023 on the full repayment of the stabilisation measures](https://www.tuigroup.com/en-en/investors/news/2023/ir-news/20230428){:target="_blank"}

### Data and method

**Source:** the yearly accounts of ING for 2000 to 2025 are from FinancialModelingPrep, under the ticker of its New York listing (ING), in euros. Daily closing prices of ING in Amsterdam (INGA.AS) and of the AEX (^AEX) from 9 February 2007 to 31 December 2025, and those of TUI (TUI1.DE) and the DAX (^GDAXI) from 30 December 2019 to 30 December 2025, are from Yahoo Finance. The rescue, the mortgage deal, the restructuring plan, the repayments and TUI's support follow the sources above; ING sold its last block of shares in its European insurer on 14 April 2016.

**How the series is built:** ING's fiscal year is the calendar year. Total assets and total equity are those of the whole group, bank and insurers together, as long as the insurers were part of it. Equity from 2008 includes the 10 billion euros of securities the state bought. FinancialModelingPrep's net income for 2008 and 2009 (-3.49 billion and -2.10 billion euros) does not match the losses ING reported (729 million and 935 million euros), so the article uses no net income chart for those years; earnings per share times the number of shares gives -0.72 billion for 2008, in line with ING's figure. Net income for 2025 is 6.33 billion euros.

**What I did to it:** prices are set to 100 at ING's highest close of 2007, on 9 February (its highest close of all was in January 2001), and at TUI's last close of 2019. All prices are without dividends. Yahoo Finance adjusts ING's prices before December 2009 for that month's rights issue, and TUI's for its capital increases and its share consolidation of ten shares into one in February 2023, so the levels are lower than the prices traded at the time and the percentage changes are those of a shareholder who took up the new shares. The long charts show the last close of each week, plus ING's low of 6 March 2009; the numbers in the text come from daily closes. Against that high, ING stood at 7.2 on 6 March 2009 (the AEX at 39.3) and at 90.2 at the end of 2025 (the AEX at 187.5). On 17 October 2008 ING fell 27.5%, on 20 October it rose 29.2%, on 26 January 2009 it rose 27.7% and on 26 October 2009 it fell 18.0%. Total assets were 33.2 times equity at the end of 2007 and 45.9 times at the end of 2008 (about 70 times without the state's securities), and 1,328.6 billion euros at the end of 2008 against 845.1 billion at the end of 2016. TUI stood at 27.9 at the end of 2025 against the end of 2019, the DAX at 184.8.

**Limits:** total assets per euro of equity is a simple accounting measure and not the regulatory leverage ratio, and for a group with an insurer it mixes two kinds of balance sheet. The share price of a bank moves with the economy and the rest of the sector as much as with its own news, so the chart shows the timing of the events, not what each one cost. The fall in total assets after 2009 also reflects the sale of ING Direct USA and the shrinking of other parts of the bank, not only the insurers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Luc Laeven and Fabián Valencia (2012), "[Systemic Banking Crises Database: An Update](https://www.imf.org/en/Publications/WP/Issues/2016/12/31/Systemic-Banking-Crises-Database-An-Update-26015){:target="_blank"}", IMF Working Paper 12/163, on what the rescues of 2007 to 2011 cost the states that made them; and Gary Gorton (2008), "[The Panic of 2007](https://www.nber.org/papers/w14358){:target="_blank"}", NBER Working Paper 14358, on how the losses on American mortgages spread through the securities built from them.

{% include ft-charts-script.html %}

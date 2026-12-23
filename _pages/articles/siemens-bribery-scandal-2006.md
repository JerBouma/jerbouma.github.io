---
title: "Siemens' 2006 Bribery Scandal: $1.6 Billion in Fines"
seo_title: "Siemens Bribery Scandal of 2006: What It Cost the Company"
date: 2029-05-15 15:00:00 +0200
last_modified_at: 2028-04-18
permalink: /articles/siemens-bribery-scandal-2006
excerpt: "Police searched Siemens in November 2006 and its shares rose that day. Two years later it paid $1.6 billion in the largest bribery settlement of its time, and almost everyone at the top had gone."
description: "The Siemens bribery scandal of 2006 in numbers: the raids, a new chief executive, $1.6 billion in US and German fines, profit in fiscal 2008 and the share price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For years Siemens won contracts abroad with bribes paid from cash desks and secret accounts. When the police came, investors barely reacted, but the company itself was rebuilt from the top down."
cover:
  image: /assets/images/articles/siemens-bribery-scandal-2006/cover.jpg
  alt: "A pale classical palace with a red tiled roof behind an equestrian statue on a wide square in Munich, with autumn trees on both sides."
  credit: "Wittelsbacherplatz in Munich with the Palais Ludwig Ferdinand, then the head office of Siemens, photo by Andreas Praefcke, November 2009, CC BY 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:M%C3%BCnchen_Wittelsbacherplatz_2009.jpg"
  position: "50% 55%"
  creator: "Andreas Praefcke"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

On Wednesday 15 November 2006 about 200 police officers and prosecutors searched some 30 offices of Siemens and homes of its managers in and around Munich. They were looking into money that had gone missing from the telephone-equipment division. The prosecutors suspected that it had ended up with officials abroad who handed out contracts. Siemens was Europe's largest engineering group at the time, with some 475,000 employees in 190 countries.[^siemens]

What does a bribery scandal of this kind cost a company, and did its investors see it coming? Over the next two years the fines in Germany and the United States reached $1.6 billion, the most any company had paid for corruption, and almost the whole top of the company was replaced. The shares, however, rose on the day of the raids and were far higher by the next summer. The figures here are Siemens' share price in Frankfurt and the DAX, Germany's main share index, from 2005, and Siemens' annual accounts from fiscal 2003.

## The Shares Rose on the Day of the Raids

Bribery was how parts of Siemens did business abroad. Until 1999 German companies could even deduct bribes paid to foreign officials from their taxes, and inside Siemens the habit had outlived the law. The company's own investigators later found cash desks in its offices where employees could pick up as much as a million euros at a time, and more than a billion euros taken out of accounts in Austria, Switzerland and Liechtenstein in the 1990s.[^siemens] None of this was known to investors in November 2006, and the first reports spoke of a few managers in one division. The market treated it that way:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Siemens and the DAX in Frankfurt, fetched two years at a time
parts = []
for year in range(2005, 2026, 2):
    toolkit = Toolkit(["SIE.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 1, 2025)}-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 14 November 2006, the last close before the raids, set to 100
price = close.loc["2005-01-01":"2025-12-31"]
price = price / price.loc["2006-11-14"] * 100
```
{% endcapture %}
{% include ft-chart.html id="sie-price" src="/assets/data/article-charts.json" label="Daily closing price of Siemens and the DAX in Frankfurt with 14 November 2006 set to 100, 2005 to 2009 and 2005 to 2025" code=code_price mcp="What were the closing prices of Siemens (SIE.DE) and the DAX (^GDAXI) on 14 November 2006, 15 November 2006, 25 April 2007, 9 July 2007, 15 December 2008 and 30 December 2025?" %}

**Siemens' shares rose 0.8% on the day of the raids, and by the summer of 2007 they were almost half higher.** The DAX rose by about a quarter over the same months. German shares were in a boom, and Siemens was in the middle of a restructuring that investors liked: it had sold or merged its weaker businesses, such as mobile phones and the telephone networks it put into a joint venture with Nokia, and its profit was growing. That is my reading of why the scandal hardly showed in the price. The data shows the timing, not the cause.

## The Board Replaced the Men at the Top

Inside the company the scandal grew quickly. Within weeks Siemens hired the American law firm Debevoise & Plimpton and the accountants Deloitte to investigate on its own account, and the questions moved from one division to the whole group: power plants, medical equipment, transport and telecoms.[^siemens] The longer it went on, the harder it became to believe that the people at the top had not known.

In April 2007 Heinrich von Pierer, who had been chief executive from 1992 to 2005 and then chairman of the supervisory board, stepped down. A week later, on 25 April, his successor as chief executive, Klaus Kleinfeld, said he was no longer available for a new contract after the board had put off talks about extending it.[^ap] Gerhard Cromme, the chairman of ThyssenKrupp, took over the supervisory board, and in July Peter Löscher, an Austrian who came from the American drug maker Merck, became the first chief executive Siemens had hired from outside. Most of the managing board was replaced in the year after. The shares fell about 1% on the day Kleinfeld announced his exit, while the DAX rose by about as much.

## The Bill Came Two Years Later

The first fine came in October 2007, when a Munich court ordered Siemens to pay €201 million over the bribes paid by its telecoms division. The rest was settled on 15 December 2008 with the American authorities and the prosecutors in Munich, which brought the fines to $1.6 billion in all. Siemens pleaded guilty to breaking the American rules on bookkeeping and internal controls.[^lit] The US Securities and Exchange Commission (SEC) found thousands of payments between 2001 and 2007, together about $1.4 billion, made to bribe officials in countries from Argentina to China.[^sec] On top of the fines came more than half a billion euros for the lawyers and accountants of the investigation, and the cost of the compliance department that was built afterwards.

Siemens had set aside about €1 billion for the fines in its fiscal year to September 2008, the same year in which it also booked the cost of cutting thousands of jobs:[^20f]

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SIE.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T

# profit from continuing operations in billions of euros, fiscal years to 30 September
profit = income["Net Income from Continuing Operations"] / 1e9
profit.index = profit.index.astype(str)
profit = profit.loc["2003":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="sie-profit" src="/assets/data/article-charts.json" label="Profit of Siemens from continuing operations in billions of euros per fiscal year to 30 September, 2003 to 2012 and 2003 to 2025" code=code_profit mcp="What was the net income from continuing operations of Siemens (SIE.DE) in each fiscal year from 2003 to 2025?" %}

**Profit from continuing operations fell by more than half in fiscal 2008, to €1.9 billion.** The amount set aside for the fines was about a quarter of the profit Siemens had made in a good year such as fiscal 2007, so the fines hurt, but they did not threaten the company. Two years later profit was back above the level from before the scandal.

The share price tells the same story less clearly, because the financial crisis came at the same time. Siemens fell further than the DAX in 2008, and on the day of the settlement its shares were more than a third below their level before the raids. The data cannot separate the scandal from the crisis in that fall. By then, however, the fines were known and provided for, and in the two weeks after the settlement the shares rose by about a tenth, far more than the DAX.

Siemens has since split off a large part of itself: the lighting maker Osram, the medical business, which it listed as Siemens Healthineers, and the power business, now Siemens Energy. Even so, in fiscal 2025 it made a profit of €8.3 billion from continuing operations, more than four times as much as in 2008. At the end of December 2025 its shares closed at €239, more than three times their level before the raids, without counting the dividends and the spin-off shares its owners received along the way.

## Clean Contracts Became Part of the Business

The case showed that bribery at Siemens went well beyond a few people. The SEC found it in most of the group's businesses and over many years, with the money paid through consultants, sham contracts and cash.[^sec] Löscher's answer was to change how Siemens sold. Payments to outside consultants now needed approval from compliance officers, who check that rules are followed, and success fees for such consultants were banned. The group was also reorganised into three sectors (industry, energy and healthcare), each with a clear line of command, instead of a dozen divisions that had run themselves.[^siemens]

For an investor the lesson is about where the risk sat. Siemens sold power plants, trains and telephone networks to governments, often in countries where officials expected to be paid. Revenue in those markets looked the same in the accounts whether it was won cleanly or not. The cost only showed up years later, in the fines and the legal bills, and in the contracts Siemens could no longer win the old way.

## Then and Now: Airbus Paid Three Times as Much

The same thing happened at Airbus a decade later. In 2016 the aircraft maker told the British authorities that it had found problems with how outside agents had helped it win orders. In August 2016 Britain's Serious Fraud Office opened an investigation, later joined by the French financial prosecutors and the American Department of Justice. Investors paid far more attention to the order book:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Airbus and the CAC 40 in Paris, fetched two years at a time
parts = []
for year in [2016, 2018, 2020]:
    toolkit = Toolkit(["AIR.PA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 1, 2020)}-12-31", benchmark_ticker="^FCHI", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 5 August 2016, the last close before the investigation was announced, set to 100
price = close.loc["2016-01-01":"2020-12-31"]
price = price / price.loc["2016-08-05"] * 100
```
{% endcapture %}
{% include ft-chart.html id="sie-then-now" src="/assets/data/article-charts.json" label="Daily closing price of Airbus and the CAC 40 in Paris with 5 August 2016 set to 100, January 2016 to December 2020" code=code_then_now mcp="What were the closing prices of Airbus (AIR.PA) and the CAC 40 (^FCHI) on 5 August 2016, 31 January 2020, 3 February 2020 and 31 December 2020?" %}

**By the day of the settlement Airbus's shares were about two and a half times their level before the investigation.** The demand for new aircraft was strong and Airbus had years of orders to build. On 31 January 2020 it agreed to pay €3.6 billion to France, Britain and the United States, about three times what Siemens had paid and the largest settlement for bribery up to then.[^sfo] It booked the penalties in its accounts for 2019, which ended in a net loss of about €1.4 billion, and the shares hardly moved on the next trading day.[^airbus] What did hurt the shares came six weeks later, when the pandemic grounded the airlines, and at the end of 2020 the shares were about a third below their level on the day of the settlement.

In both cases investors treated the fine as a cost that a strong business could carry, and that turned out to be right. What I would watch at any company that sells large contracts to governments is what it pays to agents and consultants who help it win them, and how much of its revenue comes from countries where that help is usual. Those payments are where both scandals started, long before any fine.

[^siemens]: [Siemens, statement on the investigation and summary of findings with respect to the proceedings in Munich and the US, 15 December 2008](https://assets.new.siemens.com/siemens/assets/api/uuid:bb60b225-3c23-4343-8fd0-131bff2f8529/summary-e.pdf){:target="_blank"}
[^ap]: [The Associated Press, "Siemens CEO says he won't renew contract", 25 April 2007 (NBC News)](https://www.nbcnews.com/id/wbna18312554){:target="_blank"}
[^lit]: [US Securities and Exchange Commission, litigation release 20829, 15 December 2008](https://www.sec.gov/litigation/litreleases/2008/lr20829.htm){:target="_blank"}
[^sec]: [US Securities and Exchange Commission, press release 2008-294, 15 December 2008](https://www.sec.gov/news/press/2008/2008-294.htm){:target="_blank"}
[^20f]: [Siemens, annual report on Form 20-F for fiscal 2008 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0001135644/000132693208000323/f02099e20vf.htm){:target="_blank"}
[^sfo]: [Serious Fraud Office, "SFO enters into €991m Deferred Prosecution Agreement with Airbus as part of a €3.6bn global resolution", 31 January 2020](https://www.sfo.gov.uk/2020/01/31/sfo-enters-into-e991m-deferred-prosecution-agreement-with-airbus-as-part-of-a-e3-6bn-global-resolution/){:target="_blank"}
[^airbus]: [Airbus, "Airbus reaches agreements with French, U.K. and U.S. authorities", 31 January 2020](https://www.airbus.com/en/newsroom/press-releases/2020-01-airbus-reaches-agreements-with-french-uk-and-us-authorities){:target="_blank"}

### Data and method

**Source:** the daily share prices of Siemens (ticker SIE.DE) and the DAX (^GDAXI) in Frankfurt, of Airbus (AIR.PA) and the CAC 40 (^FCHI) in Paris, and the annual accounts of Siemens and Airbus, are from FinancialModelingPrep. The dates of the raids and the investigation follow Siemens' statement of 15 December 2008; the change of management follows the Associated Press report of 25 April 2007; the fines and the payments follow the SEC's releases of 15 December 2008, and the provision follows Siemens' annual report for fiscal 2008. In the settlement of December 2008 Siemens paid $450 million to the US Department of Justice, $350 million to the SEC and €395 million to the prosecutors in Munich; the SEC counted at least 4,283 payments. Of the Airbus settlement, €2.1 billion went to France, €991 million to Britain and €526 million to the United States. The Airbus facts follow the releases of the Serious Fraud Office and Airbus of 31 January 2020.

**How the series is built:** Siemens' fiscal year runs from October to September and is shown under the year it ends in. Profit is the profit after tax from continuing operations, with earlier years restated by Siemens for businesses it later sold or spun off; Siemens' own net income for fiscal 2008 was €5.9 billion because it includes the gain on the sale of its car-parts business, Siemens VDO. Prices are in euros, adjusted for share splits, without dividends and without the shares of Osram and Siemens Energy that Siemens shareholders received.

**What I did to it:** prices are set to 100 at the last close before the news: 14 November 2006 for Siemens and the DAX, 5 August 2016 for Airbus and the CAC 40. On 15 November 2006 Siemens rose 0.8% and the DAX 0.7%; on 25 April 2007 Siemens fell 0.9% and the DAX rose 1.0%. Siemens peaked at 148.8 on 9 July 2007, against 125.4 for the DAX at the end of June 2007, stood at 63.1 on 15 December 2008 and at 330.0 on 30 December 2025, when it closed at €239.15 (the DAX at 383.4). Profit from continuing operations was €3.9 billion in fiscal 2007, €1.9 billion in fiscal 2008, €4.3 billion in fiscal 2010 and €8.3 billion in fiscal 2025. Airbus stood at 261.3 on 31 January 2020, rose 0.3% on 3 February 2020 and ended 2020 at 176.0; its net result for 2019 was a loss of €1.36 billion.

**Limits:** the DAX is a performance index that includes dividends, while the Siemens line does not, so the long-run gap between them overstates how far Siemens lagged. The fall in 2008 mixes the scandal with the financial crisis, and the data cannot say how much of it came from either. The fines and payment counts come from the regulators' releases, not from the accounts.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** US Securities and Exchange Commission, "[SEC Charges Siemens AG for Engaging in Worldwide Bribery](https://www.sec.gov/news/press/2008/2008-294.htm){:target="_blank"}", press release 2008-294 (2008), with the complaint that lists the payments by country. Siemens, "[Statement on the investigation and summary of findings](https://assets.new.siemens.com/siemens/assets/api/uuid:bb60b225-3c23-4343-8fd0-131bff2f8529/summary-e.pdf){:target="_blank"}" (2008), the company's own account of what its investigators found and what it changed.

{% include ft-charts-script.html %}

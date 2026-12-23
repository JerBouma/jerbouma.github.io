---
title: "Shell's 2004 Reserves Scandal: 20% of Its Oil Wasn't Proved"
seo_title: "Shell Reserves Scandal of 2004: What It Did to the Shares"
date: 2029-04-24 15:00:00 +0200
last_modified_at: 2028-04-04
permalink: /articles/shell-reserves-scandal-2004
excerpt: "On 9 January 2004 Shell said a fifth of its proved oil and gas reserves did not meet the rules. Its shares fell 7.5% that day, its chairman was gone within two months, and the scandal ended the two-company structure Shell had kept since 1907."
description: "Shell's 2004 reserves scandal in numbers: 3.9 billion barrels reclassified, a 7.5% fall in one day, $120 million and £17 million in fines, and the end of Royal Dutch and Shell Transport."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Investors had trusted the number that tells them how much oil a company owns. When Shell admitted its figure was too high, the chairman lost his job and the two-company structure Shell had kept since 1907 came to an end."
cover:
  image: /assets/images/articles/shell-reserves-scandal-2004/cover.jpg
  alt: "An offshore oil platform with a drilling tower and a supply ship alongside, next to a smaller living-quarters platform, in a grey sea with more platforms on the horizon."
  credit: "Offshore platform with accommodation, photo by Berardo62, February 2012, CC BY-SA 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Offshore_Platform_With_Accommodation.jpg"
  position: "50% 50%"
  creator: "Berardo62"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

On Friday 9 January 2004 Shell told the stock market that 3.9 billion barrels of oil and gas it had counted as proved reserves did not meet the rules for that label. That was a fifth of everything it had booked. The biggest changes were in Nigeria and in a gas field off the coast of Australia.[^jan] The oil itself was still there, and most of it was expected to be produced one day, only without the certainty the word "proved" promises.

Why would a change of label cost a company its chairman, two fines and, in the end, its corporate structure? Because proved reserves are the number investors use to judge what an oil company owns and how long it can keep producing, and Shell had overstated it for years while some of its own managers knew. The figures here are the share prices of Shell and BP in London from 2003, the FTSE 100, and Shell's annual accounts from 2000.

## A Fifth of the Reserves Fell Out of One Word

Proved reserves are the oil and gas a company is reasonably certain to produce from fields it already knows, at the prices and with the technology of the day. American rules, which Shell followed because its shares also traded in New York, set that bar high. Barrels that will probably be produced, or only once a project is approved, are called probable and do not count. Investors watch proved reserves closely, and the reserve replacement ratio, which compares the new barrels booked each year with the barrels produced, is one of the first things an analyst checks.

Sir Philip Watts had run exploration and production himself before he became chairman in 2001, so many of the bookings had been made on his watch. The market took the news badly:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Shell, BP and the FTSE 100 in London, fetched two years at a time
parts = []
for year in range(2003, 2026, 2):
    toolkit = Toolkit(["SHEL.L", "BP.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 1, 2025)}-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 8 January 2004, the last close before the reserves were cut, set to 100
price = close.loc["2003-01-01":"2025-12-31"]
price = price / price.loc["2004-01-08"] * 100
```
{% endcapture %}
{% include ft-chart.html id="srs-price" src="/assets/data/article-charts.json" label="Daily closing price of Shell, BP and the FTSE 100 in London with 8 January 2004 set to 100, 2003 to 2005 and 2003 to 2025" code=code_price mcp="What were the closing prices of Shell (SHEL.L), BP (BP.L) and the FTSE 100 (^FTSE) on 8 January 2004, 9 January 2004, 6 February 2004, 31 December 2004, 30 December 2005 and 31 December 2025?" %}

**Shell's shares fell 7.5% that day, while BP's fell 1.9%.** Both companies sold oil at the same price, so the gap between them is about as close as the data gets to the cost of the news itself. Within a month Shell's shares were 13% below where they had been the evening before.

The fall over that month was larger than the economics alone would explain. Shell itself estimated that the value of its reserves, measured as the rules ask, by the future cash from its fields valued in today's money, would fall by about 10%, half the change in barrels, because most of the barrels involved lay in fields that had not been developed yet or earned little.[^jan] Next to the missing barrels, investors were also pricing in the chance that other figures in the accounts were too optimistic.

## The Emails Were Worse Than the Numbers

In early March Watts and Walter van de Vijver, who ran exploration and production, left the company. Jeroen van der Veer, a Dutch engineer and one of the other managing directors, took over as chairman of the committee of managing directors, which ran the group.[^watts] Shell cut its reserves twice more that spring, and the finance director left in April.

On 19 April Shell published a summary of the investigation it had ordered from the law firm Davis Polk & Wardwell. It showed that the problems in Nigeria, Oman, Brunei and Australia had been known inside the company long before January. In November 2003 van de Vijver had written to Watts: "I am becoming sick and tired about lying about the extent of our reserves issues and the downward revisions that need to be done because of far too aggressive/optimistic bookings."[^report] Once that sentence was public, the question became why the people at the top had not corrected the figures sooner.

The regulators gave their answer in August 2004. Shell paid $120 million to the American Securities and Exchange Commission and £17 million to the British Financial Services Authority, without admitting or denying the charges.[^settle] By the SEC's count Shell had overstated its proved reserves by 4.47 billion barrels, about 23% of what it reported for 2002.[^sec] Shareholders outside the United States later received about $350 million in a settlement that a Dutch court declared binding in 2009.

Through all of this Shell's shares lagged. At the end of 2004 they were about 11% above their level of 8 January, while BP's were 15% above their own level of that day. The oil price lifted both.

## Profits Kept Rising, So Did the Bill for New Barrels

The reserves cut did not touch a single sale, and Shell's income statement shows it:

{% capture code_money %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["SHEL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
cash_flow = toolkit.get_cash_flow_statement().T

# net income and capital expenditure in billions of dollars per year
money = pd.DataFrame({"Net Income": income["Net Income"], "Capital Expenditure": -cash_flow["Capital Expenditure"]}) / 1e9
money.index = money.index.astype(str)
money = money.loc["2000":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="srs-money" src="/assets/data/article-charts.json" label="Net income and capital expenditure of Shell in billions of dollars per year, 2000 to 2010 and 2000 to 2025" code=code_money mcp="What were the net income and capital expenditure of Shell (SHEL) in each year from 2000 to 2025?" %}

The oil price kept rising through 2004 and 2005, and Shell's net income doubled, from about $12 billion in 2003 to $25 billion in 2005, so the cash kept coming in while the company's reputation suffered.

What did change was the cost of staying the same size, which shows in capital spending, the money a company puts into fields, plants and other assets. With fewer proved barrels on the books, Shell had to find, buy or develop more of them just to replace what it pumped each year. **Its capital spending went from about $14 billion in 2004 to $35 billion in 2008, more than twice as much in four years.** Part of that was the general rise in costs across the industry, when rigs, steel and engineers all became more expensive at once, but Shell also had large projects to finish, such as Sakhalin in the Russian Far East and its gas-to-liquids plant in Qatar. My reading is that the scandal made the company less willing to book a barrel before the money to produce it had been spent, so the investment came first.

In 2025 Shell earned $17.8 billion and spent about $19 billion on new assets. At the end of December 2025 its share price in London was almost twice its level of 8 January 2004. That was behind the FTSE 100, which was more than twice as high, but well ahead of BP, which was slightly below its level of that day. None of the three includes dividends.

## Two Boards Became One

Many investors and governance experts saw the scandal partly as a product of how Shell was organised. Since 1907 two companies had owned the group together: Royal Dutch Petroleum in The Hague with 60% and Shell Transport and Trading in London with 40%. Each had its own board and its own shares, and nobody held the single top job a chief executive has elsewhere. Decisions were taken by a committee of managing directors, which also meant that no single person clearly answered for the reserves.

In October 2004 Shell proposed to put both companies under one new parent, Royal Dutch Shell plc, incorporated in Britain with its headquarters in The Hague, on the same 60 to 40 terms.[^unify] The new shares started trading on 20 July 2005. Seventeen years later, in January 2022, the company went one step further: it moved its headquarters to London, gave up its two classes of shares and dropped "Royal Dutch" from its name.

## Then and Now: Rio Tinto's Coal in Mozambique

Something similar happened at Rio Tinto, the mining group. In 2011 it bought Riversdale, a company with coal deposits in Mozambique, for $3.7 billion. The coal turned out to be harder to reach and to ship than Rio had assumed. On 17 January 2013 Rio announced a write-down, a cut in the value of assets in its books, of about $14 billion. About $3 billion of that was for Mozambique and most of the rest for the aluminium business it had bought in 2007. Its chief executive, Tom Albanese, left the same day.[^rio] The market's reaction was very different from Shell's:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Rio Tinto and the FTSE 100 in London, fetched two years at a time
parts = []
for year in [2012, 2014, 2016]:
    toolkit = Toolkit(["RIO.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{year + 1}-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 16 January 2013, the last close before the write-down, set to 100
price = close.loc["2013-01-16":"2017-12-31"]
price = price / price.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="srs-then-now" src="/assets/data/article-charts.json" label="Daily closing price of Rio Tinto and the FTSE 100 in London with 16 January 2013 set to 100, to 31 December 2017" code=code_then_now mcp="What were the closing prices of Rio Tinto (RIO.L) and the FTSE 100 (^FTSE) on 16 January 2013, 17 January 2013, 20 January 2016, 17 October 2017 and 29 December 2017?" %}

**Rio Tinto's shares hardly moved on the day of the write-down, falling less than 1%.** What happened to them over the next three years had far more to do with the prices of iron ore and copper, which fell until early 2016, than with the coal in Mozambique. The rest of the story did follow Shell's. In October 2017 the SEC charged Rio Tinto, Albanese and his former finance director with fraud for not writing the coal down sooner, and the British regulator fined Rio about £27 million on the same day. Rio settled with the SEC in 2023 for $28 million, without admitting the charges.[^riosec]

The two cases differ in what the market learned on the day. Rio wrote down money it had already spent, on a deal investors had long doubted, so the news mostly confirmed what the price already reflected. Shell changed a number investors had trusted without question, one about the core of what it owned, and the change raised doubts about everything else it reported. In both cases the fines were small next to the company's size, and what mattered more was whether investors still believed the next set of figures. What I would watch at any resource company is the reserve replacement ratio next to capital spending: when reserves rise year after year while spending does not, the bookings deserve a second look.

[^jan]: [Shell, report on Form 6-K on the recategorisation of proved reserves, 9 January 2004 (SEC filing)](https://www.sec.gov/Archives/edgar/data/85486/000095015704000023/form_6k.htm){:target="_blank"}
[^watts]: [Shell, report on Form 6-K on the changes in its management, 3 March 2004 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000085486/000116854804000025/ser030304.htm){:target="_blank"}
[^report]: [Shell, report on Form 6-K with the summary of the Davis Polk & Wardwell report to the Group Audit Committee, 19 April 2004 (SEC filing)](https://www.sec.gov/Archives/edgar/data/85486/000116854804000040/sx19apr04.htm){:target="_blank"}
[^settle]: [Shell, report on Form 6-K on the settlements with the SEC and the FSA, 24 August 2004 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000085486/000116854804000124/sx24aug04sec.htm){:target="_blank"}
[^sec]: [US Securities and Exchange Commission, press release 2004-116, 24 August 2004](https://www.sec.gov/news/press/2004-116.htm){:target="_blank"}
[^unify]: [Shell, questions and answers on the unification of Royal Dutch and Shell Transport, filed under Rule 425, November 2004 (SEC filing)](https://www.sec.gov/Archives/edgar/data/85486/000115697304001241/u48008e425.htm){:target="_blank"}
[^rio]: [Rio Tinto, announcement of 17 January 2013 on the impairments and the change of chief executive, in its Form 6-K (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000863064/000100329713000017/exhibit99-1.htm){:target="_blank"}
[^riosec]: [US Securities and Exchange Commission, press release 2017-196, 17 October 2017](https://www.sec.gov/news/press-release/2017-196){:target="_blank"}, and [litigation release 25898, 21 November 2023](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-25898){:target="_blank"}

### Data and method

**Source:** the daily share prices of Shell (ticker SHEL.L), BP (BP.L) and Rio Tinto (RIO.L) in London and the FTSE 100 (^FTSE), and Shell's annual accounts (SHEL), are from FinancialModelingPrep. The reserves figures, the fines and the dates follow Shell's own reports to the SEC of 9 January, 3 March, 19 April and 24 August 2004, the SEC's press release of the same August day and Shell's proposal of October 2004. The Rio Tinto facts follow its announcement of 17 January 2013 and the SEC's releases of 2017 and 2023.

**How the series is built:** before 20 July 2005 the Shell price line follows the London shares of Shell Transport and Trading, scaled to the later Royal Dutch Shell shares, and the accounts before 2005 are those of the Royal Dutch/Shell Group, with 2002 and 2003 as restated after the reserves were cut. Capital expenditure is the spending on property, plant and equipment in the cash flow statement. Prices are in pence, adjusted for share splits and without dividends.

**What I did to it:** prices are set to 100 at the last close before the news: 8 January 2004 for Shell and BP, 16 January 2013 for Rio Tinto. On 9 January 2004 Shell fell 7.5%, BP 1.9% and the FTSE 100 0.6%. Shell's lowest close of 2004 was 86.9, on 6 February. At the end of 2004 Shell stood at 110.7 and BP at 114.8, and on 31 December 2025 Shell at 196.2, BP at 97.8 and the FTSE 100 at 221.0. Net income was $12.3 billion in 2003, $18.5 billion in 2004, $25.3 billion in 2005 and $17.8 billion in 2025, on revenue of $266.9 billion in 2025, and capital expenditure $13.6 billion in 2004, $35.1 billion in 2008 and $18.9 billion in 2025. Rio Tinto fell 0.5% on 17 January 2013, reached 45.6 on 20 January 2016 and ended 2017 at 114.0, against 125.9 for the FTSE 100.

**Limits:** the data has no reserves, so the barrels in the text come from Shell's and the SEC's reports, not from the accounts. The price lines leave out dividends, which were a large part of the return on both oil companies. The gap between Shell and BP on 9 January 2004 is the closest the data gets to the effect of the news, but other things moved the two shares in the months after, and the data cannot say how much of Shell's higher spending was caused by the scandal.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** David Larcker, Robert Lawson and Brian Tayan, "[Royal Dutch/Shell: A Shell Game with Oil Reserves](https://www.gsb.stanford.edu/faculty-research/case-studies/royal-dutchshell-shell-game-oil-reserves){:target="_blank"}", Stanford Graduate School of Business case CG17A (2009), on the governance side of the scandal. US Securities and Exchange Commission, "[Modernization of Oil and Gas Reporting](https://www.sec.gov/rules/final/2008/33-8995.pdf){:target="_blank"}", final rule, release 33-8995 (2008), the rewrite of the reserves rules that followed, with the definition of proved reserves companies use since 2010.

{% include ft-charts-script.html %}

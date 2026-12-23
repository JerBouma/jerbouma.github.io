---
title: "Chevron Buys Texaco: A $1 Billion Year, Then Record Profits"
seo_title: "Chevron Buys Texaco: Profits, Oil Prices and Shares, 2000 to 2005"
date: 2034-01-03 15:00:00 +0100
last_modified_at: 2034-01-03
permalink: /articles/chevron-buys-texaco
excerpt: "Chevron and Texaco agreed to merge in October 2000, when oil cost about $31 a barrel, and completed the deal a year later as it fell below $20. ChevronTexaco earned $1.1 billion in 2002 and $14.1 billion in 2005, mostly because the oil price had risen."
description: "How Chevron's 2001 purchase of Texaco played out: the oil price, the regulator's conditions, a $1.1 billion year in 2002, record profits by 2005, and Shell and BG."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Chevron and Texaco had been partners abroad for most of the century before they became one company. The merger they finally agreed on was priced for one oil market and completed in another."
cover:
  image: /assets/images/articles/chevron-buys-texaco/cover.jpg
  alt: "A black-and-white panorama of a large oil refinery with tall brick chimneys giving off dark smoke, rows of storage tanks and low buildings, and hills behind."
  credit: "General view, Standard Oil Company, Richmond, California, 1913, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:General_view,_Standard_Oil_Company,_Richmond,_Calif_LCCN2007660428.tif"
  position: "50% 50%"
  creator: "West Coast Art Co."
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 16 October 2000 Chevron said it would buy Texaco for about $35 billion in its own shares, which would make it the fourth-largest oil company in the world.[^abc] The two companies knew each other well. They had owned Caltex together since 1936, selling oil across Asia and Africa, and a year earlier they had already talked about a merger and given up over the price.[^s4]

How did the deal work out? The first years went badly. It was agreed with oil at about $31 a barrel and completed a year later as the price fell below $20, and in 2002 the combined company earned a seventh of what the two had made together in 2000. Three years later it made a record profit, which owed far more to the oil price than to the merger. That makes the deal a useful case for anyone who judges an oil company by its earnings. The figures are Chevron's yearly accounts from 1999, its share price against the S&P 500 from the day before the deal and the Brent oil price.

## A Deal Agreed at $31 a Barrel

Chevron had started life as Standard Oil of California. In the early 1930s it found oil in Bahrain but had no way to sell it east of Suez, while Texaco had depots and customers there and little oil of its own to supply them. Caltex put the two together, and it grew into one of the largest oil businesses in Asia.

The first merger talks came in the spring of 1999, a few months after oil had been cheaper than at any time in decades. Chevron offered 0.765 of its shares for each Texaco share, and in June Texaco said no, because the deal was not good enough for its own shareholders. When the two met again a year later, the oil price had tripled from its low:

{% capture code_oil %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1997-01-01", end_date="2003-12-31")

brent = economics.get_commodity_prices(commodity="Crude oil Brent")
```
{% endcapture %}
{% include ft-chart.html id="ctx-oil" src="/assets/data/article-charts.json" label="Monthly price of Brent crude oil, 1997 to 2003" code=code_oil mcp="What was the monthly price of Brent crude oil from January 1997 to December 2003, from the World Bank commodity price data?" %}

**Chevron agreed to buy Texaco in October 2000 with Brent at about $31 a barrel, and by the time the deal was done a year later it had fallen to about $20.** The terms had hardly moved: 0.77 Chevron shares for each Texaco share. Texaco's owners would hold about two fifths of the new company.

Regulators then took most of a year. The Federal Trade Commission looked mainly at the United States, where Texaco owned large parts of two joint ventures that refined oil and ran petrol stations there: Equilon, with Shell, and Motiva, with Shell and the Saudi company Saudi Refining. In September 2001 the commission cleared the merger on the condition that Texaco sold its share of both.[^ftc] What Chevron bought was mostly Texaco's oil and gas fields and the other half of Caltex.

The deal closed on 9 October 2001, four weeks after the attacks of 11 September, and Chevron renamed itself ChevronTexaco.[^close] The American economy was already in recession, people flew far less after the attacks, and within two months Brent was below $19.

## The Worst Year Came After the Merger

Merging two oil companies costs money before it saves any, from redundancy pay to closing offices. The merger was booked as a pooling of interests, a method that treats the two companies as if they had always been one, so the accounts show ChevronTexaco from 1999:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CVX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

net_income = income.loc["Net Income"]
revenue = income.loc["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="ctx-income" src="/assets/data/article-charts.json" label="Net income and revenue of ChevronTexaco, 1999 to 2005, and net income to 2025" code=code_income mcp="What were the yearly revenue and net income of Chevron (CVX) from 1999 to 2025, from the income statements of FinancialModelingPrep?" %}

**ChevronTexaco earned $1.1 billion in 2002, about a seventh of what Chevron and Texaco had made together two years earlier.** Lower oil and gas prices explained part of it. The rest was one-off charges of about $3.3 billion, and the merger was the smaller part of those. The largest was a write-down of Chevron's stake in Dynegy, a Houston power and gas trader that had fallen apart in 2002 in the wake of Enron's collapse. Without the one-off items the company said it earned about $4.5 billion.[^q4]

The savings did come. At the time of the merger the two companies had promised to cut costs by at least $1.2 billion a year. By January 2003 they said they were on course for $2.2 billion a year before tax.[^s4] [^q4]

Next to what happened to the oil price, though, the savings were small. Brent averaged about $25 a barrel in 2002 and $54 in 2005, and ChevronTexaco's profit rose more than twelvefold, to $14.1 billion. Savings of $2.2 billion before tax can explain only a small part of a rise of $13 billion. My reading is that the merger made the company bigger and somewhat cheaper to run, and the oil price did the rest. In May 2005 the company dropped Texaco from its name, while keeping it on its petrol stations, and became Chevron again.[^name] That summer it bought another American producer, Unocal.

The same pattern runs through the twenty years after. Profit rose and fell with the oil price, from a loss in 2020, when the pandemic emptied the roads, to a record of about $35 billion in 2022. In 2025, the year Chevron completed its purchase of Hess, it earned about $12 billion on revenue of about $184 billion.

## The Shares Held Up Better Than the Market

On the day the deal was announced Chevron's shares fell by almost 3%, while the S&P 500 hardly moved. After that the shares mostly followed the oil price and the market:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CVX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["CVX", "Benchmark"]].dropna()

# both = 100 at the close of 13 October 2000, the last day before the announcement
close = close.loc["2000-10-13":]
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="ctx-price" src="/assets/data/article-charts.json" label="Share price of Chevron against the S&P 500, 13 October 2000 = 100, to 2005 and to 2025" code=code_price mcp="What were the daily closing prices of Chevron (CVX) and the S&P 500 (^GSPC) from 13 October 2000 to 31 December 2025, from Yahoo Finance, rebased to 100 on 13 October 2000?" %}

**At the end of 2002, the company's worst year, Chevron's shares were about a fifth below where they had been before the deal, and the S&P 500 had lost about a third.** The dot-com crash and the recession hit the rest of the market far harder than an oil company with a steady dividend. By the end of 2005 Chevron's shares were about a third above their level of October 2000, while the S&P 500 was still almost a tenth below.

Over the whole period Chevron did less well. On 31 December 2025 Chevron's shares were worth about three and a half times what they had been before the deal, and the S&P 500 about five times. On price alone Chevron fell behind, although an oil company pays out much of its profit as dividends, which this comparison leaves out.

## Then and Now: Shell and BG

Shell made the same kind of bet on a falling market. On 8 April 2015 it agreed to buy BG Group, a British gas producer, for about £47 billion in cash and shares.[^bg] Brent had already fallen from about $110 a barrel the summer before to about $60, and Shell's own shares lost about 5% that day. By the time the purchase was completed, on 15 February 2016, oil had fallen much further:[^bgdone]

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SHEL.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2018-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["SHEL.L", "Benchmark"]].dropna()

# both = 100 at the close of 7 April 2015, the day before the deal
close = close.loc["2015-04-07":]
rebased = close / close.iloc[0] * 100

statements = Toolkit(["SHEL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2018-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

net_income = statements.get_income_statement().loc["Net Income"]
total_debt = statements.get_balance_sheet_statement().loc["Total Debt"]
```
{% endcapture %}
{% include ft-chart.html id="ctx-then-now" src="/assets/data/article-charts.json" label="Share price of Shell against the FTSE 100 from 7 April 2015 to 2018, and Shell's net income and total debt, 2014 to 2018" code=code_then_now mcp="What were the daily closing prices of Shell (SHEL.L) and the FTSE 100 (^FTSE) from 7 April 2015 to 31 December 2018, from Yahoo Finance, and Shell's yearly net income and total debt from 2014 to 2018?" %}

**In January 2016, a month before the deal was done, Shell's shares were about 40% below where they had been the day before it was agreed, with Brent close to $30.** Shell's debt rose from about $58 billion to $92 billion in the year it took BG on, and its profit stayed small. Then the price recovered. In 2018 Brent averaged about $71, Shell earned about $23 billion, and its shares ended the year about a tenth above their level of April 2015, ahead of the FTSE 100.

In both cases the profit of the years after the deal said more about the oil price than about the merger. For a merger between oil companies, I would read that profit next to the oil price over the same years and next to the savings the company itself reports, and give the merger credit only for the part the savings can explain.

[^abc]: [ABC News, "Chevron to Buy Texaco in $35 Billion Deal", 16 October 2000](https://abcnews.com/Business/story?id=89201){:target="_blank"}
[^s4]: [Chevron, Form S-4/A registration statement for the merger with Texaco, 4 June 2001 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000093410/000095014901500852/f73151a2s-4a.txt){:target="_blank"}
[^ftc]: [Federal Trade Commission, Chevron Corporation and Texaco Inc., Decision and Order, Docket C-4023, 2001](https://www.ftc.gov/sites/default/files/documents/cases/2001/09/ftc.gov-chevtexdo.htm){:target="_blank"}
[^close]: [Chevron, Form 8-K on the completion of the merger, 9 October 2001 (SEC filing)](https://www.sec.gov/Archives/edgar/data/93410/000095014901501502/f76205e8-k.htm){:target="_blank"}
[^q4]: [ChevronTexaco, fourth-quarter and full-year 2002 results, 31 January 2003 (SEC filing)](https://www.sec.gov/Archives/edgar/data/93410/000095014903000197/f87323exv99w1.txt){:target="_blank"}
[^name]: [NBC News (Associated Press), "ChevronTexaco shortens name to Chevron", 9 May 2005](https://www.nbcnews.com/news/amp/wbna7794414){:target="_blank"}
[^bg]: [RTÉ, "Royal Dutch Shell buys BG Group for £47 billion", 8 April 2015](https://www.rte.ie/news/business/2015/0408/692700-royal-dutch-shell-buys-bg-group-for-l47-billion){:target="_blank"}
[^bgdone]: [Royal Dutch Shell, unaudited condensed interim financial report for the first quarter of 2016, Form 6-K exhibit 99.2 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0001306965/000119312516576437/d163280dex992.htm){:target="_blank"}

### Data and method

**Source:** ChevronTexaco's and Chevron's (CVX) yearly income statements from 1999 to 2025 and Shell's (SHEL) yearly income statements and balance sheets from 2014 to 2018, from FinancialModelingPrep; daily closing prices of Chevron and the S&P 500 (^GSPC) from 13 October 2000 to 31 December 2025 and of Shell's A shares in London (SHEL.L) and the FTSE 100 (^FTSE) from 7 April 2015 to 31 December 2018, from Yahoo Finance; monthly Brent prices from the World Bank's commodity price data. The terms, the regulator's conditions and the one-off items are from the companies' SEC filings and the FTC's order.

**How the series is built:** the merger was accounted for as a pooling of interests, so the statements from 1999 combine Chevron and Texaco; Chevron's own accounts for 1998 and earlier are left out. The later years include the companies Chevron bought after Texaco, among them Unocal (2005), Noble Energy (2020) and Hess (2025). Chevron's prices are adjusted for the two-for-one split of September 2004. Prices leave out dividends.

**What I did to it:** prices are rebased to 100 on 13 October 2000 for Chevron and the S&P 500 and on 7 April 2015 for Shell and the FTSE 100; the longer Chevron tab shows the close of each week on a log scale. Brent averaged $15.8 in June 1999, $30.9 in October 2000, $20.5 in October 2001, $18.9 in November 2001, $25.0 over 2002, $54.4 over 2005 and $69.1 over 2025. Net income was $7.71 billion in 2000, $3.28 billion in 2001, $1.13 billion in 2002, $13.33 billion in 2004, $14.10 billion in 2005, $35.47 billion in 2022 and $12.30 billion in 2025, on revenue of $184.4 billion. ChevronTexaco's 2002 results give operating earnings of $4,466 million and special items and merger effects of $3,334 million, of which $1,626 million was the write-down of the Dynegy stake and $386 million merger effects. Against 13 October 2000 Chevron stood at 97.3 on 16 October 2000, 107.9 at completion on 9 October 2001, 78.9 at the end of 2002, 134.8 at the end of 2005 and 361.8 on 31 December 2025, against 100.0, 76.9, 64.0, 90.8 and 498.2 for the S&P 500. Against 7 April 2015 Shell stood at 94.7 on 8 April 2015, 60.5 on 20 January 2016 and 110.2 at the end of 2018, the FTSE 100 at 99.6, 81.5 and 96.6. Shell's total debt was $58.4 billion at the end of 2015 and $92.5 billion at the end of 2016; its net income was $4.58 billion in 2016 and $23.35 billion in 2018, when Brent averaged $71.1.

**Limits:** the accounts don't separate what the merger added from what the oil price did; the savings figures are the company's own. The FTC put the value of the whole transaction at about $45 billion at the time of the agreement; the $35 billion is the value of the shares Texaco's owners were to receive. Shell's B shares, which BG's owners received, traded close to the A shares used here.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** J. Fred Weston, Brian A. Johnson and Juan A. Siu (1999), [*Mergers and Restructuring in the World Oil Industry*](https://ideas.repec.org/a/eee/jefdev/v4y1999i2p149-183.html){:target="_blank"}, Journal of Energy Finance & Development 4(2), on why the oil majors merged at the end of the 1990s; and [the Exxon and Mobil merger of 1999](/articles/exxon-mobil-merger-1999), agreed when oil was at its lowest.

{% include ft-charts-script.html %}

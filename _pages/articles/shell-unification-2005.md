---
title: "Royal Dutch Shell's Unification: Twin Shares, Two Prices"
seo_title: "Royal Dutch Shell Unification of 2005 and the Twin-Share Price Gap"
date: 2032-05-11 15:00:00 +0200
last_modified_at: 2033-01-04
permalink: /articles/shell-unification-2005
excerpt: "For 98 years Shell had two parent companies, Royal Dutch with 60% and Shell Transport with 40%, and their shares often disagreed on what the group was worth. In the late 1990s Royal Dutch cost about a tenth more than its slice justified. The last of that premium went in a single day in July 2002, when Royal Dutch was taken out of the S&P 500, years before the two became one company."
description: "Royal Dutch Shell's 2005 unification: the price gap between Royal Dutch and Shell Transport, its fall when Royal Dutch left the S&P 500, and BHP's 2022 unification."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Two companies in two countries owned one oil group between them, in fixed shares of 60 and 40. In theory their shares could never disagree on its value. In practice they did, for decades."
cover:
  image: /assets/images/articles/shell-unification-2005/cover.jpg
  alt: "A long brick office building with stepped gables and a clock tower, seen across a canal and a road with parked cars from the 1970s, behind two bare trees, in a black and white photograph."
  credit: "The B.P.M. building in The Hague, photo by Gerard Dukker, February 1974, Rijksdienst voor het Cultureel Erfgoed, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Aanzicht_B.P.M._Gebouw_-_%27s-Gravenhage_-_20088380_-_RCE.jpg"
  position: "50% 25%"
  creator: "Gerard Dukker"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 20 July 2005 the shares of Royal Dutch Shell plc started trading in London, Amsterdam and New York. Until that day the oil group had two owners. Royal Dutch Petroleum, based in The Hague, held 60% of it, and Shell Transport and Trading, based in London, held 40%, a split that went back to 1907. Each parent had its own board, its own shareholders and its own share price.

If two shares each own a fixed slice of the same business, can their prices disagree? In theory they cannot. In the second half of the 1990s they did: Royal Dutch cost about a tenth more than its slice of the group was worth at Shell Transport's price. The last of that premium went in one day in July 2002, when Royal Dutch was taken out of the S&P 500, three years before the merger. The merger then left a new gap of its own that lasted until 2022. Both gaps show how much of a share's price can depend on who holds it and where. The figures here are the prices of both parents in New York from 1995, Shell's share price in London to 2025 and, for comparison, the two lines of BHP until 2022.

## Two Shares for One Business

The 1907 deal joined Royal Dutch, which pumped oil in the Dutch East Indies, with Shell Transport, a British company that shipped and sold oil, so that together they could stand up to Standard Oil. The two parents did not merge. They owned the operating companies together, 60 to 40, and shared their profits in that ratio, so a Royal Dutch share and a Shell Transport share were claims on the same oil fields, refineries and petrol stations, in fixed proportions.

That makes the price of one share a check on the other. Measured on the terms on which both were swapped for new shares in 2005, the two should have cost exactly the same. Any gap between them is the premium or discount that investors put on one parent over the other. In the late 1990s that gap was large:

{% capture code_gap %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes in New York of Royal Dutch (SHEL, later the A share) and Shell Transport (RDS-B, later the B share),
# both converted by the data provider to the shares they were swapped for in July 2005, fetched three years at a time
parts = []
for year in range(1995, 2006, 3):
    toolkit = Toolkit(["SHEL", "RDS-B"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 2, 2005)}-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"][["SHEL", "RDS-B"]])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# premium of Royal Dutch over the price that matches its 60% share, until the last day before the merger
premium = (close["SHEL"] / close["RDS-B"] - 1).loc["1995-01-01":"2005-07-19"]
```
{% endcapture %}
{% include ft-chart.html id="shu-gap" src="/assets/data/article-charts.json" label="Premium of Royal Dutch over Shell Transport at the 2005 exchange terms, weekly, 1995 to July 2005" code=code_gap mcp="What were the daily closing prices of SHEL and RDS-B from 1 January 1995 to 19 July 2005?" %}

**In the second half of the 1990s Royal Dutch cost about a tenth more than its slice of the group was worth at Shell Transport's price.** In the autumn of 1998, when markets were in turmoil after Russia's default, the premium reached almost a fifth. During 2000 and 2001 it shrank, reaching about nothing in 2001, and in the first months of 2002 it came back to about 6%.

On paper that is free money: sell the expensive twin, buy the cheap one and wait for the prices to meet. The trouble is that nothing forced the prices to meet by any given date, so a trader could be right about the value and still lose money for years while the gap grew. Kenneth Froot and Emil Dabora, who studied Royal Dutch and Shell and other pairs like them, found that the price of each twin moved with the stock market where it was traded most.[^froot] Royal Dutch was traded most in New York and Amsterdam, Shell Transport in London. My reading is that the premium was what that American and Dutch demand was worth, and what happened in July 2002 fits that reading.

## Leaving the S&P 500 Took the Premium Away in a Day

Royal Dutch was one of the few foreign companies in the S&P 500, the index that a large share of American pension and index money follows. On 9 July 2002, after the close, Standard & Poor's said it would replace all seven non-American companies in the index, Royal Dutch among them, with American ones from 19 July.[^sp] Every fund that tracked the index would have to sell its Royal Dutch shares, while Shell Transport, which was not in the index, was not affected.

**Royal Dutch's premium fell from about 6% to 1% the next day.** By the day it left the index it was even a little cheaper than Shell Transport. Nothing about the business changed that week. Index funds simply had to sell one of its two shares. In the two years that followed, Royal Dutch traded at a small discount or close to parity, and when the merger was proposed the gap was about zero.

## The Reserves Scandal Made It One Company

What did end the two-company structure was the [reserves scandal of 2004](/articles/shell-reserves-scandal-2004), when Shell admitted that a fifth of its proved reserves, the oil and gas it reported as reasonably certain to be produced, did not meet the rules. The group was run by a committee of managing directors drawn from both parents, with no single chief executive who answered for the figures. Shell's own case for the merger was a single chairman, a single chief executive and clear lines of authority.

On 28 October 2004 both boards proposed to put the two parents under one new company, Royal Dutch Shell plc, incorporated in Britain with its headquarters and tax residence in the Netherlands. Royal Dutch shareholders would receive 60% of it in A shares, and Shell Transport shareholders 40% in B shares.[^unify] The new company had one board, with Aad Jacobs as its chairman and Jeroen van der Veer as its chief executive.[^prospectus] Between the proposal and the first day of the new company, the shares in London rose about twice as much as the market:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Shell and the FTSE 100 in London, fetched three years at a time
parts = []
for year in range(2004, 2026, 3):
    toolkit = Toolkit(["SHEL.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 2, 2025)}-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"][["SHEL.L", "Benchmark"]])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 27 October 2004, the last close before the merger was proposed, set to 100
price = close.loc["2004-10-27":"2025-12-31"]
price = price / price.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="shu-price" src="/assets/data/article-charts.json" label="Share price of Shell against the FTSE 100 in London, 27 October 2004 = 100, 2004 to 2007 and 2004 to 2025" code=code_price mcp="What were the closing prices of SHEL.L and the FTSE 100 (^FTSE) on 27 October 2004, 19 July 2005, 31 December 2007 and 31 December 2025?" %}

**By the end of 2007 that lead was gone: Shell's shares were about 42% above their level of the day before the proposal, almost the same as the FTSE 100.** A new legal structure does not change how much oil a company pumps or what price it gets for it, so I would not credit the merger with the early gain. What the merger changed was who was in charge, and the effect of that does not show in a share price within a few months.

In 2025 Shell earned about $18 billion on revenue of about $267 billion. At the end of December 2025 its share price in London was a little under twice its level of October 2004, while the FTSE 100 was a little over twice as high, both without dividends.

## One Company, Still Two Prices

The merger did not end the gap between the two halves either. In the months after the proposal Royal Dutch slipped to a discount of about 4% to 5%, and the A shares that replaced it kept that discount. The merger had left one part of the old structure in place. To keep each shareholder's tax on dividends as it was, the A shares received their dividends from the Netherlands and the B shares from Britain. Both got the same dividend before tax, but the Netherlands deducted dividend tax from the A dividends before paying them out, while the B dividends, paid from Britain, were free of it.[^prospectus] My reading is that this tax is why the A share was the cheaper of the two in most years:

{% capture code_classes %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes in New York of the A share (SHEL) and the B share (RDS-B), fetched three years at a time
parts = []
for year in range(2005, 2023, 3):
    toolkit = Toolkit(["SHEL", "RDS-B"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 2, 2022)}-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"][["SHEL", "RDS-B"]])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# premium of the A share over the B share, from the first day of Royal Dutch Shell to the last day of the B share
premium = (close["SHEL"] / close["RDS-B"] - 1).loc["2005-07-20":"2022-01-28"]
```
{% endcapture %}
{% include ft-chart.html id="shu-classes" src="/assets/data/article-charts.json" label="Premium of the A share over the B share of Royal Dutch Shell, weekly, July 2005 to January 2022" code=code_classes mcp="What were the daily closing prices of SHEL and RDS-B from 20 July 2005 to 28 January 2022?" %}

**Even as one company, Shell traded at two prices, on average about 3% apart, for another sixteen years.** The gap reached about 9% in 2014, and in a few years it turned the other way, with the A share the dearer one, which the tax alone does not explain. In December 2021 Shell moved its tax residence to Britain, where the company was already incorporated, and in January 2022 it changed its name to Shell plc and turned the A and B shares into a single line.[^simplify] From that day there was one Shell share and one price.

## Then and Now: BHP's Discount Halved in a Day

BHP, the mining group, had the same structure from 2001, when BHP of Australia merged with Billiton of London. BHP Group Limited in Australia and BHP Group Plc in Britain owned the business together, and one share of each had the same claim on it. Plc shares were mostly held in Britain and Limited shares in Australia. Australian investors also get a tax credit on a dividend for the tax the company has already paid. For years the Plc shares were the cheaper of the two:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes in New York of BHP Group Plc (BBL) and BHP Group Limited (BHP), fetched three years at a time
parts = []
for year in range(2016, 2023, 3):
    toolkit = Toolkit(["BBL", "BHP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 2, 2022)}-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"][["BBL", "BHP"]])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# Limited's earlier prices were lowered for the Woodside shares it handed out in June 2022: undo that
toolkit = Toolkit(["BHP.AX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-05-01", end_date="2022-06-30", convert_currency=False, enforce_source="FinancialModelingPrep")
sydney = toolkit.get_historical_data()
dividends = sydney["Dividends"]["BHP.AX"]
ex_date = dividends[dividends > 3].index[0]
before = sydney["Close"]["BHP.AX"].loc[:ex_date].iloc[-2]
factor = (before + dividends.loc[ex_date]) / before

# premium (or discount) of the Plc share to the Limited share until the last day of Plc
premium = (close["BBL"] / (close["BHP"] * factor) - 1).loc["2016-01-01":"2022-01-28"]
```
{% endcapture %}
{% include ft-chart.html id="shu-then-now" src="/assets/data/article-charts.json" label="Premium or discount of BHP Group Plc to BHP Group Limited in New York, weekly, 2016 to January 2022" code=code_then_now mcp="What were the daily closing prices of BBL and BHP from 1 January 2016 to 28 January 2022, and the dividends and closing prices of BHP.AX in May 2022?" %}

On 17 August 2021 BHP said it intended to unify its two companies into one, with its main listing in Australia. **The Plc discount went from about 16% to 7% in one day, and at the end of January 2022, when each Plc share was swapped for a Limited share, it was gone.** On the day of the announcement the swap still needed approvals, and BHP expected it in the first half of 2022.[^bhp] For years before that, the Plc shares had cost about an eighth less than Limited's. My reading is that the tax credit made Limited's dividends worth more to the Australians who held them.

The two cases ran in a different order. At BHP the gap was still wide when the unification was announced, and the announcement more than halved it, because from then on one Plc share was expected to become one Limited share within months, whoever held it. At Shell the index change of 2002 had already taken the premium away, and the merger of 2005 was followed by a new gap, between two classes of shares that were taxed differently. For any company with two listed shares on one business, I would watch how far their prices are from parity, the point where both cost the same for the same claim. Next to that, I would look at who holds each share and whether anything sets a date on which the two prices must meet.

[^froot]: [Kenneth A. Froot and Emil M. Dabora, "How are stock prices affected by the location of trade?", Journal of Financial Economics 53(2), 1999](https://ideas.repec.org/a/eee/jfinec/v53y1999i2p189-216.html){:target="_blank"}
[^sp]: [Standard & Poor's, "Standard & Poor's announces changes to the S&P indices: seven non-U.S. companies to be replaced", 9 July 2002 (as published by Mondo Visione)](https://mondovisione.com/news/standard-and-poors-announces-changes-to-the-sandp-indices-seven-nonus-companies--2011124){:target="_blank"}
[^unify]: [Shell, questions and answers on the unification of Royal Dutch and Shell Transport, filed under Rule 425, 3 November 2004 (SEC filing)](https://www.sec.gov/Archives/edgar/data/85486/000115697304001241/u48008e425.htm){:target="_blank"}
[^prospectus]: [Royal Dutch Shell plc, prospectus on Form 424B3 for the unification, 19 May 2005 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0001306965/000115697305000717/u48202b3e424b3.htm){:target="_blank"}
[^simplify]: [Shell plc, report on Form 6-K on the single line of shares, 31 January 2022 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1306965/000117184322000621/f6k_013122.htm){:target="_blank"}
[^bhp]: [BHP, "BHP results and strategic update", results for the year ended 30 June 2021, 17 August 2021, on Form 6-K (SEC filing)](https://www.sec.gov/Archives/edgar/data/811809/000119312521248832/d214970d6k.htm){:target="_blank"}

### Data and method

**Source:** the daily closing prices in New York of Royal Dutch Petroleum and Shell Transport and Trading (tickers SHEL and RDS-B, which carry the A and the B share of Royal Dutch Shell after July 2005), of BHP Group Plc (BBL) and BHP Group Limited (BHP), the daily prices of Shell in London (SHEL.L) with the FTSE 100 (^FTSE), BHP's prices in Sydney (BHP.AX) and Shell's yearly accounts (SHEL) are from FinancialModelingPrep. The index change follows Standard & Poor's announcement of 9 July 2002, the terms of the merger Shell's filings of 2004 and 2005, and BHP's unification its results announcement of 17 August 2021.

**How the series is built:** the data provider converts the earlier prices of Royal Dutch and Shell Transport to the shares they were swapped for in July 2005: two A shares for each Royal Dutch share and 0.287333 B shares for each Shell Transport share. At those terms the two parents had the same claim on the group, so the ratio of their prices is 1 at parity. Both are listed in New York, in dollars and at the same closing time, which keeps exchange rates and time zones out of the comparison. Prices are without dividends.

**What I did to it:** the premium is the ratio of the two prices minus one, on each trading day, and the charts show the last value of each week. Data before 1995 is left out, because the earlier daily prices of the two parents jump too often to trust. BHP Limited's prices before June 2022 were lowered by the data provider for the Woodside shares it handed out then; I undo that with a factor of 1.123, the Woodside distribution of A$5.24 per share against the Sydney close before it. The Royal Dutch premium averaged 8.4% from January 1995 to 9 July 2002, reached 18.5% on 23 October 1998, was 5.8% on 9 July 2002, 1.0% on 10 July and -0.8% on 27 October 2004. The A share's premium over the B share averaged 2.9% in either direction, with a low of -9.2% on 19 May 2014 and a high of 10.4% on 18 March 2020. Shell in London stood at 141.7 against 139.5 for the FTSE 100 on 31 December 2007 and at 185.8 against 214.5 on 31 December 2025 (27 October 2004 = 100); in 2025 its revenue was $266.9 billion and its net income $17.8 billion. BHP Plc's discount was 16.4% on 16 August 2021, 6.7% on 17 August 2021 and 0.1% on 28 January 2022, and averaged 13.2% over 2016 to 2021.

**Limits:** the share counts behind the 60 to 40 split moved a little over the years before 2005, so the earlier gaps are close to the true premium but not exact. Prices are without dividends, which differed between the two parents and between the A and B shares by their tax, so part of a gap can be the value of a dividend about to be paid. The charts show when the gaps opened and closed, not why: the link to the index change and to who held each share is my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Kenneth Froot and Emil Dabora's [study of twin shares](https://ideas.repec.org/a/eee/jfinec/v53y1999i2p189-216.html){:target="_blank"}, with Royal Dutch and Shell as the best-known pair, and Shell's [questions and answers of November 2004](https://www.sec.gov/Archives/edgar/data/85486/000115697304001241/u48008e425.htm){:target="_blank"}, which set out the terms of the merger.

{% include ft-charts-script.html %}

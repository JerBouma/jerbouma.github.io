---
title: "When the Stock Market Closed in 1914: 134 Days Without Trading"
seo_title: "Stock Market Closed in 1914: Why New York and London Shut"
date: 2028-07-25 15:00:00 +0200
last_modified_at: 2028-07-25
permalink: /articles/stock-market-closed-1914
excerpt: "On 31 July 1914 the stock exchanges of New York and London closed, for 134 and 157 days. New York reopened 4.3% lower and stood 23% higher a year later, while London shares lost 24% in two years."
description: "Why the stock market closed in 1914: New York shut for 134 days and London for 157. New York reopened 4.3% lower, and the US trade surplus grew tenfold by 1916."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "When war broke out in Europe, the two largest stock exchanges in the world stopped trading for more than four months. What happened to prices afterwards depended on what changed while they were shut."
key_points:
  - "The New York Stock Exchange did not trade shares for 134 days from 31 July 1914 and London for 157 days, and New York's index averaged 7.35 in December 1914 against 7.68 in July, 4.3% lower."
  - "The trade surplus of the United States went from $304 million in 1914 to $3,178 million in 1916, and the earnings per share of the index nearly tripled, from 0.52 to 1.53."
  - "London shares stood 24% lower at the end of 1915 than at the end of 1913, and when Wall Street closed for four trading days in September 2001 the S&P 500 fell 11.6% in the five sessions after it reopened."
cover:
  image: /assets/images/articles/stock-market-closed-1914/cover.jpg
  alt: "A black and white photograph from above of a low, pale stone bank building on a street corner between tall office blocks, with men in dark coats and hats standing on its steps and walking along the street."
  credit: "Irving Underhill, the J. P. Morgan & Co. building at Wall Street and Broad Street, New York, 1914, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:23_Wall_Street_(1914).jpg"
  position: "50% 60%"
  creator: "Irving Underhill"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Friday 31 July 1914 the stock exchanges of London and New York both stayed shut. New York traded its first shares again on 12 December, 134 days later, and London reopened on 4 January 1915, after 157 days.

Why did the stock market close in 1914? London closed because its members could no longer collect what they were owed from the Continent, and New York because it was the last large market open and Europe was selling American securities to take the money home in gold. When New York reopened, its share index averaged 4.3% less than in July, and a year later it stood 23% higher. A closed exchange only postpones the selling, so the result depends on what changes in the meantime, and in those four months the United States went from a country losing gold to the supplier of a continent at war. I follow the episode from 1908 to 1920 with Robert Shiller's monthly share prices, the Bank of England's millennium dataset and the Global Macro Database, and set it next to the four days Wall Street was closed in September 2001.

## New York Reopened 4.3% Lower After 134 Days

The closure is a hole in the price record. Shiller's S&P Composite is the monthly average of daily closing prices, and from August to November 1914 there were none. Share prices in New York from 1913 to 1916, with those four months left empty:

{% capture code_new_york %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# the S&P Composite, the monthly average of daily closing prices
price = shiller["Price"].loc["1913-01":"1916-12"]

december_on_july = price["1914-12"] / price["1914-07"] - 1
a_year_later = price["1915-12"] / price["1914-07"] - 1

# the file repeats the July value for the four months without trading
traded = price.copy()
traded.loc["1914-08":"1914-11"] = None
```
{% endcapture %}
{% include ft-chart.html id="x14-new-york" src="/assets/data/article-charts.json" label="Share prices in New York, monthly, January 1913 to December 1916, without the four months in which the exchange was closed" code=code_new_york mcp="In Robert Shiller's US stock market data, what was the monthly price of the S&P Composite from January 1913 to December 1916, and how much lower was December 1914 than July 1914?" %}

**The index averaged 7.68 in July 1914 and 7.35 in December, when trading resumed, which is 4.3% lower.** That December was also the lowest month of these four years. In April 1915 the index was back above its July level at 8.14, and in December 1915 it averaged 9.48, or 23% more than before the closure.

The prices of July were not high ones. The index had been falling since September 1912, when it averaged 9.86, and July 1914 was already 5.5% below June. So the exchange closed on a market that was weak before the war, and it reopened close to where it had stopped. The Dow Jones average of 12 industrial shares, which has a value per day, [closed at 71.42 on 30 July and at 74.56 on 12 December](https://www.measuringworth.com/datasets/DJA/){:target="_blank"}.

Trading did not stop completely in between. A substitute market formed in New Street, and William Silber [collected their quotes](https://archive.nyu.edu/handle/2451/26750){:target="_blank"} for 28 days between 25 August and 26 October. Prices there were about 2.5% below the close of 30 July during September and a little less than 9% below it in the last days of October. The reopening came in steps as well, with bonds on 28 November, a list of shares that were not held internationally on 12 December and all shares on 15 December, at minimum prices that the exchange kept until 1 April 1915.

## London Closed Over Unpaid Debts, and the Monetary Base Grew 42%

London's problem was credit. Members of the Stock Exchange had bought securities for clients on the Continent with money borrowed from London banks. In the last week of July the continental bourses shut one after another, so those clients could neither sell nor send money. The banks called in their loans, and the only way to repay them was to sell in London at whatever price was offered. The committee closed the exchange on the morning of 31 July, for the first time in its history, to stop its own members from failing. Richard Roberts tells that week in [his account of the crisis](https://www.lbma.org.uk/alchemist/issue-73/the-great-financial-crisis-of-1914){:target="_blank"}.

The same day the Bank of England raised Bank Rate from 4% to 8%, and on Saturday 1 August to 10%. It had been 3% since January, and the dates are in the Bank's [own record of its rate](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls){:target="_blank"}.

The government answered with money and time. It added three days to the bank holiday of Monday 3 August, put off the payment of debts with a moratorium that lasted until 4 November, and had the Treasury issue its own £1 notes from 7 August. The monetary base, which is notes and coin plus the balances of banks at the Bank of England, and the balance sheet of the Bank in the second tab:

{% capture code_london_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

money = economics.get_millennium_of_macroeconomic_data(
    series=["Monetary base", "Notes and coin in circulation", "Bank of England Balance sheet (% of nominal GDP)"]
)
money.index = money.index.astype(str)
money = money.loc["1908":"1920"]

growth_in_1914 = money.loc["1914", "Monetary base"] / money.loc["1913", "Monetary base"] - 1
growth_before = (money.loc["1913", "Monetary base"] / money.loc["1908", "Monetary base"]) ** (1 / 5) - 1
```
{% endcapture %}
{% include ft-chart.html id="x14-london-money" src="/assets/data/article-charts.json" label="Monetary base and notes and coin in circulation in the United Kingdom, yearly, 1908 to 1920, and the balance sheet of the Bank of England as a share of GDP" code=code_london_money mcp="In the Bank of England's millennium of macroeconomic data, what were the monetary base, the notes and coin in circulation and the Bank of England balance sheet as a share of GDP in the United Kingdom for each year from 1908 to 1920?" %}

**The British monetary base went from £245 million in 1913 to £347 million in 1914, a rise of 42%.** In the five years before it had grown by 3.6% a year.

Most of that rise is the rescue. On 6 August Bank Rate was cut to 6% and on 8 August to 5%, and the banks had reopened on the 7th without a run. On 12 August the government promised to carry any loss the Bank of England made on bills of exchange accepted before the war. By late November the Bank had taken on [about £120 million](https://api.parliament.uk/historic-hansard/written_answers/1914/nov/23/german-and-austrian-bills-held-by){:target="_blank"} of them, and its balance sheet went from 4.6% of GDP in 1914 to 8.7% in 1915.

For the Stock Exchange none of this was enough to reopen. The loans against securities were still outstanding, and it stayed shut for the rest of 1914.

## The American Trade Surplus Grew Tenfold in Two Years

New York closed for a different reason. The United States was a debtor in 1914. Foreigners owned more than $4 billion of American railway shares and bonds, by [William Silber's count](https://archive.nyu.edu/handle/2451/26369){:target="_blank"}, and at the end of July they were selling them. The dollars were changed into gold and shipped home. A country that owes abroad and has to pay in something it cannot print can run out of it, which is the same problem as [Mexico's reserves running out in the Tequila crisis of 1994](/articles/tequila-crisis-1994).

By the morning of 31 July every other large exchange was shut. Opening would have made New York 'the only market in which a world panic could vent itself', as the president of the exchange, H. G. S. Noble, [wrote a year later](https://www.gutenberg.org/ebooks/29443){:target="_blank"}, and its governors decided not to open. In the weeks that followed Treasury Secretary William McAdoo had about $380 million of emergency currency issued to the banks under the Aldrich-Vreeland Act. The Federal Reserve Banks, created by law the year before, [opened on 16 November](https://www.federalreservehistory.org/essays/feds-formative-years){:target="_blank"}.

What reopened the exchange was trade. Exports minus imports of the United States per year, with exports and imports in the second tab and company earnings in the third:

{% capture code_trade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

# in millions of dollars
balance = economics.get_trade_balance(countries=["United States"])
exports = economics.get_exports(countries=["United States"])
imports = economics.get_imports(countries=["United States"])
for frame in (balance, exports, imports):
    frame.index = frame.index.astype(str)

balance = balance.loc["1908":"1919", "United States"]
exports = exports.loc["1908":"1919", "United States"]
imports = imports.loc["1908":"1919", "United States"]

surplus_1916_on_1914 = balance["1916"] / balance["1914"]
exports_1916_on_1914 = exports["1916"] / exports["1914"]

# earnings per share of the S&P Composite over the past twelve months
shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
earnings = shiller["Earnings"].loc["1913-01":"1916-12"]
```
{% endcapture %}
{% include ft-chart.html id="x14-trade" src="/assets/data/article-charts.json" label="Trade surplus, exports and imports of the United States, yearly, 1908 to 1919, and the earnings per share of the S&P Composite, monthly, 1913 to 1916" code=code_trade mcp="What were the trade balance, the exports and the imports of the United States in millions of dollars for each year from 1908 to 1919 according to the Global Macro Database, and how many times larger was the trade balance of 1916 than that of 1914?" %}

**The trade surplus of the United States was $304 million in 1914 and $3,178 million in 1916, more than ten times as much.** Exports more than doubled, from $2.7 billion to $6.2 billion, while imports rose by a quarter.

Europe at war bought food and munitions, and the gold started to come back. The pound shows the turn. It cost $4.86 on average in 1913 and $4.93 in 1914, when Americans needed sterling to pay London, and $4.76 in 1915. Silber dates the turn to 11 November 1914, when the pound fell below the rate at which it paid to ship gold out of New York and the exports of gold stopped.

For shareholders the war orders became profits. The earnings per share of the index were 0.52 in December 1914 and 1.53 in December 1916, close to three times as much. Nobody could have known that on 31 July. My reading is that the closure bought New York the four months in which this became visible, and the price series alone can't prove it, because there is no record of what prices would have done in an open market.

## London Shares Fell 24% While New York's Rose 18%

London reopened on 4 January 1915 in a country that had been at war for five months. Share prices at the end of each year in both cities, with the yield on British government debt and the public debt in the other tabs:

{% capture code_reopening %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(
    series=["Share prices", "Consols / long-term government bond yields", "UK Public sector debt (as a % of nominal GDP: measure 1)", "Consumer price index"]
)
millennium.index = millennium.index.astype(str)

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# the December average of the S&P Composite as the American year-end value
december = shiller["Price"][shiller.index.str.endswith("-12")]
december.index = december.index.str[:4]

year_end = pd.DataFrame({"London": millennium["Share prices"], "New York": december}).loc["1908":"1920"]
indexed = year_end / year_end.loc["1913"] * 100

consols = millennium["Consols / long-term government bond yields"].loc["1908":"1920"]
debt = millennium["UK Public sector debt (as a % of nominal GDP: measure 1)"].loc["1908":"1920"]
```
{% endcapture %}
{% include ft-chart.html id="x14-reopening" src="/assets/data/article-charts.json" label="Share prices in London and New York at the end of each year, 1908 to 1920, end of 1913 = 100, the yield on British Consols and UK public sector debt as a share of GDP" code=code_reopening mcp="In the Bank of England's millennium of macroeconomic data, what were the share price index, the yield on Consols and the public sector debt as a share of GDP of the United Kingdom for each year from 1913 to 1920, and how do the share prices compare with the December values of the S&P Composite in Robert Shiller's data?" %}

**At the end of 1915 the index of London share prices was 24% below its level of the end of 1913, and New York's was 18% above.**

The London exchange reopened under [rules set with the Treasury](https://archive.spectator.co.uk/article/2nd-january-1915/11/the-rules-under-which-the-stock-exchange-will-be-r){:target="_blank"}. Deals were for cash, the minimum prices could not be lowered without the Treasury's consent, and nobody could deal in a new issue the Treasury had not approved. The government needed the country's savings for itself. Public debt went from 28% of GDP in 1913 to 140% in 1919, and the yield on Consols from 3.4% to 4.6% in 1917, which for the holder of an existing bond is a loss of a quarter of its price.

London's shares were back at their 1913 level at the end of 1918, in pounds. Consumer prices had more than doubled by then, so in purchasing power half was gone.

The two exchanges closed on the same day for about as long, and their investors ended up in opposite places. So the closure explains little of what came after, and the war explains most of it: one economy sold to it and the other paid for it.

## Then and Now: In 2001 the Selling Waited Four Days

The New York Stock Exchange did not open on 11 September 2001, after the attacks on the World Trade Center a few streets away. It stayed shut for four trading days and [reopened on Monday 17 September](https://www.sec.gov/news/testimony/092001tshlp.htm){:target="_blank"}. The S&P 500 per day from August to October 2001:

{% capture code_2001 %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-08-01", end_date="2001-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].squeeze()
close.index = close.index.astype(str)

before = close["2001-09-10"]
first_day = close["2001-09-17"] / before - 1
five_days = close["2001-09-21"] / before - 1

# the first close at or above that of 10 September
reopened = close.loc["2001-09-17":]
back = reopened[reopened >= before].index[0]
sessions = len(close.loc["2001-09-17":back])
```
{% endcapture %}
{% include ft-chart.html id="x14-2001" src="/assets/data/article-charts.json" label="Daily close of the S&P 500 from 1 August to 31 October 2001, without the four trading days on which the exchanges were closed" code=code_2001 mcp="What was the daily close of the S&P 500 (^GSPC) from 7 September to 12 October 2001, how far did it fall from 10 September to 21 September, and on which day did it first close above the level of 10 September again?" %}

**The S&P 500 fell 4.9% on the day it reopened and 11.6% over the first five sessions, to 965.80 on 21 September.** On 11 October, the 19th session after the reopening, it closed above its level of 10 September again.

Nothing about the outlook for companies had improved between 11 and 17 September, so the selling that could not happen during the closure happened right after it. The four days were needed to repair what was damaged around the exchange, and they left the price where the news put it.

Set next to 1914, that gives a simple test for a closed market. The closure delays the selling for as long as it lasts, and prices afterwards follow whatever happened to the reason for selling. In New York in 1914 the reason went away, because the gold came back and profits tripled. In London it got worse, and in 2001 it was unchanged. What I would watch during a closure is therefore what keeps trading, such as the exchange rate and the unofficial market in the street outside. In 1914 the pound turned on 11 November, a month before the exchange reopened. A caution belongs with that. These are three episodes, and in the first one the war that closed the market also decided the outcome.

### Data and method

**Source:** [Robert Shiller's monthly data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"} on the S&P Composite index and its earnings; the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for British money, the Bank's balance sheet, share prices, the Consols yield, public debt, consumer prices and the dollar rate of the pound; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for the trade of the United States; and daily closing levels of the S&P 500 for 2001. The dates of the closures and of Bank Rate come from the sources linked in the text and under Further reading.

**How the series is built:** Shiller's index before 1926 is the Cowles Commission's reconstruction of American share prices, as the monthly average of daily closes. The British share index is the dataset's yearly index at the end of each year. The trade figures are yearly and cover goods and services.

**What I did to it:** I left the four months without trading empty in the New York series, where the file repeats the July value. I compared December 1914 and December 1915 with July 1914, set both share indices to 100 at the end of 1913 using the December average for New York, and counted the days between 31 July 1914 and the two reopening dates. For 2001 I compared the closes after the reopening with that of 10 September and left the four closed days empty.

**Limits:** monthly averages hide the last days of July 1914, when prices fell fastest, and the first sessions of December. The British index for the end of 1914 dates from the closure itself. The trade and money figures are yearly, so they show the turn between 1914 and 1915 and not the month it happened. No series here records the unofficial trading during the closure.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** H. G. S. Noble, "[The New York Stock Exchange in the Crisis of 1914](https://www.gutenberg.org/ebooks/29443){:target="_blank"}" (1915), the account of the exchange's own president. William Silber, "[What Happened to Liquidity When World War I Shut the NYSE?](https://ideas.repec.org/a/eee/jfinec/v78y2005i3p685-701.html){:target="_blank"}" (Journal of Financial Economics, 2005), on the market in New Street. Richard Roberts, "[The Great Financial Crisis of 1914](https://www.lbma.org.uk/alchemist/issue-73/the-great-financial-crisis-of-1914){:target="_blank"}" (LBMA Alchemist, issue 73), the short version of his book Saving the City.

{% include ft-charts-script.html %}

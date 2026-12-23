---
title: "When the Stock Market Closed in 1914: 134 Days Without Trading"
seo_title: "Stock Market Closed in 1914: Why New York and London Shut"
date: 2032-02-24 15:00:00 +0100
last_modified_at: 2030-02-26
permalink: /articles/stock-market-closed-1914
excerpt: "As Europe went to war in the summer of 1914, the stock exchanges of London and New York closed for more than four months. Their investors came out of it in very different places."
description: "Why the stock market closed in 1914: New York shut for 134 days and London for 157. New York reopened 4.3% lower, and the US trade surplus grew tenfold by 1916."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the last days of July 1914, as Europe slid into war, the two largest stock exchanges in the world closed their doors. Nobody could say when they would open again."
cover:
  image: /assets/images/articles/stock-market-closed-1914/cover.jpg
  alt: "A black and white photograph from above of a low, pale stone bank building on a street corner between tall office blocks, with men in dark coats and hats standing on its steps and walking along the street."
  credit: "Irving Underhill, the J. P. Morgan & Co. building at Wall Street and Broad Street, New York, 1914, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:23_Wall_Street_(1914).jpg"
  position: "50% 60%"
  creator: "Irving Underhill"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of June 1914 a young Bosnian Serb shot the heir to the Austro-Hungarian throne in Sarajevo. Within a month Austria-Hungary had declared war on Serbia, Russia was mobilising to defend it, and the great powers of Europe were being pulled in one after another. As the crisis grew, the stock exchanges of the Continent shut their doors, and on the morning of Friday 31 July the two largest in the world, in London and New York, did the same.

Neither of them would trade shares again that summer, or that autumn. This is the story of why they closed, how money and trade got through the months without them, and why the investors of the two cities came out of it in such different places. To follow it I use Robert Shiller's monthly share prices, the Bank of England's long-run data and the Global Macro Database, and I compare it with the days Wall Street was shut in September 2001.

## London Closed to Save Its Own Members

London's trouble was credit. Members of the Stock Exchange had bought securities for clients on the Continent with money borrowed from London banks. When the stock exchanges of Europe shut, those clients could neither sell nor send money. The banks then demanded their loans back, and the only way for the members to repay them was to sell securities in London at whatever price was offered. The committee of the Stock Exchange closed it that Friday morning, for the first time in its history, to stop its own members from failing.[^roberts]

The Bank of England raised its main interest rate the same day and again on the Saturday, to 10%, to hold on to its gold. The government then answered with money and time. It added three days to the bank holiday of the first Monday in August and allowed debts to be paid later, a so-called moratorium that ran into the autumn. It also had the Treasury issue its own £1 notes, so that people who wanted cash could get it. All of this shows in the amount of money in the United Kingdom, counted as notes and coin plus the balances banks keep at the Bank of England:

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

**In a single year that money grew by about two fifths, far faster than in the years before.**

Most of that rise came from the rescue. The banks reopened without a run, a rush by savers to take their money out, and the Bank cut its rate again within days. The government also promised to carry any loss the Bank made on the bills of exchange it took over from the City, London's financial district. These bills were short-term promises to pay, used to finance trade, and by late November the Bank held about £120 million of them.[^bills] For the Stock Exchange this was not enough. The loans against securities were still outstanding, and the exchange stayed shut for the rest of 1914.

## New York Closed to Keep Its Gold

New York closed for a different reason. The United States owed money to the rest of the world in 1914, and foreigners held billions of dollars of American railway shares and bonds.[^silber] At the end of July those foreigners were selling, changing the dollars into gold and shipping it home. A country that owes abroad and has to pay in something it cannot print, such as gold, can run out of it, which is the same problem as [Mexico's reserves running out in the Tequila crisis of 1994](/articles/tequila-crisis-1994).

By that Friday morning every other large exchange was shut. Opening would have made New York 'the only market in which a world panic could vent itself', as the president of the exchange, H. G. S. Noble, wrote a year later. Its governors therefore kept the doors closed.[^noble] Next to that, Treasury Secretary William McAdoo had emergency currency issued to the banks, and the Federal Reserve Banks, created by law the year before, opened for business in the middle of November.

Brokers did not stop dealing altogether. A market formed in New Street, just behind the exchange, where shares changed hands below their July prices.[^newstreet] The exchange itself came back in steps from late November, first for bonds and then for shares, with minimum prices below which nobody could deal. It kept those until the spring. Share prices in New York before and after the closure, with the months without trading left empty:

{% capture code_new_york %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# the S&P Composite, the monthly average of daily closing prices
since_1913 = shiller["Price"].loc["1913-01":"2025-12"]
price = since_1913.loc["1913-01":"1916-12"]

december_on_july = price["1914-12"] / price["1914-07"] - 1
a_year_later = price["1915-12"] / price["1914-07"] - 1
december_2025_on_july_1914 = since_1913["2025-12"] / price["1914-07"]

# the file repeats the July value for the four months without trading
traded = price.copy()
traded.loc["1914-08":"1914-11"] = None
```
{% endcapture %}
{% include ft-chart.html id="x14-new-york" src="/assets/data/article-charts.json" label="Share prices in New York, monthly, January 1913 to December 1916 and to December 2025, without the four months in which the exchange was closed" code=code_new_york mcp="In Robert Shiller's US stock market data, what was the monthly price of the S&P Composite from January 1913 to December 1916, how much lower was December 1914 than July 1914, and what was the price in December 2025?" %}

**When trading resumed, prices were only a little lower than in July, and a year later they were almost a quarter higher than in July.**

The prices of July were not high ones. The market had been sliding for almost two years before the war, so the exchange closed on a weak market and reopened close to where it had stopped. Seen over more than a century, the closure is only a gap of a few months. In December 2025 share prices averaged close to 900 times their level of July 1914, without any correction for inflation and leaving out dividends.

## The War Made America the Supplier of Europe

What turned New York around was trade. The countries at war in Europe needed food and munitions, and much of it came from the United States. How much more the United States sold abroad than it bought, year by year:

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

**Within two years the American trade surplus was about ten times as large as in 1914.**

The gold that had left in the summer started to come back. William Silber dates the turn to 11 November 1914, a month before the exchange reopened. By then the pound had fallen so far against the dollar that it no longer paid to ship gold out of New York. For shareholders the war orders became profits, and the earnings of the companies in the index nearly tripled between the end of 1914 and the end of 1916.

Nobody could have known that on 31 July. My reading is that the closure bought New York the months in which this became visible. The prices alone can't prove it, because there is no record of what an open market would have done.

## London Reopened Into a Country Paying for a War

London opened again in the first days of January 1915, in a country that had been at war for five months, and under rules agreed with the Treasury.[^rules] Deals had to be paid in cash, London's minimum prices could not be lowered without the Treasury's consent, and nobody could deal in newly issued securities the Treasury had not approved. The government needed the country's savings for itself. Share prices in London and New York at the end of each year, both set to 100 at the end of 1913:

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

**By the end of 1915 London shares had lost about a quarter of their value, while those in New York had gained almost a fifth.**

Britain paid for the war largely with borrowing, and by the end of it the public debt was larger than a year's output of the whole economy. The yield on government bonds, the return investors earn on them, rose as the new borrowing piled up, which lowered the price of the bonds people already held. London shares were back at their pre-war level in pounds by the end of 1918, but prices in the shops had more than doubled by then, so in what they could buy, the shares had lost half their value.

The two exchanges closed on the same day for about the same length of time, and their investors ended up in opposite places. So the closure explains little of what came after. The war explains most of it, because one economy earned money by selling to the countries at war and the other had to pay for the fighting.

## Then and Now: In 2001 the Selling Waited Four Days

On the morning of 11 September 2001 the New York Stock Exchange did not open, after the attacks on the World Trade Center a few streets away. It stayed shut for the rest of the week and reopened the following Monday.[^sec] The S&P 500 day by day from August to October 2001:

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

**Over the first week of trading the index lost more than a tenth of its value.**

Nothing about the outlook for companies had improved while the exchange was closed, so the selling that could not happen during those days happened right after it. The closure gave time to repair what was damaged around the exchange, but the price still ended up where the news put it. About a month later the index was back where it had been before the attacks.

Set next to 1914, that gives a simple test for a closed market. The closure delays the selling for as long as it lasts, and what prices do afterwards depends on what has happened to the reason for selling. In New York in 1914 the reason went away, in London it got worse, and in 2001 it was unchanged. During a closure I would therefore watch what keeps trading, such as the exchange rate and the unofficial market in the street outside. A note of caution is due here. These are three episodes, and in the first one the war that closed the market also decided the outcome.

[^roberts]: [Richard Roberts, "The Great Financial Crisis of 1914", LBMA Alchemist, issue 73](https://www.lbma.org.uk/alchemist/issue-73/the-great-financial-crisis-of-1914){:target="_blank"}
[^bills]: [Hansard, written answer on bills held by the Bank of England, 23 November 1914](https://api.parliament.uk/historic-hansard/written_answers/1914/nov/23/german-and-austrian-bills-held-by){:target="_blank"}
[^silber]: [William Silber, on the outflow of gold from New York in 1914 (NYU Faculty Digital Archive)](https://archive.nyu.edu/handle/2451/26369){:target="_blank"}
[^noble]: [H. G. S. Noble, "The New York Stock Exchange in the Crisis of 1914" (1915)](https://www.gutenberg.org/ebooks/29443){:target="_blank"}
[^newstreet]: [William Silber, on the market in New Street in 1914 (NYU Faculty Digital Archive)](https://archive.nyu.edu/handle/2451/26750){:target="_blank"}
[^rules]: [The Spectator, the rules under which the Stock Exchange will reopen, 2 January 1915](https://archive.spectator.co.uk/article/2nd-january-1915/11/the-rules-under-which-the-stock-exchange-will-be-r){:target="_blank"}
[^sec]: [US Securities and Exchange Commission, testimony on the reopening of the markets, 20 September 2001](https://www.sec.gov/news/testimony/092001tshlp.htm){:target="_blank"}

### Data and method

**Source:** [Robert Shiller's monthly data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"} on the S&P Composite index and its earnings; the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for British money, the Bank's balance sheet, share prices, the Consols yield, public debt, consumer prices and the dollar rate of the pound; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for the trade of the United States; and daily closing levels of the S&P 500 for 2001. The dates of the closures and of Bank Rate come from the sources in the notes and under Further reading.

**How the series is built:** Shiller's index before 1926 is the Cowles Commission's reconstruction of American share prices, as the monthly average of daily closes. The British share index is the dataset's yearly index at the end of each year. The trade figures are yearly and cover goods and services.

**What I did to it:** I left the four months without trading empty in the New York series, where the file repeats the July value. I compared December 1914 and December 1915 with July 1914, set both share indices to 100 at the end of 1913 using the December average for New York, and counted the days between 31 July 1914 and the two reopening dates. For 2001 I compared the closes after the reopening with that of 10 September and left the four closed days empty.

**Limits:** monthly averages hide the last days of July 1914, when prices fell fastest, and the first sessions of December. The British index for the end of 1914 dates from the closure itself. The trade and money figures are yearly, so they show the turn between 1914 and 1915 and not the month it happened. No series here records the unofficial trading during the closure.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** H. G. S. Noble, "[The New York Stock Exchange in the Crisis of 1914](https://www.gutenberg.org/ebooks/29443){:target="_blank"}" (1915), the account of the exchange's own president. William Silber, "[What Happened to Liquidity When World War I Shut the NYSE?](https://ideas.repec.org/a/eee/jfinec/v78y2005i3p685-701.html){:target="_blank"}" (Journal of Financial Economics, 2005), on the market in New Street. Richard Roberts, "[The Great Financial Crisis of 1914](https://www.lbma.org.uk/alchemist/issue-73/the-great-financial-crisis-of-1914){:target="_blank"}" (LBMA Alchemist, issue 73), the short version of his book Saving the City.

{% include ft-charts-script.html %}

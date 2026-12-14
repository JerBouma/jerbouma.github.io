---
title: "Why Was the Federal Reserve Created? Ten Crises in 94 Years"
seo_title: "Why Was the Federal Reserve Created? The Panics Before 1913"
date: 2026-12-22 15:00:00 +0100
last_modified_at: 2026-12-22
permalink: /articles/why-the-federal-reserve-was-created
excerpt: "For more than 75 years the United States did without a central bank. Then came the panic of 1907, and a secret meeting on an island off the coast of Georgia."
description: "Why the Federal Reserve was created in 1913: ten US banking crises in 94 years, $5.75 of money on every dollar of cash, and the panic of 1907, when shares fell 38%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the autumn of 1907 depositors in New York wanted their money back, and there was no central bank for their banks to turn to."
cover:
  image: /assets/images/articles/why-the-federal-reserve-was-created/cover.jpg
  alt: "A crowd of men in dark coats and bowler hats fills Wall Street in front of the columns of the Sub-Treasury building in New York during the panic of October 1907."
  credit: "A crowd on Wall Street during the panic of October 1907, photographer unknown, New York Public Library, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:1907_Panic.png"
  position: "50% 45%"
  creator: "Unknown photographer, New York Public Library"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1907 Paul Warburg, a German-born banker in New York, wrote in the New York Times that the American financial system was [at about the same point](https://www.federalreservehistory.org/essays/jekyll-island-conference){:target="_blank"} that Europe had reached in the time of the Medicis. It was quite a thing to say about one of the fastest growing economies in the world. But the country had thousands of banks and no central bank, so when people lost faith in those banks, nobody had the task of helping them.

A few months later the panic of 1907 broke out in New York. This is the story of why a country that had let one national bank close decided to build another, and of what happened the first time it was really needed.

## A President Who Did Not Trust Banks

The United States did once have something that looked like a central bank. The Second Bank of the United States had branches across the country and issued notes that people trusted. President Andrew Jackson [wanted to get rid of it](https://www.federalreservehistory.org/essays/second-bank-of-the-us){:target="_blank"}. He had once sold land for paper notes that turned out to be worthless, and he thought that the Bank gave too much power to a few private citizens. He vetoed its new charter in 1832, won the election of that year and moved the government's money to other banks. The old charter ran out in 1836.

Even the Second Bank had not seen it as its job to rescue other banks, and panics happened while it existed as well as after it. The number of years with a banking crisis since 1800, next to the United Kingdom and Canada:

{% capture code_crises %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2025-12-31")

crises = economics.get_banking_crisis(countries=["United States", "United Kingdom", "Canada"])

# the running total of crisis years since 1800
crisis_count = crises.cumsum()
crisis_count.index = crisis_count.index.astype(str)

# the first tab: up to 1940
crisis_count_to_1940 = crisis_count.loc["1800":"1940"]

# the years themselves
crisis_years = {country: [str(year) for year in crises.index[crises[country] == 1]] for country in crises.columns}
```
{% endcapture %}
{% include ft-chart.html id="fed-crises" src="/assets/data/article-charts.json" label="Banking crises in the United States, the United Kingdom and Canada, running total, 1800 to 1940 and 1800 to 2025" code=code_crises mcp="Using the Global Macro Database, in which years between 1800 and 2025 did the United States, the United Kingdom and Canada have a banking crisis?" %}

**By 1907 the United States had been through ten banking crises in less than a century.**

Behind each of those steps is a story like that of 1873, when [too many railroads](https://www.federalreservehistory.org/essays/banking-panics-of-the-gilded-age){:target="_blank"} had been built with borrowed money. Jay Cooke and Co., a bank that had put a lot into one of them, went under, and the New York Stock Exchange closed for the first time in its history. The panic spread to banks as far away as Illinois and was blamed for the depression that followed.

Britain had known panics of its own, and in 1866 it was level with the United States in this count. That year Overend and Gurney, a London firm that everybody trusted, collapsed, and the Bank of England lent out almost everything it had. Walter Bagehot, the editor of The Economist, drew the lesson in 1873: a central bank should keep a large reserve and lend from it "[very freely in periods of panic](https://www.gutenberg.org/cache/epub/4359/pg4359.txt){:target="_blank"}". From then until the First World War Britain had half as many crisis years as the United States. The count can't prove that lending made the difference.

The count did not stop at the founding of the Federal Reserve, although it has gone up more slowly since. In 2025 it stood at 14 for the United States, and the last step is the financial crisis that began in 2007.

## The Same Dollar Was Promised Several Times

A bank promises to pay cash on demand and keeps only part of it in the vault. That works on any ordinary day. In the late nineteenth century Americans brought more and more of their money to the bank, and the cash did not keep up. The dollars of money, mostly deposits, for every dollar of cash:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1880-01-01", end_date="1913-12-31")

money = economics.get_money_supply(countries=["United States"])
money.columns = [column[0] for column in money.columns]

# dollars of broad money for every dollar of cash
money_per_dollar_of_cash = money["M2"] / money["M0"]

# both as an index, 1880 = 100
index = money[["M0", "M2"]] / money[["M0", "M2"]].iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="fed-money" src="/assets/data/article-charts.json" label="Broad money per dollar of cash in the United States, 1880 to 1913" code=code_money mcp="What were the M0 and M2 money supply of the United States in each year from 1880 to 1913, and how many dollars of M2 were there for each dollar of M0?" %}

**In 1880 there were three dollars of money for every dollar of cash, and by 1907 almost six.**

The rules of the time made this more fragile. National banks could only issue notes [backed by government bonds](https://www.federalreservehistory.org/essays/national-banking-acts){:target="_blank"}, so the amount of paper money depended on the bonds and not on how many people wanted notes. Next to that, a bank in a small town was allowed to keep part of its required reserve as a deposit with a bank in a larger city, which could in turn keep part of its own in New York. On paper everybody had a reserve. In a panic it turned out that several banks were counting on the same dollar.

A fixed exchange rate has the same weakness, as Mexico found out [with the peso in 1994](/articles/tequila-crisis-1994).

## Every Autumn the Harvest Emptied New York's Vaults

The strain came back every year. In the autumn [farmers needed cash](https://www.federalreservehistory.org/essays/banking-panics-of-the-gilded-age){:target="_blank"} to bring their crops to market, so the country banks asked New York for their money. New York had lent much of it to stockbrokers, who used it to buy shares. With no way to make more notes, the only thing that could give was the price of borrowing. Short-term interest rates in the United States and in the United Kingdom:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1929-12-31")

rates = economics.get_short_term_interest_rate(countries=["United States", "United Kingdom"], period="yearly")
rates.index = rates.index.astype(str)

# the average rate, and the average size of the change from one year to the next
average_before = rates.loc["1870":"1913"].mean()
swing_before = rates.diff().abs().loc["1871":"1913"].mean()
swing_after = rates.diff().abs().loc["1916":"1929"].mean()
```
{% endcapture %}
{% include ft-chart.html id="fed-rates" src="/assets/data/article-charts.json" label="Short-term interest rates in the United States and the United Kingdom, yearly, 1870 to 1929" code=code_rates mcp="What was the yearly short-term interest rate of the United States and the United Kingdom from 1870 to 1929, and how large was its average change from one year to the next between 1870 and 1913?" %}

**Until the First World War the American rate moved almost twice as much from one year to the next as the British one.**

A loan could be cheap one year and very expensive the next. Higher rates also lowered the value of what the banks owned just when their depositors wanted cash, and anyone who doubted a bank had every reason to be at the counter before the others. It is why panics tended to come in the autumn.

## Wall Street Turned to J.P. Morgan

In October 1907 two speculators, F. Augustus Heinze and Charles Morse, [tried to corner the shares](https://www.federalreservehistory.org/essays/panic-of-1907){:target="_blank"} of a copper company and lost a fortune. Depositors ran from the banks connected to them, and then it came out that the president of the Knickerbocker Trust Company was an associate of Morse. Trust companies did much the same as banks, but kept far less cash. The run on the Knickerbocker came at a bad moment, because share prices had already been falling for a year:

{% capture code_panic %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1913-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shares = shiller.loc["1905-01":"1910-12", "Price"]

# the fall from the highest month to the lowest month after it
high = shares.loc["1906-01":"1907-12"].idxmax()
low = shares.loc[high:"1908-12"].idxmin()
fall = shares[low] / shares[high] - 1
fall_before_the_run = shares["1907-09"] / shares[high] - 1

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="fed-1907" src="/assets/data/article-charts.json" label="US share prices, monthly, 1905 to 1910, and the unemployment rate, yearly, 1900 to 1913" code=code_panic mcp="Using Robert Shiller's stock market data, what was the US stock price index in each month from January 1905 to December 1910, and how far did it fall from its highest month in 1906 to its lowest month in 1907?" %}

**From their high in 1906 shares lost almost 40%, and most of that was gone before the run began.**

The banks of New York had a club, the Clearing House, that lent to its members in trouble. The Knickerbocker was not a member and got nothing. The next to be asked was the financier J.P. Morgan. He had Benjamin Strong, a vice president at another trust company, look through the books. Strong could not tell in the short time he had whether the Knickerbocker was sound, so Morgan refused, and it closed its doors.

Then the runs spread to the other trusts and Morgan changed his mind. He collected cash from large banks and companies and had it brought to the floor of the stock exchange, so that brokers could still borrow. It kept the exchange open, but the banks of New York still had to limit how much cash people could take out. A year later unemployment had nearly tripled.

## Six Men Went on a Duck Hunt

Morgan had helped to end a panic before, in the 1890s, and it was uncomfortable that a whole country depended on [one wealthy man](https://www.federalreservehistory.org/essays/federal-reserve-act-signed){:target="_blank"}. Congress set up a commission under Senator Nelson Aldrich, which travelled to Europe to see how the central banks there worked. Aldrich came back convinced that America needed one too.

He also knew how it would look if Wall Street helped to design it. In November 1910 he invited a few bankers and officials, Warburg among them, to the Jekyll Island Club off the coast of Georgia. The trip was [passed off as a duck hunt](https://www.federalreservehistory.org/essays/jekyll-island-conference){:target="_blank"}. The men had to come to the train one by one and used first names only, so that the staff would not recognise them. After more than a week of work they had a plan. For the next twenty years they denied that the meeting had taken place.

The Democrats wanted nothing to do with Aldrich's plan, which they thought gave the largest banks too much influence, and they campaigned against it in 1912. Woodrow Wilson won that election, and then his own party wrote a law that looked a lot like it.

**The technique stayed nearly the same, and the fight was about who would be in charge.**

The answer was a compromise: twelve regional Reserve Banks, with a board in Washington above them. Wilson signed the Federal Reserve Act on 23 December 1913. Its [official title](https://www.federalreserve.gov/aboutthefed/officialtitle-preamble.htm){:target="_blank"} promises 'an elastic currency', which is money that can grow when people ask for it. When the twelve banks [opened their doors](https://www.federalreservehistory.org/essays/feds-formative-years){:target="_blank"} in November 1914, Europe was already at war. Strong, who had gone through the Knickerbocker's books seven years earlier, was the first head of the one in New York.

## Then and Now: The Fed Failed When It Was Needed Most

At first the new system seemed to do what it was made for. The economist Jeffrey Miron [found](https://ideas.repec.org/a/aea/aecrev/v76y1986i1p125-40.html){:target="_blank"} that the swings in interest rates within the year became much smaller after 1914, and that panics became rarer. Then, a year after the stock market crash of 1929, Caldwell and Company, a large financial group in Nashville, [collapsed](https://www.federalreservehistory.org/essays/banking-panics-1930-31){:target="_blank"}. Its banks closed, people in other towns rushed to theirs, and within weeks hundreds of banks had stopped paying. What happened to the amount of money in the country after 1907 and after 1929:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

money = economics.get_money_supply(countries=["United States"])
money.columns = [column[0] for column in money.columns]
money.index = money.index.astype(str)

# broad money in the six years from 1907 and from 1929, with the first year = 100
after_1907 = (money.loc["1907":"1913", "M2"] / money.loc["1907", "M2"] * 100).reset_index(drop=True)
after_1929 = (money.loc["1929":"1935", "M2"] / money.loc["1929", "M2"] * 100).reset_index(drop=True)

# cash, and broad money per dollar of cash
cash_1929_to_1933 = money.loc["1933", "M0"] / money.loc["1929", "M0"] - 1
money_per_dollar_of_cash = money["M2"] / money["M0"]

# share prices and unemployment in the second crisis
shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shares = shiller.loc["1929-01":"1933-12", "Price"]
fall = shares.min() / shares.max() - 1

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="fed-then-now" src="/assets/data/article-charts.json" label="US broad money in the six years after 1907 and after 1929" code=code_then_now mcp="How did the M2 money supply of the United States change from 1907 to 1913 and from 1929 to 1935, and what happened to M0 over the same years?" %}

**After 1907 the money was back within two years, while after 1929 a third of it disappeared in four.**

There was even more cash than before. What vanished were deposits, because banks failed and people who still had money preferred to keep it at home. Prices fell along with it, which made every debt harder to pay back.

The Federal Reserve had the tools to lend, but most American banks had never joined it, and the twelve Reserve Banks could not agree on whether those outsiders were their problem. Atlanta thought they were and rushed cash to the towns where people were queuing. St. Louis refused, and hundreds of banks in its district failed. The Federal Reserve's own history calls letting the money supply shrink its "[most serious sin of omission](https://www.federalreservehistory.org/essays/great-depression){:target="_blank"}". It ended in March 1933, when President Roosevelt, in office for little more than a day, [closed every bank in the country](https://www.federalreservehistory.org/essays/bank-holiday-of-1933){:target="_blank"} to stop the runs.

When a banking system is under strain, I would look at the amount of money for every dollar of cash. It creeps up for decades as long as people trust their banks, and when it drops within a year or two, they are taking their deposits out.


### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the banking crisis years of the United States and the United Kingdom, 1800 to 2025, and of Canada, 1800 to 2020, the M0 and M2 money supply of the United States, 1880 to 1935, the short-term interest rates of the United States and the United Kingdom, 1870 to 1929, and the US unemployment rate, 1900 to 1933; Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"} for the S&P Composite by month, 1905 to 1933.

**How the series is built:** the database marks a year as a banking crisis from the datings of earlier research and joins historical sources for money and interest rates into one series per country. Interest rates are the average of each year. Shiller's share prices are monthly averages of daily closing prices.

**What I did to it:** I added up the crisis years since 1800 into a running total, divided M2 by M0, and set M2 to 100 in 1907 and in 1929. The swing of an interest rate is the average size of its change from one year to the next, in percentage points. The fall in share prices runs from the highest month to the lowest month after it. Nothing else is adjusted.

**Limits:** researchers date banking crises differently, and this database leaves out the panic of 1893, so the count of ten is a low one. Money and unemployment before 1914 are estimates made afterwards. Everything except the share prices is yearly, so the weeks of a panic are not in the data. The events and the figures for October 1907 and for 1930 come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jon Moen and Ellis Tallman, "[The Panic of 1907](https://www.federalreservehistory.org/essays/panic-of-1907){:target="_blank"}" (Federal Reserve History, 2015), for the run on the trust companies day by day. Jeffrey Miron, "[Financial Panics, the Seasonality of the Nominal Interest Rate, and the Founding of the Fed](https://ideas.repec.org/a/aea/aecrev/v76y1986i1p125-40.html){:target="_blank"}" (American Economic Review, 1986), on what the Federal Reserve changed in interest rates within the year. Milton Friedman and Anna Schwartz, [A Monetary History of the United States, 1867-1960](https://press.princeton.edu/books/paperback/9780691003542/a-monetary-history-of-the-united-states-1867-1960){:target="_blank"} (Princeton University Press, 1963), for the money supply through every panic from 1873 to 1933.

{% include ft-charts-script.html %}

---
title: "The Panic of 1893: A Run on Gold and 18% Unemployment"
seo_title: "Panic of 1893: How a Run on Gold Became a Depression"
date: 2036-05-20 15:00:00 +0200
last_modified_at: 2036-05-20
permalink: /articles/panic-of-1893
excerpt: "After the railway failures and the run on the Treasury's gold of 1893, US unemployment rose from 3% to about 18% in two years and stayed above 10% until 1898."
description: "The Panic of 1893 explained: railway failures, a run on the Treasury's gold, bank closures and unemployment of about 18%, with share prices, prices and jobs from 1890 to 1900."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the spring of 1893 Americans began to doubt that a dollar would still be worth its weight in gold. Within a year nearly one American worker in five had no job."
cover:
  image: /assets/images/articles/panic-of-1893/cover.jpg
  alt: "A colour lithograph of a crowd pushing up the steps of a bank on a snowy city street, with a policeman, newspaper boys shouting and well-dressed men talking in the foreground."
  credit: "The run on the bank, poster for the play The War of Wealth, Strobridge & Co., 1895, public domain (Library of Congress via Wikimedia Commons, cropped and resized)"
  link: "https://commons.wikimedia.org/wiki/File:War_of_wealth_bank_run_poster.jpg"
  position: "50% 50%"
  creator: "Strobridge & Co. Lith."
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 4 May 1893 the National Cordage Company, the trust that dominated American rope making, went bankrupt. The next day, a Friday, the New York stock market fell so fast that newspapers called it "Industrial Black Friday".[^miller] It came ten weeks after the failure of the Philadelphia and Reading, one of the largest railways in the country, and in the middle of a run on the gold of the United States Treasury.

How bad did it get? By the Federal Reserve's own account the Panic of 1893 was one of the most severe financial crises in American history.[^fed] In two years unemployment rose to a level the country would not see again until the 1930s. The story matters beyond its century because the panic was about trust in money: whether a paper dollar could still be swapped for gold. I follow it with Robert Shiller's monthly data on American shares and prices and the Global Macro Database's estimates of output and jobs, from 1890 to 1900.

## The Railways Failed and Shares Fell by a Quarter

In the 1880s the United States built tens of thousands of miles of railway, much of it with money borrowed in London. Many of the lines were built ahead of the traffic that was supposed to pay for them, and when Barings in London nearly failed in 1890 after lending too much to Argentina, the [Baring crisis](/articles/baring-crisis-1890) made British investors far more careful. American railways that needed new loans found them harder to get. The Reading went into receivership in late February 1893, less than two weeks before Grover Cleveland was sworn in for his second term as president, and by the end of the year the Northern Pacific, the Union Pacific and the Santa Fe had followed. Shares fell through the spring and summer of 1893, and profits followed:

{% capture code_stocks %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# the S&P Composite price and earnings per share, January 1893 = 100
window = shiller[["Price", "Earnings"]].loc["1890-01":"1898-12"]
rebased = window / window.loc["1893-01"] * 100
```
{% endcapture %}
{% include ft-chart.html id="pn93-stocks" src="/assets/data/article-charts.json" label="Share prices and earnings per share of the S&P Composite, monthly, 1890 to 1898, January 1893 = 100" code=code_stocks mcp="Using Robert Shiller's US stock market data, what were the price and the earnings per share of the S&P Composite in each month from January 1890 to December 1898, rebased to 100 in January 1893?" %}

**Between January and August 1893 American shares lost about a quarter of their value, and the profits behind them fell by more than half over the next two years.**

The fall in profits mattered more than the fall in prices. Shares that drop in a panic can recover within months, but these companies were earning far less, and the railways among them owed fixed sums in interest that their freight no longer covered. Share prices did not get back to their level of January 1893 until the end of 1898, almost six years later.

## The Treasury Ran Short of Gold

What turned the railway failures into a national panic was the gold. Since 1879 every paper dollar could be exchanged for gold at the Treasury, and the government had come to treat a reserve of $100 million as the least it needed to keep that promise. In 1890 Congress passed the Sherman Silver Purchase Act, a concession to farmers and silver miners in the West, which made the Treasury buy large amounts of silver every month and pay for it with new notes. Those notes could also be exchanged for gold, and more and more of their holders did so.

On 22 April 1893 the reserve fell below $100 million for the first time.[^miller] Investors at home and abroad wondered whether the United States would leave gold and pay them in cheaper silver dollars, and the safest thing to do was to take the gold first. Cleveland, who believed in gold, called Congress back in August and had the silver purchases repealed on 1 November.[^miller] The run slowed but did not stop. In February 1895, with the reserve almost gone, the Treasury sold bonds for gold to a group of bankers led by J.P. Morgan, and the reserve was refilled.[^miller] It saved the gold standard, and it made Cleveland look to many voters like a president who had handed the country's money to Wall Street.

## Banks Closed and Nearly One Worker in Five Had No Job

The banks of the interior were hit first. People in the Midwest and the West who had heard of failures nearby took their money out, and in the summer of 1893 hundreds of banks closed their doors, 340 of them in one month from the middle of July. Much of their own money was kept in the large banks of New York, and in early August those banks slowed the cash they sent back to the rest of the country to protect themselves.[^fed] By the end of the year more than 15,000 businesses had failed.[^whitten] What it did to work:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1890-01-01", end_date="1900-12-31")

# unemployment rate and real GDP of the United States, Global Macro Database
unemployment = economics.get_unemployment_rate(countries="United States", gmdb_source=True)
gdp = economics.get_gross_domestic_product(countries="United States", inflation_adjusted=True, gmdb_source=True)
gdp = gdp / gdp.loc["1892"] * 100
```
{% endcapture %}
{% include ft-chart.html id="pn93-jobs" src="/assets/data/article-charts.json" label="Unemployment rate and real GDP of the United States, yearly, 1890 to 1900" code=code_jobs mcp="Using the Global Macro Database, what were the unemployment rate and real GDP of the United States in each year from 1890 to 1900, with real GDP rebased to 100 in 1892?" %}

**Unemployment went from about 3% in 1892 to about 18% in 1894, and it stayed above 10% for six years, until 1898.**

There was no unemployment insurance and almost no help from the government, so a lost job meant living on savings, charity or the soup kitchens that cities opened in the winter of 1893. In the spring of 1894 a businessman from Ohio, Jacob Coxey, led a march of unemployed men to Washington to ask Congress for road building to give them work. Some 500 of them arrived at the end of April, and Coxey was arrested at the Capitol for trespassing.[^miller] That summer a strike at the Pullman railway car works near Chicago, over wage cuts, grew into a boycott of Pullman cars across the railways, and Cleveland sent federal troops to Chicago to end it.[^nps]

Output fell by about a tenth in two years and was almost back by 1895, which says the factories could produce again long before people found work. The estimates of unemployment for these years are reconstructions, and the lowest puts the worst year closer to 12% than 18%. By either estimate it was one of the worst American slumps before the 1930s.

## Falling Prices Made Silver the Question of 1896

The fight over silver was really a fight about prices. After the [Panic of 1873](/articles/panic-of-1873) prices in the United States fell for most of twenty years, and the depression pushed them lower again:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# yearly average of the consumer price index, 1892 = 100
cpi = shiller["Consumer Price Index"].loc["1871-01":"1900-12"]
cpi = cpi.groupby(cpi.index.str[:4]).mean()
prices = cpi / cpi.loc["1892"] * 100
```
{% endcapture %}
{% include ft-chart.html id="pn93-prices" src="/assets/data/article-charts.json" label="Consumer prices in the United States, yearly average, 1871 to 1900, 1892 = 100" code=code_prices mcp="Using Robert Shiller's US stock market data, what was the yearly average of the consumer price index of the United States in each year from 1871 to 1900, rebased to 100 in 1892?" %}

**By 1896 American prices were about half of what they had been in 1873.**

For a farmer with a mortgage, that was ruinous. His wheat and cotton sold for fewer dollars every year, while his debt stayed the same in dollars. To him more silver coins meant more money in circulation and higher prices, which would make his debt lighter. To the banks in the East it meant being repaid in a cheaper dollar. In July 1896 a 36-year-old former congressman from Nebraska, William Jennings Bryan, told the Democratic convention in Chicago that the party would answer the call for gold by saying: "you shall not crucify mankind upon a cross of gold".[^bryan] He won the nomination with that speech, and lost the election in November to the Republican William McKinley, who stood for gold.

In the end the question settled itself. Recovery began in the middle of 1897,[^whitten] and new gold from South Africa and the Klondike in Canada brought more money into the world than silver ever would have. Prices began to rise, and in 1900 Congress put the gold standard into law. Having needed a private banker to save its gold in 1895, the country needed him again in the [Panic of 1907](/articles/why-the-federal-reserve-was-created), and only after that did it build a central bank.

## Then and Now: In 2008 Unemployment Rose a Third as Far

The crisis of 2008 is the closest later case of a crash that started with lending and spread through the banks. After the collapse of Lehman Brothers in September 2008 American unemployment doubled, but from a higher start and to a far lower peak:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

unemployment = economics.get_unemployment_rate(countries="United States", gmdb_source=True)
unemployment = unemployment["United States"]
unemployment.index = unemployment.index.astype(str).str[:4]

# the ten years after 1892 and after 2007, and the whole series from 1890 to 2025
paths = pd.DataFrame({
    "From 1892": unemployment.loc["1892":"1902"].to_numpy(),
    "From 2007": unemployment.loc["2007":"2017"].to_numpy(),
})
long_run = unemployment.loc["1890":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="pn93-then" src="/assets/data/article-charts.json" label="US unemployment by years from 1892 and from 2007, and from 1890 to 2025" code=code_then_now mcp="Using the Global Macro Database, what was the unemployment rate of the United States in each year from 1890 to 2025, and how did it change in the ten years after 1892 and after 2007?" %}

**From 2007 to 2010 unemployment rose by about 5 percentage points, against about 15 points from 1892 to 1894.**

The difference lies largely in what governments and central banks were able to do. In 1893 there was no central bank to lend to banks under a run, no insurance of deposits and no help for the unemployed, and the government's main worry was its own stock of gold. In 2008 the Federal Reserve cut its rate to almost zero and lent large sums to banks, deposits were insured, and Congress spent money to support demand. That is my reading; the data shows the size of each slump, not why they differed. What both have in common is the slow return: both times it took close to ten years before unemployment was back near where it started.

In 2025 American unemployment averaged about 4.3%. For a professional the 1890s are a reminder of what to watch when a slump starts in the banks: whether depositors and foreign investors trust the currency and the banks enough to keep their money in them, and how long unemployment stays high after output has recovered.

[^miller]: [Miller Center, University of Virginia, "Grover Cleveland: Key Events"](https://millercenter.org/president/cleveland/key-events){:target="_blank"}
[^fed]: [Gary Richardson and Tim Sablik, "Banking Panics of the Gilded Age", Federal Reserve History](https://www.federalreservehistory.org/essays/banking-panics-of-the-gilded-age){:target="_blank"}
[^whitten]: [David Whitten, "The Depression of 1893", EH.net Encyclopedia](https://eh.net/encyclopedia/the-depression-of-1893/){:target="_blank"}
[^nps]: [National Park Service, Pullman National Historical Park, "The Strike of 1894"](https://www.nps.gov/pull/learn/historyculture/the-strike-of-1894.htm){:target="_blank"}
[^bryan]: [William Jennings Bryan, "Cross of Gold", address to the Democratic National Convention, Chicago, 9 July 1896 (American Rhetoric)](https://www.americanrhetoric.com/speeches/williamjenningsbryan1896dnc.htm){:target="_blank"}

### Data and method

**Source:** Robert Shiller's monthly US stock market data ([Yale](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}), the dataset behind his book Irrational Exuberance, for share prices, earnings and consumer prices from 1871; the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"} of Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen for unemployment and real GDP of the United States, yearly from 1890 to 2025.

**How the series is built:** the share index before 1957 is the Cowles Commission's index of New York shares, as monthly averages, and its earnings before 1926 are yearly figures spread over the months. Shiller's consumer price index before 1913 is linked to a wholesale price index. Unemployment before 1948 is an estimate built long afterwards from census and industry data; for the 1890s the Global Macro Database has the figures of Stanley Lebergott.

**What I did to it:** share prices and earnings are rebased to January 1893 = 100, consumer prices to the yearly average of 1892 = 100 and real GDP to 1892 = 100. For the comparison with 2008 I lined up unemployment in the ten years after 1892 and after 2007.

**Limits:** unemployment for the 1890s is uncertain. Christina Romer's estimate for 1894 is about 12%, against 18% in Lebergott's, and the peak in this article uses the second. Yearly data hides the weeks of the panic itself, and the dates and figures for the gold reserve, the banks and the strikes come from the sources cited, not from the data. The banking crisis database behind my article on the Federal Reserve does not count 1893 as a crisis for the United States, so it is not used here.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Charles Hoffmann, "[The Depression of the Nineties](https://doi.org/10.1017/S0022050700058629){:target="_blank"}" (Journal of Economic History, 1956). Mark Carlson, "[Causes of Bank Suspensions in the Panic of 1893](https://www.federalreserve.gov/econres/feds/causes-of-bank-suspensions-in-the-panic-of-1893.htm){:target="_blank"}" (Federal Reserve Board, 2002). Christina Romer, "Spurious Volatility in Historical Unemployment Data" (Journal of Political Economy, 1986), on why the old unemployment estimates may overstate the swings.

{% include ft-charts-script.html %}

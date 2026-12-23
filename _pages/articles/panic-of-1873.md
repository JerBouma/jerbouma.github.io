---
title: "The Panic of 1873 and the Long Depression"
date: 2032-06-29 15:00:00 +0200
last_modified_at: 2030-05-21
permalink: /articles/panic-of-1873
excerpt: "In September 1873 a famous American bank failed over a railway that was still being built. The years after it are dated as the longest contraction on record, and most of what fell in them was prices."
description: "The Panic of 1873 and the Long Depression in data: US share prices fell 45% in four years and consumer prices by a third, while output per person grew 12.4%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In September 1873 one of the best-known banks in America closed its doors and the New York Stock Exchange shut for the first time. The years that followed are remembered as the Long Depression."
cover:
  image: /assets/images/articles/panic-of-1873/cover.jpg
  alt: "A wood engraving of a dense crowd of men in hats filling the corner of Wall Street and Broad Street in New York, with people standing on the steps of the Sub-Treasury on the right."
  credit: "The Great Financial Panic, the intersection of Nassau and Broad Streets with Wall Street on Friday 19 September 1873, wood engraving from Frank Leslie's Illustrated Newspaper (1873), Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Great_Financial_Panic_-_Intersection_of_Nassau_and_Broad_Streets_with_Wall_Street_-_View_of_the_sub-treasury_..._on_Friday_Sept._19th_LCCN2005676065.jpg"
  position: "50% 60%"
  creator: "Frank Leslie's Illustrated Newspaper"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the late summer of 1873 the United States was eight years past the Civil War and in the middle of a railway boom. New lines were being laid across the plains towards the Pacific, and much of the money for them came from bonds sold to investors in Europe. On 18 September the bank of Jay Cooke, the man who had sold the Union's war bonds, closed its doors. Two days later the New York Stock Exchange shut for the first time in its history, and it stayed closed for ten days.[^fed]

What followed is remembered as the Long Depression. The National Bureau of Economic Research, which dates the American business cycle, gives the contraction five and a half years, from the autumn of 1873 to the spring of 1879. That is the longest in its record, longer even than the one that opened the Great Depression in 1929.[^nber] This is the story of that panic and of what really fell in the years after it. That turns out to be harder to measure than the official dates suggest.

## A Railway Boom Paid For From Abroad

Jay Cooke had become famous in the war, when his firm sold government bonds to ordinary savers all over the North. Afterwards he became the banker of the Northern Pacific, a railway that was to run from the Great Lakes to the Pacific coast through country where hardly anyone lived yet. Such a line could only earn money once settlers and freight came, and until then it had to be paid for with bonds.

Many of those bonds were sold in Europe. In May 1873 the stock exchange of Vienna crashed, and after a second fall there in September, European investors sold their American securities, railway bonds most of all.[^fed] Cooke could no longer find buyers for the Northern Pacific's bonds, and he had lent the railway his depositors' money. A boom that is paid for from abroad stops when that money goes home, as it did again in [Mexico in the Tequila crisis of 1994](/articles/tequila-crisis-1994).

After Cooke failed, the banks of New York stopped paying out cash and at least a hundred banks failed across the country. Most of the shares traded in New York were railways, so the stock exchange was where the boom came apart first, and it did so slowly:

{% capture code_stocks %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1880-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller.loc["1871-01":"1880-12"]

# the price, the earnings and the dividends with August 1873 = 100
data = pd.DataFrame(
    {
        "Price": shiller["Price"] / shiller["Price"].loc["1873-08"] * 100,
        "Earnings": shiller["Earnings"] / shiller["Earnings"].loc["1873-08"] * 100,
        "Dividends": shiller["Dividend"] / shiller["Dividend"].loc["1873-08"] * 100,
    }
)

fall_to_november_1873 = data["Price"].loc["1873-11"] / 100 - 1
lowest_month = data["Price"].loc["1873-08":].idxmin()
fall_to_lowest_month = data["Price"].loc[lowest_month] / 100 - 1
back_at_august_1873 = data["Price"].loc[lowest_month:].ge(100).idxmax()

# what the investor had left with the dividends reinvested and after the fall in consumer prices
real_total_return = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].loc["1873-08"] - 1
```
{% endcapture %}
{% include ft-chart.html id="p73-stocks" src="/assets/data/article-charts.json" label="The price, earnings and dividends of the S&P Composite, monthly, January 1871 to December 1880, with August 1873 at 100" code=code_stocks mcp="What were the price, the earnings and the dividend of the S&P Composite in each month from January 1871 to December 1880 according to Robert Shiller's US stock market data?" %}

**The panic itself was the smaller part of the fall.** Within a few months share prices were back close to where they had been before Cooke failed. The long slide came in the three years after that, and by the summer of 1877 shares had lost almost half their value. Only in 1880 did they pass their level from before the panic again.

The companies' own accounts explain why. Railways had borrowed to build for traffic that did not exist yet. When it didn't come, their earnings fell and they paid out less to their shareholders. By the end of 1878 the dividend was little more than half of what it had been in the summer of 1873.

## London Raised Its Rate and Held Firm

Britain was the centre of the world's money at the time, and London felt both the fall in Vienna and the panic in New York. Under the gold standard, money could be exchanged for gold at a fixed rate. The Bank of England's main tool was Bank Rate, the rate at which it lent to the City, and a higher rate drew gold back to London when it was flowing elsewhere. The Bank raised the rate when Vienna crashed in the spring and cut it in the summer. After the panic in New York it raised it step by step to 9% in November, and cut it again before Christmas.[^boe] Most of those swings were over within weeks:

{% capture code_rate %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1865-01-01", end_date="1880-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

data = pd.DataFrame(
    {
        "Bank Rate": millennium["Bank Rate (%, calendar year average)"],
        "Consols": millennium["Consols / long-term government bond yields"],
    }
).loc["1865":"1880"]

average_1865_to_1880 = data["Bank Rate"].mean()

# the years marked as a banking crisis in 1873 and 1874
crises = economics.get_banking_crisis()
crises.index = crises.index.astype(str)
countries_in_crisis = crises.loc["1873":"1874"].sum().loc[lambda marked: marked > 0]
```
{% endcapture %}
{% include ft-chart.html id="p73-bankrate" src="/assets/data/article-charts.json" label="The yearly average of Bank Rate and the yield on consols in the United Kingdom, 1865 to 1880" code=code_rate mcp="What were the calendar year average of Bank Rate and the consols yield of the United Kingdom in each year from 1865 to 1880 according to the Bank of England's millennium of macroeconomic data?" %}

**The Bank changed its rate more than twenty times in 1873, and the City came through without a panic of its own.**

Investors in British government bonds hardly noticed. The yield on consols, the government bonds without a maturity date, did not move between 1872 and 1874. The Global Macro Database marks 1873 or 1874 as a year of banking crisis in the United States, Austria, Hungary, Germany, Italy and Canada, and not in Britain. Britain's bad years came at the end of the decade, when unemployment rose and output fell in 1879.

## Prices Kept Falling for Years

The 1870s were years of falling prices on both sides of the Atlantic, and that is what gave the depression its name and its length. The United States had a reason of its own. Since the Civil War the dollar had been paper money, the greenback, which could not be exchanged for gold. In January 1875 Congress decided that it would be exchangeable again from the start of 1879, at the old rate, and prices had to come down to make that possible. They came down a long way:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

# the American index as the average of the twelve months of each year
united_states = shiller["Consumer Price Index"].groupby(shiller.index.str[:4]).mean()
united_kingdom = millennium["Consumer price index"]

data = pd.DataFrame(
    {
        "United States": united_states / united_states.loc["1873"] * 100,
        "United Kingdom": united_kingdom / united_kingdom.loc["1873"] * 100,
    }
)

# the first tab: both countries from 1871 to 1900
first_tab = data.loc["1871":"1900"]
# the second tab: the United States from 1871 to 2025 (the British series ends in 2016)
second_tab = data.loc["1871":"2025", ["United States"]]

change_1873_to_1879 = first_tab.loc["1879"] / 100 - 1
change_1873_to_1896 = first_tab.loc["1896"] / 100 - 1
lowest_year = first_tab.idxmin()

# the first year American prices were back at their level of 1873, and 2025 against 1873
back_at_1873 = second_tab.loc["1874":].ge(100).idxmax()
times_1873_in_2025 = second_tab.loc["2025"] / 100
```
{% endcapture %}
{% include ft-chart.html id="p73-prices" src="/assets/data/article-charts.json" label="Consumer prices in the United States and the United Kingdom, yearly, 1871 to 1900, and in the United States from 1871 to 2025, with 1873 at 100" code=code_prices mcp="What was the yearly average of the consumer price index of the United States in 1873, 1879, 1896, 1917 and 2025 according to Robert Shiller's US stock market data, and what was the consumer price index of the United Kingdom in each year from 1871 to 1900 according to the Bank of England's millennium of macroeconomic data?" %}

**American consumer prices fell by a third in six years, far more than British prices.** Neither fall ended in 1879, and both countries had their lowest prices in 1896, more than twenty years after the panic. For a railway with bonds outstanding this was the worst combination. The debt and its interest stayed the same in dollars, while fares, freight rates and earnings fell with everything else. A borrower whose prices fall by a third owes half as much again in goods, even when he sells as much as before.

Next to that, a good part of the fall in share prices was a fall in the price level itself. A shareholder who kept his shares and reinvested the dividends was at worst about an eighth poorer in what his money could buy. That is far less than the share price index suggests.

American consumer prices did not get back to their level of 1873 until 1917, the year the United States entered the First World War. They have risen in almost every year since the 1930s, and in 2025 they were about 25 times as high as in 1873.

## The Country Produced More by 1879

How can a depression last five and a half years if the country produced more at the end than at the start? The dates of the business cycles of the 19th century were set long afterwards, from figures that had been recorded month by month. Many of those were measured in money, such as prices, the payments that banks settled with each other and the value of trade. With prices falling until 1879, those figures kept falling too. That is my reading of why the contraction is dated as so long. The estimates of real output that were made later tell a different story:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1900-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita()
per_person.index = per_person.index.astype(str)
per_person = per_person[["United States", "United Kingdom", "Germany"]]

# real GDP per person with 1873 = 100
data = (per_person / per_person.loc["1873"] * 100).loc["1870":"1896"]

output_1873_to_1875 = data.loc["1875"] / 100 - 1
output_1873_to_1879 = data.loc["1879"] / 100 - 1
growth_a_year_1873_to_1896 = (data.loc["1896"] / 100) ** (1 / 23) - 1

# the two years after 1892 in the United States
change_1892_to_1894 = per_person["United States"].loc["1894"] / per_person["United States"].loc["1892"] - 1
```
{% endcapture %}
{% include ft-chart.html id="p73-output" src="/assets/data/article-charts.json" label="Real GDP per person in the United States, the United Kingdom and Germany, yearly, 1870 to 1896, with 1873 at 100" code=code_output mcp="What was real GDP per capita in the United States, the United Kingdom and Germany in each year from 1870 to 1896 according to the Global Macro Database, rebased to 100 in 1873?" %}

**Output per person fell for two years and was more than a tenth above its level of 1873 by 1879.** By this measure the contraction lasted about two years. In Germany, where banks also failed, output per person did not drop below its level of 1873 in any year. Britain did worse over a longer stretch. It grew far more slowly than both until the middle of the 1890s, and the British called those years the Great Depression until the 1930s took the name.

A note of caution is due here. The figures for output in the 1870s are estimates, made a century later from the production of farms, mines and factories, and they can't show who had work. They say that the country as a whole produced more in 1879 than in 1873. They don't say how the farmer who had borrowed in the dollars of 1873 got on, or the men who built railways until the building stopped.

## Then and Now: The Shorter Depression of 1893 Went Deeper

Twenty years later it happened again, with some of the same names. The Philadelphia and Reading Railroad failed early in 1893, a panic on Wall Street followed, and the Northern Pacific, which Cooke's failure had left unfinished, went bankrupt for the second time. The Federal Reserve's history counts the crisis of 1893 among the most severe financial crises the United States has had, and by later estimates close to a fifth of workers were out of work.[^fed] The chart compares what happened on the stock exchange:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1900-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)


def months_from(series: pd.Series, month: str, count: int = 72) -> pd.Series:
    """The series from a month to 72 months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position : position + count + 1]
    return (window / window.iloc[0] * 100).set_axis(range(count + 1))


prices = pd.DataFrame(
    {"1873": months_from(shiller["Price"], "1873-08"), "1893": months_from(shiller["Price"], "1893-01")}
)
real_total_returns = pd.DataFrame(
    {
        "1873": months_from(shiller["Real Total Return Price"], "1873-08"),
        "1893": months_from(shiller["Real Total Return Price"], "1893-01"),
    }
)

lowest_months = prices.idxmin()
largest_fall = prices.min() / 100 - 1
after_six_years = real_total_returns.loc[72] / 100 - 1

# earnings and consumer prices after January 1893
earnings_fall = shiller["Earnings"].loc["1893-01":"1898-12"].min() / shiller["Earnings"].loc["1893-01"] - 1
prices_fall = shiller["Consumer Price Index"].loc["1893-01":"1898-12"].min() / shiller["Consumer Price Index"].loc["1893-01"] - 1
```
{% endcapture %}
{% include ft-chart.html id="p73-1893" src="/assets/data/article-charts.json" label="The price and the total return after inflation of the S&P Composite, by months from August 1873 and from January 1893" code=code_then_now mcp="What were the price and the real total return price of the S&P Composite in each month from August 1873 to August 1879 and from January 1893 to January 1899 according to Robert Shiller's US stock market data?" %}

**Output per person fell about four times as far after 1893, in a contraction that is officially dated at about a quarter of the length.** Share prices do not show this difference, since they fell further after 1873 than after 1893. Consumer prices also fell much further after 1873, so with dividends and after inflation the worst losses of the two episodes were not far apart. In both the shareholder who held on was repaid for waiting. Six years after each panic, shares with their dividends reinvested bought far more than before it.

This is why I would not judge the length of a depression from figures in money when prices themselves are moving. What the country produced, what the dollar could buy and whether companies and farmers earned enough to pay their interest are separate questions. In the 1870s output recovered within a few years, while prices kept falling and debts became harder to carry. The finding leans on estimates of output that nobody could make at the time, and a revision of a few percent in the middle of the decade would move the recovery by a year or two. That is still a long way from the five and a half years of the official dates.

[^fed]: [Federal Reserve History, Banking Panics of the Gilded Age](https://www.federalreservehistory.org/essays/banking-panics-of-the-gilded-age){:target="_blank"}
[^nber]: [National Bureau of Economic Research, US business cycle expansions and contractions](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"}
[^boe]: [Bank of England, changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls){:target="_blank"}

### Data and method

**Source:** the American share prices, earnings, dividends and consumer prices are from Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"}, monthly from January 1871 to December 1900. The British series are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1), yearly from 1865 to 1900. Real GDP per person from 1870 to 1900 and the banking crisis years are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025).

**How the series is built:** for the 19th century the S&P Composite is the index that the Cowles Commission built in the 1930s from the shares listed in New York. Each value is the average of a month, and earnings and dividends are yearly figures spread over the months. Shiller's consumer price index for these years is the index of Warren and Pearson, which leans on wholesale prices. The Bank Rate series is the average over the calendar year.

**What I did to it:** I set share prices, earnings and dividends to 100 in August 1873, the last month before the panic, and consumer prices and output per person to 100 in 1873. The American consumer price index of a year is the average of its twelve months. For the comparison with 1893 I counted the months from August 1873 and from January 1893, the peak month of the National Bureau of Economic Research, and set both to 100.

**Limits:** monthly averages hide the worst days of September 1873, when the exchange was also closed for ten days. The dates of the failures, the closing of the exchange, the suspension of cash payments and the number of failed banks are from the Federal Reserve's history of these panics and are not in the datasets. The dates and levels of Bank Rate are from the Bank's [list of changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls){:target="_blank"}, and the months of the contractions from the National Bureau of Economic Research's [list of business cycles](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"}. The crisis years of the database say that banks failed or were rescued in a year and say nothing about how bad it was.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data, the millennium dataset and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gary Richardson and Tim Sablik, "[Banking Panics of the Gilded Age](https://www.federalreservehistory.org/essays/banking-panics-of-the-gilded-age){:target="_blank"}" (Federal Reserve History, 2015), for the panics in New York between 1863 and 1913 next to each other. O. M. W. Sprague, "[History of Crises under the National Banking System](https://fraser.stlouisfed.org/title/history-crises-national-banking-system-633){:target="_blank"}" (National Monetary Commission, 1910), which opens with the crisis of 1873. Joseph Davis, "[An Improved Annual Chronology of U.S. Business Cycles since the 1790s](https://doi.org/10.1017/S0022050706000040){:target="_blank"}" (Journal of Economic History, 2006), which dates the cycles of the 19th century from industrial production and changes more than 40% of the peaks and troughs.

{% include ft-charts-script.html %}

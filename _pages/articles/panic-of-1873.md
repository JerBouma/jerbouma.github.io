---
title: "The Panic of 1873 and the Long Depression"
date: 2030-05-21 15:00:00 +0200
last_modified_at: 2030-05-21
permalink: /articles/panic-of-1873
excerpt: "The contraction that began with the panic of September 1873 is dated at 65 months, the longest in the American record. Share prices fell 45% and consumer prices by a third, and output per person was 12.4% higher in 1879 than in 1873."
description: "The Panic of 1873 and the Long Depression in data: US share prices fell 45% in four years and consumer prices by a third, while output per person grew 12.4%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A railway boom paid for with bonds ended in a panic on Wall Street and in the longest contraction in the American record. Most of what fell in those years was a price."
key_points:
  - "Jay Cooke and Company failed on 18 September 1873. The S&P Composite fell 18.7% between August and November 1873 and stood 45.1% below its level of August 1873 in June 1877."
  - "American consumer prices fell 32.8% between 1873 and 1879 and British ones 12.8%, and both were at their lowest in 1896."
  - "Output per person in the United States was 3.4% lower in 1875 than in 1873 and 12.4% higher in 1879, so the 65 months of contraction say little about how much was produced."
cover:
  image: /assets/images/articles/panic-of-1873/cover.jpg
  alt: "A wood engraving of a dense crowd of men in hats filling the corner of Wall Street and Broad Street in New York, with people standing on the steps of the Sub-Treasury on the right."
  credit: "The Great Financial Panic, the intersection of Nassau and Broad Streets with Wall Street on Friday 19 September 1873, wood engraving from Frank Leslie's Illustrated Newspaper (1873), Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Great_Financial_Panic_-_Intersection_of_Nassau_and_Broad_Streets_with_Wall_Street_-_View_of_the_sub-treasury_..._on_Friday_Sept._19th_LCCN2005676065.jpg"
  position: "50% 60%"
  creator: "Frank Leslie's Illustrated Newspaper"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 18 September 1873 the bank of Jay Cooke and Company failed, and two days later the New York Stock Exchange closed for the first time in its history, for ten days. The National Bureau of Economic Research dates the contraction that followed from October 1873 to March 1879. That is 65 months, the longest in its record, against 43 months for the one of 1929 to 1933.

Was the Long Depression really that long and that deep? The fall in prices was, and the fall in output was neither. American share prices fell 45.1% in four years and consumer prices 32.8% in six, while output per person was 3.4% lower at its worst, in 1875, and 12.4% higher in 1879 than in 1873. The difference matters because debts are fixed in money. A borrower whose prices fall by a third owes half as much again in goods, even when he sells as much as before. I use Robert Shiller's monthly data on American shares from 1871 to 1900, the Bank of England's millennium dataset for Britain from 1865 to 1900 and the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for output per person from 1870 to 1900.

## Share Prices Fell 45% in Four Years

The boom before the panic was in railways, and it was paid for with bonds. Jay Cooke, who had sold the government's bonds in the Civil War, was the banker of the Northern Pacific, a line to the Pacific coast through country where hardly anyone lived. Much of the money for American railways came from Europe. The Federal Reserve's [history of the panics of these decades](https://www.federalreservehistory.org/essays/banking-panics-of-the-gilded-age){:target="_blank"} says that falls on the stock exchange of Vienna in May and September 1873 made European investors sell their American securities, railway bonds most of all. A boom that is paid for from abroad stops when that money goes home, as it did in [Mexico in the Tequila crisis of 1994](/articles/tequila-crisis-1994). Cooke could not sell his Northern Pacific bonds and had lent the railway his depositors' money.

After his failure the banks of New York stopped paying out cash on 24 September, and at least 100 banks failed across the country. The S&P Composite, which for these years is an index of the shares listed in New York, most of them railways, has the fall and what came after it:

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

**Share prices were 18.7% lower in November 1873 than in August, and in June 1877 they stood 45.1% below the level of August 1873.** The panic itself was the smaller part. By February 1874 the index was within 3.4% of where it had been before Cooke failed, and most of the fall came in the three years after that. Prices passed the level of August 1873 again in January 1880.

The second tab shows what the shares were falling with. The earnings of the companies in the index were 37.8% lower at the end of 1876 than in August 1873, and their dividends 43.8% lower at the end of 1878. Railways had borrowed for traffic that was not there yet, at rates they then had to cut.

## Bank Rate Changed 24 Times in One Year

London felt both ends of it. Around the fall in Vienna on 9 May 1873 the Bank of England raised Bank Rate from 4% to 7% between 7 May and 4 June, and it was back at 3% on 21 August. After the panic in New York the Bank raised it six times between 25 September and 7 November, when Bank Rate stood at 9%. On 11 December it was 4.5% again. The yearly average puts 1873 next to the years around it:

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

**The Bank changed its rate 24 times in 1873, and the average over the year was 4.8%, against 3.5% for the whole of 1865 to 1880.** Under the gold standard a high rate was how the Bank kept gold in London when it was wanted elsewhere, and 9% for two weeks did that without a panic in the City. The yield on consols, the government bonds without a maturity date, was 3.26% in 1872, in 1873 and in 1874.

The Global Macro Database marks 1873 or 1874 as a banking crisis year in the United States, Austria, Hungary, Germany, Italy and Canada, and not in the United Kingdom. Britain's bad years came later. Its unemployment rate rose from 2.4% in 1873 to 7.8% in 1879, the only year of the decade in which real GDP fell by more than 1%.

## Consumer Prices Fell by a Third in Six Years

The 1870s were years of falling prices on both sides of the Atlantic, and that is what gave the depression its name and its length. Consumer prices in the two countries, against their level in the year of the panic:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1900-12-31")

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
).loc["1871":"1900"]

change_1873_to_1879 = data.loc["1879"] / 100 - 1
change_1873_to_1896 = data.loc["1896"] / 100 - 1
lowest_year = data.idxmin()
```
{% endcapture %}
{% include ft-chart.html id="p73-prices" src="/assets/data/article-charts.json" label="Consumer prices in the United States and the United Kingdom, yearly, 1871 to 1900, with 1873 at 100" code=code_prices mcp="What was the consumer price index of the United States in each month from 1871 to 1900 according to Robert Shiller's US stock market data, and what was the consumer price index of the United Kingdom in each year from 1871 to 1900 according to the Bank of England's millennium of macroeconomic data?" %}

**American consumer prices were 32.8% lower in 1879 than in 1873, and British prices 12.8% lower.** Neither fall ended there. Both series were at their lowest in 1896, when American prices stood 49.0% and British prices 23.5% below the level of 1873.

The United States had a reason of its own for the steeper fall. Since the Civil War the dollar had been paper money that could not be exchanged for gold, and in January 1875 Congress decided that it would be exchangeable again from 1 January 1879, at the old rate. Prices had to come down to make that possible.

For a railway with bonds outstanding that was the worst combination. The debt and its interest stayed the same in dollars while the fares, the freight rates and the earnings fell. A good part of the 45.1% fall in share prices is this fall in the price level, and the shareholder who kept his shares lost far less than the index suggests. With the dividends reinvested and measured against consumer prices, the S&P Composite was 9.1% lower in June 1877 than in August 1873. In August 1873 the dividend had been 6.4% of the price.

## Output Per Person Was 12% Higher by 1879

The dates of the 19th century cycles were set long afterwards from what had been recorded by month, and much of that was in money: prices, bank clearings, the value of trade. With prices falling until 1879, such series fell until 1879 too. That is my reading of why the contraction is dated so long. The estimates of real output that were made later show something else:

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

**Output per person in the United States was 3.4% lower in 1875 than in 1873, passed the level of 1873 in 1877 and was 12.4% above it in 1879.** By this measure the contraction lasted two years and not five and a half. Germany, where the database marks a banking crisis in 1874, has no year below 1873 at all.

Britain did worse over a longer period. Its output per person was 2.6% lower in 1879 than in 1873, and between 1873 and 1896 it grew 0.7% a year, against 1.7% in the United States and 1.6% in Germany. The British called these 23 years the Great Depression until the 1930s took the name.

A note of caution is due here. Output of the 1870s is an estimate made a century later from the production of farms, mines and factories, and it can't show who had work. The data says that the country as a whole produced more in 1879 than in 1873. It doesn't say that of the farmer who had borrowed in the dollars of 1873, or of the men who built railways until the building stopped.

## Then and Now: The Panic of 1893 Cost Four Times as Much Output

Twenty years later the same thing happened again, with some of the same names. The Philadelphia and Reading Railroad failed in February 1893 and a panic on Wall Street followed in May. The Northern Pacific, which Cooke's failure had left unfinished, went bankrupt for the second time that year. Share prices after both panics, counted in months from the last month before the fall, with the return after inflation on the second tab:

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

**Output per person in the United States fell 14.3% between 1892 and 1894, about four times the 3.4% of 1873 to 1875.** The National Bureau of Economic Research gives that contraction 17 months, from January 1893 to June 1894, where the one after 1873 has 65. The shorter of the two was by far the deeper one in what the country produced.

Share prices show it only in part. The S&P Composite was 32.1% below its level of January 1893 at its lowest, in August 1896, which is less than the 45.1% of June 1877, and it took 71 months to get back where the 1870s took 77. Earnings fell more the second time, by 55.7% in two years.

Consumer prices explain why the two look alike in money. They fell 20.5% between January 1893 and June 1896, about as much as the 19.7% between August 1873 and June 1877.

In both episodes the holder of shares was repaid for waiting. Six years after the month before the panic the total return after inflation was 88.6% in the first case and 65.8% in the second, although the price itself was 18.1% lower after the first panic.

This is why I would not read the length of a depression from a series in money when the price level itself is moving. Three series separate the two stories: output per person, which says what was produced, consumer prices, which say what the unit of account did, and earnings against the interest that has to be paid from them. In the 1870s the first one recovered in four years and the other two kept falling. The finding leans on estimates of output that nobody could make at the time, and a revision of a few percent in the years 1874 to 1878 would move the recovery by a year or two, which is a long way from the five and a half years of the official dates.


### Data and method

**Source:** the American share prices, earnings, dividends and consumer prices are from Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"}, monthly from January 1871 to December 1900. The British series are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1), yearly from 1865 to 1900. Real GDP per person from 1870 to 1900 and the banking crisis years are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025).

**How the series is built:** for the 19th century the S&P Composite is the index that the Cowles Commission built in the 1930s from the shares listed in New York. Each value is the average of a month, and earnings and dividends are yearly figures spread over the months. Shiller's consumer price index for these years is the index of Warren and Pearson, which leans on wholesale prices. The Bank Rate series is the average over the calendar year.

**What I did to it:** I set share prices, earnings and dividends to 100 in August 1873, the last month before the panic, and consumer prices and output per person to 100 in 1873. The American consumer price index of a year is the average of its twelve months. For the comparison with 1893 I counted the months from August 1873 and from January 1893, the peak month of the National Bureau of Economic Research, and set both to 100. The dividend of 6.4% is the dividend of the last twelve months against the price of August 1873.

**Limits:** monthly averages hide the worst days of September 1873, when the exchange was also closed for ten days. The dates of the failures, the closing of the exchange, the suspension of cash payments and the number of failed banks are from the Federal Reserve's history of these panics and are not in the datasets. The dates and levels of Bank Rate are from the Bank's [list of changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls){:target="_blank"}, and the months of the contractions from the National Bureau of Economic Research's [list of business cycles](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"}. The crisis years of the database say that banks failed or were rescued in a year and say nothing about how bad it was.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data, the millennium dataset and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gary Richardson and Tim Sablik, "[Banking Panics of the Gilded Age](https://www.federalreservehistory.org/essays/banking-panics-of-the-gilded-age){:target="_blank"}" (Federal Reserve History, 2015), for the panics in New York between 1863 and 1913 next to each other. O. M. W. Sprague, "[History of Crises under the National Banking System](https://fraser.stlouisfed.org/title/history-crises-national-banking-system-633){:target="_blank"}" (National Monetary Commission, 1910), which opens with the crisis of 1873. Joseph Davis, "[An Improved Annual Chronology of U.S. Business Cycles since the 1790s](https://doi.org/10.1017/S0022050706000040){:target="_blank"}" (Journal of Economic History, 2006), which dates the cycles of the 19th century from industrial production and changes more than 40% of the peaks and troughs.

{% include ft-charts-script.html %}

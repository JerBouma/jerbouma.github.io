---
title: "The Depression of 1920-1921: Prices Fell by a Fifth"
seo_title: "The Depression of 1920-1921 in Data: Prices, Pay and Jobs"
date: 2033-12-20 15:00:00 +0100
last_modified_at: 2033-12-20
permalink: /articles/depression-of-1920-1921
excerpt: "After the First World War American consumer prices fell by a fifth in two years, and in 1921 they fell faster than in any year of the Great Depression. In the United States the slump was over by 1923, while in Britain unemployment stayed high all decade."
description: "The depression of 1920-1921 in data: US consumer prices fell 21% from June 1920, British pay fell a quarter and US unemployment rose to 11.7% before a quick recovery."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The First World War left America and Britain with prices at least twice their pre-war level. Their central banks decided to bring them down, and the slump that followed was short in one country and long in the other."
cover:
  image: /assets/images/articles/depression-of-1920-1921/cover.jpg
  alt: "Black and white photograph from 26 September 1921 of Herbert Hoover and Labor Secretary James Davis standing at the head of a long table in a meeting room in Washington, with rows of men in suits seated behind them at the President's Conference on Unemployment."
  credit: "Secretary Davis and Herbert Hoover at the unemployment conference, 26 September 1921, National Photo Company, public domain (Library of Congress via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Secty._Davis_%26_Hoover_(unemployment_conference),_9-26-21_LCCN2016845675.jpg"
  position: "50% 45%"
  creator: "National Photo Company"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 26 September 1921 businessmen, union leaders and economists met in Washington for the President's Conference on Unemployment. Herbert Hoover, the Secretary of Commerce, had proposed it to President Harding six weeks earlier, in a year when more than one American worker in ten had no job.[^hoover] Two years before, hardly anyone had been out of work. In between, the boom that followed the First World War had turned into a slump.

How hard did the slump of 1920 and 1921 hit, and why did it end so fast in one country and not in the other? American consumer prices fell by about a fifth in two years, and in 1921 they fell faster than in any year of the Great Depression. Unemployment more than doubled. By 1923 the United States was back to full employment, while Britain, which went through a similar fall in prices, kept about one worker in thirteen out of work for the rest of the decade. This is the story of that slump in prices, pay and jobs, with Robert Shiller's monthly American data, the Global Macro Database and the Bank of England's millennium of macroeconomic data, from 1913 to 1929.

## A Boom on Cheap Credit, Then a Turn in June 1920

The war had been paid for partly with borrowed money and partly with printed money, and by the armistice of November 1918 prices in both countries were far above their level of 1914. Peace did not calm them. Factories switched back to civilian goods, soldiers came home with their pay, and Europe needed American food and cotton. The Federal Reserve kept its rates low for most of 1919, because the Treasury still had a large war loan to sell, the Victory Loan, and cheap credit made it easier to place.[^fedrep] Firms borrowed to build up stocks while prices kept rising, and farmers borrowed to buy land at prices set by wheat at its wartime highs. Prices kept climbing well into 1920:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1925-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
window = shiller.loc["1917-01":"1923-12"]

consumer_prices = window["Consumer Price Index"] / shiller.loc["1920-06", "Consumer Price Index"] * 100
share_prices = window["Price"] / shiller.loc["1920-06", "Price"] * 100

fall_from_peak = shiller.loc["1920-07":"1923-12", "Consumer Price Index"].min() / shiller.loc["1920-06", "Consumer Price Index"] - 1
```
{% endcapture %}
{% include ft-chart.html id="d21-prices" src="/assets/data/article-charts.json" label="US consumer prices and share prices by month, January 1917 to December 1923, June 1920 = 100" code=code_prices mcp="In Robert Shiller's US stock market data, what were the consumer price index and the stock price for each month from January 1917 to December 1923, and by how much did consumer prices fall from June 1920 to their lowest month?" %}

**From June 1920 to the summer of 1922, American consumer prices fell by about a fifth.**

Once the loan had been sold and paid for, the Federal Reserve began to raise its rates in November 1919, and it raised them sharply in 1920.[^fedhistory] On 1 June 1920 the New York Federal Reserve Bank raised its discount rate, the interest it charged banks that borrowed from it, to 7%, up from 4% eight months before.[^fedrep] That was the month prices turned. The fall started in raw materials and farm goods, and shops followed: a merchant who had bought stock at the old prices now had to sell it at the new ones, while still owing the bank for it. The National Bureau of Economic Research dates the recession from January 1920 to July 1921.[^nber]

Share prices had turned earlier, in the second half of 1919, and they lost about a third of their value by August 1921. The earnings of the companies behind them fell by about two thirds. Then, with the discount rate coming down from May 1921, shares started to rise again, about a year before prices stopped falling.

## Prices Fell Faster Than in Any Year of the 1930s

British prices had gone up with American ones, and they came down with them too:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(period="yearly")[["United States", "United Kingdom"]]
inflation.index = inflation.index.astype(str)

to_1925 = inflation.loc["1913":"1925"]
to_2025 = inflation.loc["1913":"2025"]

worst_1920s = inflation.loc["1920":"1925"].min()
worst_1930s = inflation.loc["1929":"1939"].min()
```
{% endcapture %}
{% include ft-chart.html id="d21-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation per year in the United States and the United Kingdom, 1913 to 1925 and 1913 to 2025" code=code_inflation mcp="What was the yearly inflation rate of the United States and the United Kingdom from 1913 to 2025 according to the Global Macro Database, and which year between 1920 and 1925 and between 1929 and 1939 had the largest fall in prices?" %}

**In 1921 American prices fell by 11%, more than in 1932, the worst year of the Great Depression.**

In Britain the gap is wider still. Prices there fell by 14% in 1922, more than three times the worst year of the 1930s. What made 1920 and 1921 different was the speed: the [Great Depression](/articles/great-depression-statistics) took American prices down further over four years, while this slump did most of its work in two. It was also a fall that the central banks had wanted. Both countries set out to undo the inflation of the war, and Britain's government had committed itself to bringing the pound back to its pre-war value in gold, which meant British prices had to come down.

After 1923 prices stayed roughly flat for the rest of the 1920s, in both countries, at a level far above that of 1914. So the slump took back only part of the war's inflation. For comparison, consumer prices rose by 2.7% in the United States and by 3.4% in the United Kingdom in 2025.

## British Pay Fell With Prices

A fall in prices hurts employers less when pay falls with it, and in 1921 and 1922 British pay did. Wages had been raised during the war in step with the cost of living, and when the cost of living came down, employers cut them again. The coal mines were handed back to their private owners at the end of March 1921, and when the owners cut wages, the miners who refused the new terms were locked out. On 15 April, a day the unions came to call Black Friday, the leaders of the rail and transport unions decided not to strike with them, and by the summer the miners had to accept the cuts. Over those years earnings came down together with prices:

{% capture code_pay %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1925-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price index", "Wholesale/producer price index", "Earnings per head", "Real consumption wages"]
)
millennium.index = millennium.index.astype(str)

pay_and_prices = millennium.loc["1913":"1925", ["Earnings per head", "Consumer price index", "Wholesale/producer price index"]]
pay_and_prices = pay_and_prices / pay_and_prices.loc["1920"] * 100

real_wages = millennium.loc["1913":"1925", "Real consumption wages"]
real_wages = real_wages / real_wages.loc["1913"] * 100
```
{% endcapture %}
{% include ft-chart.html id="d21-pay" src="/assets/data/article-charts.json" label="Earnings per head, consumer prices and wholesale prices in the United Kingdom, 1913 to 1925, 1920 = 100, and real consumption wages, 1913 = 100" code=code_pay mcp="In the Bank of England's millennium of macroeconomic data, what were earnings per head, the consumer price index, the wholesale price index and real consumption wages in the United Kingdom in each year from 1913 to 1925, and by how much did each change between 1920 and 1922?" %}

**From 1920 to 1922 British earnings fell by a quarter, a little more than consumer prices.**

So what a wage could buy fell only a little, and by 1922 it was back to about where it had been before the war. Wholesale prices, which are what firms paid for coal, cotton and steel, fell by almost half, much faster than the prices in the shops. That gap hurt firms most: a firm that had borrowed at the prices of 1920 now sold at far lower ones, and its debts did not shrink with them.

This is quite different from what happened a few years later. When Churchill put the pound back on gold in 1925 at its old value, prices had to fall again, and [pay would no longer follow them down](/articles/churchill-gold-standard-1925). In 1921 it still did, which helps explain why the fall in prices was so fast.

## America Recovered in Two Years, Britain Did Not

Falling pay did not save the jobs, and from here the two countries went separate ways:

{% capture code_jobs %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1929-12-31")

unemployment = economics.get_unemployment_rate(period="yearly")[["United States", "United Kingdom"]]
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1913":"1929"]

us_per_person = economics.get_real_gross_domestic_product_per_capita()["United States"]
us_per_person.index = us_per_person.index.astype(str)
uk_gdp = economics.get_millennium_of_macroeconomic_data(
    series="Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"
).iloc[:, 0]
uk_gdp.index = uk_gdp.index.astype(str)

output = pd.DataFrame({"United States": us_per_person, "United Kingdom": uk_gdp}).loc["1913":"1929"]
output = output / output.loc["1913"] * 100
```
{% endcapture %}
{% include ft-chart.html id="d21-jobs" src="/assets/data/article-charts.json" label="Unemployment in the United States and the United Kingdom, 1913 to 1929, and real output, 1913 = 100: GDP per person for the United States and GDP for the United Kingdom" code=code_jobs mcp="What was the yearly unemployment rate of the United States and the United Kingdom from 1913 to 1929 according to the Global Macro Database, what was the real GDP per capita of the United States in those years, and in the Bank of England's millennium of macroeconomic data what was real UK GDP from 1913 to 1929?" %}

**American unemployment went from 5% in 1920 to 12% in 1921, and was down to 2% by 1923.**

In Britain it rose from 2% to 11% in 1921, and it stayed high. For the rest of the 1920s it never fell below about 7%, while from 1923 the American rate averaged only about 3%.

Output, meaning what the economy produced, told the same story. American output per person fell by about 4% in 1921 and two years later it was a tenth above its level of 1920. British output fell by about a tenth in 1921 alone, a year that included the coal lockout, and it had already been falling since the end of the war.

Why the difference? Part of it was down to industry. Britain's coal, cotton and shipbuilding had lost markets during the war that they never won back, while America had cars, radios and electricity to build. Next to that, the two central banks did different things after the fall. The Federal Reserve cut its rate from May 1921, and by November the rate in New York was down to 4.5%.[^fedrep] The Bank of England cut too, but Britain was still steering its prices and its pound towards the old gold value, and its government cut spending in 1922. A popular reading of this slump is that it cured itself without any help. My reading is that the American recovery came after the rate cuts and the British one barely came at all. The data shows the timing, not the cause.

## Then and Now: After 1948 Prices Fell by Only 4%

A generation later the United States came out of another world war with the same problem. Prices had been held down by controls during the war, and when most of the controls ended in the summer of 1946, the inflation that had built up came out.[^accord] Prices rose by about a seventh in 1947. This time the Federal Reserve did not raise its rates to bring them down. It was still holding down the yields on government bonds, the interest they paid investors, for the Treasury, as it had done through the war, and only stopped in 1951.[^accord] When prices peaked again, they hardly came down:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1952-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
cpi = shiller["Consumer Price Index"]

peak_1948 = cpi.loc["1946-01":"1949-12"].idxmax()
months = range(-24, 37)


def around(peak: str) -> list:
    """Consumer prices from two years before to three years after a month, that month = 100."""
    start = list(cpi.index).index(peak)
    return [cpi.iloc[start + month] / cpi.iloc[start] * 100 for month in months]


then_and_now = pd.DataFrame({"June 1920": around("1920-06"), peak_1948: around(peak_1948)}, index=list(months))
```
{% endcapture %}
{% include ft-chart.html id="d21-then-now" src="/assets/data/article-charts.json" label="US consumer prices from two years before to three years after their peak in June 1920 and in August 1948, peak month = 100" code=code_then_now mcp="In Robert Shiller's US stock market data, what was the consumer price index for each month from June 1918 to June 1923 and from August 1946 to August 1951, and by how much did it fall from June 1920 and from August 1948 to its lowest point in the three years after?" %}

**After their peak of August 1948, American prices fell by about 4%, against a fifth after June 1920.**

Prices had also risen far less in the two years before the peak, by about a fifth against more than two fifths in the run-up to 1920. The recession that followed, from the end of 1948 to the autumn of 1949, was a mild one.[^nber] By the end of 1950 prices were above their old peak again, pushed up by the Korean War. After the First World War the central banks chose to bring prices back down, and the slump came with it. After the Second the Federal Reserve chose to live with the higher level.

For a professional, there are two things to watch in such an episode: the price of raw materials next to the prices in the shops, and how much firms have borrowed against stock bought at the high. In Britain after 1920 wholesale prices fell much faster than consumer prices, and the firms holding that stock on credit were hit first. When a central bank raises its rate while firms are stretched like this, the fall can be as fast as in 1921.

[^hoover]: [National Archives, Hoover Heads, "The President's Conference on Unemployment, 1921", 2016](https://hoover.blogs.archives.gov/2016/09/28/the-presidents-conference-on-unemployment-1921/){:target="_blank"}
[^fedrep]: [US House of Representatives, Federal Reserve Structure and the Development of Monetary Policy: 1915-1935 (1971)](https://fraser.stlouisfed.org/files/docs/historical/monetary_policy/FR_structure/HR_92_1_121971.pdf){:target="_blank"}
[^fedhistory]: [Federal Reserve History, "The Fed's Formative Years"](https://www.federalreservehistory.org/essays/feds-formative-years){:target="_blank"}
[^nber]: [National Bureau of Economic Research, US business cycle expansions and contractions](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"}
[^accord]: [Federal Reserve History, "From WWII to the Treasury-Fed Accord"](https://www.federalreservehistory.org/essays/wwii-to-the-treasury-fed-accord){:target="_blank"}

### Data and method

**Source:** the monthly consumer price index and stock prices of the United States come from Robert Shiller's US stock market data, 1917 to 1951. Yearly inflation and unemployment of the United States and the United Kingdom, and real GDP per person of the United States, come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1913 to 2025 for inflation and 1913 to 1929 for the rest. British earnings, consumer and wholesale prices, real consumption wages and real GDP come from the Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (version 3.1), 1913 to 1929.

**How the series is built:** Shiller's consumer price index is monthly and his stock prices are monthly averages of the S&P Composite and its forerunners. Yearly inflation compares the average price level of a year with that of the year before. British real GDP is measured within the borders after 1922, so that the departure of most of Ireland does not show as a fall in output. Earnings per head are the average earnings of employees, and real consumption wages are earnings divided by consumer prices.

**What I did to it:** the monthly series are set to 100 in June 1920, and for the comparison with the Second World War to 100 in the month prices peaked, found in the data as August 1948. British pay and prices are set to 100 in 1920, real wages and output to 100 in 1913.

**Limits:** unemployment and output of the early 1920s are estimates made decades later, and they differ: Christina Romer's estimates make the American slump of 1921 milder than the older figures used here. The yearly averages hide the timing within a year, so a fall that began in the summer of 1920 shows mostly in 1921. The interest rates, the conference, the wage disputes and the price controls come from the sources and not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Christina Romer, "[World War I and the Postwar Depression: A Reinterpretation Based on Alternative Estimates of GNP](https://ideas.repec.org/a/eee/moneco/v22y1988i1p91-115.html){:target="_blank"}" (Journal of Monetary Economics, 1988), on how deep the slump really was. Milton Friedman and Anna Schwartz, *A Monetary History of the United States, 1867-1960* (Princeton University Press, 1963), chapter 5, on the Federal Reserve's rate rises of 1920. J.R. Vernon, "[The 1920-21 Deflation: The Role of Aggregate Supply](https://ideas.repec.org/a/oup/ecinqu/v29y1991i3p572-80.html){:target="_blank"}" (Economic Inquiry, 1991), on why prices fell so fast.

{% include ft-charts-script.html %}

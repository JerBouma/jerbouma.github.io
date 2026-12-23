---
title: "US Inflation Hit 19.7% After WW2 and Was Gone by 1949"
seo_title: "Inflation After WW2: 19.7% in 1947, Below Zero by 1949"
date: 2028-08-22 15:00:00 +0200
last_modified_at: 2027-10-26
permalink: /articles/inflation-after-ww2
excerpt: "When the wartime price ceilings came off in 1946, American prices rose by a third in two years and then stopped, while the bond yield stayed below 2.5%."
description: "Inflation after WW2: US consumer prices rose 19.7% in the year to March 1947 once price controls ended, and fell in 1949. What money, the budget and shares did."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For four years the United States had set by law the price of most things its people bought, and in 1946 it let those prices go."
cover:
  image: /assets/images/articles/inflation-after-ww2/cover.jpg
  alt: "A black and white photograph of a woman with a shopping trolley at the meat counter of a grocery store, turning to a young clerk in a white shirt and tie who holds a wrapped package behind the glass display."
  credit: "Russell Lee, meat counter in the grocery department of a company store, Kopperston, West Virginia, 22 August 1946, US National Archives, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Meat_counter_in_the_grocery_department_of_company_owned_store._Koppers_Coal_Division,_Kopperston_Mines,_Kopperston..._-_NARA_-_540928.jpg"
  position: "50% 40%"
  creator: "Russell Lee"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1946 the Second World War had been over for a year. Since 1942 the Office of Price Administration had set ceilings on most consumer prices, and meat, sugar and many other goods had been rationed. American households had spent the war earning good wages with little to buy, so they held a great deal of savings in bank deposits and war bonds.

What happens when a government that has created a lot of money stops holding prices down? In America after the war prices rose quickly, and then the rise stopped, which is the part of the story that is less well known. I follow consumer prices, share prices and the bond yield (the interest rate on long-term government bonds) month by month in Robert Shiller's US market data, from 1941 to 1953, and money, output and the federal budget per year in the Global Macro Database, from 1939 to 1953.

## The Ceilings Came Off in One Summer and Autumn

Congress sent President Truman a bill at the end of June 1946 that extended price control for another year, but in a form so weak that he vetoed it, writing that it "provides a sure formula for inflation".[^veto] Without a law, the ceilings lapsed on the last day of June. A thinner law came back a few weeks later, and in the months that followed shops ran short, of meat above all. In a radio address in October Truman blamed businesses that held on to their goods "gambling on the possibility of the release of price control", and announced that the controls on meat would go the next day.[^meat] In November he dropped nearly all of the rest, apart from rents and the rationing of sugar and rice.[^nov] Prices showed it within months:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

data = economics.get_shiller_stock_market_data()
prices = data["Consumer Price Index"].astype(float)
prices.index = prices.index.astype(str)

# inflation is the change in consumer prices on the same month a year earlier
inflation = prices / prices.shift(12) - 1

highest = inflation.loc["1941-01":"1949-12"].idxmax(), inflation.loc["1941-01":"1949-12"].max()
last_higher = inflation.loc[:"1946-12"][inflation.loc[:"1946-12"] > highest[1]].index[-1]
months_of_10_percent = (inflation.loc["1946-06":"1949-06"] >= 0.10).sum()
under_controls = inflation.loc["1943-06":"1946-06"].mean()

first_month = prices.loc["1946-07"] / prices.loc["1946-06"] - 1
peak_month = prices.loc["1946-01":"1949-12"].idxmax()
rise_to_peak = prices.loc[peak_month] / prices.loc["1946-06"] - 1

# the price level with the last month of the controls at 100
index = (prices / prices.loc["1946-06"] * 100).loc["1945-01":"1949-12"]

# where it stands: the same inflation up to December 2025
long_run = inflation.loc["1941-01":"2025-12"]
highest_since = inflation.loc["1950-01":"2025-12"].idxmax(), inflation.loc["1950-01":"2025-12"].max()
latest = inflation.loc["2025-12"]

inflation = inflation.loc["1941-01":"1949-12"]
```
{% endcapture %}
{% include ft-chart.html id="pwi-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States, monthly, 1941 to 1949, the consumer price index with June 1946 at 100, and inflation from 1941 to 2025" code=code_inflation mcp="What was the year-over-year change in the consumer price index in Robert Shiller's US stock market data in each month from January 1941 to December 2025, in which month between 1946 and 1949 was it highest, and how much did the index rise between June 1946 and August 1948?" %}

**By the spring of 1947 prices were almost a fifth higher than a year before, the fastest rise since 1920.**

On paper the ceilings had worked during the war, as inflation was low from late 1943 until the controls went. But the price rises had only been put off, and they arrived in about two years. By the summer of 1948 consumer prices were close to a third above their level in the last month of the controls, and there they stopped. It was a single step in the price level, and no spiral of wages and prices followed it.

Nothing like it happened again in peacetime. The highest inflation since then came in the spring of 1980, after the Iranian revolution had sent the price of oil up for the second time in a decade, and it was about 15%. In December 2025 consumer prices were 2.7% higher than a year earlier.

## The War Had Left Behind Far More Money Than Goods

The war was paid for largely with borrowed and newly created money, and the money supply (cash and money in bank accounts) grew much faster than the amount the economy produced. Dividing the money supply by output adjusted for inflation gives the amount of money for every unit of goods and services, and that ratio ran far ahead of prices until the controls went:

{% capture code_money %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1935-01-01", end_date="1949-12-31")

data = pd.DataFrame(
    {
        "Money": economics.get_money_supply(countries="United States", measure="M2")["United States"],
        "Consumer prices": economics.get_consumer_price_index(countries="United States", period="yearly")["United States"],
        "Real GDP": economics.get_gross_domestic_product(countries="United States", inflation_adjusted=True)["United States"],
    }
).astype(float)
data.index = data.index.astype(str)

# the amount of money for every unit of goods and services produced
data["Money per unit of output"] = data["Money"] / data["Real GDP"]

# as an index with 1939 at 100
index = (data / data.loc["1939"] * 100).loc["1939":"1949"]

growth = data[["Money", "Consumer prices", "Real GDP"]].pct_change().loc["1940":"1949"]
```
{% endcapture %}
{% include ft-chart.html id="pwi-money" src="/assets/data/article-charts.json" label="Money supply per unit of output, consumer prices, the money supply and real GDP of the United States, 1939 to 1949" code=code_money mcp="Using the Global Macro Database, how did the M2 money supply, real GDP and the consumer price index of the United States change from 1939 to 1949, each as an index with 1939 at 100, and what was the yearly growth of M2 from 1940 to 1949?" %}

**By 1948 prices had caught up with the money, and both were about three-quarters above their level of 1939.**

In 1946 the two were still far apart. Money per unit of output was about 70% above its prewar level, partly because output fell when the factories stopped making tanks and aircraft, while prices were only 40% higher. The difference sat in households' savings, waiting for the shops to have something to sell at a price they were allowed to charge.

So the inflation of 1946 to 1948 brought prices to where the amount of money had already put them, and it needed hardly any new money to do so. That the money explains the prices is my reading. The data shows two series that meet again after nine years, and a ratio like this assumes that people wanted to hold as much money against their spending as they did before the war.

## Washington Stopped Borrowing and Kept the Bond Yield Low

Two things could have stopped the money from growing further: higher interest rates or a smaller budget deficit. Only the second was on the table. From 1942 the Federal Reserve kept the yield on long-term Treasury bonds at or below 2.5% by buying whatever the market did not want at that price, so that the government could borrow cheaply for the war, and it kept doing so long after the war was over.[^accord] That left the budget, and there the war had left a large hole:

{% capture code_policy %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1949-12-31")

# the federal budget balance as a share of GDP, a positive value is a surplus
balance = economics.get_government_deficit_to_gdp_ratio(countries="United States", level="central")
balance = balance["United States"].astype(float).loc["1940":"1949"]

output = economics.get_gross_domestic_product(countries="United States", inflation_adjusted=True)
output_growth = output["United States"].astype(float).pct_change().loc["1946":"1949"]

data = economics.get_shiller_stock_market_data()
data = data[["Long Interest Rate", "Consumer Price Index"]].astype(float)
data.index = data.index.astype(str)
data.columns = ["Yield", "Consumer prices"]
data["Inflation"] = data["Consumer prices"] / data["Consumer prices"].shift(12) - 1
data["Real yield"] = data["Yield"] - data["Inflation"]

period = data.loc["1946-06":"1949-06"]
yield_range = period["Yield"].min(), period["Yield"].max()
months_below_zero = (period["Real yield"] < 0).sum(), len(period)
lowest_real_yield = period["Real yield"].idxmin(), period["Real yield"].min()

# a bondholder from June 1946 to August 1948: the interest received against the rise in prices
interest = (1 + data["Yield"].loc["1946-07":"1948-08"] / 12).prod()
price_rise = data["Consumer prices"].loc["1948-08"] / data["Consumer prices"].loc["1946-06"]
purchasing_power = interest / price_rise - 1

data = data.loc["1945-01":"1949-12"]
```
{% endcapture %}
{% include ft-chart.html id="pwi-policy" src="/assets/data/article-charts.json" label="Federal budget balance of the United States as a share of GDP, 1940 to 1949, and the long-term government bond yield against inflation, monthly, 1945 to 1949" code=code_policy mcp="What was the central government budget balance of the United States as a share of GDP in each year from 1940 to 1949 according to the Global Macro Database, and what were the long interest rate and the year-over-year change in the consumer price index in Robert Shiller's US stock market data in each month from June 1946 to June 1949?" %}

**In 1945 the government had borrowed a fifth of everything the country produced, and by 1947 it took in more than it spent.**

A government with a surplus takes money out of the economy. The Treasury used its surpluses to pay off debt held by the banks, and with that the growth of the money supply slowed to almost nothing by 1948, the year prices peaked. The economy went into a mild recession in 1949, and by the summer of that year prices were lower than a year earlier.

For anyone who owned government bonds, the cap on the yield was expensive. The yield hardly moved while prices climbed, so somebody who held a long Treasury bond from the end of the controls until the peak in prices lost about a fifth of its purchasing power. Raising rates, which is what central banks did in [the inflation shock that five economies met with five different policy responses](/articles/macroeconomic-indicators-finance-toolkit), was not an option as long as the cap stood.

## Profits Boomed and Shares Fell Anyway

Shares are often described as protection against inflation, because companies can raise their prices and their earnings rise along with them. After the war the earnings did exactly that. A share price is the earnings per share times what investors are willing to pay for one dollar of those earnings, which is called the price to earnings ratio. Share prices peaked in the spring of 1946, a few weeks before the ceilings came off:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1953-12-31")

data = economics.get_shiller_stock_market_data()
data = data[["Price", "Real Price", "Earnings", "Real Earnings", "P/E"]].astype(float)
data.index = data.index.astype(str)

# from the highest monthly share price of 1946 to the lowest price to earnings ratio
change = data.loc["1949-06"] / data.loc["1946-05"] - 1
one_month = data["Price"].loc["1946-09"] / data["Price"].loc["1946-08"] - 1

lowest_ratio = data["P/E"].loc["1946-01":"1949-12"].idxmin()
last_lower = data["P/E"].loc[:"1946-05"][data["P/E"].loc[:"1946-05"] < data["P/E"].loc[lowest_ratio]].index[-1]
average_ratio = data["P/E"].loc[:"1945-12"].mean()

# did the real share price return to its level of May 1946 before the end of 1953?
recovered = (data["Real Price"].loc["1946-06":"1953-12"] >= data["Real Price"].loc["1946-05"]).any()

# as an index with May 1946 at 100
index = (data[["Real Price", "Real Earnings"]] / data[["Real Price", "Real Earnings"]].loc["1946-05"] * 100).loc["1945-01":"1949-12"]
ratio = data["P/E"].loc["1945-01":"1949-12"]
```
{% endcapture %}
{% include ft-chart.html id="pwi-shares" src="/assets/data/article-charts.json" label="Real share prices and real earnings of the S&P Composite with May 1946 at 100, and the price to earnings ratio, monthly, 1945 to 1949" code=code_shares mcp="How did the real price, the real earnings and the price to earnings ratio in Robert Shiller's US stock market data change between May 1946 and June 1949, and what was each of them in every month in between?" %}

**After inflation, shares lost about two-fifths of their value in three years while the profits behind them more than doubled.**

The whole fall came from what investors were willing to pay. In the spring of 1946 they paid more than twenty times a year's earnings, and by the summer of 1949 less than six times, a level not seen since the last year of the First World War. Part of that is arithmetic, because earnings were low in early 1946 while factories switched from war production back to civilian goods, which made the ratio look high.

The rest is investors paying less for every dollar of earnings, perhaps because they expected profits to fall back as they had after the First World War, when a short boom ended in the deep slump of 1920 and 1921. The data can't say what they expected. It does show that the real share price had not returned to its level of the spring of 1946 by the end of 1953.

## Then and Now: Korea Brought a Smaller Burst, and Shares Rose

A second test came four years after the controls ended. North Korea invaded the South in June 1950, and households and companies that remembered the shortages of the war started to buy ahead. In January 1951 the government froze most prices and wages.[^korea] Two months later the Treasury and the Federal Reserve agreed that the Fed no longer had to hold the bond yield down.[^accord] Over the three years that followed, the two bursts took different paths:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1953-12-31")

data = economics.get_shiller_stock_market_data()
data = data[["Consumer Price Index", "Real Price", "Long Interest Rate", "P/E"]].astype(float)
data.index = data.index.astype(str)
data["Inflation"] = data["Consumer Price Index"] / data["Consumer Price Index"].shift(12) - 1


def since(series: pd.Series, start: str, months: int = 36) -> pd.Series:
    """The series from a starting month, numbered by the months after it."""
    position = series.index.get_loc(start)
    return series.iloc[position : position + months + 1].reset_index(drop=True)


starts = {"From June 1946": "1946-06", "From June 1950": "1950-06"}
inflation = pd.DataFrame({name: since(data["Inflation"], start) for name, start in starts.items()})

# consumer prices and real share prices with the starting month at 100
prices = pd.DataFrame({name: since(data["Consumer Price Index"], start) for name, start in starts.items()})
prices = prices / prices.iloc[0] * 100
shares = pd.DataFrame({name: since(data["Real Price"], start) for name, start in starts.items()})
shares = shares / shares.iloc[0] * 100

starting_ratio = data["P/E"].loc[["1946-06", "1950-06"]]
bond_yield = data["Long Interest Rate"].loc[["1950-06", "1951-12", "1953-06"]]

# money per unit of output and the budget balance per year, from the Global Macro Database
economics = Economics(start_date="1935-01-01", end_date="1953-12-31")
money = economics.get_money_supply(countries="United States", measure="M2")["United States"].astype(float)
output = economics.get_gross_domestic_product(countries="United States", inflation_adjusted=True)["United States"].astype(float)
consumer_prices = economics.get_consumer_price_index(countries="United States", period="yearly")["United States"].astype(float)
yearly = pd.DataFrame({"Money per unit of output": money / output, "Consumer prices": consumer_prices})
yearly.index = yearly.index.astype(str)
yearly = yearly / yearly.loc["1939"] * 100
balance = economics.get_government_deficit_to_gdp_ratio(countries="United States", level="central")["United States"]
```
{% endcapture %}
{% include ft-chart.html id="pwi-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation, the consumer price index and real share prices in the United States by months since June 1946 and since June 1950" code=code_then_now mcp="Using Robert Shiller's US stock market data, what was the year-over-year change in the consumer price index in each month from June 1950 to June 1953, in which month was it highest, and how much did the consumer price index and the real price rise over those three years compared with June 1946 to June 1949?" %}

**Prices rose about an eighth in the three years after the invasion, less than half as much as after the controls ended in 1946.**

The difference fits what the first episode showed. There was no stock of unspent money this time, since prices had already caught up with it, and the budget was in surplus again in 1951. Shares went the other way as well. They entered the episode cheap, at about seven times earnings, and three years later they were worth more after inflation.

For anyone watching a burst of inflation, the two episodes point to a few things to follow. The money supply compared with output and prices shows how far prices could still go, the budget balance shows whether the money keeps growing, and the price investors pay for earnings at the start says more about what shares do next than the inflation rate itself. The bond yield said little in 1946, because the Federal Reserve set it, and that holds for any period in which a central bank caps yields.


[^veto]: [Harry S. Truman, veto of the price control bill, 29 June 1946, The American Presidency Project](https://www.presidency.ucsb.edu/documents/veto-the-price-control-bill){:target="_blank"}
[^meat]: [Harry S. Truman, radio report to the nation announcing the lifting of major price controls, 14 October 1946, The American Presidency Project](https://www.presidency.ucsb.edu/documents/radio-report-the-nation-announcing-the-lifting-major-price-controls){:target="_blank"}
[^nov]: [Harry S. Truman, statement upon terminating price and wage controls, 9 November 1946, The American Presidency Project](https://www.presidency.ucsb.edu/documents/statement-the-president-upon-terminating-price-and-wage-controls){:target="_blank"}
[^accord]: [Jessie Romero, The Treasury-Fed Accord, Federal Reserve History](https://www.federalreservehistory.org/essays/treasury-fed-accord){:target="_blank"}
[^korea]: [Harry S. Truman, memorandum on the price and wage stabilization orders of 26 January 1951, The American Presidency Project](https://www.presidency.ucsb.edu/documents/memorandum-urging-agency-cooperation-enforcing-price-and-wage-stabilization-orders){:target="_blank"}

### Data and method

**Source:** Robert Shiller's "[U.S. Stock Markets 1871-Present and CAPE Ratio](https://shillerdata.com/){:target="_blank"}", monthly, January 1941 to December 1953, and up to December 2025 for the third tab of the first chart: the consumer price index, the long interest rate, and the price, earnings and price to earnings ratio of the S&P Composite, with the months back to 1871 for the comparisons with earlier years. The [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly, 1939 to 1953: the M2 money supply, real GDP, the consumer price index and the central government budget balance of the United States.

**How the series is built:** Shiller's consumer price index is the index of the US Bureau of Labor Statistics. His share price is the monthly average of daily closing prices, earnings are those of the past twelve months interpolated from quarterly values, and the long interest rate is a yield on long-term US government bonds, interpolated from yearly values before 1953. The budget balance is that of the federal government, revenue minus spending with interest included.

**What I did to it:** inflation is the change in the consumer price index on the same month a year earlier, and the real yield is the bond yield minus that inflation. Money per unit of output is M2 divided by GDP at constant prices, shown with 1939 at 100. For the bondholder I added up one twelfth of the yield for each of the 26 months from July 1946 to August 1948 and divided by the rise in prices, which leaves out any change in the price of the bond. Share prices and earnings after inflation are Shiller's own real series, and I took May 1946 as the base because it is the month with the highest share price of that year.

**Limits:** the wartime price index measured official prices, so goods sold above the ceiling, lower quality at the same price and empty shelves are not in it, and part of the rise of 1946 is the index catching up. The index has one decimal in these years, which makes single months jumpy. Real GDP of the war years depends on how military goods are valued. Dividing money by output assumes that people hold as much money against their spending as before, and it shows that two series moved together and not why. Monthly average share prices hide the daily highs and lows. The dates of the price controls, the yield cap and the Korean War are from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Hugh Rockoff, "[Drastic Measures: A History of Wage and Price Controls in the United States](https://doi.org/10.1017/CBO9780511600999){:target="_blank"}" (Cambridge University Press, 1984), with two chapters on the controls of the Second World War and one on the Korean War. Milton Friedman and Anna Schwartz, "[World War II Inflation, September 1939-August 1948](https://econpapers.repec.org/RePEc:nbr:nberch:11389){:target="_blank"}", a chapter of "A Monetary History of the United States, 1867-1960" (Princeton University Press for the NBER, 1963), on money and prices in these years. Jessie Romero, "[The Treasury-Fed Accord](https://www.federalreservehistory.org/essays/treasury-fed-accord){:target="_blank"}" (Federal Reserve History, 2013), on the cap on bond yields and how it ended in March 1951.

{% include ft-charts-script.html %}

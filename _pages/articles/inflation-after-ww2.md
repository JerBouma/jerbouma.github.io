---
title: "US Inflation Hit 19.7% After WW2 and Was Gone by 1949"
seo_title: "Inflation After WW2: 19.7% in 1947, Below Zero by 1949"
date: 2027-05-25 15:00:00 +0200
last_modified_at: 2027-05-23
permalink: /articles/inflation-after-ww2
excerpt: "Consumer prices in the United States were 19.7% higher in March 1947 than a year earlier, nine months after the wartime price controls lapsed. By July 1949 they were 2.9% lower than a year before, and the bond yield had never been above 2.44%."
description: "Inflation after WW2: US consumer prices rose 19.7% in the year to March 1947 once price controls ended, and fell in 1949. What money, the budget and shares did."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Four years of price controls ended in the summer of 1946, and the price rises the war had held back arrived within months. They stopped without high interest rates, and shareholders lost money all the same."
key_points:
  - "Consumer price inflation in the United States went from 3.3% in June 1946, the last month of the wartime price controls, to 19.7% in March 1947, the highest value since June 1920."
  - "Between 1939 and 1946 the money supply per unit of output rose 69% and consumer prices 40%. By 1948 the two were level again, at 76% and 73% above 1939."
  - "Prices were falling by May 1949, after the federal budget had gone from a deficit of 20.9% of GDP in 1945 to a surplus of 4.3% in 1948. Real share prices fell 42.2% between May 1946 and June 1949."
cover:
  image: /assets/images/articles/inflation-after-ww2/cover.jpg
  alt: "A black and white photograph of a woman with a shopping trolley at the meat counter of a grocery store, turning to a young clerk in a white shirt and tie who holds a wrapped package behind the glass display."
  credit: "Russell Lee, meat counter in the grocery department of a company store, Kopperston, West Virginia, 22 August 1946, US National Archives, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Meat_counter_in_the_grocery_department_of_company_owned_store._Koppers_Coal_Division,_Kopperston_Mines,_Kopperston..._-_NARA_-_540928.jpg"
  position: "50% 40%"
  creator: "Russell Lee"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In March 1947 consumer prices in the United States were 19.7% higher than a year earlier. In June 1946, the last month in which the wartime price controls were in force, that figure had been 3.3%.

What happened to inflation after the Second World War? It came in one burst and went away again. Prices rose 31.0% between June 1946 and August 1948, and from May 1949 they were lower than a year before. In all that time the yield on long-term government bonds never rose above 2.44%, so high interest rates had no part in ending it. The episode shows what a price level does when a government creates money and holds prices down by law: the rise waits, and it arrives when the law goes. I follow consumer prices, the bond yield and share prices per month with [Robert Shiller's US market data](https://shillerdata.com/){:target="_blank"}, from 1941 to 1953, and money, output and the federal budget per year with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, from 1939 to 1953.

## Inflation Went From 3.3% to 19.7% in Nine Months

From the spring of 1942 most consumer prices in the United States had a legal ceiling, set by the Office of Price Administration, and many goods were rationed. The law behind the ceilings expired on 30 June 1946, after President Truman vetoed an extension that he found too weak. A new law followed on 25 July, the end of the controls on meat was announced on 14 October, and on 9 November nearly all of the others were dropped. Inflation as the change in the consumer price index on the same month a year earlier, with the index itself on the second tab:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1949-12-31")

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
inflation = inflation.loc["1941-01":"1949-12"]
```
{% endcapture %}
{% include ft-chart.html id="pwi-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States, monthly, 1941 to 1949, and the consumer price index with June 1946 at 100" code=code_inflation mcp="What was the year-over-year change in the consumer price index in Robert Shiller's US stock market data in each month from January 1946 to December 1949, in which month was it highest, and how much did the index rise between June 1946 and August 1948?" %}

**Inflation rose from 3.3% in June 1946 to 19.7% in March 1947, the highest value since June 1920, when it was 23.7%.** The index rose 5.9% in July 1946 alone, the first month without ceilings. Inflation was 10% or more in 16 months between August 1946 and January 1948.

On paper the ceilings had worked. Inflation was 13.2% in May 1942, and from June 1943 to June 1946 it averaged 2.7%. But the price rises had only been put off. On the second tab the index is 31.0% above its level of June 1946 by August 1948, and that is where it stopped. It was a step in the price level, taken in about two years, and no spiral followed.

## Prices Rose 73% From 1939 to 1948 and Money per Unit of Output 76%

The war was paid for largely with borrowed and newly created money. Between 1939 and 1945 the money supply, measured as M2 (cash, current accounts and savings deposits), became 2.6 times as large, while output became 1.9 times as large. To see what that means for prices I divide money by real GDP, which gives the amount of money for every unit of goods and services produced. Money per unit of output against consumer prices, with 1939 at 100:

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

**In 1948 money per unit of output was 76% above 1939 and consumer prices were 73% above it.** In between they were far apart. In 1946 money per unit of output was already 69% above 1939, partly because output fell 11.6% when military production stopped, and prices were only 40% higher. Households held the difference as bank deposits and war bonds, since rationing and ceilings left little to spend it on.

So the inflation of 1946 to 1948 brought prices to where the amount of money put them, and it took no new money to do that. On the third tab the money supply grows 18.6% in 1945, 5.5% in 1947 and 1.5% in 1948, the year in which prices peaked. That the one explains the other is my reading. The data shows two series that meet again after nine years, and a ratio like this assumes that people want to hold as much money against their spending as they did before the war.

## The Budget Reached a Surplus of 4.3% of GDP and the Bond Yield Stayed Below 2.5%

Money stopped growing because of the budget, and interest rates did little. From 1942 the Federal Reserve had kept the yield on the longest Treasury bonds at or below 2.5%, by buying whatever the market did not want at that price, and it kept doing so until March 1951. The federal budget balance, with the bond yield against inflation on the second tab:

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

**The federal budget went from a deficit of 20.9% of GDP in 1945 to a surplus of 4.3% in 1948.** There was already a surplus of 1.6% in 1947. A government that takes in more than it spends takes money out of the economy, and the Treasury used the surpluses to pay off debt that the banks held. That is how money growth of 18.6% a year became 1.5%.

The second tab shows what the cap meant for a bondholder. From June 1946 to June 1949 the yield stayed between 2.22% and 2.44%. The real yield, which is the yield minus the inflation of the past twelve months, was below zero in 31 of those 37 months and reached minus 17.4% in March 1947.

Somebody who held a long Treasury bond from June 1946 to August 1948 received about 5% in interest while prices rose 31.0%, and lost about a fifth of the purchasing power. Raising the policy rate, which is what central banks did in [the inflation shock that five economies met with five different policy responses](/articles/macroeconomic-indicators-finance-toolkit), was not possible as long as the cap stood.

The inflation ended in a mild recession. Real GDP fell 0.6% in 1949, the budget surplus shrank to 0.2% of GDP, and in July 1949 prices were 2.9% lower than a year earlier.

## Real Share Prices Fell 42.2% While Real Earnings More Than Doubled

Shares are often described as protection against inflation, because companies can raise their prices and their earnings rise along. The earnings did exactly that here, and it did not help the shareholder. A share price is the earnings per share times what investors pay for one dollar of earnings, the price to earnings ratio. Real share prices and real earnings of the S&P Composite with May 1946 at 100, and the ratio on the second tab:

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

**Between May 1946 and June 1949 share prices fell 42.2% after inflation, while earnings per share after inflation rose 116%.** Without the correction for inflation the index fell 25.3%. Much of it came at once: the monthly average of September 1946 was 14.7% below that of August.

The whole fall, and more, came from the valuation. The price to earnings ratio went from 21.7 in May 1946 to 5.8 in June 1949, its lowest value since January 1918, against an average of 13.8 from 1871 to 1945. Part of that is arithmetic, because earnings in the spring of 1946 were low after the switch from war production to civilian goods, which made the ratio high.

The rest is investors who paid less for every dollar of earnings, perhaps because they expected the profits of the boom to fall back as they had after the First World War. The data can't say what they expected. It does show that the real share price had not returned to its level of May 1946 by December 1953.

## Then and Now: After June 1950 Inflation Peaked at 9.4% and Shares Rose

Four years after the first burst came a second one. North Korea invaded the South on 25 June 1950, households and companies that remembered the shortages bought ahead, and inflation went from minus 0.4% in June 1950 to 9.4% in February 1951. The two episodes by months since their start, with the price level on the second tab and real share prices on the third:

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

**In the three years after June 1950 consumer prices rose 12.6%, against 27.8% in the three years after June 1946.** Inflation was above 9% in four months, and by December 1952 it was 0.8%.

The differences fit what the earlier episode showed. There was no stock of unspent money this time. In 1950 money per unit of output was 67% above 1939 and consumer prices 73%, so prices had nothing to catch up with. The budget had a surplus of 1.8% of GDP in 1951. The government also froze prices and wages on 26 January 1951, and from March 1951 the Federal Reserve let the bond yield rise, to 2.67% in December 1951 and 3.11% in June 1953.

Shares went the other way as well. They started at a price to earnings ratio of 7.4, where it had been 22.1 in June 1946, and after three years the real share price was 13.5% higher, against 41.2% lower the first time.

For anyone who looks at a burst of inflation, the two episodes point to the same few series. The money supply against output and prices says how far prices could go, the budget balance says whether the money keeps growing, and the valuation at which shares enter the episode says more about what they do next than the inflation rate. The bond yield said little in 1946, because the Federal Reserve set it, and that holds for any period in which a central bank caps yields.


### Data and method

**Source:** Robert Shiller's "[U.S. Stock Markets 1871-Present and CAPE Ratio](https://shillerdata.com/){:target="_blank"}", monthly, January 1941 to December 1953: the consumer price index, the long interest rate, and the price, earnings and price to earnings ratio of the S&P Composite, with the months back to 1871 for the comparisons with earlier years. The [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly, 1939 to 1953: the M2 money supply, real GDP, the consumer price index and the central government budget balance of the United States.

**How the series is built:** Shiller's consumer price index is the index of the US Bureau of Labor Statistics. His share price is the monthly average of daily closing prices, earnings are those of the past twelve months interpolated from quarterly values, and the long interest rate is a yield on long-term US government bonds, interpolated from yearly values before 1953. The budget balance is that of the federal government, revenue minus spending with interest included.

**What I did to it:** inflation is the change in the consumer price index on the same month a year earlier, and the real yield is the bond yield minus that inflation. Money per unit of output is M2 divided by GDP at constant prices, shown with 1939 at 100. For the bondholder I added up one twelfth of the yield for each of the 26 months from July 1946 to August 1948 and divided by the rise in prices, which leaves out any change in the price of the bond. Share prices and earnings after inflation are Shiller's own real series, and I took May 1946 as the base because it is the month with the highest share price of that year.

**Limits:** the wartime price index measured official prices, so goods sold above the ceiling, lower quality at the same price and empty shelves are not in it, and part of the rise of 1946 is the index catching up. The index has one decimal in these years, which makes single months jumpy. Real GDP of the war years depends on how military goods are valued. Dividing money by output assumes that people hold as much money against their spending as before, and it shows that two series moved together and not why. Monthly average share prices hide the daily highs and lows. The dates of the price controls, the yield cap and the Korean War are from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Hugh Rockoff, "[Drastic Measures: A History of Wage and Price Controls in the United States](https://doi.org/10.1017/CBO9780511600999){:target="_blank"}" (Cambridge University Press, 1984), with two chapters on the controls of the Second World War and one on the Korean War. Milton Friedman and Anna Schwartz, "[World War II Inflation, September 1939-August 1948](https://econpapers.repec.org/RePEc:nbr:nberch:11389){:target="_blank"}", a chapter of "A Monetary History of the United States, 1867-1960" (Princeton University Press for the NBER, 1963), on money and prices in these years. Jessie Romero, "[The Treasury-Fed Accord](https://www.federalreservehistory.org/essays/treasury-fed-accord){:target="_blank"}" (Federal Reserve History, 2013), on the cap on bond yields and how it ended in March 1951.

{% include ft-charts-script.html %}

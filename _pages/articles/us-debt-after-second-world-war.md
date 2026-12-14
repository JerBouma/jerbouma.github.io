---
title: "The US Never Paid Off Its Second World War Debt"
seo_title: "How Did the US Pay Off Its WW2 Debt? 110.7% to 27.5% of GDP"
date: 2027-08-17 15:00:00 +0200
last_modified_at: 2027-08-17
permalink: /articles/us-debt-after-second-world-war
excerpt: "The federal debt of the United States fell from 110.7% of GDP in 1946 to 27.5% in 1974. In dollars it grew by 69% over those 28 years, while the economy became 6.8 times as large, almost half of that through higher prices."
description: "The US never paid off its WW2 debt. It fell from 110.7% of GDP in 1946 to 27.5% in 1974 while growing 69% in dollars, through growth and inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The war left the United States with a federal debt larger than its yearly output. A generation later the debt was a quarter of that size against the economy, and not a dollar of it had been repaid on balance."
key_points:
  - "The federal debt of the United States fell from 110.7% of GDP in 1946 to 27.5% in 1974, while the debt in dollars grew by 69%."
  - "Nominal GDP became 6.8 times as large between 1946 and 1974: output grew 2.7 times and prices 2.5 times. With the same debt and no inflation, the ratio would have been 68% in 1974."
  - "From 1946 to 1974 the real bond yield was below zero in only 78 of 348 months, and 41 of those fell before April 1951, when the cap on yields ended. In those first five years the ratio lost 42.5 of its 83.2 percentage points."
cover:
  image: /assets/images/articles/us-debt-after-second-world-war/cover.jpg
  alt: "A black and white photograph of a long factory hall seen from above, with a row of B-24 bombers side by side on the assembly line, stacks of wooden crates along the wall and a few workers on the floor."
  credit: "Howard R. Hollem, assembly line of B-24E bombers at Ford's Willow Run plant, Michigan, about February 1943, Office of War Information, US National Archives, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Looking_up_one_of_the_assembly_lines_at_Ford%27s_big_Willow_Run_plant,_where_B-24E_(Liberator)_bombers_are_being_made..._-_NARA_-_196389.jpg"
  position: "50% 50%"
  creator: "Howard R. Hollem"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1946 the federal debt of the United States stood at 110.7% of GDP. In 1941, the year the country entered the Second World War, it had been 34.3%.

How did the US pay off its Second World War debt? In fact it never did, as by 1974 the debt was 27.5% of GDP while in dollars it was 69% higher than in 1946. The ratio fell because the economy became 6.8 times as large in dollars, a little over half of that through more output and the rest through higher prices. A government can shrink a debt by repaying it, by growing faster than it or by letting inflation reduce its value, and here the last two did all of the work. I follow the debt, the budget and the economy with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} from 1940 to 1980, and the bond yield and inflation per month with [Robert Shiller's US market data](https://shillerdata.com/){:target="_blank"}.

## The Debt Fell From 110.7% of GDP in 1946 to 27.5% in 1974

The war was paid for mostly with borrowed money. The federal budget ran a deficit of 20.3% of GDP on average from 1942 to 1945, and the debt went from $44 billion in 1941 to $252 billion in 1946. The share of GDP, on the second tab the debt in dollars and on the third the share up to 2025:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2025-12-31")

debt_to_gdp = economics.get_government_debt_to_gdp_ratio(countries="United States", level="central")
debt = economics.get_government_debt(countries="United States", level="central")
balance = economics.get_government_deficit_to_gdp_ratio(countries="United States", level="central")

debt_to_gdp = debt_to_gdp["United States"]

# the first two tabs
first_tabs = debt_to_gdp.loc["1940":"1980"]
peak_year, low_year = first_tabs.idxmax(), first_tabs.loc["1946":].idxmin()

# the debt is in millions of dollars
debt_in_dollars = debt["United States"].loc["1940":"1980"] * 1e6

war_deficit = balance["United States"].loc["1942":"1945"].mean()
```
{% endcapture %}
{% include ft-chart.html id="wd-debt" src="/assets/data/article-charts.json" label="Federal debt of the United States as a share of GDP and in dollars, 1940 to 1980, and the share of GDP up to 2025" code=code_debt mcp="What was the central government debt of the United States as a share of GDP in each year from 1940 to 2025 according to the Global Macro Database, in which year was it highest, and how large was the debt in dollars in 1946 and in 1974?" %}

**The ratio peaked at 110.7% in 1946 and reached its lowest point, 27.5%, in 1974.** That fall of 83.2 percentage points in 28 years didn't come evenly, as by 1951 the ratio was already 68.2%, so more than half of it took five years and the rest took 23.

On the second tab the debt in dollars hardly comes down. It fell a little after the war, to $231 billion in 1949, which is 8.3% below 1946. After that it grew again, and in 1974 it was $425 billion.

The third tab shows that the low of 1974 did not last. From 39.1% in 2001 the ratio rose to 61.8% in 2010, after the financial crisis, and to 104.7% in 2021, after the pandemic, and in 2025 it was 103.3%, not far below where it stood in 1946.

## The Debt Grew 69% and the Economy Became 6.8 Times as Large

A ratio can fall while the debt grows, as long as GDP grows faster. Nominal GDP is output times prices, so the fall can be split exactly into what the debt, output and prices each did. Debt and nominal GDP with 1946 at 100, with output and prices on the second tab and the budget balance on the third:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="1974-12-31")

data = pd.DataFrame(
    {
        "Debt": economics.get_government_debt(countries="United States", level="central")["United States"],
        "Nominal GDP": economics.get_gross_domestic_product(countries="United States")["United States"],
        "Real GDP": economics.get_gross_domestic_product(countries="United States", inflation_adjusted=True)["United States"],
        "Deflator": economics.get_gross_domestic_product_deflator(countries="United States")["United States"],
    }
).astype(float)
data.index = data.index.astype(str)

change = data.loc["1974"] / data.loc["1946"]
yearly_growth = change ** (1 / 28) - 1

# the share of the fall in the debt ratio that came from output, prices and the debt itself, in logs
fall = np.log(change["Nominal GDP"]) - np.log(change["Debt"])
shares = np.log(change[["Real GDP", "Deflator"]]) / fall
share_debt = -np.log(change["Debt"]) / fall

# the debt ratio of 1974 with the same debt and no rise in prices after 1946
without_inflation = data["Debt"].loc["1974"] / (data["Nominal GDP"].loc["1946"] * change["Real GDP"])

# the same split for the first five years
first_years = data.loc["1951"] / data.loc["1946"]

# as an index with 1946 at 100
index = (data / data.loc["1946"] * 100).loc["1946":"1974"]

balance = economics.get_government_deficit_to_gdp_ratio(countries="United States", level="central")["United States"]
after_war = balance.loc["1947":"1974"]
average_balance, surplus_years = after_war.mean(), (after_war > 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="wd-growth" src="/assets/data/article-charts.json" label="Federal debt, nominal GDP, real GDP, the GDP deflator and the federal budget balance of the United States, 1946 to 1974" code=code_growth mcp="Using the Global Macro Database, how did the central government debt, nominal GDP, real GDP and the GDP deflator of the United States change from 1946 to 1974, each as an index with 1946 at 100, and what was the central government budget balance as a share of GDP in each of those years?" %}

**Between 1946 and 1974 the debt grew 69% and nominal GDP became 6.8 times as large.**

Output at constant prices grew 2.7 times, which is 3.7% a year, and the price level 2.5 times, or 3.3% a year.

In logarithms, where the parts add up, output accounts for 73% of the fall in the ratio and prices for 65%, and the growth of the debt took 38% back, so inflation was almost as large a part of the story as growth. With the debt as it was and no rise in prices after 1946, the ratio would have been 68% in 1974 and not 27.5%.

None of this works if the debt grows as fast as the economy, and here the budget kept the growth of the debt to 1.9% a year against 7.1% for the economy. The deficits stopped when the war did. There were surpluses of 1.6% of GDP in 1947 and 4.3% in 1948, and from 1947 to 1974 the balance averaged a deficit of 0.4% of GDP, interest included, with a surplus in 8 of the 28 years.

## Bond Yields Stayed Near 2.5% While Prices Rose 19.7% in a Year

The fall was fastest right after the war, and that is where inflation did most. From 1942 the Federal Reserve had kept the yield on the longest Treasury bonds at or below 2.5%, by buying whatever the market did not want at that price. The cap stayed after the war, while the wartime price controls ended in the summer of 1946. The bond yield and consumer price inflation per month:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1980-12-31")

data = economics.get_shiller_stock_market_data()
data = data[["Long Interest Rate", "Consumer Price Index"]].astype(float)
data.index = data.index.astype(str)
data.columns = ["Yield", "Consumer prices"]

# inflation is the change in consumer prices on the same month a year earlier
data["Inflation"] = data["Consumer prices"] / data["Consumer prices"].shift(12) - 1

capped = data.loc["1946-01":"1951-03"]
yield_range = capped["Yield"].min(), capped["Yield"].max()
highest_inflation = capped["Inflation"].idxmax(), capped["Inflation"].max()
price_rise = capped["Consumer prices"].iloc[-1] / capped["Consumer prices"].iloc[0] - 1

data = data.loc["1940-01":"1980-12"]
```
{% endcapture %}
{% include ft-chart.html id="wd-yields" src="/assets/data/article-charts.json" label="Long-term government bond yield and consumer price inflation in the United States, monthly, 1940 to 1980" code=code_yields mcp="What were the long interest rate and the year-over-year change in the consumer price index in Robert Shiller's US stock market data in each month from January 1946 to March 1951, and in which month was inflation highest?" %}

**From January 1946 to March 1951 the bond yield stayed between 2.19% and 2.59%, and inflation reached 19.7% in March 1947.**

Consumer prices rose 41.8% over those five years. Somebody who held a Treasury bond through them was paid about 2.3% a year on money that lost far more than that.

For the Treasury it worked the other way. Between 1946 and 1951 the debt ratio fell 42.5 percentage points, and in logarithms prices account for 49% of that, output for 38% and repayment for 13%.

The arrangement ended over the Korean War. Inflation came back in late 1950, the Federal Reserve no longer wanted to print money to hold the yield down, and on 4 March 1951 the Treasury and the Federal Reserve announced an agreement, known as the Accord, that set the central bank free to let yields rise.

## The Real Yield Was Below Zero in 78 of 348 Months

Not all of the debt was inflated away behind capped yields, as the real yield, which is the bond yield minus the inflation of the twelve months before, was positive for most of the period. The real yield per month, and on the second tab the yield against the growth of nominal GDP:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1980-12-31")

data = economics.get_shiller_stock_market_data()
data = data[["Long Interest Rate", "Consumer Price Index"]].astype(float)
data.index = data.index.astype(str)
data.columns = ["Yield", "Consumer prices"]
data["Inflation"] = data["Consumer prices"] / data["Consumer prices"].shift(12) - 1
data["Real yield"] = data["Yield"] - data["Inflation"]

periods = {"1946 to 1974": ("1946-01", "1974-12"), "Capped": ("1946-01", "1951-03"), "After the Accord": ("1951-04", "1965-12")}
for name, (start, end) in periods.items():
    part = data.loc[start:end]
    print(name, len(part), (part["Real yield"] < 0).sum(), part["Real yield"].mean(), part["Yield"].mean())

# the yearly average yield against the growth of nominal GDP
gdp = economics.get_gross_domestic_product(countries="United States")["United States"].astype(float)
gdp.index = gdp.index.astype(str)
gdp_growth = gdp.pct_change().loc["1947":"1974"]
average_yield = data["Yield"].groupby(data.index.str[:4]).mean().loc["1947":"1974"]

real_yield = data["Real yield"].loc["1940-01":"1980-12"]
```
{% endcapture %}
{% include ft-chart.html id="wd-real" src="/assets/data/article-charts.json" label="Long-term government bond yield minus inflation in the United States, monthly, 1940 to 1980, and the yield against nominal GDP growth, 1947 to 1974" code=code_real mcp="Using Robert Shiller's US stock market data, what was the long interest rate minus the year-over-year change in the consumer price index in each month from January 1946 to December 1974, and in how many of those months was it below zero?" %}

**From January 1946 to December 1974 the real yield was below zero in 78 of the 348 months, and 41 of those fell before April 1951.**

While the yield was capped the real yield averaged -4.0%. From April 1951 to the end of 1965 it averaged 1.8%, and the debt ratio fell another 27.9 percentage points in those years, to 40.3%.

After 1951 it was the distance between the yield and growth that carried the ratio down. The bond yield averaged 4.2% over the 28 years and nominal GDP grew 7.1% a year. A debt that costs less than the economy grows shrinks against GDP even when the interest is borrowed, and the budget did better than that.

Yields were not entirely free after the Accord either. The Federal Reserve capped the interest that banks could pay on deposits, which left savers few alternatives to low-yielding government paper. I can't measure that with this data. The real yield went below zero again in 1974, when inflation reached 12.3% in December, and that is the year the ratio stopped falling.

## Then and Now: From 1993 to 2001 the Ratio Fell With a Real Yield of 3.4%

The same series has a second, smaller decline. In 1993 the federal debt was 57.4% of GDP, its highest value since 1955, and by 2001 it was 39.1%. The two declines by years since the peak, with debt, output and prices after 1993 on the second tab and the real yield on the third:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2001-12-31")

data = pd.DataFrame(
    {
        "Debt to GDP": economics.get_government_debt_to_gdp_ratio(countries="United States", level="central")["United States"],
        "Debt": economics.get_government_debt(countries="United States", level="central")["United States"],
        "Balance": economics.get_government_deficit_to_gdp_ratio(countries="United States", level="central")["United States"],
        "Nominal GDP": economics.get_gross_domestic_product(countries="United States")["United States"],
        "Real GDP": economics.get_gross_domestic_product(countries="United States", inflation_adjusted=True)["United States"],
        "Deflator": economics.get_gross_domestic_product_deflator(countries="United States")["United States"],
    }
).astype(float)
data.index = data.index.astype(str)

# the debt ratio by years since each peak
after_1946 = data["Debt to GDP"].loc["1946":"1974"].reset_index(drop=True)
after_1993 = data["Debt to GDP"].loc["1993":"2001"].reset_index(drop=True)

change = data.loc["2001"] / data.loc["1993"]
yearly_growth = change ** (1 / 8) - 1
surplus_years = (data["Balance"].loc["1994":"2001"] > 0).sum()

# as an index with 1993 at 100
index = data[["Debt", "Real GDP", "Deflator"]]
index = (index / index.loc["1993"] * 100).loc["1993":"2001"]

shiller = economics.get_shiller_stock_market_data()
shiller = shiller[["Long Interest Rate", "Consumer Price Index"]].astype(float)
shiller.index = shiller.index.astype(str)
inflation = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].shift(12) - 1
real_yield = (shiller["Long Interest Rate"] - inflation).loc["1993-01":"2001-12"]
average_yield = shiller["Long Interest Rate"].loc["1993-01":"2001-12"].mean()
```
{% endcapture %}
{% include ft-chart.html id="wd-then-now" src="/assets/data/article-charts.json" label="Federal debt of the United States as a share of GDP after 1946 and after 1993, with debt, real GDP, the GDP deflator and the real bond yield from 1993 to 2001" code=code_then_now mcp="Using the Global Macro Database, how did the central government debt of the United States as a share of GDP change from 1993 to 2001 compared with 1946 to 1954, and how did the debt in dollars, real GDP and the GDP deflator change from 1993 to 2001?" %}

**Between 1993 and 2001 the ratio fell 18.3 percentage points while the real yield averaged 3.4% and was never below 1.4%.**

The debt in dollars grew 5.0% in those eight years. Real GDP grew 3.6% a year and prices 1.9%, so inflation did little, and the budget did what it had done in 1947 and 1948: it was in surplus in each of the five years from 1997 to 2001.

Eight years after each peak, the ratio stood at 59% of its starting value in 1954 and at 68% in 2001. The first eight years after the war were faster because of inflation, and the bondholders of the 1990s were paid in full where those of the 1940s were not. This time the bond yield, at 6.0% on average, was above the 5.6% a year at which the economy grew, so growth alone would not have lowered the ratio, and the fall lasted only as long as the surpluses did.

For anyone who looks at a highly indebted government, the yield on the debt against the growth of nominal GDP, the budget balance and inflation against the yield say more than the ratio itself. After 1946 all three pointed the same way for most of 28 years. It also took a debt in the country's own currency at fixed rates, because inflation does nothing for a government whose debt follows the dollar, as [Mexico's dollar-linked bills showed in the Tequila crisis of 1994](/articles/tequila-crisis-1994). And it took a central bank that held yields down in the years when inflation was highest. That the cap is why the first five years went so fast is my reading, because the data shows the timing and not the cause.


### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly, 1940 to 1980 and 1993 to 2001, with the debt ratio up to 2025: central government debt, the central government budget balance, nominal and real GDP and the GDP deflator of the United States. Robert Shiller's "[U.S. Stock Markets 1871-Present and CAPE Ratio](https://shillerdata.com/){:target="_blank"}", monthly, January 1939 to December 2001: the long interest rate and the consumer price index.

**How the series is built:** the debt is that of the central government, the federal government without states and municipalities, at the end of the year and divided by the nominal GDP of that year. The budget balance is revenue minus spending, interest included. Shiller's long interest rate is a yield on long-term US government bonds, interpolated from yearly values before 1953 and the 10-year Treasury yield after that.

**What I did to it:** I took 1946 as the starting point because it is the year with the highest debt ratio, and 1974 as the end because it is the lowest after it. The debt comes in millions of dollars and is shown in dollars. The split between output, prices and the debt is in logarithms, where the three add up exactly. Inflation is the change in the consumer price index on the same month a year earlier, and the real yield is the bond yield minus that inflation. Yearly rates are compound rates between the first and the last year.

**Limits:** the database's central government debt differs from the debt held by the public in the US budget documents, which was 106% of GDP in 1946, because it counts the debt differently. The path is the same. The real yield here looks back at the inflation of the past year and is not the return of a bondholder, who also gained or lost on the price of the bond. The federal debt had many maturities, and a single long-term yield stands in for all of them. The dates of the yield cap, the end of price controls and the Accord are from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** George Hall and Thomas Sargent, "[Interest Rate Risk and Other Determinants of Post-WWII US Government Debt/GDP Dynamics](https://www.aeaweb.org/articles?id=10.1257/mac.3.3.192){:target="_blank"}" (American Economic Journal: Macroeconomics, 2011), which attributes the changes in the ratio to inflation, growth and the returns on debt of different maturities. Carmen Reinhart and Belen Sbrancia, "[The Liquidation of Government Debt](https://ideas.repec.org/p/nbr/nberwo/16893.html){:target="_blank"}" (NBER Working Paper 16893, 2011), on how capped interest rates and inflation reduced government debts after 1945. Julien Acalin and Laurence Ball, "[Did the U.S. Really Grow Out of Its World War II Debt?](https://ideas.repec.org/p/nbr/nberwo/31577.html){:target="_blank"}" (NBER Working Paper 31577, 2023).

{% include ft-charts-script.html %}

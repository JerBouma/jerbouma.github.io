---
title: "The US Never Paid Off Its Second World War Debt"
seo_title: "How Did the US Pay Off Its WW2 Debt? 110.7% to 27.5% of GDP"
date: 2028-05-02 15:00:00 +0200
last_modified_at: 2027-08-17
permalink: /articles/us-debt-after-second-world-war
excerpt: "The Second World War left the US owing more than a year's output. Thirty years later that burden had shrunk to a quarter, and the debt had not been paid back."
description: "The US never paid off its WW2 debt. It fell from 110.7% of GDP in 1946 to 27.5% in 1974 while growing 69% in dollars, through growth and inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1945 the United States came out of the war as the largest economy in the world, and with a debt to match. What happened to that debt over the next thirty years says a lot about what a government can do with one."
cover:
  image: /assets/images/articles/us-debt-after-second-world-war/cover.jpg
  alt: "A black and white photograph of a long factory hall seen from above, with a row of B-24 bombers side by side on the assembly line, stacks of wooden crates along the wall and a few workers on the floor."
  credit: "Howard R. Hollem, assembly line of B-24E bombers at Ford's Willow Run plant, Michigan, about February 1943, Office of War Information, US National Archives, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Looking_up_one_of_the_assembly_lines_at_Ford%27s_big_Willow_Run_plant,_where_B-24E_(Liberator)_bombers_are_being_made..._-_NARA_-_196389.jpg"
  position: "50% 50%"
  creator: "Howard R. Hollem"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

By the end of the Second World War the United States had spent four years building weapons on a huge scale, like the B-24 bombers on the assembly line at Ford's Willow Run plant in Michigan. Much of it was paid for with borrowed money. The Treasury sold war bonds in small amounts to tens of millions of families, next to the large sums it borrowed from banks and other investors.[^bonds]

How do you carry a debt of that size once the fighting stops? The usual answers are to repay it, to grow faster than it or to let inflation shrink what it is worth, and the United States did not use them in equal measure. This is the story of the thirty years after the war, told with the Global Macro Database for the debt and the economy and with Robert Shiller's monthly data for bond yields and prices.

## Four Years of War on Credit

The debt was already large when the Japanese attack on Pearl Harbor brought the United States into the war late in 1941, after a decade of depression. From 1942 to 1945 the government spent far more than it collected in taxes, with deficits that averaged about a fifth of everything the country produced. The debt kept rising until the year after the war ended:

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
**By 1946 the government owed more than the whole country produced in a year.**

That was the high point. In the years that followed the burden came down steadily, to little more than a quarter of a year's output by 1974, its lowest point. What makes this odd is that the debt was never paid off. In dollars it fell a little in the first years after the war, then grew again in most of the years that followed, and by 1974 it was well above its 1946 level.

## Peace Brought Growth and Rising Prices

The end of the war could have gone badly. Factories that had made bombers had to make something else, and millions of soldiers came home looking for work. For a few years output barely grew, but from 1950 the economy took off and kept growing through the 1950s and 1960s. Washington also stopped borrowing almost at once: the budget was in surplus in 1947 and 1948, and for the next quarter of a century it stayed close to balance on average. So the debt grew slowly, and the economy in dollars grew far faster:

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
**Between 1946 and 1974 the debt grew by about two-thirds, while the economy in dollars became almost seven times as large.**

A little more than half of that growth in the economy came from producing more, and the rest from higher prices. Inflation is easy to overlook in a story of growth, but here it did almost as much to shrink the burden as growth did. Rising prices raise the size of the economy in dollars, while a debt that was borrowed in the dollars of 1946 stays the same.

## Bondholders Were Repaid in Cheaper Dollars

Much of that inflation came in a rush right after the war. In 1942, at the Treasury's request, the Federal Reserve had committed itself to keeping the government's borrowing cheap. By buying bonds whenever needed, it kept the yield on the longest Treasury bonds at or below 2.5%.[^accord] President Truman and his Treasury secretary, John Snyder, were strong supporters of that low rate and wanted it to continue after the war. Then the wartime price controls were lifted in 1946, and prices jumped while the yield stayed where it was:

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
**In the spring of 1947 prices were about a fifth higher than a year before, and a long government bond still paid less than 2.5%.**

For a family that had bought bonds during the war this was a quiet loss. The interest came in on time, but every dollar of it, and every dollar paid back, bought less than the dollar that had been lent. For the Treasury it worked the other way, and the debt fell faster against the economy in these first five years than at any time after. Carmen Reinhart and Belen Sbrancia, who studied this period in many countries, call this the liquidation of government debt.[^liquidation] Interest rates are held below inflation, and savers end up paying down what the state owes.

## The Korean War Ended the Arrangement

The cap lasted until the next war. The United States entered the Korean War in June 1950, prices started to rise quickly again, and the Federal Reserve feared that holding yields down would mean creating money and even more inflation. On 4 March 1951 the Treasury and the Federal Reserve announced that they had reached an agreement, known as the Accord, after which the bond market was left to set its own price. The real yield is the bond yield minus the inflation of the year before, a simple way to see whether the interest kept up with prices. Under the cap, interest fell far behind prices, and after the Accord it mostly stayed ahead:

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
**The economy grew faster than the debt cost, so the debt kept shrinking even without the cap.**

Over the whole period the bond yield averaged about 4% and the economy in dollars grew about 7% a year. Even a government that borrowed to pay all of its interest would have seen its debt shrink against GDP, and the budget did better than that. Savers did not have many other places to go either. Until the 1980s the Federal Reserve also capped the interest that banks could pay on deposits,[^regq] which may have helped keep government bonds in demand at low yields, although I can't measure that with this data.

The long decline ended in 1974. A year earlier the Arab oil embargo had made crude oil four times as expensive,[^oil] and in 1974 inflation reached double digits and the real yield went below zero again.

## Then and Now: In the 1990s the Budget Did the Work

The same data holds a second, smaller decline. By 1993, after the large deficits of the 1980s and a recession at the start of the 1990s, the federal debt was more than half of GDP again, its highest level since the mid-1950s. Over the next eight years it came down to under two-fifths. Next to the years after 1946, that decline started lower and went more slowly:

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
**This time the yield stayed well above inflation, and the economy grew no faster than the debt cost.**

Growth and inflation could therefore do little more than keep up with the interest, and the decline rested on the budget. In the boom of the late 1990s the government took in more than it spent for several years in a row, and when the surpluses ended, so did the decline.

The debt climbed back after the financial crisis of 2008 and again after the pandemic, and at the end of 2025 the federal debt stood at about 103% of GDP, close to where it was in 1946.

For anyone who looks at a highly indebted government, three things say more than the debt ratio itself: whether the economy grows faster than the interest rate on the debt, whether the budget is in balance and whether inflation runs above that interest rate. After 1946 growth and the budget helped for most of three decades, while inflation ran above the interest rate mainly in the first years. It also took a debt in the country's own currency, because inflation does nothing for a government whose debt follows the dollar, as [Mexico found with its dollar-linked bills in the Tequila crisis of 1994](/articles/tequila-crisis-1994). My reading is that the cap on yields is why the first five years went so fast, but the data shows only the timing and not the cause.

[^bonds]: [TreasuryDirect, The Volunteer Program and Series E Savings Bonds](https://www.treasurydirect.gov/research-center/history-of-savings-bond/volunteer-program/){:target="_blank"}
[^accord]: [Federal Reserve History, The Treasury-Fed Accord](https://www.federalreservehistory.org/essays/treasury-fed-accord){:target="_blank"}
[^liquidation]: [Carmen Reinhart and Belen Sbrancia, The Liquidation of Government Debt, NBER Working Paper 16893](https://ideas.repec.org/p/nbr/nberwo/16893.html){:target="_blank"}
[^regq]: [Federal Reserve History, Interest Rate Controls (Regulation Q)](https://www.federalreservehistory.org/essays/regulation-q){:target="_blank"}
[^oil]: [Federal Reserve History, The Great Inflation](https://www.federalreservehistory.org/essays/great-inflation){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly, 1940 to 1980 and 1993 to 2001, with the debt ratio up to 2025: central government debt, the central government budget balance, nominal and real GDP and the GDP deflator of the United States. Robert Shiller's "[U.S. Stock Markets 1871-Present and CAPE Ratio](https://shillerdata.com/){:target="_blank"}", monthly, January 1939 to December 2001: the long interest rate and the consumer price index.

**How the series is built:** the debt is that of the central government, the federal government without states and municipalities, at the end of the year and divided by the nominal GDP of that year. The budget balance is revenue minus spending, interest included. Shiller's long interest rate is a yield on long-term US government bonds, interpolated from yearly values before 1953 and the 10-year Treasury yield after that.

**What I did to it:** I took 1946 as the starting point because it is the year with the highest debt ratio, and 1974 as the end because it is the lowest after it. The debt comes in millions of dollars and is shown in dollars. The split between output, prices and the debt is in logarithms, where the three add up exactly. Inflation is the change in the consumer price index on the same month a year earlier, and the real yield is the bond yield minus that inflation. Yearly rates are compound rates between the first and the last year.

**Limits:** the database's central government debt differs from the debt held by the public in the US budget documents, which was 106% of GDP in 1946, because it counts the debt differently. The path is the same. The real yield here looks back at the inflation of the past year and is not the return of a bondholder, who also gained or lost on the price of the bond. The federal debt had many maturities, and a single long-term yield stands in for all of them. The dates of the yield cap, the end of price controls and the Accord are from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** George Hall and Thomas Sargent, "[Interest Rate Risk and Other Determinants of Post-WWII US Government Debt/GDP Dynamics](https://www.aeaweb.org/articles?id=10.1257/mac.3.3.192){:target="_blank"}" (American Economic Journal: Macroeconomics, 2011), which attributes the changes in the ratio to inflation, growth and the returns on debt of different maturities. Carmen Reinhart and Belen Sbrancia, "[The Liquidation of Government Debt](https://ideas.repec.org/p/nbr/nberwo/16893.html){:target="_blank"}" (NBER Working Paper 16893, 2011), on how capped interest rates and inflation reduced government debts after 1945. Julien Acalin and Laurence Ball, "[Did the U.S. Really Grow Out of Its World War II Debt?](https://ideas.repec.org/p/nbr/nberwo/31577.html){:target="_blank"}" (NBER Working Paper 31577, 2023).

{% include ft-charts-script.html %}

---
title: "The Great Moderation: US Growth Swings More Than Halved"
seo_title: "The Great Moderation in Economics: 1984 to 2007 in Data"
date: 2028-07-18 15:00:00 +0200
last_modified_at: 2028-07-18
permalink: /articles/great-moderation
excerpt: "From 1950 to 1983 US output moved by more than 1.5% in a quarter 50 times, and from 1984 to 2007 only 10 times. The standard deviation of quarterly growth fell from 1.2% to 0.5%, recessions went from 19% of the months to 6%, and household debt doubled to 98% of GDP."
description: "The Great Moderation in economics: the standard deviation of US quarterly GDP growth fell from 1.2% to 0.5% after 1984, and recessions from 19% of months to 6%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For 24 years the American economy grew with smaller swings and fewer recessions than before, and so did inflation. Share prices never joined in, and households used the calm to borrow."
key_points:
  - "The standard deviation of US quarterly GDP growth fell from 1.2% over 1950 to 1983 to 0.5% over 1984 to 2007, and the months spent in recession from 19% to 6%."
  - "Inflation swung less than a third as much: its standard deviation went from 3.6 percentage points to 1.1, and the United Kingdom, Canada, Australia and Japan show smaller swings in output as well."
  - "Share prices moved 3.3% a month in both periods and household debt rose from 48% to 98% of GDP, and in 2020 output fell 7.9% in one quarter after the calmest ten years of the series."
cover:
  image: /assets/images/articles/great-moderation/cover.jpg
  alt: "Alan Greenspan, chin resting on his hand, and Lawrence Summers, fingers at his lips, sit side by side at a table with microphones and listen."
  credit: "Federal Reserve chairman Alan Greenspan and Treasury Secretary Lawrence Summers, 21 June 2000, US Department of the Treasury, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lawrence_Summers_and_Alan_Greenspan.jpg"
  position: "50% 35%"
  creator: "US Department of the Treasury"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between 1950 and 1983 the output of the United States rose or fell by more than 1.5% in a single quarter 50 times. In the 24 years from 1984 to 2007 that happened 10 times, and the standard deviation of quarterly growth dropped from 1.2% to 0.5%.

What was the Great Moderation in economics? It is the name for this drop in the swings of output and inflation, which starts around 1984 in the United States and shows up in the United Kingdom, Canada and Australia in the same years. Recessions went from 19% of the months to 6%, and inflation swung less than a third as much as before. A calmer economy changes what lenders, borrowers and investors consider safe, which is why it matters beyond the statistics: household debt doubled as a share of GDP while it lasted. I follow the period with the OECD's quarterly national accounts from 1947 to 2024, its monthly consumer prices, the recession dates of the National Bureau of Economic Research, Robert Shiller's share prices and the credit statistics of the Bank for International Settlements.

## Quarterly Growth Swung Less Than Half as Much After 1984

The economy grew about as fast in these years as before, but far more evenly. The standard deviation of quarterly growth measures how far a typical quarter sits from the average one. Growth per quarter from 1950 to 2007, and that standard deviation over a moving window of 20 quarters in the second tab:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

# the change of real GDP on the previous quarter, not annualised
growth = economics.get_gross_domestic_product_growth(countries=["United States"])
growth.index = growth.index.astype(str)
growth = growth["United States"]

before = growth.loc["1950Q1":"1983Q4"]
during = growth.loc["1984Q1":"2007Q4"]

standard_deviations = before.std(), during.std()
averages = before.mean(), during.mean()
large_moves = (before.abs() > 0.015).sum(), (during.abs() > 0.015).sum()

# the standard deviation over the previous 20 quarters
rolling = growth.rolling(20).std().loc["1954Q4":"2007Q4"]
```
{% endcapture %}
{% include ft-chart.html id="gm-growth" src="/assets/data/article-charts.json" label="Quarterly growth of US real GDP from 1950 to 2007, and its standard deviation over the previous 20 quarters" code=code_growth mcp="What was the quarterly growth of real GDP of the United States on the previous quarter from the first quarter of 1950 to the fourth quarter of 2007, and what is its standard deviation and average over 1950 to 1983 and over 1984 to 2007?" %}

**The standard deviation of quarterly growth was 1.2% from 1950 to 1983 and 0.5% from 1984 to 2007, a drop of 57%.**

Average growth hardly moved, from 0.9% a quarter to 0.8%. So the moderation is about the spread around the average and says little about prosperity.

The second tab shows how sudden it was. The five-year standard deviation was 1.3% at the end of 1984 and 0.4% at the end of 1988, and from then to 2007 it never rose above 0.7%. Margaret McConnell and Gabriel Perez-Quiros, who tested for the date in 2000, put the break in the first quarter of 1984. It went unnoticed for about fifteen years, because a quiet stretch looks like luck until it has lasted long enough to test.

## Recessions Took 6% of the Months Instead of 19%

Smaller swings mostly meant fewer and milder recessions. Growth on a year earlier, where a recession shows as a dip below zero, and the share of months in recession per period in the second tab:

{% capture code_recessions %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

# real GDP against the same quarter a year earlier
yearly_growth = economics.get_gross_domestic_product_growth(countries=["United States"], year_over_year=True)
yearly_growth.index = yearly_growth.index.astype(str)
yearly_growth = yearly_growth["United States"].loc["1950Q1":"2007Q4"]

# 1 in the months the National Bureau of Economic Research dates as a recession
recession = economics.get_recession_indicator()
recession.index = pd.PeriodIndex(recession.index, freq="M").astype(str)
recession = recession["United States"]

months = recession.loc["1950-01":"1983-12"].sum(), recession.loc["1984-01":"2007-12"].sum()
shares = recession.loc["1950-01":"1983-12"].mean(), recession.loc["1984-01":"2007-12"].mean()

# quarterly growth in the quarters without a recession month
growth = economics.get_gross_domestic_product_growth(countries=["United States"])
growth.index = growth.index.astype(str)
growth = growth["United States"]
recession_quarter = recession.groupby(pd.PeriodIndex(recession.index, freq="M").asfreq("Q").astype(str)).max()
expansion = growth[recession_quarter.reindex(growth.index) == 0]
expansion_deviations = expansion.loc["1950Q1":"1983Q4"].std(), expansion.loc["1984Q1":"2007Q4"].std()
```
{% endcapture %}
{% include ft-chart.html id="gm-recessions" src="/assets/data/article-charts.json" label="Growth of US real GDP on a year earlier from 1950 to 2007, and the share of months in an NBER recession per period" code=code_recessions mcp="In how many months from January 1950 to December 1983 and from January 1984 to December 2007 was the United States in a recession according to the NBER recession indicator, and what was the lowest year-over-year growth of US real GDP in each of those two periods?" %}

**The United States was in recession in 19% of the months from 1950 to 1983 and in 6% of the months from 1984 to 2007.** That is 77 months out of 408 against 16 out of 288.

Seven recessions became two, those of 1990 and 2001, and each lasted eight months. The expansion between them ran for exactly ten years, from April 1991 to March 2001.

They were also shallower. Before 1984 output stood up to 2.9% below its level of a year earlier, in the first quarter of 1958. After 1984 the worst was 1.0%, in the first quarter of 1991.

The quarters outside recessions became steadier as well. Without the quarters that hold a recession month, the standard deviation of growth fell from 1.0% to 0.4%. Part of that is fewer quarters of very fast growth: output rose by more than 2% in a quarter 24 times before 1984 and not once after.

## Inflation Calmed at the Same Time

Prices went the same way as output, which is what sets this period apart from the 1970s, when a recession was the price of lower inflation. The twelve-month change of consumer prices, with its standard deviation over 60 months in the second tab:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

# the monthly consumer price index of the OECD and its change on the same month a year earlier
index = economics.get_consumer_price_index(countries=["United States"], period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index["United States"].pct_change(12)

before = inflation.loc["1956-01":"1983-12"]
during = inflation.loc["1984-01":"2007-12"]

standard_deviations = before.std(), during.std()
averages = before.mean(), during.mean()
months_above_5_percent = (before > 0.05).sum(), (during > 0.05).sum()

# the standard deviation over the previous 60 months
rolling = inflation.rolling(60).std().loc["1960-12":"2007-12"]
```
{% endcapture %}
{% include ft-chart.html id="gm-inflation" src="/assets/data/article-charts.json" label="US consumer price inflation, monthly from 1956 to 2007, and its standard deviation over the previous 60 months" code=code_inflation mcp="What was the change on a year earlier of the OECD monthly consumer price index of the United States from January 1956 to December 2007, and what is its standard deviation, average and highest value over January 1956 to December 1983 and over January 1984 to December 2007?" %}

**The standard deviation of US inflation fell from 3.6 percentage points over 1956 to 1983 to 1.1 over 1984 to 2007.**

The average came down too, from 4.9% to 3.1%, and the highest reading of the second period was 6.3% in October 1990, against 14.8% in March 1980.

For anyone who lends or borrows over many years the second number matters most. Inflation was above 5% in 136 of the 336 months before 1984 and in 13 of the 288 months after.

A lender who can count on inflation staying in a narrow range asks less compensation for the risk of being wrong, and over these years the 10-year government bond yield in Shiller's data went from 11.7% in January 1984 to 4.1% in December 2007.

## Four Other Economies Calmed in the Same Years

Was this an American story? The standard deviation of quarterly growth before 1984 and from 1984 to 2007 in five economies, with the 20-quarter window for three of them in the second tab:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

countries = ["United States", "United Kingdom", "Canada", "Australia", "Japan"]

growth = economics.get_gross_domestic_product_growth(countries=countries)
growth.index = growth.index.astype(str)

# from the start of each country's series to 1983, and from 1984 to 2007
periods = pd.DataFrame(
    {
        "To 1983": growth.loc[:"1983Q4"].std(),
        "1984 to 2007": growth.loc["1984Q1":"2007Q4"].std(),
    }
)
quarters_of_falling_output = (growth.loc[:"1983Q4"] < 0).sum(), (growth.loc["1984Q1":"2007Q4"] < 0).sum()

# the standard deviation over the previous 20 quarters
rolling = growth.rolling(20).std().loc["1966Q2":"2007Q4", ["United Kingdom", "Australia", "Canada"]]
```
{% endcapture %}
{% include ft-chart.html id="gm-countries" src="/assets/data/article-charts.json" label="Standard deviation of quarterly real GDP growth in the United States, the United Kingdom, Canada, Australia and Japan before 1984 and from 1984 to 2007, and over the previous 20 quarters" code=code_countries mcp="What was the quarterly growth of real GDP on the previous quarter of the United States, the United Kingdom, Canada, Australia and Japan up to the fourth quarter of 2007, and what is its standard deviation per country up to the fourth quarter of 1983 and from the first quarter of 1984 to the fourth quarter of 2007?" %}

**In the United Kingdom the standard deviation of quarterly growth fell from 1.3% to 0.6%.** Australia's halved as well, to 0.7%, and Canada's fell by more than a third, to 0.6%.

Japan fits less well. Its swings narrowed from 1.3% to 1.0%, but output fell in 26 quarters of the second period against 5 in the first, because growth itself had slowed after 1990.

That it happened in several countries at once limits the explanations. Ben Bernanke, then a governor of the Federal Reserve, listed three in [the 2004 speech that made the name known](https://www.federalreserve.gov/boarddocs/speeches/2004/20040220/){:target="_blank"}: changes in the economy itself, better monetary policy and good luck. For the first, McConnell and Perez-Quiros pointed at firms that kept smaller inventories relative to sales. For the second, Richard Clarida, Jordi Galí and Mark Gertler [estimated](https://ideas.repec.org/a/oup/qjecon/v115y2000i1p147-180..html){:target="_blank"} that the Federal Reserve raised its rate by more than the rise in inflation from 1979 and by less before. How five central banks set their rates against a later rise in prices is compared in [one inflation shock and five policy responses](/articles/macroeconomic-indicators-finance-toolkit). James Stock and Mark Watson gave most of the credit to luck, meaning smaller shocks from oil and productivity. The standard deviations here can't divide the credit between the three. That is a question for a model, and the models disagreed.

## Share Prices Swung as Much as Before, and Households Borrowed

A steadier economy did not make for a steadier stock market. The standard deviation of the monthly change of the S&P Composite over 60 months, and household debt as a share of GDP in the second tab:

{% capture code_markets %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# the monthly change of the S&P Composite and its standard deviation in the two periods
monthly_change = shiller["Price"].pct_change()
standard_deviations = monthly_change.loc["1950-01":"1983-12"].std(), monthly_change.loc["1984-01":"2007-12"].std()
rolling = monthly_change.rolling(60).std().loc["1954-12":"2007-12"]


# the largest fall from a high within each period
def largest_fall(first, last):
    price = shiller.loc[first:last, "Price"]
    return (price / price.cummax() - 1).min()


falls = largest_fall("1950-01", "1983-12"), largest_fall("1984-01", "2007-12")

# credit to households as a share of GDP
household_debt = economics.get_credit_to_gdp_ratio(countries=["United States"], borrowers="households")
household_debt.index = household_debt.index.astype(str)
household_debt = household_debt.loc["1950Q1":"2007Q4"]
```
{% endcapture %}
{% include ft-chart.html id="gm-markets" src="/assets/data/article-charts.json" label="Standard deviation of the monthly change of the S&P Composite over 60 months from 1954 to 2007, and US household debt as a share of GDP from 1950 to 2007" code=code_markets mcp="What was the BIS credit to households as a share of GDP of the United States in the fourth quarter of 1983 and the fourth quarter of 2007, and in Robert Shiller's US stock market data what is the standard deviation of the monthly change of the S&P Composite price over January 1950 to December 1983 and over January 1984 to December 2007?" %}

**The S&P Composite moved 3.3% in a typical month from 1950 to 1983 and 3.3% from 1984 to 2007.** The largest fall within each period was the same size too, 43.4% from January 1973 to December 1974 and 43.7% from August 2000 to February 2003, on monthly averages and without dividends.

So the risk an investor in shares carried did not shrink with the risk in the economy. What changed was the price paid for it. The index stood at 9.9 times its ten-year average of real earnings in January 1984 and at 26.0 times in December 2007. A calmer economy and lower bond yields can justify part of that, since steadier profits deserve a higher multiple. My reading is that it also left less room for disappointment, and the series can't prove that.

Households drew their own conclusion from the calm. Their debt went from 48.4% of GDP at the end of 1983 to 98.4% at the end of 2007. In 1950 it had been 23.6%. Hyman Minsky had argued since the 1970s that stability invites exactly this, because income that looks dependable gets borrowed against. In all its years to 2024 the debt series never went above that level, and the recession that followed started in the month after.

## Then and Now: The Calmest Decade Ended in a 7.9% Fall

The recession of 2008 and 2009 is usually taken as the end of the Great Moderation. In the growth figures it looks more like an interruption. Growth per quarter from 2008 to 2024, with the 20-quarter standard deviation over the whole period from 1954 in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

growth = economics.get_gross_domestic_product_growth(countries=["United States"])
growth.index = growth.index.astype(str)
growth = growth["United States"]

after_2007 = growth.loc["2008Q1":"2024Q4"]
standard_deviation_2010_2019 = growth.loc["2010Q1":"2019Q4"].std()
largest_falls = growth.nsmallest(3)
largest_rises = growth.nlargest(3)

# the standard deviation over the previous 20 quarters
rolling = growth.rolling(20).std().loc["1954Q4":"2024Q4"]
lowest = rolling.idxmin(), rolling.min()
```
{% endcapture %}
{% include ft-chart.html id="gm-then-now" src="/assets/data/article-charts.json" label="Quarterly growth of US real GDP from 2008 to 2024, and its standard deviation over the previous 20 quarters from 1954 to 2024" code=code_then_now mcp="What was the quarterly growth of real GDP of the United States on the previous quarter from the first quarter of 2008 to the fourth quarter of 2024, what is its standard deviation over the first quarter of 2010 to the fourth quarter of 2019, and which three quarters from 1947 to 2024 had the largest fall?" %}

**From 2010 to 2019 the standard deviation of quarterly growth was 0.4%, lower than in the Great Moderation itself, and in 2020 output fell 7.9% in the second quarter and rose 7.8% in the third.** Those are the largest fall and the largest rise of the series from 1947, and the next largest fall is 2.6% in 1958.

The fall of 2.2% in the fourth quarter of 2008 was the deepest since 1958, and it came out of the debt built up in the calm years. But it did not bring the old swings back. The ten years after it had no recession month at all, and the 20-quarter standard deviation reached its lowest value of the whole series, 0.3%, in the fourth quarter of 2019. One quarter later the economy was shut down by a virus, which no measure of past swings could have flagged.

Two things follow for anyone who uses volatility as a measure of risk. The first is that a long calm in output is a fact about the past. The quietest five years on record ended in the largest fall, and the quiet of 1984 to 2007 ended in what was then the deepest since 1958. The second is where to look while it lasts. Output and inflation were calm in both episodes, and what moved was on the balance sheets: household debt before 2007, and share prices at 30.3 times ten-year earnings in December 2019. I would watch debt and valuations during a calm more closely than growth itself, because they show what people have come to rely on. A caution belongs with that. These series show that debt and prices rose during the calm, and they can't show that the calm caused it.

### Data and method

**Source:** the OECD's Quarterly National Accounts for real GDP of the United States (from 1947), Japan and Australia (from 1960) and Canada (from 1961), and the Office for National Statistics for the United Kingdom (from 1955), all to the fourth quarter of 2024; the OECD's monthly consumer price indices from 1955; the [business cycle dates](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"} of the National Bureau of Economic Research; [Robert Shiller's monthly data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"} on the S&P Composite index, its earnings and the 10-year government bond yield; and the Bank for International Settlements' credit to households as a share of GDP.

**How the series is built:** growth is the change of seasonally adjusted real GDP on the previous quarter and is not annualised, so it is about a quarter of the rate the Bureau of Economic Analysis headlines. A recession month is one between an NBER peak and trough, counted from the month after the peak. Inflation is the change of the consumer price index on the same month a year earlier. Shiller's index is the monthly average of daily closing prices.

**What I did to it:** I took the standard deviation of quarterly growth over 1950 to 1983, 1984 to 2007 and 2010 to 2019, and over a moving window of 20 quarters. For the other four economies the first period starts where their series start. I counted a quarter as a recession quarter when it holds at least one recession month, to compare the remaining quarters between periods. For inflation and share prices the moving window is 60 months. The break at 1984 is the one McConnell and Perez-Quiros estimated and I did not test for it again.

**Limits:** these are the national accounts as revised up to 2024, and the figures of the time were different. The standard deviation depends on where the periods are cut: starting the first one in 1960 gives 1.1% instead of 1.2%. Monthly averages of share prices understate the swings within a month, in both periods alike. The series show when the swings became smaller, and they don't tell policy, structure and luck apart.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Margaret McConnell and Gabriel Perez-Quiros, "[Output Fluctuations in the United States: What Has Changed since the Early 1980's?](https://ideas.repec.org/a/aea/aecrev/v90y2000i5p1464-1476.html){:target="_blank"}" (American Economic Review, 2000), which dates the break to the first quarter of 1984. James Stock and Mark Watson, "[Has the Business Cycle Changed and Why?](https://ideas.repec.org/p/nbr/nberwo/9127.html){:target="_blank"}" (NBER Working Paper 9127, 2002), where the name comes from and luck gets most of the credit. Ben Bernanke, "[The Great Moderation](https://www.federalreserve.gov/boarddocs/speeches/2004/20040220/){:target="_blank"}" (remarks of 20 February 2004), the case for better monetary policy.

{% include ft-charts-script.html %}

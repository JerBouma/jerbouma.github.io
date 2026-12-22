---
title: "Does GDP Growth Lift Stocks in the Same Year?"
seo_title: "GDP Growth and Stock Returns: The Correlation Since 1930"
date: 2033-11-08 15:00:00 +0100
last_modified_at: 2033-11-08
permalink: /articles/gdp-growth-stock-returns-correlation
excerpt: "In 2009 the US economy shrank by 2.6% and the S&P 500 returned 27% after inflation. Since 1950 a year's GDP growth has said almost nothing about that year's stock return, while next year's growth said far more."
description: "Does GDP growth lift stock returns in the same year? US data since 1930: the correlation is close to zero, and shares moved with next year's growth instead."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Strategy outlooks often start with a forecast for next year's economy. Ninety-six years of US data show how little a year's growth told you about that same year on the stock market."
key_points:
  - "In 12 of the 18 years US real GDP shrank since 1930, the S&P 500 still rose after inflation. Over all 18 years it returned about 12% on average."
  - "Since 1950 the link between a year's growth and that year's stock return was close to zero, while the link with the next year's growth was strong. Shares moved first, by roughly a quarter to half a year."
  - "The result depends partly on how the year is measured: with average prices over the year the same-year link is clearly positive. And before 1950 there was no consistent lead: the next year's growth was the closer link in only nine of 16 countries."
cover:
  image: /assets/images/articles/gdp-growth-stock-returns-correlation/cover.jpg
  alt: "A black and white photograph of a young mechanic in a sleeveless shirt bending over a huge riveted steam pump, turning a bolt with a large wrench."
  credit: "Lewis Hine, Power house mechanic working on steam pump, 1920, US National Archives, public domain (via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lewis_Hine_Power_house_mechanic_working_on_steam_pump.jpg"
  position: "50% 45%"
  creator: "Lewis Hine"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2009, the year after the collapse of Lehman Brothers, US real GDP shrank by 2.6%, the largest fall since 1946, when wartime production wound down. The S&P 500 returned 27% that year, with dividends and after inflation.

Does a growing economy mean a good year for shares? Taken year by year, it hardly does. Since 1950 the link between a year's GDP growth and the stock market's return in that same year was close to zero, while the link with the next year's growth was strong. That matters for anyone who builds a return view on a GDP forecast, because by the time the growth shows up in the national accounts, shares have usually moved already. The test looks at single years. Over decades, shares and the economy did grow together. I use US real GDP from 1929 and Robert Shiller's data on the S&P 500 with dividends, both to December 2025, quarterly GDP from 1947 and sixteen countries from 1950.

## Shares Rose in Most Years the Economy Shrank

The textbook link runs through profits. A share is a claim on a company's future profits, and over the long run total profits broadly follow the economy, even though earnings per share grew more slowly than GDP, as I showed in [earnings growth against GDP growth](/articles/earnings-growth-vs-gdp-growth). Eugene Fama found in 1990 that a large part of the yearly swings in US share prices can be traced to what happened to production afterwards.[^fama] If prices look ahead, a weak year for the economy doesn't have to be a weak year for shares.

US real GDP fell in 18 of the 96 years from 1930 to 2025. In twelve of them the S&P 500 still went up after inflation:

{% capture code_shrink %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1929-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries="United States", inflation_adjusted=True)
shiller = economics.get_shiller_stock_market_data()

growth = gdp["United States"].astype(float).pct_change()
growth.index = growth.index.year

# the S&P 500 with dividends after inflation, December to December
price = shiller["Real Total Return Price"].astype(float)
december = price[price.index.month == 12]
december.index = december.index.year
stock_return = december.pct_change()

shrank = growth.loc[1930:2025][growth.loc[1930:2025] < 0]
print(stock_return.loc[shrank.index].round(3))
print("years:", len(shrank), "shares up:", (stock_return.loc[shrank.index] > 0).sum(), "average:", round(stock_return.loc[shrank.index].mean(), 3))
```
{% endcapture %}
{% include ft-chart.html id="gyr-shrink" src="/assets/data/article-charts.json" label="Return of the S&P 500 after inflation in each year US real GDP fell, 1930 to 2025" code=code_shrink mcp="Using US real GDP from the Global Macro Database and Shiller's real total return price of the S&P 500, what was the S&P 500's return from December to December in each year from 1930 to 2025 in which US real GDP fell, with data to 31 December 2025?" %}

**In the 18 years US real GDP shrank since 1930, the S&P 500 rose in twelve, and over all 18 it returned about 12% on average after inflation.** The best of those years came at the end of a downturn. In 1933, when Franklin Roosevelt took office and closed the banks to end the banking panic, the economy was still a little smaller than the year before and shares rose by half. In 2020, the year of the pandemic lockdowns, GDP fell by about 2% and shares still returned 17%.

Some of the losing years came early in a downturn. In 1974, during the first oil crisis, shares lost about a third while the economy had barely begun to shrink, and in 1975, with GDP still a little lower, they rose by almost as much.

## The Same Year's Growth Said Little, the Next Year's Said More

To see whether this holds beyond the extreme years, I sorted all the years from 1930 into five groups by their GDP growth, from the slowest fifth to the fastest. Then I did the same with the growth of the following year. A correlation measures how closely two series move together, from -1 to 1, where 0 means no link at all. Years of fast growth and good years for shares rarely matched, while the years just before fast growth did well:

{% capture code_fifths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1929-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries="United States", inflation_adjusted=True)
shiller = economics.get_shiller_stock_market_data()

growth = gdp["United States"].astype(float).pct_change()
growth.index = growth.index.year

price = shiller["Real Total Return Price"].astype(float)
december = price[price.index.month == 12]
december.index = december.index.year
average = price.groupby(price.index.year).mean()

data = pd.DataFrame({"Return": december.pct_change(), "Growth": growth, "Next year's growth": growth.shift(-1), "Return on year averages": average.pct_change()}).loc[1930:2025]

for column in ["Growth", "Next year's growth"]:
    part = data[["Return", column]].dropna()
    fifths = pd.qcut(part[column], 5, labels=["Slowest", "Second", "Middle", "Fourth", "Fastest"])
    print(column, part.groupby(fifths)["Return"].mean().round(3).to_dict())
    print("correlation", round(part["Return"].corr(part[column]), 2), "and from 1950", round(part.loc[1950:, "Return"].corr(part.loc[1950:, column]), 2))

# the same comparison with the average price of each year in place of December
print("year averages", round(data["Return on year averages"].corr(data["Growth"]), 2), "and from 1950", round(data.loc[1950:, "Return on year averages"].corr(data.loc[1950:, "Growth"]), 2))
```
{% endcapture %}
{% include ft-chart.html id="gyr-fifths" src="/assets/data/article-charts.json" label="Average return of the S&P 500 after inflation in years sorted by US GDP growth in the same year and in the next year, 1930 to 2025" code=code_fifths mcp="Using US real GDP from the Global Macro Database and Shiller's real total return price of the S&P 500 from December to December, sort the years 1930 to 2025 into fifths by real GDP growth in the same year, and separately by growth in the next year. What was the average return of the S&P 500 in each fifth, with data to 31 December 2025?" %}

**In the years the economy grew fastest, shares returned about 11% after inflation, hardly more than the 9% of the years it grew slowest.** Sorted on the next year's growth, the gap is wide: shares lost about 9% in the years before the weakest growth and gained almost 19% in the years before the strongest.

The correlation with the same year's growth was about 0.1 from 1930, which could simply be chance, and close to zero from 1950. The correlation with the next year's growth was about 0.3 from 1930 and above 0.5 from 1950, too strong to be chance.

## Shares Moved About a Quarter Ahead

Years are a coarse measure. Quarterly GDP figures, available from 1947, show the timing more precisely. I compared the return of the S&P 500 in each quarter with GDP growth from a year earlier to a year later:

{% capture code_lead %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1947-01-01", end_date="2025-12-31")

growth = economics.get_gross_domestic_product_growth(countries="United States")["United States"].astype(float)
shiller = economics.get_shiller_stock_market_data()

growth.index = pd.PeriodIndex(growth.index.astype(str), freq="Q")
price = shiller["Real Total Return Price"].astype(float)
price.index = pd.PeriodIndex(price.index.astype(str), freq="M")

# the return from the last month of one quarter to the last month of the next
quarter_end = price[price.index.month % 3 == 0]
quarter_end.index = quarter_end.index.asfreq("Q")
data = pd.DataFrame({"Return": quarter_end.pct_change(), "Growth": growth}).loc["1947Q2":"2025Q4"].dropna()

for quarters in range(-4, 5):
    print(quarters, round(data["Return"].corr(growth.shift(-quarters).reindex(data.index)), 2))
```
{% endcapture %}
{% include ft-chart.html id="gyr-lead" src="/assets/data/article-charts.json" label="Correlation of quarterly S&P 500 returns with US GDP growth from four quarters earlier to four quarters later, 1947 to 2025" code=code_lead mcp="What is the correlation between the quarterly return of Shiller's real total return price of the S&P 500 and US quarterly real GDP growth from four quarters earlier to four quarters later, from 1947 to 2025, with data to 31 December 2025?" %}

**The link was strongest with the GDP growth of the quarter after, a correlation of about 0.33 against about 0.11 for the same quarter.** Growth two and three quarters later still showed some link. Growth that had already happened showed no link, if anything a slightly negative one, so a weak quarter that was already in the figures didn't push shares down further.

That fits how the figures come out. The first estimate of a quarter's GDP is published about a month after the quarter ends and is revised for years after that. By then, investors have already seen company results, jobs reports and surveys for most of the period.

## How the Year Is Measured Changes the Answer

The weak same-year link is partly a result of how the two are measured, and this is the first trap. GDP is the total over a year, while a stock return runs from one point to another, here from December to December. If I use the average share price of each year instead, measured like GDP, the correlation with the same year's growth rises to about 0.34 from 1930 and 0.41 from 1950. An average over the year reaches back into the year before, when shares were already pricing the growth, so it picks up part of the lead. On that measure the next year no longer comes out ahead: its correlation is about 0.18 from 1930 and 0.39 from 1950. The lead of shares rests on the year-end returns and on the quarterly data. The statement that a year's growth says nothing about that year's return only holds for returns measured from one year end to the next.

The second check is other countries and another period. In sixteen countries with long stock market records, the next year's growth was more closely linked to the stock return than the same year's in fifteen, from 1950 to 2020:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

countries = ["Australia", "Belgium", "Denmark", "Finland", "France", "Germany", "Italy", "Japan", "Netherlands", "Norway", "Portugal", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States"]

economics = Economics(start_date="1949-01-01", end_date="2025-12-31")

equity = economics.get_long_run_asset_returns(asset_class="equity", countries=countries, real=True, accept_licence=True)
gdp = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True)

growth = gdp.astype(float).pct_change()
growth.index = growth.index.year
equity = equity.astype(float)
equity.index = equity.index.year

rows = {}
for country in countries:
    data = pd.DataFrame({"Return": equity[country], "Growth": growth[country], "Next": growth[country].shift(-1)}).loc[1950:2020].dropna()
    rows[country] = {"Same year": data["Return"].corr(data["Growth"]), "Next year": data["Return"].corr(data["Next"])}

print(pd.DataFrame(rows).T.sort_values("Next year", ascending=False).round(2))
```
{% endcapture %}
{% include ft-chart.html id="gyr-countries" src="/assets/data/article-charts.json" label="Correlation of yearly stock returns with real GDP growth in the same and the next year in 16 countries, 1950 to 2020" code=code_countries mcp="For the 16 countries with equity returns in the Jordà-Schularick-Taylor database, what is the correlation between the yearly real equity return and real GDP growth from the Global Macro Database in the same year and in the next year, from 1950 to 2020?" %}

**From 1950 to 2020 the typical country had a correlation of about 0.26 with the next year's growth and close to zero with the same year's.** Japan was the one exception, with the same year slightly ahead. Before 1950 there was no consistent lead: the next year's growth was the closer link in only nine of the sixteen countries. Those were decades of wars, hyperinflation and rougher GDP estimates, so my reading is that the lead belongs to the post-war economy and its data, and may not hold in every period.

The third trap is that growth is only one of the things shares price. In 2022 the US economy grew by 2.5% and grew again the year after, yet the S&P 500 lost a fifth after inflation, as the Federal Reserve raised interest rates at the fastest pace in four decades. A year in which inflation or interest rates move a lot can overrule anything the growth figures say.

## What This Means for a Macro Forecast

The textbook view holds up in the data, but its timing makes it hard to use. Shares price the economy, but the economy they price is the one that is still to come. From 1950 the S&P 500's return in a year had almost no link with that year's GDP growth and a strong one with the next year's, and quarterly data puts the lead at roughly a quarter to half a year. In sixteen countries the pattern was the same after 1950.

For a strategist that means a GDP forecast for the coming year is a weak base for a return forecast for the same year. By the time the growth is in the national accounts, shares have usually moved on it, and in two of every three years the economy shrank, shares were already rising. What could matter is a view on growth further out than the market has priced, and that is a far harder thing to have. Series that turn earlier than GDP, such as [the yield curve](/articles/yield-curve-inversion-recession), say more about the cycle than the GDP release does, and the jobless rate turns later still, [after shares have hit bottom](/articles/stock-market-and-unemployment). Over decades, the link between shares and the economy runs through profits and how much of the growth reaches existing shareholders, which is a different question from the one in [whether fast-growing countries had better stock markets](/articles/gdp-growth-stock-returns).

[^fama]: [Eugene F. Fama, Stock Returns, Expected Returns, and Real Activity, Journal of Finance, 1990](https://doi.org/10.1111/j.1540-6261.1990.tb02428.x){:target="_blank"}

### Data and method

**Source:** US real GDP, yearly from 1929, from the Global Macro Database; US real GDP growth, quarterly from 1947, from the OECD's Quarterly National Accounts; Robert Shiller's US stock market data for the S&P 500 with dividends after inflation, monthly; all to 31 December 2025. For the other countries, the yearly real equity returns of the Jordà-Schularick-Taylor Macrohistory Database (release 6), which end in 2020, and real GDP from the Global Macro Database.

**How the series is built:** Shiller's prices are monthly averages of daily closes, with dividends reinvested and deflated by the consumer price index. GDP is the inflation-adjusted total over the calendar year; quarterly growth is on the quarter before, seasonally adjusted and not annualized. The Jordà-Schularick-Taylor returns are total returns in local currency, deflated by consumer prices.

**What I did to it:** the yearly return runs from December to December; the quarterly return from the last month of one quarter to the last month of the next. I sorted the years 1930 to 2025 into fifths by real GDP growth in the same year, and the years 1930 to 2024 by growth in the next year, and averaged the returns in each fifth. Correlations are Pearson correlations: the same-year correlation is 0.11 from 1930 to 2025 (t-value 1.1) and 0.01 from 1950, the next-year correlation 0.32 (t-value 3.3) and 0.55 from 1950. For the check with year averages, the return compares the average of the twelve monthly prices of a year with that of the year before. The Toolkit returns equity series for 16 of the database's 18 countries; Canada and Ireland are not among them.

**Limits:** a correlation says nothing about cause, and the yearly sample from 1950 holds 76 years. GDP is revised long after it is first published; the test uses the revised figures, which investors at the time didn't have. Before 1950 the lead isn't consistent across countries, so the post-war result may not carry to every period.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database, the OECD's national accounts, Shiller's data and the Jordà-Schularick-Taylor returns ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Eugene Fama, [Stock Returns, Real Activity, Inflation, and Money](https://econpapers.repec.org/article/aeaaecrev/v_3a71_3ay_3a1981_3ai_3a4_3ap_3a545-65.htm){:target="_blank"} (American Economic Review, 1981), on how US stock returns relate to real activity and inflation. G. William Schwert, [Stock Returns and Real Activity: A Century of Evidence](https://doi.org/10.1111/j.1540-6261.1990.tb02434.x){:target="_blank"} (Journal of Finance, 1990), which finds the same lead over more than a hundred years. Jay Ritter, [Economic Growth and Equity Returns](https://site.warrington.ufl.edu/ritter/files/2015/04/Economic-growth-and-equity-returns-2005.pdf){:target="_blank"} (Pacific-Basin Finance Journal, 2005), on why growth across countries didn't line up with returns either.

{% include ft-charts-script.html %}

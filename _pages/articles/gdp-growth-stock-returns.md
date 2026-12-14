---
title: "Does GDP Growth Lead to Higher Stock Returns?"
seo_title: "GDP Growth and Stock Returns: 47 Markets Tested Since 2000"
date: 2028-01-06 15:00:00 +0100
last_modified_at: 2028-01-06
permalink: /articles/gdp-growth-stock-returns
excerpt: "From 2001 to 2025 share prices in the countries that had grown fastest rose 4.2% a year after inflation, and 4.9% in the slowest. Only growth that nobody could know yet came with a clearly higher return."
description: "GDP growth and stock returns tested on 47 markets since 2000 and on 16 countries since 1900: past growth said nothing about returns, future growth did."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Fast growth is one of the main reasons to buy shares in emerging markets. The growth came, but shareholders only get part of it, and they often pay for it when they buy."
key_points:
  - "Between 2004 and 2025 China's economy became 9.8 times as large in dollars, and a fund of large Chinese shares 3.3 times with dividends. For the United States it was 2.5 and 8.3 times."
  - "In 47 markets from 2001 to 2025, share prices rose 4.2% a year after inflation in the countries that had grown fastest over the past five years and 4.9% in the slowest, a difference that could simply be chance."
  - "Countries about to grow fastest over the next five years did far better, with 9.4% a year from 2001 to 2021 against a loss of 0.9% for the slowest. But nobody could know that ranking at the time."
cover:
  image: /assets/images/articles/gdp-growth-stock-returns/cover.jpg
  alt: "Painting of the waterfront of Canton around 1806, with a row of white trading houses, five tall flagpoles with the flags of Western countries and a river full of Chinese boats."
  credit: "William Daniell, The European Factories, Canton, 1806, Yale Center for British Art, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:William_Daniell_-_The_European_Factories,_Canton_-_Google_Art_Project.jpg"
  position: "50% 50%"
  creator: "William Daniell"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between 2004 and 2025 the Chinese economy became 9.8 times as large, measured in dollars. A fund with the largest Chinese companies became 3.3 times as large over the same years, dividends included. The American economy grew to 2.5 times its size and American shares to 8.3 times.

Does economic growth lead to higher stock returns? Growth that everyone already knew about didn't. Countries that had grown fast did no better on the stock market than countries that had grown slowly, both in 47 markets since 2001 and in a smaller group since 1900. Countries that were about to grow fast did much better, but that was only visible afterwards.

This doesn't make growth bad for investors. It raises incomes and profits, and share prices fall when a recession is coming. The question is what an investor still gets once the growth is already expected. I use GDP, consumer prices and share prices of 47 countries up to the end of 2025, and the returns of sixteen developed countries from 1900 to 2015.

## China's Economy Grew Tenfold and Its Shares Threefold

China is the case most people have in mind. The size of both economies in dollars, and in the second tab the value of their shares:

{% capture code_china %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="2004-01-01", end_date="2025-12-31")

# GDP in current US dollars, 2004 = 100
economy = economics.get_gross_domestic_product(["China", "United States"], gmdb_source=True, usd=True)
economy = economy / economy.loc["2004"].squeeze() * 100

# large Chinese companies (FXI) and the S&P 500 (SPY) with dividends, end of 2004 = 100
toolkit = Toolkit(
    ["FXI", "SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-12-01", end_date="2025-12-31",
    enforce_source="YahooFinance", benchmark_ticker=None,
)
prices = toolkit.get_historical_data(period="daily")["Adj Close"]
shares = prices.groupby(prices.index.asfreq("M")).last()
shares = shares / shares.loc["2004-12"].squeeze() * 100
```
{% endcapture %}
{% include ft-chart.html id="emg-china" src="/assets/data/article-charts.json" label="GDP of China and the United States in dollars and the value of Chinese and US shares with dividends, 2004 to 2025" code=code_china mcp="What was the GDP of China and the United States in US dollars in 2004 and 2025, and what was the compound annual growth rate of FXI and SPY with dividends from 31 December 2004 to 31 December 2025?" %}

**The Chinese fund returned 5.8% a year and the American one 10.6%, while China's economy grew far faster.** Everything here is in dollars, and the dividends are included for both funds.

One country proves little, of course. China has state companies, limits on foreign ownership and a stock market that was young in 2004. So the next step is to see whether other countries show the same.

## Growth Didn't Separate the Winners From the Rest

Jay Ritter asked this question in [Economic Growth and Equity Returns](https://site.warrington.ufl.edu/ritter/files/2015/04/Economic-growth-and-equity-returns-2005.pdf){:target="_blank"} (2005). In sixteen countries from 1900 to 2002, those with faster growth per person had somewhat lower returns on shares. Ritter concluded that countries with high growth potential aren't good investments 'unless valuations are low'.

I repeated it with the share price indices of 47 countries. The emerging markets here are the 22 countries with less than $11,000 of GDP per person in 2000. If growth decides, the points should run from the bottom left to the top right:

{% capture code_markets %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

# share price index per country, the average of each year
prices = economics.get_share_prices(period="monthly", rounding=10).drop(columns="Euro Area")
countries = list(prices)
prices = prices.groupby(prices.index.year).mean()

consumer_prices = economics.get_consumer_price_index(countries, period="yearly", rounding=10)
gdp = economics.get_gross_domestic_product(countries, inflation_adjusted=True)


def per_year(frame):
    return (frame.iloc[-1] / frame.iloc[0]) ** (1 / 25) - 1


growth = per_year(gdp)
real_prices = (1 + per_year(prices)) / (1 + per_year(consumer_prices)) - 1

# emerging: less than $11,000 of GDP per person in 2000
dollars = economics.get_gross_domestic_product(countries, gmdb_source=True, usd=True)
population = economics.get_population_statistics(countries, gmdb_source=True)
income = dollars.iloc[0] / population.iloc[0]
emerging = income[income < 11_000].index
developed = income[income >= 11_000].index

link = {
    "All 47": growth.corr(real_prices),
    "Emerging": growth[emerging].corr(real_prices[emerging]),
    "Developed": growth[developed].corr(real_prices[developed]),
}

# fifteen countries with a return in every year from 1900 to 2015
history = Economics(start_date="1899-01-01", end_date="2015-12-31")
returns = history.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=8)
returns = returns.loc["1900":"2015"].dropna(axis=1)
long_gdp = history.get_gross_domestic_product(list(returns), inflation_adjusted=True)
long_growth = (long_gdp.iloc[-1] / long_gdp.iloc[0]) ** (1 / 116) - 1
long_returns = (1 + returns).prod() ** (1 / 116) - 1
```
{% endcapture %}
{% include ft-chart.html id="emg-markets" src="/assets/data/article-charts.json" label="Growth of real GDP against the rise of share prices after inflation in 22 emerging and 25 developed markets, 2000 to 2025, and against returns in fifteen countries, 1900 to 2015" code=code_markets mcp="Using the yearly OECD share prices, the yearly consumer price index and the inflation-adjusted GDP of China, India, Romania, Poland and Mexico, how much did share prices after inflation and the economy of each country grow per year from 2000 to 2025?" %}

**Among the emerging markets, faster growth went with a slightly smaller rise in share prices, and the link is weak enough to be chance.** Romania and Poland grew at nearly the same pace, yet Romanian share prices rose twice as fast. Among the developed markets the link was positive and also weak.

All 47 together do show a link that is probably more than chance. Emerging markets grew faster as a group, and their share prices rose 3.9% a year after inflation against 0.6% in the developed ones. Even so, growth explains less than a tenth of the differences between countries. India fits the story perfectly, with both its economy and its share prices up 6.3% a year, and China is the largest exception.

## Much of China's New Market Value Came From New Shares

Where did the Chinese growth go? A good part of it did reach the stock market, only not the shareholders of 2004:

{% capture code_value %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="2004-01-01", end_date="2025-12-31")

# the value of all listed companies in yuan: its share of GDP times GDP
ratio = economics.get_stock_market_capitalization_to_gdp_ratio("China", period="yearly")["China"]
gdp = economics.get_gross_domestic_product("China", gmdb_source=True)["China"]
market_value = ratio * gdp

# the composite indices of Shanghai and Shenzhen at the end of each year
toolkit = Toolkit(
    ["000001.SS", "399106.SZ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-12-01", end_date="2025-12-31",
    enforce_source="YahooFinance", benchmark_ticker=None,
)
index = toolkit.get_historical_data(period="daily")["Close"]
index = index.groupby(index.index.asfreq("Y")).last()

# how many times the level of 2004 (the source has no prices for Shenzhen from 2016 to 2023)
multiples = index / index.iloc[0]
multiples["Market value"] = market_value / market_value.iloc[0]
multiples["GDP"] = gdp / gdp.iloc[0]
```
{% endcapture %}
{% include ft-chart.html id="emg-value" src="/assets/data/article-charts.json" label="Market value of Chinese listed companies, GDP of China and the share price index of Shanghai as a multiple of 2004, to 2025" code=code_value mcp="What was the yearly stock market capitalization to GDP ratio of China in 2004 and 2025, its nominal GDP in those years, and the close of the Shanghai Composite (000001.SS) at the end of both years?" %}

**The value of all listed companies became 30 times as large, while the index of Shanghai tripled.** The index of Shenzhen, the other exchange, became eight times as large. That leaves a factor of roughly four to ten that prices don't explain, depending on which index you take. It came from companies that were listed later and from new shares of companies that were already there.

The clearest example is the Industrial and Commercial Bank of China, the country's largest bank. It came to the market in October 2006 with what was then [the largest share sale in the world](https://www.aljazeera.com/news/2006/10/27/chinese-bank-shares-soar-on-debut){:target="_blank"}. The bank was already part of the economy and became part of the stock market on one day. Someone who owned Chinese shares before that didn't get any of it, unless they put in more money.

This happens everywhere to some degree. In the United States it was the main reason why [earnings per share grew more slowly than the economy](/articles/earnings-growth-vs-gdp-growth) for more than a century. In a country that builds up its stock market from almost nothing, the effect is far larger.

## Known Growth Earned Nothing Extra

The other explanation is the price. On the day the Chinese bank was listed, K.C. Chan of the financial firm KDB International told Reuters that investors expected growth of 10% every year up to the Olympics of 2008, and were buying bank shares 'to access that growth'. But when everyone expects it, the seller expects it too.

That can be tested. At the start of every year I ranked the 47 countries by their growth over the past five years and split them in three groups. Then I did the same with the growth of the five years to come, which no one could have done at the time:

{% capture code_sorts %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")


def by_year(frame):
    return frame.set_axis(frame.index.year)


# change of December share prices after inflation
prices = economics.get_share_prices(period="monthly", rounding=10).drop(columns="Euro Area")
countries = list(prices)
december = by_year(prices[prices.index.month == 12])
inflation = by_year(economics.get_consumer_price_index(countries, period="yearly", rounding=10))
returns = (december / december.shift(1)) / (inflation / inflation.shift(1)) - 1

gdp = by_year(economics.get_gross_domestic_product(countries, inflation_adjusted=True))
five_years = (gdp / gdp.shift(5)) ** (1 / 5) - 1


def thirds(growth, returns, first, last, names=None):
    """Average return per year of the slowest, middle and fastest third of the countries."""
    rows = []
    for year in range(first, last + 1):
        both = pd.DataFrame({"growth": growth.loc[year], "return": returns.loc[year]}).dropna()
        both = both[both.index.isin(names)] if names is not None else both
        ranked = both.sort_values("growth")["return"]
        size = len(ranked) // 3
        rows.append([ranked[:size].mean(), ranked[size:-size].mean(), ranked[-size:].mean()])
    rows = pd.DataFrame(rows, columns=["Slowest third", "Middle third", "Fastest third"])
    return (1 + rows).prod() ** (1 / len(rows)) - 1


past = thirds(five_years.shift(1), returns, 2001, 2025)
to_come = thirds(five_years.shift(-4), returns, 2001, 2021)

# the 22 countries with less than $11,000 of GDP per person in 2000
dollars = by_year(economics.get_gross_domestic_product(countries, gmdb_source=True, usd=True))
population = by_year(economics.get_population_statistics(countries, gmdb_source=True))
income = dollars.loc[2000] / population.loc[2000]
emerging = income[income < 11_000].index
past_emerging = thirds(five_years.shift(1), returns, 2001, 2025, emerging)
to_come_emerging = thirds(five_years.shift(-4), returns, 2001, 2021, emerging)

# sixteen developed countries from 1900 to 2015, with dividends
history = Economics(start_date="1890-01-01", end_date="2015-12-31")
long_returns = by_year(
    history.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=8).loc["1900":]
).dropna(axis=1, thresh=100)
long_gdp = by_year(history.get_gross_domestic_product(list(long_returns), inflation_adjusted=True))
long_five_years = (long_gdp / long_gdp.shift(5)) ** (1 / 5) - 1
past_since_1900 = thirds(long_five_years.shift(1), long_returns, 1900, 2015)
to_come_since_1900 = thirds(long_five_years.shift(-4), long_returns, 1900, 2011)
```
{% endcapture %}
{% include ft-chart.html id="emg-sorts" src="/assets/data/article-charts.json" label="Share returns after inflation of the slowest, middle and fastest growing third of countries, by growth of the past five years and of the five years to come" code=code_sorts mcp="Using the inflation-adjusted GDP and the yearly OECD share prices of China, India, Brazil, Poland, Mexico, Germany, Japan and the United States, which of them had the fastest growth from 2005 to 2010, and which had the largest rise in share prices from 2010 to 2015?" %}

**Share prices of the past winners rose 4.2% a year after inflation and those of the slowest growers 4.9%.** That difference could simply be chance, so growth that was already known didn't help and didn't clearly hurt either. Between the countries that were about to grow fastest and slowest, the gap was more than ten percentage points a year up to 2021, the last year with five years of growth after it. That one is too large to be chance.

Within the emerging markets and in the developed countries since 1900, knowing the future was also worth a lot, although less than in all 47 markets. Past growth looks worse there. The fastest growers among the emerging markets rose 4.0% a year against 7.5% for the slowest, a gap that could still be chance. This is in line with earlier work of Elroy Dimson, Paul Marsh and Mike Staunton, who also found that past growth doesn't predict returns.

So growth does matter to shareholders, as long as it comes as a surprise. My reading is that prices move when the outlook for an economy changes, and that an investor pays in advance for a good outlook that everyone knows. Part of the second result is also a matter of order, because share prices tend to fall before a recession shows up in GDP.

## Emerging Markets Won the 2000s and Lost the Years After

Any answer to this question depends a lot on the period. One hundred dollars in an emerging markets fund and in a fund of large American companies, from the end of 1994:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

etfs = {
    "SPY": "United States", "EWW": "Mexico", "EWM": "Malaysia", "EWS": "Singapore", "EWH": "Hong Kong", "EWY": "South Korea",
    "EWT": "Taiwan", "EWZ": "Brazil", "EZA": "South Africa", "FXI": "China", "EWJ": "Japan", "EWG": "Germany",
}
toolkit = Toolkit(
    ["VEIEX", "VFINX", *etfs], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-12-01", end_date="2025-12-31",
    enforce_source="YahooFinance", benchmark_ticker=None,
)
prices = toolkit.get_historical_data(period="daily", rounding=10)["Adj Close"]
month_end = prices.groupby(prices.index.asfreq("M")).last()

# 100 dollars in the emerging markets fund and in the US fund
funds = month_end[["VEIEX", "VFINX"]] / month_end.loc["1994-12", ["VEIEX", "VFINX"]].squeeze() * 100

# yearly averages of share prices after inflation in 47 markets, against two measures of growth
economics = Economics(start_date="2000-01-01", end_date="2025-12-31")
share_prices = economics.get_share_prices(period="monthly", rounding=10).drop(columns="Euro Area")
countries = list(share_prices)
share_prices = share_prices.groupby(share_prices.index.year).mean()
consumer_prices = economics.get_consumer_price_index(countries, period="yearly", rounding=10)
real_prices = share_prices / consumer_prices.set_axis(consumer_prices.index.year)

everyone = sorted({*countries, *etfs.values()})
gdp = economics.get_gross_domestic_product(everyone, inflation_adjusted=True)
per_person = economics.get_real_gross_domestic_product_per_capita(everyone)
measures = {"GDP": gdp.set_axis(gdp.index.year), "GDP per person": per_person.set_axis(per_person.index.year)}


def pace(frame, first, last):
    return (frame.loc[last] / frame.loc[first]) ** (1 / (last - first)) - 1


link = {
    (name, first, last): pace(measure, first, last).corr(pace(real_prices, first, last))
    for name, measure in measures.items()
    for first, last in ((2000, 2025), (2000, 2012), (2012, 2025))
}

# twelve country funds in dollars with dividends, from the end of 2004
first, last = month_end.loc["2004-12", list(etfs)].squeeze(), month_end.loc["2025-12", list(etfs)].squeeze()
fund_returns = ((last / first) ** (1 / 21) - 1).rename(index=etfs)
for name, measure in measures.items():
    link[(name, "funds")] = pace(measure, 2004, 2025).corr(fund_returns)

# fifteen countries from 1900 to 2015
history = Economics(start_date="1899-01-01", end_date="2015-12-31")
returns = history.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=8)
returns = returns.loc["1900":"2015"].dropna(axis=1)
long_returns = (1 + returns).prod() ** (1 / 116) - 1
long_gdp = history.get_gross_domestic_product(list(returns), inflation_adjusted=True)
long_per_person = history.get_real_gross_domestic_product_per_capita(list(returns))
for name, measure in (("GDP", long_gdp), ("GDP per person", long_per_person)):
    link[(name, "since 1900")] = ((measure.iloc[-1] / measure.iloc[0]) ** (1 / 116) - 1).corr(long_returns)
```
{% endcapture %}
{% include ft-chart.html id="emg-checks" src="/assets/data/article-charts.json" label="Value of 100 dollars in an emerging markets fund and a US fund, December 1994 to December 2025, and the correlation between growth and shares in other periods and samples" code=code_checks mcp="What was the compound annual growth rate with dividends of the emerging markets fund VEIEX and the S&P 500 fund VFINX from 31 December 1999 to 31 December 2009, and from 31 December 2009 to 31 December 2025?" %}

**In the ten years from the end of 1999 the emerging markets fund returned 10.1% a year and the US fund lost 1.0%.** Those years started at the top of the dot-com boom and included the financial crisis. From the end of 2009 to 2025 it was the other way around, with 4.4% against 14.0%.

Growth may have played a part in that turn. The average emerging economy here grew 4.3% a year in the first period and 3.0% in the second, while American growth went up from 1.9% to 2.4%. That fits the idea that surprises count, but two periods are far too few to prove it.

The second trap is the measure. From 1900 to 2015 total GDP has a weak positive link with returns and GDP per person a weak negative one, as the second tab shows. Both could be chance. So with any strong claim in either direction, check which of the two was used. Next to that, the link over 47 markets comes mostly from the first half of the period and hardly anything of it is left after 2012.

The third is the list of shares. The 47 indices leave out dividends, which differ a lot between countries. With twelve country funds, in dollars and with dividends, there is no link at all. And 'Chinese shares' can mean several things. The index of Shanghai tripled from the end of 2004, while the index of Chinese companies in Hong Kong rose to 1.9 times its level. Jason Hsu, Jay Ritter and two co-authors ran into this as well. The sign of their result for emerging markets depended on which of the two kinds of shares they used.

## What This Means for a Country Allocation

A growth forecast alone is a weak reason to hold more of a country. I would ask two questions about it first: how much of this growth is already expected, and how much of it goes to companies and shares that aren't in the index yet. A forecast of 6% in a market where everybody counts on 6% says little about the return.

For a return assumption, the dividend yield and the growth of earnings per share are closer to what a shareholder receives. In [the study of Hsu and Ritter](https://site.warrington.ufl.edu/ritter/files/Emerging-Markets-Returns.pdf){:target="_blank"}, growth in earnings per share had a clear link with returns in fifteen emerging markets, while GDP growth didn't. Where only a GDP forecast is available, something has to come off for new shares, and in a young stock market that can be a large part of it.

None of this is an argument against emerging markets. Their shares did well in the 2000s, when American shares lost money, and [spreading over countries lowers the risk](/articles/home-bias-equity-returns) without any view on growth. What would change my mind about growth itself is a ranking on known growth that keeps working for some decades. In more than a century of data I haven't found one.

### Data and method

**Source:** GDP, GDP per person, population and consumer prices come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, and share price indices of 47 countries from the [OECD](https://www.oecd.org/en/data/indicators/share-prices.html){:target="_blank"}, both to 2025. The value of listed companies is the World Bank's [market capitalization of listed domestic companies](https://data.worldbank.org/indicator/CM.MKT.LCAP.GD.ZS?locations=CN){:target="_blank"}. Returns from 1900 to 2015 come from the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6). Fund and index prices are from Yahoo Finance, to 31 December 2025.

**How the series is built:** the share price indices are in local currency and leave out dividends. The funds and the returns since 1900 include them. GDP growth is after inflation, except in the comparison of China and the United States in dollars and in the chart of the Chinese market value.

**What I did to it:** for the comparison of countries I use yearly averages of share prices, divided by consumer prices. For the yearly ranking I use December prices, compared with the change in the yearly average of consumer prices. Groups have equal weights per country and are formed again every year. When I say that a result could be chance, its p-value is above 0.05 or its t-value below 2, and the values are in the notes of the charts.

**Limits:** GDP figures are revised for years, so the growth of the past five years is the current estimate and not the number an investor saw at the time. Countries in the same region move together, so 47 markets hold less evidence than it seems. The list only has countries whose stock markets lasted, and costs and taxes are left out.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the GDP, the share prices and the returns since 1900 in its [Economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Jay Ritter, [Economic Growth and Equity Returns](https://site.warrington.ufl.edu/ritter/files/2015/04/Economic-growth-and-equity-returns-2005.pdf){:target="_blank"} (Pacific-Basin Finance Journal, 2005), with the theory in plain language. Jason Hsu, Jay Ritter, Phillip Wool and Harry Zhao, [What Matters More for Emerging Markets Investors: Economic Growth or EPS Growth?](https://site.warrington.ufl.edu/ritter/files/Emerging-Markets-Returns.pdf){:target="_blank"} (Journal of Portfolio Management, 2022). William Bernstein and Robert Arnott, [Earnings Growth: The Two Percent Dilution](https://www.researchaffiliates.com/publications/journal-papers/faj-2003-earnings-growth-the-two-percent-dilution){:target="_blank"} (Financial Analysts Journal, 2003), on new shares.

{% include ft-charts-script.html %}

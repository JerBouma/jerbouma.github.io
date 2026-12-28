---
title: Economics
seo_title: "Macroeconomic Data in Python | Finance Toolkit"
seo_title_suffix: false
excerpt: The Economics module gives insights for 60+ countries into key economic indicators such as the Consumer Price Index (CPI), Gross Domestic Product (GDP), Unemployment Rates and 3-month and 10-year Government Interest Rates. This is done through the economics module and can be used as a standalone module as well.
description: "Get CPI, inflation, GDP, unemployment, interest rates and centuries of macro history for 60+ countries in Python with the Finance Toolkit's Economics module."
author_profile: false
permalink: /projects/financetoolkit/docs/economics
classes: wide-sidebar
layout: single
redirect_from:
    - /economics
    - /projects/financetoolkit/economics-notebook
    - /projects/financetoolkit/economics-module
sidebar:
    nav: "financetoolkit-docs-economics"
---

The Economics module gives you macroeconomic data for 60+ countries without an API key: the [Consumer Price Index (CPI)](/projects/financetoolkit/docs/economics/consumer-price-index), [Gross Domestic Product (GDP)](/projects/financetoolkit/docs/economics/gross-domestic-product-gdp), [unemployment rates](/projects/financetoolkit/docs/economics/unemployment-rates), [central bank policy rates](/projects/financetoolkit/docs/economics/central-bank-policy-rate), government debt and series that go back centuries. It also works on its own, without loading any companies.

{% include ft-docs-start.html key="none" %}

{% include financetoolkit-getting-started/economics.md %}

## get_consumer_confidence_index
Get the Consumer Confidence Index of a variety of countries: how optimistic households are about the economy and their own finances, and so how willing they are to spend.

The Consumer Confidence Index measures how optimistic households are about the economy and their own finances. It answers how willing households are to spend, especially on large purchases, a survey reading that arrives before the data on consumption.

The OECD builds it from national household surveys that ask about the expected financial situation of the household, the general economic situation, unemployment and the capability of saving. It harmonises the answers across countries and adjusts their amplitude so that each series oscillates around a long-run average of 100, monthly.

A value above 100, the long-run average, signals more confidence in the future economic situation than usual: consumers are less prone to save and more inclined to spend money on major purchases in the next 12 months. A value below the long-run average points to a more pessimistic attitude than usual towards future developments in the economy, which may lead households to save more and consume less. Turning points and the direction say more than the level, and the index compares best with its own history and with consumption, retail sales and the household savings rate of the same country.

**Also known as:** consumer sentiment, spending outlook.

**References:**

- paper | [OECD, Consumer confidence index (CCI)](https://www.oecd.org/en/data/indicators/consumer-confidence-index-cci.html){:target="_blank"}
- paper | Ludvigson, S. C. (2004). "Consumer Confidence and Consumer Spending." Journal of Economic Perspectives, 18(2), 29-50.
- source | OECD, [Consumer confidence indicator](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_CLI&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_CLI, CCICP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Consumer Confidence Index.

**Notes:**

- Confidence and spending do not move one for one. Ludvigson (2004) finds that consumer confidence surveys hold
some information about future consumer spending, but that much of it is also contained in other economic
indicators such as income, interest rates and stock prices. Answers react to news headlines, petrol prices and
politics, so confidence can fall sharply without households cutting their spending, and the gap between what
people say and what they do is widest in such moments. The answers are qualitative balances that show how many
households feel better or worse, not by how much. The amplitude adjustment is re-estimated as new data arrive,
so recent values are revised, and the level of 100 is relative to each country's own history, so levels of
confidence do not compare across countries.
- Close relatives are the business confidence index, the composite leading indicator, the consumer inflation
expectations, the household savings rate, the retail sales and the total consumption.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2008-09-01', end_date='2009-03-01')

economics.get_consumer_confidence_index(countries=['Germany', 'France', 'Portugal'])
```

Which returns:

|         |   Germany |   France |   Portugal |
|:--------|----------:|---------:|-----------:|
| 2008-09 |   98.3529 |  97.6684 |    98.0214 |
| 2008-10 |   98.228  |  97.6761 |    97.8728 |
| 2008-11 |   98.1059 |  97.7517 |    97.4371 |
| 2008-12 |   97.9237 |  97.7033 |    96.956  |
| 2009-01 |   97.8036 |  97.6175 |    96.6248 |
| 2009-02 |   97.7333 |  97.5525 |    96.6024 |
| 2009-03 |   97.7251 |  97.6748 |    96.9086 |

---

## get_business_confidence_index
Get the Business Confidence Index of a variety of countries: how optimistic manufacturers are about production, orders and stocks, an early sign of turning points in output.

The Business Confidence Index measures how optimistic manufacturers are about the months ahead. It answers how businesses themselves see production, orders and stocks developing, a survey reading that arrives before the hard data on output.

The OECD builds it from national business tendency surveys of the industry sector, which ask managers about recent and expected developments in production, orders and stocks of finished goods; the answers are balances of the shares of firms reporting a rise and a fall. The OECD harmonises these balances across countries and adjusts their amplitude so that each series oscillates around a long-run average of 100, monthly.

A value above 100, the long-run average, suggests more confidence in near future business performance than usual, and a value below it more pessimism than usual. The direction and the turning points matter more than the level: a fall from well above the long-run average is a warning even while the index still reads above it. It is used to monitor output growth and to anticipate turning points in economic activity, so it compares best with industrial production and the composite leading indicator of the same country, and with its own history. Santero and Westerlund (1996) study how such confidence indicators relate to changes in economic activity across OECD countries.

**Also known as:** BCI, business sentiment.

**References:**

- paper | [OECD, Business confidence index (BCI)](https://www.oecd.org/en/data/indicators/business-confidence-index-bci.html){:target="_blank"}
- paper | Santero, T. and Westerlund, N. (1996). "Confidence Indicators and Their Relationship to Changes in Economic Activity." OECD Economics Department Working Papers, No. 170.
- source | OECD, [Business confidence indicator](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_CLI&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_CLI, BCICP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Business Confidence Index.

**Notes:**

- The Business Confidence Index covers manufacturing, while services make up most of the output of advanced
economies, so it can miss a slowdown or recovery that starts elsewhere. Surveys record opinions, which can
react to news and politics without a change in orders, and the answers are qualitative balances: a reading
says how many firms see things improving, not by how much. The amplitude adjustment and the long-run average
are re-estimated as new data arrive, so recent values are revised, and the level of 100 is relative to a
country's own history, so it does not compare levels of confidence across countries.
- Close relatives are the consumer confidence index, the composite leading indicator, the industrial production
index, the capacity utilization and the supply chain pressure index.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2022-09-01', end_date='2023-03-01')

economics.get_business_confidence_index(countries=['Brazil', 'Canada', 'Costa Rica'])
```

Which returns:

|         |   Brazil |   Canada |   Costa Rica |
|:--------|---------:|---------:|-------------:|
| 2022-09 | 100.2    | 100.557  |      100.704 |
| 2022-10 |  99.8479 | 100.162  |      100.693 |
| 2022-11 |  99.5281 |  99.8368 |      100.689 |
| 2022-12 |  99.3767 |  99.541  |      100.708 |
| 2023-01 |  99.3373 |  99.2389 |      100.763 |
| 2023-02 |  99.3642 |  98.909  |      100.879 |
| 2023-03 |  99.4444 |  98.5588 |      101.063 |

---

## get_composite_leading_indicator
Get the Composite Leading Indicator (CLI) of a variety of countries: early signals of turning points in the business cycle, with values above 100 pointing to growth above the long-term trend.

The Composite Leading Indicator (CLI) is designed to give early signals of turning points in the business cycle, the fluctuation of economic activity around its long-term potential level. It shows short-term economic movements in qualitative rather than quantitative terms.

The OECD publishes it as a harmonised, amplitude-adjusted index at monthly frequency, oscillating around a long-run average of 100, for around 22 countries and aggregates.

A reading above 100 points to above-trend activity ahead and a reading below 100 to below-trend activity.

The CLI is read for its direction and turning points rather than its level: a reading below 100 that is still rising signals a recovery ahead, one above 100 that is falling a slowdown. The latest months are estimated from incomplete data and are revised, sometimes enough to change the signal, so a turning point is usually only confirmed after several months. It is used alongside business confidence and PMIs to anticipate changes in GDP growth by about six to nine months.

**Also known as:** CLI, leading economic indicator.

**References:**

- paper | [OECD, Composite leading indicator (CLI)](https://www.oecd.org/en/data/indicators/composite-leading-indicator-cli.html){:target="_blank"}
- source | OECD, [Composite leading indicator](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_CLI&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_CLI, LI)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Composite Leading Indicator.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2023-06-01', end_date='2023-12-01')

economics.get_composite_leading_indicator(countries=['United States', 'United Kingdom', 'Japan'])
```

Which returns:

|         |   United States |   United Kingdom |   Japan |
|:--------|----------------:|-----------------:|--------:|
| 2023-06 |         98.6692 |          98.2998 | 99.8519 |
| 2023-07 |         98.7456 |          98.5586 | 99.8473 |
| 2023-08 |         98.8022 |          98.7914 | 99.8444 |
| 2023-09 |         98.8351 |          99.0011 | 99.8342 |
| 2023-10 |         98.8582 |          99.1736 | 99.8154 |
| 2023-11 |         98.9029 |          99.3102 | 99.7915 |
| 2023-12 |         98.9852 |          99.4431 | 99.7713 |

---

## get_share_prices
Get the share price index of a variety of countries: how the prices of the shares traded on each country's stock exchanges move over time.

A share price index measures how the prices of the shares traded on a country's stock exchanges move over time. It answers how the stock market of a country has performed in its own currency, in a form that lines up with other monthly economic statistics.

Each country's index is a broad index of its common shares, usually compiled by its stock exchange from daily closing prices, and the monthly value is the average of the daily values. It is a price index: it follows the market value of the shares in the index and leaves out the dividends a return index would reinvest. The OECD publishes it with 2015 = 100, monthly by default or quarterly and yearly.

Share prices look ahead: they move with expected profits and with the discount rate investors apply, so they often turn before the economy does. Fama (1990) finds that the growth of production in the following year explains a large part of the variation in annual US stock returns. A level of 120 means prices are 20% above their 2015 average, so the index compares with its own history and, in growth rates, across countries.

**Also known as:** stock market index, equity index, market performance.

**References:**

- paper | [OECD, Share prices](https://www.oecd.org/en/data/indicators/share-prices.html){:target="_blank"}
- paper | Fama, E. F. (1990). "Stock Returns, Expected Returns, and Real Activity." The Journal of Finance, 45(4), 1089-1108.
- paper | Stock, J. H. and Watson, M. W. (2003). "Forecasting Output and Inflation: The Role of Asset Prices." Journal of Economic Literature, 41(3), 788-829.
- source | OECD, [Share prices](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_FINMARK&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_FINMARK, SHARE)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is quarterly when
the Economics class was initialized with quarterly=True and monthly otherwise.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Share Prices.

**Notes:**

- As a predictor of the economy the stock market is unreliable: Stock and Watson (2003) find that the
forecasting power of asset prices for output and inflation is unstable, working in some countries and periods
and not in others. The index leaves out dividends, which understates the return to investors, most of all in
markets with high dividend yields. It is nominal and in national currency, so inflation and the exchange rate
have to be taken out before comparing real returns across countries. Monthly averaging smooths and delays the
moves of daily prices. National indices are dominated by their largest companies, which may earn most of their
profits abroad, so the index can say more about a few sectors or the world economy than about the country.
- Close relatives are the Shiller stock market data, the long-run asset returns, the equity-bond yield gap, the
excess CAPE yield, the implied volatility and the consumer confidence index.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2013-01-01", end_date="2025-12-31")

economics.get_share_prices(countries=['Turkey', 'Belgium', 'Australia'], period='yearly')
```

Which returns:

|      |    Turkey |   Belgium |   Australia |
|:-----|----------:|----------:|------------:|
| 2013 |   96.6029 |   74.3936 |     92.3054 |
| 2014 |   93.2354 |   87.8382 |     98.611  |
| 2015 |  100      |  100      |    100      |
| 2016 |   95.6644 |   95.2324 |     96.0699 |
| 2017 |  122.746  |  101.514  |    105.648  |
| 2018 |  126.263  |   96.5515 |    109.205  |
| 2019 |  123.056  |   92.6847 |    117.326  |
| 2020 |  140.511  |   77.8758 |    111.188  |
| 2021 |  187.146  |   91.6789 |    130.475  |
| 2022 |  369.298  |   93.0484 |    128.367  |
| 2023 |  785.903  |   97.9468 |    131.286  |
| 2024 | 1190.71   |  106.289  |    143.996  |
| 2025 | 1272.13   |  115.355  |    154.686  |

---

## get_retail_sales
Get the advance retail sales (retail and food services) of the United States from the Census Bureau: what consumers spend in shops and restaurants each month.

Retail sales measure nominal spending at retail and food-service establishments, what consumers spend in shops and restaurants each month. As a monthly measure of consumer spending, it is one of the inputs of real-time (nowcast) GDP estimates such as the Federal Reserve Bank of Atlanta's GDPNow (Higgins, 2014).

The Census Bureau publishes the advance retail sales of the United States, in millions of US dollars, seasonally adjusted, covering retail trade and food services. FRED republishes the same figures.

The series is nominal, so its growth mixes volume and price changes together. Adjusted for inflation, the sales are deflated by the US Consumer Price Index for All Urban Consumers, all items, of the same month (see the consumer price index), in the money of its latest month, so their growth is the real change: the change in volume. The growth is taken of the deflated level, so the real growth equals (1 + nominal growth) / ($$1 + \text{CPI}$$ growth) - 1 over the same months.

The formula is as follows, with $$\text{CPI}_{\text{Latest}}$$ the index of the latest month:

$$
\text{Real Retail Sales} = \frac{\text{Retail Sales} \cdot \text{CPI}_{\text{Latest}}}{\text{CPI}}
$$

The growth to read is the change from the month before or the year before, since the advance estimate is revised in later releases and the latest month can change after publication.

**Also known as:** retail trade, consumer spending (proxy).

**References:**

- paper | Higgins, P. C. (2014). "GDPNow: A Model for GDP 'Nowcasting'." Federal Reserve Bank of Atlanta Working Paper 2014-7.
- source | FRED (Federal Reserve Bank of St. Louis), [Advance Retail Sales: Retail Trade and Food Services](https://fred.stlouisfed.org/series/RSAFS){:target="_blank"} (RSAFS)
- source | U.S. Census Bureau, [Advance Monthly Retail Trade and Food Services](https://www.census.gov/retail/marts/www/adv44X72.txt){:target="_blank"} (adv44X72)
- source | U.S. Bureau of Labor Statistics, [CPI-U, all items, not seasonally adjusted](https://data.bls.gov/timeseries/CUUR0000SA0){:target="_blank"} (CUUR0000SA0)
- source | Bank for International Settlements, [Consumer prices, United States](https://data.bis.org/topics/CPI){:target="_blank"} (WS_LONG_CPI)

**Args:**

- <u>inflation_adjusted (bool, optional):</u> Whether to return the sales deflated by the US
consumer price index (real sales, in the money of the index's latest month)
instead of the nominal sales; not available with point_in_time, as the latest
month's prices were not known before. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A single-column ("United States") DataFrame of total retail
and food services sales, in millions of dollars (of the latest month of the
consumer price index when adjusted for inflation).

**Notes:**

- The data comes from the Census Bureau directly without a FRED API key, and from FRED when a FRED API key is
set on the Economics class; both give the same figures.
- The consumer price index is not seasonally adjusted, so the real change is best read over 12 months (a lag
of 12), and a month without a published index, such as October 2025 or a month whose index is not released
yet, has no real value.
- The retail sales series covers retail trade and food services only, so it leaves out most spending on services,
which is a large part of household consumption.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2020-01-01',
    end_date="2025-12-31",
)

economics.get_retail_sales()
```

Which returns:

| Date       |   United States |
|:-----------|----------------:|
| 2025-08-01 |          700407 |
| 2025-09-01 |          700948 |
| 2025-10-01 |          700790 |
| 2025-11-01 |          705453 |
| 2025-12-01 |          706264 |

---

## get_industrial_production_index
Get the Industrial Production Index of the United States from the Federal Reserve's G.17 release: the real output of manufacturing, mining and utilities.

The Industrial Production Index measures the real output of manufacturing, mining, and electric and gas utilities in the United States. It answers how much the goods-producing part of the economy produces each month, a hard, quantity-based measure of physical production rather than a survey of sentiment.

The Federal Reserve publishes it monthly in its G.17 release, seasonally adjusted, as an index with 2017 = 100, and FRED republishes it; without a FRED key it comes from the Federal Reserve's own file, from 1919. The index combines several hundred individual series, from tonnes of steel to megawatt hours of electricity, weighted by each industry's value added. Where an industry's output cannot be counted directly, the Federal Reserve estimates it from inputs such as hours worked or electricity used.

The index rises in expansions and falls in recessions, and its monthly changes come out within weeks of the month's end. The NBER's Business Cycle Dating Committee counts it among the indicators it weighs most when it dates US recessions, alongside real personal income less transfers, nonfarm payroll employment, real personal consumption expenditures, real manufacturing and trade sales and employment as measured by the household survey. Its growth on the same month a year earlier compares with its own history; set against the capacity of the same industries it gives the capacity utilization.

**Also known as:** IP index, industrial output.

**References:**

- paper | Board of Governors of the Federal Reserve System, Industrial Production and Capacity Utilization (G.17), About: [https://www.federalreserve.gov/releases/g17/about.htm](https://www.federalreserve.gov/releases/g17/about.htm){:target="_blank"}
- paper | National Bureau of Economic Research, Business Cycle Dating Procedure: Frequently Asked Questions: [https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [Industrial Production: Total Index](https://fred.stlouisfed.org/series/INDPRO){:target="_blank"} (INDPRO)
- source | Federal Reserve Board, [G.17 Industrial Production, total index](https://www.federalreserve.gov/releases/g17/Current/ipdisk/ip_sa.txt){:target="_blank"} (B50001)

**Args:**

- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A single-column ("United States") DataFrame of the
Industrial Production Index (2017 = 100).

**Notes:**

- The data comes from the Federal Reserve's G.17 release directly without a FRED API key, and from FRED when a
FRED API key is set on the Economics class; both give the same figures.
- Industry, mining and utilities make up a small and shrinking share of the US economy, so the index can fall
while services carry the economy forward, and the reverse. Utilities' output follows the weather: a cold
winter or a hot summer moves it without any change in economic activity. Mining follows oil and gas drilling,
and through that the oil price. Estimates based on hours worked mix output with productivity. The figures are
revised in the following months and in an annual revision, which can change the path of recent years.
- Close relatives are the capacity utilization, the business confidence index, the nonfarm payrolls, the real
personal income, the national activity index and the recession indicator.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2020-01-01', end_date="2025-12-31")

economics.get_industrial_production_index()
```

Which returns:

| Date       |   United States |
|:-----------|----------------:|
| 2025-08-01 |         101.625 |
| 2025-09-01 |         101.668 |
| 2025-10-01 |         101.219 |
| 2025-11-01 |         101.034 |
| 2025-12-01 |         101.494 |

---

## get_capacity_utilization
Get the capacity utilization of industry: how much of its productive capacity is in use, a sign of slack or of inflationary pressure.

Capacity utilization is the share of the productive capacity of industry that is in use. Output close to capacity means firms have little slack: they raise prices sooner and invest to expand. A high utilization rate therefore points to inflationary pressure and future investment, while a low one points to slack and, with the output gap, to an economy producing below its potential. It moves with the business cycle alongside industrial production.

The Federal Reserve covers the United States (total industry, monthly) and Eurostat the euro area, the European Union and around 30 European countries (manufacturing, quarterly).

Both utilization rates are seasonally adjusted and a decimal fraction of capacity (0.764 for 76.4%).

The formula of the Federal Reserve's rate is as follows:

$$
\text{Capacity Utilization} = \frac{\text{Industrial Production Index}}{\text{Capacity Index}}
$$

A high share means little spare capacity, so price pressure tends to build, and a low share means slack. The two countries measure different things: the United States is industry's output over the Federal Reserve's estimate of sustainable maximum output, while the euro area is manufacturers' own answer on how full their capacity is, so read each against its own history.

**Also known as:** capacity utilisation, plant utilization, TCU, industrial slack.

**References:**

- paper | [Federal Reserve Board, Industrial Production and Capacity Utilization (G.17), About](https://www.federalreserve.gov/releases/g17/About.htm){:target="_blank"}
- paper | [European Commission, Business and consumer surveys](https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys_en){:target="_blank"}
- source | Federal Reserve Board, [G.17 Capacity Utilization, total industry](https://www.federalreserve.gov/releases/g17/Current/ipdisk/utl_sa.txt){:target="_blank"} (B50001)
- source | Eurostat, [Current level of capacity utilization in manufacturing](https://ec.europa.eu/eurostat/databrowser/view/ei_bsin_q_r2/default/table){:target="_blank"} (ei_bsin_q_r2, BS-ICU-PC)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data). Defaults to None, which is monthly when only the United States, the one
country published monthly, is requested and quarterly otherwise (and quarterly when the Economics
class was initialized with quarterly=True). With period='monthly' the other countries are left out
with a warning.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Capacity Utilization per country.

**Notes:**

- The rates are the publishers' own figures, published in percent and divided by 100 here.
- The quarterly US value is the average of its three months, for complete quarters only.
- How each publisher measures capacity utilization:
- The Federal Reserve for the United States (G.17 release, the source of FRED's TCU
series): the capacity utilization of total industry (manufacturing, mining and
electric and gas utilities), monthly from 1967. It is computed rather than
surveyed, as the industrial production index over the Federal Reserve's index
of capacity, the sustainable maximum output, which it estimates from industry
capacity data and surveys of plant utilization.
- Eurostat for the euro area, the European Union and around 30 European countries:
the capacity utilization of manufacturing from the quarterly business survey of
the Joint Harmonised EU Programme of Business and Consumer Surveys (indicator
BS-ICU-PC), quarterly from 1980. It is surveyed: manufacturers answer at what
percentage of full capacity their company operates in the first month of the
quarter, so the value of a quarter is known in that month.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2024-01-01', end_date='2026-09-30')

economics.get_capacity_utilization(
    countries=['United States', 'Euro Area', 'Germany', 'France']
)
```

Which returns:

|        |   United States |   Euro Area |   Germany |   France |
|:-------|----------------:|------------:|----------:|---------:|
| 2024Q1 |          0.7629 |       0.789 |     0.809 |    0.809 |
| 2024Q2 |          0.7664 |       0.787 |     0.797 |    0.807 |
| 2024Q3 |          0.76   |       0.777 |     0.779 |    0.816 |
| 2024Q4 |          0.7547 |       0.773 |     0.768 |    0.801 |
| 2025Q1 |          0.7599 |       0.772 |     0.768 |    0.815 |
| 2025Q2 |          0.7606 |       0.777 |     0.769 |    0.822 |
| 2025Q3 |          0.7618 |       0.779 |     0.772 |    0.825 |
| 2025Q4 |          0.7555 |       0.781 |     0.778 |    0.803 |
| 2026Q1 |          0.7556 |       0.778 |     0.776 |    0.809 |
| 2026Q2 |          0.7624 |       0.785 |     0.782 |    0.824 |
| 2026Q3 |          0.7649 |       0.782 |     0.782 |    0.821 |

---

## get_housing_starts
Get the housing starts (new privately-owned housing units started) of the United States from the Census Bureau, a leading indicator of construction and the housing market.

Housing starts count the new privately-owned housing units whose construction began in a month. They answer how much new housing builders are putting in the ground, the earliest hard reading of residential investment and of the housing market's response to mortgage rates and demand.

The Census Bureau estimates them in its Survey of Construction from a sample of building permits and of areas that issue no permits. A unit counts as started when excavation for the footings or foundation begins, and every unit in a multifamily building counts as started when the building does. The series is monthly, in thousands of units at a seasonally adjusted annual rate, so 1,350 means that a month's starts, at that pace for a whole year, would add 1.35 million homes. FRED republishes it; without a FRED key it comes from the Census Bureau's own file, from 1959.

Residential investment leads the broader business cycle: Leamer (2007) finds that it weakened before most post-war US recessions, which makes housing starts a leading indicator. Starts react quickly to mortgage rates, since higher borrowing costs price out marginal buyers and builders respond by starting fewer homes. They compare best with their own history, with building permits, house prices and mortgage rates, and with household formation, which sets how many homes the population needs over time.

**Also known as:** new residential construction.

**References:**

- paper | [U.S. Census Bureau, New Residential Construction, Methodology](https://www.census.gov/construction/nrc/methodology.html){:target="_blank"}
- paper | Leamer, E. E. (2007). "Housing IS the Business Cycle." NBER Working Paper 13428.
- source | FRED (Federal Reserve Bank of St. Louis), [New Privately-Owned Housing Units Started: Total Units](https://fred.stlouisfed.org/series/HOUST){:target="_blank"} (HOUST)
- source | U.S. Census Bureau, [New Residential Construction, housing units started](https://www.census.gov/construction/nrc/xls/starts_cust.xlsx){:target="_blank"} (`starts_cust`)

**Args:**

- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A single-column ("United States") DataFrame of new housing
starts, in thousands of units, seasonally adjusted annual rate.

**Notes:**

- The data comes from the Census Bureau directly without a FRED API key, and from FRED when a FRED API key is
set on the Economics class; both give the same figures.
- The monthly estimate of housing starts rests on a sample, and the Census Bureau's confidence intervals are
often wider than the change from one month to the next, so a single month's move is frequently not
statistically significant; several months together say more. Multifamily starts are lumpy, as one large
apartment complex moves the total, and weather can delay or advance the start of work. Starts count units, not
their size or value, and say nothing about whether they are finished: completions can lag starts by many
months, and in a downturn some projects stall. The estimates are revised in the following months and with the
seasonal factors.
- Close relatives are the 30-year mortgage rate, the house prices, the rent prices, the fixed investment and the
recession indicator.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2020-01-01',
    end_date="2025-12-31",
)

economics.get_housing_starts()
```

Which returns:

| Date       |   United States |
|:-----------|----------------:|
| 2025-08-01 |            1291 |
| 2025-09-01 |            1319 |
| 2025-10-01 |            1273 |
| 2025-11-01 |            1319 |
| 2025-12-01 |            1378 |

---

## get_real_personal_income
Get the real personal income excluding current transfer receipts of the United States from the Bureau of Economic Analysis: the income households earn, adjusted for inflation.

Real personal income excluding current transfer receipts is the income US households earn from wages, investments and proprietors' income, adjusted for inflation. It answers how much income the economy itself generates for households, leaving out what the government adds through benefits.

The Bureau of Economic Analysis publishes it monthly in its personal income release, and FRED republishes it; without a FRED key it comes from the BEA's own file, from 1959. Personal income is the wages, proprietors' income, rental income, interest and dividends that persons receive, plus transfers; this series subtracts the current transfer receipts and deflates the rest with the price index for personal consumption expenditures. It is in billions of chained 2017 dollars at a seasonally adjusted annual rate.

It deliberately leaves out government transfer payments (such as unemployment insurance and Social Security), so that it reflects the income generated by ongoing economic activity rather than the fiscal cushioning that automatically increases during a downturn. The NBER's Business Cycle Dating Committee counts it among the indicators it weighs most when it dates US recessions, alongside nonfarm payroll employment, industrial production, real personal consumption expenditures, real manufacturing and trade sales and employment as measured by the household survey. It compares with its own history, in growth rates, and with real consumption: when consumption grows faster for long, households save less or borrow more.

**Also known as:** RPI less transfers, NBER real income indicator.

**References:**

- paper | U.S. Bureau of Economic Analysis, NIPA Handbook: Concepts and Methods of the U.S. National Income and Product Accounts: [https://www.bea.gov/resources/methodologies/nipa-handbook](https://www.bea.gov/resources/methodologies/nipa-handbook){:target="_blank"}
- paper | National Bureau of Economic Research, Business Cycle Dating Procedure: Frequently Asked Questions: [https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [Real personal income excluding current transfer receipts](https://fred.stlouisfed.org/series/W875RX1){:target="_blank"} (W875RX1)
- source | U.S. Bureau of Economic Analysis, [Real personal income excluding current transfer receipts](https://apps.bea.gov/national/Release/TXT/NipaDataM.txt){:target="_blank"} (W875RX)

**Args:**

- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A single-column ("United States") DataFrame of real personal
income excluding current transfer receipts, in billions of chained 2017
dollars.

**Notes:**

- The data comes from the Bureau of Economic Analysis directly without a FRED API key, and from FRED when a
FRED API key is set on the Economics class; both give the same figures.
- Monthly figures move with one-off payments, such as special dividends, bonuses or a change in the timing of
farm subsidies, so a single month says little. The figures are revised in the following months and in the
BEA's annual and comprehensive updates, which can change the path of recent years substantially. Chained
dollars do not add up across components, and the base year changes with comprehensive updates. Leaving out
transfers can also mislead the other way: in a recession with large support payments, households' total income
can rise while this series falls.
- Close relatives are the household savings rate, the total consumption, the nonfarm payrolls, the industrial
production index, the recession indicator and the wage growth.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2020-01-01',
    end_date="2025-12-31",
)

economics.get_real_personal_income()
```

Which returns:

| Date       |   United States |
|:-----------|----------------:|
| 2025-08-01 |         16911.2 |
| 2025-09-01 |         16923.1 |
| 2025-10-01 |         16921.8 |
| 2025-11-01 |         16960.6 |
| 2025-12-01 |         16943.8 |

---

## get_recession_indicator
Get the NBER-based US recession indicator: 1 in the months the National Bureau of Economic Research dates as a recession and 0 otherwise.

The NBER recession indicator is the US business-cycle chronology of the Business Cycle Dating Committee of the National Bureau of Economic Research (NBER), as a monthly series: 1 during the months of an NBER-dated recession and 0 otherwise. It answers whether the United States was in recession in a given month, the reference against which other indicators are judged.

The NBER defines a recession as a significant decline in economic activity that is spread across the economy and that lasts more than a few months, judged on its depth, diffusion and duration. The Committee determines recession dates retrospectively from a broad set of indicators: real personal income less transfers, nonfarm payroll employment, real personal consumption expenditures, real manufacturing and trade sales, employment as measured by the household survey and industrial production, and on a quarterly basis real GDP and real gross domestic income. It does not use the rule of thumb of two consecutive quarters of negative GDP growth.

The series serves as the recession label to backtest whether other indicators lead, lag or coincide with recessions, from the yield curve slope to the Sahm rule, and to condition returns or other data on the phase of the cycle.

**Also known as:** USREC, NBER recession dummy, business cycle indicator.

**References:**

- paper | National Bureau of Economic Research, Business Cycle Dating Procedure: Frequently Asked Questions: [https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [NBER based Recession Indicators for the United States](https://fred.stlouisfed.org/series/USREC){:target="_blank"} (USREC)
- source | National Bureau of Economic Research, [US Business Cycle Expansions and Contractions](https://data.nber.org/cycles/business_cycle_dates.json){:target="_blank"} (`business_cycle_dates`)

**Args:**

- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A single-column ("United States") DataFrame, 1 during
NBER-dated recession months and 0 otherwise.

**Notes:**

- Without a FRED API key the data is built from the NBER's business cycle dates directly, the way FRED builds
USREC, which gives the same figures. When a FRED API key is set on the Economics class, it comes from FRED.
- Close relatives are the Sahm rule, the yield curve recession probability, the yield curve slope, the nonfarm
payrolls, the industrial production index and the real personal income.
- The NBER recession indicator runs from the month after a business cycle peak through the trough month, the way
FRED builds its USREC series; FRED republishes it, and without a FRED key it is built from the NBER's own dates.
- The NBER recession dates are announced long after the fact: the Committee waits until there is no doubt, and its
announcements have come between four and 21 months after the turning point. A backtest that uses the indicator
as if it were known in real time therefore looks ahead, as the last months of the series stay 0 until a peak is
announced. The NBER recession series is monthly and binary, so it does not show how deep a recession is, and a
recession as short as the two months of 2020 counts the same as a long one. It covers only the United States;
other countries have their own committees or none.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2020-01-01', end_date="2025-12-31")

economics.get_recession_indicator()
```

Which returns:

| Date       |   United States |
|:-----------|----------------:|
| 2025-08-01 |               0 |
| 2025-09-01 |               0 |
| 2025-10-01 |               0 |
| 2025-11-01 |               0 |
| 2025-12-01 |               0 |

---

## get_supply_chain_pressure_index
Get the Global Supply Chain Pressure Index (GSCPI) of the Federal Reserve Bank of New York: how strained global supply chains are, in standard deviations from their average, monthly from 1998.

The Global Supply Chain Pressure Index (GSCPI) of the Federal Reserve Bank of New York measures how strained global supply chains are, monthly from 1998.

The GSCPI combines 27 series. Shipping costs come from the Baltic Dry Index, the Harpex index of container ship charter rates and the US Bureau of Labor Statistics air freight price indices; the rest are the delivery times, backlogs and purchased stocks of the manufacturing purchasing managers' surveys of the euro area, China, Japan, South Korea, Taiwan, the United Kingdom and the United States.

The index is the first principal component of the series after removing the part explained by demand, measured in standard deviations from its average: zero is the average pressure and 1 is one standard deviation above it. It is not a rate, so it is not a decimal fraction. The index peaked in December 2021 at more than four standard deviations, when the reopening after COVID-19 met congested ports.

A rise is more strain on supply chains, which tends to reach goods prices with a lag, and not a sign of stronger activity. Its monthly values move with the survey and freight inputs, so a single month is read against the trend of the index.

**Also known as:** GSCPI, supply chain pressure, supply chain index, shipping and delivery pressure.

**References:**

- paper | Benigno, G., di Giovanni, J., Groen, J. J. J., & Noble, A. I. (2022). The GSCPI: A New Barometer of Global Supply Chain Pressures. Federal Reserve Bank of New York Staff Reports, 1017. [https://www.newyorkfed.org/research/staff_reports/sr1017](https://www.newyorkfed.org/research/staff_reports/sr1017){:target="_blank"}
- source | Federal Reserve Bank of New York, [Global Supply Chain Pressure Index](https://www.newyorkfed.org/research/policy/gscpi){:target="_blank"} (GSCPI)

**Args:**

- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The index in standard deviations from its average, indexed by month
with a "World" column.

**Notes:**

- The New York Fed re-estimates the whole history with every release, so past months can change slightly.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-05-01', end_date='2026-10-31')

economics.get_supply_chain_pressure_index()
```

Which returns:

|         |   World |
|:--------|--------:|
| 2026-05 |  1.8017 |
| 2026-06 |  1.2026 |
| 2026-07 |  0.9511 |
| 2026-08 |  1.271  |
| 2026-09 |  1.3612 |
| 2026-10 |  1.2619 |

---

## get_national_activity_index
Get the Chicago Fed National Activity Index (CFNAI): whether the US economy grows faster or slower than its trend, monthly from 1967, with its three-month moving average and diffusion index.

The Chicago Fed National Activity Index (CFNAI) shows whether the US economy grows faster or slower than its trend, monthly from 1967.

The CFNAI is a weighted average of 85 monthly indicators of US economic activity in four groups: production and income; employment, unemployment and hours; personal consumption and housing; and sales, orders and inventories.

The CFNAI is the common factor of the indicators, as Stock and Watson built it, with each indicator made stationary and standardized, so the index is in standard deviations: zero is growth at the trend rate, a positive value growth above trend and a negative value growth below it.

The formula is as follows, with $$\text{Weight}_{i}$$ the weight and $$\text{Indicator}_{i}$$ the standardized value of each of the 85 indicators, and CFNAI(t-1) the index of the month before:

$$
\text{CFNAI} = \sum_{i=1}^{85} \text{Weight}_{i} \cdot \text{Indicator}_{i}
$$

$$
\text{Three Month Moving Average} = \frac{\text{CFNAI} + \text{CFNAI}_{t-1} + \text{CFNAI}_{t-2}}{3}
$$

Since the monthly index is volatile, the Chicago Fed reads its three-month moving average: values below -0.70 have historically come with economic contractions, and values above +0.70 more than two years into an expansion with rising inflation. The diffusion index, also averaged over three months, measures how widely a change in the index is spread over its 85 indicators; values below -0.35 have historically come with contractions.

**Also known as:** CFNAI, CFNAI-MA3, Chicago Fed National Activity Index, national activity.

**References:**

- paper | [Federal Reserve Bank of Chicago, About the Chicago Fed National Activity Index (CFNAI)](https://www.chicagofed.org/research/data/cfnai/about){:target="_blank"}
- paper | Stock, J. H., & Watson, M. W. (1999). Forecasting Inflation. Journal of Monetary Economics, 44(2), 293-335.
- source | FRED (Federal Reserve Bank of St. Louis), [Chicago Fed National Activity Index](https://fred.stlouisfed.org/series/CFNAI){:target="_blank"} (CFNAI)
- source | FRED (Federal Reserve Bank of St. Louis), [Chicago Fed National Activity Index: Three Month Moving Average](https://fred.stlouisfed.org/series/CFNAIMA3){:target="_blank"} (CFNAIMA3)
- source | FRED (Federal Reserve Bank of St. Louis), [Chicago Fed National Activity Index: Diffusion Index](https://fred.stlouisfed.org/series/CFNAIDIFF){:target="_blank"} (CFNAIDIFF)

**Args:**

- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history from 1967, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The index ("CFNAI"), its three-month moving average ("CFNAI-MA3") and the
diffusion index ("Diffusion Index"), in standard deviations, indexed by month.

**Notes:**

- The data is the Federal Reserve Bank of Chicago's, retrieved from FRED, which republishes it with
attribution to the Chicago Fed; it requires a FRED API key. The index is revised every month as the
underlying indicators are.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2026-05-01', end_date='2026-10-31', fred_api_key="your_fred_api_key"
)

economics.get_national_activity_index()
```

Which returns:

|         |   CFNAI |   CFNAI-MA3 |   Diffusion Index |
|:--------|--------:|------------:|------------------:|
| 2026-05 |   -0.08 |       -0.03 |              0.03 |
| 2026-06 |    0.03 |        0.02 |              0.11 |
| 2026-07 |    0.13 |        0.02 |              0.13 |
| 2026-08 |   -0.13 |        0.01 |              0.08 |
| 2026-09 |    0.05 |        0.01 |              0.04 |
| 2026-10 |   -0.06 |       -0.05 |             -0.02 |

---

## get_gdp_nowcast
Get the Atlanta Fed's GDPNow nowcast: the US real GDP growth of the running quarter as the data released so far point to, before the Bureau of Economic Analysis publishes it.

GDPNow is the Federal Reserve Bank of Atlanta's nowcast of US real GDP growth in the running quarter: the growth the data released so far point to, before the Bureau of Economic Analysis (BEA) publishes it. It forecasts each of the 13 subcomponents of GDP the BEA adds up (such as consumer spending on goods and services, business investment, residential investment, government spending, net exports and inventories) from the monthly data released during the quarter, with a dynamic factor model and bridge equations, and aggregates them as the BEA does (a bottom-up nowcast).

It is updated six or seven times a month after major releases, so the latest quarter changes until the BEA's advance estimate; for a quarter the BEA has published, the value is the final nowcast before that estimate. It is a model estimate, not an official forecast of the Atlanta Fed.

The nowcast is an annualized rate, so 0.025 is 2.5% a year for that quarter and not the growth over the quarter, and it compares with the BEA's advance estimate only once that estimate is out.

**Also known as:** GDPNow, GDP nowcast, Atlanta Fed GDPNow, real-time GDP estimate.

**References:**

- paper | Higgins, P. C. (2014). GDPNow: A Model for GDP "Nowcasting". Federal Reserve Bank of Atlanta Working Paper 2014-7.
- source | FRED (Federal Reserve Bank of St. Louis), [GDPNow (Federal Reserve Bank of Atlanta)](https://fred.stlouisfed.org/series/GDPNOW){:target="_blank"} (GDPNOW)

**Args:**

- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history from 2011, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The nowcast of the seasonally adjusted annualized growth rate of real GDP as a decimal, indexed
by quarter with a single "United States" column.

**Notes:**

- The data is the Federal Reserve Bank of Atlanta's, retrieved from FRED, which republishes it with
attribution to the Atlanta Fed; it requires a FRED API key.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2025-07-01', end_date='2026-12-31', fred_api_key="your_fred_api_key"
)

economics.get_gdp_nowcast()
```

Which returns:

|        |   United States |
|:-------|----------------:|
| 2025Q3 |          0.0347 |
| 2025Q4 |          0.0424 |
| 2026Q1 |          0.0124 |
| 2026Q2 |          0.0154 |
| 2026Q3 |          0.0327 |
| 2026Q4 |          0.031  |

---

## get_chokepoint_transits
Get IMF PortWatch's daily ship transits through the world's maritime chokepoints from 2019: how much shipping passes the Strait of Hormuz, the Suez Canal and 26 other straits and canals.

Maritime chokepoints are the straits and canals most of the world's shipping has to pass, such as the Strait of Hormuz, the Suez Canal, the Bab el-Mandeb Strait, the Panama Canal, the Malacca Strait and the Bosporus. IMF PortWatch counts the ships passing 28 of them every day from 2019. For each chokepoint and day it gives the number of ships that passed it (transits) or the estimated cargo they carried (trade volume, in metric tons), by ship category: Container, Dry Bulk, General Cargo, Ro-Ro and Tanker, with Cargo (all but tankers) and Total.

The transits show disruptions to trade as they happen, weeks before trade statistics are published. Tankers through the Strait of Hormuz fell from 36 on 28 February 2026 to 5 on 1 March, and when ships avoided the Red Sea, the monthly transits of the Bab el-Mandeb Strait fell from 2,438 in October 2023 to 1,013 in February 2024 while those around the Cape of Good Hope rose from 1,561 to 2,487.

**Also known as:** shipping traffic, strait of Hormuz tanker traffic, Suez Canal transits, Red Sea shipping, maritime trade disruptions, oil flows.

**References:**

- source | IMF PortWatch (UN Global Platform), [Daily Chokepoint Transit Calls and Trade Volume Estimates](https://portwatch.imf.org/pages/chokepoints){:target="_blank"} (Daily_Chokepoints_Data)

**Args:**

- <u>chokepoints (str &#124; list[str] &#124; None, optional):</u> The chokepoints, e.g. "Strait
of Hormuz" or ["Suez Canal", "Cape of Good Hope"], in any casing; a part of
a name that identifies one chokepoint, such as "Hormuz" or "Suez", works
too. Defaults to None, which returns all of them.
- <u>measure (str, optional):</u> What is counted. Options are: "transits" (the number of ships),
"trade_volume" (the estimated cargo they carried in metric tons). Defaults to "transits".
- <u>period (str, optional):</u> The frequency of the data, the sum over each period. Options are: "daily"
(daily data), "weekly" (weekly data), "monthly" (monthly data), "quarterly" (quarterly data),
"yearly" (yearly data). Defaults to "daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>growth (bool, optional):</u> Whether to calculate the growth. Defaults to False.
- <u>lag (int, optional):</u> The lag in periods for the growth, e.g. 12 with monthly
data for the change over a year. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result.
Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The transits or trade volumes by day (or period), with a column
per ship category, and per chokepoint and ship category when there are several
chokepoints.

**Notes:**

- Sources: UN Global Platform; IMF PortWatch (portwatch.imf.org).
- Arslanalp, S., Koepke, R. and Verschuur, J. (2021). "Tracking Trade from Space:
An Application to Pacific Island Countries." IMF Working Paper No. 2021/225.
- The days are in Coordinated Universal Time (UTC).
- With a period, the days are summed by week (Monday to Sunday), month, quarter or year. Only complete periods
are returned, since PortWatch adds the latest days once a week.
- PortWatch reads the transits from the Automatic Identification System (AIS) signals ships broadcast, as
collected by satellites for the UN Global Platform. A ship is counted when it crosses a chokepoint's boundary,
once per transit and not again within 48 hours. Its trade volume is its deadweight tonnage (the most it can
carry) times its load factor, which PortWatch estimates from the ship's draft and dimensions. It is an estimate:
on a day with few transits it can be zero while ships passed.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2026-02-24", end_date="2026-03-03")

economics.get_chokepoint_transits(chokepoints="Strait of Hormuz", show_columns=["Tanker", "Cargo", "Total"])
```

Which returns:

|            |   Tanker |   Cargo |   Total |
|:-----------|---------:|--------:|--------:|
| 2026-02-24 |       49 |      44 |      93 |
| 2026-02-25 |       59 |      57 |     116 |
| 2026-02-26 |       45 |      44 |      89 |
| 2026-02-27 |       37 |      27 |      64 |
| 2026-02-28 |       36 |      21 |      57 |
| 2026-03-01 |        5 |      15 |      20 |
| 2026-03-02 |        1 |       3 |       4 |
| 2026-03-03 |        1 |       3 |       4 |

---

## get_economic_calendar
Get the scheduled releases of economic data for every country, such as inflation, employment, GDP and central bank decisions, with the consensus estimate and the actual value.

The economic calendar lists the scheduled releases of economic data, such as inflation, employment, GDP and central bank decisions. Each release comes with its previous value, the consensus estimate and, once published, the actual value and the change. The estimate versus the actual value is what moves markets: a release far from the consensus tends to cause the largest reaction. The impact rates how much a release usually moves the market (Low, Medium or High).

The calendar comes from FinancialModelingPrep and covers well over a hundred countries, from 2013 for most of them, so it is best narrowed down by date range, country, currency, impact or event. Filtering on the PMI events gives the latest purchasing managers' indices with their consensus, figures that are otherwise only available as licensed data.

As time series, the releases give the actual value of every event by the period it covers, with the consensus estimate next to it. The series can be analysed further with the Econometrics class, for example how unusual the latest value is or how long it has been above or below zero.

Releases quoted in percent are decimals, so 4.1% is stored as 0.041, while survey levels such as the PMI and the confidence indices keep their points. The change column is in the unit of the value it changes, so compare a release only with earlier values of the same event.

**Also known as:** economic calendar, macro calendar, economic releases.

**References:**

- source | FinancialModelingPrep, [Economic Data Releases Calendar](https://site.financialmodelingprep.com/developer/docs/stable/economics-calendar){:target="_blank"} (economic-calendar)

**Args:**

- <u>start_date (str, optional):</u> The start date of the releases. Defaults to None, which
uses this instance's start_date when it was given.
- <u>end_date (str, optional):</u> The end date of the releases. Defaults to None, which uses
this instance's end_date when it was given, otherwise today.
- <u>countries (str &#124; list[str], optional):</u> The countries to keep, as names (e.g.
"United States", "Germany", "Euro Area") or codes (e.g. "US", "DE", "EU").
Defaults to None, which keeps every country.
- <u>currencies (str &#124; list[str], optional):</u> The currencies to keep, e.g. "USD" or
["USD", "EUR"]. Defaults to None, which keeps every currency.
- <u>impact (str &#124; list[str], optional):</u> The market impact to keep, one or a list of them. Options
are: "Low" (low impact), "Medium" (medium impact), "High" (high impact), "All" (every
release). Defaults to None, which keeps every release.
- <u>events (str &#124; list[str], optional):</u> Parts of event names to keep, matched without
regard to case, e.g. "PMI" for every purchasing managers' index or ["CPI",
"Unemployment"]. Defaults to None, which keeps every event.
- <u>as_series (bool, optional):</u> Whether to return the Actual and Estimate of every
event as time series by the period they cover, with (Country, Event) columns,
instead of the releases by date. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The economic data releases, indexed by the local date and time of each
release, or as time series the values of every event by the period they cover.

**Notes:**

- The "Unit" column gives the unit of each release. The "Previous" value is the source's own and can differ
from the Actual of the release before it, for example after a revision. The first release of a series is the
first period of its time series.
- As time series there is a column per country and event, with the consensus as "<event> Estimate". The
calendar only names the period in the event, such as "Producer Price Index YoY (Oct)", so the period is read
from it: a month, a quarter "(Q3)", the day a weekly figure ends "(Oct/10)", a year "(2026)" or, for an
event without one (an interest rate decision), the day of the release. The year is that of the release, or
the year before when the period starts after the release month (a December figure released in January).
- Several releases of the same period, such as a flash estimate and the final figure, keep the latest one
published. A figure published for two consecutive periods on the same day, such as China's January and
February trade figures, is one release of both and is kept once, under the later period (February), leaving
January empty; a release without a period, of an event that otherwise has one, is left out.
- The index is monthly for monthly events, quarterly for quarterly ones and daily, at the last day of each
period, when events of different frequencies are combined.
- Without a start date and end date the dates this Economics instance was created with are used, and without
those the last 90 days. The endpoint returns at most 90 days per request, so a longer range is retrieved in
90-day windows. This requires a FinancialModelingPrep API key, passed when initializing.
- Each release is dated by the local date and time of its country, in the time zone of its capital (New York for
the United States, Luxembourg for the euro area), as it is announced there: Japan's GDP at 8:50 on a Monday in
Tokyo is on that Monday, although it is still Sunday in UTC. The start and end date select those local dates.
- Releases quoted in percent, such as an inflation or unemployment rate, are decimals, as is the change, so an
unemployment rate of 4.1% is 0.041. Releases in other units, such as thousands of jobs or index points, keep
their values, as do survey levels such as PMIs and confidence indices, which the calendar sometimes labels "%"
as well. The currency is that of the market a release concerns, not the unit of its value: China's balance of
trade is in US dollars while its row shows CNY (the yuan figure is the separate "Balance of Trade Yuan").

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(api_key="FINANCIAL_MODELING_PREP_KEY", end_date="2025-12-31")

economic_calendar = economics.get_economic_calendar(
    start_date="2026-09-01",
    end_date="2026-09-30",
    countries=["United States", "Euro Area"],
    impact="High",
)

economic_calendar[["Country", "Event", "Previous", "Estimate", "Actual"]].head()
```

Which returns:

| Date                | Country       | Event                              |   Previous |   Estimate |   Actual |
|:--------------------|:--------------|:-----------------------------------|-----------:|-----------:|---------:|
| 2026-09-01 09:45:00 | United States | S&P Global Manufacturing PMI (Aug) |     53.9   |       53.2 |   53.9   |
| 2026-09-01 10:00:00 | United States | ISM Manufacturing PMI (Aug)        |     55.6   |       55.2 |   54.6   |
| 2026-09-01 10:00:00 | United States | JOLTs Job Openings (Jul)           |      7.182 |        7.3 |    7.271 |
| 2026-09-03 09:45:00 | United States | S&P Global Services PMI (Aug)      |     54.6   |       56.8 |   56.5   |
| 2026-09-03 10:00:00 | United States | ISM Services PMI (Aug)             |     54.1   |       54.3 |   55.4   |

---

## get_commodity_forward_curve
Get the futures curve of a commodity from Yahoo Finance: the daily closing (settlement) price of each of its nearest dated contracts, the price the market sets for delivery in each month.

A futures curve shows the prices the market sets today for delivery of a commodity in each of the coming months. Each point is the daily closing (settlement) price of one dated contract, such as crude oil's December 2026 and January 2027 contracts, rather than a single continuous or spot price.

The prices come from Yahoo Finance.

The shape of the curve, contango or backwardation, is what a single spot price series cannot reveal. It is what a Schwartz-Smith (2000) two-factor commodity price model needs to back out the term structure of the convenience yield under the risk-neutral (Q) measure.

The curve can be read in two ways. By default each column is a contract listed today, so a past date shows how those contracts traded then, not the curve as it stood that day. The generic curve instead takes the positions on each day's curve: the front (the nearest contract that has not expired on that day), +1, +2 and so on, rolling to the next contract the day after the front's last trading day.

**Also known as:** futures term structure, futures curve, generic futures.

**References:**

- paper | Schwartz, E. and Smith, J. E. (2000). "Short-Term Variations and Long-Term Dynamics in Commodity Prices." Management Science, 46(7), 893-911.
- source | Yahoo Finance, [futures contracts on NYMEX, COMEX and CBOT](https://finance.yahoo.com/markets/commodities/){:target="_blank"} (CL, NG, GC, SI, HG, ZC, ZW, ZS; e.g. CLZ26.NYM)

**Args:**

- <u>commodity (str &#124; list[str] &#124; None, optional):</u> The commodity, or a list of them, to retrieve the curve for.
Options are: "Crude Oil" (WTI crude oil), "Natural Gas" (Henry Hub natural gas), "Gold" (gold),
"Silver" (silver), "Copper" (copper), "Corn" (corn), "Wheat" (wheat), "Soybeans" (soybeans). Defaults
to None, which retrieves every one of them.
- <u>contracts (int, optional):</u> The number of contracts to return, the nearest
listed ones from the current month on, or with generic the
number of positions (the front included). Defaults to 12.
- <u>generic (bool, optional):</u> Whether the columns are the positions on
each day's curve (Front, +1, +2, ...) instead of the contracts listed
today. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>growth (bool, optional):</u> Whether to return the change of each column instead
of the price. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The number of trading days to calculate the
change over. Defaults to 1.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

InvalidArgumentError: If the commodity is not one of the supported names.

**Returns:**

pd.DataFrame: A DataFrame indexed by date, with one column per contract
labeled by its delivery month (e.g. "2026-12"), containing that
contract's daily closing price over its trading life, or with
generic one column per position ("Front", "+1", ...). Columns are NaN
outside the date range the contract actually traded in. With a list of
commodities (or none given), the columns are the commodity and the contract.

**Notes:**

- Not every commodity has a listed contract for every calendar month (grains in particular only trade
specific delivery months), and the contracts of the first months may already have expired (for crude oil
the current month's contract and, late in the month, the next month's). Those months are skipped and later
months are tried instead, until the requested number of contracts is found.
- The last trading days follow the CME Group contract specifications on the US exchange calendar.
- Yahoo Finance only publishes the contracts that still trade: a contract's history disappears once it
expires, and no free source publishes it (FinancialModelingPrep has the continuous front contract only). On
a past date the positions of the contracts that have expired since are therefore NaN rather than filled with
another contract: for crude oil on 2026-09-15 the front (October 2026) and +1 (November 2026) are NaN and +2
is the December 2026 contract. The further back the date, the more positions are NaN, until none is left
about as many months back as there are contracts.
- The growth is the change of each column over the lag in trading days: that of a contract or, on the generic
curve, that of a position, which compares two contracts across a roll.
- The positions of the generic futures curve are the generic or nearby series, CL1, CL2 and so on in Bloomberg
notation. A position is a rank on the curve, not a constant maturity: the front's time to expiry shortens each
day and jumps at the roll, as no price is interpolated.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-10-13', end_date='2026-10-23')

economics.get_commodity_forward_curve(
    "Crude Oil", contracts=4, generic=True
)
```

Which returns:

| Date       |   Front |     +1 |    +2 |    +3 |
|:-----------|--------:|-------:|------:|------:|
| 2026-10-13 |         |  93.17 | 92.23 | 91.15 |
| 2026-10-14 |         |  93.9  | 92.83 | 91.53 |
| 2026-10-15 |         |  96.5  | 94.89 | 93.02 |
| 2026-10-16 |         |  99.02 | 97.44 | 95.48 |
| 2026-10-19 |         |  98.54 | 96.67 | 94.69 |
| 2026-10-20 |         |  97.82 | 96.02 | 94.05 |
| 2026-10-21 |   97.15 |  95.46 | 93.71 | 91.99 |
| 2026-10-22 |   99.47 |  97.52 | 95.35 | 93.08 |
| 2026-10-23 |  103.27 | 100.94 | 98.36 | 95.68 |

---

## get_commodity_term_structure
Get the term structure of a commodity futures curve per day: whether the curve is in backwardation, contango or flat, with the 12-month calendar spread, the annualised roll yield and the return of rolling the front into the next contract.

The term structure of a commodity futures curve is the way its prices change with the delivery date. A curve is in backwardation when the nearer contracts are more expensive than the later ones, in contango when they are cheaper, and flat in between. The shape tells what a long position earns from rolling its contracts, apart from any change in the price itself.

The front contract is compared with the far contract, the furthest one delivering less than 12 months after the front: the last contract of the 12-month strip that starts with it. For a December 2026 front of a monthly listed commodity (crude oil, natural gas, the metals) that is the November 2027 contract, 11 months later, and for corn's December 2026 front the September 2027 contract, 9 months later.

The formula is as follows, with Months the months between the front and the far contract:

$$
\text{Spread} = \text{Front} - \text{Far}
$$

$$
\text{Slope} = \frac{\text{Far}}{\text{Front}} - 1
$$

$$
\text{Roll Yield} = \frac{\ln\left(\frac{\text{Front}}{\text{Far}}\right) \cdot 12}{\text{Months}}
$$

$$
\text{Roll Return} = \frac{\text{Front}}{\text{Next}} - 1
$$

The spread follows the exchange quote of a calendar spread, nearby minus deferred, so it is positive in backwardation and its widest backwardation is its maximum. The slope is the percentage the far contract lies above the front, negative in backwardation.

**Also known as:** calendar spread, roll yield, roll return.

**References:**

- paper | Fama, E. F., and French, K. R. (1987). "Commodity Futures Prices: Some Evidence on Forecast Power, Premiums, and the Theory of Storage." Journal of Business, 60(1), 55-73.
- paper | Erb, C. B., and Harvey, C. R. (2006). "The Strategic and Tactical Value of Commodity Futures." Financial Analysts Journal, 62(2), 69-97.
- paper | Szymanowska, M., De Roon, F., Nijman, T., and Van den Goorbergh, R. (2014). "An Anatomy of Commodity Futures Risk Premia." Journal of Finance, 69(1), 453-482.

**Args:**

- <u>commodity (str &#124; list[str] &#124; None, optional):</u> The commodity, or a list of them. Options are: "Crude Oil"
(WTI crude oil), "Natural Gas" (Henry Hub natural gas), "Gold" (gold), "Silver" (silver), "Copper"
(copper), "Corn" (corn), "Wheat" (wheat), "Soybeans" (soybeans). Defaults to None, which retrieves
every one of them.
- <u>generic (bool, optional):</u> Whether the front and far contract are
those of each day's curve, instead of today's. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Raises:**

InvalidArgumentError: If the commodity is not one of the supported names.

**Returns:**

pd.DataFrame: Per date the Front Contract, Next Contract and Far Contract
(delivery months), their prices Front, Next and Far, the Months between the front
and far contract, the Spread, Slope, Roll Yield and Roll Return (decimals) and the Structure ("Backwardation", "Contango" or "Flat" when
the front and far contract trade at the same price). With a list
of commodities (or none given), the columns are the commodity and the field.

**Notes:**

- Yahoo Finance drops a contract once it expires, so on the days whose front has expired since, Front, the
Spread, Slope, Roll Yield and Roll Return are NaN while Front Contract names the contract.
- The roll yield is the annualised log basis of Fama and French (1987) and Szymanowska, De Roon, Nijman and Van
den Goorbergh (2014): the continuously compounded yearly return a long position earns from the shape of the
curve alone, positive in backwardation and negative in contango.
- The roll return is the simple return of one roll, not annualised (Erb and Harvey, 2006): what a long position
earns by selling the front and buying the next contract when the curve keeps its shape until the next contract
becomes the front. It is positive in backwardation and negative in contango, and covers the months between the
front and the next contract (one for crude oil, two or three for corn and the other grains).
- By default the front of each day is the nearest contract that had not expired on that day (see the generic
curve of the commodity forward curve), so the spread is a time series of the curve as it stood each day.
Without the generic curve, today's front and far contract are taken on every day (December 2026 against
November 2027 for crude oil): a fixed calendar spread with its full history.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-11-23', end_date='2026-11-27')

economics.get_commodity_term_structure("Crude Oil")
```

Which returns:

| Date       | Front Contract   |   Front | Next Contract   |   Next | Far Contract   |   Far |   Months |   Spread |   Slope |   Roll Yield |   Roll Return | Structure     |
|:-----------|:-----------------|--------:|:----------------|-------:|:---------------|------:|---------:|---------:|--------:|-------------:|--------------:|:--------------|
| 2026-11-23 | 2027-01          |   80.17 | 2027-02         |  79.07 | 2027-12        | 70.47 |       11 |     9.7  | -0.121  |       0.1407 |        0.0139 | Backwardation |
| 2026-11-24 | 2027-01          |   82.05 | 2027-02         |  81.07 | 2027-12        | 71.71 |       11 |    10.34 | -0.126  |       0.1469 |        0.0121 | Backwardation |
| 2026-11-25 | 2027-01          |   83.68 | 2027-02         |  82.35 | 2027-12        | 72.06 |       11 |    11.62 | -0.1389 |       0.1631 |        0.0162 | Backwardation |
| 2026-11-27 | 2027-01          |   83.08 | 2027-02         |  81.96 | 2027-12        | 72.08 |       11 |    11    | -0.1324 |       0.1549 |        0.0137 | Backwardation |

---

## get_renewable_energy
Get the renewable energy share of a variety of countries: how much of their primary energy supply comes from renewable sources.

Renewable energy is the contribution of renewables to total primary energy supply (TPES). It answers how much of the energy a country uses comes from renewable sources rather than fossil fuels or nuclear power, a core measure of the energy transition.

Renewables cover hydropower (without pumped storage), geothermal, solar, wind, tide and wave energy, and the biofuels: wood and other solid biomass, liquid biofuels such as ethanol and biodiesel, biogas and the renewable part of the municipal waste that is burned for heat or power. The OECD publishes the indicator yearly, from the energy balances of the International Energy Agency, as the renewable share of total primary energy supply, a decimal fraction (0.0872 for 8.72%).

A rising share shows renewables replacing fossil fuels in the energy mix, and it compares with the country's own history and with the targets countries set themselves, many of which are defined on other bases. The share depends on natural endowments, such as rivers for hydropower, as much as on policy.

**Also known as:** clean energy, green energy, renewable energy share.

**References:**

- paper | [OECD, Renewable energy](https://www.oecd.org/en/data/indicators/renewable-energy.html){:target="_blank"}
- paper | [International Energy Agency, World Energy Balances](https://www.iea.org/data-and-statistics/data-product/world-energy-balances){:target="_blank"}
- source | OECD, [How's Life? Well-being, renewable energy share of total energy supply](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_HSL%40DF_HSL_FWB&df[ag]=OECD.WISE.WDP){:target="_blank"} (DSD_HSL@DF_HSL_FWB, 12_10)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Renewable Energy Percentage.

**Notes:**

- In the renewable energy share, primary energy counts wind, solar and hydro at the electricity they produce,
while fuels count at their full heat content, most of which is lost when they are burned to make electricity;
the International Energy Agency's energy balances follow this physical energy content method. A unit of
renewable electricity therefore weighs less in the share than the fossil fuel it replaces, so the share
understates the role of renewables in electricity or in final energy use. Solid biofuels such as wood count as
renewable whether or not the forests regrow, and in low-income countries traditional biomass can give a high
share without any modern renewable capacity. Imported electricity and fuels shift the share without any change
in what is consumed.
- Close relatives are the carbon footprint, the carbon price and the climate scenario.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2010-01-01', end_date='2020-01-01')

economics.get_renewable_energy(countries=['Austria', 'Germany', 'United States'])
```

Which returns:

|      |   Austria |   Germany |   United States |
|:-----|----------:|----------:|----------------:|
| 2010 |    0.2742 |    0.0933 |          0.0569 |
| 2011 |    0.2696 |    0.102  |          0.0619 |
| 2012 |    0.307  |    0.1137 |          0.0632 |
| 2013 |    0.3011 |    0.1147 |          0.0666 |
| 2014 |    0.3068 |    0.1192 |          0.0678 |
| 2015 |    0.2985 |    0.1264 |          0.0678 |
| 2016 |    0.3034 |    0.1253 |          0.071  |
| 2017 |    0.2984 |    0.1332 |          0.0743 |
| 2018 |    0.2944 |    0.1396 |          0.0767 |
| 2019 |    0.3006 |    0.1485 |          0.078  |
| 2020 |    0.3191 |    0.1637 |          0.0837 |

---

## get_carbon_footprint
Get the carbon footprint of a variety of countries: the greenhouse gases emitted to support human activities, in tonnes of CO2 equivalent per person.

The carbon footprint is the total amount of greenhouse gases produced to support human activities, directly and indirectly, expressed in tonnes of carbon dioxide (CO2) equivalent. Per person, it answers how much greenhouse gas the consumption of a country's residents causes, wherever in the world the emissions take place.

A higher footprint means a lifestyle that causes more emissions. Comparing it with territorial emissions per person shows whether a country imports or exports emissions: Davis and Caldeira (2010) find that a large share of the emissions of developing exporters such as China serve consumption in Western Europe and the United States, whose footprints exceed the emissions on their territory. The footprint compares with its own history, where a fall can come from cleaner production at home or abroad, and across countries of a similar income level.

**Also known as:** CO2 emissions, carbon emissions, greenhouse gas.

**References:**

- paper | Peters, G. P. (2008). "From Production-Based to Consumption-Based National Emission Inventories." Ecological Economics, 65(1), 13-23.
- paper | Davis, S. J. and Caldeira, K. (2010). "Consumption-Based Accounting of CO2 Emissions." Proceedings of the National Academy of Sciences, 107(12), 5687-5692.
- source | OECD, [How's Life? Well-being, carbon footprint per person](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_HSL%40DF_HSL_FWB&df[ag]=OECD.WISE.WDP){:target="_blank"} (DSD_HSL@DF_HSL_FWB, 12_9)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Carbon Footprint.

**Notes:**

- The data is the OECD dataset `DSD_HSL@DF_HSL_FWB`, indicator 12_9. The series ends in 2020, so a date range
that starts after 2020 gives an empty DataFrame and later years are absent rather than NaN.
- The carbon footprint is a subset of the ecological footprint and of the more comprehensive Life Cycle
Assessment (LCA). The carbon footprint of a person, nation or organization is measured with a greenhouse gas
emissions assessment or another form of carbon accounting. For a country, a footprint follows the emissions
along supply chains to the final demand that causes them: it adds the emissions embodied in imports and
subtracts those embodied in exports, unlike the territorial emissions that countries report under the climate
conventions. Peters (2008) sets out this consumption-based accounting and Davis and Caldeira (2010) apply it
across countries. The figures are those of the OECD's How's Life? well-being database: tonnes of CO2
equivalent per person, per year.
- Footprints are model estimates: they rest on multi-regional input-output tables that assume one emission
intensity per industry and country, so they miss differences between products and firms, and they are revised
as the tables are. The tables come with a lag of several years, which is why the series ends years before the
present. Converting gases into CO2 equivalents uses global warming potentials whose values and time horizon
are conventions, and land use emissions are hard to attribute. Per person figures fall with population growth
even when total emissions rise.
- Close relatives are the renewable energy, the carbon price and the climate scenario.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2020-01-01")

economics.get_carbon_footprint(countries=['Germany', 'United States', 'Poland'])
```

Which returns:

|      |   Germany |   United States |   Poland |
|:-----|----------:|----------------:|---------:|
| 2010 |    14.574 |          22.85  |   10.557 |
| 2011 |    14.512 |          22.081 |   10.479 |
| 2012 |    13.938 |          21.212 |   10.14  |
| 2013 |    14.139 |          21.404 |    9.749 |
| 2014 |    13.74  |          21.551 |    9.703 |
| 2015 |    13.318 |          21.253 |    9.55  |
| 2016 |    13.37  |          20.577 |    9.772 |
| 2017 |    13.205 |          20.353 |   10.228 |
| 2018 |    13.267 |          20.8   |   10.377 |
| 2019 |    12.582 |          20.191 |    9.838 |
| 2020 |    11.498 |          18.34  |    9.451 |

---

## get_electricity_access
Get the electricity access of a variety of countries: the share of the population with electricity.

The proportion of the population with access to electricity is the number of people living in households with an electricity connection over the population (Sustainable Development Goal 7.1.1; the World Bank is its custodian). Access to electricity underpins health, education and productivity, and the investment needed to reach the people without it is a large part of the energy transition in developing countries.

The formula is as follows:

$$
\text{Electricity Access} = \frac{\text{Population With Access to Electricity}}{\text{Population}}
$$

The figures combine household surveys and censuses with a model that fills the years between them, so the latest years are estimates. The measure counts a connection, not the reliability or the quantity of the supply, and is published as 100% for the countries with universal access.

Close relatives are the renewable energy, the carbon footprint and the safe drinking water.

**Also known as:** electrification, power access, energy access.

**References:**

- paper | World Bank, Tracking SDG 7: The Energy Progress Report: [https://trackingsdg7.esmap.org](https://trackingsdg7.esmap.org){:target="_blank"}
- paper | [United Nations Statistics Division, SDG indicator 7.1.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-07-01-01.pdf){:target="_blank"}
- source | United Nations Statistics Division, [Global SDG Indicators Database, series EG_ACS_ELEC](https://unstats.un.org/sdgs/dataportal){:target="_blank"} (SDG indicator 7.1.1)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Electricity Access.

**Notes:**

- The database answers a request for every country slowly, up to a minute the first time (the answer is then kept for a week), and a request for a few countries within seconds, so name the countries wanted.
- The share is the publisher's own figure for urban and rural areas together, published in percent and divided by 100 here.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2023-12-31")

economics.get_electricity_access(countries=['Vietnam', 'Brazil', 'Nigeria'])
```

Which returns:

|      |   Vietnam |   Brazil |   Nigeria |
|:-----|----------:|---------:|----------:|
| 2010 |     0.974 |    0.986 |     0.48  |
| 2011 |     0.99  |    0.993 |     0.559 |
| 2012 |     0.979 |    0.995 |     0.53  |
| 2013 |     0.985 |    0.996 |     0.556 |
| 2014 |     0.992 |    0.997 |     0.542 |
| 2015 |     0.993 |    0.997 |     0.525 |
| 2016 |     0.992 |    0.997 |     0.593 |
| 2017 |     1     |    0.998 |     0.544 |
| 2018 |     1     |    0.997 |     0.565 |
| 2019 |     0.994 |    0.998 |     0.554 |
| 2020 |     0.998 |    0.997 |     0.554 |
| 2021 |     1     |    0.995 |     0.595 |
| 2022 |     1     |    1     |     0.605 |
| 2023 |     0.998 |    0.998 |     0.612 |

---

## get_safe_drinking_water
Get the safe drinking water of a variety of countries: the share of the population using safely managed drinking water services.

The proportion of the population using safely managed drinking water services is the share who use an improved source on their premises, available when needed and free of contamination (Sustainable Development Goal 6.1.1; the World Health Organization and UNICEF are its custodians). Clean water is basic to public health and its provision is a large infrastructure investment.

The formula is as follows:

$$
\text{Safe Drinking Water} = \frac{\text{Population Using Safely Managed Drinking Water}}{\text{Population}}
$$

The estimates come from the Joint Monitoring Programme of the two agencies, which fits a smooth trend through the household surveys and censuses, so the latest years are estimates. A basic improved source that is not on the premises or not free of contamination does not count, which is why the figures are below the older measure of access to an improved source.

Close relatives are the electricity access, the water stress and the poverty rate.

**Also known as:** clean water, drinking water, water supply, water services.

**References:**

- paper | WHO/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene: [https://washdata.org](https://washdata.org){:target="_blank"}
- paper | [United Nations Statistics Division, SDG indicator 6.1.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-06-01-01.pdf){:target="_blank"}
- source | United Nations Statistics Division, [Global SDG Indicators Database, series SH_H2O_SAFE](https://unstats.un.org/sdgs/dataportal){:target="_blank"} (SDG indicator 6.1.1)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Safe Drinking Water.

**Notes:**

- The database answers a request for every country slowly, up to a minute the first time (the answer is then kept for a week), and a request for a few countries within seconds, so name the countries wanted.
- The share is the publisher's own figure for urban and rural areas together, published in percent and divided by 100 here.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2023-12-31")

economics.get_safe_drinking_water(countries=['United States', 'Vietnam', 'Brazil'])
```

Which returns:

|      |   United States |   Vietnam |   Brazil |
|:-----|----------------:|----------:|---------:|
| 2010 |          0.9556 |    0.5116 |   0.7925 |
| 2011 |          0.9572 |    0.517  |   0.7948 |
| 2012 |          0.9589 |    0.5225 |   0.797  |
| 2013 |          0.9605 |    0.5279 |   0.8047 |
| 2014 |          0.9621 |    0.5334 |   0.8123 |
| 2015 |          0.9637 |    0.5388 |   0.8199 |
| 2016 |          0.9654 |    0.5442 |   0.8273 |
| 2017 |          0.9669 |    0.5495 |   0.835  |
| 2018 |          0.9685 |    0.5548 |   0.8426 |
| 2019 |          0.9701 |    0.5601 |   0.8501 |
| 2020 |          0.9716 |    0.5653 |   0.8574 |
| 2021 |          0.9732 |    0.5705 |   0.8643 |
| 2022 |          0.9747 |    0.5756 |   0.8712 |
| 2023 |          0.9757 |    0.5807 |   0.8795 |

---

## get_air_pollution
Get the air pollution of a variety of countries: the annual mean level of fine particulate matter (PM2.5), weighted by population, in micrograms per cubic metre.

Fine particulate matter is the airborne particles smaller than 2.5 micrometres, which reach deep into the lungs and cause heart and lung disease. The annual mean level, weighted by where people live, is the exposure of the average resident (Sustainable Development Goal 11.6.2). The World Health Organization's air quality guideline for the annual mean is 5 micrograms per cubic metre, and higher levels link a country's growth to health costs.

The levels combine satellite observations and ground monitors in a model, so they are estimates for the whole country area; a rural or urban breakdown is available from the source but not used here, so the value covers all areas together.

A higher level means the average resident breathes more fine particles, and a level above the guideline of 5 micrograms per cubic metre carries added health risk. A national figure can hide a heavily polluted city, and dust or wildfire smoke can move a single year without any change in policy.

Close relatives are the carbon footprint, the renewable energy and the safe drinking water.

**Also known as:** PM2.5, particulate matter, smog, air quality.

**References:**

- paper | [World Health Organization, WHO global air quality guidelines](https://www.who.int/publications/i/item/9789240034228){:target="_blank"}
- paper | [United Nations Statistics Division, SDG indicator 11.6.2 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-11-06-02.pdf){:target="_blank"}
- source | United Nations Statistics Division, [Global SDG Indicators Database, series EN_ATM_PM25](https://unstats.un.org/sdgs/dataportal){:target="_blank"} (SDG indicator 11.6.2)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Air Pollution.

**Notes:**

- The database answers a request for every country slowly, up to a minute the first time (the answer is then kept for a week), and a request for a few countries within seconds, so name the countries wanted.
- The unit is micrograms per cubic metre, as published, for all areas together.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2012-01-01", end_date="2023-12-31")

economics.get_air_pollution(countries=['Netherlands', 'United States', 'India'])
```

Which returns:

|      |   Netherlands |   United States |   India |
|:-----|--------------:|----------------:|--------:|
| 2012 |       13.2553 |          8.9551 | 55.6119 |
| 2013 |       12.8163 |          8.7841 | 57.5208 |
| 2014 |       12.3346 |          8.7582 | 56.3463 |
| 2015 |       12.1544 |          8.4289 | 56.5021 |
| 2016 |       11.1817 |          7.6822 | 59.4098 |
| 2017 |       11.1327 |          8.015  | 54.2748 |
| 2018 |       11.125  |          8.2865 | 53.31   |
| 2019 |       10.3873 |          7.4651 | 46.7109 |
| 2020 |        9.3797 |          7.8229 | 41.9974 |
| 2021 |        9.462  |          8.253  | 44.7699 |
| 2022 |        9.6455 |          7.957  | 43.037  |
| 2023 |        9.0322 |          9.8307 | 42.4967 |

---

## get_water_stress
Get the water stress of a variety of countries: the freshwater withdrawn as a share of the freshwater available.

The level of water stress is the total freshwater withdrawn by all sectors over the total renewable freshwater resources, after taking the environmental flow requirements into account (Sustainable Development Goal 6.4.2; the Food and Agriculture Organization is its custodian). A high level means demand presses on supply, a risk for agriculture, industry and cities that depend on the water.

The formula is as follows:

$$
\text{Water Stress} = \frac{\text{Total Freshwater Withdrawal}}{\text{Total Renewable Freshwater Resources} - \text{Environmental Flow Requirements}}
$$

The ratio is a national average, which hides the difference between regions and seasons: a country with plenty of water in one basin and scarcity in another shows a moderate figure. A value above 100% means the withdrawals exceed the renewable resources, usually from the use of groundwater that is not replenished or of desalination.

Close relatives are the safe drinking water, the electricity access and the carbon footprint.

**Also known as:** water scarcity, water withdrawal, water use.

**References:**

- paper | Food and Agriculture Organization of the United Nations, AQUASTAT: [https://www.fao.org/aquastat/en/](https://www.fao.org/aquastat/en/){:target="_blank"}
- paper | [United Nations Statistics Division, SDG indicator 6.4.2 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-06-04-02.pdf){:target="_blank"}
- source | United Nations Statistics Division, [Global SDG Indicators Database, series ER_H2O_STRESS](https://unstats.un.org/sdgs/dataportal){:target="_blank"} (SDG indicator 6.4.2)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Water Stress.

**Notes:**

- The database answers a request for every country slowly, up to a minute the first time (the answer is then kept for a week), and a request for a few countries within seconds, so name the countries wanted.
- The level is the publisher's own figure for all sectors, published in percent and divided by 100 here.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2022-12-31")

economics.get_water_stress(countries=['Netherlands', 'United States', 'India'])
```

Which returns:

|      |   Netherlands |   United States |   India |
|:-----|--------------:|----------------:|--------:|
| 2010 |        0.2075 |          0.2654 |  0.6649 |
| 2011 |        0.1935 |          0.2614 |  0.6643 |
| 2012 |        0.2035 |          0.2574 |  0.6637 |
| 2013 |        0.202  |          0.2534 |  0.6631 |
| 2014 |        0.1802 |          0.2494 |  0.6624 |
| 2015 |        0.1597 |          0.2454 |  0.6618 |
| 2016 |        0.1523 |          0.2454 |  0.6612 |
| 2017 |        0.1503 |          0.2454 |  0.6606 |
| 2018 |        0.1637 |          0.2454 |  0.6599 |
| 2019 |        0.17   |          0.2454 |  0.6593 |
| 2020 |        0.168  |          0.2454 |  0.6587 |
| 2021 |        0.1608 |          0.2454 |  0.6587 |
| 2022 |        0.1666 |          0.2454 |  0.6587 |

---

## get_greenhouse_gas_emissions
Get the greenhouse gas emissions of a variety of countries: the gases released on their territory in a year, in million tonnes of CO2 equivalent or in tonnes per person.

Greenhouse gas emissions are the carbon dioxide, methane, nitrous oxide and fluorinated gases a country releases into the atmosphere, each weighted by its global warming potential into CO2 equivalents. These are territorial emissions: they count what is emitted within the borders, whoever consumes the goods, which sets them apart from the consumption-based carbon footprint. They are the figures countries report in their national inventories under the United Nations Framework Convention on Climate Change and, for the European Union, Regulation (EU) 2018/1999, and the base of the EU's targets for 2030 and 2050.

The emissions exclude land use, land use change and forestry (LULUCF), the sinks and sources of forests and soils, so the total shows what the economy releases rather than what the land absorbs. A fall in the emissions with growing output means the economy decarbonises, which the emissions per person and the energy intensity put in context. The latest year is a first estimate that the inventory of the following year revises.

The GWP weights are conventions of the reporting rules: the emissions of methane, for example, are far more sensitive to the time horizon than those of carbon dioxide. Per person figures fall with population growth even when the total rises.

Close relatives are the carbon footprint, the renewable energy, the energy intensity and the carbon price.

**Also known as:** CO2 emissions, carbon emissions, GHG emissions, territorial emissions.

**References:**

- paper | United Nations Framework Convention on Climate Change, Reporting requirements for national greenhouse gas inventories: [https://unfccc.int/process-and-meetings/transparency-and-reporting/reporting-and-review-under-the-convention](https://unfccc.int/process-and-meetings/transparency-and-reporting/reporting-and-review-under-the-convention){:target="_blank"}
- paper | Regulation (EU) 2018/1999 on the Governance of the Energy Union and Climate Action: [https://eur-lex.europa.eu/eli/reg/2018/1999/oj](https://eur-lex.europa.eu/eli/reg/2018/1999/oj){:target="_blank"}
- paper | [Eurostat, Greenhouse gas emissions by source sector (`env_air_gge`), metadata](https://ec.europa.eu/eurostat/cache/metadata/en/env_air_gge_esms.htm){:target="_blank"}
- source | Eurostat, [Net greenhouse gas emissions, Sustainable Development Goals indicator 13.10](https://ec.europa.eu/eurostat/databrowser/view/sdg_13_10/default/table){:target="_blank"} (`sdg_13_10`)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>per_capita (bool, optional):</u> Whether to return the tonnes per person instead of the million tonnes of the whole
country. Defaults to False.

**Returns:**

pd.DataFrame: A DataFrame containing the Greenhouse Gas Emissions.

**Notes:**

- The emissions are the total without LULUCF and memo items, in million tonnes of CO2 equivalent, or tonnes per person
when the per person figures are chosen. Eurostat covers the European Union, its members, the other European countries and the
candidates that report.
- The series ends with a first estimate of the latest year, which later inventories revise.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2023-12-31")

economics.get_greenhouse_gas_emissions(countries=['Germany', 'France', 'Netherlands'], per_capita=True)
```

Which returns:

|      |   Germany |   France |   Netherlands |
|:-----|----------:|---------:|--------------:|
| 2015 |      11   |      6.9 |          11.5 |
| 2016 |      10.9 |      7   |          11.5 |
| 2017 |      10.7 |      7   |          11.2 |
| 2018 |      10.3 |      6.7 |          10.9 |
| 2019 |       9.6 |      6.5 |          10.5 |
| 2020 |       8.8 |      5.9 |           9.5 |
| 2021 |       9.2 |      6.2 |           9.6 |
| 2022 |       9   |      5.9 |           8.7 |
| 2023 |       8   |      5.5 |           8   |

---

## get_municipal_waste
Get the municipal waste of a variety of countries: the waste a person leaves behind in a year, in kilograms.

Municipal waste is the waste collected by or for municipalities: what households throw away and similar waste from shops, offices and public institutions. Generation per person is the measure the EU waste policy follows, because prevention (producing less waste) comes first in the waste hierarchy of the Waste Framework Directive, ahead of reuse, recycling, recovery and disposal.

A high figure points to high consumption and a throwaway economy, but also to a wide collection system, since countries differ in what municipalities collect and in how tourism and commerce add to it. Compare a country with its own history and with countries that define municipal waste the same way, and read it next to the recycling rate and the circular material use rate.

The definitions of what counts as municipal waste harmonised in 2019 (Implementing Decision (EU) 2019/1004), and older figures follow the national definitions, so a break in the series can reflect the method rather than the waste. Per person figures use the population of the year, which tourism and migration make a rough denominator.

Close relatives are the municipal recycling rate, the circular material use rate and the environmental taxes.

**Also known as:** household waste, waste generation, rubbish per person.

**References:**

- paper | Commission Implementing Decision (EU) 2019/1004 laying down rules for the calculation, verification and reporting of data on waste: [https://eur-lex.europa.eu/eli/dec_impl/2019/1004/oj](https://eur-lex.europa.eu/eli/dec_impl/2019/1004/oj){:target="_blank"}
- paper | [Eurostat, Municipal waste statistics (`env_wasmun`), metadata](https://ec.europa.eu/eurostat/cache/metadata/en/env_wasmun_esms.htm){:target="_blank"}
- source | Eurostat, [Municipal waste by waste management operations](https://ec.europa.eu/eurostat/databrowser/view/env_wasmun/default/table){:target="_blank"} (`env_wasmun`, waste generated, kilograms per capita)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Municipal Waste.

**Notes:**

- The figure is kilograms per person per year, for the European Union, its members and the other European countries
that report to Eurostat.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2023-12-31")

economics.get_municipal_waste(countries=['Germany', 'France', 'Netherlands'])
```

Which returns:

|      |   Germany |   France |   Netherlands |
|:-----|----------:|---------:|--------------:|
| 2015 |       632 |      516 |           523 |
| 2016 |       633 |      553 |           520 |
| 2017 |       627 |      558 |           513 |
| 2018 |       606 |      557 |           511 |
| 2019 |       609 |      555 |           508 |
| 2020 |       641 |      534 |           533 |
| 2021 |       648 |      564 |           513 |
| 2022 |       608 |      534 |           473 |
| 2023 |       613 |      526 |           465 |

---

## get_municipal_recycling_rate
Get the municipal recycling rate of a variety of countries: the share of municipal waste that is recycled.

The recycling rate is the amount of municipal waste that is recycled, as materials or through composting and digestion, over the municipal waste generated. It is the measure behind the EU targets of 55% by 2025, 60% by 2030 and 65% by 2035 (Waste Framework Directive, Directive 2008/98/EC as amended in 2018). A rising rate means less waste ends in landfill or incineration and more of it returns as material.

The formula is as follows:

$$
\text{Recycling Rate} = \frac{\text{Municipal Waste Recycled}}{\text{Municipal Waste Generated}}
$$

Both are taken per person, so the population cancels. Preparing for reuse is counted as recycling. The rate is a reporting measure: it counts the waste sent to recycling, while losses in the sorting and recycling process vary, and since 2020 the EU counts the waste that enters the final recycling step, which lowers the figures of countries that previously counted collected waste. Countries also differ in what they count as municipal waste.

A higher recycling rate means a larger share of municipal waste returns as material, to be compared with the EU targets and with how much waste a country generates per person. A jump or drop can come from a change in what is counted rather than in what households do.

Close relatives are the municipal waste and the circular material use rate.

**Also known as:** recycling, waste recycling, recycled share.

**References:**

- paper | Directive 2008/98/EC on waste (Waste Framework Directive): [https://eur-lex.europa.eu/eli/dir/2008/98/oj](https://eur-lex.europa.eu/eli/dir/2008/98/oj){:target="_blank"}
- paper | Commission Implementing Decision (EU) 2019/1004 laying down rules for the calculation, verification and reporting of data on waste: [https://eur-lex.europa.eu/eli/dec_impl/2019/1004/oj](https://eur-lex.europa.eu/eli/dec_impl/2019/1004/oj){:target="_blank"}
- source | Eurostat, [Municipal waste by waste management operations](https://ec.europa.eu/eurostat/databrowser/view/env_wasmun/default/table){:target="_blank"} (`env_wasmun`, recycling and waste generated, kilograms per capita)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Municipal Recycling Rate.

**Notes:**

- The rate is the recycling over the waste generated, both from Eurostat. A country that does not report both has no
rate for that year.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2023-12-31")

economics.get_municipal_recycling_rate(countries=['Germany', 'France', 'Netherlands'])
```

Which returns:

|      |   Germany |   France |   Netherlands |
|:-----|----------:|---------:|--------------:|
| 2015 |    0.6677 |   0.407  |        0.5182 |
| 2016 |    0.6714 |   0.3978 |        0.5346 |
| 2017 |    0.6715 |   0.4014 |        0.5458 |
| 2018 |    0.6716 |   0.4075 |        0.5597 |
| 2019 |    0.6667 |   0.4108 |        0.5689 |
| 2020 |    0.7036 |   0.3933 |        0.5704 |
| 2021 |    0.713  |   0.4078 |        0.5789 |
| 2022 |    0.6974 |   0.4007 |        0.5751 |
| 2023 |    0.6868 |   0.403  |        0.5806 |

---

## get_circular_material_use_rate
Get the circular material use rate of a variety of countries: the share of the materials an economy uses that comes from recycled waste.

The circular material use rate (CMU) is the part of the material used in the economy that stems from recycled waste instead of from extraction. A higher rate means the economy replaces primary raw materials with secondary ones, which lowers the extraction, the dependence on imported resources and the waste that is lost. It is one of the indicators of the EU's circular economy monitoring framework.

The formula is as follows:

$$
\text{Circular Material Use Rate} = \frac{\text{Circular Use of Materials}}{\text{Overall Material Use}}
$$

The overall material use is the domestic material consumption plus the circular use of materials, so the rate is a share of all material use. It depends on the structure of the economy: a country that builds and mines a lot uses large amounts of materials that recycling cannot replace, so a low rate does not by itself mean a poor recycling system, and a high rate can come from a small total material use.

Close relatives are the municipal recycling rate, the municipal waste and the energy intensity.

**Also known as:** CMU, circularity rate, circular economy.

**References:**

- paper | [European Commission, Circular economy monitoring framework](https://environment.ec.europa.eu/topics/circular-economy/monitoring-framework_en){:target="_blank"}
- paper | [Eurostat, Circular material use rate (`env_ac_cur`), metadata](https://ec.europa.eu/eurostat/cache/metadata/en/env_ac_cur_esms.htm){:target="_blank"}
- source | Eurostat, [Circular material use rate](https://ec.europa.eu/eurostat/databrowser/view/env_ac_cur/default/table){:target="_blank"} (`env_ac_cur`)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Circular Material Use Rate.

**Notes:**

- The rate is the publisher's own figure, published in percent and divided by 100 here.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2023-12-31")

economics.get_circular_material_use_rate(countries=['Germany', 'France', 'Netherlands'])
```

Which returns:

|      |   Germany |   France |   Netherlands |
|:-----|----------:|---------:|--------------:|
| 2015 |     0.117 |    0.19  |         0.274 |
| 2016 |     0.118 |    0.196 |         0.297 |
| 2017 |     0.117 |    0.19  |         0.285 |
| 2018 |     0.121 |    0.199 |         0.28  |
| 2019 |     0.125 |    0.174 |         0.259 |
| 2020 |     0.129 |    0.166 |         0.261 |
| 2021 |     0.123 |    0.162 |         0.277 |
| 2022 |     0.126 |    0.181 |         0.261 |
| 2023 |     0.128 |    0.181 |         0.302 |

---

## get_environmental_taxes
Get the environmental taxes of a variety of countries: the tax revenue on energy, transport, pollution and resources as a share of the gross domestic product.

Environmental taxes are taxes whose base is a physical unit of something with a proven negative effect on the environment, such as fuel, vehicles, emissions or the extraction of resources (Regulation (EU) No 691/2011). Their revenue over GDP shows how far a country prices pollution: a high share means the tax system leans on taxing the use of energy and resources, a low share means it leans on labour and consumption.

The formula is as follows:

$$
\text{Environmental Taxes} = \frac{\text{Revenue from Environmental Taxes}}{\text{Gross Domestic Product}}
$$

Energy taxes, mostly on fuels, make up the largest part, so the share also follows fuel prices and consumption: the revenue falls when people drive less or switch to electric vehicles, and countries with high excise duties on fuel show high shares without having a stricter environmental policy. The revenue is not a measure of how much is spent on the environment, and the carbon price of an emissions trading system is outside it.

Close relatives are the carbon price, the greenhouse gas emissions and the energy intensity.

**Also known as:** green taxes, eco taxes, energy taxes, pollution taxes.

**References:**

- paper | Regulation (EU) No 691/2011 on European environmental economic accounts: [https://eur-lex.europa.eu/eli/reg/2011/691/oj](https://eur-lex.europa.eu/eli/reg/2011/691/oj){:target="_blank"}
- paper | [Eurostat, Environmental tax revenues (`env_ac_tax`), metadata](https://ec.europa.eu/eurostat/cache/metadata/en/env_ac_tax_esms.htm){:target="_blank"}
- source | Eurostat, [Environmental tax revenues](https://ec.europa.eu/eurostat/databrowser/view/env_ac_tax/default/table){:target="_blank"} (`env_ac_tax`, total environmental taxes, percentage of GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Environmental Taxes.

**Notes:**

- The share is the publisher's own figure, published in percent and divided by 100 here.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2023-12-31")

economics.get_environmental_taxes(countries=['Germany', 'France', 'Netherlands'])
```

Which returns:

|      |   Germany |   France |   Netherlands |
|:-----|----------:|---------:|--------------:|
| 2015 |    0.0262 |   0.0214 |        0.0366 |
| 2016 |    0.0258 |   0.0223 |        0.0368 |
| 2017 |    0.0256 |   0.023  |        0.0364 |
| 2018 |    0.0246 |   0.0237 |        0.0363 |
| 2019 |    0.0242 |   0.0231 |        0.0361 |
| 2020 |    0.024  |   0.0213 |        0.0357 |
| 2021 |    0.0223 |   0.0216 |        0.0343 |
| 2022 |    0.0183 |   0.0203 |        0.029  |
| 2023 |    0.0168 |   0.0181 |        0.0287 |

---

## get_energy_intensity
Get the energy intensity of a variety of countries: the energy an economy uses per unit of output, in kilograms of oil equivalent per thousand euro of gross domestic product.

The energy intensity of the economy is the gross inland energy consumption over the gross domestic product. It shows how much energy is needed to produce a unit of output: a falling intensity means the economy gets more output from the same energy, through efficiency or a shift towards less energy-hungry activities such as services. It is the energy side of decoupling growth from resource use.

The formula is as follows:

$$
\text{Energy Intensity} = \frac{\text{Gross Inland Energy Consumption}}{\text{Gross Domestic Product}}
$$

The output is measured in purchasing power standards, which removes price level differences between countries so that they can be compared; the intensity in chain-linked euro volumes suits the comparison of one country over time. The level depends on the structure of the economy (heavy industry, climate, transport distances), so compare a country with its own history and with similar economies.

Close relatives are the energy import dependency, the greenhouse gas emissions and the renewable energy.

**Also known as:** energy efficiency, energy use per GDP, energy consumption per output.

**References:**

- paper | Regulation (EC) No 1099/2008 on energy statistics: [https://eur-lex.europa.eu/eli/reg/2008/1099/oj](https://eur-lex.europa.eu/eli/reg/2008/1099/oj){:target="_blank"}
- source | Eurostat, [Energy intensity of the economy](https://ec.europa.eu/eurostat/databrowser/view/nrg_ind_ei/default/table){:target="_blank"} (`nrg_ind_ei`, in purchasing power standards)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Energy Intensity.

**Notes:**

- The unit is kilograms of oil equivalent per thousand euro in purchasing power standards; the countries and the
European Union as Eurostat covers them.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2023-12-31")

economics.get_energy_intensity(countries=['Germany', 'France', 'Netherlands'])
```

Which returns:

|      |   Germany |   France |   Netherlands |
|:-----|----------:|---------:|--------------:|
| 2015 |    112.1  |   133.83 |        142.56 |
| 2016 |    109.14 |   129.54 |        143.2  |
| 2017 |    105.09 |   126.05 |        138.18 |
| 2018 |     99.49 |   121.51 |        129.79 |
| 2019 |     96.01 |   113.09 |        124.62 |
| 2020 |     91.06 |   105.13 |        120.1  |
| 2021 |     88.84 |   107.07 |        111.77 |
| 2022 |     78.89 |    92.18 |         91.74 |
| 2023 |     67.68 |    86.44 |         85.51 |

---

## get_energy_import_dependency
Get the energy import dependency of a variety of countries: the share of the energy a country uses that it imports.

The energy import dependency is the net imports of energy, all products together, over the gross available energy (the gross inland consumption plus the bunkers). A dependency of 60% means that net imports cover 60% of the energy the country uses; a negative value means the country is a net exporter of energy. It is a measure of energy security: a high dependency on a few suppliers exposes a country to price shocks and supply cuts.

The formula is as follows:

$$
\text{Energy Import Dependency} = \frac{\text{Net Imports}}{\text{Gross Inland Energy Consumption} + \text{International Maritime Bunkers}}
$$

The share is taken for all energy products, so it hides the mix: oil, gas and coal are not equally replaceable, and a country can depend on imports for gas alone. Stock changes enter through the gross inland consumption in the denominator, so a year of large stock building lowers it and raises the figure.

Close relatives are the energy intensity, the renewable energy and the greenhouse gas emissions.

**Also known as:** energy dependence, energy security, net energy imports.

**References:**

- paper | Regulation (EC) No 1099/2008 on energy statistics: [https://eur-lex.europa.eu/eli/reg/2008/1099/oj](https://eur-lex.europa.eu/eli/reg/2008/1099/oj){:target="_blank"}
- source | Eurostat, [Energy import dependency](https://ec.europa.eu/eurostat/databrowser/view/nrg_ind_id/default/table){:target="_blank"} (`nrg_ind_id`, all products)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Energy Import Dependency.

**Notes:**

- The dependency is the publisher's own figure, published in percent and divided by 100 here. A country that
exports more energy than it uses (Norway) has a negative dependency.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2023-12-31")

economics.get_energy_import_dependency(countries=['Germany', 'France', 'Netherlands'])
```

Which returns:

|      |   Germany |   France |   Netherlands |
|:-----|----------:|---------:|--------------:|
| 2015 |    0.6213 |   0.4593 |        0.4842 |
| 2016 |    0.6375 |   0.4736 |        0.4588 |
| 2017 |    0.6396 |   0.4874 |        0.517  |
| 2018 |    0.6348 |   0.4677 |        0.5952 |
| 2019 |    0.6706 |   0.4758 |        0.643  |
| 2020 |    0.6368 |   0.4443 |        0.6803 |
| 2021 |    0.634  |   0.4405 |        0.5845 |
| 2022 |    0.6865 |   0.5189 |        0.803  |
| 2023 |    0.6683 |   0.4485 |        0.7081 |

---

## get_carbon_price
Get the price of emitting one tonne of CO2 under the EU Emissions Trading System (EU ETS): the clearing price of the primary auctions of EU emission allowances (EUAs).

The carbon price is the price of emitting one tonne of CO2 under the EU Emissions Trading System (EU ETS). It answers what emitters in the covered sectors pay for each tonne they emit, and so how strongly the market pushes power producers and industry towards cleaner technologies.

A higher price raises the cost of emitting, favouring gas over coal in power generation and investment in low-carbon technologies. The price moves with the expected scarcity of allowances, from the cap and the reserve that withdraws surplus allowances, with energy prices, as the gap between gas and coal prices sets the cost of switching, and with economic activity, which drives emissions. Ellerman and Buchner (2007) describe how the price fell sharply in the first trading period once the first verified emissions showed that more allowances had been issued than emitters needed. The price compares with its own history and with the projected paths of climate scenarios.

**Also known as:** EU ETS price, EUA price, CO2 price, emission allowance price.

**References:**

- paper | European Union, Directive 2003/87/EC establishing a scheme for greenhouse gas emission allowance trading: [https://eur-lex.europa.eu/eli/dir/2003/87/oj](https://eur-lex.europa.eu/eli/dir/2003/87/oj){:target="_blank"}
- paper | Ellerman, A. D. and Buchner, B. K. (2007). "The European Union Emissions Trading Scheme: Origins, Allocation, and Early Results." Review of Environmental Economics and Policy, 1(1), 66-87.
- source | European Energy Exchange, [EUA Primary Auction Report, auction price of general allowances](https://www.eex.com/en/markets/environmental-markets/eu-ets-auctions){:target="_blank"} (T3PA)

**Args:**

- <u>period (str, optional):</u> The frequency of the data. Options are: "daily" (daily data), "weekly"
(weekly data), "monthly" (monthly data). Defaults to "daily".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The price in euro per tonne of CO2, indexed by date with a "European
Union" column.

**Notes:**

- Weekly and monthly periods take the price of the last auction of each period.
- The EU ETS is a cap-and-trade system set up by Directive 2003/87/EC: the European Union caps the emissions of
power plants, energy-intensive industry and aviation, and lowers the cap over time; emitters must surrender
one allowance per tonne of CO2 equivalent and can buy and sell allowances. Most allowances are sold in the
primary auctions of EU emission allowances (EUAs), which the European Energy Exchange holds almost every
trading day for the European Union, Germany and Poland. The price of a day is the average clearing price of
its auctions of general allowances, in euro per tonne of CO2, daily from 2020, or weekly and monthly.
- The carbon price covers only the sectors in the EU ETS, so it is not a price on all European emissions, and
other systems, from the UK ETS to those of China and California, trade at very different prices. Auction
prices follow the secondary market, where futures trade, closely but not exactly, and auction days and volumes
vary. A market price reflects policy and the supply of allowances, not the damage a tonne of CO2 causes, the
social cost of carbon. The series is nominal, in euros, and starts in 2020.
- Close relatives are the climate scenario, the carbon footprint, the renewable energy and the commodity prices.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-04-01', end_date='2026-09-30')

economics.get_carbon_price(period='monthly', rounding=2)
```

Which returns:

|         |   European Union |
|:--------|-----------------:|
| 2026-04 |            71.8  |
| 2026-05 |            79.37 |
| 2026-06 |            78.13 |
| 2026-07 |            81.22 |
| 2026-08 |            82.39 |
| 2026-09 |            84.41 |

---

## get_climate_scenario
Get the path of an economic or financial variable in an NGFS climate scenario: how GDP, inflation, interest rates or the carbon price develop under a climate transition.

A climate scenario of the Network for Greening the Financial System (NGFS) is a projected path of the economy under a climate transition. Central banks and supervisors use these scenarios for climate stress tests. They run yearly from 2022 to 2050 for around fifty countries and regions.

The variables come in the units of the NGFS. GDP, domestic demand, exports and imports are in billions of 2017 PPP US dollars, equity prices are an index with 2017 = 100 and the effective exchange rate is an index. The oil price is in US dollars per barrel, the gas and coal prices in US dollars per barrel of oil equivalent, and rates are decimal fractions (0.041 for 4.1%). The carbon price comes from the integrated assessment model of the scenario: US dollars of 2010 per tonne of CO2 for the world and the model's regions, every five years to 2100 (every ten years after 2060 for some models).

A level is the baseline of NiGEM, the macroeconomic model of the scenarios, a world without further climate change and policy (the Baseline scenario), with the scenario's deviation applied. The deviation from the baseline shows the effect of the scenario itself: relative for levels (-0.034 for 3.4% lower GDP) and in decimal points for rates (0.0094 for 0.94 percentage points higher).

**Also known as:** NGFS scenarios, climate stress test scenarios, transition risk, physical risk, carbon price path.

**References:**

- source | NGFS, [NGFS Climate Scenarios Phase 5](https://www.ngfs.net/ngfs-scenarios-portal/){:target="_blank"} (NiGEM and REMIND-MAgPIE, GCAM, MESSAGEix-GLOBIOM)

**Args:**

- <u>variable (str, optional):</u> The variable, in the units above. Options are: "gdp" (Gross Domestic
Product), "inflation" (inflation rate), "long_term_interest_rate" (long-term interest rate),
"long_term_real_interest_rate" (long-term real interest rate), "policy_rate" (central bank
policy rate), "unemployment_rate" (unemployment rate), "equity_prices" (equity prices),
"effective_exchange_rate" (effective exchange rate), "domestic_demand" (domestic demand),
"exports" (exports of goods and services), "imports" (imports of goods and services),
"oil_price" (oil price), "gas_price" (gas price), "coal_price" (coal price), "carbon_price"
(carbon price of the integrated assessment model). Defaults to "long_term_interest_rate".
- <u>scenario (str, optional):</u> The NGFS scenario. Options are: "Net Zero 2050" (Net Zero 2050),
"Below 2°C" (Below 2°C), "Low demand" (Low Demand), "Delayed transition" (Delayed
Transition), "Nationally Determined Contributions (NDCs)" (Nationally Determined
Contributions), "Current Policies" (Current Policies), "Fragmented World" (Fragmented World),
"Baseline" (the NiGEM baseline without further climate change and policy). Defaults to
"Net Zero 2050".
- <u>model (str, optional):</u> The integrated assessment model behind the scenario. Options are:
"REMIND-MAgPIE" (REMIND-MAgPIE), "GCAM" (GCAM), "MESSAGEix-GLOBIOM" (MESSAGEix-GLOBIOM).
Defaults to "REMIND-MAgPIE".
- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries or regions to
include. Defaults to None, which includes all of them.
- <u>risk (str, optional):</u> The climate risk. Options are: "combined" (transition and physical risk),
"transition" (the transition to a low-carbon economy), "physical" (the damage of climate
change). Current Policies has
physical risk only, which is also its combined risk. Defaults to "combined".
- <u>deviation (bool, optional):</u> Whether to return the deviation from the baseline
instead of the level. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The path of the variable, indexed by year with a column per
country or region.

**Notes:**

- The data is the Phase 5 vintage (November 2024), hosted by IIASA. The NGFS licence allows commercial use
with attribution but not the redistribution of substantial parts, so it is retrieved when needed rather than
stored with the Finance Toolkit.
- Each scenario combines two models. An integrated assessment model (REMIND-MAgPIE, GCAM or MESSAGEix-GLOBIOM)
projects the energy system, emissions and the carbon price. NiGEM, the macroeconometric model of the National
Institute of Economic and Social Research, then translates the scenario into GDP, inflation, interest rates,
equity prices, exchange rates and energy prices. NiGEM separates the transition risk (the policies and
technologies of the move to a low-carbon economy), the physical risk (the damage of climate change) and both
together, the combined risk.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(end_date="2025-12-31")

climate_scenario = economics.get_climate_scenario(
    variable='long_term_interest_rate',
    scenario='Net Zero 2050',
    countries=['United States', 'Germany', 'United Kingdom', 'Japan'],
)

climate_scenario.loc[['2025', '2030', '2035', '2040', '2045', '2050']]
```

Which returns:

|      |   United States |   Germany |   United Kingdom |   Japan |
|:-----|----------------:|----------:|-----------------:|--------:|
| 2025 |          0.0492 |    0.0346 |           0.0435 |  0.0175 |
| 2030 |          0.0428 |    0.041  |           0.041  |  0.0277 |
| 2035 |          0.0378 |    0.0405 |           0.0393 |  0.0348 |
| 2040 |          0.0349 |    0.0393 |           0.0405 |  0.0375 |
| 2045 |          0.0341 |    0.0387 |           0.0413 |  0.0372 |
| 2050 |          0.0341 |    0.0386 |           0.0412 |  0.0371 |

---

## get_government_debt
Get the government debt of a variety of countries from the Global Macro Database (GMDB): the total amount a government owes to its creditors.

Government debt is the total amount a government owes to its creditors, the stock of its past borrowing. It answers how much the government has borrowed over time, which it has to service with interest and roll over as it matures.

The IMF's Government Finance Statistics Manual 2014 defines gross debt as all liabilities that require payments of interest or principal in the future: debt securities such as government bonds and bills, loans, currency and deposits, special drawing rights, insurance, pension and standardised guarantee schemes and other accounts payable.

The series comes for three levels of government: the central government; the general government, which adds state and local governments and social security funds; and the consolidated series, the combined series of the Global Macro Database (GMDB) with the widest coverage. The GMDB publishes the debt yearly and nominal, in millions of national currency, so levels are not comparable across countries with different currencies, but growth rates are.

The debt grows with every deficit and shrinks with surpluses, and also moves with the revaluation of debt in foreign currency and with operations such as bank rescues that add debt without passing through the deficit. Whether a level of debt is a concern depends on the size of the economy that services it (the government debt to GDP ratio), on the interest rate it pays, on its maturity and currency, and on who holds it: debt held by domestic savers in the country's own currency is a different risk than short-term debt in a foreign currency.

**Also known as:** national debt, sovereign debt.

**References:**

- paper | International Monetary Fund (2014). Government Finance Statistics Manual 2014: [https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf](https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Government debt, consolidated, general and central government](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govdebt, `gen_govdebt`, cgovdebt)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>level (str, optional):</u> The government the figures cover. Options are: "consolidated" (the Global
Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social
security), "central" (central government only). Defaults to "consolidated".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Debt

**Notes:**

- Gross debt leaves out the financial assets the government holds, such as deposits, loans to others and shares
in companies, so net debt can be far lower for countries with sovereign wealth funds or large reserves. The
level of government matters, as does whether debt held by the central bank or by public pension funds is
counted. Different instrument coverage and valuation, face value or market value, give different totals for
the same country, and liabilities such as future pension promises and guarantees are not in the debt at all.
- Close relatives are the government debt to GDP ratio, the government deficit, the government interest
expenditure, the government debt dynamics and the sovereign debt crisis indicator.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- The European Union's Maastricht definition, which its fiscal rules use, counts fewer instruments than the IMF's
gross debt, values them at face value and consolidates the debt held between government units.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_government_debt(countries=['United States', 'Canada', 'Mexico'])
```

Which returns:

|      |   United States |        Canada |        Mexico |
|:-----|----------------:|--------------:|--------------:|
| 2015 |     1.92907e+07 |   1.83683e+06 |   9.80508e+06 |
| 2016 |     2.01975e+07 |   1.87318e+06 |   1.14065e+07 |
| 2017 |     2.08678e+07 |   1.94774e+06 |   1.184e+07   |
| 2018 |     2.22374e+07 |   2.02901e+06 |   1.26199e+07 |
| 2019 |     2.34322e+07 |   2.08475e+06 |   1.30327e+07 |
| 2020 |     2.83333e+07 |   2.62165e+06 |   1.40652e+07 |
| 2021 |     2.96684e+07 |   2.85548e+06 |   1.51339e+07 |
| 2022 |     3.10429e+07 |   2.96557e+06 |   1.58852e+07 |
| 2023 |     3.33635e+07 |   3.11556e+06 |   1.68118e+07 |
| 2024 |     3.58226e+07 |   3.41999e+06 |   1.97928e+07 |
| 2025 |     3.811e+07   |               |               |

---

## get_government_debt_to_gdp_ratio
Get the government debt to GDP ratio of a variety of countries from the Global Macro Database (GMDB): what a government owes against the size of its economy.

The government debt to GDP ratio sets what a government owes against the size of its economy, its nominal Gross Domestic Product. It answers how heavy the public debt is relative to the income base that services it, and it is the anchor of most fiscal rules. The fiscal rules of the European Union set a reference value of 60% of GDP for it.

The formula for the government debt to GDP ratio is as follows:

$$
\text{Government Debt to GDP Ratio} = \frac{\text{Gross Government Debt}}{\text{Nominal GDP}}
$$

Where gross government debt is the stock of debt securities, loans and other debt liabilities of the government, as the IMF's Government Finance Statistics Manual 2014 defines it, and nominal GDP the value of the economy's output at current prices.

The series comes for three levels of government: the central government; the general government, which adds state and local governments and social security funds; and the consolidated series, the combined series of the Global Macro Database (GMDB) with the widest coverage. The GMDB publishes the ratio yearly in percent; it is returned as a decimal fraction (1.3173 for 131.73% of GDP).

How the ratio moves depends on the gap between the interest rate on the debt and the growth rate of nominal GDP, and on the primary balance, the budget balance before interest; the government debt dynamics break a change in the ratio into these parts. Compare the ratio with the country's own history and with countries whose debt has a similar currency, maturity and holder base.

**Also known as:** debt-to-GDP ratio, fiscal sustainability.

**References:**

- paper | [European Union, Protocol (No 12) on the excessive deficit procedure](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:12008M/PRO/12){:target="_blank"}
- paper | International Monetary Fund (2014). Government Finance Statistics Manual 2014: [https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf](https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf){:target="_blank"}
- paper | Bohn, H. (1998). "The Behavior of U.S. Public Debt and Deficits." The Quarterly Journal of Economics, 113(3), 949-963.
- paper | Blanchard, O. (2019). "Public Debt and Low Interest Rates." American Economic Review, 109(4), 1197-1229.
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Government debt to GDP, consolidated, general and central government](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govdebt_GDP, gen_govdebt_GDP, cgovdebt_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>level (str, optional):</u> The government the figures cover. Options are: "consolidated" (the Global
Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social
security), "central" (central government only). Defaults to "consolidated".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Debt to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here. The debt
and the GDP are those of the level of government selected (the consolidated government by default).
- Compare countries on the same level of government, since central government debt can differ substantially from
general government debt. Gross debt leaves out government assets, so countries with large financial assets
carry less net debt than the ratio suggests. The ratio compares a stock with a yearly flow, so a recession
that lowers GDP raises the ratio without new borrowing, and inflation lowers it by raising nominal GDP. There
is no level at which debt becomes unsustainable for every country: the same ratio can be safe for a country
borrowing in its own currency from domestic savers and risky for one that borrows short-term in a foreign
currency.
- Close relatives are the government debt, the government debt dynamics, the government deficit to GDP ratio,
the government interest expenditure to revenue ratio and the sovereign debt crisis indicator.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- When the interest rate stays below the growth rate, the debt to GDP ratio can fall even with small primary
deficits, the case Blanchard (2019) examines; when it rises above, primary surpluses are needed to hold the
ratio. Bohn (1998) argues that a debt is sustainable when the primary surplus responds to a higher debt ratio by
rising, which he finds for the United States.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_government_debt_to_gdp_ratio(countries=['Netherlands', 'Germany', 'China'])
```

Which returns:

|      |   Netherlands |   Germany |    China |
|:-----|--------------:|----------:|---------:|
| 2015 |        0.6382 |    0.7118 |   0.4078 |
| 2016 |        0.6087 |    0.683  |   0.5003 |
| 2017 |        0.5597 |    0.6399 |   0.5389 |
| 2018 |        0.5155 |    0.6076 |   0.5588 |
| 2019 |        0.4765 |    0.5868 |   0.5984 |
| 2020 |        0.5341 |    0.6804 |   0.7013 |
| 2021 |        0.505  |    0.6794 |   0.7213 |
| 2022 |        0.4841 |    0.644  |   0.7729 |
| 2023 |        0.4585 |    0.6235 |   0.8408 |
| 2024 |        0.4378 |    0.6223 |   0.9042 |
| 2025 |        0.4439 |    0.635  |          |

---

## get_government_revenue
Get the government revenue of a variety of countries from the Global Macro Database (GMDB): what a government collects from taxes and other sources.

Government revenue is what a government collects from taxes and other sources. It answers how much of the economy's income passes through the public sector to pay for its spending, and, set against expenditure, whether the government needs to borrow.

The IMF's Government Finance Statistics Manual 2014 defines revenue as the transactions that raise the government's net worth: taxes, social contributions (such as social security contributions), grants from other governments and international organisations, and other revenue such as interest and dividends received, sales of goods and services, fees and fines.

The series comes for three levels of government: the central government; the general government, which adds state and local governments and social security funds; and the consolidated series, the combined series of the Global Macro Database (GMDB) with the widest coverage. The GMDB publishes revenue yearly and nominal, in millions of national currency, so levels are not comparable across countries with different currencies, but growth rates are.

Revenue grows with the economy and with inflation, as incomes, profits and spending rise, and faster than the economy when tax rates go up or when progressive income taxes take a larger share of rising incomes. In a recession it falls more than output, because profits and capital gains fall sharply, which is one of the automatic stabilisers of the budget. Revenue compares best against the size of the economy (the government revenue to GDP ratio), against expenditure (the government deficit) and against its own history.

**Also known as:** government income, public revenue.

**References:**

- paper | International Monetary Fund (2014). Government Finance Statistics Manual 2014: [https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf](https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Government revenue, consolidated, general and central government](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govrev, `gen_govrev`, cgovrev)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>level (str, optional):</u> The government the figures cover. Options are: "consolidated" (the Global
Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social
security), "central" (central government only). Defaults to "consolidated".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Revenue

**Notes:**

- The level of government matters: in federal countries much of the revenue is raised by states or provinces, so
central government revenue understates the public sector, and transfers between levels of government can count
twice when levels are added without consolidating them. Revenue from natural resources, such as oil royalties,
swings with commodity prices, and one-off items such as a tax amnesty or a large asset-related payment can
lift a single year. Countries differ in whether they deliver support through tax reliefs or through spending,
which lowers revenue in the first case and raises spending in the second for the same policy.
- Close relatives are the government revenue to GDP ratio, the government tax revenue, the government
expenditure, the government deficit and the government debt.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- Borrowing and the proceeds from selling assets such as land or state-owned companies are not revenue, as they
only change the form of the government's wealth.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2019-01-01', end_date="2025-12-31")

economics.get_government_revenue(countries=['United Kingdom', 'Canada', 'Japan'])
```

Which returns:

|      |   United Kingdom |           Canada |       Japan |
|:-----|-----------------:|-----------------:|------------:|
| 2019 | 856511           | 938667           | 1.97133e+08 |
| 2020 | 825025           | 919593           | 1.97357e+08 |
| 2021 | 917948           |      1.07553e+06 | 2.07143e+08 |
| 2022 |      1.04634e+06 |      1.17518e+06 | 2.16838e+08 |
| 2023 |      1.10774e+06 |      1.23487e+06 | 2.24713e+08 |
| 2024 |      1.1523e+06  |      1.31248e+06 | 2.33044e+08 |
| 2025 |      1.23387e+06 |      1.36827e+06 | 2.44853e+08 |

---

## get_government_revenue_to_gdp_ratio
Get the government revenue to GDP ratio of a variety of countries from the Global Macro Database (GMDB): what a government collects against the size of its economy.

The government revenue to GDP ratio sets what a government collects against the size of its economy, its nominal Gross Domestic Product. It answers how large a share of the economy's income passes through the public sector, the revenue side of the size of government.

The formula for the government revenue to GDP ratio is as follows:

$$
\text{Government Revenue to GDP Ratio} = \frac{\text{Government Revenue}}{\text{Nominal GDP}}
$$

Where government revenue is what the government collects from taxes, social contributions, grants and other revenue such as interest, dividends, fees and sales, as the IMF's Government Finance Statistics Manual 2014 defines it, and nominal GDP the value of the economy's output at current prices.

The series comes for three levels of government: the central government; the general government, which adds state and local governments and social security funds; and the consolidated series, the combined series of the Global Macro Database (GMDB) with the widest coverage. The GMDB publishes the ratio yearly in percent; it is returned as a decimal fraction (0.3104 for 31.04% of GDP).

A higher ratio means a larger public sector financed by the economy's income, which reflects choices about public services and social insurance as much as the efficiency of tax collection. Within a country the ratio is fairly stable from year to year, so a rise points to tax increases or to revenue that grows faster than the economy, such as progressive income taxes in an inflationary period; a fall to tax cuts or to a recession that hits profits and capital gains. Set against the government expenditure to GDP ratio it gives the deficit as a share of GDP.

**Also known as:** revenue to GDP ratio.

**References:**

- paper | International Monetary Fund (2014). Government Finance Statistics Manual 2014: [https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf](https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Government revenue to GDP, consolidated, general and central government](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govrev_GDP, gen_govrev_GDP, cgovrev_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>level (str, optional):</u> The government the figures cover. Options are: "consolidated" (the Global
Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social
security), "central" (central government only). Defaults to "consolidated".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Revenue to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here. The
revenue is that of the level of government selected (the consolidated government by default).
- The level of government matters most for comparisons: the central government ratio of a federal country leaves
out what states and provinces collect, so compare countries on the general government ratio. Countries that
pay pensions and health care through social security funds count those contributions as revenue, while
countries that leave them to private insurers do not, so a lower ratio can come with similar costs paid
privately. Resource revenues make the ratio of commodity exporters swing with prices, and nominal GDP in the
denominator is revised, which changes the ratio after the fact.
- Close relatives are the government revenue, the government tax revenue to GDP ratio, the government
expenditure to GDP ratio, the government deficit to GDP ratio and the government debt to GDP ratio.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_government_revenue_to_gdp_ratio(countries=['United States', 'Canada', 'Russia'])
```

Which returns:

|      |   United States |   Canada |   Russia |
|:-----|----------------:|---------:|---------:|
| 2015 |          0.3324 |   0.3996 |   0.3189 |
| 2016 |          0.3275 |   0.403  |   0.3292 |
| 2017 |          0.3343 |   0.4034 |   0.3336 |
| 2018 |          0.3169 |   0.4102 |   0.3554 |
| 2019 |          0.3167 |   0.4057 |   0.3568 |
| 2020 |          0.3239 |   0.4141 |   0.3516 |
| 2021 |          0.3351 |   0.4241 |   0.3572 |
| 2022 |          0.348  |   0.4103 |   0.338  |
| 2023 |          0.3146 |   0.4165 |   0.339  |
| 2024 |          0.3174 |   0.4222 |   0.3506 |
| 2025 |          0.3253 |   0.4219 |   0.3523 |

---

## get_government_tax_revenue
Get the government tax revenue of a variety of countries from the Global Macro Database (GMDB): what a government collects from taxes.

Government tax revenue is what a government collects from taxes. It answers how much the government raises through compulsory levies, the core of its revenue, and how the burden of financing the state develops over time.

The IMF's Government Finance Statistics Manual 2014 defines taxes as compulsory, unrequited amounts payable to the government: taxes on income, profits and capital gains, on payrolls, on property, on goods and services such as value added tax and excise duties, on international trade, and other taxes.

The series comes for three levels of government: the central government; the general government, which adds state and local governments and social security funds; and the consolidated series, the combined series of the Global Macro Database (GMDB) with the widest coverage. The GMDB publishes tax revenue yearly and nominal, in millions of national currency, so levels are not comparable across countries with different currencies, but growth rates are.

Tax revenue rises with the economy and with inflation, as the bases it is levied on (incomes, profits, spending, property values) grow. It grows faster than the economy when rates go up, when bases are broadened, or when progressive income taxes take a larger share of rising nominal incomes, and it falls faster than the economy in a recession, as corporate profits and capital gains drop. Tax revenue compares best against the size of the economy (the government tax revenue to GDP ratio), against total revenue, which adds non-tax sources, and against its own history.

**Also known as:** tax revenue, fiscal revenue.

**References:**

- paper | International Monetary Fund (2014). Government Finance Statistics Manual 2014: [https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf](https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf){:target="_blank"}
- paper | [OECD, Tax revenue](https://www.oecd.org/en/data/indicators/tax-revenue.html){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Government tax revenue, consolidated, general and central government](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govtax, `gen_govtax`, cgovtax)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>level (str, optional):</u> The government the figures cover. Options are: "consolidated" (the Global
Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social
security), "central" (central government only). Defaults to "consolidated".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Tax Revenue

**Notes:**

- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- The Government Finance Statistics Manual 2014 records social security contributions separately, as social
contributions, while the OECD's Revenue Statistics count them as taxes, so the tax total of a country depends on
which of the two conventions a source follows.
- The timing of tax collection can differ from the period the tax is due for, so a change in payment rules or a
large one-off payment can shift revenue between years. Tax reliefs, credits and deductions lower the revenue for
the same statutory rates, while countries that give support through spending instead show higher revenue for the
same policy. In federal countries much of the tax is collected by states or provinces, so the central government
series understates the burden. Taxes paid by the government to itself, such as taxes on public sector wages,
raise both revenue and expenditure.
- Close relatives are the government tax revenue to GDP ratio, the government revenue, the government expenditure
and the government deficit.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_government_tax_revenue(countries=['Kenya', 'Nigeria', 'South Africa'] )
```

Which returns:

|      |         Kenya |   South Africa |
|:-----|--------------:|---------------:|
| 2015 |   1.0216e+06  |    1.16848e+06 |
| 2016 |   1.14692e+06 |    1.24935e+06 |
| 2017 |   1.28657e+06 |    1.33015e+06 |
| 2018 |   1.35099e+06 |    1.41653e+06 |
| 2019 |   1.55782e+06 |    1.48503e+06 |
| 2020 |   1.54288e+06 |    1.38495e+06 |
| 2021 |   1.64048e+06 |    1.70199e+06 |
| 2022 |   1.99797e+06 |    1.83491e+06 |
| 2023 |   2.11082e+06 |    1.89676e+06 |
| 2024 |               |    2.02766e+06 |
| 2025 |               |    2.03308e+06 |

---

## get_government_tax_revenue_to_gdp_ratio
Get the government tax revenue to GDP ratio of a variety of countries from the Global Macro Database (GMDB): the tax burden against the size of the economy.

The government tax revenue to GDP ratio is the tax burden of a country: the taxes a government collects against the size of its economy, its nominal Gross Domestic Product. It answers how much of the economy's income the state takes in compulsory levies, and it is the usual starting point for comparing tax burdens across countries and over time.

The formula for the government tax revenue to GDP ratio is as follows:

$$
\text{Government Tax Revenue to GDP Ratio} = \frac{\text{Government Tax Revenue}}{\text{Nominal GDP}}
$$

Where government tax revenue is the compulsory, unrequited payments to the government on incomes, profits, payrolls, property, goods and services and trade, as the IMF's Government Finance Statistics Manual 2014 defines them, and nominal GDP the value of the economy's output at current prices.

The series comes for three levels of government: the central government; the general government, which adds state and local governments and social security funds; and the consolidated series, the combined series of the Global Macro Database (GMDB) with the widest coverage. The GMDB publishes the ratio yearly in percent; it is returned as a decimal fraction (0.1022 for 10.22% of GDP).

A higher ratio means a heavier tax burden on the economy as a whole, which pays for a larger public sector or for social insurance run by the state. A rising ratio points to higher rates, a broader base or progressive taxes taking more of rising incomes; a falling one to tax cuts or a recession that lowers profits and capital gains more than output. The ratio compares best with the country's own history and with countries at a similar income level and with a similar role for the state in pensions and health care.

**Also known as:** tax burden, tax to GDP ratio.

**References:**

- paper | International Monetary Fund (2014). Government Finance Statistics Manual 2014: [https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf](https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf){:target="_blank"}
- paper | [OECD, Tax revenue](https://www.oecd.org/en/data/indicators/tax-revenue.html){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Government tax revenue to GDP, consolidated, general and central government](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govtax_GDP, gen_govtax_GDP, cgovtax_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>level (str, optional):</u> The government the figures cover. Options are: "consolidated" (the Global
Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social
security), "central" (central government only). Defaults to "consolidated".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Tax Revenue to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here. The tax
revenue is that of the level of government selected (the consolidated government by default).
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- Whether social security contributions are taxes differs by convention: the OECD's Revenue Statistics count them,
which gives the tax-to-GDP ratios the OECD publishes, while the Government Finance Statistics Manual 2014
records them separately, which gives a lower ratio for countries that finance social insurance through
contributions. Comparing tax revenue to GDP ratios from the two conventions mixes them up. The central
government ratio of a federal country leaves out state and local taxes. A low ratio does not mean a light burden
on households when pensions and health insurance are paid to private funds instead, and the ratio says nothing
about who bears the taxes or how they distort decisions.
- Close relatives are the government tax revenue, the government revenue to GDP ratio, the government expenditure
to GDP ratio and the government deficit to GDP ratio.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_government_tax_revenue_to_gdp_ratio(
    countries=['United States', 'Canada', 'Mexico'])
```

Which returns:

|      |   United States |   Canada |   Mexico |
|:-----|----------------:|---------:|---------:|
| 2015 |          0.1994 |   0.2815 |   0.1323 |
| 2016 |          0.1958 |   0.2855 |   0.1401 |
| 2017 |          0.2031 |   0.2863 |   0.1358 |
| 2018 |          0.1874 |   0.2903 |   0.136  |
| 2019 |          0.1887 |   0.2857 |   0.1369 |
| 2020 |          0.1928 |   0.2976 |   0.1484 |
| 2021 |          0.2073 |   0.3021 |   0.1443 |
| 2022 |          0.2203 |   0.2938 |   0.1449 |
| 2023 |          0.1932 |   0.2958 |   0.1538 |
| 2024 |          0.1942 |   0.2959 |          |
| 2025 |          0.202  |   0.2925 |          |

---

## get_government_expenditure
Get the government expenditure of a variety of countries from the Global Macro Database (GMDB): what a government spends on goods, services, wages, transfers and interest.

Government expenditure is what a government spends on goods, services, wages, transfers and interest. It answers how much the public sector spends, on what kind of activities, and, set against revenue, whether it needs to borrow.

The IMF's Government Finance Statistics Manual 2014 defines expenditure as expense plus the net investment in nonfinancial assets.

The series comes for three levels of government: the central government; the general government, which adds state and local governments and social security funds; and the consolidated series, the combined series of the Global Macro Database (GMDB) with the widest coverage. The GMDB publishes expenditure yearly and nominal, in millions of national currency, so levels are not comparable across countries with different currencies, but growth rates are.

Expenditure grows with prices, wages and population, and in a recession it rises as unemployment benefits and other social payments go up while output falls, one of the automatic stabilisers of the budget. A rise beyond that points to discretionary policy: new programmes, stimulus or higher interest costs on a larger debt. Expenditure compares best against the size of the economy (the government expenditure to GDP ratio), against revenue (the government deficit) and against its own history, in inflation-adjusted terms when comparing long periods.

**Also known as:** government spending, public expenditure.

**References:**

- paper | International Monetary Fund (2014). Government Finance Statistics Manual 2014: [https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf](https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Government expenditure, consolidated, general and central government](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govexp, `gen_govexp`, cgovexp)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>level (str, optional):</u> The government the figures cover. Options are: "consolidated" (the Global
Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social
security), "central" (central government only). Defaults to "consolidated".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Expenditure

**Notes:**

- The level of government matters: in federal countries much of the spending on education, health and police is
done by states and local governments, so the central government series understates the public sector, and
transfers between levels of government count twice when levels are added without consolidating them. Countries
that support households through tax reliefs rather than spending show lower expenditure for the same policy.
Interest payments rise with rates and debt without any change in services, and one-off items such as bank
rescues or the assumption of a company's debts can lift a single year.
- Close relatives are the government expenditure to GDP ratio, the government expenditure by function, the
government interest expenditure, the government revenue and the government deficit.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- In the IMF's definition of government expenditure, expense covers the compensation of public employees, the use
of goods and services, the depreciation of public capital, interest, subsidies, grants, social benefits such as
pensions and unemployment benefits, and other expense; the net investment adds the spending on roads, buildings
and other fixed assets less their sales. Lending to others and buying shares are financial transactions and do
not count as expenditure.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_government_expenditure(countries=['Japan', 'China', 'India'])
```

Which returns:

|      |       Japan |       China |       India |
|:-----|------------:|------------:|------------:|
| 2015 | 2.06691e+08 | 2.1786e+07  | 3.65765e+07 |
| 2016 | 2.08867e+08 | 2.41238e+07 | 4.12501e+07 |
| 2017 | 2.09092e+08 | 2.71281e+07 | 4.4235e+07  |
| 2018 | 2.10865e+08 | 3.05534e+07 | 4.91601e+07 |
| 2019 | 2.14548e+08 | 3.38067e+07 | 5.35377e+07 |
| 2020 | 2.47428e+08 | 3.6053e+07  | 6.12564e+07 |
| 2021 | 2.43415e+08 | 3.74577e+07 | 7.03345e+07 |
| 2022 | 2.41313e+08 | 4.02806e+07 | 7.82555e+07 |
| 2023 | 2.39074e+08 | 4.23663e+07 | 8.60877e+07 |
| 2024 | 2.43693e+08 | 4.44027e+07 | 9.31256e+07 |
| 2025 | 2.51507e+08 | 4.44552e+07 | 9.84739e+07 |

---

## get_government_expenditure_to_gdp_ratio
Get the government expenditure to GDP ratio of a variety of countries from the Global Macro Database (GMDB): how large the government's spending is against the economy.

The government expenditure to GDP ratio shows how large a government's spending is against the size of its economy, its nominal Gross Domestic Product. It answers how big the public sector is, the spending side of the size of government, and how strongly fiscal policy leans against or with the cycle.

The formula for the government expenditure to GDP ratio is as follows:

$$
\text{Government Expenditure to GDP Ratio} = \frac{\text{Government Expenditure}}{\text{Nominal GDP}}
$$

Where government expenditure is the compensation of employees, purchases of goods and services, interest, subsidies, grants, social benefits and net investment in fixed assets, as the IMF's Government Finance Statistics Manual 2014 defines it, and nominal GDP the value of the economy's output at current prices.

The series comes for three levels of government: the central government; the general government, which adds state and local governments and social security funds; and the consolidated series, the combined series of the Global Macro Database (GMDB) with the widest coverage. The GMDB publishes the ratio yearly in percent; it is returned as a decimal fraction (0.3708 for 37.08% of GDP).

A higher ratio means a larger role for the state in the economy, from public services to social transfers. The ratio jumps in recessions, as social payments rise while GDP falls, and drifts down in expansions, so a change over a single year mixes policy with the cycle; comparing the ratio across cycles, or with the government revenue to GDP ratio, gives a better picture of the fiscal stance. It compares best with the country's own history and with countries that share a similar model of pensions and health care.

**Also known as:** government spending to GDP.

**References:**

- paper | International Monetary Fund (2014). Government Finance Statistics Manual 2014: [https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf](https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Government expenditure to GDP, consolidated, general and central government](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govexp_GDP, gen_govexp_GDP, cgovexp_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>level (str, optional):</u> The government the figures cover. Options are: "consolidated" (the Global
Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social
security), "central" (central government only). Defaults to "consolidated".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Expenditure to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here. The
expenditure is that of the level of government selected (the consolidated government by default).
- The government expenditure to GDP ratio is not the share of output the government uses up: transfers such as
pensions and benefits pass money on to households who spend it themselves, so a country with large transfers
has a high ratio and a smaller government consumption share. The central government ratio of a federal country
leaves out what states and local governments spend, and countries that support households through tax reliefs
show a lower ratio for the same policy. Interest payments raise the ratio when rates rise, without any change
in public services, and GDP revisions change the ratio after the fact.
- Close relatives are the government expenditure, the government expenditure by function to GDP ratio, the
government revenue to GDP ratio, the government deficit to GDP ratio and the total consumption to GDP ratio.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_government_expenditure_to_gdp_ratio(
    countries=['United States', 'Japan', 'Netherlands'])
```

Which returns:

|      |   United States |   Japan |   Netherlands |
|:-----|----------------:|--------:|--------------:|
| 2015 |          0.3791 |  0.3766 |        0.4525 |
| 2016 |          0.3818 |  0.3757 |        0.4391 |
| 2017 |          0.3788 |  0.37   |        0.4275 |
| 2018 |          0.3785 |  0.3705 |        0.4244 |
| 2019 |          0.3836 |  0.3752 |        0.421  |
| 2020 |          0.4736 |  0.4466 |        0.4781 |
| 2021 |          0.4542 |  0.4244 |        0.4591 |
| 2022 |          0.3849 |  0.4126 |        0.4328 |
| 2023 |          0.3931 |  0.3881 |        0.4401 |
| 2024 |          0.3966 |  0.3839 |        0.4429 |
| 2025 |          0.3981 |  0.3791 |        0.4486 |

---

## get_government_deficit
Get the government deficit of a variety of countries from the Global Macro Database (GMDB): how much more a government spends than it collects from taxes and other sources.

The government deficit is how much more a government spends than it collects from taxes and other sources, a shortfall it usually finances by borrowing. It answers how much new debt the government takes on in a year, or, as a surplus, how much it can repay.

The series is signed as a fiscal balance rather than as a deficit: a negative value is a deficit (spending exceeding revenue) and a positive value is a surplus. The IMF's Government Finance Statistics Manual 2014 calls this balance net lending (when positive) or net borrowing (when negative): revenue minus expense minus the net investment in nonfinancial assets.

The series comes for three levels of government: the central government; the general government, which adds state and local governments and social security funds; and the consolidated series, the combined series of the Global Macro Database (GMDB) with the widest coverage. The GMDB publishes the balance yearly and nominal, in millions of national currency.

The formula for the fiscal balance is as follows:

$$
\text{Fiscal Balance} = \text{Government Revenue} - \text{Government Expenditure}
$$

Where government revenue and expenditure are those of the same level of government, as the Government Finance Statistics Manual 2014 defines them.

The deficit widens in recessions, as revenue falls and social payments rise, and narrows in expansions, so part of it is cyclical and part reflects policy. The deficit compares best against the size of the economy (the government deficit to GDP ratio), against the debt it adds to, and against its own history.

**Also known as:** budget deficit, fiscal deficit.

**References:**

- paper | International Monetary Fund (2014). Government Finance Statistics Manual 2014: [https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf](https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Government deficit, consolidated, general and central government](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govdef, `gen_govdef`, cgovdef)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>level (str, optional):</u> The government the figures cover. Options are: "consolidated" (the Global
Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social
security), "central" (central government only). Defaults to "consolidated".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Deficit

**Notes:**

- Close relatives are the government deficit to GDP ratio, the government revenue, the government expenditure,
the government interest expenditure, the government debt and the government debt dynamics.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- The primary balance, the balance before interest payments, shows what the government does with its own policies,
and whether it stabilises the debt depends on that primary balance and on the gap between the interest rate on
the debt and the growth of the economy.
- As a level in national currency the government deficit does not compare across countries or over long periods of
inflation. Accounting choices move it: one-off revenues such as privatisations count as financing rather than
revenue under the Government Finance Statistics Manual 2014, but some national budgets report them as income;
guarantees and public companies outside the government sector can hide future costs; and bank rescues can
enlarge one year's deficit sharply. The balance of the central government differs from the general government
balance when states, local governments or social security funds run their own deficits or surpluses. First
estimates are revised as final accounts arrive.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_government_deficit(countries=['United States', 'Canada', 'Mexico'])
```

Which returns:

|      |     United States |   Canada |            Mexico |
|:-----|------------------:|---------:|------------------:|
| 2015 | -853792           |    -1231 | -742271           |
| 2016 |      -1.02094e+06 |    -9182 | -556067           |
| 2017 | -872728           |    -2401 | -233109           |
| 2018 |      -1.27096e+06 |     8046 | -517006           |
| 2019 |      -1.44074e+06 |     -400 | -569358           |
| 2020 |      -3.20097e+06 |  -243127 |      -1.03224e+06 |
| 2021 |      -2.82551e+06 |   -77523 |      -1.00013e+06 |
| 2022 | -961028           |    17672 |      -1.27619e+06 |
| 2023 |      -2.18266e+06 |    -4808 |      -1.36965e+06 |
| 2024 |      -2.31875e+06 |   -65919 |      -1.93368e+06 |
| 2025 |      -2.23721e+06 |   -57263 |                   |

---

## get_government_deficit_to_gdp_ratio
Get the government deficit to GDP ratio of a variety of countries from the Global Macro Database (GMDB): the shortfall of revenue against spending as a share of the economy.

The government deficit to GDP ratio is the budget balance as a share of the economy: how much more a government spends than it collects, a shortfall it usually finances by borrowing, against its nominal Gross Domestic Product.

The Global Macro Database (GMDB) publishes the ratio yearly for the consolidated, the general and the central government.

The formula is as follows:

$$
\text{Government Deficit to GDP Ratio} = \frac{\text{Government Revenue} - \text{Government Expenditure}}{\text{Nominal GDP}}
$$

The series is signed as a fiscal balance rather than as a deficit, a decimal fraction of GDP: -0.07068 means a deficit of 7.068% of GDP, and a positive value is a surplus.

The fiscal rules of the European Union set a reference value of 3% of GDP for the deficit. The balance includes interest payments and moves with the business cycle; the primary balance leaves out the interest and the cyclically adjusted balance the effect of the business cycle. A deficit that stays above the nominal growth rate times the debt ratio keeps pushing debt to GDP up.

**Also known as:** deficit-to-GDP, fiscal balance.

**References:**

- paper | [European Union, Protocol (No 12) on the excessive deficit procedure](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:12008M/PRO/12){:target="_blank"}
- source | Global Macro Database, [Government deficit to GDP, consolidated, general and central government](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govdef_GDP, gen_govdef_GDP, cgovdef_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>level (str, optional):</u> The government the figures cover. Options are: "consolidated" (the Global
Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social
security), "central" (central government only). Defaults to "consolidated".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Deficit to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here. The
revenue and expenditure are those of the level of government selected (the consolidated government by
default).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

government_deficit_to_gdp_ratio = economics.get_government_deficit_to_gdp_ratio()

government_deficit_to_gdp_ratio.loc[:, ['New Zealand', 'Australia', 'United Kingdom']]
```

Which returns:

|      |   New Zealand |   Australia |   United Kingdom |
|:-----|--------------:|------------:|-----------------:|
| 2015 |        0.0012 |     -0.0104 |          -0.045  |
| 2016 |        0.0115 |     -0.0155 |          -0.0327 |
| 2017 |        0.0162 |     -0.0063 |          -0.0246 |
| 2018 |        0.0083 |     -0.0056 |          -0.0219 |
| 2019 |       -0.0028 |     -0.0121 |          -0.0246 |
| 2020 |       -0.0758 |     -0.1142 |          -0.1291 |
| 2021 |       -0.0388 |     -0.0417 |          -0.0774 |
| 2022 |       -0.0292 |     -0.0193 |          -0.0473 |
| 2023 |       -0.0348 |     -0.0135 |          -0.0604 |
| 2024 |       -0.0299 |     -0.0277 |          -0.0613 |
| 2025 |       -0.0333 |     -0.0393 |          -0.0546 |

---

## get_government_interest_expenditure
Get the government interest expenditure of a variety of countries from the IMF's Government Finance Statistics: the interest a government pays on its debt.

Government interest expenditure is the interest a government owes on its debt. The IMF's Government Finance Statistics record it for the general government (the central, state and local governments and the social security funds together) as GFS item 24, interest payable, which is D.41 in the national accounts.

The interest is recorded when it accrues rather than when it is paid, and before the interest the government receives is netted against it. It is therefore higher than the net interest of a national budget: for the United States, the general government interest also covers the states and local governments, and the federal net interest the Congressional Budget Office reports subtracts the interest the federal government receives.

A rising interest bill can come from more debt or from debt being refinanced at higher rates, and the level alone does not separate the two, so read it beside the debt to GDP ratio. The amounts are in millions of national currency, so compare countries through their growth rates rather than through their levels.

**Also known as:** interest payments, debt service cost, interest outlays, cost of government debt.

**References:**

- source | International Monetary Fund, [Quarterly Government Finance Statistics, general government interest](https://data.imf.org/en/datasets/IMF.STA:QGFS){:target="_blank"} (QGFS, G24_T_XDC)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "quarterly" (quarterly
data), "yearly" (yearly data). Defaults to None, which is quarterly, the highest frequency
published.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Interest Expenditure

**Notes:**

- The figures are quarterly (the default) or yearly. Quarterly figures are not seasonally adjusted; a trailing
window of four gives the interest over the last four quarters.
- Countries outside the IMF's quarterly statistics are left out with a warning.
- For countries outside these statistics, the government expenditure by function with the Public Debt
Transactions function has the yearly public debt transactions (COFOG 01.7, mostly interest) of around 180
countries.
- The IMF's Quarterly Government Finance Statistics on interest expenditure cover around 40 economies, among which
the United States, the euro area and its members, the United Kingdom, Canada, Australia, Brazil, Turkey and
Indonesia, in millions of national currency. Levels are therefore not comparable across countries with different
currencies, but growth rates are.
- Data comes from the IMF's Quarterly Government Finance Statistics, further information can be found within
[https://data.imf.org/en/datasets/IMF.STA:QGFS](https://data.imf.org/en/datasets/IMF.STA:QGFS){:target="_blank"}

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_government_interest_expenditure(
    countries=['United States', 'Germany', 'Italy'], period='yearly')
```

Which returns:

|      |    United States |   Germany |   Italy |
|:-----|-----------------:|----------:|--------:|
| 2015 | 428286           |     42913 |   68116 |
| 2016 | 468186           |     37888 |   66258 |
| 2017 | 494638           |     34489 |   65333 |
| 2018 | 571996           |     31787 |   64366 |
| 2019 | 606869           |     28052 |   60214 |
| 2020 | 541832           |     22390 |   57125 |
| 2021 | 631404           |     21756 |   63003 |
| 2022 | 815793           |     28018 |   81614 |
| 2023 | 997791           |     36848 |   77780 |
| 2024 |      1.17905e+06 |     45828 |   85484 |
| 2025 |      1.24322e+06 |     49544 |   87145 |

---

## get_government_interest_expenditure_to_gdp_ratio
Get the government interest expenditure to GDP ratio of a variety of countries from the IMF: the interest a government pays on its debt against the size of its economy.

The government interest expenditure to GDP ratio is the interest burden of a government: the interest the general government owes on its debt (GFS item 24, interest payable, D.41 in the national accounts) as a share of the Gross Domestic Product (GDP). It shows how much of the economy's output goes to servicing government debt. It rises with the debt ratio and with the interest rate the debt is refinanced at, and is the item that turns a primary balance into the overall balance.

The formula is as follows:

$$
\text{Government Interest Expenditure to GDP Ratio} = \frac{\text{Interest Payable}}{\text{Nominal GDP}}
$$

The ratio is a decimal fraction (0.0402 for 4.02% of GDP). On quarterly data the interest and the GDP are both summed over the last four quarters, an annual ratio without seasonal swings, and on yearly data over the year.

The ratio is roughly the average interest rate on the government's debt times its debt to GDP ratio, so a rise comes from a higher rate, more debt or both, and the debt dynamics of the government module separate the two. Compare countries and years on the same IMF definitions of interest and GDP.

**Also known as:** interest to GDP, debt service to GDP.

**References:**

- source | International Monetary Fund, [Quarterly Government Finance Statistics, general government interest](https://data.imf.org/en/datasets/IMF.STA:QGFS){:target="_blank"} (QGFS, G24_T_XDC)
- source | International Monetary Fund, [Quarterly National Economic Accounts, nominal GDP](https://data.imf.org/en/datasets/IMF.STA:QNEA){:target="_blank"} (QNEA, B1GQ)
- source | International Monetary Fund, [Annual National Economic Accounts, nominal GDP](https://data.imf.org/en/datasets/IMF.STA:ANEA){:target="_blank"} (ANEA, B1GQ)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "quarterly" (the ratio over
the four quarters up to each quarter), "yearly" (the ratio over the calendar year). Defaults to
None, which is quarterly, the highest frequency published.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Interest Expenditure to GDP Ratio

**Notes:**

- The quarterly GDP is not seasonally adjusted, like the interest.
- Countries outside the IMF's quarterly statistics are left out with a warning.
- Both the interest and the GDP come from the IMF: its Quarterly Government Finance Statistics and its National
Economic Accounts, for around 40 economies. The interest is on an accrual basis and before interest received is
netted, so it is higher than the net interest of a national budget (see the government interest expenditure).
Comparing it with the spending on a function, such as defence with the government expenditure by function to GDP
ratio, uses the same general government and the same GDP.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_government_interest_expenditure_to_gdp_ratio(
    countries=['United States', 'Germany', 'Italy', 'United Kingdom'], period='yearly')
```

Which returns:

|      |   United States |   Germany |   Italy |   United Kingdom |
|:-----|----------------:|----------:|--------:|-----------------:|
| 2015 |          0.0234 |    0.0139 |  0.041  |           0.0244 |
| 2016 |          0.0249 |    0.0118 |  0.0389 |           0.0256 |
| 2017 |          0.0252 |    0.0103 |  0.0375 |           0.028  |
| 2018 |          0.0277 |    0.0092 |  0.0363 |           0.0258 |
| 2019 |          0.0282 |    0.0079 |  0.0334 |           0.0229 |
| 2020 |          0.0253 |    0.0064 |  0.0343 |           0.0208 |
| 2021 |          0.0266 |    0.0059 |  0.0343 |           0.0277 |
| 2022 |          0.0313 |    0.007  |  0.0408 |           0.0426 |
| 2023 |          0.0359 |    0.0087 |  0.0363 |           0.0322 |
| 2024 |          0.0402 |    0.0104 |  0.0387 |           0.0292 |
| 2025 |          0.0404 |    0.0109 |  0.0385 |           0.0332 |

---

## get_government_interest_expenditure_to_revenue_ratio
Get the government interest expenditure to revenue ratio of a variety of countries from the IMF: the share of its revenue a government spends on interest.

The government interest expenditure to revenue ratio is the share of its revenue a government spends on interest: the interest the general government owes on its debt (GFS item 24, interest payable) over its revenue (GFS item 1: taxes, social contributions, grants and other revenue). Rating agencies use it to measure debt affordability, as it says how much of what the government collects is committed to its creditors before anything else is paid for.

Both come from the IMF's Quarterly Government Finance Statistics for the same general government, for around 40 economies, on an accrual basis, with the interest before interest received is netted.

The formula is as follows:

$$
\text{Government Interest Expenditure to Revenue Ratio} = \frac{\text{Interest Payable}}{\text{Government Revenue}}
$$

The ratio is a decimal fraction (0.1351 for 13.51% of revenue). On quarterly data the interest and the revenue are both summed over the last four quarters, an annual ratio without the seasonal swings of tax receipts, and on yearly data over the year.

A rising share means less of what the government collects is left for other spending, and it can rise with a fall in revenue in a downturn even when the interest bill is unchanged. The four-quarter sum has no seasonal swings, so consecutive quarters can be compared directly.

**Also known as:** interest to revenue, interest burden on revenue, debt affordability.

**References:**

- source | International Monetary Fund, [Quarterly Government Finance Statistics, general government interest and revenue](https://data.imf.org/en/datasets/IMF.STA:QGFS){:target="_blank"} (QGFS, G24_T_XDC, G1_T_XDC)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "quarterly" (the ratio over
the four quarters up to each quarter), "yearly" (the ratio over the calendar year). Defaults to
None, which is quarterly, the highest frequency published.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Interest Expenditure to Revenue Ratio

**Notes:**

- Countries outside the IMF's quarterly statistics are left out with a warning.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2024-01-01', end_date="2025-12-31")

economics.get_government_interest_expenditure_to_revenue_ratio(
    countries=['United States', 'France', 'Canada'])
```

Which returns:

|        |   United States |   France |   Canada |
|:-------|----------------:|---------:|---------:|
| 2024Q1 |          0.1258 |   0.038  |   0.0788 |
| 2024Q2 |          0.1301 |   0.0386 |   0.0805 |
| 2024Q3 |          0.1335 |   0.0402 |   0.0822 |
| 2024Q4 |          0.1351 |   0.04   |   0.082  |
| 2025Q1 |          0.1354 |   0.0416 |   0.0812 |
| 2025Q2 |          0.1347 |   0.0418 |   0.0808 |
| 2025Q3 |          0.1334 |   0.0423 |   0.0792 |
| 2025Q4 |          0.1325 |   0.0427 |   0.08   |

---

## get_government_expenditure_by_function
Get the government expenditure by function of a variety of countries from the IMF: what a government spends on health, education, defence, social protection and its other functions.

Government expenditure by function splits the spending of the general government (the central, state and local governments and the social security funds together) by purpose: health, education, defence, social protection and its other functions. The split follows the United Nations' Classification of the Functions of Government (COFOG), which Eurostat, the OECD and the IMF all publish.

The IMF's Government Finance Statistics hold the expenditure by function yearly for around 180 countries, in millions of national currency; the most recent year is usually one or two years back.

The ten COFOG divisions are General Public Services, Defence, Public Order and Safety, Economic Affairs, Environmental Protection, Housing and Community Amenities, Health, Recreation, Culture and Religion, Education and Social Protection, which add up to the Total. General Public Services include the Public Debt Transactions (group 01.7), which are mostly the interest on government debt, also available as a function of its own where a country reports it. Defence is military and civil defence, foreign military aid and defence research; military pensions are Social Protection.

Levels are not comparable across countries with different currencies, but growth rates are, and the government expenditure by function to GDP ratio gives the shares of GDP.

Data comes from the IMF's Government Finance Statistics, further information can be found within [https://data.imf.org/en/datasets/IMF.STA:GFS_COFOG](https://data.imf.org/en/datasets/IMF.STA:GFS_COFOG){:target="_blank"}

**Also known as:** COFOG, government spending by function, defence spending, military spending, health spending, education spending, social spending.

**References:**

- source | International Monetary Fund, [Government Finance Statistics, expenditure by function of government (COFOG)](https://data.imf.org/en/datasets/IMF.STA:GFS_COFOG){:target="_blank"} (GFS_COFOG, G2MF)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>functions (list[str] &#124; str &#124; None, optional):</u> The functions to return, a list or a
comma-separated string of the ten divisions above, "Public Debt Transactions"
or "Total". Defaults to None, which returns the ten divisions.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Expenditure by Function, with a
(Country, Function) column

**Notes:**

- The columns are a country and a function each; a country without data for a function has no column for it,
and countries without data are left out with a warning.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2018-01-01', end_date="2025-12-31")

expenditure = economics.get_government_expenditure_by_function(
    countries=['United States', 'Germany'], functions='Defence,Health,Education')

expenditure['United States']
```

Which returns:

|      |   Defence |      Health |   Education |
|:-----|----------:|------------:|------------:|
| 2018 |    660147 | 1.91712e+06 | 1.22016e+06 |
| 2019 |    712831 | 2.0491e+06  | 1.26193e+06 |
| 2020 |    744556 | 2.26781e+06 | 1.28909e+06 |
| 2021 |    762090 | 2.45445e+06 | 1.37456e+06 |
| 2022 |    775165 | 2.64297e+06 | 1.47586e+06 |
| 2023 |    843209 | 2.79374e+06 | 1.54819e+06 |
| 2024 |    911017 | 3.01146e+06 | 1.63922e+06 |

---

## get_government_expenditure_by_function_to_gdp_ratio
Get the government expenditure by function to GDP ratio of a variety of countries from the IMF: the size of each function of government against the economy.

Government expenditure by function to GDP is the spending of the general government on each function of the United Nations' Classification of the Functions of Government (COFOG) as a share of the Gross Domestic Product (GDP). Shares of GDP make the functions comparable across countries and over time, such as against NATO's defence spending targets, which are set as a share of GDP.

The IMF publishes the shares yearly for around 180 countries; the most recent year is usually one or two years back.

For the interest on the debt, the government interest expenditure to GDP ratio uses the same general government and the same GDP, so the two together answer whether a government pays more in interest than it spends on defence.

The formula is as follows, with Function Expenditure the expenditure on the function:

$$
\text{Government Expenditure by Function to GDP Ratio} = \frac{\text{Function Expenditure}}{\text{Nominal GDP}}
$$

The ratio is a decimal fraction (0.0311 for 3.11% of GDP).

Each function follows the COFOG classification rather than a national budget line, so a function's total can differ from the budget of the ministry that carries its name, and countries compare only on that shared definition. A change in the ratio can come from the spending or from GDP, so read the spending in its own amount before attributing a move to the government.

**Also known as:** defence spending to GDP, military spending to GDP, health spending to GDP, education spending to GDP, social spending to GDP, COFOG to GDP.

**References:**

- source | International Monetary Fund, [Government Finance Statistics, expenditure by function of government in percent of GDP](https://data.imf.org/en/datasets/IMF.STA:GFS_COFOG){:target="_blank"} (GFS_COFOG, G2MF, POGDP_PT)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>functions (list[str] &#124; str &#124; None, optional):</u> The functions to return, a list or a
comma-separated string of the ten COFOG divisions, "Public Debt Transactions"
or "Total". Defaults to None, which returns the ten divisions.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Government Expenditure by Function to GDP
Ratio, with a (Country, Function) column

**Notes:**

- The ratio is the IMF's own figure, published in percent and divided by 100 here.
- The ten divisions, the Public Debt Transactions (group 01.7, mostly interest) and the Total are described with
the government expenditure by function. Defence covers military and civil defence, foreign military aid and
defence research, not military pensions, so it differs from NATO's definition and from a national defence
budget.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

defence = economics.get_government_expenditure_by_function_to_gdp_ratio(
    countries=['United States', 'Japan', 'Germany', 'United Kingdom'], functions='Defence')

defence.xs('Defence', axis=1, level='Function')
```

Which returns:

|      |   United States |   Japan |   Germany |   United Kingdom |
|:-----|----------------:|--------:|----------:|-----------------:|
| 2015 |          0.0327 |  0.0086 |    0.0094 |           0.0198 |
| 2016 |          0.0318 |  0.0079 |    0.0096 |           0.0189 |
| 2017 |          0.0314 |  0.0085 |    0.0099 |           0.0185 |
| 2018 |          0.032  |  0.009  |    0.0105 |           0.0183 |
| 2019 |          0.0331 |  0.0089 |    0.0106 |           0.0196 |
| 2020 |          0.0348 |  0.0092 |    0.0112 |           0.0214 |
| 2021 |          0.0321 |  0.0099 |    0.0114 |           0.0212 |
| 2022 |          0.0298 |  0.0092 |    0.0115 |           0.0214 |
| 2023 |          0.0303 |  0.0105 |    0.0125 |           0.022  |
| 2024 |          0.0311 |  0.013  |    0.0135 |           0.0225 |

---

## get_government_debt_dynamics
Get the government debt dynamics of a variety of countries: the interest-growth differential ($$r - g$$) and the primary balance that keeps the debt-to-GDP ratio stable, next to the primary balance the government ran.

Government debt dynamics describe how the debt-to-GDP ratio moves from year to year. Each year the ratio of the year before grows with the interest on the debt, shrinks with the growth of nominal GDP and falls by the primary balance (the budget balance before interest):

$$
\text{Debt to GDP}_{t} = \frac{\text{Debt to GDP}_{t-1} \cdot (1 + \text{Effective Interest Rate})}{1 + \text{Nominal GDP Growth}} - \text{Primary Balance}_{t}
$$

The interest-growth differential ($$r - g$$), the effective interest rate minus the growth of nominal GDP, therefore decides how much primary balance keeps the ratio stable. When r is below g, as Blanchard (2019) documents for most of US history, debt shrinks relative to GDP without a primary surplus and a primary deficit can still keep the ratio stable; when r exceeds g, a primary surplus is needed.

The Effective Interest Rate is the interest of the year over the debt at the end of the year before, with Debt to GDP(t-1) the ratio of the year before. The formula is as follows:

$$
\text{Effective Interest Rate} = \frac{\text{Interest to GDP} \cdot (1 + \text{Nominal GDP Growth})}{\text{Debt to GDP}_{t-1}}
$$

$$
\text{Interest Growth Differential} = \text{Effective Interest Rate} - \text{Nominal GDP Growth}
$$

$$
\text{Primary Balance} = \text{Budget Balance to GDP} + \text{Interest to GDP}
$$

$$
\text{Debt Stabilizing Primary Balance} = \frac{\text{Interest Growth Differential}}{1 + \text{Nominal GDP Growth}} \cdot \text{Debt to GDP}_{t-1}
$$

$$
\text{Primary Balance Gap} = \text{Primary Balance} - \text{Debt Stabilizing Primary Balance}
$$

The Primary Balance Gap compares the primary balance the government ran with the one that stabilizes the debt: it is negative when the debt-to-GDP ratio rises. Every value is a decimal (0.03 for 3%, or 3% of GDP), yearly, with a positive primary balance a surplus.

**Also known as:** $$r - g$$, r minus g, interest-growth differential, snowball effect, debt-stabilising primary balance, fiscal sustainability gap.

**References:**

- paper | Blanchard, O. (2019). "Public Debt and Low Interest Rates." American Economic Review, 109(4), 1197-1229.
- paper | International Monetary Fund (2013). "Staff Guidance Note for Public Debt Sustainability Analysis in Market-Access Countries." IMF Policy Paper, 9 May 2013.
- source | Global Macro Database, [Government debt and deficit to GDP, nominal GDP](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (govdebt_GDP, govdef_GDP, nGDP)
- source | International Monetary Fund, [Government Finance Statistics, general government interest](https://data.imf.org/en/datasets/IMF.STA:QGFS){:target="_blank"} (QGFS, G24_T_XDC)
- source | International Monetary Fund, [Annual National Economic Accounts, nominal GDP](https://data.imf.org/en/datasets/IMF.STA:ANEA){:target="_blank"} (ANEA, B1GQ)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None,
which includes every country with interest expenditure and debt.
- <u>level (str, optional):</u> The government the debt and budget balance cover. Options are: "consolidated" (the
Global Macro Database's combination of general and central government figures, with the longest
history), "general" (general government: central, state and local government and social security,
as the interest expenditure covers), "central" (central government only). Defaults to "general".
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "pct_change", "yoy", "zscore:60" or "hp_cycle" (Hodrick-Prescott),
before growth and the date range, on the history before the start date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Effective Interest Rate, Nominal GDP Growth, Interest-Growth Differential, Debt to GDP
Ratio, Primary Balance, Debt-Stabilizing Primary Balance and Primary Balance Gap per country and year.

**Notes:**

- The Interest Growth Differential and Debt Stabilizing Primary Balance are the columns Interest-Growth
Differential and Debt-Stabilizing Primary Balance.
- The interest is the general government's interest expenditure of the IMF's government finance statistics, as a
share of GDP (around 40 economies, see the government interest expenditure to GDP ratio); the debt and budget
balance to GDP and the nominal GDP come from the Global Macro Database. The interest is gross (before interest
received), so the effective interest rate is that of the gross debt.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2019-01-01', end_date='2024-12-31')

economics.get_government_debt_dynamics(countries=['United States', 'Italy'])['Italy'].T
```

Which returns:

|                                  |   2019 |    2020 |    2021 |    2022 |    2023 |   2024 |
|:---------------------------------|-------:|--------:|--------:|--------:|--------:|-------:|
| Effective Interest Rate          | 0.0252 |  0.0236 |  0.0244 |  0.0304 |  0.0283 | 0.0299 |
| Nominal GDP Growth               | 0.0148 | -0.0743 |  0.1033 |  0.0844 |  0.0724 | 0.0277 |
| Interest-Growth Differential     | 0.0104 |  0.098  | -0.0789 | -0.0541 | -0.0441 | 0.0023 |
| Debt to GDP Ratio                | 1.339  |  1.5438 |  1.4582 |  1.3836 |  1.3394 | 1.3474 |
| Primary Balance                  | 0.0184 | -0.0598 | -0.0548 | -0.0402 | -0.0345 | 0.005  |
| Debt-Stabilizing Primary Balance | 0.0138 |  0.1417 | -0.1103 | -0.0727 | -0.0569 | 0.0029 |
| Primary Balance Gap              | 0.0046 | -0.2015 |  0.0555 |  0.0325 |  0.0224 | 0.0021 |

---

## get_trust_in_government
Get the trust in government of a variety of countries: the share of people who have confidence in their national government.

Trust in government is the share of people who report having confidence in their national government. It answers how much legitimacy and support a government has among its citizens, which matters for how well it can carry out reforms, collect taxes and steer the public through a crisis.

It is the share of respondents answering "yes" (the other response categories being "no" and "don't know") to the survey question: "In this country, do you have confidence in... national government?" The question is that of the Gallup World Poll. The OECD publishes it in its How's Life? well-being database, yearly, as a decimal fraction of that population (0.3933 for 39.33%), for both sexes and all education levels together.

A higher share points to more confidence in the national government. The share moves with the economy, with scandals and with elections, and it can rise for a while at the start of a crisis as people rally behind their leaders, so year-to-year changes reflect events as much as lasting attitudes. It compares best with the country's own history and with countries of a similar political system, and alongside other measures of institutional trust such as trust in the courts or the police.

**Also known as:** political trust, institutional trust.

**References:**

- paper | [OECD, Trust in government](https://www.oecd.org/en/data/indicators/trust-in-government.html){:target="_blank"}
- paper | OECD (2017). OECD Guidelines on Measuring Trust. OECD Publishing, Paris: [https://www.oecd.org/en/publications/oecd-guidelines-on-measuring-trust_9789264278219-en.html](https://www.oecd.org/en/publications/oecd-guidelines-on-measuring-trust_9789264278219-en.html){:target="_blank"}
- source | OECD, [How's Life? Well-being, trust in the national government](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_HSL%40DF_HSL_FWB&df[ag]=OECD.WISE.WDP){:target="_blank"} (DSD_HSL@DF_HSL_FWB, 14_3)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Trust in Government.

**Notes:**

- The breakdowns by sex and education level that the OECD publishes alongside it are not returned. Due to
small sample sizes, the OECD pools the country averages of these breakdowns (by age, gender and education)
over 2010-18 to improve the accuracy of the estimates.
- The survey answer is a single yes or no, so it shows how many people trust the government but not how
strongly, and as a survey of a national sample the yearly share carries a sampling error. People may read
"national government" as the government of the day or as the institutions of the state, and the reading
differs across languages and political cultures, so differences between countries mix trust with how the
question is understood. Surveys that ask the same question on a scale, as the OECD's own Trust Survey does,
give different levels for the same country.
- Related measures are the economic policy uncertainty and the geopolitical risk index, which follow politics
through news coverage rather than surveys, and the poverty rate and the income inequality, which the OECD
reports among the same well-being indicators.
- The sample of the Gallup World Poll is designed ex ante to be nationally representative of the population aged
15 and over.
- The OECD's Guidelines on Measuring Trust (2017) set out how such survey questions are framed and how far their
answers can be compared.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(end_date="2025-12-31")

trust_in_government = economics.get_trust_in_government()

trust_in_government.loc[:, ['United States', 'Greece', 'Japan']]
```

Which returns:

|      |   United States |   Greece |   Japan |
|:-----|----------------:|---------:|--------:|
| 2006 |          0.4756 |   0.4345 |  0.2952 |
| 2007 |          0.4756 |   0.4345 |  0.2952 |
| 2008 |          0.4335 |   0.2764 |  0.2478 |
| 2009 |          0.4335 |   0.2764 |  0.2478 |
| 2010 |          0.4335 |   0.2764 |  0.2478 |
| 2011 |          0.34   |   0.1483 |  0.2528 |
| 2012 |          0.34   |   0.1483 |  0.2528 |
| 2013 |          0.34   |   0.1483 |  0.2528 |
| 2014 |          0.3309 |   0.2527 |  0.3649 |
| 2015 |          0.3309 |   0.2527 |  0.3649 |
| 2016 |          0.3309 |   0.2527 |  0.3649 |
| 2017 |          0.3544 |   0.2311 |  0.4029 |
| 2018 |          0.3544 |   0.2311 |  0.4029 |
| 2019 |          0.3544 |   0.2311 |  0.4029 |
| 2020 |          0.3933 |   0.3518 |  0.3819 |
| 2021 |          0.3933 |   0.3518 |  0.3819 |
| 2022 |          0.3933 |   0.3518 |  0.3819 |
| 2023 |          0.2944 |   0.2732 |  0.3215 |
| 2024 |          0.2944 |   0.2732 |  0.3215 |
| 2025 |          0.2944 |   0.2732 |  0.3215 |

---

## get_long_run_asset_returns
Get the yearly total returns of equity, housing, government bonds and bills of 18 advanced economies from 1870, from the Jordà-Schularick-Taylor Macrohistory Database.

The Jordà-Schularick-Taylor Macrohistory Database holds the yearly total returns of the main asset classes of 18 advanced economies from 1870 to 2020. It is the database of Jordà, Knoll, Kuvshinov, Schularick and Taylor (2019, "The Rate of Return on Everything, 1870-2015", Quarterly Journal of Economics). A century and a half of returns across wars, depressions and inflations is what calibrates the long-run trend, the equity and housing risk premia and the cycles of scenario generators for 50 to 100-year horizons.

Returns are decimal fractions (0.08 for 8%) in local currency, and in real terms they are deflated by consumer price inflation.

The returns are nominal unless real is set, which divides each year's return by that year's CPI change, so a high return in a high-inflation decade may not be a gain in purchasing power. Set equity and housing returns against bills and bonds to read the premium of the riskier asset, and read a single decade against the full history.

**Also known as:** rate of return on everything, long-run returns, JST macrohistory, historical equity premium.

**References:**

- source | Jordà-Schularick-Taylor Macrohistory Database, [JST Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (R6)

**Args:**

- <u>asset_class (str, optional):</u> The asset class. Options are: "equity" (dividends reinvested),
"housing" (rental income included), "bonds" (long-term government bonds, coupons included),
"bills" (short-term government bills), "risky" (a wealth-weighted mix of equity and housing),
"safe" (a mix of bonds and bills), "wealth" (all of them weighted by their share of national
wealth). Defaults to "equity".
- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include. Defaults
to None, which includes all of them.
- <u>real (bool, optional):</u> Whether to deflate the returns by consumer price
inflation. Defaults to False.
- <u>accept_licence (bool, optional):</u> Confirms that the data is used for
non-commercial purposes, as its licence (CC BY-NC-SA 4.0) requires. Defaults
to False, which returns nothing.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The returns as decimals, indexed by year with a column per country.

**Notes:**

- The data is retrieved from macrohistory.net when needed and is not distributed with the Finance Toolkit.
- The asset classes are equity (dividends reinvested), housing (rental income included), long-term government
bonds (coupons included), short-term government bills, risky assets (a wealth-weighted mix of equity and
housing), safe assets (a mix of bonds and bills) and wealth (all of them weighted by their share of national
wealth). The countries are Australia, Belgium, Canada, Denmark, Finland, France, Germany, Ireland, Italy,
Japan, the Netherlands, Norway, Portugal, Spain, Sweden, Switzerland, the United Kingdom and the United
States, with gaps in the war years.
- The Jordà-Schularick-Taylor database is licensed under CC BY-NC-SA 4.0: it may be used for non-commercial
purposes with attribution, and its authors expressly exclude commercial data providers. Accepting the licence
confirms that the use is non-commercial.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2011-01-01', end_date='2020-12-31')

economics.get_long_run_asset_returns(
    asset_class='equity',
    countries=['United States', 'United Kingdom', 'Germany', 'Japan'],
    real=True,
    accept_licence=True,
)
```

Which returns:

|      |   United States |   United Kingdom |   Germany |   Japan |
|:-----|----------------:|-----------------:|----------:|--------:|
| 2011 |         -0.0085 |          -0.0755 |   -0.1688 | -0.0456 |
| 2012 |          0.1448 |           0.0906 |    0.2654 | -0.0431 |
| 2013 |          0.2767 |           0.1752 |    0.2475 |  0.7158 |
| 2014 |          0.1389 |          -0.0026 |    0.0231 |  0.0742 |
| 2015 |          0.0193 |           0.0106 |    0.1058 |  0.1029 |
| 2016 |          0.0233 |           0.1465 |    0.0529 |  0.0063 |
| 2017 |          0.1679 |           0.1107 |    0.1442 |  0.2135 |
| 2018 |          0.1149 |          -0.1176 |   -0.1843 | -0.16   |
| 2019 |          0.0624 |           0.1629 |    0.2113 |  0.1793 |
| 2020 |          0.1115 |          -0.1025 |    0.0719 |  0.0786 |

---

## get_millennium_of_macroeconomic_data
Get the headline annual series of the Bank of England's "A millennium of macroeconomic data for the UK": British output, prices, rates and asset prices over centuries.

"A millennium of macroeconomic data for the UK" is the Bank of England's collection of British economic history (Thomas and Dimsdale, version 3.1). It holds around eighty series of output, population, employment, prices, wages, interest rates, asset prices, exchange rates, money, credit and public finances, from as early as 1086 (GDP and population), 1209 (consumer prices), 1694 (Bank Rate) and 1700 (share prices) to 2016. It is the longest consistent record of interest rates, inflation and asset prices of any economy, which makes it the reference for calibrating the very long-run behaviour of scenario generators. The dataset is not updated anymore.

The series keep the names of the dataset, such as "Bank Rate", "Consols / long-term government bond yields", "Corporate bond yields", "Share prices", "Consumer price index", "Consumer price inflation", "House price index" and "$/£ exchange rate". Rates, growth rates and shares of GDP are decimal fractions (0.05 for 5%); levels, indices and exchange rates are as published.

The formula is as follows, with $$\text{CPI}_{\text{Latest}}$$ the index of the latest year:

$$
\text{Real Value} = \frac{\text{Value} \cdot \text{CPI}_{\text{Latest}}}{\text{CPI}}
$$

A move across decades shows the regime of an era, while a single year is read within its own history. The early values rest on thinner evidence than the recent ones, so a change between two early dates is less certain than one in recent decades.

**Also known as:** three centuries of macroeconomic data, BoE millennium dataset, long run UK data.

**References:**

- source | Bank of England, [A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (A1. Headline series)
- source | Global Macro Database, [Consumer price index](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (CPI)

**Args:**

- <u>series (list[str] &#124; str &#124; None, optional):</u> The series to include, matched on
(part of) their name without regard to case, e.g. "Bank Rate" or ["consols",
"share prices"]. Defaults to None, which includes all of them.
- <u>deflate_with (str &#124; None, optional):</u> The country whose yearly consumer price index
the series are deflated with, e.g. "United States" for the dollar oil price
or "United Kingdom" for sterling series. Defaults to None, which returns the
series as published.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The series, indexed by year with a column per series.

**Notes:**

- A second column of a series, such as its growth rate or its share of GDP, carries that unit in brackets.
- A year before the first year of the consumer price index has no real value.
- The workbook is large (around 28 MB), so it is cached for a year.
- Deflated with a country's prices, every series is in real terms: in the money of the latest year of that
country's yearly consumer price index up to the end date. The dollar oil price ("$ Oil prices") in 2025
dollars, deflated with the United States, compares the oil price of 1864 with that of 2008. Only series in
money, such as prices, in the currency of that country should be deflated: rates, indices and growth rates are
not amounts of money.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='1700-01-01', end_date='2016-12-31')

millennium = economics.get_millennium_of_macroeconomic_data(
    series=['Bank Rate', 'Consols', 'Consumer price inflation', 'Share prices']
)

millennium.loc[['1720', '1815', '1914', '1974', '2008']]
```

Which returns:

|      |   Bank Rate |   Consols / long-term government bond yields |   Consumer price inflation |   Share prices |
|:-----|------------:|---------------------------------------------:|---------------------------:|---------------:|
| 1720 |       0.05  |                                       0.04   |                     0.0515 |         2.416  |
| 1815 |       0.05  |                                       0.0504 |                    -0.144  |         1.0776 |
| 1914 |       0.05  |                                       0.0348 |                     0.0255 |        42.7811 |
| 1974 |       0.115 |                                       0.1517 |                     0.1573 |        65.26   |
| 2008 |       0.02  |                                       0.0459 |                     0.036  |      2128.8    |

---

## get_scenario_set
Get a regulator's published scenario set: the thousands of simulated paths of interest rates, equity returns and inflation that pension funds or insurers must use.

A regulator's scenario set is the thousands of simulated paths of interest rates, equity returns and inflation that pension funds or insurers must use. The paths come from a documented and reviewed economic scenario generator, which makes the set a reference to calibrate and validate an own scenario generator against, both for the real-world distribution and for the market-consistent one.

The distribution per year, the quantiles of the 20,000 scenarios and their mean, summarises the set; every single scenario is available as well (20,000 columns per variable).

The scenario set holds decimal rates and returns for each year of the horizon, where year 0 is the end of the quarter the set is for, so the value at a horizon is the rate that many years ahead along each path. Read the real-world set and the market-consistent set separately, since the first describes expected outcomes and the second is calibrated to market prices, so their averages and tails differ for that reason. Judge a result by the distribution across the thousands of scenarios rather than by any single path.

**Also known as:** DNB scenarioset, uniform scenario set, CP2022 scenarios, P-set, Q-set, regulatory economic scenario generator.

**References:**

- source | De Nederlandsche Bank, [Scenario set for pension funds, P and Q scenario sets](https://www.dnb.nl/voor-de-sector/open-boek-toezicht/sectoren/pensioenfondsen/){:target="_blank"} (cp2022 scenarioset-20k)

**Args:**

- <u>authority (str, optional):</u> The regulator. Options are: "dnb" (De Nederlandsche Bank). Defaults
to "dnb".
- <u>measure (str, optional):</u> The probability measure. Options are: "real_world" (the P-set),
"market_consistent" (the Q-set). Defaults to "real_world".
- <u>variables (list[str] &#124; str &#124; None, optional):</u> The variables to include. Options are:
"Nominal rate 1Y", "Nominal rate 5Y", "Nominal rate 10Y", "Nominal rate 20Y",
"Nominal rate 30Y", "Real rate EU 10Y", "Equity return", "Inflation EU" and
"Inflation NL". Defaults to None, which includes all of them.
- <u>quantiles (list[float] &#124; None, optional):</u> The quantiles of the distribution
per year. Defaults to None, which is [0.01, 0.05, 0.25, 0.5, 0.75, 0.95,
0.99].
- <u>scenarios (bool, optional):</u> Whether to return every scenario instead of the
distribution. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Indexed by the year of the horizon, with a column per variable and
quantile (or "Mean"), or per variable and scenario with every scenario.

**Notes:**

- The set is a large workbook (around 180 MB) that takes a minute or two to download and read the first
time; it is cached for 30 days.
- The set available is that of De Nederlandsche Bank (DNB), which Dutch pension funds use for their feasibility
test and the transition to the new pension contract. It holds 20,000 scenarios over a horizon of 100 years,
generated every quarter with the model the Commissie Parameters 2022 specified, under the real-world measure
(the P-set) and under the market-consistent measure (the Q-set, arbitrage-free and calibrated to market prices
including swaptions).
- The variables are decimals per year of the horizon, where year 0 is the end of the quarter the set is for.
They are the annually compounded nominal zero rates "Nominal rate 1Y", "5Y", "10Y", "20Y" and "30Y" and the
euro area "Real rate EU 10Y", derived from the model's term structure, and the annual "Equity return",
"Inflation EU" and "Inflation NL" (from year 1).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(end_date="2025-12-31")

scenario_set = economics.get_scenario_set(
    measure='real_world', variables='Nominal rate 10Y', quantiles=[0.05, 0.5, 0.95]
)

scenario_set['Nominal rate 10Y'].loc[[0, 1, 5, 10, 30, 100]]
```

Which returns:

|   Horizon |      5% |    50% |    95% |   Mean |
|----------:|--------:|-------:|-------:|-------:|
|         0 |  0.0293 | 0.0293 | 0.0293 | 0.0293 |
|         1 |  0.0203 | 0.0281 | 0.0363 | 0.0282 |
|         5 |  0.0139 | 0.028  | 0.0435 | 0.0283 |
|        10 |  0.0069 | 0.0235 | 0.0416 | 0.0238 |
|        30 | -0.0001 | 0.0178 | 0.037  | 0.018  |
|       100 |  0.0024 | 0.0197 | 0.039  | 0.0201 |

---

## get_asset_class_proxies
Get the total returns of listed funds that track asset classes without a public return index, such as private equity, infrastructure, hedge funds and private credit.

Asset class proxies are listed funds that track asset classes without a public return index, such as private equity, infrastructure, hedge funds and private credit: their total returns approximate those of the asset classes for calibrating a scenario generator. There are two caveats. Listed prices are marked to market daily, so they are more volatile and more correlated with equities than the appraisal-based returns of private funds, and they include the funds' fees.

The asset classes are private equity, infrastructure, hedge funds, merger arbitrage, private credit, real estate, investment grade credit and high yield credit.

A return is the change of the dividend-adjusted price over each period, as a decimal, in US dollars. The prices come from FinancialModelingPrep when an API key is set on the Economics class and from Yahoo Finance otherwise.

**Also known as:** private market proxies, listed private equity, alternative asset returns, hedge fund replication.

**References:**

- source | FinancialModelingPrep, [Stock Price and Volume Data, PSP, IGF, QAI, MNA, BIZD, VNQ, LQD and HYG](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | FinancialModelingPrep, [Dividend Adjusted Price Chart](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-dividend-adjusted){:target="_blank"} (historical-price-eod/dividend-adjusted)
- source | Yahoo Finance, [historical prices](https://finance.yahoo.com/quote/PSP/history/){:target="_blank"} (PSP, IGF, QAI, MNA, BIZD, VNQ, LQD, HYG)

**Args:**

- <u>asset_classes (list[str] &#124; str &#124; None, optional):</u> The asset classes to include. Options are:
"Private Equity", "Infrastructure", "Hedge Funds", "Merger Arbitrage",
"Private Credit", "Real Estate", "Investment Grade Credit" and "High Yield
Credit". Defaults to None, which includes all of them.
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily" (daily data), "weekly" (weekly
data), "monthly" (monthly data). Defaults to "daily".
- <u>returns (bool, optional):</u> Whether to return the total return per period instead
of the dividend-adjusted price. Defaults to True.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The returns (or prices), indexed by date with a column per asset
class.

**Notes:**

- Without returns the dividend-adjusted price itself is returned.
- The proxies are listed funds, so their prices move daily with the market, and their correlation with equities
partly reflects the listing and not only the underlying assets. Each proxy starts at its own date, so compare
the returns over the period all of them cover.
- The asset classes and the funds that track them, with the start of their history:
- "Private Equity": the Invesco Global Listed Private Equity ETF (PSP), from 2006.
- "Infrastructure": the iShares Global Infrastructure ETF (IGF), from 2007.
- "Hedge Funds": the IQ Hedge Multi-Strategy Tracker ETF (QAI), which replicates the
returns of hedge fund indices, from 2009.
- "Merger Arbitrage": the IQ Merger Arbitrage ETF (MNA), from 2009.
- "Private Credit": the VanEck BDC Income ETF (BIZD), business development companies
that lend to private companies, from 2013.
- "Real Estate": the Vanguard Real Estate ETF (VNQ), US REITs, from 2004.
- "Investment Grade Credit": the iShares iBoxx $ Investment Grade Corporate Bond ETF
(LQD), from 2002.
- "High Yield Credit": the iShares iBoxx $ High Yield Corporate Bond ETF (HYG), from
2007.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-04-01', end_date='2026-09-30')

economics.get_asset_class_proxies(
    asset_classes=['Private Equity', 'Infrastructure', 'Hedge Funds', 'Private Credit'],
    period='monthly',
)
```

Which returns:

|         |   Private Equity |   Infrastructure |   Hedge Funds |   Private Credit |
|:--------|-----------------:|-----------------:|--------------:|-----------------:|
| 2026-04 |           0.0778 |           0.0228 |        0.046  |           0.0675 |
| 2026-05 |           0.001  |          -0.0282 |        0.0202 |          -0.0395 |
| 2026-06 |          -0.0688 |           0.0141 |        0.0052 |           0.0024 |
| 2026-07 |           0.0711 |           0.0032 |       -0.0142 |          -0.0017 |
| 2026-08 |           0.0734 |          -0.025  |        0.0083 |           0.0895 |
| 2026-09 |          -0.1149 |          -0.055  |       -0.0093 |          -0.0459 |

---

## get_shiller_stock_market_data
Get Robert Shiller's monthly US stock market data from 1871: the S&P Composite price, dividends, earnings, interest rates and the CAPE ratio, nominal and real.

Robert Shiller's US stock market data is the monthly history of the S&P Composite from 1871: its price, dividends, earnings, interest rates and the CAPE ratio, nominal and real. It is the data behind "Irrational Exuberance" and the CAPE ratio. It holds the trailing price-earnings ratio (P/E), over the earnings of the last twelve months, and the cyclically adjusted price-earnings ratio (CAPE), over the average of ten years of real earnings, over more than 150 years of history.

The CAPE is a long-run valuation gauge. Across the history of the data, higher starting CAPE ratios have gone with lower average returns over the following ten years, while saying little about returns over the next year, so it is not a timing tool. Comparisons with the distant past are imperfect, as accounting rules, payout policy (buybacks instead of dividends) and the composition of the index have changed. The Total Return CAPE corrects for the shift in payout policy.

A high CAPE means the price is high against ten years of average real earnings, and unlike the trailing P/E it does not jump when earnings fall in a recession. Comparisons with the distant past need the caveat that accounting rules and inflation have changed.

**Also known as:** Shiller data, CAPE, Shiller PE, long-run stock returns.

**References:**

- paper | Shiller, R. J. (2015). Irrational Exuberance (3rd ed.). Princeton University Press.
- source | Robert Shiller (Yale), [U.S. Stock Markets 1871-Present and CAPE Ratio](https://shillerdata.com/){:target="_blank"} (ie_data)

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One column per measure, indexed by month.

**Notes:**

- The dividends and earnings of the latest months are not yet published.
- Prices are monthly averages of daily closes and dividends and earnings are trailing twelve-month totals. The
long interest rate is a decimal fraction (0.0475 for 4.75%).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-01-01', end_date='2026-09-30')

economics.get_shiller_stock_market_data(show_columns=['Price', 'Earnings', 'P/E', 'CAPE'])
```

Which returns:

|         |   Price |   Earnings |     P/E |    CAPE |
|:--------|--------:|-----------:|--------:|--------:|
| 2026-01 | 6929.12 |    237.839 | 29.1336 | 39.6591 |
| 2026-02 | 6893.81 |    239.865 | 28.7403 | 39.0501 |
| 2026-03 | 6654.42 |    241.891 | 27.51   | 37.0914 |
| 2026-04 | 6957.01 |    248.79  | 27.9633 | 38.2345 |
| 2026-05 | 7412.55 |    255.69  | 28.9904 | 40.246  |
| 2026-06 | 7450.03 |    262.589 | 28.3715 | 40.3455 |
| 2026-07 | 7481.34 |    273.565 | 27.3475 | 40.2609 |
| 2026-08 | 7711.32 |    284.542 | 27.1008 | 41.0871 |
| 2026-09 | 7669.41 |    295.518 | 25.9524 | 40.2683 |

---

## get_implied_equity_risk_premium
Get the implied equity risk premium of the US stock market: the return above the 10-year Treasury bond rate that investors expect from the S&P 500 at its current level, given the cash it is expected to pay out.

The implied equity risk premium is the return above the 10-year Treasury bond rate that investors expect from the S&P 500 at its current level, given the cash it is expected to pay out. Rather than averaging past returns, which depends on the period chosen and moves the wrong way (a crash lowers the historical premium just when investors demand more), it solves for the discount rate at which the expected cash flows to shareholders, dividends and buybacks, are worth the index today.

Aswath Damodaran (NYU Stern) estimates it at the start of every month since September 2008 and at the end of every year since 1960.

The formula is as follows, with Index Level the level of the S&P 500 and r the expected return that solves the equation of the Index Level:

$$
\text{Index Level} = \sum_{t=1}^{5} \frac{\text{Cash Flow} \cdot (1 + g)^{t}}{(1 + r)^{t}} + \frac{\text{Cash Flow} \cdot (1 + g)^{5} \cdot (1 + \text{Treasury Bond Rate})}{(r - \text{Treasury Bond Rate}) \cdot (1 + r)^{5}}
$$

$$
\text{Implied Equity Risk Premium} = r - \text{Treasury Bond Rate}
$$

The Cash Flow is the dividends and buybacks of the trailing twelve months in index points and g the expected growth of the earnings over the next five years (the analysts' consensus), after which the cash flows grow at the Treasury bond rate. The Expected Return is the Treasury bond rate plus the premium.

The premium rises when prices fall for the same cash flows, as in late 2008 (above 6%), and falls in a rally.

**Also known as:** implied ERP, forward-looking equity risk premium.

**References:**

- paper | Damodaran, A. (2025). "Equity Risk Premiums (ERP): Determinants, Estimation and Implications." SSRN Working Paper 5168609, updated yearly.
- source | Aswath Damodaran (NYU Stern), [Implied Equity Risk Premiums for the US market](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/implpr.html){:target="_blank"} (ERPbymonth, histimpl)

**Args:**

- <u>period (str &#124; None, optional):</u> The frequency. Options are: "monthly" (the start of each month,
since September 2008), "yearly" (the end of each year, since 1960). Defaults to None, which is
"monthly".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The S&P 500, the Treasury Bond Rate, the Cash Flow, the Expected Growth Rate, the
Implied Equity Risk Premium and its variants and, monthly, the Expected Return, as decimals, indexed
by month or year.

**Notes:**

- The monthly figures are those of the first day of the month, the yearly ones of the last day of the
year. Damodaran keeps each estimate as he made it, with the cash flows and growth known then, so the
series has no look-ahead.
- Not every column goes back as far: yearly, the Cash Flow with buybacks and the premium with a
sustainable payout start in 2001 and the Expected Growth Rate in 1985, while the premium itself starts
in 1961; monthly, the Cash Flow and Expected Growth Rate start in January 2009, the smoothed premium in
2012, the normalized one in October 2015 and the one with a sustainable payout in 2016.
- The premium is the one a company in the United States (a mature market) uses in the Capital Asset
Pricing Model; the market risk premium adds the country risk premium of other countries.
- The variants replace the trailing cash flow by one that the company can sustain (the earnings times the payout
that the expected growth leaves, $$1 - \frac{g}{\text{ROE}}$$), by the average of the last ten years (normalized), or by
the ten-year average payout with the average growth of the last ten years (smoothed). The yearly series also
has the premium of the dividends alone.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2026-01-01", end_date="2026-12-31")

economics.get_implied_equity_risk_premium(
    show_columns=["S&P 500", "Treasury Bond Rate", "Implied Equity Risk Premium", "Expected Return"]
)
```

Which returns:

|         |   S&P 500 |   Treasury Bond Rate |   Implied Equity Risk Premium |   Expected Return |
|:--------|----------:|---------------------:|------------------------------:|------------------:|
| 2026-01 |   6846    |               0.0418 |                        0.0423 |            0.0841 |
| 2026-02 |   6939    |               0.0426 |                        0.0425 |            0.0851 |
| 2026-03 |   6879    |               0.0395 |                        0.0437 |            0.0832 |
| 2026-04 |   6528    |               0.0432 |                        0.0477 |            0.0909 |
| 2026-05 |   7209    |               0.044  |                        0.0436 |            0.0876 |
| 2026-06 |   7580    |               0.0444 |                        0.0431 |            0.0875 |
| 2026-07 |   7499    |               0.0445 |                        0.042  |            0.0865 |
| 2026-08 |   7490    |               0.0474 |                        0.0423 |            0.0897 |
| 2026-09 |   7686.14 |               0.0475 |                        0.0409 |            0.0884 |
| 2026-10 |   7652    |               0.0529 |                        0.037  |            0.0899 |
| 2026-11 |   7580    |               0.0494 |                        0.0379 |            0.0873 |
| 2026-12 |   7345    |               0.0496 |                        0.0397 |            0.0893 |
TABLE

---

## get_excess_cape_yield
Get the Excess CAPE Yield of the US stock market: the earnings yield of the cyclically adjusted price-earnings ratio (CAPE) above the real 10-year Treasury yield, how much more stocks earn than bonds after inflation.

The Excess CAPE Yield is the earnings yield of the cyclically adjusted price-earnings ratio (CAPE) above the real 10-year Treasury yield. Shiller, Black and Jivraj (2020) introduced it because the CAPE alone ignores the level of interest rates: a high CAPE is less stretched when real bond yields are low. It tracks the subsequent ten years of US stock returns over bonds more closely than the CAPE does.

The real bond yield takes the annualized inflation of the previous ten years as the expected inflation. The formula is as follows, with CPI(t-120) the index of 120 months earlier:

$$
\text{CAPE Yield} = \frac{1}{\text{CAPE}}
$$

$$
\text{Trailing Inflation} = \left(\frac{\text{CPI}}{\text{CPI}_{t-120}}\right)^{1/10} - 1
$$

$$
\text{Real Bond Yield} = \text{Long Interest Rate} - \text{Trailing Inflation}
$$

$$
\text{Excess CAPE Yield} = \text{CAPE Yield} - \text{Real Bond Yield}
$$

The inputs are those of Robert Shiller's data (see the Shiller stock market data): the CAPE of the S&P Composite, the consumer price index and the 10-year Treasury yield, monthly from 1881, when ten years of inflation are available. The result equals the Excess CAPE Yield of Shiller's own file. Every value is a decimal (0.03 for 3%), and the trailing inflation is annually compounded.

A high value means the stocks' earnings yield exceeds the real bond yield, so stocks look relatively cheap, and a negative value means bonds pay more than the stocks' earnings yield. The real bond yield is deflated by past inflation rather than expected inflation, so the measure reacts to past inflation and is a decade-long signal rather than a guide to the next year.

**Also known as:** ECY, excess CAPE yield, CAPE yield spread, real equity risk premium.

**References:**

- paper | Shiller, R. J., Black, L. and Jivraj, F. (2020). "CAPE and the COVID-19 Pandemic Effect." Project Syndicate, November 2020.
- source | Robert Shiller (Yale), [U.S. Stock Markets 1871-Present and CAPE Ratio](https://shillerdata.com/){:target="_blank"} (ie_data)

**Args:**

- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "pct_change", "yoy", "zscore:60" or "hp_cycle" (Hodrick-Prescott),
before growth and the date range, on the history before the start date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The CAPE Yield, Trailing Inflation, Real Bond Yield and Excess CAPE Yield per month.

**Notes:**

- The 10-year Treasury yield is GS10, a monthly average of bond-equivalent yields.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-01-01', end_date='2026-11-30')

economics.get_excess_cape_yield()
```

Which returns:

|         |   CAPE Yield |   Trailing Inflation |   Real Bond Yield |   Excess CAPE Yield |
|:--------|-------------:|---------------------:|------------------:|--------------------:|
| 2026-01 |       0.0252 |               0.0322 |            0.0099 |              0.0153 |
| 2026-02 |       0.0256 |               0.0326 |            0.0087 |              0.0169 |
| 2026-03 |       0.027  |               0.0332 |            0.0093 |              0.0177 |
| 2026-04 |       0.0262 |               0.0336 |            0.0096 |              0.0166 |
| 2026-05 |       0.0248 |               0.0339 |            0.0109 |              0.0139 |
| 2026-06 |       0.0248 |               0.0332 |            0.0115 |              0.0132 |
| 2026-07 |       0.0248 |               0.0333 |            0.0127 |              0.0121 |
| 2026-08 |       0.0243 |               0.0335 |            0.0133 |              0.0111 |
| 2026-09 |       0.0248 |               0.0341 |            0.0158 |              0.009  |
| 2026-10 |       0.0249 |               0.0343 |            0.017  |              0.008  |
| 2026-11 |       0.0254 |               0.0347 |            0.0141 |              0.0113 |

---

## get_equity_bond_yield_gap
Get the equity-bond yield gap of the US stock market: the earnings yield of the S&P Composite minus the 10-year Treasury yield, the comparison known as the Fed model.

The equity-bond yield gap is the earnings yield of the S&P Composite minus the 10-year Treasury yield. It answers whether stocks are cheap or expensive against bonds by comparing what each pays per dollar invested. The comparison became known as the Fed model after the Federal Reserve's Humphrey-Hawkins report of July 1997, which noted that the two had moved together.

The earnings are those of the twelve months up to the month. The formula for the equity-bond yield gap is as follows:

$$
\text{Earnings Yield} = \frac{\text{Earnings}}{\text{Price}}
$$

$$
\text{Equity Bond Yield Gap} = \text{Earnings Yield} - \text{Long Interest Rate}
$$

Where the inputs are those of Robert Shiller's data: the S&P Composite's monthly average price, its trailing twelve-month earnings and the 10-year Treasury yield. Every value is a decimal (0.05 for 5%).

A positive gap means stocks earn more per dollar than bonds yield, which in the Fed model's reading makes stocks cheap against bonds, and a negative gap the opposite. The gap compares with its own history, with the excess CAPE yield and with the implied equity risk premium.

**Also known as:** Fed model, equity risk premium proxy, earnings yield gap, yield gap.

**References:**

- paper | Asness, C. S. (2003). "Fight the Fed Model." The Journal of Portfolio Management, 30(1), 11-24.
- paper | Modigliani, F. and Cohn, R. A. (1979). "Inflation, Rational Valuation and the Market." Financial Analysts Journal, 35(2), 24-44.
- source | Robert Shiller (Yale), [U.S. Stock Markets 1871-Present and CAPE Ratio](https://shillerdata.com/){:target="_blank"} (ie_data)

**Args:**

- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "pct_change", "yoy", "zscore:60" or "hp_cycle" (Hodrick-Prescott),
before growth and the date range, on the history before the start date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Earnings Yield, Bond Yield and Equity-Bond Yield Gap per month.

**Notes:**

- The Equity Bond Yield Gap is the column Equity-Bond Yield Gap.
- The earnings of the latest months are not published yet, so they are empty.
- The 10-year Treasury yield is GS10, a monthly average of bond-equivalent yields.
- Asness (2003) showed that it compares a real yield (earnings grow with inflation) with a nominal one and does
not predict long-term stock returns; the excess CAPE yield compares with a real bond yield instead. Modigliani
and Cohn (1979) argued that investors discount real earnings at nominal rates and so undervalue stocks when
inflation is high; a model that ties earnings yields to nominal bond yields builds this money illusion in.
Trailing earnings fall sharply in recessions, through write-offs and losses, so the earnings yield drops just
when prices are low and the gap then signals that stocks are dear. Reported earnings follow accounting rules
that have changed over the decades, and the monthly average price lags the moves within the month. The data
cover the United States only.
- Close relatives are the excess CAPE yield, the implied equity risk premium, the market risk premium, the
Shiller stock market data and the long-term interest rate.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-01-01', end_date='2025-12-31')

economics.get_equity_bond_yield_gap()
```

Which returns:

|         |   Earnings Yield |   Bond Yield |   Equity-Bond Yield Gap |
|:--------|-----------------:|-------------:|------------------------:|
| 2025-01 |           0.0355 |       0.0463 |                 -0.0108 |
| 2025-02 |           0.0355 |       0.0445 |                 -0.009  |
| 2025-03 |           0.0381 |       0.0428 |                 -0.0047 |
| 2025-04 |           0.0407 |       0.0428 |                 -0.0021 |
| 2025-05 |           0.038  |       0.0442 |                 -0.0062 |
| 2025-06 |           0.0369 |       0.0438 |                 -0.0069 |
| 2025-07 |           0.036  |       0.0439 |                 -0.0079 |
| 2025-08 |           0.036  |       0.0426 |                 -0.0066 |
| 2025-09 |           0.0357 |       0.0412 |                 -0.0055 |
| 2025-10 |           0.035  |       0.0406 |                 -0.0056 |
| 2025-11 |           0.035  |       0.0409 |                 -0.0059 |
| 2025-12 |           0.0344 |       0.0414 |                 -0.007  |

---

## get_household_savings_rate
Get the gross household savings rate of a variety of countries from the OECD's Household Dashboard: the share of household disposable income that is saved rather than spent.

The household savings rate is the share of household disposable income that is saved rather than spent. It answers how much households set aside for later, which funds investment and is their buffer against future income shocks, and how much room they have to keep spending when income growth slows.

The OECD publishes the gross savings rate in its Household Dashboard from the national accounts of its member countries, for households and the non-profit institutions serving them, seasonally adjusted, as a share of adjusted gross disposable income: a decimal fraction (0.1177 for 11.77%). It comes quarterly (the default) or yearly.

The formula for the household savings rate is as follows:

$$
\text{Household Savings Rate} = \frac{\text{Gross Household Saving}}{\text{Adjusted Gross Disposable Income}}
$$

Where adjusted gross disposable income is what households earn from work, property and transfers after taxes and social contributions, adjusted for the net change in their pension entitlements, and gross household saving that income minus household consumption, before the depreciation of dwellings and other household capital.

A falling savings rate lets spending grow faster than income, which can support consumption for a while but leaves households with a thinner buffer. A rising rate points to caution, as households save more when they fear for their jobs or face higher interest rates, or to income they cannot spend, as during lockdowns. Together with total consumption it shows how much of household income is spent and how much is set aside, and the rate compares best with the country's own history.

**Also known as:** household savings ratio, personal savings rate.

**References:**

- paper | [OECD, Household savings](https://www.oecd.org/en/data/indicators/household-savings.html){:target="_blank"}
- paper | [U.S. Bureau of Economic Analysis, Personal Saving Rate](https://www.bea.gov/data/income-saving/personal-saving-rate){:target="_blank"}
- source | OECD, [Household dashboard, household gross saving rate](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_HHDASH%40DF_HHDASH_INDIC&df[ag]=OECD.SDD.NAD){:target="_blank"} (DSD_HHDASH@DF_HHDASH_INDIC, B8GS1M_B6GA)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>quarterly (bool &#124; None, optional):</u> Whether to return the quarterly data (True) or the
annual data (False). Defaults to None, which returns the quarterly data, the
highest frequency the OECD publishes.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Household Savings Rate.

**Notes:**

- Saving is not measured directly but is what is left of disposable income after consumption.
- Because the denominator of the household savings rate is adjusted for the net change in pension entitlements and
the numerator is gross rather than net saving, the rate sits above the personal saving rate the BEA publishes
for the United States. As a residual of two large aggregates, saving absorbs the revisions to both, so early
estimates can change substantially. Countries differ in how much retirement saving runs through households or
through pension funds and the government, and in whether self-employed businesses count as households, so
cross-country levels reflect institutions as well as thrift. Capital gains on homes and shares are not income
here, so households can feel richer and save less without the savings rate showing why.
- Close relatives are the total consumption, the household debt to income ratio, the real personal income, the
consumer confidence index and the total consumption to GDP ratio.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date='2022-12-31')

economics.get_household_savings_rate(
    countries=['United States', 'Germany'],
    quarterly=False)
```

Which returns:

|      |   United States |   Germany |
|:-----|----------------:|----------:|
| 2015 |          0.1152 |    0.1724 |
| 2016 |          0.1112 |    0.1715 |
| 2017 |          0.1153 |    0.1757 |
| 2018 |          0.1222 |    0.182  |
| 2019 |          0.1305 |    0.1793 |
| 2020 |          0.2063 |    0.2324 |
| 2021 |          0.1707 |    0.2199 |
| 2022 |          0.0981 |    0.189  |

---

## get_household_debt_to_income_ratio
Get the household debt to disposable income ratio of a variety of countries from the OECD's Household Dashboard: how indebted households are against what they earn.

The household debt to income ratio shows how indebted households are against what they earn: their total gross debt (loans and debt securities) as a share of their gross disposable income. It answers how much of a strain the debts of households put on their income, and how vulnerable consumption is to a fall in income or a rise in interest rates.

The OECD publishes it in its Household Dashboard from the national accounts of its member countries, for households and the non-profit institutions serving them. It comes quarterly (the default) or yearly, as a decimal ratio (1.0014 means debt equals 100.14% of income).

A high or rapidly rising ratio means households are more exposed to income shocks or interest rate increases, as debt-servicing costs rise directly with the rates on variable-rate or refinanced debt. Across 30 countries, Mian, Sufi and Verner (2017) find that a rise in household debt relative to GDP predicts lower GDP growth and higher unemployment over the following years. It is the household counterpart of the government debt to GDP ratio; the two together give a fuller picture of an economy's overall leverage. The ratio compares best with the country's own history and with countries of a similar housing finance system.

**Also known as:** household leverage ratio, debt-to-income ratio.

**References:**

- paper | [OECD, Household debt](https://www.oecd.org/en/data/indicators/household-debt.html){:target="_blank"}
- paper | Mian, A., Sufi, A. and Verner, E. (2017). "Household Debt and Business Cycles Worldwide." The Quarterly Journal of Economics, 132(4), 1755-1817.
- source | OECD, [Household dashboard, household debt to gross disposable income](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_HHDASH%40DF_HHDASH_INDIC&df[ag]=OECD.SDD.NAD){:target="_blank"} (DSD_HHDASH@DF_HHDASH_INDIC, LES1M_FD4)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>quarterly (bool &#124; None, optional):</u> Whether to return the quarterly data (True) or the
annual data (False). Defaults to None, which returns the quarterly data, the
highest frequency the OECD publishes.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Household Debt to Income Ratio.

**Notes:**

- The household debt to income ratio sets a stock against a yearly flow and leaves out what households own, so
countries where households hold large pension savings and housing wealth can carry high gross debt with little
risk, while a lower ratio can be risky where debt is concentrated among low-income households. It also says
nothing about the cost of the debt: the same ratio weighs far more at high interest rates and short
maturities, which the debt service ratio captures. Mortgage systems, tax relief on mortgage interest and the
share of renters differ widely, so cross-country levels mostly reflect institutions. National accounts
revisions change both terms.
- Close relatives are the debt service ratio, the credit to GDP ratio and gap, the household savings rate, the
house prices and the government debt to GDP ratio.
- In the household debt to income ratio, debt is the stock of the loans of households, mostly mortgages and
consumer credit, and debt securities at the end of the period; gross disposable income is what they earn from
work, property and transfers after taxes and social contributions, before depreciation.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date='2022-12-31')

economics.get_household_debt_to_income_ratio(
    countries=['United States', 'Australia'],
    quarterly=False)
```

Which returns:

|      |   United States |   Australia |
|:-----|----------------:|------------:|
| 2015 |          1.0396 |      1.86   |
| 2016 |          1.0384 |      1.9308 |
| 2017 |          1.0265 |      1.9843 |
| 2018 |          1.0014 |      1.9888 |
| 2019 |          0.9955 |      1.9676 |
| 2020 |          0.9533 |      1.8811 |
| 2021 |          0.9625 |      1.9168 |
| 2022 |          1.0163 |      1.9253 |

---

## get_unemployment_rate
Get the unemployment rate of a variety of countries: the share of the labour force that is without work but available for and looking for work.

The unemployment rate is the share of the labour force that is without work but available for and looking for work. The unemployed are people of working age who are without work, are available for work and have taken specific steps to find work, and the labour force is the unemployed plus those in employment.

The data is based on labour force surveys (LFS) and seasonally adjusted, and the rate is a decimal fraction of the labour force (0.036 for 3.6%). The Global Macro Database (GMDB) is an alternative, annual source with the same decimal fractions.

The unemployment rate is a lagging indicator: it tends to rise only once a slowdown is under way, so its change matters more than its level. The Sahm rule, for example, flags a US recession when the three-month average rises 0.5 percentage points above its low of the previous twelve months. Levels differ between countries for structural reasons (labour market rules, participation), so compare a country with its own history or its estimated natural rate rather than with other countries.

The unemployment gap is the unemployment rate minus its natural rate, the labour market slack that Phillips curves and Taylor rules use: a negative gap means a labour market tighter than its sustainable level. The natural rate is that of the Congressional Budget Office, published for the United States only.

The formula for the unemployment gap is as follows:

$$
\text{Unemployment Gap} = \text{Unemployment Rate} - \text{Natural Rate of Unemployment}
$$

**Also known as:** jobless rate, labor market, unemployment level, unemployment gap, labour market slack, NAIRU gap.

**References:**

- paper | Shackleton, R. (2018). "Estimating and Projecting Potential Output Using CBO's Forecasting Growth Model." Congressional Budget Office Working Paper 2018-03.
- paper | Staiger, D., Stock, J. H., & Watson, M. W. (1997). "The NAIRU, Unemployment and Monetary Policy." Journal of Economic Perspectives, 11(1), 33-49.
- paper | [OECD, Unemployment rate](https://www.oecd.org/en/data/indicators/unemployment-rate.html){:target="_blank"}
- source | Eurostat, [Unemployment by sex and age, monthly data](https://ec.europa.eu/eurostat/databrowser/view/une_rt_m/default/table){:target="_blank"} (`une_rt_m`)
- source | Office for National Statistics, [Unemployment rate, aged 16 and over, seasonally adjusted](https://www.ons.gov.uk/employmentandlabourmarket/peoplenotinwork/unemployment/timeseries/mgsx/lms){:target="_blank"} (MGSX)
- source | IBGE (Brazilian Institute of Geography and Statistics), [PNAD Contínua unemployment rate](https://sidra.ibge.gov.br/tabela/6381){:target="_blank"} (6381, 4099)
- source | OECD, [Infra-annual labour statistics, unemployment rate](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_LFS%40DF_IALFS_UNE_M&df[ag]=OECD.SDD.TPS){:target="_blank"} (DSD_LFS@DF_IALFS_UNE_M, UNE_LF_M)
- source | U.S. Bureau of Labor Statistics, [Unemployment rate, seasonally adjusted](https://data.bls.gov/timeseries/LNS14000000){:target="_blank"} (LNS14000000)
- source | Global Macro Database, [Unemployment rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (unemp)
- source | FRED (Federal Reserve Bank of St. Louis), [Noncyclical Rate of Unemployment (CBO)](https://fred.stlouisfed.org/series/NROU){:target="_blank"} (NROU)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is quarterly when the
Economics class was initialized with quarterly=True and monthly otherwise. Countries the OECD
publishes quarterly only, such as New Zealand, are not in the monthly data; a warning names them when
they are requested.
- <u>gap (bool, optional):</u> Whether to return the unemployment gap, the rate minus the Congressional Budget
Office's natural rate of unemployment, for the United States with a FRED API key. Defaults to False.
- <u>gmdb_source (bool &#124; None, optional):</u> Whether to get the data from the Global Macro Database (GMDB).
Defaults to None, which uses the GMDB for yearly data when gmdb_source is True on the Economics class (its default) and the OECD otherwise.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Unemployment Rate.

**Notes:**

- Only the OECD source supports monthly and quarterly frequency; the GMDB is annual only, so a monthly or
quarterly request uses the OECD unless the GMDB is chosen as the source, in which case the period has no
effect. The monthly publishers are used unless the GMDB is chosen.
- The months of the Bureau of Labor Statistics extend the United States when both agree on the months they
share.
- For the unemployment gap each month takes the natural rate of its quarter and a year the average of its
quarters. It needs a FRED API key, and other countries, which have no such published estimate, are left out
with a warning (the `hp_cycle` transform gives the deviation from a statistical trend).
- Applying the labour force definition of the unemployed uniformly gives unemployment rates that are more
internationally comparable than those based on national definitions of unemployment.
- For the monthly unemployment rate, every country comes from its most current publisher. Eurostat covers the euro
area and the countries it publishes for, estimating the monthly figures of European Union countries without a
monthly labour force survey. The Office for National Statistics covers the United Kingdom as the average of the
three months centred on each month (a quarter's figure equals its middle month), and the IBGE covers Brazil as
the average of the three months ending in each month, as its labour force survey reports it. Eurostat and the
ONS publish weeks before the OECD republishes their figures; every other country comes from the OECD. The United
States is extended with the months the Bureau of Labor Statistics has published since.
- The natural rate of the unemployment gap is the Congressional Budget Office's noncyclical rate of unemployment
(FRED series NROU), the rate that arises from all sources except fluctuations in aggregate demand, which the CBO
estimates as part of its potential output (Shackleton, 2018). It is published quarterly for the United States
only; for any country, the Hodrick-Prescott cycle gives the deviation from a statistical trend instead.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2021-03-01', end_date='2023-01-01')

economics.get_unemployment_rate(
    countries=['Germany', 'United States', 'Japan'],
    gmdb_source=False,
    period='quarterly'
)
```

Which returns:

|        |   Germany |   United States |   Japan |
|:-------|----------:|----------------:|--------:|
| 2021Q1 |    0.039  |          0.0623 |  0.0287 |
| 2021Q2 |    0.037  |          0.0593 |  0.029  |
| 2021Q3 |    0.0343 |          0.0507 |  0.0277 |
| 2021Q4 |    0.034  |          0.0417 |  0.0273 |
| 2022Q1 |    0.0323 |          0.0387 |  0.027  |
| 2022Q2 |    0.031  |          0.0363 |  0.026  |
| 2022Q3 |    0.031  |          0.0353 |  0.0253 |
| 2022Q4 |    0.031  |          0.0357 |  0.0253 |
| 2023Q1 |    0.0303 |          0.0353 |  0.026  |

---

## get_sahm_rule
Get the Sahm rule recession indicator of a variety of countries: how far the three-month average unemployment rate has risen above its low of the previous twelve months, a recession signal at 0.5 percentage points.

The Sahm rule is a recession indicator: how far the three-month average unemployment rate has risen above its low of the previous twelve months. Sahm (2019) found that every US recession since 1970 began within a few months of that average rising 0.5 percentage points above its low of the previous year, with no false signal outside recessions over that period. The rule was calibrated on the United States; for other countries it is a gauge of how fast unemployment rises, and a threshold that fits their labour markets may differ.

The Prior Low is the lowest Three Month Average of the twelve months before ($$t - 12$$ to $$t - 1$$), and the Recession Signal is 1 when the Sahm Rule reaches the threshold and 0 otherwise. The formula is as follows:

$$
\text{Three Month Average} = \frac{\text{Unemployment Rate} + \text{Unemployment Rate}_{t-1} + \text{Unemployment Rate}_{t-2}}{3}
$$

$$
\text{Prior Low} = \text{Min}(\text{Three Month Average}_{t-1}, 12)
$$

$$
\text{Sahm Rule} = \text{Three Month Average} - \text{Prior Low}
$$

$$
\text{Recession Signal} = 1 \quad \text{if } \text{Sahm Rule} \geq \texttt{threshold}
$$

$$
\text{Recession Signal} = 0 \quad \text{if } \text{Sahm Rule} < \texttt{threshold}
$$

$$\min\left(X, 12\right)$$ is the lowest value of X over 12 months. The low leaves the current month out, so the indicator turns negative when the average falls to a new low.

The unemployment rate is the monthly unemployment rate (from the OECD, Eurostat, the ONS, the IBGE and the Bureau of Labor Statistics), as a decimal, so a Sahm Rule of 0.005 is 0.5 percentage points.

**Also known as:** Sahm recession indicator, real-time recession signal, unemployment trigger.

**References:**

- paper | Sahm, C. (2019). "Direct Stimulus Payments to Individuals." In Recession Ready: Fiscal Policies to Stabilize the American Economy, The Hamilton Project and the Washington Center for Equitable Growth.
- source | Eurostat, [Unemployment by sex and age, monthly data](https://ec.europa.eu/eurostat/databrowser/view/une_rt_m/default/table){:target="_blank"} (`une_rt_m`)
- source | Office for National Statistics, [Unemployment rate, aged 16 and over, seasonally adjusted](https://www.ons.gov.uk/employmentandlabourmarket/peoplenotinwork/unemployment/timeseries/mgsx/lms){:target="_blank"} (MGSX)
- source | IBGE (Brazilian Institute of Geography and Statistics), [PNAD Contínua unemployment rate](https://sidra.ibge.gov.br/tabela/6381){:target="_blank"} (6381, 4099)
- source | OECD, [Infra-annual labour statistics, unemployment rate](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_LFS%40DF_IALFS_UNE_M&df[ag]=OECD.SDD.TPS){:target="_blank"} (DSD_LFS@DF_IALFS_UNE_M, UNE_LF_M)
- source | U.S. Bureau of Labor Statistics, [Unemployment rate, seasonally adjusted](https://data.bls.gov/timeseries/LNS14000000){:target="_blank"} (LNS14000000)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None,
which includes every country with a monthly unemployment rate.
- <u>threshold (float, optional):</u> The rise of the three-month average above its low that signals a
recession, as a decimal. Defaults to 0.005 (0.5 percentage points, Sahm's threshold).
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "pct_change", "yoy", "zscore:60" or "hp_cycle" (Hodrick-Prescott),
before growth and the date range, on the history before the start date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Three-Month Average, Prior Twelve-Month Low, Sahm Rule and Recession Signal per country
and month.

**Notes:**

- The Three Month Average and Prior Low are the columns Three-Month Average and Prior Twelve-Month Low.
- Countries that publish their unemployment rate quarterly only, such as New Zealand, are not included.
- A month without a figure (the US October 2025, not published during the government shutdown) is left out of
the three-month average, which then covers the other two months.
- The Sahm rule figures use the unemployment rates as published after revisions, so they equal the Federal Reserve
Bank of St. Louis' SAHMCURRENT for the United States. Its real-time version (SAHMREALTIME) uses the rates as
first published each month, which differ from the revised ones by up to a few hundredths of a percentage point.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2024-01-01', end_date='2024-12-31')

economics.get_sahm_rule(countries=['United States', 'Germany'])['United States']
```

Which returns:

|         |   Three-Month Average |   Prior Twelve-Month Low |   Sahm Rule |   Recession Signal |
|:--------|----------------------:|-------------------------:|------------:|-------------------:|
| 2024-01 |                0.0373 |                   0.035  |      0.0023 |                  0 |
| 2024-02 |                0.038  |                   0.035  |      0.003  |                  0 |
| 2024-03 |                0.0383 |                   0.035  |      0.0033 |                  0 |
| 2024-04 |                0.039  |                   0.035  |      0.004  |                  0 |
| 2024-05 |                0.039  |                   0.035  |      0.004  |                  0 |
| 2024-06 |                0.0397 |                   0.0353 |      0.0043 |                  0 |
| 2024-07 |                0.0407 |                   0.0357 |      0.005  |                  1 |
| 2024-08 |                0.0417 |                   0.036  |      0.0057 |                  1 |
| 2024-09 |                0.0417 |                   0.0363 |      0.0053 |                  1 |
| 2024-10 |                0.0413 |                   0.0373 |      0.004  |                  0 |
| 2024-11 |                0.0413 |                   0.0373 |      0.004  |                  0 |
| 2024-12 |                0.0413 |                   0.0373 |      0.004  |                  0 |

---

## get_job_vacancy_rate
Get the job vacancy rate of a variety of countries: the share of all posts employers are trying to fill, the unmet demand for labour.

The job vacancy rate is the share of all posts, occupied or not, that employers are actively trying to fill from outside the company. It measures unmet labour demand, the counterpart of the unemployment rate. Plotted against each other, the two trace the Beveridge curve: a movement along the curve reflects the business cycle and a shift of the curve a change in how well job seekers and vacancies are matched. A high vacancy rate next to low unemployment points to a tight labour market and, in time, wage pressure.

Each country comes from its official publisher, seasonally adjusted: Eurostat for the euro area, the European Union and around 30 European countries (quarterly) and the Bureau of Labor Statistics for the United States (monthly).

Eurostat and the Bureau of Labor Statistics define the job vacancy rate the same way, as the vacancies (job openings) on a reference day over the occupied posts (employment) plus the vacancies, a decimal (0.045 for 4.5%).

The formula is as follows:

$$
\text{Job Vacancy Rate} = \frac{\text{Job Vacancies}}{\text{Occupied Posts} + \text{Job Vacancies}}
$$

The job vacancy rate is the share of posts, occupied or not, that employers are trying to fill, so it measures unmet labour demand. Read it with the unemployment rate: a high vacancy rate beside a low unemployment rate points to a tight labour market, while a shift of the Beveridge curve, vacancies against unemployment, means the matching of vacancies and job seekers has changed.

**Also known as:** vacancy rate, job openings rate, JOLTS, labour demand.

**References:**

- paper | [Eurostat, Job vacancy statistics (jvs), metadata](https://ec.europa.eu/eurostat/cache/metadata/en/jvs_esms.htm){:target="_blank"}
- paper | [U.S. Bureau of Labor Statistics, Job Openings and Labor Turnover Survey (JOLTS)](https://www.bls.gov/jlt/){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [Job Openings: Total Nonfarm, rate](https://fred.stlouisfed.org/series/JTSJOR){:target="_blank"} (JTSJOR)
- source | U.S. Bureau of Labor Statistics, [JOLTS job openings rate, total nonfarm](https://data.bls.gov/timeseries/JTS000000000000000JOR){:target="_blank"} (JTS000000000000000JOR)
- source | Eurostat, [Job vacancy statistics by NACE Rev. 2, quarterly data](https://ec.europa.eu/eurostat/databrowser/view/jvs_q_r21/default/table){:target="_blank"} (`jvs_q_r21`, JVR)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data). Defaults to None, which is monthly when only the United States, the one
country published monthly, is requested and quarterly otherwise (and quarterly when the Economics
class was initialized with quarterly=True). With period='monthly' the other countries are left out
with a warning.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Job Vacancy Rate per country.

**Notes:**

- The BLS API returns about the last three years; with a FRED API key the full history comes from FRED.
- The rate is the publishers' own figure, published in percent and divided by 100 here.
- The quarterly US value is the average of its three months, for complete quarters only.
- The job vacancy rate of each publisher:
- Eurostat for the euro area, the European Union and around 30 European countries:
the job vacancy statistics (Regulation (EC) No 453/2008) of industry,
construction and services (NACE Rev. 2.1 B-T), quarterly from 2006 for the euro
area and starting between 2008 and 2017 for most countries (Denmark from 2026Q1).
- The Bureau of Labor Statistics for the United States: the job openings rate of
total nonfarm from the Job Openings and Labor Turnover Survey (JOLTS), monthly
from December 2000, with the full history through FRED (series JTSJOR), which republishes it.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2024-01-01', end_date='2026-09-30')

economics.get_job_vacancy_rate(
    countries=['United States', 'Euro Area', 'Germany', 'France']
)
```

Which returns:

|        |   United States |   Euro Area |   Germany |   France |
|:-------|----------------:|------------:|----------:|---------:|
| 2024Q1 |          0.0507 |       0.028 |     0.036 |    0.028 |
| 2024Q2 |          0.046  |       0.026 |     0.033 |    0.027 |
| 2024Q3 |          0.0443 |       0.025 |     0.031 |    0.026 |
| 2024Q4 |          0.045  |       0.026 |     0.033 |    0.024 |
| 2025Q1 |          0.0437 |       0.023 |     0.027 |    0.025 |
| 2025Q2 |          0.0433 |       0.022 |     0.026 |    0.024 |
| 2025Q3 |          0.0427 |       0.022 |     0.026 |    0.024 |
| 2025Q4 |          0.0413 |       0.023 |     0.027 |    0.024 |
| 2026Q1 |          0.0427 |       0.022 |     0.026 |    0.024 |
| 2026Q2 |          0.0447 |       0.021 |     0.025 |    0.023 |
| 2026Q3 |          0.044  |             |           |          |

---

## get_okuns_law
Get Okun's law of a variety of countries: how many percentage points the unemployment rate moves for each percentage point of real GDP growth, and the growth at which it stays unchanged.

Okun's law is the relation between output and unemployment: how many percentage points the unemployment rate moves for each percentage point of real GDP growth. Okun (1962) found that US unemployment rose by about a third of a point for every point output grew less than its potential. The growth at which the unemployment rate is unchanged is an estimate of the potential growth of the economy.

The formula is as follows, with Unemployment Change the change in the unemployment rate, $$\overline{\text{Unemployment Change}}$$ its average over the T periods and $$\text{Error}_{t}$$ the residuals:

$$
\text{Unemployment Change} = \text{Intercept} + \text{Okun Coefficient} \cdot \text{Real GDP Growth} + \text{Error}
$$

$$
\text{Potential Growth} = -\frac{\text{Intercept}}{\text{Okun Coefficient}}
$$

$$
\text{R Squared} = 1 - \frac{\sum_{t=1}^{T} \text{Error}_{t}^{2}}{\sum_{t=1}^{T} \left(\text{Unemployment Change}_{t} - \overline{\text{Unemployment Change}}\right)^{2}}
$$

Quarterly data comes from the OECD's unemployment rate and the year-over-year growth of real GDP (see the gross domestic product growth), yearly data from the Global Macro Database (the unemployment rate and real GDP).

Each coefficient is one regression over the sample, or over a rolling window when window is set, so a rolling coefficient shows whether the link between growth and unemployment has changed. The potential growth moves with the intercept, so it is less certain when the sample is short, and the R squared is the share of the variation in yearly unemployment changes that growth explains, so a low value means growth says little about unemployment in that sample.

**Also known as:** Okun's coefficient, Okun's law, unemployment-output relationship, growth-unemployment trade-off.

**References:**

- paper | Okun, A. M. (1962). "Potential GNP: Its Measurement and Significance." Proceedings of the Business and Economic Statistics Section of the American Statistical Association, 98-104.
- paper | Ball, L., Leigh, D., & Loungani, P. (2017). "Okun's Law: Fit at 50?" Journal of Money, Credit and Banking, 49(7), 1413-1441.
- source | OECD, [Infra-annual labour statistics, unemployment rate](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_LFS%40DF_IALFS_UNE_M&df[ag]=OECD.SDD.TPS){:target="_blank"} (DSD_LFS@DF_IALFS_UNE_M, UNE_LF_M)
- source | Eurostat, [GDP and main components, quarterly, chain linked volumes](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table){:target="_blank"} (`namq_10_gdp`, B1GQ)
- source | Office for National Statistics, [GDP quarter on quarter growth, chained volume measures](https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/ihyq/qna){:target="_blank"} (IHYQ)
- source | Office for National Statistics, [GDP year on year growth, chained volume measures](https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/ihyr/qna){:target="_blank"} (IHYR)
- source | OECD, [Quarterly GDP growth, expenditure approach](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_NAMAIN1%40DF_QNA_EXPENDITURE_GROWTH_OECD&df[ag]=OECD.SDD.NAD){:target="_blank"} (DSD_NAMAIN1@DF_QNA_EXPENDITURE_GROWTH_OECD, B1GQ)
- source | Global Macro Database, [Unemployment rate and real GDP](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (unemp, rGDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "quarterly" (quarterly data),
"yearly" (yearly data). Defaults to None, which is quarterly.
- <u>window (int &#124; None, optional):</u> The number of periods of a rolling regression, which estimates the law at
every period from the window of periods up to it. Defaults to None, which estimates it once from
every period in the date range.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Okun Coefficient, Intercept, Potential Growth, R Squared and Observations per country,
or with a window, per period with a (Country, statistic) column each.

**Notes:**

- Both changes in Okun's law are over a year: on quarterly data the change of the unemployment rate and the
growth of real GDP on the same quarter a year earlier (overlapping, as Ball, Leigh and Loungani's annual
changes measured every quarter), on yearly data on the year before. The coefficients are the ordinary least
squares estimates on the periods both series have within the date range.
- Ball, Leigh and Loungani (2017) estimate the difference version of Okun's law, the change in the unemployment
rate on the growth of real GDP, for twenty advanced economies and find it holds in every one of them, with
coefficients from about -0.15 (Japan) to -0.85 (Spain) that differ with the labour market institutions of each
country.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2000-01-01', end_date='2019-12-31')

economics.get_okuns_law(countries=['United States', 'Germany', 'Japan', 'Spain'], period='yearly')
```

Which returns:

|               |   Okun Coefficient |   Intercept |   Potential Growth |   R Squared |   Observations |
|:--------------|-------------------:|------------:|-------------------:|------------:|---------------:|
| United States |            -0.5892 |      0.0124 |             0.0211 |      0.6689 |             20 |
| Germany       |            -0.1601 |     -0.0006 |            -0.0035 |      0.2569 |             20 |
| Japan         |            -0.1282 |     -0      |            -0      |      0.4795 |             20 |
| Spain         |            -0.8619 |      0.0152 |             0.0176 |      0.7144 |             20 |

---

## get_labour_market_tightness
Get the labour market tightness of a variety of countries: the number of job vacancies per unemployed person, above one when there are more open jobs than people looking for one.

Labour market tightness is the number of job vacancies per unemployed person, above one when there are more open jobs than people looking for one. The ratio of vacancies to unemployment (V/U) is the measure of tightness of search and matching models: it peaked at two vacancies per unemployed person in the United States in 2022. Beveridge (1944) defined full employment as more vacant jobs than unemployed persons; Barlevy, Faberman, Hobijn and Şahin (2024) show how the Beveridge curve, vacancies against unemployment, shifted in the recovery from the pandemic.

The formula is as follows:

$$
\text{Vacancies per Occupied Post} = \frac{\text{Job Vacancy Rate}}{1 - \text{Job Vacancy Rate}}
$$

$$
\text{Employed per Unemployed} = \frac{1 - \text{Unemployment Rate}}{\text{Unemployment Rate}}
$$

$$
\text{Labour Market Tightness} = \text{Vacancies per Occupied Post} \cdot \text{Employed per Unemployed}
$$

The job vacancy rate (Eurostat's job vacancy statistics and, for the United States, the JOLTS job openings rate) is the vacancies over the occupied posts plus the vacancies, and the unemployment rate the unemployed over the employed plus the unemployed. Their product is therefore the vacancies per unemployed person when the occupied posts equal the employed persons. The occupied posts of the surveys leave out parts of the economy (agriculture, and for Eurostat in some countries the public sector), so the ratio is somewhat lower than the vacancies over the unemployed counted directly; for the United States the two differ by the gap between payroll and household survey employment, a few percent.

**Also known as:** V/U ratio, vacancies to unemployment, job openings per unemployed, Beveridge curve, labor market tightness.

**References:**

- paper | Beveridge, W. H. (1944). Full Employment in a Free Society. George Allen & Unwin.
- paper | Barlevy, G., Faberman, R. J., Hobijn, B., & Şahin, A. (2024). "The Shifting Reasons for Beveridge Curve Shifts." Journal of Economic Perspectives, 38(2), 83-106.
- source | FRED (Federal Reserve Bank of St. Louis), [Job Openings: Total Nonfarm, rate](https://fred.stlouisfed.org/series/JTSJOR){:target="_blank"} (JTSJOR)
- source | U.S. Bureau of Labor Statistics, [JOLTS job openings rate, total nonfarm](https://data.bls.gov/timeseries/JTS000000000000000JOR){:target="_blank"} (JTS000000000000000JOR)
- source | Eurostat, [Job vacancy statistics by NACE Rev. 2, quarterly data](https://ec.europa.eu/eurostat/databrowser/view/jvs_q_r21/default/table){:target="_blank"} (`jvs_q_r21`, JVR)
- source | Eurostat, [Unemployment by sex and age, monthly data](https://ec.europa.eu/eurostat/databrowser/view/une_rt_m/default/table){:target="_blank"} (`une_rt_m`)
- source | Office for National Statistics, [Unemployment rate, aged 16 and over, seasonally adjusted](https://www.ons.gov.uk/employmentandlabourmarket/peoplenotinwork/unemployment/timeseries/mgsx/lms){:target="_blank"} (MGSX)
- source | IBGE (Brazilian Institute of Geography and Statistics), [PNAD Contínua unemployment rate](https://sidra.ibge.gov.br/tabela/6381){:target="_blank"} (6381, 4099)
- source | OECD, [Infra-annual labour statistics, unemployment rate](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_LFS%40DF_IALFS_UNE_M&df[ag]=OECD.SDD.TPS){:target="_blank"} (DSD_LFS@DF_IALFS_UNE_M, UNE_LF_M)
- source | U.S. Bureau of Labor Statistics, [Unemployment rate, seasonally adjusted](https://data.bls.gov/timeseries/LNS14000000){:target="_blank"} (LNS14000000)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data, the United
States only), "quarterly" (quarterly data). Defaults to None, which is monthly when only the United
States is requested and quarterly otherwise (and quarterly when the Economics class was initialized
with quarterly=True).
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average).
Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least two years of monthly and three years of quarterly data before the
start date, so a longer window needs an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The job vacancies per unemployed person, a column per country.

**Notes:**

- The quarterly unemployment rate is the average of its months, for complete quarters only.
- Tightness moves with either of its two rates, so a rise can come from fewer unemployed people or from more
vacancies, and the two causes say different things about the market. A high ratio with unemployment rising too
points to vacancies and job seekers failing to match rather than to stronger demand alone.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2024-01-01', end_date='2026-06-30')

economics.get_labour_market_tightness(countries=['United States', 'Euro Area', 'Germany', 'Netherlands'])
```

Which returns:

|        |   United States |   Euro Area |   Germany |   Netherlands |
|:-------|----------------:|------------:|----------:|--------------:|
| 2024Q1 |          1.3389 |      0.4167 |    1.1059 |        1.2207 |
| 2024Q2 |          1.1674 |      0.3904 |    0.9696 |        1.1917 |
| 2024Q3 |          1.067  |      0.3814 |    0.9392 |        1.1805 |
| 2024Q4 |          1.0929 |      0.4039 |    0.9598 |        1.1694 |
| 2025Q1 |          1.059  |      0.3501 |    0.7503 |        1.0998 |
| 2025Q2 |          1.0332 |      0.3346 |    0.6948 |        1.0823 |
| 2025Q3 |          0.9839 |      0.3346 |    0.682  |        1.0535 |
| 2025Q4 |                 |      0.3501 |    0.6899 |        1      |
| 2026Q1 |          0.9839 |      0.3308 |    0.6578 |               |
| 2026Q2 |          1.0491 |      0.3137 |    0.6208 |               |

---

## get_wage_growth
Get the wage growth of a variety of countries: how fast pay rises on the same period a year earlier, before or after inflation.

Wage growth is how fast pay rises on the same period a year earlier. Pay rising faster than labour productivity pushes up unit labour costs. Real wage growth, after consumer price inflation, shows whether households' purchasing power rises.

Two measures cover the countries: the average hourly earnings of the Bureau of Labor Statistics for the United States (monthly) and Eurostat's labour cost index for the euro area, the European Union and around 30 European countries (quarterly).

The formula is as follows, with Wage(t-n) the wage a year earlier ($$n = 12$$ months, 4 quarters or 1 year):

$$
\text{Wage Growth} = \frac{\text{Wage}}{\text{Wage}_{t-n}} - 1
$$

$$
\text{Real Wage Growth} = \frac{1 + \text{Wage Growth}}{1 + \text{Inflation Rate}} - 1
$$

The inflation rate is the change of the consumer price index on a year earlier (the harmonised index for the countries of Eurostat). The result is a decimal (0.04 for 4%).

A negative real wage growth means pay bought less than a year earlier, the squeeze households feel when inflation outruns pay. Both series are changes on the same period a year earlier, so a single month's or quarter's move is read against the same period of the year before rather than the one before it.

**Also known as:** wage inflation, earnings growth, pay growth, real wages, average hourly earnings, labour cost index, compensation growth.

**References:**

- paper | [U.S. Bureau of Labor Statistics, Current Employment Statistics - CES (National)](https://www.bls.gov/ces/){:target="_blank"}
- paper | [Eurostat, Labour cost index (lci), metadata](https://ec.europa.eu/eurostat/cache/metadata/en/lci_esms.htm){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [Average Hourly Earnings of All Employees, Total Private](https://fred.stlouisfed.org/series/CES0500000003){:target="_blank"} (CES0500000003)
- source | U.S. Bureau of Labor Statistics, [Average hourly earnings of all employees, total private](https://data.bls.gov/timeseries/CES0500000003){:target="_blank"} (CES0500000003)
- source | Eurostat, [Labour cost index, wages and salaries, quarterly data](https://ec.europa.eu/eurostat/databrowser/view/lc_lci_r2_q/default/table){:target="_blank"} (lc_lci_r2_q, D11)
- source | Eurostat, [HICP, monthly data (index)](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table){:target="_blank"} (`prc_hicp_minr`)
- source | Bank for International Settlements, [Consumer prices](https://data.bis.org/topics/CPI){:target="_blank"} (WS_LONG_CPI)
- source | U.S. Bureau of Labor Statistics, [CPI-U, all items, not seasonally adjusted](https://data.bls.gov/timeseries/CUUR0000SA0){:target="_blank"} (CUUR0000SA0)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>measure (str, optional):</u> The wage measure. Options are: "hourly_earnings" (average hourly earnings, the
United States), "labour_cost" (the labour cost index of wages and salaries, the countries of
Eurostat). Defaults to "hourly_earnings".
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data, average
hourly earnings only), "quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is
the highest frequency of the measure: monthly for average hourly earnings and quarterly for the labour
cost index (quarterly when the Economics class was initialized with quarterly=True).
- <u>real (bool, optional):</u> Whether to return the growth after consumer price inflation. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average).
Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of monthly and two years of quarterly growth before the
start date, so a longer window needs an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The wage growth as a decimal, a column per country.

**Notes:**

- The BLS API returns about the last three years; with a FRED API key the history from March 2006 comes from
FRED.
- Quarterly and yearly wages are the average of their months (or quarters), and the inflation rate is
averaged to quarters and years from its months, for complete periods only.
- The two measures of wage growth:
- Average hourly earnings for the United States: the average hourly earnings of all employees on private
nonfarm payrolls from the Bureau of Labor Statistics' Current Employment Statistics, monthly and seasonally
adjusted (series CES0500000003), from March 2006 through FRED. As an average over all employees it moves
with the mix of jobs: it jumped in 2020 when lower-paid jobs were lost first.
- The labour cost index for the euro area, the European Union and around 30 European countries: Eurostat's
index of wages and salaries per hour worked in industry, construction and services (Regulation (EC) No
450/2003), quarterly, seasonally and calendar adjusted, which keeps the mix of industries fixed.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2024-01-01', end_date='2026-06-30')

economics.get_wage_growth(
    countries=['Euro Area', 'Germany', 'Netherlands', 'Spain'], measure='labour_cost', real=True
)
```

Which returns:

|        |   Euro Area |   Germany |   Netherlands |   Spain |
|:-------|------------:|----------:|--------------:|--------:|
| 2024Q1 |      0.0244 |    0.0382 |        0.027  |  0.0105 |
| 2024Q2 |      0.0232 |    0.0269 |        0.0275 |  0.0048 |
| 2024Q3 |      0.0242 |    0.0204 |        0.02   |  0.0232 |
| 2024Q4 |      0.0213 |    0.02   |        0.0165 |  0.0116 |
| 2025Q1 |      0.0107 |    0.0047 |        0.0259 |  0.0073 |
| 2025Q2 |      0.0163 |    0.023  |        0.0312 |  0.0128 |
| 2025Q3 |      0.0143 |    0.018  |        0.0252 | -0.0052 |
| 2025Q4 |      0.0143 |    0.0129 |        0.0176 |  0.0045 |
| 2026Q1 |      0.0126 |    0.0098 |        0.0152 |  0.0212 |
| 2026Q2 |      0.0014 |    0.0021 |        0.0016 |  0.0062 |

---

## get_labour_force_participation
Get the labour force participation rate or the employment-to-population ratio of a variety of countries: the share of the working-age population that works or looks for work, or that works.

The labour force participation rate is the share of the working-age population that works or looks for work, and the employment-to-population ratio the share that works. The unemployment rate only counts the people looking for work, so it falls when discouraged job seekers stop looking. These two ratios show the labour supply itself: an ageing population lowers participation, and the employment-to-population ratio fell in the United States after 2008 while the unemployment rate recovered.

The data is the International Labour Organization's modelled estimates as the World Bank publishes them in the World Development Indicators, yearly from 1991 for around 190 countries, for the population aged 15 and over. The ILO harmonises national labour force surveys to its definitions and estimates the years and countries without a survey, so the figures are comparable across countries. They differ from national figures with other age limits, such as the US civilian participation rate of the population aged 16 and over.

The formula is as follows, with Population the population aged 15 and over:

$$
\text{Labour Force Participation Rate} = \frac{\text{Employed} + \text{Unemployed}}{\text{Population}}
$$

$$
\text{Employment to Population Ratio} = \frac{\text{Employed}}{\text{Population}}
$$

A fall in participation with a steady unemployment rate means people left the labour force rather than that jobs were lost, so read the two ratios together with the unemployment rate. The ratios cover people aged 15 and over, so an ageing population moves them without any change in behaviour.

**Also known as:** participation rate, labor force participation, LFPR, employment rate, employment to population ratio, EPOP, labour supply.

**References:**

- paper | International Labour Organization (2013). Resolution concerning statistics of work, employment and labour underutilization. 19th International Conference of Labour Statisticians: [https://www.ilo.org/resource/resolution-concerning-statistics-work-employment-and-labour-0](https://www.ilo.org/resource/resolution-concerning-statistics-work-employment-and-labour-0){:target="_blank"}
- source | World Bank, [Labor force participation rate, total (% of total population ages 15+, modeled ILO estimate)](https://data.worldbank.org/indicator/SL.TLF.CACT.ZS){:target="_blank"} (SL.TLF.CACT.ZS)
- source | World Bank, [Employment to population ratio, 15+, total (%, modeled ILO estimate)](https://data.worldbank.org/indicator/SL.EMP.TOTL.SP.ZS){:target="_blank"} (SL.EMP.TOTL.SP.ZS)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>measure (str, optional):</u> The measure. Options are: "participation" (the labour force participation rate),
"employment_to_population" (the employment-to-population ratio). Defaults to "participation".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average).
Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods.
Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
full history from 1991, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The rate as a decimal (0.62 for 62%), indexed by year with a column per country.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2018-01-01', end_date='2025-12-31')

economics.get_labour_force_participation(countries=['United States', 'Germany', 'Japan', 'India'])
```

Which returns:

|      |   United States |   Germany |   Japan |   India |
|:-----|----------------:|----------:|--------:|--------:|
| 2018 |          0.6259 |    0.6086 |  0.6145 |  0.5248 |
| 2019 |          0.6285 |    0.6131 |  0.6201 |  0.5228 |
| 2020 |          0.6156 |    0.6048 |  0.6195 |  0.5155 |
| 2021 |          0.615  |    0.604  |  0.6205 |  0.5252 |
| 2022 |          0.6179 |    0.6084 |  0.625  |  0.5359 |
| 2023 |          0.6208 |    0.6105 |  0.629  |  0.547  |
| 2024 |          0.6196 |    0.6092 |  0.633  |  0.5564 |
| 2025 |          0.617  |    0.6057 |  0.6345 |  0.5566 |

---

## get_labour_share
Get the labour income share of a variety of countries: the part of GDP that goes to labour as wages, salaries and the labour income of the self-employed, rather than to capital.

The labour income share is the part of GDP that goes to labour, as wages, salaries and the labour income of the self-employed, rather than to capital. A falling labour share means profits and capital income take a larger part of what the economy produces, and a rising one a smaller part.

Counting the compensation of employees alone understates the labour share where many people are self-employed, so the International Labour Organization (ILO) adds the part of the self-employed's mixed income that pays for their work, imputed from the earnings of employees with similar characteristics.

The formula is as follows, with Self Employed Labour Income the labour income of the self-employed:

$$
\text{Labour Income Share} = \frac{\text{Compensation of Employees} + \text{Self Employed Labour Income}}{\text{GDP}}
$$

The data is the ILO's modelled estimates, yearly from 2004 for around 190 countries, with GDP at basic prices less taxes on production. The latest years are estimates the ILO revises.

The labour share moves with the profit share and wage growth, so read a change alongside them to see where the shift went.

**Also known as:** labour share, labor share of income, wage share, factor shares, labour income share.

**References:**

- paper | International Labour Organization (2019). "The Global Labour Income Share and Distribution." ILO Department of Statistics, Methodological description.
- source | International Labour Organization (ILOSTAT), [Labour income share as a percent of GDP, ILO modelled estimates](https://rplumber.ilo.org/data/indicator/?id=LAP_2GDP_NOC_RT_A&format=.csv){:target="_blank"} (LAP_2GDP_NOC_RT_A)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average).
Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
full history from 2004, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The labour income share as a decimal (0.56 for 56% of GDP), indexed by year with a column per
country.

**Notes:**

- The ILOSTAT indicator is `LAP_2GDP_NOC_RT_A`.
- Source: ILOSTAT, International Labour Organization, [https://ilostat.ilo.org](https://ilostat.ilo.org){:target="_blank"} (CC BY 4.0).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2018-01-01', end_date='2024-12-31')

economics.get_labour_share(countries=['United States', 'Germany', 'Japan', 'Mexico'])
```

Which returns:

|      |   United States |   Germany |   Japan |   Mexico |
|:-----|----------------:|----------:|--------:|---------:|
| 2018 |          0.584  |    0.6219 |  0.5436 |   0.3134 |
| 2019 |          0.582  |    0.6267 |  0.551  |   0.3218 |
| 2020 |          0.5909 |    0.6302 |  0.5632 |   0.3383 |
| 2021 |          0.5793 |    0.6146 |  0.5622 |   0.3448 |
| 2022 |          0.5616 |    0.6014 |  0.5632 |   0.3546 |
| 2023 |          0.5538 |    0.6053 |  0.5435 |   0.3641 |
| 2024 |          0.5545 |    0.6204 |  0.5481 |   0.3778 |

---

## get_misery_index
Get the Misery Index of a variety of countries: the unemployment rate plus the inflation rate, a gauge of the economic discomfort households feel.

The Misery Index is the unemployment rate plus the inflation rate, a gauge of the economic discomfort households feel. Arthur Okun proposed it as a one-number summary of the two evils macroeconomic policy fights, and it answers how uncomfortable the economic climate is for the average household. A higher Misery Index indicates a more uncomfortable economic climate for the average household, a lower value a more comfortable one.

The formula for the Misery Index is as follows:

$$
\text{Misery Index} = \text{Unemployment Rate} + \text{Inflation Rate}
$$

Where the unemployment rate is the annual one of the Global Macro Database (or of the OECD as the source), the share of the labour force without work and looking for it, and the inflation rate the Global Macro Database's annual change in the consumer price index. Both are decimal fractions (0.05 for 5%) whichever source is used, so the index is a decimal fraction as well (0.0774 for a Misery Index of 7.74).

The index rises in stagflation, when unemployment and inflation climb together, and falls when both ease, so it summarises how a period or a government's term felt to households. It compares best with the country's own history, and across countries with the same definitions of unemployment and inflation.

**Also known as:** economic discomfort index, Okun's misery index.

**References:**

- paper | Di Tella, R., MacCulloch, R. J. and Oswald, A. J. (2001). "Preferences over Inflation and Unemployment: Evidence from Surveys of Happiness." American Economic Review, 91(1), 335-341.
- source | Global Macro Database, [Inflation rate and unemployment rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (infl, unemp)
- source | OECD, [Infra-annual labour statistics, unemployment rate](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_LFS%40DF_IALFS_UNE_M&df[ag]=OECD.SDD.TPS){:target="_blank"} (DSD_LFS@DF_IALFS_UNE_M, UNE_LF_M)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>gmdb_source (bool &#124; None, optional):</u> Whether to get the unemployment rate from the
Global Macro Database (GMDB) instead of the OECD. Defaults to None, which falls
back to the gmdb_source set on the Economics class (True by default).
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Misery Index

**Notes:**

- Adding the unemployment rate and the inflation rate in the Misery Index gives them equal weight, but people do
not feel them equally: Di Tella, MacCulloch and Oswald (2001) find from surveys of happiness that people would
trade a one percentage point rise in unemployment for about a 1.7 point rise in inflation. Unemployment also
falls on few people while inflation falls on everyone, which a sum does not show. Deflation lowers the Misery
Index even when falling prices come with a weak economy, and a low index can hide underemployment, discouraged
workers who stopped looking, or a sharp rise in housing costs that the consumer price index captures with a lag.
Unemployment rates follow the ILO definition in most countries but differ in national details, and with the OECD
as the source the unemployment rate and the inflation rate come from different databases.
- Close relatives are the unemployment rate, the inflation rate, the Sahm rule, Okun's law and the real interest
rate.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2018-01-01', end_date='2023-01-01')

economics.get_misery_index(countries=['United States', 'Germany', 'Japan'])
```

Which returns:

|      |   United States |   Germany |   Japan |
|:-----|----------------:|----------:|--------:|
| 2018 |          0.0633 |    0.051  |  0.0341 |
| 2019 |          0.0549 |    0.0433 |  0.0284 |
| 2020 |          0.0935 |    0.0399 |  0.0279 |
| 2021 |          0.1003 |    0.0681 |  0.0256 |
| 2022 |          0.1164 |    0.1181 |  0.0511 |
| 2023 |          0.0775 |    0.091  |  0.0582 |

---

## get_labour_productivity
Get the labour productivity of a variety of countries: the GDP produced per hour worked.

Labour productivity is the GDP produced per hour worked. It measures how efficiently labour input is combined with other factors of production and used in the production process, where labour input is the total hours worked of all persons engaged in production. It only partially reflects the productivity of labour in terms of the personal capacities of workers or the intensity of their effort: the ratio between output and labour input depends to a large degree on the presence and use of other inputs, such as capital, intermediate inputs, technical, organisational and efficiency change, and economies of scale.

The formula is as follows:

$$
\text{Labour Productivity} = \frac{\text{Real GDP}}{\text{Total Hours Worked}}
$$

The OECD publishes it yearly for the total economy, as a level in US dollars per hour worked at constant prices (referenced to 2020), converted with Purchasing Power Parities (PPPs) so that it is comparable across countries. A value of 61.36 means 61.36 PPP-converted US dollars of GDP produced per hour worked.

**Also known as:** labor productivity, GDP per hour worked, output per hour.

**References:**

- paper | [OECD, GDP per hour worked](https://www.oecd.org/en/data/indicators/gdp-per-hour-worked.html){:target="_blank"}
- source | OECD, [Productivity database, GDP per hour worked](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_PDB%40DF_PDB&df[ag]=OECD.SDD.TPS){:target="_blank"} (DSD_PDB@DF_PDB, GDPHRS)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Labour Productivity.

**Notes:**

- The level is the OECD's own figure (the source's calculation).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(end_date="2025-12-31")

economics.get_labour_productivity(countries=['Bulgaria', 'Croatia', 'Spain'])
```

Which returns:

|      |   Bulgaria |   Croatia |   Spain |
|:-----|-----------:|----------:|--------:|
| 2016 |    28.0515 |   37.5651 | 60.3429 |
| 2017 |    28.3199 |   37.9134 | 60.7889 |
| 2018 |    28.9871 |   38.9686 | 60.7456 |
| 2019 |    30.5046 |   39.5761 | 60.8858 |
| 2020 |    30.7971 |   37.1191 | 60.9134 |
| 2021 |    32.9483 |   41.2317 | 60.6022 |
| 2022 |    33.9708 |   43.6926 | 61.3551 |
| 2023 |    33.3439 |   44.313  | 61.2281 |
| 2024 |    34.8229 |   43.9879 | 61.9601 |
| 2025 |            |   45.0352 | 62.42   |

---

## get_unit_labour_costs
Get the unit labour costs of a variety of countries: what an economy pays its employees per unit of output, a measure of cost pressure and competitiveness.

Unit labour costs are the average cost of labour per unit of output: what an economy pays its employees for producing one unit of real GDP. They link wages to labour productivity: pay rising faster than output per hour worked raises unit labour costs, which firms either pass on in prices or absorb in their margins. That makes them a measure of domestic cost pressure and, compared between countries, of cost competitiveness; the European Union's macroeconomic imbalance procedure, for example, watches their growth over three years.

The OECD compiles them for the total economy, employment based, from the national accounts: the compensation of employees per employee divided by real GDP per person employed (OECD Compendium of Productivity Indicators).

The formula is as follows:

$$
\text{Unit Labour Costs} = \frac{\frac{\text{Compensation of Employees}}{\text{Employees}}}{\frac{\text{Real GDP}}{\text{Total Employment}}}
$$

They are published quarterly, seasonally adjusted, as an index with 2015 = 100 in national currency.

Compare the growth of unit labour costs rather than their level between countries. The growth over a lag of 4 gives the change on the same quarter a year earlier as a decimal.

**Also known as:** unit labor costs, ULC, labour cost per unit of output.

**References:**

- source | OECD, [Unit labour costs, quarterly](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_PDB%40DF_PDB_ULC_Q&df[ag]=OECD.SDD.TPS){:target="_blank"} (DSD_PDB@DF_PDB_ULC_Q, ULCE)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Unit Labour Costs (index, 2015 = 100).

**Notes:**

- The index is the OECD's own figure (the source's calculation).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2024-01-01', end_date='2026-09-30')

economics.get_unit_labour_costs(
    countries=['United States', 'Germany', 'Japan', 'United Kingdom']
)
```

Which returns:

|        |   United States |   Germany |   Japan |   United Kingdom |
|:-------|----------------:|----------:|--------:|-----------------:|
| 2024Q1 |         123.636 |   130.876 | 110.592 |          129.865 |
| 2024Q2 |         124.092 |   132.198 | 112.014 |          130.988 |
| 2024Q3 |         124.5   |   133.416 | 112.228 |          133.209 |
| 2024Q4 |         125.343 |   134.974 | 112.874 |          136.223 |
| 2025Q1 |         127.233 |   136.405 | 112.925 |          137.779 |
| 2025Q2 |         126.863 |   137.912 | 113.68  |          138.804 |
| 2025Q3 |         127.209 |   139.548 | 115.082 |          141.405 |
| 2025Q4 |         127.89  |   140.455 | 115.908 |          142.565 |
| 2026Q1 |         128.219 |   140.494 | 116.313 |          145.51  |
| 2026Q2 |         128.821 |   141.639 | 118.368 |                  |

---

## get_income_inequality
Get the income inequality of a variety of countries: how unevenly household disposable income is spread across the population.

Income inequality describes how unevenly household disposable income is spread across the population, measured here with the Gini coefficient. It answers whether the income an economy generates is shared broadly or concentrated in few hands, after the government's taxes and cash transfers.

The Gini coefficient, introduced by Gini (1912), compares the cumulative proportions of the population with the cumulative proportions of income they receive: plotted against each other they give the Lorenz curve, which runs along the diagonal under perfect equality.

The formula for the Gini coefficient is as follows:

$$
\text{Gini Coefficient} = \frac{A}{A + B}
$$

Where A is the area between the diagonal of perfect equality and the Lorenz curve, and B the area below the Lorenz curve. It ranges from 0 in the case of perfect equality to 1 in the case of perfect inequality. The OECD publishes it in its Income Distribution Database per country, yearly, for the total population, on its income definition in use since 2012.

A higher Gini means a more unequal distribution of disposable income. Comparing it with the Gini before taxes and transfers shows how much the government redistributes, and it compares best with the country's own history and with countries of a similar income level and welfare system.

**Also known as:** Gini coefficient, income distribution.

**References:**

- paper | [OECD, Income inequality](https://www.oecd.org/en/data/indicators/income-inequality.html){:target="_blank"}
- paper | OECD (2013). OECD Framework for Statistics on the Distribution of Household Income, Consumption and Wealth. OECD Publishing, Paris.
- paper | Gini, C. (1912). Variabilità e mutabilità. Tipografia di Paolo Cuppini, Bologna.
- paper | Atkinson, A. B. (1970). "On the Measurement of Inequality." Journal of Economic Theory, 2(3), 244-263.
- source | OECD, [Income Distribution Database, Gini coefficient of disposable income](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_WISE_IDD%40DF_IDD&df[ag]=OECD.WISE.INE){:target="_blank"} (DSD_WISE_IDD@DF_IDD, INC_DISP_GINI)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Income Inequality.

**Notes:**

- The other inequality measures published alongside the Gini coefficient in the same dataflow (the P90/P10,
P90/P50 and P50/P10 decile ratios, the Palma ratio and the S80/S20 quintile share) are not returned.
- One number cannot rank every distribution: when two Lorenz curves cross, one country can be more unequal at
the bottom and less at the top, and Atkinson (1970) shows that the ranking then depends on how much weight a
measure gives to each part of the distribution. The Gini reacts most to changes in the middle and less to the
very top, which household surveys also capture poorly, as the richest households are rarely sampled and often
underreport. Income leaves out wealth, imputed rent and public services such as health care and education, and
the figures come from surveys and registers with different methods and years across countries, often with a
lag of two or more years.
- Close relatives are the poverty rate, the labour share, the real GDP per capita and the household savings
rate.
- For the Gini coefficient, income is household disposable income in a particular year: earnings, self-employment
and capital income and public cash transfers, less the income taxes and social security contributions households
pay. The income of a household is attributed to each of its members, with an adjustment for the different needs
of households of different sizes (the OECD divides by the square root of the number of members).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2013-01-01', end_date='2021-12-31')

economics.get_income_inequality(countries=['United States', 'Germany', 'Japan'])
```

Which returns:

|      |   United States |   Germany |   Japan |
|:-----|----------------:|----------:|--------:|
| 2013 |          0.396  |    0.2922 |         |
| 2014 |          0.3938 |    0.2887 |         |
| 2015 |          0.3896 |    0.2932 |         |
| 2016 |          0.3912 |    0.2944 |         |
| 2017 |          0.3899 |    0.2892 |         |
| 2018 |          0.3927 |    0.2893 |   0.334 |
| 2019 |          0.3949 |    0.2959 |         |
| 2020 |          0.3773 |    0.3026 |         |
| 2021 |          0.3752 |    0.3125 |   0.338 |

---

## get_population_statistics
Get the population statistics of a variety of countries: the number of people who usually live in a country and how it grows.

The population of a country is the number of people who usually live in it. Nationals who are abroad only for a while count, as do foreigners who have settled in the country and displaced persons living there; the country's own armed forces, diplomats and merchant seamen abroad count at home, while foreign armed forces, foreign diplomats and foreigners on a short stay do not. Its growth is the yearly change from births, deaths and net migration.

Population is the denominator of every per-person measure, such as GDP per capita, so a fast-growing population needs faster GDP growth for incomes to rise. Its growth and age structure shape the labour force, potential growth and the demand for housing, pensions and health care, and they change slowly, so the series is read over decades rather than years.

The Global Macro Database (GMDB) publishes a single total population series per country, in millions of people. The OECD breaks the total down by gender, with a Population, Men and Women series for each country, as a plain count of persons. Both are annual.

**Also known as:** total population, resident population.

**References:**

- paper | [OECD, Population](https://www.oecd.org/en/data/indicators/population.html){:target="_blank"}
- source | Global Macro Database, [Population](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (pop)
- source | OECD, [Historical population data](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_POPULATION%40DF_POP_HIST&df[ag]=OECD.ELS.SAE){:target="_blank"} (DSD_POPULATION@DF_POP_HIST, POP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>gmdb_source (bool &#124; None, optional):</u> Whether to get the data from the Global Macro Database (GMDB).
Defaults to None, which falls back to the gmdb_source set on the Economics class (True by default).
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Population Statistics.

**Notes:**

- By default the data comes from the GMDB. The OECD source uses the historical (observed) series rather than
its projections.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2010-01-01', end_date='2019-01-01')

economics.get_population_statistics(countries='Japan')
```

Which returns:

|      |   Japan |
|:-----|--------:|
| 2010 | 128.043 |
| 2011 | 127.831 |
| 2012 | 127.552 |
| 2013 | 127.333 |
| 2014 | 127.262 |
| 2015 | 127.11  |
| 2016 | 126.933 |
| 2017 | 126.706 |
| 2018 | 126.443 |
| 2019 | 126.167 |

---

## get_under_five_mortality_rate
Get the under-five mortality rate of a variety of countries: the deaths of children before their fifth birthday, per 1,000 live births.

The under-five mortality rate is the probability that a child born in a year dies before reaching the age of five, per 1,000 live births. It is the main indicator of child survival (Sustainable Development Goal 3.2, which asks for a rate of at most 25 per 1,000 in every country by 2030) and reflects the state of health care, nutrition, sanitation and income: it falls fast as a country develops, and its level is one of the clearest differences between rich and poor countries.

The figures are modelled estimates of the United Nations Inter-agency Group for Child Mortality Estimation, which combines the household surveys, censuses and registration data of each country into a smooth series with an uncertainty range, so the latest years are projections of the trend where new data is missing and the figures are revised with every release. The rate is published for both sexes together.

A lower under-five mortality rate means more children survive to their fifth birthday, and a fall of the same number of deaths is a far larger step where the rate is already low. Compare countries at a similar income, and do not read a small yearly change in the modelled figures as a measured one.

Close relatives are the maternal mortality ratio, the life tables and the poverty rate.

**Also known as:** child mortality, infant mortality, U5MR, child survival.

**References:**

- paper | United Nations Inter-agency Group for Child Mortality Estimation (UN IGME), Levels and Trends in Child Mortality: [https://childmortality.org](https://childmortality.org){:target="_blank"}
- paper | [United Nations Statistics Division, SDG indicator 3.2.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-03-02-01.pdf){:target="_blank"}
- source | United Nations Statistics Division, [Global SDG Indicators Database, series SH_DYN_MORT](https://unstats.un.org/sdgs/dataportal){:target="_blank"} (SDG indicator 3.2.1)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Under-Five Mortality Rate.

**Notes:**

- The database answers a request for every country slowly, up to a minute the first time (the answer is then kept for a week), and a request for a few countries within seconds, so name the countries wanted.
- The rate is in deaths per 1,000 live births, as published, for both sexes.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2023-12-31")

economics.get_under_five_mortality_rate(countries=['Netherlands', 'United States', 'Vietnam'])
```

Which returns:

|      |   Netherlands |   United States |   Vietnam |
|:-----|--------------:|----------------:|----------:|
| 2010 |        4.4442 |          7.3059 |   23.1132 |
| 2011 |        4.3328 |          7.1665 |   22.8129 |
| 2012 |        4.2428 |          7.0423 |   22.5459 |
| 2013 |        4.1713 |          6.9345 |   22.2512 |
| 2014 |        4.1168 |          6.839  |   21.9513 |
| 2015 |        4.0785 |          6.7529 |   21.6353 |
| 2016 |        4.055  |          6.6741 |   21.2857 |
| 2017 |        4.0421 |          6.6023 |   20.8883 |
| 2018 |        4.0321 |          6.54   |   20.4683 |
| 2019 |        4.0209 |          6.4939 |   20.0095 |
| 2020 |        4.0048 |          6.4699 |   19.4923 |
| 2021 |        3.982  |          6.465  |   18.9442 |
| 2022 |        3.9532 |          6.4733 |   18.3796 |
| 2023 |        3.9202 |          6.4826 |   17.8254 |

---

## get_maternal_mortality_ratio
Get the maternal mortality ratio of a variety of countries: the deaths of women from pregnancy and childbirth, per 100,000 live births.

The maternal mortality ratio is the number of women who die from pregnancy-related causes during pregnancy or within 42 days of its end, per 100,000 live births. It measures the safety of childbirth and so the reach and quality of health care for women (Sustainable Development Goal 3.1, which asks for fewer than 70 per 100,000 live births in every country by 2030).

The formula is as follows:

$$
\text{Maternal Mortality Ratio} = \frac{\text{Maternal Deaths}}{\text{Live Births}} \cdot 100000
$$

The figures are modelled estimates of the United Nations Maternal Mortality Estimation Inter-Agency Group (the World Health Organization, UNICEF, UNFPA, the World Bank Group and the United Nations Population Division), which adjusts for the underreporting and misclassification of maternal deaths in civil registration. They are revised with each round and the ratio of a country with few births moves strongly from year to year.

A higher maternal mortality ratio means childbirth is more dangerous, which points to weak access to skilled care. Read the trend over several years rather than one year, above all for a country with few births.

Close relatives are the under-five mortality rate, the life tables and the poverty rate.

**Also known as:** maternal deaths, MMR, childbirth mortality.

**References:**

- paper | [World Health Organization, Trends in maternal mortality 2000 to 2023](https://www.who.int/publications/i/item/9789240108462){:target="_blank"}
- paper | [United Nations Statistics Division, SDG indicator 3.1.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-03-01-01.pdf){:target="_blank"}
- source | United Nations Statistics Division, [Global SDG Indicators Database, series SH_STA_MORT](https://unstats.un.org/sdgs/dataportal){:target="_blank"} (SDG indicator 3.1.1)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Maternal Mortality Ratio.

**Notes:**

- The database answers a request for every country slowly, up to a minute the first time (the answer is then kept for a week), and a request for a few countries within seconds, so name the countries wanted.
- The ratio is in deaths per 100,000 live births, as published.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2022-12-31")

economics.get_maternal_mortality_ratio(countries=['Netherlands', 'United States', 'Vietnam'])
```

Which returns:

|      |   Netherlands |   United States |   Vietnam |
|:-----|--------------:|----------------:|----------:|
| 2010 |        6.4446 |         14.5839 |   62.3189 |
| 2011 |        6.5866 |         15.3436 |   61.0552 |
| 2012 |        6.0639 |         15.6815 |   60.4216 |
| 2013 |        5.6158 |         16.0628 |   59.6567 |
| 2014 |        5.4729 |         16.5358 |   59.0146 |
| 2015 |        5.1286 |         17.0217 |   57.6287 |
| 2016 |        5.2649 |         17.7895 |   56.0467 |
| 2017 |        5.0108 |         17.8565 |   54.7343 |
| 2018 |        4.7895 |         17.5501 |   53.1889 |
| 2019 |        4.814  |         17.519  |   52.2033 |
| 2020 |        3.8157 |         22.4582 |   51.3338 |
| 2021 |        4.9279 |         31.2146 |   52.2359 |
| 2022 |        4.4097 |         20.0367 |   49.1046 |

---

## get_women_in_parliament
Get the share of women in parliament of a variety of countries: the seats of the national parliament that women hold.

The proportion of seats held by women in national parliaments is the number of seats held by women over the total number of seats, on 1 February of the year (Sustainable Development Goal 5.5.1). It is the standard measure of the political representation of women, and tracks wider differences in the position of women in society and in the economy.

The formula is as follows:

$$
\text{Women in Parliament} = \frac{\text{Seats Held by Women}}{\text{Total Number of Seats}}
$$

For a parliament with two chambers the figure covers the lower chamber, or the single chamber, as the Inter-Parliamentary Union reports it. A quota system raises the share quickly, so the level reflects the rules of the electoral system as much as the attitudes of voters, and it can fall in the year of an election.

Close relatives are the labour force participation, the labour share and the income inequality.

**Also known as:** female representation, women in politics, gender parity in parliament.

**References:**

- paper | [Inter-Parliamentary Union, Women in national parliaments](https://data.ipu.org/women-ranking){:target="_blank"}
- paper | [United Nations Statistics Division, SDG indicator 5.5.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-05-05-01a.pdf){:target="_blank"}
- source | United Nations Statistics Division, [Global SDG Indicators Database, series SG_GEN_PARL](https://unstats.un.org/sdgs/dataportal){:target="_blank"} (SDG indicator 5.5.1)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Women in Parliament.

**Notes:**

- The database answers a request for every country slowly, up to a minute the first time (the answer is then kept for a week), and a request for a few countries within seconds, so name the countries wanted.
- The figure is the share of the seats on 1 February of each year, as the Inter-Parliamentary Union reports it.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2024-12-31")

economics.get_women_in_parliament(countries=['Netherlands', 'United States', 'Vietnam'])
```

Which returns:

|      |   Netherlands |   United States |   Vietnam |
|:-----|--------------:|----------------:|----------:|
| 2015 |        0.3733 |          0.1935 |    0.243  |
| 2016 |        0.3733 |          0.1935 |    0.243  |
| 2017 |        0.38   |          0.1908 |    0.2672 |
| 2018 |        0.36   |          0.1949 |    0.2672 |
| 2019 |        0.3133 |          0.2356 |    0.2672 |
| 2020 |        0.3333 |          0.2343 |    0.2672 |
| 2021 |        0.3333 |          0.2725 |    0.2672 |
| 2022 |        0.4067 |          0.2771 |    0.3026 |
| 2023 |        0.4067 |          0.2943 |    0.3026 |
| 2024 |        0.3867 |          0.291  |    0.3063 |

---

## get_internet_usage
Get the internet usage of a variety of countries: the share of the population that uses the internet.

The proportion of individuals using the internet is the number of people who used the internet in the last three months over the population (Sustainable Development Goal 17.8.1; the International Telecommunication Union is its custodian). It measures the digital reach of an economy, and with it the market for online services and the access to information and finance.

The formula is as follows:

$$
\text{Internet Usage} = \frac{\text{Individuals Using the Internet}}{\text{Population}}
$$

The estimate comes from household surveys, which most countries run only every few years, so the years between them and the latest years are modelled and the figure is revised when a new survey arrives. The internet can be accessed from any device, so the measure includes mobile use.

A higher share of internet users means more of the population can be reached online, with less room left for the number of users to grow. It counts any use in the last three months, so it does not say how good or affordable the connection is.

Close relatives are the labour productivity, the education completion rate and the electricity access.

**Also known as:** internet penetration, internet users, digital access, online population.

**References:**

- paper | [International Telecommunication Union, Measuring digital development](https://www.itu.int/en/ITU-D/Statistics/Pages/default.aspx){:target="_blank"}
- paper | [United Nations Statistics Division, SDG indicator 17.8.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-17-08-01.pdf){:target="_blank"}
- source | United Nations Statistics Division, [Global SDG Indicators Database, series IT_USE_ii99](https://unstats.un.org/sdgs/dataportal){:target="_blank"} (SDG indicator 17.8.1)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Internet Usage.

**Notes:**

- The database answers a request for every country slowly, up to a minute the first time (the answer is then kept for a week), and a request for a few countries within seconds, so name the countries wanted.
- The share is the publisher's own figure for both sexes, published in percent and divided by 100 here.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2024-12-31")

economics.get_internet_usage(countries=['Netherlands', 'United States', 'Vietnam'])
```

Which returns:

|      |   Netherlands |   United States |   Vietnam |
|:-----|--------------:|----------------:|----------:|
| 2015 |         0.917 |           0.746 |     0.45  |
| 2016 |         0.904 |           0.855 |     0.53  |
| 2017 |         0.932 |           0.873 |     0.581 |
| 2018 |         0.919 |           0.885 |     0.698 |
| 2019 |         0.933 |           0.894 |     0.687 |
| 2020 |         0.913 |           0.903 |     0.703 |
| 2021 |         0.921 |           0.913 |     0.742 |
| 2022 |         0.925 |           0.927 |     0.786 |
| 2023 |         0.97  |           0.935 |     0.781 |
| 2024 |         0.97  |           0.947 |     0.842 |

---

## get_homicide_rate
Get the homicide rate of a variety of countries: the victims of intentional homicide per 100,000 people.

The intentional homicide rate is the number of victims of the unlawful death inflicted on a person with the intent to cause death or serious injury, per 100,000 people (Sustainable Development Goal 16.1.1; the United Nations Office on Drugs and Crime is its custodian). It is the best-measured indicator of violence and a proxy for security and the rule of law, which investors weigh in the risk of a country.

The formula is as follows:

$$
\text{Homicide Rate} = \frac{\text{Victims of Intentional Homicide}}{\text{Population}} \cdot 100000
$$

The figures come from the criminal justice or public health records of the countries, which classify homicide in different ways, and a country with few homicides shows a rate that moves with a handful of cases. A country that does not report to the United Nations Office on Drugs and Crime has no value.

Close relatives are the poverty rate, the income inequality and the unemployment rate.

**Also known as:** murder rate, violent crime, intentional homicide.

**References:**

- paper | [United Nations Office on Drugs and Crime, Global Study on Homicide](https://www.unodc.org/unodc/en/data-and-analysis/global-study-on-homicide.html){:target="_blank"}
- paper | [United Nations Statistics Division, SDG indicator 16.1.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-16-01-01.pdf){:target="_blank"}
- source | United Nations Statistics Division, [Global SDG Indicators Database, series VC_IHR_PSRC](https://unstats.un.org/sdgs/dataportal){:target="_blank"} (SDG indicator 16.1.1)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Homicide Rate.

**Notes:**

- The database answers a request for every country slowly, up to a minute the first time (the answer is then kept for a week), and a request for a few countries within seconds, so name the countries wanted.
- The rate is in victims per 100,000 people, as published, for both sexes.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2023-12-31")

economics.get_homicide_rate(countries=['Netherlands', 'Germany', 'Brazil'])
```

Which returns:

|      |   Netherlands |   Germany |   Brazil |
|:-----|--------------:|----------:|---------:|
| 2015 |          0.61 |      0.83 |    28.85 |
| 2016 |          0.55 |      1.16 |    30.12 |
| 2017 |          0.76 |      0.98 |    31.16 |
| 2018 |          0.57 |      0.95 |    27.16 |
| 2019 |          0.71 |      0.75 |    21.24 |
| 2020 |          0.69 |      0.94 |    22.87 |
| 2021 |          0.71 |      0.83 |    21.74 |
| 2022 |          0.8  |      0.82 |    21.1  |
| 2023 |          0.69 |      0.91 |    20.58 |

---

## get_education_completion_rate
Get the education completion rate of a variety of countries: the share of young people who finish primary, lower secondary or upper secondary school.

The completion rate is the share of children and young people three to five years older than the intended age of entry into the last grade of a level who have completed that level (Sustainable Development Goal 4.1.2; the UNESCO Institute for Statistics is its custodian). It measures how many people finish school rather than only how many enrol, and so the human capital of the future labour force.

The formula is as follows:

$$
\text{Completion Rate} = \frac{\text{Completers}}{\text{Age Group Population}}
$$

The figure comes from household and labour force surveys, so many countries have a value only for the survey years. It covers both sexes, all areas and all wealth groups together; the rate can exceed the share who finish on time, because the age group sits three to five years above the intended age.

Close relatives are the labour force participation, the labour productivity and the poverty rate.

**Also known as:** school completion, graduation rate, educational attainment, schooling.

**References:**

- paper | [UNESCO Institute for Statistics, SDG 4 data and indicators](https://uis.unesco.org){:target="_blank"}
- paper | [United Nations Statistics Division, SDG indicator 4.1.2 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-04-01-02.pdf){:target="_blank"}
- source | United Nations Statistics Division, [Global SDG Indicators Database, series SE_TOT_CPLR](https://unstats.un.org/sdgs/dataportal){:target="_blank"} (SDG indicator 4.1.2)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>level (str, optional):</u> The education level. Options are: "primary" (primary education), "lower_secondary"
(lower secondary education), "upper_secondary" (upper secondary education). Defaults to "upper_secondary".

**Returns:**

pd.DataFrame: A DataFrame containing the Education Completion Rate.

**Notes:**

- The database answers a request for every country slowly, up to a minute the first time (the answer is then kept for a week), and a request for a few countries within seconds, so name the countries wanted.
- The rate is the publisher's own figure for both sexes, all areas and all wealth quintiles, published in percent and divided by 100 here.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2023-12-31")

economics.get_education_completion_rate(countries=['United States', 'Vietnam', 'Brazil'])
```

Which returns:

|      |   United States |   Vietnam |   Brazil |
|:-----|----------------:|----------:|---------:|
| 2010 |          0.9012 |           |          |
| 2011 |                 |    0.4839 |    0.587 |
| 2012 |                 |           |    0.586 |
| 2013 |          0.9153 |           |    0.601 |
| 2014 |                 |    0.5511 |    0.611 |
| 2015 |          0.9299 |           |    0.633 |
| 2016 |          0.9359 |           |    0.64  |
| 2017 |          0.9396 |           |    0.642 |
| 2018 |          0.9264 |           |    0.663 |
| 2019 |          0.934  |           |    0.693 |
| 2020 |          0.9504 |           |    0.73  |
| 2021 |          0.9458 |    0.5789 |    0.734 |
| 2022 |          0.9254 |           |    0.735 |
| 2023 |          0.9285 |           |    0.737 |

---

## get_poverty_rate
Get the poverty rate of a variety of countries: the share of people whose income falls below the poverty line.

The poverty rate is the share of people whose income falls below the poverty line, taken as half the median household disposable income of the total population. It answers how many people live with an income far below what is usual in their own country, a relative measure of poverty rather than one of absolute deprivation.

Disposable income is the household's earnings, self-employment and capital income and public cash transfers, less the income taxes and social security contributions it pays. Each household's income is divided by the square root of the number of its members, the OECD's equivalence scale, so that households of different sizes compare, and every member counts as a person with that income. The rate is a decimal fraction of the population (0.1808 for 18.08%).

The OECD publishes the poverty rate in its Income Distribution Database, yearly, after taxes and transfers, for the total population and on the OECD's income definition in use since 2012.

A higher rate means more people fall far behind the middle of the income distribution, which taxes and transfers can narrow; comparing it with the rate before taxes and transfers shows how much the welfare state reduces poverty. The rate compares best with the country's own history and with countries of a similar income level, alongside the income inequality, which describes the whole distribution rather than its lower part.

**Also known as:** poverty rate, income poverty.

**References:**

- paper | [OECD, Poverty rate](https://www.oecd.org/en/data/indicators/poverty-rate.html){:target="_blank"}
- paper | OECD (2013). OECD Framework for Statistics on the Distribution of Household Income, Consumption and Wealth. OECD Publishing, Paris.
- paper | Foster, J., Greer, J. and Thorbecke, E. (1984). "A Class of Decomposable Poverty Measures." Econometrica, 52(3), 761-766.
- source | OECD, [Income Distribution Database, poverty rate after taxes and transfers](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_WISE_IDD%40DF_IDD&df[ag]=OECD.WISE.INE){:target="_blank"} (DSD_WISE_IDD@DF_IDD, PR_INC_DISP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Poverty Rates.

**Notes:**

- Because the poverty line moves with the median, the rate is about distance rather than hardship: if all
incomes rise or fall in step it does not change, and in a recession that lowers the median it can fall while
the poor are no better off. Two countries with the same poverty rate may still differ in the relative income
level of the poor, since the rate counts heads below the line and not how far below they are; Foster, Greer
and Thorbecke (1984) define the poverty gap measures that capture that depth. Income leaves out wealth,
imputed rent and public services such as health care and education, which matter most for low-income
households. The figures come from household surveys and tax records with different years and methods across
countries, often with a lag of two or more years and not for every year, and Eurostat's line at 60% of the
median gives materially higher rates.
- Close relatives are the income inequality, the unemployment rate, the household savings rate and the misery
index.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2012-01-01', end_date='2020-01-01')

economics.get_poverty_rate(countries='Portugal')
```

Which returns:

|      |   Portugal |
|:-----|-----------:|
| 2012 |     0.1295 |
| 2013 |     0.135  |
| 2014 |     0.135  |
| 2015 |     0.1255 |
| 2016 |     0.1246 |
| 2017 |     0.1067 |
| 2018 |     0.1038 |
| 2019 |     0.1058 |
| 2020 |     0.1279 |

---

## get_nonfarm_payrolls
Get the total nonfarm payroll employment of the United States from the Bureau of Labor Statistics: the number of jobs outside farming, the headline jobs figure.

Nonfarm payrolls are the number of paid jobs in the United States outside farming, in private businesses, non-profit organisations and government. They answer how many jobs the economy has and, from one month to the next, how many it adds or loses, the most closely followed figure of the monthly employment report.

The Bureau of Labor Statistics estimates them in its Current Employment Statistics survey of businesses and government agencies, counting everyone on a payroll for any part of the pay period that includes the 12th of the month. The series is the monthly level of employment in thousands of jobs, seasonally adjusted, so 156857 means 156.857 million jobs. It is not the monthly change the headline "jobs added" number refers to; the growth gives that change.

Payrolls rise in expansions and fall in recessions, and they are one of the monthly indicators the NBER's Business Cycle Dating Committee dates recessions from. The monthly change compares best with its own recent average, with the growth of the labour force (which sets how many jobs an economy needs to add to keep unemployment steady) and with the household survey, which counts employed people rather than jobs.

**Also known as:** NFP, nonfarm employment, the "jobs report".

**References:**

- paper | [U.S. Bureau of Labor Statistics, Handbook of Methods, Current Employment Statistics](https://www.bls.gov/opub/hom/ces/home.htm){:target="_blank"}
- paper | National Bureau of Economic Research, Business Cycle Dating Procedure: Frequently Asked Questions: [https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [All Employees, Total Nonfarm](https://fred.stlouisfed.org/series/PAYEMS){:target="_blank"} (PAYEMS)
- source | U.S. Bureau of Labor Statistics, [All employees, total nonfarm, seasonally adjusted](https://data.bls.gov/timeseries/CES0000000001){:target="_blank"} (CES0000000001)

**Args:**

- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A single-column ("United States") DataFrame of nonfarm payroll
employment, in thousands of persons.

**Notes:**

- Without a FRED API key the data comes from the Bureau of Labor Statistics' API, which gives the same
figures but only for about the last three years. The full history, from 1939, comes from FRED when a FRED
API key is set on the Economics class.
- The nonfarm payroll count excludes proprietors, the unincorporated self-employed, unpaid volunteers, farm
employees and private household employees.
- FRED republishes the series from 1939; without a FRED key the BLS gives about the last three years.
- The nonfarm payroll series counts jobs, not people, so someone with two jobs counts twice, and it misses the
self-employed and gig workers. The first estimate for a month is revised in each of the two following months as
more businesses report, and once a year the level is benchmarked to the near-complete count of jobs from
unemployment insurance tax records, which can move it noticeably. Jobs at businesses that open or close between
samples are estimated with a model, which errs most at turning points. Strikes, storms and the timing of the
survey week can shift a month, and the monthly change carries a sampling error that the BLS publishes with its
estimates, so single months say less than a trend.
- Close relatives are the household survey, the unemployment rate, the initial and continuing jobless claims, the
recession indicator, the Sahm rule and the wage growth.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2020-01-01',
    fred_api_key='FRED_API_KEY',
    end_date="2025-12-31",
)

economics.get_nonfarm_payrolls()
```

Which returns:

| Date       |   United States |
|:-----------|----------------:|
| 2025-08-01 |          158472 |
| 2025-09-01 |          158548 |
| 2025-10-01 |          158408 |
| 2025-11-01 |          158449 |
| 2025-12-01 |          158432 |

---

## get_household_survey
Get the levels of the US household survey from the Bureau of Labor Statistics: how many people are in the labour force, employed, unemployed and outside the labour force each month.

The household survey of the Bureau of Labor Statistics (the Current Population Survey) asks about 60,000 households each month about the work of everyone aged 16 and over. Its levels count how many people are in the labour force, employed, unemployed and outside the labour force, from 1948. The labour force is the employed plus the unemployed, and the unemployment rate is the unemployed divided by the labour force.

The survey is the source of the unemployment rate, while nonfarm payrolls come from a separate survey of employers, so the two employment counts can move apart in a month. The levels show what lies behind a change in the unemployment rate: a fall can come from more people employed or from fewer people looking for work, who then count as outside the labour force.

The levels are in thousands of persons, seasonally adjusted, so 170000 is 170 million people. The growth or the difference gives the change from month to month.

**Also known as:** Current Population Survey, CPS, household employment, civilian labor force.

**References:**

- paper | [U.S. Bureau of Labor Statistics, Concepts and Definitions (CPS)](https://www.bls.gov/cps/definitions.htm){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [Civilian Labor Force Level](https://fred.stlouisfed.org/series/CLF16OV){:target="_blank"} (CLF16OV)
- source | FRED (Federal Reserve Bank of St. Louis), [Employment Level](https://fred.stlouisfed.org/series/CE16OV){:target="_blank"} (CE16OV)
- source | FRED (Federal Reserve Bank of St. Louis), [Unemployment Level](https://fred.stlouisfed.org/series/UNEMPLOY){:target="_blank"} (UNEMPLOY)
- source | FRED (Federal Reserve Bank of St. Louis), [Not in Labor Force](https://fred.stlouisfed.org/series/LNS15000000){:target="_blank"} (LNS15000000)
- source | U.S. Bureau of Labor Statistics, [Labor force status, seasonally adjusted](https://www.bls.gov/cps/){:target="_blank"} (LNS11000000, LNS12000000, LNS13000000, LNS15000000)

**Args:**

- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The levels in thousands of persons, a column per level ("Labour Force",
"Employed", "Unemployed", "Not in Labour Force"), indexed by month.

**Notes:**

- Without a FRED API key the data comes from the Bureau of Labor Statistics' API, which gives the same
figures but only for about the last three years. The full history, from 1948, comes from FRED when a FRED
API key is set on the Economics class.
- The difference from month to month is transform="diff".

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2025-01-01',
    fred_api_key='FRED_API_KEY',
    end_date="2025-12-31",
)

economics.get_household_survey()
```

Which returns:

|         |   Labour Force |   Employed |   Unemployed |   Not in Labour Force |
|:--------|---------------:|-----------:|-------------:|----------------------:|
| 2025-01 |         170696 |     163831 |         6865 |                101989 |
| 2025-02 |         170441 |     163338 |         7104 |                102405 |
| 2025-03 |         170641 |     163509 |         7132 |                102382 |
| 2025-04 |         171054 |     163898 |         7155 |                102143 |
| 2025-05 |         170492 |     163244 |         7248 |                102893 |
| 2025-06 |         170380 |     163327 |         7054 |                103205 |
| 2025-07 |         170412 |     163140 |         7272 |                103373 |
| 2025-08 |         170750 |     163370 |         7380 |                103251 |
| 2025-09 |         171261 |     163656 |         7605 |                102964 |
| 2025-10 |                |            |              |                       |
| 2025-11 |         171541 |     163760 |         7781 |                103092 |
| 2025-12 |         171495 |     163992 |         7503 |                103321 |

---

## get_initial_jobless_claims
Get the weekly initial claims for unemployment insurance of the United States from the Department of Labor: how many people newly file for unemployment benefits.

Initial jobless claims count the people filing for unemployment insurance in the United States for the first time in a given week. They answer how many workers are losing their jobs right now, the most timely official reading of layoffs.

The Department of Labor compiles them from the state unemployment insurance programmes and publishes them weekly, seasonally adjusted, and FRED republishes them.

Because initial claims are reported weekly, where nonfarm payrolls are monthly, they show a rise in layoffs within weeks. The continued claims of the same report count the people who keep receiving benefits.

The formula for the monthly claims is as follows, with $$\text{Claims}_{w}$$ the claims of week w of the N weeks ending in the month:

$$
\text{Average Monthly Claims} = \frac{\sum_{w=1}^{N} \text{Claims}_{w}}{N}
$$

$$
\text{Highest Monthly Claims} = \max\left(\text{Claims}_{w}\right)
$$

The average is the default.

A sustained rise in claims signals that layoffs are spreading, while low and stable claims point to a labour market where few people lose their jobs. Initial claims measure inflows into unemployment and continued claims how long people stay there, so the two together show whether job losers find new work quickly. Claims compare best with their own recent level and their four-week average, which the Department of Labor reports to smooth single weeks.

**Also known as:** initial claims, new unemployment claims, jobless claims, monthly average of initial claims.

**References:**

- paper | [U.S. Department of Labor, Unemployment Insurance Weekly Claims Data](https://oui.doleta.gov/unemploy/claims.asp){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [Initial Claims](https://fred.stlouisfed.org/series/ICSA){:target="_blank"} (ICSA)
- source | U.S. Department of Labor, [Unemployment Insurance Weekly Claims, initial claims](https://oui.doleta.gov/unemploy/wkclaims/report.asp){:target="_blank"} (ETA 539)

**Args:**

- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "weekly" (weekly data), "monthly"
(monthly data), "quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is
weekly, or quarterly when the Economics class was initialized with quarterly=True.
- <u>aggregation (str, optional):</u> How the weeks are combined into a month, quarter or year. Options
are: "mean" (the average of its weeks), "max" (the highest week), "min" (the lowest week),
"last" (the last week). Not used with weekly data. Defaults to
"mean".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A single-column ("United States") DataFrame of initial jobless
claims, seasonally adjusted: weekly, indexed by the Saturday each week ends, or
per month, quarter or year.

**Notes:**

- A week belongs to the month, quarter or year its Saturday falls in, as FRED aggregates the weekly series, so
a month has four or five weeks. A period is only returned once all of its weeks are published, so the month
that is still running is left out rather than shown as the average of its first weeks.
- The rolling, trailing, growth and lag options work on the combined series, so the growth over a lag of 12 on
monthly data gives the change on the same month a year earlier.
- Without a FRED API key the data comes from the Department of Labor's weekly claims report directly, which
gives the same figures, although FRED adds the latest weeks before the report includes them. When a FRED API
key is set on the Economics class, it comes from FRED.
- Weekly figures are noisy: holidays, storms, the summer retooling of car plants and the seasonal factors
themselves move single weeks, and the seasonal adjustment struggles when claims change as abruptly as in 2020.
Claims cover only people eligible and willing to file: the self-employed, those who quit and new entrants to
the labour force are not in them, and eligibility rules and the ease of filing differ by state and change over
time, so the level compares poorly across decades. Fraudulent and duplicate claims can inflate the count, and
the latest week is revised the week after.
- Close relatives are the continuing jobless claims, the insured unemployment rate, the nonfarm payrolls, the
unemployment rate, the Sahm rule and the recession indicator.
- Each week of the initial claims is dated by the Saturday it ends, the week the claims were filed. On monthly,
quarterly or yearly data the weeks are combined into that period: by default their average, as FRED converts its
weekly series, or the highest, lowest or last week of the period.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2020-01-01',
    end_date="2025-12-31",
)

economics.get_initial_jobless_claims()
```

Which returns:

| Date       |   United States |
|:-----------|----------------:|
| 2025-11-29 |          216000 |
| 2025-12-06 |          235000 |
| 2025-12-13 |          224000 |
| 2025-12-20 |          215000 |
| 2025-12-27 |          203000 |

---

## get_continuing_jobless_claims
Get the weekly continued claims (insured unemployment) of the United States from the Department of Labor: how many people keep receiving unemployment benefits.

Continued claims count the people in the United States who already receive unemployment insurance and claim it for another week: the stock of insured unemployed, where initial claims (see the initial jobless claims) are the inflow.

The Department of Labor publishes continued claims weekly, and FRED republishes them.

The formula is as follows, with $$\text{Claims}_{w}$$ the continued claims of week w of the N weeks ending in the month:

$$
\text{Average Monthly Claims} = \frac{\sum_{w=1}^{N} \text{Claims}_{w}}{N}
$$

$$
\text{Highest Monthly Claims} = \max\left(\text{Claims}_{w}\right)
$$

The average is the default.

Rising continued claims with steady initial claims means that people who lose their jobs take longer to find new ones, since the level is a stock of insured unemployed and not a flow of new claims. Line each value up with the initial claims by the week of unemployment it covers rather than by the release date.

The highest monthly claims are the largest weekly figure in the period, which catches a spike that the average smooths out, so read it beside the average when claims move in a short burst.

**Also known as:** continuing claims, continued claims, insured unemployment, ongoing jobless claims.

**References:**

- source | FRED (Federal Reserve Bank of St. Louis), [Continued Claims (Insured Unemployment)](https://fred.stlouisfed.org/series/CCSA){:target="_blank"} (CCSA)
- source | U.S. Department of Labor, [Unemployment Insurance Weekly Claims, continued claims](https://oui.doleta.gov/unemploy/wkclaims/report.asp){:target="_blank"} (ETA 539)

**Args:**

- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "weekly" (weekly data), "monthly"
(monthly data), "quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is
weekly, or quarterly when the Economics class was initialized with quarterly=True.
- <u>aggregation (str, optional):</u> How the weeks are combined into a month, quarter or year. Options
are: "mean" (the average of its weeks), "max" (the highest week), "min" (the lowest week),
"last" (the last week). Not used with weekly data. Defaults to
"mean".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A single-column ("United States") DataFrame of continued jobless
claims, seasonally adjusted: weekly, indexed by the Saturday ending the week of
unemployment, or per month, quarter or year.

**Notes:**

- A week belongs to the month, quarter or year its Saturday falls in, and a period is only returned once all
of its weeks are published. The rolling, trailing, growth and lag options work on the combined series.
- Without a FRED API key the data comes from the Department of Labor's weekly claims report directly, which
gives the same figures, although FRED adds the latest weeks before the report includes them. When a FRED API
key is set on the Economics class, it comes from FRED.
- Each week of the continued claims is dated by the Saturday ending the week of unemployment the claims count, as
FRED dates CCSA and the Department of Labor's weekly claims report does. That week lies a week before the week
the claims are filed, so the weekly news release reports the continued claims a week behind the initial claims:
a release with the initial claims of the week ending November 14 gives the continued claims of the week ending
November 7. On monthly, quarterly or yearly data the weeks are combined into that period as for the initial
claims: by default their average, or the highest, lowest or last week.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2020-01-01',
    end_date="2025-12-31",
)

economics.get_continuing_jobless_claims(period="monthly")
```

Which returns:

| Date    |   United States |
|:--------|----------------:|
| 2025-08 |         1941000 |
| 2025-09 |         1922750 |
| 2025-10 |         1947500 |
| 2025-11 |         1932800 |
| 2025-12 |         1889250 |

---

## get_insured_unemployment_rate
Get the weekly insured unemployment rate of the United States from the Department of Labor: the continued claims as a share of the employment covered by unemployment insurance.

The insured unemployment rate is the continued claims (see the continuing jobless claims) as a share of the employment covered by unemployment insurance in the United States. It is narrower than the unemployment rate (see the unemployment rate), as it only counts the unemployed who receive state unemployment insurance, but it is published weekly. It is the trigger of the Extended Benefits program, which starts paying in a state once the state's insured unemployment rate is high enough.

The formula is as follows:

$$
\text{Insured Unemployment Rate} = \frac{\text{Continued Claims}}{\text{Covered Employment}}
$$

The Department of Labor publishes the rate weekly from 1971, in percent with one decimal, and FRED republishes it. As a decimal (0.012 for 1.2%) it moves in steps of 0.001. Covered employment is updated once a quarter.

Each week is dated like the continued claims, by the Saturday ending the week of unemployment, as FRED dates IURSA. On monthly, quarterly or yearly data the weeks are combined into that period as for the initial claims: by default their average, or the highest, lowest or last week.

The rate is narrower than the unemployment rate because it counts only people receiving state benefits, so a rise shows more people claiming benefits and not all unemployment. Compare it with the unemployment rate for the wider picture.

**Also known as:** IUR, insured unemployment rate, covered unemployment rate.

**References:**

- source | FRED (Federal Reserve Bank of St. Louis), [Insured Unemployment Rate](https://fred.stlouisfed.org/series/IURSA){:target="_blank"} (IURSA)
- source | U.S. Department of Labor, [Unemployment Insurance Weekly Claims, insured unemployment rate](https://oui.doleta.gov/unemploy/wkclaims/report.asp){:target="_blank"} (ETA 539)

**Args:**

- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "weekly" (weekly data), "monthly"
(monthly data), "quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is
weekly, or quarterly when the Economics class was initialized with quarterly=True.
- <u>aggregation (str, optional):</u> How the weeks are combined into a month, quarter or year. Options
are: "mean" (the average of its weeks), "max" (the highest week), "min" (the lowest week),
"last" (the last week). Not used with weekly data. Defaults to
"mean".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A single-column ("United States") DataFrame of the insured
unemployment rate as a decimal, seasonally adjusted: weekly, indexed by the
Saturday ending the week of unemployment, or per month, quarter or year.

**Notes:**

- Without a FRED API key the data comes from the Department of Labor's weekly claims report directly, which
gives the same figures, although FRED adds the latest weeks before the report includes them. When a FRED API
key is set on the Economics class, it comes from FRED.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2020-01-01',
    end_date="2025-12-31",
)

economics.get_insured_unemployment_rate()
```

Which returns:

| Date       |   United States |
|:-----------|----------------:|
| 2025-11-29 |           0.012 |
| 2025-12-06 |           0.012 |
| 2025-12-13 |           0.012 |
| 2025-12-20 |           0.012 |
| 2025-12-27 |           0.012 |

---

## get_life_table
Get the life tables Eurostat compiles yearly for the countries of the European Economic Area: the mortality of a population by single year of age from 0 to 95.

A life table describes the mortality of a population by single year of age. It is the basis of every pension, life insurance and annuity calculation, and of the mortality and longevity assumptions in scenario models. Eurostat compiles life tables yearly for the countries of the European Economic Area, from age 0 to 95, where the last age group is 95 and over, starting in 1960 for most countries.

The measures are the probability of dying within the year (qx), the probability of surviving it (px), the age-specific death rate (mx), the number of survivors out of 100,000 births (lx), the number dying (dx), the person-years lived within the year (Lx) and above the age (Tx), and the life expectancy at the age (ex). Probabilities and rates are fractions; the others are counts or years.

For countries outside Europe the UN World Population Prospects publish life tables for every country (bulk files at population.un.org/wpp), and the Human Mortality Database long national histories (with free registration).

The drop in survivors from one age to the next is the number dying at that age, so the steps in lx show where deaths concentrate, and life expectancy at birth is ex at age 0. Probabilities and rates are fractions while survivors and years are counts, so check the measure before comparing levels across tables.

**Also known as:** mortality table, qx table, survival table, actuarial table.

**References:**

- source | Eurostat, [Life table by age and sex](https://ec.europa.eu/eurostat/databrowser/view/demo_mlifetable/default/table){:target="_blank"} (`demo_mlifetable`)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include, e.g.
'Germany' or ['Germany', 'France']. Defaults to None, which retrieves every country.
- <u>measure (str, optional):</u> The life table measure. Options are: "death_probability" (qx),
"survival_probability" (px), "death_rate" (mx), "survivors" (lx), "deaths" (dx),
"person_years" (Lx), "total_person_years" (Tx), "life_expectancy" (ex). Defaults to
"death_probability".
- <u>sex (str, optional):</u> The sex of the population. Options are: "total" (everyone), "male"
(men), "female" (women). Defaults to "total".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The measure, indexed by year with a column per country and age.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2020-01-01', end_date="2025-12-31")

life_table = economics.get_life_table(countries='Germany', sex='male')

life_table['Germany'][[0, 30, 65, 80, 95]]
```

Which returns:

|      |      0 |     30 |     65 |     80 |   95 |
|:-----|-------:|-------:|-------:|-------:|-----:|
| 2020 | 0.0032 | 0.0005 | 0.0156 | 0.0575 |    1 |
| 2021 | 0.0033 | 0.0006 | 0.0163 | 0.0559 |    1 |
| 2022 | 0.0032 | 0.0005 | 0.016  | 0.0596 |    1 |
| 2023 | 0.0033 | 0.0006 | 0.0153 | 0.0571 |    1 |
| 2024 | 0.0035 | 0.0005 | 0.0151 | 0.0566 |    1 |

---

## get_gross_domestic_product
Get the Gross Domestic Product (GDP) of a variety of countries: the total value of the goods and services an economy produces in a year.

The Gross Domestic Product (GDP) is the total value of the goods and services an economy produces in a year, the broadest measure of its size and of national income.

The Global Macro Database (GMDB) publishes the total GDP in millions of national currency, nominal or adjusted for inflation (real), and in US dollars. The OECD publishes GDP per capita instead: the total divided by the population of the country, in current-price US dollars per person converted with Purchasing Power Parities (PPPs), which makes the level comparable across countries. Both are annual. The inflation-adjusted and US dollar figures are only available from the GMDB, so they always come from it.

GDP comes as levels; its growth on the year before, or over more periods with a longer lag, shows how fast the economy grows.

**Also known as:** GDP, gross domestic product, national output, real GDP.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- source | Global Macro Database, [Nominal and real GDP](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (nGDP, rGDP, nGDP_USD, rGDP_USD)
- source | OECD, [Annual GDP per head, US dollars, current PPPs](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_NAMAIN10%40DF_TABLE1_EXPENDITURE_HCPC&df[ag]=OECD.SDD.NAD){:target="_blank"} (DSD_NAMAIN10@DF_TABLE1_EXPENDITURE_HCPC, B1GQ_POP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>inflation_adjusted (bool, optional):</u> Whether to return the inflation adjusted data. Defaults to False.
- <u>gmdb_source (bool &#124; None, optional):</u> Whether to retrieve the data from the GMDB. Defaults to None, which falls back to the gmdb_source set on the Economics class (True by default).
- <u>usd (bool, optional):</u> Whether to return the values in millions of US dollars, converted by the Global Macro Database, instead of millions of national currency, which makes levels comparable across countries. With inflation_adjusted=True, real GDP in millions of US dollars at constant 2015 prices, converted at the 2015 market exchange rate (not at purchasing power parities), so its growth equals the growth of real GDP in the national currency. Always from the GMDB. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Gross Domestic Product

**Notes:**

- By default the data comes from the GMDB; the OECD can be chosen as the source instead.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_gross_domestic_product(inflation_adjusted=True, countries=['Netherlands', 'Germany', 'China'])
```

Which returns:

|      |   Netherlands |     Germany |       China |
|:-----|--------------:|------------:|------------:|
| 2015 |        699213 | 3.08436e+06 | 7.02512e+07 |
| 2016 |        716132 | 3.15026e+06 | 7.50097e+07 |
| 2017 |        736049 | 3.24792e+06 | 8.01788e+07 |
| 2018 |        752633 | 3.28523e+06 | 8.55972e+07 |
| 2019 |        769904 | 3.31842e+06 | 9.07907e+07 |
| 2020 |        740429 | 3.16955e+06 | 9.29147e+07 |
| 2021 |        786377 | 3.29206e+06 | 1.00878e+08 |
| 2022 |        825789 | 3.35415e+06 | 1.04039e+08 |
| 2023 |        820955 | 3.33152e+06 | 1.09674e+08 |
| 2024 |        829705 | 3.3158e+06  | 1.15158e+08 |
| 2025 |        844596 | 3.32724e+06 | 1.20916e+08 |

---

## get_gross_domestic_product_growth
Get the quarterly growth of real Gross Domestic Product (GDP) of a variety of countries: how fast each economy grows.

The growth of real Gross Domestic Product (GDP) is the measure of how fast an economy grows: the change in the volume of everything produced, adjusted for inflation, seasonal patterns and the number of working days. Two consecutive quarters of negative growth is a rule of thumb for a recession that the NBER does not use for its recession dates (see the recession indicator).

The growth is measured on the previous quarter (quarter on quarter), as Eurostat and the Office for National Statistics report it, or against the same quarter a year earlier. It is not annualized, so a US figure is about a quarter of the annualized rate the Bureau of Economic Analysis headlines.

The formula is as follows:

$$
\text{GDP Growth} = \frac{\text{Real GDP}}{\text{Real GDP}_{t-1}} - 1
$$

Where Real GDP is the seasonally and calendar adjusted GDP in chain-linked volumes and Real GDP(t-1) that of the quarter before. The growth is a decimal fraction (0.006 for 0.6%). The year-on-year growth compares a quarter with the same quarter a year earlier, four quarters back, in place of the quarter before.

**Also known as:** GDP growth, real GDP growth, economic growth, quarter-on-quarter growth.

**References:**

- paper | National Bureau of Economic Research, Business Cycle Dating Procedure: Frequently Asked Questions: [https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions){:target="_blank"}
- source | Eurostat, [GDP and main components, quarterly, chain linked volumes](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table){:target="_blank"} (`namq_10_gdp`, B1GQ)
- source | Office for National Statistics, [GDP quarter on quarter growth, chained volume measures](https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/ihyq/qna){:target="_blank"} (IHYQ)
- source | Office for National Statistics, [GDP year on year growth, chained volume measures](https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/ihyr/qna){:target="_blank"} (IHYR)
- source | OECD, [Quarterly GDP growth, expenditure approach](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_NAMAIN1%40DF_QNA_EXPENDITURE_GROWTH_OECD&df[ag]=OECD.SDD.NAD){:target="_blank"} (DSD_NAMAIN1@DF_QNA_EXPENDITURE_GROWTH_OECD, B1GQ)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>year_over_year (bool, optional):</u> Whether to return the change on the same quarter a
year earlier instead of on the previous quarter. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the quarterly growth of real GDP per country.

**Notes:**

- The growth is the source's own figure, published in percent and divided by 100 here.
- For the GDP growth, every country comes from its most current source: Eurostat for the euro area and the
countries it covers (including the preliminary flash estimate for the euro area, about thirty days after the
quarter ends), the Office for National Statistics for the United Kingdom and the OECD Quarterly National
Accounts for every other country, including the United States and Japan.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-01-01', end_date='2026-09-30')

economics.get_gross_domestic_product_growth(
    countries=['Euro Area', 'Germany', 'United Kingdom', 'United States', 'Japan']
)
```

Which returns:

|        |   Euro Area |   Germany |   United Kingdom |   United States |   Japan |
|:-------|------------:|----------:|-----------------:|----------------:|--------:|
| 2025Q1 |       0.005 |     0.001 |            0.006 |          0.0004 |  0.005  |
| 2025Q2 |       0     |     0     |            0     |          0.0099 |  0.0012 |
| 2025Q3 |       0.003 |     0     |            0.002 |          0.0096 | -0.0037 |
| 2025Q4 |       0.002 |     0.003 |            0     |          0.0005 |  0.0026 |
| 2026Q1 |       0     |     0.004 |            0.006 |          0.0062 |  0.0048 |
| 2026Q2 |       0.006 |     0.003 |            0.005 |          0.0055 |  0.0036 |

---

## get_gross_domestic_product_deflator
Get the GDP deflator of a variety of countries from the Global Macro Database (GMDB): the price level of everything an economy produces, against a base year.

The GDP deflator is the price level of everything an economy produces, against a base year. It answers how much of the growth in nominal GDP is higher prices rather than more output, and it is the broadest measure of inflation in the domestic economy.

The formula for the GDP deflator is as follows:

$$
\text{GDP Deflator} = \frac{\text{Nominal GDP}}{\text{Real GDP}} \cdot 100
$$

Where nominal GDP is the value of output at current prices and real GDP its value at the prices of the base year, as the System of National Accounts 2008 defines them, so the deflator is implied by the two rather than collected from a basket of prices.

The Global Macro Database (GMDB) publishes the deflator as an annual index with 2015 = 100 for every country.

The deflator covers everything produced in the economy, including investment goods and government services, and leaves out imports, whereas the Consumer Price Index follows a fixed basket of what households buy, imports included. A gap between its yearly change and CPI inflation can therefore come from import prices or the terms of trade, as during an energy shock. Its yearly change is the inflation rate of domestic output; an oil exporter's deflator rises when oil prices rise, while an oil importer's CPI rises and its deflator does not. The index compares with its own history and with the consumer price index; its level against another country's says nothing, as both are set to 100 in 2015.

**Also known as:** GDP deflator, implicit price deflator.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [GDP deflator](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (deflator)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Gross Domestic Product Deflator

**Notes:**

- The deflator's weights follow what the economy produces each year rather than a fixed basket, so it adapts to
new products but mixes price changes with shifts in the composition of output. Government services have no
market price, so their output is often measured by their inputs, which ties that part of the deflator to
public sector wages. Quality change, especially in computers and software, is hard to separate from price
change. The deflator is revised with every revision of nominal or real GDP, and rebasing the national accounts
to a new base year changes its history.
- Close relatives are the consumer price index, the inflation rate, the producer price index, the terms of trade
and the GDP in nominal and inflation-adjusted terms.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_gross_domestic_product_deflator(countries=['United States', 'Canada', 'Russia'])
```

Which returns:

|      |   United States |   Canada |   Russia |
|:-----|----------------:|---------:|---------:|
| 2015 |         100     |  100     |  100     |
| 2016 |         100.95  |  100.717 |  102.844 |
| 2017 |         102.758 |  103.306 |  108.345 |
| 2018 |         105.112 |  105.012 |  119.179 |
| 2019 |         106.847 |  106.636 |  123.068 |
| 2020 |         108.284 |  107.778 |  124.173 |
| 2021 |         113.225 |  116.168 |  146.784 |
| 2022 |         121.278 |  125.325 |  173.542 |
| 2023 |         125.766 |  127.261 |  185.098 |
| 2024 |         128.887 |  130.738 |  204.816 |
| 2025 |         132.537 |  134.076 |  214.754 |

---

## get_real_gross_domestic_product_per_capita
Get the real GDP per capita of a variety of countries from the Global Macro Database (GMDB): the inflation-adjusted output per person, a measure of living standards.

Real GDP per capita is the inflation-adjusted output per person, a measure of living standards. It answers how much an economy produces for each of its residents, and its growth how quickly the average standard of living rises once population growth is taken out.

The formula for real GDP per capita is as follows:

$$
\text{Real GDP per Capita} = \frac{\text{Real Gross Domestic Product}}{\text{Population}}
$$

Where real GDP is the value of the economy's output at constant prices, as the System of National Accounts 2008 defines it, and population the number of residents.

The Global Macro Database (GMDB) publishes the series yearly in national currency at constant prices or, as the GMDB converts it, in US dollars.

The growth of real GDP per capita is roughly real GDP growth minus population growth, so a country whose economy grows 2% a year with a population growing 2% a year does not grow richer per person. Over long periods it tracks productivity, the main source of rising living standards. Within a country it compares across years; across countries the levels compare only when converted into one currency, and market exchange rates leave out that goods and services are cheaper in poorer countries. Purchasing power parities correct for those price differences, as the Penn World Table of Feenstra, Inklaar and Timmer (2015) does, and give a better comparison of living standards than market exchange rates.

**Also known as:** real GDP per capita, real income per capita, standard of living.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | Feenstra, R. C., Inklaar, R. and Timmer, M. P. (2015). "The Next Generation of the Penn World Table." American Economic Review, 105(10), 3150-3182.
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Real GDP per capita](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (rGDP_pc, rGDP_pc_USD)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>usd (bool, optional):</u> Whether to return the values in US dollars per person, converted by the Global Macro Database, instead of national currency per person, which makes levels comparable across countries. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Real Gross Domestic Product per Capita

**Notes:**

- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- The real GDP per capita figures are the Global Macro Database's own per-capita series rather than GDP divided by
population here, which avoids subtle mismatches that can arise from differences in population coverage or timing
between the two underlying series.
- Real GDP per capita is an average: it says nothing about how output is shared, so it can rise while most
households see no gain. It counts output produced in the country, not income received by its residents: where
multinationals book large profits, or many workers commute from abroad, GDP per capita overstates what residents
earn, and gross national income per capita fits better. Population estimates are revised after each census, and
the constant-price base and chain-linking of the national accounts change with benchmark revisions.
- Close relatives are the GDP, the GDP growth, the labour productivity, the income inequality, the population
statistics and the output gap.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_real_gross_domestic_product_per_capita(countries=['Netherlands', 'Germany', 'China'])
```

Which returns:

|      |   Netherlands |   Germany |   China |
|:-----|--------------:|----------:|--------:|
| 2015 |       41275.9 |   37916.3 | 50786.7 |
| 2016 |       42051.2 |   38480.1 | 53873.9 |
| 2017 |       42965.9 |   39590.4 | 57266.1 |
| 2018 |       43676.5 |   39987.4 | 60905.5 |
| 2019 |       44387.7 |   40368.7 | 64386.9 |
| 2020 |       42450.9 |   38593.8 | 65798   |
| 2021 |       44851.3 |   40149.7 | 71412.9 |
| 2022 |       46652.1 |   40642.1 | 73695.2 |
| 2023 |       45922.4 |   40000.8 | 77801.2 |
| 2024 |       46110.1 |   39702.4 | 81884.3 |
| 2025 |       46646.5 |   39835.9 | 86171.3 |

---

## get_output_gap
Get the output gap of a variety of countries from the OECD Economic Outlook: how far actual GDP lies above or below its potential, as a percentage of potential GDP.

The output gap is how far actual GDP lies above or below its potential, as a share of potential GDP. Potential GDP is the level of output an economy can sustain over the long term without generating excess inflationary or disinflationary pressure, based on the full, non-inflationary use of its productive resources (labour, capital and technology).

The formula is as follows, with both GDP measures in real terms:

$$
\text{Output Gap} = \frac{\text{Actual GDP} - \text{Potential GDP}}{\text{Potential GDP}}
$$

A positive output gap means the economy is running above its long-run potential (a "boom", typically with rising inflationary pressure), a negative one that it is running below potential ("slack", typically with rising unemployment and disinflationary pressure). The output gap therefore complements indicators such as the inflation rate and the unemployment rate as a measure of where an economy sits within the business cycle.

The OECD estimates it in its Economic Outlook, a set of annual projections and estimates, so it is yearly only. The gap is a decimal fraction of potential GDP (-0.0422) where the OECD publishes a percentage (-4.2231), like every other rate and ratio of the Economics class.

**Also known as:** business cycle gap, GDP gap.

**References:**

- paper | [OECD, Output gaps](https://www.oecd.org/en/data/indicators/output-gaps.html){:target="_blank"}
- paper | Orphanides, A. and van Norden, S. (2002). "The Unreliability of Output-Gap Estimates in Real Time." The Review of Economics and Statistics, 84(4), 569-583.
- source | OECD, [Economic Outlook, output gap of the total economy](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_EO%40DF_EO&df[ag]=OECD.ECO.MAD){:target="_blank"} (DSD_EO@DF_EO, GAP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Output Gap as a decimal fraction of
potential GDP.

**Notes:**

- The output gap is the OECD's own estimate (the source's figure, divided by 100 here). Multiply by 100 to
recover the published figure. A small gap loses resolution at the default rounding of 4 decimals, so round
to more decimals when the sub-basis-point detail matters.
- Potential output cannot be observed, so the output gap is an estimate, and the estimate for a given year is
often revised substantially as later data comes in: the gap estimated at the time can differ by a percentage
point or more from the one published years later. Treat recent values as provisional and compare the gap with
other measures of slack, such as unemployment or capacity utilisation.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2018-01-01', end_date='2022-01-01')

economics.get_output_gap(countries=['United States', 'Germany', 'Japan'])
```

Which returns:

|      |   United States |   Germany |   Japan |
|:-----|----------------:|----------:|--------:|
| 2018 |          0.0002 |    0.019  |  0.0194 |
| 2019 |          0.0015 |    0.0201 |  0.0072 |
| 2020 |         -0.0422 |   -0.0315 | -0.0422 |
| 2021 |         -0.0073 |   -0.0005 | -0.0137 |
| 2022 |         -0.0066 |    0.0108 | -0.0049 |

---

## get_total_consumption
Get the total consumption of a variety of countries from the Global Macro Database (GMDB): what households, the non-profit institutions serving them and the government spend on goods and services.

Total consumption is what households, the non-profit institutions serving them and the government spend on goods and services. It is the largest component of demand in most economies, so it answers how much of the economy's output is used up now rather than invested or sold abroad.

The System of National Accounts 2008 calls it final consumption expenditure. The government part is the value of the services the government provides, such as education, health care, defence and public administration, measured at what they cost to produce (mostly wages and purchases), not the transfers it pays such as pensions and benefits. The household and the government part are also available on their own.

The Global Macro Database (GMDB) publishes consumption yearly, in millions of national currency or, as the GMDB converts it, in millions of US dollars. Adjusted for inflation, the level is in 2015 prices: the nominal level divided by the GDP deflator. There is no inflation-adjusted series in US dollars.

Household consumption moves with income, wealth, confidence and interest rates and is steadier than investment, while government consumption follows budget decisions and often grows while household spending weakens. Growth in the inflation-adjusted series shows how much more is consumed; nominal growth adds inflation. Consumption compares best with its own history and with the size of the economy (the total consumption to GDP ratio).

**Also known as:** final consumption expenditure, household consumption, private consumption, government consumption.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Total, household and government consumption, GDP deflator](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (cons, hcons, gcons, cons_USD, deflator)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>inflation_adjusted (bool, optional):</u> Whether to return the inflation adjusted data. Defaults to False.
- <u>component (str, optional):</u> The part of final consumption expenditure. Options are: "total" (all
final consumption expenditure), "household" (households and the non-profit institutions serving
them), "government" (the government). Defaults to "total".
- <u>usd (bool, optional):</u> Whether to return the values in millions of US dollars, converted by the Global Macro Database, instead of millions of national currency. Cannot be combined with inflation_adjusted. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Total Consumption

**Notes:**

- The inflation adjustment uses the GDP deflator, the price of everything produced in the country, rather than
the price of what is consumed, which includes imports: when energy or other import prices rise, real
consumption here is overstated against a consumption deflator such as the one national statistics offices use.
How health and education are financed decides whether their cost shows up as household or government
consumption, so the split differs across countries with public and private systems while the total compares
better. Imputed rent adds a large estimated item that no one pays in cash, and the household figures are
revised as more complete data arrive.
- Close relatives are the total consumption to GDP ratio, the household savings rate, the real personal income,
the consumer confidence index, the retail sales and the GDP deflator.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- In total consumption, the household part covers the goods and services households buy, including the rent that
owner-occupiers are deemed to pay themselves (imputed rent).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2018-01-01', end_date="2025-12-31")

total_consumption = economics.get_total_consumption()

total_consumption.loc[:, ['Netherlands', 'France', 'Poland']]
```

Which returns:

|      |   Netherlands |      France |      Poland |
|:-----|--------------:|------------:|------------:|
| 2018 |        543044 | 1.84623e+06 | 1.64263e+06 |
| 2019 |        566526 | 1.88924e+06 | 1.75019e+06 |
| 2020 |        558421 | 1.82884e+06 | 1.78274e+06 |
| 2021 |        606447 | 1.94983e+06 | 1.99473e+06 |
| 2022 |        679151 | 2.08811e+06 | 2.36421e+06 |
| 2023 |        734728 | 2.22836e+06 | 2.61398e+06 |
| 2024 |        776762 | 2.30127e+06 | 2.85179e+06 |
| 2025 |        813178 | 2.33891e+06 | 3.08623e+06 |

---

## get_total_consumption_to_gdp_ratio
Get the total consumption to GDP ratio of a variety of countries from the Global Macro Database (GMDB): the share of the economy that is consumed.

The total consumption to GDP ratio is the share of the economy that is consumed: what households, the non-profit institutions serving them and the government spend on goods and services, against nominal GDP. The household and the government part are also available on their own. It answers how much of what an economy produces is used up now rather than invested or sold abroad.

The formula for the total consumption to GDP ratio is as follows:

$$
\text{Consumption to GDP Ratio} = \frac{\text{Final Consumption Expenditure}}{\text{Nominal GDP}}
$$

Where final consumption expenditure is household consumption (including the rent owner-occupiers are deemed to pay themselves) plus the consumption of non-profit institutions serving households and of the government (the cost of the services it provides, not the transfers it pays), and nominal GDP is the value of the economy's output at current prices, both as the System of National Accounts 2008 defines them.

The Global Macro Database (GMDB) publishes the ratio yearly in percent; it is returned as a decimal fraction (0.8100 for 81.00% of GDP).

Since GDP is consumption plus investment plus net exports, a high consumption share means a low share of investment, a trade deficit or both, and a low share the opposite: economies that save and invest much of their output, or run large trade surpluses, show low consumption shares. A rising ratio shows that spending grows faster than output, often financed by lower saving or by borrowing. The ratio compares best with the country's own history and with economies at a similar income level.

**Also known as:** consumption share of GDP.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Total, household and government consumption to GDP](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (cons_GDP, hcons_GDP, gcons_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>component (str, optional):</u> The part of final consumption expenditure. Options are: "total" (all
final consumption expenditure), "household" (households and the non-profit institutions serving
them), "government" (the government). Defaults to "total".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Total Consumption to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here. The
consumption is the total, household or government part selected (the total by default).
- The split between household and government consumption depends on how health care and education are financed:
where the government pays, their cost counts as government consumption, where households pay, as household
consumption. For cross-country comparisons of the household share, the System of National Accounts 2008 offers
actual individual consumption, which adds the services the government provides to individuals; this series
does not. Both terms are nominal, so a rise in consumer prices relative to the prices of investment and
exports raises the ratio without any change in volumes, and imputed rent adds a large estimated item to the
numerator.
- Close relatives are the total consumption, the investment to GDP ratio, the exports to GDP ratio, the
household savings rate and the government expenditure to GDP ratio.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2018-01-01', end_date="2025-12-31")

total_consumption_to_gdp_ratio = economics.get_total_consumption_to_gdp_ratio()

total_consumption_to_gdp_ratio.loc[:, ['Netherlands', 'France', 'Poland']]
```

Which returns:

|      |   Netherlands |   France |   Poland |
|:-----|--------------:|---------:|---------:|
| 2018 |        0.6896 |   0.7833 |   0.7655 |
| 2019 |        0.6828 |   0.7757 |   0.7572 |
| 2020 |        0.6838 |   0.7892 |   0.755  |
| 2021 |        0.6805 |   0.7784 |   0.7496 |
| 2022 |        0.6836 |   0.7871 |   0.7637 |
| 2023 |        0.6997 |   0.7873 |   0.7662 |
| 2024 |        0.6927 |   0.7878 |   0.7793 |
| 2025 |        0.6895 |   0.7838 |   0.7901 |

---

## get_investment
Get the investment of a variety of countries from the Global Macro Database (GMDB): gross capital formation, what is spent on fixed assets plus the change in inventories.

Investment, or gross capital formation, is what an economy spends on fixed assets plus the change in its inventories. It answers how much of today's output is set aside to produce more in the future, and it is the part of demand that swings most with business expectations and interest rates.

The System of National Accounts 2008 defines gross capital formation as gross fixed capital formation (machinery, equipment, buildings, dwellings and intellectual property products such as software and research and development), plus changes in inventories, plus net acquisitions of valuables such as precious metals and works of art. It covers businesses, governments and households, whose purchases of new dwellings count as investment.

The Global Macro Database (GMDB) publishes investment yearly and nominal, in millions of national currency or, as the GMDB converts them, in millions of US dollars.

Rising investment adds to demand now and to productive capacity later, and falling investment is often the first sign of a downturn in spending, as firms delay projects and households delay buying homes. Investment compares best with its own history, in growth rates, and with the size of the economy (the investment to GDP ratio). Its fixed part shows the decisions to build and equip; the inventory part moves with how quickly goods sell, so in a sudden slowdown inventories pile up and briefly support investment before they are run down.

**Also known as:** total investment, capital formation.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Investment](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (inv, inv_USD)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>usd (bool, optional):</u> Whether to return the values in millions of US dollars, converted by the Global Macro Database, instead of millions of national currency, which makes levels comparable across countries. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Investment

**Notes:**

- Close relatives are the fixed investment, the investment to GDP ratio, the fixed investment to GDP ratio, the
total consumption, the GDP, the housing starts and the capacity utilization.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- The investment series is gross: it includes the replacement of capital that wears out, so a country can show
sizeable investment while its capital stock barely grows. It is nominal, so its growth mixes volumes with the
prices of capital goods, which can fall when equipment becomes cheaper even as more of it is bought. The System
of National Accounts 2008 counts research and development as investment, where earlier standards treated it as
an expense, which raised measured investment and GDP from the year a country adopted it. Inventory changes are
estimated from incomplete data and revised. Purchases of land and of existing buildings are not investment,
since nothing new is produced.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2014-01-01', end_date="2025-12-31")

investment = economics.get_investment()

investment.loc[:, ['United States', 'Portugal', 'China']]
```

Which returns:

|      |   United States |   Portugal |       China |
|:-----|----------------:|-----------:|------------:|
| 2014 |     3.68031e+06 |    26574.5 | 2.97145e+07 |
| 2015 |     3.91791e+06 |    28591.6 | 3.00218e+07 |
| 2016 |     3.92796e+06 |    29873.8 | 3.20756e+07 |
| 2017 |     4.14909e+06 |    34109.1 | 3.60559e+07 |
| 2018 |     4.45542e+06 |    37975.2 | 4.05422e+07 |
| 2019 |     4.66767e+06 |    40256   | 4.29201e+07 |
| 2020 |     4.58237e+06 |    39037.7 | 4.40568e+07 |
| 2021 |     5.07881e+06 |    45322.5 | 5.01014e+07 |
| 2022 |     5.739e+06   |    52142.2 | 5.22678e+07 |
| 2023 |     5.99898e+06 |    55414.9 | 5.3233e+07  |
| 2024 |     6.30862e+06 |    58942.6 | 5.47878e+07 |
| 2025 |     6.56842e+06 |    64530.2 | 5.47964e+07 |

---

## get_investment_to_gdp_ratio
Get the investment to GDP ratio of a variety of countries from the Global Macro Database (GMDB): the share of the economy that is invested in fixed assets and inventories.

The investment to GDP ratio is the share of the economy that is invested in fixed assets and inventories: gross capital formation against nominal Gross Domestic Product. It answers how much of what an economy produces it sets aside to raise future output, rather than consuming it now or selling it abroad.

The formula for the investment to GDP ratio is as follows:

$$
\text{Investment to GDP Ratio} = \frac{\text{Gross Capital Formation}}{\text{Nominal GDP}}
$$

$$
\text{Gross Capital Formation} = \text{Gross Fixed Capital Formation} + \text{Change in Inventories}
$$

Where gross fixed capital formation is the spending on new machinery, equipment, buildings, dwellings and intellectual property products, the change in inventories the goods produced but not yet sold or used, and nominal GDP the value of the economy's output at current prices, all as the System of National Accounts 2008 defines them (which also counts the usually small net acquisitions of valuables).

The Global Macro Database (GMDB) publishes the ratio yearly in percent; it is returned as a decimal fraction (0.2248 for 22.48% of GDP).

A higher ratio means an economy that devotes more of its output to building capital, which raises its future productive capacity if the investment is well chosen. The ratio compares best with the country's own history and with countries at a similar stage of development, since fast-growing economies building their capital stock invest a larger share than mature ones.

**Also known as:** investment share of GDP, gross capital formation to GDP.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | Feldstein, M. and Horioka, C. (1980). "Domestic Saving and International Capital Flows." The Economic Journal, 90(358), 314-329.
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Investment to GDP](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (inv_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Investment to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here.
- A high ratio is not necessarily a good one: investment financed by credit can go into housing or projects that
later prove unprofitable, and the ratio says nothing about the returns on the capital. The inventory part
swings with the cycle and can lift the ratio in a downturn as unsold goods pile up. Both terms are nominal, so
a fall in the prices of capital goods relative to other prices lowers the ratio without fewer machines being
bought. Counting research and development as investment, as the System of National Accounts 2008 does, raised
the ratio from the year each country adopted it.
- Close relatives are the investment, the fixed investment to GDP ratio, the total consumption to GDP ratio, the
current account balance to GDP ratio and the household savings rate.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- Investment must be financed by domestic saving or by borrowing from abroad, so the ratio minus the national
saving rate equals the current account deficit; Feldstein and Horioka (1980) find that across countries,
investment rates move closely with domestic saving rates.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2019-01-01', end_date="2025-12-31")

investment_to_gdp_ratio = economics.get_investment_to_gdp_ratio()

investment_to_gdp_ratio.loc[:, ['Australia', 'Japan', 'Turkey']]
```

Which returns:

|      |   Australia |   Japan |   Turkey |
|:-----|------------:|--------:|---------:|
| 2019 |      0.2265 |  0.2732 |   0.2751 |
| 2020 |      0.2246 |  0.2689 |   0.3415 |
| 2021 |      0.2333 |  0.2733 |   0.3438 |
| 2022 |      0.2392 |  0.2831 |   0.386  |
| 2023 |      0.2389 |  0.2778 |   0.3459 |
| 2024 |      0.2453 |  0.2766 |   0.3073 |
| 2025 |      0.2455 |  0.2778 |   0.3167 |

---

## get_fixed_investment
Get the fixed investment of a variety of countries from the Global Macro Database (GMDB): gross fixed capital formation, what is spent on machinery, equipment, buildings and dwellings.

Fixed investment, or gross fixed capital formation, is what an economy spends on new machinery, equipment, buildings, dwellings and intellectual property products. It answers how much an economy builds and equips to raise its future output, without the inventory swings that total investment carries.

The System of National Accounts 2008 defines gross fixed capital formation as the acquisitions less disposals of produced fixed assets: assets used in production for more than a year, such as dwellings, other buildings and structures, machinery and equipment, weapons systems, cultivated biological resources such as orchards and intellectual property products such as software, databases and research and development. It covers businesses, governments and households, whose purchases of new dwellings count.

The Global Macro Database (GMDB) publishes fixed investment yearly and nominal, in millions of national currency or, as the GMDB converts them, in millions of US dollars.

Fixed investment follows the business cycle more strongly than consumption: firms invest when they expect demand to grow and financing to be affordable, and households buy new homes when incomes rise and mortgage rates fall. A rise therefore points to confidence in future demand and to capacity that will raise output later; a fall to delayed projects and a weaker outlook. It compares best with its own history, in growth rates, and with the size of the economy (the fixed investment to GDP ratio).

**Also known as:** gross fixed capital formation, capital investment.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Gross fixed capital formation](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (finv, finv_USD)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>usd (bool, optional):</u> Whether to return the values in millions of US dollars, converted by the Global Macro Database, instead of millions of national currency, which makes levels comparable across countries. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Fixed Investment

**Notes:**

- Close relatives are the investment, the fixed investment to GDP ratio, the investment to GDP ratio, the
housing starts, the capacity utilization and the GDP.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- The fixed investment series is gross, so it includes the replacement of capital that wears out and can stay high
while the capital stock barely grows. It is nominal, so its growth mixes volumes with the prices of capital
goods, and cheaper computers lower it even when more are bought. The System of National Accounts 2008 counts
research and development as fixed investment where earlier standards treated it as an expense, a break in long
histories. Purchases of land and of existing buildings, and households' cars and appliances (which count as
consumption), are not fixed investment. One large project, such as an aircraft purchase or a multinational
moving its intellectual property, can move the figure of a small economy.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2020-01-01', end_date="2025-12-31")

fixed_investment = economics.get_fixed_investment()

fixed_investment.loc[:, ['United Kingdom', 'Germany', 'France']]
```

Which returns:

|      |   United Kingdom |   Germany |   France |
|:-----|-----------------:|----------:|---------:|
| 2020 |           387159 |    733569 |   519445 |
| 2021 |           430541 |    775371 |   587672 |
| 2022 |           490449 |    858069 |   622842 |
| 2023 |           520091 |    894583 |   647114 |
| 2024 |           539666 |    887571 |   645687 |
| 2025 |           573803 |    911184 |   658386 |

---

## get_fixed_investment_to_gdp_ratio
Get the fixed investment to GDP ratio of a variety of countries from the Global Macro Database (GMDB): the share of the economy that is invested in fixed assets.

The fixed investment to GDP ratio is the share of the economy that is invested in fixed assets: gross fixed capital formation against nominal Gross Domestic Product. It answers how much of its output an economy spends on new machinery, buildings, dwellings and intellectual property, without the inventory swings of the broader investment to GDP ratio.

The formula for the fixed investment to GDP ratio is as follows:

$$
\text{Fixed Investment to GDP Ratio} = \frac{\text{Gross Fixed Capital Formation}}{\text{Nominal GDP}}
$$

Where gross fixed capital formation is the acquisitions less disposals of produced assets used in production for more than a year, by businesses, governments and households, and nominal GDP is the value of the economy's output at current prices, both as the System of National Accounts 2008 defines them.

The Global Macro Database (GMDB) publishes the ratio yearly in percent; it is returned as a decimal fraction (0.2179 for 21.79% of GDP).

A higher ratio means more of the economy goes into building future capacity. The ratio falls in downturns, as firms delay projects and households postpone buying homes, and rises in booms; a fast-growing economy that is building up its capital stock invests a larger share of its output than a mature one. It compares best with the country's own history and with economies at a similar stage of development. Splitting it by who invests matters: housing, business equipment and public infrastructure raise future output in different ways, and the ratio adds them together.

**Also known as:** investment to GDP ratio.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Gross fixed capital formation to GDP](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (finv_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Fixed Investment to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here.
- The fixed investment to GDP ratio counts gross investment, including the replacement of worn-out capital, so a
high ratio can go with a capital stock that barely grows when depreciation is high. Both terms are nominal,
and the falling relative price of equipment such as computers lowers the ratio even when the volume of
investment holds up. Counting research and development as fixed investment under the System of National
Accounts 2008 raised the ratio from the year each country adopted it. In small economies the relocation of
intellectual property by multinationals, or one large purchase of aircraft, can move the ratio by several
points in a year.
- Close relatives are the fixed investment, the investment to GDP ratio, the total consumption to GDP ratio, the
housing starts and the capacity utilization.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2016-01-01', end_date="2025-12-31")

fixed_investment_to_gdp_ratio = economics.get_fixed_investment_to_gdp_ratio()

fixed_investment_to_gdp_ratio.loc[:, ['Austria', 'Germany', 'Switzerland']]
```

Which returns:

|      |   Austria |   Germany |   Switzerland |
|:-----|----------:|----------:|--------------:|
| 2016 |    0.2332 |    0.2    |        0.2674 |
| 2017 |    0.2385 |    0.2016 |        0.2751 |
| 2018 |    0.2431 |    0.2086 |        0.2698 |
| 2019 |    0.2508 |    0.2121 |        0.2699 |
| 2020 |    0.2513 |    0.213  |        0.2763 |
| 2021 |    0.2586 |    0.2111 |        0.268  |
| 2022 |    0.2521 |    0.2154 |        0.2627 |
| 2023 |    0.2469 |    0.2119 |        0.2689 |
| 2024 |    0.2355 |    0.2049 |        0.2643 |
| 2025 |    0.2353 |    0.2035 |        0.2599 |

---

## get_exports
Get the exports of a variety of countries from the Global Macro Database (GMDB): the goods and services a country sells to other countries.

Exports are the goods and services that residents of a country sell to non-residents. They show how much of what an economy produces finds its buyers abroad, and with that how exposed it is to foreign demand, the exchange rate and trade policy.

The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed historical series and international compilations into one yearly panel per country, preferring modern official sources, and splices the sources by matching their growth rates rather than pasting their levels. It publishes exports yearly and nominal, in millions of national currency or, as the GMDB converts them, in millions of US dollars; there is no inflation-adjusted series.

Exports grow with foreign demand, with the price competitiveness of the country and with a weaker currency. Because the series is nominal, its growth mixes volumes with prices: a depreciation raises exports in national currency even when not one more unit is shipped, and the exports of a commodity producer rise and fall with commodity prices. In US dollars the levels compare across countries, but a strong dollar then shrinks the exports of every other country at once. A country's exports compare best with its own history, with the size of its economy (the exports to GDP ratio) and with what it buys abroad (the imports and the trade balance).

**Also known as:** exports, trade exports.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | International Monetary Fund (2009). Balance of Payments and International Investment Position Manual, Sixth Edition (BPM6): [https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf](https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Exports](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (exports, exports_USD)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>usd (bool, optional):</u> Whether to return the values in millions of US dollars, converted by the Global Macro Database, instead of millions of national currency, which makes levels comparable across countries. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Exports

**Notes:**

- The System of National Accounts 2008 and the IMF's balance of payments manual (BPM6) define exports the same
way: goods count when their ownership passes from a resident to a non-resident, valued free on board at the
border of the exporting country, and services cover transport, travel (what foreign visitors spend in the
country), financial and business services and charges for the use of intellectual property.
- Exports are gross values: they include the imported parts and materials the goods are made from. A country
that assembles imported components, or that ships goods onwards through its ports, records exports far above
the value it adds itself, and its exports can exceed its GDP. BPM6 records goods sent abroad for processing
only when their ownership changes, where the previous manual counted them as they crossed the border, so long
histories can join two definitions. Customs statistics count goods as they cross the border and differ from
these national accounts figures, and recent years are revised as the balance of payments is revised.
- Close relatives are the imports, the trade balance, the exports to GDP ratio, the current account balance, the
real effective exchange rate, the export price index and the terms of trade.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='1980-01-01', end_date='1990-01-01')

economics.get_exports(countries=['Netherlands', 'Germany', 'China'])
```

Which returns:

|      |   Netherlands |   Germany |    China |
|:-----|--------------:|----------:|---------:|
| 1980 |       89051.5 |    165542 |  31845.8 |
| 1981 |      102962   |    187458 |  43100   |
| 1982 |      106300   |    202401 |  48143   |
| 1983 |      109580   |    205497 |  48825.2 |
| 1984 |      124092   |    230732 |  64861.4 |
| 1985 |      132292   |    254587 |  85285.2 |
| 1986 |      114407   |    248907 | 101831   |
| 1987 |      112478   |    248372 | 142745   |
| 1988 |      122726   |    267089 | 188203   |
| 1989 |      138150   |    301859 | 174600   |
| 1990 |      144534   |    336413 | 264527   |

---

## get_exports_to_gdp_ratio
Get the exports to GDP ratio of a variety of countries from the Global Macro Database (GMDB): how much of an economy's output is sold abroad.

The exports to GDP ratio shows how much of an economy's output is sold abroad: its exports of goods and services against its nominal Gross Domestic Product. It answers how dependent a country is on foreign demand and how strongly a slowdown among its trading partners, or a change in tariffs, reaches it.

The formula for the exports to GDP ratio is as follows:

$$
\text{Exports to GDP Ratio} = \frac{\text{Exports of Goods and Services}}{\text{Nominal GDP}}
$$

Where the exports follow the System of National Accounts 2008 and the IMF's balance of payments manual (BPM6), goods counted when their ownership passes to a non-resident and valued free on board, and nominal GDP is the value of the economy's output at current prices.

The Global Macro Database (GMDB) publishes the ratio yearly in percent; it is returned as a decimal fraction (0.1016 for 10.16% of GDP).

A higher ratio means a more open, more export-dependent economy. Small economies trade more of their output than large ones, since their domestic markets cover fewer of the goods they need and make, so the ratio compares best with the country's own history and with economies of a similar size. A rising ratio shows that exports grow faster than the economy as a whole, from foreign demand, a weaker currency or higher prices of what the country sells. Added to the imports to GDP ratio it gives the trade openness of a country.

**Also known as:** exports to GDP ratio, trade openness.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | International Monetary Fund (2009). Balance of Payments and International Investment Position Manual, Sixth Edition (BPM6): [https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf](https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Exports to GDP](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (exports_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Exports to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here.
- The numerator of the exports to GDP ratio is a gross value and the denominator a value added, so the ratio is
not the share of GDP that exports generate: exports include the imported inputs they are made of, and a
trading hub that re-exports goods or assembles imported parts can show a ratio above one. Both terms are
nominal, which removes the general price level but not relative prices, so a commodity boom raises the ratio
of a commodity exporter without any change in volumes. BPM6 changed how goods for processing are recorded,
which can break long histories.
- Close relatives are the exports, the imports to GDP ratio, the trade balance, the current account balance to
GDP ratio and the real effective exchange rate.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_exports_to_gdp_ratio(countries=['United States', 'Canada', 'Russia'])
```

Which returns:

|      |   United States |   Canada |   Russia |
|:-----|----------------:|---------:|---------:|
| 2015 |          0.1241 |   0.3185 |   0.287  |
| 2016 |          0.1189 |   0.315  |   0.2585 |
| 2017 |          0.1218 |   0.3145 |   0.2609 |
| 2018 |          0.1229 |   0.3233 |   0.3079 |
| 2019 |          0.1179 |   0.3235 |   0.2843 |
| 2020 |          0.1012 |   0.2947 |   0.2552 |
| 2021 |          0.1083 |   0.3118 |   0.3    |
| 2022 |          0.1165 |   0.3372 |   0.2771 |
| 2023 |          0.1105 |   0.3334 |   0.2277 |
| 2024 |          0.1097 |   0.3247 |   0.2179 |
| 2025 |          0.1079 |   0.3133 |   0.1815 |

---

## get_imports
Get the imports of a variety of countries from the Global Macro Database (GMDB): the goods and services a country buys from other countries.

Imports are the goods and services that residents of a country buy from non-residents. They show how much of what an economy spends goes to producers abroad, and with that how strongly domestic demand and the exchange rate feed through to other countries.

The Global Macro Database (GMDB) publishes imports yearly and nominal, in millions of national currency or, as the GMDB converts them, in millions of US dollars; there is no inflation-adjusted series.

In the expenditure identity of GDP, imports are subtracted, since consumption, investment and exports all contain goods made abroad. Imports therefore rise with domestic spending and fall when it contracts, so they follow the country's own cycle more than the cycle abroad. A weaker currency makes imports dearer in national currency, which can raise their value at first even as the quantities fall, and a rise in oil or other commodity prices does the same for importers of those goods. A country's imports compare best with its own history, with the size of its economy (the imports to GDP ratio) and with its exports (the trade balance).

**Also known as:** imports, trade imports.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | International Monetary Fund (2009). Balance of Payments and International Investment Position Manual, Sixth Edition (BPM6): [https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf](https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Imports](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (imports, imports_USD)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>usd (bool, optional):</u> Whether to return the values in millions of US dollars, converted by the Global Macro Database, instead of millions of national currency, which makes levels comparable across countries. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Imports

**Notes:**

- The System of National Accounts 2008 and the IMF's balance of payments manual (BPM6) define imports the same
way as exports, from the buyer's side: goods count when their ownership passes from a non-resident to a
resident, valued free on board at the border of the exporting country, and services cover transport, travel
(what residents spend abroad), financial and business services and charges for the use of intellectual
property.
- Close relatives are the exports, the trade balance, the imports to GDP ratio, the current account balance, the
import price index, the terms of trade and the real effective exchange rate.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- The imports figures are gross values, so an economy that processes imported parts into exports records high
imports and high exports at the same time, and both can exceed its GDP. Customs statistics usually value
imported goods including the cost of insurance and freight to the border, where the national accounts value them
free on board, so the two sources differ for the same country and year. BPM6 records goods received for
processing only when their ownership changes, where the previous manual counted them as they crossed the border,
which can break long histories, and recent years are revised with the balance of payments.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2010-01-01', end_date="2025-12-31")

economics.get_imports(countries=['United States', 'Canada', 'Mexico'])
```

Which returns:

|      |   United States |           Canada |      Mexico |
|:-----|----------------:|-----------------:|------------:|
| 2010 |     2.38956e+06 | 517153           | 4.22154e+06 |
| 2011 |     2.69548e+06 | 564513           | 4.8355e+06  |
| 2012 |     2.76932e+06 | 589137           | 5.41225e+06 |
| 2013 |     2.76638e+06 | 606801           | 5.41757e+06 |
| 2014 |     2.88744e+06 | 651176           | 5.92175e+06 |
| 2015 |     2.79494e+06 | 683019           | 6.96894e+06 |
| 2016 |     2.73883e+06 | 685868           | 8.05624e+06 |
| 2017 |     2.93159e+06 | 720254           | 8.88029e+06 |
| 2018 |     3.13117e+06 | 766265           | 9.93588e+06 |
| 2019 |     3.11668e+06 | 782419           | 9.78484e+06 |
| 2020 |     2.78239e+06 | 703532           | 9.07008e+06 |
| 2021 |     3.41793e+06 | 787922           | 1.13375e+07 |
| 2022 |     3.97432e+06 | 951814           | 1.35378e+07 |
| 2023 |     3.85986e+06 | 985422           | 1.19891e+07 |
| 2024 |     4.11383e+06 |      1.01502e+06 | 1.27547e+07 |
| 2025 |     4.24615e+06 |      1.04369e+06 | 1.41931e+07 |

---

## get_imports_to_gdp_ratio
Get the imports to GDP ratio of a variety of countries from the Global Macro Database (GMDB): how much a country buys from abroad against the size of its economy.

The imports to GDP ratio shows how much a country buys from abroad against the size of its economy: its imports of goods and services against its nominal Gross Domestic Product. It answers how much of domestic demand is met by foreign producers, and so how strongly a change in import prices or tariffs reaches households and firms.

The formula for the imports to GDP ratio is as follows:

$$
\text{Imports to GDP Ratio} = \frac{\text{Imports of Goods and Services}}{\text{Nominal GDP}}
$$

Where the imports follow the System of National Accounts 2008 and the IMF's balance of payments manual (BPM6), goods counted when their ownership passes from a non-resident and valued free on board, and nominal GDP is the value of the economy's output at current prices.

The Global Macro Database (GMDB) publishes the ratio yearly in percent; it is returned as a decimal fraction (0.1213 for 12.13% of GDP).

A higher ratio means an economy that relies more on goods and services from abroad. Small economies import more of what they use than large ones, since their domestic production covers a narrower range of goods, so the ratio compares best with the country's own history and with economies of a similar size. Imports follow domestic spending, so the ratio tends to rise in a boom and fall in a downturn, and a high ratio means a depreciation or a rise in commodity prices passes more quickly into domestic prices. Added to the exports to GDP ratio it gives the trade openness of a country.

**Also known as:** imports to GDP ratio.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | International Monetary Fund (2009). Balance of Payments and International Investment Position Manual, Sixth Edition (BPM6): [https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf](https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Imports to GDP](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (imports_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Imports to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here.
- The numerator of the imports to GDP ratio is a gross value and the denominator a value added, so an economy
that imports parts to assemble them into exports shows a high ratio, possibly above one, without its own
demand depending on foreign goods. Both terms are nominal, so higher oil or food prices raise the ratio of an
importer of those goods without any change in volumes. Customs statistics value imports including insurance
and freight and give a slightly different ratio, and BPM6 changed how goods for processing are recorded, which
can break long histories.
- Close relatives are the imports, the exports to GDP ratio, the trade balance, the current account balance to
GDP ratio, the import price index and the terms of trade.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2010-01-01', end_date="2025-12-31")

economics.get_imports_to_gdp_ratio(countries=['United States', 'Canada', 'Mexico'])
```

Which returns:

|      |   United States |   Canada |   Mexico |
|:-----|----------------:|---------:|---------:|
| 2010 |          0.1588 |   0.3104 |   0.3022 |
| 2011 |          0.1728 |   0.3182 |   0.3167 |
| 2012 |          0.1704 |   0.3224 |   0.3277 |
| 2013 |          0.1639 |   0.319  |   0.3195 |
| 2014 |          0.164  |   0.3264 |   0.3264 |
| 2015 |          0.1528 |   0.3431 |   0.3623 |
| 2016 |          0.1456 |   0.3386 |   0.3885 |
| 2017 |          0.1495 |   0.3365 |   0.3939 |
| 2018 |          0.1516 |   0.3427 |   0.411  |
| 2019 |          0.1447 |   0.3382 |   0.3894 |
| 2020 |          0.1302 |   0.3168 |   0.377  |
| 2021 |          0.1441 |   0.3107 |   0.4247 |
| 2022 |          0.1525 |   0.3323 |   0.4585 |
| 2023 |          0.1388 |   0.3323 |   0.3762 |
| 2024 |          0.1404 |   0.3265 |   0.3811 |
| 2025 |          0.138  |   0.3218 |   0.4025 |

---

## get_corporate_profits
Get the US corporate profits of the national accounts: what all US corporations earn from current production, before and after tax, in billions of dollars or as a share of national income, the profit cycle.

Corporate profits in the national accounts are what all US corporations earn from current production, before and after tax. The measure with inventory valuation and capital consumption adjustments is the national accounts' measure of profits from current production. Profits before tax leave both adjustments out, so they follow company accounts more closely.

Profits as a share of gross domestic income, the profit share, show how much of the income earned in the economy goes to corporate profits.

- U.S. Bureau of Economic Analysis. NIPA Handbook: Concepts and Methods of the U.S. National Income and Product Accounts, chapter 13, "Corporate Profits".

The formula is as follows:

$$
\text{Corporate Profits} = \text{Profits Before Tax} + \text{Inventory Valuation Adjustment} + \text{Capital Consumption Adjustment}
$$

$$
\text{Profits After Tax} = \text{Corporate Profits} - \text{Taxes on Corporate Income}
$$

$$
\text{Profit Share} = \frac{\text{Profits}}{\text{Gross Domestic Income}}
$$

The Bureau of Economic Analysis publishes the profits quarterly from 1947, seasonally adjusted at annual rates (a quarter's profits times four), in billions of dollars. Profits include those the rest of the world pays US corporations and exclude those US subsidiaries of foreign companies send abroad.

A rising profit share means corporations took a larger part of the income the economy earned, and the labour income share in the Jobs module shows the other side of that split, so read the two together. Profits after tax are the before tax figure less the tax on corporate income, so a change in the tax rate moves the gap between the two measures and not the profits before tax.

**Also known as:** corporate earnings, national accounts profits, profits with IVA and CCAdj, NIPA profits, profit share, profit margin of the economy.

**References:**

- source | U.S. Bureau of Economic Analysis, [NIPA corporate profits and gross domestic income](https://www.bea.gov/data/income-saving/corporate-profits){:target="_blank"} (A051RC, A053RC, A551RC, A261RC)

**Args:**

- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "quarterly" (quarterly data),
"yearly" (yearly data). Defaults to None, which is quarterly.
- <u>share_of_income (bool, optional):</u> Whether to return the profits as a share of gross domestic income
instead of in billions of dollars. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average).
Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods.
Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
full history from 1947, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Corporate Profits, Profits Before Tax and Profits After Tax, in billions of dollars at
an annual rate or as decimals of gross domestic income, indexed by quarter or year.

**Notes:**

- The data is NIPA table 1.12, lines 13, 15 and 43, and table 1.10, line 1. A year is the average of its
quarters, for complete years only.
- The inventory valuation adjustment takes out the gains and losses from holding inventories at changing prices,
and the capital consumption adjustment replaces the depreciation the tax code allows with depreciation at
current cost over the assets' economic lives.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-01-01', end_date='2026-09-30')

economics.get_corporate_profits(share_of_income=True)
```

Which returns:

|        |   Corporate Profits |   Profits Before Tax |   Profits After Tax |
|:-------|--------------------:|---------------------:|--------------------:|
| 2025Q1 |              0.1286 |               0.1313 |              0.1085 |
| 2025Q2 |              0.1272 |               0.1305 |              0.1071 |
| 2025Q3 |              0.13   |               0.1361 |              0.1092 |
| 2025Q4 |              0.1348 |               0.1412 |              0.1133 |
| 2026Q1 |              0.1349 |               0.1458 |              0.1123 |
| 2026Q2 |              0.1439 |               0.1562 |              0.1185 |
| 2026Q3 |              0.1479 |               0.1598 |              0.1212 |

---

## get_trade_balance
Get the trade balance of a variety of countries from the Global Macro Database (GMDB): the exports of goods and services minus the imports, a surplus when positive and a deficit when negative.

The trade balance is a country's exports of goods and services minus its imports. It shows whether a country sells more to the rest of the world than it buys from it, a trade surplus when positive, or buys more than it sells, a trade deficit when negative.

The formula for the trade balance is as follows:

$$
\text{Trade Balance} = \text{Exports of Goods and Services} - \text{Imports of Goods and Services}
$$

Where both come from the Global Macro Database (GMDB) and follow the System of National Accounts 2008 and the IMF's balance of payments manual (BPM6): goods count when their ownership changes between a resident and a non-resident, valued free on board, and services include transport, travel and business services.

The trade balance is yearly and nominal, in millions of national currency or, with both converted by the GMDB, in millions of US dollars.

The trade balance is the net exports term of GDP, so a widening surplus adds to growth and a widening deficit subtracts from it. A deficit means domestic spending exceeds domestic output, financed by borrowing from abroad or by selling assets to foreigners; a surplus means the country lends the difference abroad. Neither is good or bad in itself: a deficit can finance an investment boom or a consumption boom, and a surplus can reflect strong competitiveness or weak domestic demand. The balance moves with the cycle (imports fall in a downturn), with the exchange rate and with commodity prices, and it compares best against the size of the economy, as the exports to GDP and imports to GDP ratios do.

**Also known as:** net exports, balance of trade.

**References:**

- paper | United Nations, European Commission, International Monetary Fund, OECD and World Bank (2009). System of National Accounts 2008: [https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf](https://unstats.un.org/unsd/nationalaccount/docs/SNA2008.pdf){:target="_blank"}
- paper | International Monetary Fund (2009). Balance of Payments and International Investment Position Manual, Sixth Edition (BPM6): [https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf](https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Exports and imports](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (exports, imports, exports_USD, imports_USD)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>usd (bool, optional):</u> Whether to return the values in millions of US dollars, converted by the Global Macro Database, instead of millions of national currency, which makes levels comparable across countries. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Trade Balance

**Notes:**

- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- As a level in national currency the trade balance does not compare across countries, and a few large items can
swing it, from the price of oil to one aircraft order. It leaves out the income a country earns on its foreign
assets and the transfers it receives, which the current account balance adds, so a country with a trade deficit
can still run a current account surplus. Customs statistics, which value imports including insurance and
freight, give a different balance than these national accounts figures, and the GMDB splices sources that can
change from one period to the next.
- Close relatives are the exports, the imports, the current account balance and its ratio to GDP, the real
effective exchange rate and the terms of trade.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2020-01-01', end_date='2023-01-01')

economics.get_trade_balance(countries=['United States', 'Germany', 'China'])
```

Which returns:

|      |   United States |   Germany |       China |
|:-----|----------------:|----------:|------------:|
| 2020 |         -618554 |    181408 | 2.57979e+06 |
| 2021 |         -849233 |    185685 | 3.04482e+06 |
| 2022 |         -937889 |     96043 | 3.97949e+06 |
| 2023 |         -786495 |    167684 | 2.79265e+06 |

---

## get_current_account_balance
Get the current account balance of a variety of countries from the Global Macro Database (GMDB): the trade balance plus net income and transfers from abroad.

The current account balance is the trade balance plus the net income and transfers a country receives from abroad. It answers whether a country as a whole spends less than it earns and lends the difference to the rest of the world (a surplus), or spends more and borrows from abroad (a deficit).

The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed historical series and international compilations into one yearly panel per country, preferring modern official sources, and splices the sources by matching their growth rates rather than pasting their levels. It publishes the balance yearly and nominal, in millions of national currency or, as the GMDB converts them, in millions of US dollars.

A surplus adds to a country's net foreign assets and a deficit to its net foreign liabilities, so a run of deficits builds up external debt that has to be serviced and rolled over. Whether a deficit is a concern depends on what it finances: borrowing for productive investment can pay for itself, borrowing for consumption or a property boom leaves a country exposed when foreign lenders stop lending. The balance compares best with the size of the economy (the current account balance to GDP ratio) and with the country's own history.

**Also known as:** current account, trade balance, balance of payments.

**References:**

- paper | International Monetary Fund (2009). Balance of Payments and International Investment Position Manual, Sixth Edition (BPM6): [https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf](https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Current account balance](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (CA, CA_USD)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>usd (bool, optional):</u> Whether to return the values in millions of US dollars, converted by the Global Macro Database, instead of millions of national currency, which makes levels comparable across countries. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Current Account Balance

**Notes:**

- The IMF's balance of payments manual (BPM6) defines the current account balance as the sum of three balances:
goods and services (exports minus imports), primary income (the wages residents earn abroad and the interest,
dividends and reinvested earnings on their foreign investments, minus what non-residents earn in the country)
and secondary income (current transfers such as workers' remittances, development aid and contributions to
international organisations). It equals national saving minus domestic investment, and, together with the
small capital account, the country's net lending to the rest of the world, which the financial account
mirrors.
- As a level in national currency it does not compare across countries. The primary income of countries that
host the headquarters or subsidiaries of multinationals depends on where those firms book their profits, and
the reinvested earnings of foreign-owned firms count as income paid abroad even though no money leaves the
country. Measurement errors show up in the errors and omissions of the balance of payments, and the current
accounts of all countries do not add up to zero as they should in principle. Recent years are revised.
- Close relatives are the current account balance to GDP ratio, the trade balance, the exports and imports, the
net international investment position and the foreign exchange reserves.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_current_account_balance(countries=['France', 'Germany', 'Italy'])
```

Which returns:

|      |   France |   Germany |     Italy |
|:-----|---------:|----------:|----------:|
| 2015 |    -7158 |    252800 |  20667.3  |
| 2016 |   -11787 |    285460 |  41949.2  |
| 2017 |   -12529 |    272550 |  42551.2  |
| 2018 |   -16441 |    296480 |  44465.2  |
| 2019 |    14533 |    288300 |  56955.4  |
| 2020 |   -47596 |    217260 |  62807    |
| 2021 |     6941 |    256470 |  36974.5  |
| 2022 |   -37663 |    164120 | -36550.2  |
| 2023 |   -29398 |    233650 |   5323.05 |
| 2024 |     2665 |    253790 |  24121.3  |
| 2025 |    -9345 |    201850 |  25049.5  |

---

## get_current_account_balance_to_gdp_ratio
Get the current account balance to GDP ratio of a variety of countries from the Global Macro Database (GMDB): the trade balance plus net income and transfers from abroad, as a share of the economy.

The current account balance to GDP ratio is the trade balance plus the net income and transfers from abroad, as a share of the economy. It shows whether a country saves more than it invests (a surplus) or relies on foreign financing (a deficit), scaled so that countries of any size compare. A deficit leaves a country exposed when capital inflows stop. The European Union's macroeconomic imbalance procedure uses a three-year average between -4% and +6% of GDP as its threshold.

The formula for the current account balance to GDP ratio is as follows:

$$
\text{Current Account Balance to GDP Ratio} = \frac{\text{Exports} - \text{Imports of Goods and Services} + \text{Net Primary Income} + \text{Net Secondary Income}}{\text{Nominal GDP}}
$$

Where the exports and imports are those of goods and services, the net primary income the wages, interest, dividends and reinvested earnings received from abroad minus those paid abroad, the net secondary income the current transfers such as remittances and aid received minus those paid, all as the IMF's balance of payments manual (BPM6) defines them, and nominal GDP the value of the economy's output at current prices.

The Global Macro Database (GMDB) publishes the ratio yearly in percent; it is returned as a decimal fraction (-0.0211 for -2.11% of GDP).

The ratio equals national saving minus domestic investment as a share of GDP, so a deficit can come from investment outrunning saving or from saving falling short. The ratio compares best over several years and against the country's own history and peers, as the three-year average of the European Union does.

**Also known as:** current account to GDP.

**References:**

- paper | European Commission (2016). The Macroeconomic Imbalance Procedure: Rationale, Process, Application: A Compendium. Institutional Paper 039.
- paper | International Monetary Fund (2009). Balance of Payments and International Investment Position Manual, Sixth Edition (BPM6): [https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf](https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Current account balance to GDP](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (CA_GDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Current Account Balance to GDP Ratio

**Notes:**

- The ratio is the Global Macro Database's own figure, published in percent and divided by 100 here.
- Large multinationals can move the ratio of a small economy by where they book profits and intellectual
property, and reinvested earnings of foreign-owned firms count as income paid abroad without any cash leaving.
Commodity exporters' balances swing with commodity prices. The balance of payments is revised, its errors and
omissions can be large, and GDP in the denominator is revised as well.
- Close relatives are the current account balance, the trade balance, the exports to GDP and imports to GDP
ratios, the net international investment position to GDP ratio and the real effective exchange rate.
- The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) joins national statistics, reconstructed
historical series and international compilations into one yearly panel per country, preferring modern official
sources, and splices the sources by matching their growth rates rather than pasting their levels.
- A deficit that finances productive investment differs from one that finances consumption or a housing boom, and
deficits financed by short-term borrowing are the most fragile, since that borrowing can stop at once.
Persistent large surpluses carry their own risks, from exposure to foreign assets to pressure from trading
partners.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_current_account_balance_to_gdp_ratio(countries=[
    'Poland', 'Turkey', 'United Kingdom'])
```

Which returns:

|      |   Poland |   Turkey |   United Kingdom |
|:-----|---------:|---------:|-----------------:|
| 2015 |  -0.013  |  -0.0245 |          -0.0478 |
| 2016 |  -0.0105 |  -0.0254 |          -0.0525 |
| 2017 |  -0.0117 |  -0.0408 |          -0.0338 |
| 2018 |  -0.0197 |  -0.0132 |          -0.0372 |
| 2019 |  -0.0027 |   0.0193 |          -0.0248 |
| 2020 |   0.024  |  -0.0437 |          -0.0272 |
| 2021 |  -0.0135 |  -0.0083 |          -0.0076 |
| 2022 |  -0.0225 |  -0.0513 |          -0.0192 |
| 2023 |   0.0156 |  -0.035  |          -0.0357 |
| 2024 |   0.0031 |  -0.0098 |          -0.0295 |
| 2025 |  -0.0086 |  -0.019  |          -0.0245 |

---

## get_net_international_investment_position
Get the Net International Investment Position (NIIP) of a variety of countries from the IMF: what a country owns abroad minus what it owes to the rest of the world.

The Net International Investment Position (NIIP) is what a country owns abroad minus what it owes to the rest of the world: the value of the external financial assets of its residents (direct investment, portfolio investment, financial derivatives, other investment and reserve assets) less the value of their external liabilities, at the end of each quarter or year.

The IMF publishes the position following its Balance of Payments and International Investment Position Manual, sixth edition (BPM6), in millions of US dollars converted at the exchange rate at the end of the period, for about 130 economies quarterly and 175 yearly, and the euro area.

The formula is as follows:

$$
\text{Net International Investment Position} = \text{External Financial Assets} - \text{External Liabilities}
$$

A positive net international investment position makes the country a net creditor and a negative value a net debtor, and a country with years of current account deficits drifts towards the negative side. The position also changes when exchange rates and asset prices move with no transaction, so read a change against the current account, which is the flow that builds it, rather than as saving or borrowing alone.

**Also known as:** NIIP, net foreign assets, net external position, net external assets.

**References:**

- paper | International Monetary Fund (2009). Balance of Payments and International Investment Position Manual, Sixth Edition (BPM6), chapter 7: [https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf](https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf){:target="_blank"}
- paper | IMF International Investment Position dataset: [https://data.imf.org](https://data.imf.org){:target="_blank"}

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "quarterly" (the position at the
end of each quarter), "yearly" (the position at the end of each year). Defaults to None, which is
quarterly, the highest frequency published.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Net International Investment Position in millions of US dollars

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_net_international_investment_position(
    countries=['United States', 'Netherlands', 'Spain', 'Japan'], period='yearly')
```

Which returns:

|      |   United States |   Netherlands |    Spain |   Japan |
|:-----|----------------:|--------------:|---------:|--------:|
| 2015 |        -7590470 |        208976 | -1038360 | 2715260 |
| 2016 |        -8258387 |        299722 |  -997827 | 2879336 |
| 2017 |        -7830723 |        356302 | -1183935 | 2916758 |
| 2018 |        -9795821 |        455332 | -1082426 | 3080841 |
| 2019 |       -11666440 |        634921 | -1013505 | 3271768 |
| 2020 |       -11894319 |        884178 | -1159871 | 3473817 |
| 2021 |       -15357982 |        730264 |  -971356 | 3659120 |
| 2022 |       -14226691 |        590199 |  -825201 | 3166226 |
| 2023 |       -17123596 |        625354 |  -818813 | 3327381 |
| 2024 |       -22127875 |        753541 |  -663085 | 3435052 |
| 2025 |       -21873581 |        656342 |  -847469 | 3594052 |

---

## get_net_international_investment_position_to_gdp_ratio
Get the Net International Investment Position (NIIP) to GDP ratio of a variety of countries from the IMF: a country's net foreign assets against the size of its economy.

The Net International Investment Position (NIIP) to GDP ratio is a country's net foreign assets against the size of its economy: the value of the external financial assets of its residents less the value of their external liabilities, at the end of each period, relative to its nominal Gross Domestic Product (GDP).

The formula is as follows, with the assets and liabilities in US dollars, the Exchange Rate the national currency per US dollar at the end of the period and the Nominal GDP in national currency:

$$
\text{Net International Investment Position to GDP Ratio} = \frac{(\text{External Financial Assets} - \text{External Liabilities}) \cdot \text{Exchange Rate}}{\text{Nominal GDP}}
$$

The ratio is a decimal fraction (-0.35 for -35% of GDP).

A negative Net International Investment Position to GDP ratio marks dependence on foreign financing, which leaves a country exposed to a sudden stop of capital inflows; the European Union's macroeconomic imbalance procedure (MIP) uses a position below -35% of GDP as its indicative threshold. A positive ratio means the rest of the world owes the country, and large creditors such as Japan, Germany and the Netherlands earn net investment income on their position.

**Also known as:** NIIP to GDP, net foreign assets to GDP.

**References:**

- paper | International Monetary Fund (2009). Balance of Payments and International Investment Position Manual, Sixth Edition (BPM6), chapter 7: [https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf](https://www.imf.org/external/pubs/ft/bop/2007/pdf/bpm6.pdf){:target="_blank"}
- paper | European Commission (2016). The Macroeconomic Imbalance Procedure: Rationale, Process, Application: A Compendium. Institutional Paper 039 (scoreboard threshold of -35% of GDP).
- paper | Eurostat MIP scoreboard: [https://ec.europa.eu/eurostat/databrowser/view/tipsii10/default/table](https://ec.europa.eu/eurostat/databrowser/view/tipsii10/default/table){:target="_blank"}

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "quarterly" (the position at the
end of each quarter), "yearly" (the position at the end of each year). Defaults to None, which is
quarterly, the highest frequency published.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Net International Investment Position to GDP Ratio

**Notes:**

- The position is the stock at the end of the quarter or year; the GDP is summed over the four quarters up to
and including that quarter (not seasonally adjusted) for quarterly data or over the calendar year for yearly
data.
- The IMF's national accounts of some countries, such as the euro members, end a few quarters before their
position, which leaves the latest periods of those countries empty.
- The IMF publishes the net international investment position in US dollars only, converted at the exchange rate
at the end of the period. It is converted back to national currency at that same IMF end-of-period exchange rate
(the euro area's for the euro members) and divided by the IMF's nominal GDP in national currency, so the ratio
does not move with the gap between the end-of-period and the average exchange rate. This is the convention of
Eurostat's MIP scoreboard (tipsii10), whose figures differ from it only by the vintage of the GDP and the
position each publisher holds.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date="2025-12-31")

economics.get_net_international_investment_position_to_gdp_ratio(
    countries=['United States', 'Netherlands', 'Spain', 'Japan'], period='yearly')
```

Which returns:

|      |   United States |   Netherlands |    Spain |   Japan |
|:-----|----------------:|--------------:|---------:|--------:|
| 2015 |         -0.4149 |        0.2745 |  -0.8773 |  0.5961 |
| 2016 |         -0.4392 |        0.3948 |  -0.843  |  0.6049 |
| 2017 |         -0.3993 |        0.3957 |  -0.8437 |  0.5827 |
| 2018 |         -0.4742 |        0.5051 |  -0.7798 |  0.5999 |
| 2019 |         -0.5416 |        0.6811 |  -0.7196 |  0.6243 |
| 2020 |         -0.5565 |        0.8825 |  -0.8371 |  0.6497 |
| 2021 |         -0.6473 |        0.7232 |  -0.6942 |  0.7285 |
| 2022 |         -0.546  |        0.5568 |  -0.5632 |  0.7186 |
| 2023 |         -0.6157 |        0.5301 |  -0.4946 |  0.7657 |
| 2024 |         -0.7553 |        0.6396 |  -0.401  |  0.8449 |
| 2025 |         -0.7111 |               |          |  0.8429 |

---

## get_foreign_exchange_reserves
Get the total reserves, including gold, of a variety of countries from the World Bank (FI.RES.TOTL.CD, from the IMF's International Financial Statistics): the external assets a central bank can use at once.

Reserve assets are the external assets that a central bank or other monetary authority controls and can use at once to finance a balance of payments need, to intervene in the currency market or to keep confidence in the currency: foreign currency deposits and securities, monetary gold, special drawing rights (SDRs) and the reserve position in the IMF (IMF Balance of Payments and International Investment Position Manual, sixth edition; IMF (2013), International Reserves and Foreign Currency Liquidity: Guidelines for a Data Template).

Reserves are a country's buffer against a sudden stop of capital inflows: they let a central bank pay for imports and service foreign debt, and defend its currency, when foreign financing dries up. Their adequacy is judged against what they may have to cover, such as months of imports (see the reserves import cover) or short-term external debt (the Greenspan-Guidotti rule asks for reserves at least equal to the external debt falling due within a year).

The World Bank publishes the total reserves including gold, from the IMF's International Financial Statistics, as the end-of-year stock in millions of current US dollars, yearly, with the euro area and the European Union as aggregates.

Reserves are read against the claims they may have to meet, and by the balance of payments identity a fall in them alongside a current account deficit means the deficit is being paid from the buffer rather than covered by new foreign lending.

**Also known as:** international reserves, FX reserves, official reserve assets.

**References:**

- paper | International Monetary Fund (2011). "Assessing Reserve Adequacy." IMF Policy Paper.
- paper | International Monetary Fund (2013). International Reserves and Foreign Currency Liquidity: Guidelines for a Data Template.
- source | World Bank, [Total reserves (includes gold, current US$)](https://data.worldbank.org/indicator/FI.RES.TOTL.CD){:target="_blank"} (FI.RES.TOTL.CD)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Foreign Exchange Reserves in millions of US dollars.

**Notes:**

- A change in the reserves includes valuation effects (exchange rates, the gold price) as well as purchases and
sales.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2016-01-01', end_date="2025-12-31")

economics.get_foreign_exchange_reserves(
    countries=['China', 'Japan', 'United States', 'India'])
```

Which returns:

|      |   China |   Japan |   United States |   India |
|:-----|--------:|--------:|----------------:|--------:|
| 2016 | 3097658 | 1216519 |          405942 |  361694 |
| 2017 | 3235682 | 1264141 |          451285 |  412614 |
| 2018 | 3168216 | 1270467 |          449907 |  399167 |
| 2019 | 3222895 | 1322443 |          516701 |  463470 |
| 2020 | 3357241 | 1390809 |          628370 |  590227 |
| 2021 | 3427931 | 1405749 |          716152 |  638485 |
| 2022 | 3306839 | 1227573 |          706644 |  567298 |
| 2023 | 3449544 | 1294636 |          773426 |  627793 |
| 2024 | 3456025 | 1230667 |          910037 |  643043 |
| 2025 | 3748745 | 1371402 |         1385447 |  700074 |

---

## get_reserves_import_cover
Get the total reserves in months of imports of a variety of countries from the World Bank (FI.RES.TOTL.MO, from the IMF's International Financial Statistics): how many months of imports the reserves could pay for.

Reserve import cover is the number of months of imports a country's reserves could pay for. Reserve assets are the external assets that a central bank or other monetary authority controls and can use at once to finance a balance of payments need, to intervene in the currency market or to keep confidence in the currency: foreign currency deposits and securities, monetary gold, special drawing rights (SDRs) and the reserve position in the IMF (IMF Balance of Payments and International Investment Position Manual, sixth edition; IMF (2013), International Reserves and Foreign Currency Liquidity: Guidelines for a Data Template).

Import cover measures reserve adequacy for countries whose main external risk runs through the current account rather than the capital account. Three months of imports is the traditional rule of thumb for the minimum, and the IMF's reserve adequacy assessments use it next to measures of short-term external debt and broad money for countries with open capital accounts (IMF, 2011).

The formula is as follows:

$$
\text{Reserves Import Cover} = \frac{\text{Total Reserves}}{\frac{\text{Imports of Goods and Services}}{12}}
$$

The World Bank publishes it yearly, from the IMF's International Financial Statistics, with the euro area, the European Union and the world as aggregates. The cover is a number of months (3.5 means three and a half months of imports), not a decimal ratio.

**Also known as:** import cover, reserves in months of imports, reserve adequacy.

**References:**

- paper | International Monetary Fund (2011). "Assessing Reserve Adequacy." IMF Policy Paper.
- paper | International Monetary Fund (2013). International Reserves and Foreign Currency Liquidity: Guidelines for a Data Template.
- source | World Bank, [Total reserves in months of imports](https://data.worldbank.org/indicator/FI.RES.TOTL.MO){:target="_blank"} (FI.RES.TOTL.MO)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Reserves Import Cover in months of imports.

**Notes:**

- The ratio is the World Bank's own figure (the source's calculation).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2016-01-01', end_date="2025-12-31")

economics.get_reserves_import_cover(
    countries=['China', 'Japan', 'United States', 'Turkey'])
```

Which returns:

|      |   China |   Japan |   United States |   Turkey |
|:-----|--------:|--------:|----------------:|---------:|
| 2016 | 16.7161 | 16.969  |          1.4483 |   5.4317 |
| 2017 | 15.4175 | 16.2733 |          1.4924 |   4.7879 |
| 2018 | 13.1417 | 14.6891 |          1.3675 |   4.2176 |
| 2019 | 13.6333 | 15.4234 |          1.5576 |   5.1843 |
| 2020 | 14.497  | 18.5186 |          2.1028 |   4.6221 |
| 2021 | 11.4763 | 16.0722 |          1.9792 |   4.4464 |
| 2022 | 11.046  | 12.3369 |          1.6876 |   3.8766 |
| 2023 | 11.4423 | 13.5201 |          1.7943 |   4.1542 |
| 2024 | 11.0155 | 12.9547 |          1.9364 |   4.6984 |
| 2025 | 11.943  | 14.0094 |          2.7991 |   5.1277 |

---

## get_consumer_price_index
Get the Consumer Price Index (CPI) of a variety of countries: the average change in the prices consumers pay for goods and services, the measure of inflation.

The Consumer Price Index (CPI) measures the average change in the prices consumers pay for a basket of goods and services. Its change is the inflation rate: when the index rises, the same money buys less.

The national statistics offices publish it, and every country comes from its most current source. Eurostat, the Office for National Statistics and the yearly Global Macro Database index to 2015 = 100, the Bank for International Settlements to 2010 = 100, Japan to its latest base and the US components (BLS) to 1982-84 = 100.

Next to all items, the basket can be the core index (all items less energy and food; Eurostat also leaves out alcohol and tobacco) or a component: energy, food (Eurostat includes alcohol and tobacco, the BLS does not), goods, services and, for the United States, shelter.

The base year differs between countries, so compare the changes rather than the levels. The cumulative index divides every country's index by its value in the first period of the date range: the growth of 1 in prices since the start date (1.3460 for prices 34.60% higher), which compares countries regardless of their base year. The purchasing power of money is its inverse.

**Also known as:** CPI, cost of living index, core CPI, CPI components, energy prices, food prices, shelter costs.

**References:**

- source | Eurostat, [HICP, monthly data (index)](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table){:target="_blank"} (`prc_hicp_minr`)
- source | Office for National Statistics, [CPI index 00: all items](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7bt/mm23){:target="_blank"} (D7BT)
- source | Statistics Bureau of Japan, [Consumer Price Index, all items](https://www.stat.go.jp/data/cpi/){:target="_blank"} (zmiYYYYaa)
- source | Bank for International Settlements, [Consumer prices](https://data.bis.org/topics/CPI){:target="_blank"} (WS_LONG_CPI)
- source | U.S. Bureau of Labor Statistics, [CPI-U, all items and components, not seasonally adjusted](https://data.bls.gov/timeseries/CUUR0000SA0){:target="_blank"} (CUUR0000SA0, CUUR0000SA0L1E, CUUR0000SA0E, CUUR0000SAF1, CUUR0000SAC, CUUR0000SAS, CUUR0000SAH1)
- source | FRED (Federal Reserve Bank of St. Louis), [CPI-U, all items and components, not seasonally adjusted](https://fred.stlouisfed.org/series/CPIAUCNS){:target="_blank"} (CPIAUCNS, CPILFENS, CPIENGNS, CPIUFDNS, CUUR0000SAC, CUUR0000SAS, CUUR0000SAH1)
- source | OECD, [Key economic indicators, consumer price index](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_KEI%40DF_KEI&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_KEI@DF_KEI, CP)
- source | Global Macro Database, [Consumer price index](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (CPI)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data), "yearly" (yearly data). Without `oecd_source=True`, "monthly" uses the
monthly sources described above and the annual data comes from the GMDB. Defaults to None, which is
the monthly data (quarterly with `oecd_source=True` when the Economics class was initialized with
quarterly=True).
- <u>oecd_source (bool, optional):</u> Whether to get the data from the OECD instead of the
Global Macro Database (GMDB). Defaults to False.
- <u>measure (str, optional):</u> The basket of the index. Options are: "all" (all items), "core" (all
items less food and energy), "energy" (energy), "food" (food), "goods" (goods), "services"
(services), "shelter" (shelter, United States only). Other measures than "all" are monthly, without
oecd_source. Defaults to "all".
- <u>cumulative (bool, optional):</u> Whether to return the growth of 1 in prices since the
first period of the date range instead of the index. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Consumer Price Index.

**Notes:**

- By default the data is monthly. Countries that publish their consumer prices quarterly, such as Australia
and New Zealand, have a value in the last month of each quarter only.
- The BLS components cover the last three years without a FRED API key; with one, the full history comes
through FRED.
- On yearly data a warning names the years in the date range where the index repeats the value of the year
before (carried forward by the source, such as Germany's 1913 and 1914, so their inflation is 0 by
construction) and the hyperinflations (prices rising more than tenfold in a year), after which the yearly
average still rises sharply even when a currency reform ended them within the year.
- In the cumulative index, a country without data in the first period starts from its own first period.
- Eurostat publishes the harmonised index (HICP, 2015 = 100) for the euro area and the European Economic Area, the
Office for National Statistics the CPI of the United Kingdom (2015 = 100) and the Statistics Bureau of Japan
that of Japan (from 2015, on its latest base). The Bank for International Settlements (BIS) republishes the
national indices of every other country (2010 = 100). Its US index is the CPI-U of the Bureau of Labor
Statistics (BLS) rebased to 2010 = 100, which the BIS publishes a few days after the BLS; the months the BLS has
published since are added to it, so a release appears the same day.
- The OECD is an alternative source for monthly or quarterly data, with a base year that varies per country.
Yearly data comes from the Global Macro Database (GMDB), with 2015 = 100. Its yearly index is chained across
currency reforms and redenominations, in today's currency.
- The components of the Consumer Price Index are monthly, from Eurostat for the euro area and the European
Economic Area and from the BLS for the United States (the CPI-U, not seasonally adjusted, 1982-84 = 100, with
the full history through FRED). Other countries have all items only.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2008-09-01', end_date='2020-03-01')

economics.get_consumer_price_index(countries=['Germany', 'France', 'Portugal'], period='yearly')
```

Which returns:

|      |   Germany |   France |   Portugal |
|:-----|----------:|---------:|-----------:|
| 2008 |   91.9238 |  93.2046 |    92.9047 |
| 2009 |   92.2236 |  93.2862 |    92.1285 |
| 2010 |   93.2552 |  94.7165 |    93.4207 |
| 2011 |   95.1772 |  96.7132 |    96.8332 |
| 2012 |   97.064  |  98.604  |    99.5189 |
| 2013 |   98.5364 |  99.4547 |    99.7919 |
| 2014 |   99.4445 |  99.9597 |    99.5142 |
| 2015 |  100      | 100      |   100      |
| 2016 |  100.467  | 100.184  |   100.608  |
| 2017 |  101.975  | 101.216  |   101.984  |
| 2018 |  103.765  | 103.09   |   102.998  |
| 2019 |  105.237  | 104.231  |   103.346  |
| 2020 |  105.801  | 104.729  |   103.333  |

---

## get_inflation_rate
Get the inflation rate of a variety of countries: the percentage change in the Consumer Price Index (CPI), how fast prices rise.

The inflation rate is the percentage change in the Consumer Price Index (CPI): how fast the prices consumers pay for goods and services rise.

Every country comes from its most current source, each republishing the national consumer price index.

Next to all items, the inflation can be that of the core index (all items less energy and food; Eurostat also leaves out alcohol and tobacco) or of a component: energy, food (Eurostat includes alcohol and tobacco, the BLS does not), goods, services and, for the United States, shelter.

A horizon annualizes the inflation over fewer months, such as the three and six-month annualized rates of the inflation momentum.

The monthly rate is the annual rate of change for every month, the yearly rate the Global Macro Database's annual figure and the annualized rate the change over a horizon of h months. The formula is as follows:

$$
\text{Monthly Inflation Rate} = \frac{\text{CPI}}{\text{CPI}_{t-12}} - 1
$$

$$
\text{Yearly Inflation Rate} = \frac{\text{CPI}}{\text{CPI}_{t-1}} - 1
$$

$$
\text{Annualized Inflation Rate} = \left(\frac{\text{Price Index}}{\text{Price Index}_{t-h}}\right)^{12/h} - 1
$$

Where CPI(t-12) is the index 12 months earlier, CPI(t-1) the index a year earlier on yearly data and Price Index(t-h) the index h months earlier.

The rate is a decimal fraction (0.041166 for 4.1166%), like every other rate in the Finance Toolkit.

Core inflation leaves out the prices of energy and food. Year-on-year rates react to base effects: a large price jump a year earlier lowers today's rate once it drops out of the comparison.

**Also known as:** CPI inflation, headline inflation, core inflation, PCE inflation, core PCE, PCE deflator.

**References:**

- paper | [Federal Open Market Committee, Statement on Longer-Run Goals and Monetary Policy Strategy](https://www.federalreserve.gov/monetarypolicy/files/FOMC_LongerRunGoals.pdf){:target="_blank"}
- source | Eurostat, [HICP, monthly data (annual rate of change)](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table){:target="_blank"} (`prc_hicp_minr`)
- source | Office for National Statistics, [CPI annual rate 00: all items](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7g7/mm23){:target="_blank"} (D7G7)
- source | Statistics Bureau of Japan, [Consumer Price Index, all items](https://www.stat.go.jp/data/cpi/){:target="_blank"} (zmiYYYYaa)
- source | Bank for International Settlements, [Consumer prices](https://data.bis.org/topics/CPI){:target="_blank"} (WS_LONG_CPI)
- source | International Monetary Fund, [Consumer Price Index, year-over-year change](https://data.imf.org/en/datasets/IMF.STA:CPI){:target="_blank"} (CPI, YOY_PCH_PA_PT)
- source | U.S. Bureau of Labor Statistics, [CPI-U, all items and components, not seasonally adjusted](https://data.bls.gov/timeseries/CUUR0000SA0){:target="_blank"} (CUUR0000SA0, CUUR0000SA0L1E, CUUR0000SA0E, CUUR0000SAF1, CUUR0000SAC, CUUR0000SAS, CUUR0000SAH1)
- source | FRED (Federal Reserve Bank of St. Louis), [CPI-U, all items and components, not seasonally adjusted](https://fred.stlouisfed.org/series/CPIAUCNS){:target="_blank"} (CPIAUCNS, CPILFENS, CPIENGNS, CPIUFDNS, CUUR0000SAC, CUUR0000SAS, CUUR0000SAH1)
- source | FRED (Federal Reserve Bank of St. Louis), [CPI-U, all items and core, seasonally adjusted](https://fred.stlouisfed.org/series/CPIAUCSL){:target="_blank"} (CPIAUCSL, CPILFESL)
- source | U.S. Bureau of Labor Statistics, [CPI-U, all items and core, seasonally adjusted](https://data.bls.gov/timeseries/CUSR0000SA0){:target="_blank"} (CUSR0000SA0, CUSR0000SA0L1E)
- source | U.S. Bureau of Economic Analysis, [PCE and core PCE price indices](https://apps.bea.gov/national/Release/TXT/NipaDataM.txt){:target="_blank"} (DPCERG, DPCCRG)
- source | Global Macro Database, [Inflation rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (infl)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data), "yearly"
(yearly data). Defaults to None, which is the monthly data.
- <u>measure (str, optional):</u> The basket of the index. Options are: "all" (all items), "core" (all items less
food and energy), "energy" (energy), "food" (food), "goods" (goods), "services" (services), "shelter"
(shelter, United States only), "pce" (the PCE price index, United States only), "core_pce" (the PCE
price index excluding food and energy, United States only). Other measures than "all" are monthly.
Defaults to "all".
- <u>horizon (int, optional):</u> The number of months the inflation is measured over and annualized, from 1 to
12. A horizon below 12 is monthly and for the United States (the measures "all", "core", "pce" and
"core_pce"), as it needs a seasonally adjusted index. Defaults to 12, the year-over-year rate.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Inflation Rate.

**Notes:**

- By default the data is monthly. Countries that publish their consumer prices quarterly, such as Australia
and New Zealand, have a value in the last month of each quarter only.
- The rates are the sources' own figures (published in percent and divided by 100 here), except for Japan,
which is calculated from the Statistics Bureau of Japan's CPI, and the US months the BLS has published after
the BIS, which are calculated from the BLS's CPI-U.
- The BLS series, not seasonally adjusted and seasonally adjusted, cover the last three years without a FRED
API key; with one, the full history comes through FRED.
- The years of the Global Macro Database that are IMF World Economic Outlook projections are only included on
request; by default a series ends with its last observation.
- On yearly data a warning names the years in the date range where the index repeats the value of the year
before (carried forward by the source, such as Germany's 1913 and 1914, so their inflation is 0 by
construction) and the hyperinflations (prices rising more than tenfold in a year), after which the yearly
average still rises sharply even when a currency reform ended them within the year.
- For the United States the inflation can also be that of the price index of personal consumption expenditures
(PCE), the measure the Federal Reserve's 2% target refers to, and of PCE excluding food and energy (core PCE).
They come from the Bureau of Economic Analysis (NIPA table 2.8.4, chain-type, seasonally adjusted, 2017 = 100,
monthly from 1959). PCE covers what households and the non-profits serving them buy and what is bought on
their behalf (such as medical care paid by insurers and the government), with weights that follow spending
each month, so it usually runs a few tenths of a percentage point below CPI inflation (U.S. Bureau of Economic
Analysis, NIPA Handbook, chapter 5, "Personal Consumption Expenditures").
- Statistical offices publish the inflation rate monthly as the annual rate of change, the change in prices over
the last twelve months.
- Eurostat publishes the harmonised index (HICP) for the euro area and the European Economic Area, including the
flash estimate at the end of the month itself. The Office for National Statistics publishes the CPI of the
United Kingdom and the Statistics Bureau of Japan that of Japan (from 2016). The Bank for International
Settlements (BIS) covers around sixty other countries, including the United States, China, India and Brazil, and
the IMF around a hundred more. The US index of the BIS is the CPI-U of the Bureau of Labor Statistics (BLS)
rebased to 2010 = 100, which the BIS publishes a few days after the BLS; the months the BLS has published since
are added to it, so a release appears the same day. Yearly data comes from the Global Macro Database (GMDB),
whose yearly index is chained across currency reforms and redenominations, in today's currency.
- The components of the inflation rate are monthly, from Eurostat for the euro area and the European Economic Area
and from the BLS for the United States (the CPI-U, not seasonally adjusted, 1982-84 = 100, with the full history
through FRED). Other countries have all items only.
- The annualized inflation rate of a horizon needs seasonally adjusted indices: the PCE indices and, for all items
and the core index, the seasonally adjusted US CPI-U of the BLS (with the full history through FRED). Other
countries publish indices that are not seasonally adjusted, whose seasonal pattern the annualization would
compound, so they are left out with a warning.
- The Eurostat inflation figures are the harmonised index (HICP), which differs from national CPIs, for example in
leaving out the costs of owner-occupied housing.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2003-01-01', end_date='2009-03-01')

economics.get_inflation_rate(countries=['Germany', 'France', 'Portugal'], period='yearly')
```

Which returns:

|      |   Germany |   France |   Portugal |
|:-----|----------:|---------:|-----------:|
| 2003 |    0.0107 |   0.0217 |     0.0324 |
| 2004 |    0.0177 |   0.0234 |     0.0251 |
| 2005 |    0.0195 |   0.0189 |     0.0213 |
| 2006 |    0.0177 |   0.0189 |     0.0305 |
| 2007 |    0.0229 |   0.016  |     0.0242 |
| 2008 |    0.0275 |   0.0316 |     0.0265 |
| 2009 |    0.0023 |   0.001  |    -0.009  |

---

## get_underlying_inflation
Get the median CPI and the 16% trimmed-mean CPI of the Federal Reserve Bank of Cleveland: how fast US prices rise once the components with the most extreme price changes of the month are set aside, monthly from 1983.

Underlying inflation is how fast prices rise once the price changes that are most extreme in a month are set aside. Core inflation leaves out food and energy by decision; the median CPI and the 16% trimmed-mean CPI of the Federal Reserve Bank of Cleveland leave out whatever moved most in the month. They cover US consumer prices, monthly from 1983.

The Cleveland Fed publishes each measure as a seasonally adjusted index (December 1982 = 100), from which the changes are calculated. The formula for each change of the index I in month t is as follows:

$$
\text{Year over Year} = \frac{I_{t}}{I_{t-12}} - 1
$$

$$
\text{Monthly} = \frac{I_{t}}{I_{t-1}} - 1
$$

$$
\text{Annualized} = \left(\frac{I_{t}}{I_{t-1}}\right)^{12} - 1
$$

A trimmed mean below the headline CPI points to large increases, such as in energy or food, having lifted the headline, and one above it points to large decreases having pulled it down. The annualized change compounds one month's move over twelve months and is very sensitive to a single month, so read the year over year change for the trend.

**Also known as:** median CPI, trimmed-mean CPI, Cleveland Fed median CPI, underlying inflation, trend inflation.

**References:**

- paper | Bryan, M. F., & Cecchetti, S. G. (1994). Measuring Core Inflation. In N. G. Mankiw (Ed.), Monetary Policy (pp. 195-219). University of Chicago Press. [https://www.nber.org/papers/w4303](https://www.nber.org/papers/w4303){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [Median Consumer Price Index (Federal Reserve Bank of Cleveland)](https://fred.stlouisfed.org/series/MEDCPIM094SFRBCLE){:target="_blank"} (MEDCPIM094SFRBCLE)
- source | FRED (Federal Reserve Bank of St. Louis), [16% Trimmed-Mean Consumer Price Index (Federal Reserve Bank of Cleveland)](https://fred.stlouisfed.org/series/TRMMEANCPIM094SFRBCLE){:target="_blank"} (TRMMEANCPIM094SFRBCLE)

**Args:**

- <u>change (str, optional):</u> The change of the index. Options are: "year_over_year" (the change on the same
month a year earlier), "monthly" (the change on the month before, the figure the Cleveland Fed leads
with), "annualized" (the change on the month before at an annual rate). Defaults to "year_over_year".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history from 1983, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The inflation as decimals, indexed by month with the columns "Median CPI" and "16%
Trimmed-Mean CPI".

**Notes:**

- The data is the Federal Reserve Bank of Cleveland's, retrieved from FRED, which republishes it with
attribution to the Cleveland Fed; it requires a FRED API key.
- Every month the Cleveland Fed ranks the monthly price changes of the components of the Consumer Price Index by
size, each with its expenditure weight in the CPI. The median CPI is the price change of the component at the
middle of the weights, and the 16% trimmed-mean CPI the weighted average of the components left after the 8%
of the weights with the smallest changes and the 8% with the largest are cut off. Bryan and Cecchetti found
such measures to track the trend of inflation better than the CPI and core CPI, as single prices with large
moves (weather, oil, tax changes) no longer drive them.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2026-05-01', end_date='2026-10-31', fred_api_key="your_fred_api_key"
)

economics.get_underlying_inflation()
```

Which returns:

|         |   Median CPI |   16% Trimmed-Mean CPI |
|:--------|-------------:|-----------------------:|
| 2026-05 |       0.0285 |                 0.0291 |
| 2026-06 |       0.0271 |                 0.0263 |
| 2026-07 |       0.0269 |                 0.026  |
| 2026-08 |       0.0258 |                 0.0257 |
| 2026-09 |       0.0261 |                 0.0266 |
| 2026-10 |       0.028  |                 0.0289 |

---

## get_purchasing_power
Get the purchasing power of the currencies of a variety of countries: what 100 units of money at the start of the date range buy in every later period.

Purchasing power is what 100 units of a currency at the start of the date range buy in every later period, in the prices of the start. It falls as consumer prices rise, so 74.29 means that the money has lost a quarter of its value. It is the inverse of the growth in the Consumer Price Index since the first period of the range (see the cumulative consumer price index), on the same monthly sources by default and on the Global Macro Database's annual averages for yearly data.

Money is rarely held as banknotes alone. Deposited at the overnight rate of its currency, compounded day by day (see the cumulative overnight rate), the 100 earns €STR for the Euro Area and its members, SONIA for the United Kingdom, TONA for Japan and SOFR for the United States. The result is the real value of cash, which stays above 100 only when the interest outpaced inflation.

The formula is as follows, with $$\text{CPI}_{\text{Start}}$$ the index in the first period of the date range:

$$
\text{Purchasing Power} = \frac{100 \cdot \text{CPI}_{\text{Start}}}{\text{CPI}}
$$

$$
\text{Purchasing Power of Cash} = \frac{100 \cdot \text{Overnight Rate Growth} \cdot \text{CPI}_{\text{Start}}}{\text{CPI}}
$$

A value of 80 means the money has lost a fifth of its purchasing power since the start of the range, and the cash line shows how much the overnight rate on the same money offset. The cash line stays above 100 only when the interest outpaced inflation, so the gap between the two lines is the share of the loss the deposit rate recovered.

**Also known as:** real value of money, value of money, real value of cash, real return on cash, inflation erosion.

**References:**

- source | Eurostat, [HICP, monthly data (index)](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table){:target="_blank"} (`prc_hicp_minr`)
- source | Office for National Statistics, [CPI index 00: all items](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7bt/mm23){:target="_blank"} (D7BT)
- source | Statistics Bureau of Japan, [Consumer Price Index, all items](https://www.stat.go.jp/data/cpi/){:target="_blank"} (zmiYYYYaa)
- source | Bank for International Settlements, [Consumer prices](https://data.bis.org/topics/CPI){:target="_blank"} (WS_LONG_CPI)
- source | U.S. Bureau of Labor Statistics, [CPI-U, all items and components, not seasonally adjusted](https://data.bls.gov/timeseries/CUUR0000SA0){:target="_blank"} (CUUR0000SA0, CUUR0000SA0L1E, CUUR0000SA0E, CUUR0000SAF1, CUUR0000SAC, CUUR0000SAS, CUUR0000SAH1)
- source | FRED (Federal Reserve Bank of St. Louis), [CPI-U, all items and components, not seasonally adjusted](https://fred.stlouisfed.org/series/CPIAUCNS){:target="_blank"} (CPIAUCNS, CPILFENS, CPIENGNS, CPIUFDNS, CUUR0000SAC, CUUR0000SAS, CUUR0000SAH1)
- source | Global Macro Database, [Consumer price index](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (CPI)
- source | European Central Bank, [Euro short-term rate (€STR)](https://data.ecb.europa.eu/data/datasets/EST){:target="_blank"} (EST/B.EU000A2X2A25.WT)
- source | Bank of England, [Sterling Overnight Index Average (SONIA)](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (IUDSOIA)
- source | Bank of Japan, [Uncollateralized overnight call rate (TONA)](https://www.stat-search.boj.or.jp/index_en.html){:target="_blank"} (FM01, STRDCLUCON)
- source | Federal Reserve Bank of New York, [Secured Overnight Financing Rate](https://www.newyorkfed.org/markets/reference-rates/sofr){:target="_blank"} (SOFR)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data.
Defaults to None, which is every country with a consumer price index, or the
Euro Area, Japan, the United Kingdom and the United States with
overnight_rate=True.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data), "yearly"
(yearly data). Defaults to None, which is the monthly data. The overnight rate is only combined with
the monthly data.
- <u>overnight_rate (bool, optional):</u> Whether the 100 earns the overnight rate of its
currency instead of being held as banknotes. Defaults to False.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The purchasing power of 100 per country.

**Notes:**

- $$\text{CPI}_{\text{Start}}$$ is each country's index in the first period of the date range (its own first period when it
starts later).
- The cash growth starts at 1 on the first day of the range and every month takes it on the last day of the
month, next to the index of that same month (the reference month). The index of a month is published some
weeks after it ends, so the latest months of the cash growth are left out until their index is published
rather than paired with older prices.
- Countries without an overnight rate are left out with a note. A euro member earns €STR over the whole range,
also before it adopted the euro.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2020-01-01', end_date='2026-09-30')

economics.get_purchasing_power(
    countries=['Euro Area', 'Netherlands', 'United States'], overnight_rate=True
).iloc[::12]
```

Which returns:

|         |   Euro Area |   Netherlands |   United States |
|:--------|------------:|--------------:|----------------:|
| 2020-01 |     99.9567 |       99.9567 |        100.124  |
| 2021-01 |     98.5071 |       97.8545 |         98.9891 |
| 2022-01 |     93.1777 |       90.4128 |         92.1353 |
| 2023-01 |     85.9347 |       83.578  |         88.3553 |
| 2024-01 |     86.5277 |       83.8851 |         90.2447 |
| 2025-01 |     87.5091 |       84.4527 |         92.2405 |
| 2026-01 |     87.9163 |       84.4219 |         93.9886 |

---

## get_producer_price_index
Get the Producer Price Index (PPI) of a variety of countries: the average change in the prices domestic producers receive for their output.

The Producer Price Index (PPI) measures the average change in the prices domestic producers receive for their output. It measures cost pressure upstream of the Consumer Price Index (CPI), as far as producers pass rising input costs on to their customers.

Each country's headline index comes monthly from its official publisher: Eurostat (2021 = 100) for the euro area, the European Union and other European countries, the Bureau of Labor Statistics (November 2009 = 100) for the United States and the Bank of Japan (2020 = 100) for Japan.

None of the indices is seasonally adjusted, so changes are best taken year over year (the growth over a lag of 12 on monthly data), as decimals (0.057 for 5.7%). The base year differs per country, so compare growth rather than levels.

The producer price index is what domestic producers receive for their output, so it shows cost pressure upstream. Set a producer rise against the consumer index's change over the same months, since a rise the consumer index has not yet shown has either not been passed on or not reached the shops.

**Also known as:** PPI, wholesale prices, factory gate prices, upstream inflation.

**References:**

- paper | [Eurostat, Short-term business statistics (sts), metadata](https://ec.europa.eu/eurostat/cache/metadata/en/sts_esms.htm){:target="_blank"}
- source | Eurostat, [Producer prices in industry, domestic market, monthly data](https://ec.europa.eu/eurostat/databrowser/view/sts_inppd_m/default/table){:target="_blank"} (`sts_inppd_m`)
- source | FRED (Federal Reserve Bank of St. Louis), [Producer price index, United States](https://fred.stlouisfed.org/series/PPIFID){:target="_blank"} (PPIFID)
- source | U.S. Bureau of Labor Statistics, [Producer price index, United States](https://data.bls.gov/timeseries/WPUFD4){:target="_blank"} (WPUFD4)
- source | Bank of Japan, [Corporate Goods Price Index, producer price index](https://www.stat-search.boj.or.jp/index_en.html){:target="_blank"} (PR01, PRCG20_2200000000)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is quarterly when the
Economics class was initialized with quarterly=True and monthly otherwise.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Producer Price Index per country.

**Notes:**

- The BLS API returns about the last three years; with a FRED API key the full history comes from FRED.
- Quarterly and yearly values are the average of the months, for complete periods only.
- The headline producer price index of each publisher:
- Eurostat for the euro area, the European Union and around 35 European countries:
the industrial producer prices on the domestic market (industry except
construction, sewerage and waste management), indexed to 100 in 2021.
- The Bureau of Labor Statistics for the United States: the PPI for final demand,
indexed to 100 in November 2009, with the full history through FRED, which republishes it.
- The Bank of Japan for Japan: the Corporate Goods Price Index (domestic), indexed
to 100 in 2020, from 1960.
- China is not part of the producer price index: the National Bureau of Statistics of China publishes its producer
prices as changes rather than as an index, and its database refuses automated requests. Its monthly year-on-year
figure is in the economic calendar.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-10-01', end_date='2026-09-30')

economics.get_producer_price_index(
    countries=['United States', 'Euro Area', 'Japan'],
    period='monthly',
    growth=True,
    lag=12,
)
```

Which returns:

|         |   United States |   Euro Area |   Japan |
|:--------|----------------:|------------:|--------:|
| 2025-10 |          0.0284 |     -0.004  |  0.0282 |
| 2025-11 |          0.0314 |     -0.0126 |  0.0281 |
| 2025-12 |          0.0314 |     -0.0204 |  0.0248 |
| 2026-01 |          0.0308 |     -0.021  |  0.0247 |
| 2026-02 |          0.0337 |     -0.0303 |  0.0223 |
| 2026-03 |          0.0429 |      0.0198 |  0.0301 |
| 2026-04 |          0.057  |      0.0493 |  0.0553 |
| 2026-05 |          0.0592 |      0.0586 |  0.068  |
| 2026-06 |          0.0559 |      0.046  |  0.0752 |
| 2026-07 |          0.0494 |      0.0578 |  0.0773 |
| 2026-08 |          0.0561 |      0.083  |  0.0759 |
| 2026-09 |          0.0634 |      0.1113 |  0.0677 |

---

## get_export_price_index
Get the Export Price Index of a variety of countries: the average change in the prices a country's producers receive for the goods they sell abroad.

The Export Price Index measures the average change in the prices a country's producers receive for the goods they sell abroad. Together with the Import Price Index it gives the terms of trade, and it shows how much of a currency move or a foreign price shock exporters pass on.

Each country's index comes monthly from its official publisher: Eurostat (2021 = 100) for the euro area, the European Union and other European countries, the Bureau of Labor Statistics (2000 = 100) for the United States and the Bank of Japan (2020 = 100) for Japan.

None of the indices is seasonally adjusted, so changes are best taken year over year (the growth over a lag of 12 on monthly data), as decimals (0.057 for 5.7%). The base year differs per country, so compare growth rather than levels.

**Also known as:** export prices, XPI.

**References:**

- paper | [Eurostat, Short-term business statistics (sts), metadata](https://ec.europa.eu/eurostat/cache/metadata/en/sts_esms.htm){:target="_blank"}
- source | Eurostat, [Producer prices in industry, non-domestic market, monthly data](https://ec.europa.eu/eurostat/databrowser/view/sts_inppnd_m/default/table){:target="_blank"} (`sts_inppnd_m`)
- source | FRED (Federal Reserve Bank of St. Louis), [Export price index, United States](https://fred.stlouisfed.org/series/IQ){:target="_blank"} (IQ)
- source | U.S. Bureau of Labor Statistics, [Export price index, United States](https://data.bls.gov/timeseries/EIUIQ){:target="_blank"} (EIUIQ)
- source | Bank of Japan, [Corporate Goods Price Index, export price index](https://www.stat-search.boj.or.jp/index_en.html){:target="_blank"} (PR01, PRCG20_2400000000)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is quarterly when the
Economics class was initialized with quarterly=True and monthly otherwise.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Export Price Index per country.

**Notes:**

- The BLS API returns about the last three years; with a FRED API key the full history comes from FRED.
- Quarterly and yearly values are the average of the months, for complete periods only.
- The export price index of each publisher:
- Eurostat for the euro area, the European Union and around 35 European countries:
the industrial producer prices on the non-domestic market (industry except
construction, sewerage and waste management), indexed to 100 in 2021. For the euro area these
include sales to other members.
- The Bureau of Labor Statistics for the United States: the export price index of
all commodities, indexed to 100 in 2000, with the full history through FRED.
- The Bank of Japan for Japan: the export price index in yen, indexed to 100 in 2020, from 1960.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-10-01', end_date='2026-09-30')

economics.get_export_price_index(
    countries=['United States', 'Euro Area', 'Japan'],
    period='monthly',
    growth=True,
    lag=12,
)
```

Which returns:

|         |   United States |   Euro Area |   Japan |
|:--------|----------------:|------------:|--------:|
| 2025-10 |                 |     -0.0052 |  0.0224 |
| 2025-11 |          0.0329 |     -0.0087 |  0.0205 |
| 2025-12 |          0.0341 |     -0.0147 |  0.04   |
| 2026-01 |          0.0251 |     -0.0129 |  0.0494 |
| 2026-02 |          0.038  |     -0.018  |  0.0838 |
| 2026-03 |          0.0564 |      0.0121 |  0.113  |
| 2026-04 |          0.0931 |      0.0323 |  0.1809 |
| 2026-05 |          0.1135 |      0.042  |  0.2057 |
| 2026-06 |          0.0998 |      0.042  |  0.2126 |
| 2026-07 |          0.0812 |      0.0525 |  0.195  |
| 2026-08 |          0.0928 |      0.0623 |  0.1811 |
| 2026-09 |          0.1163 |      0.0747 |  0.1822 |

---

## get_import_price_index
Get the Import Price Index of a variety of countries: the average change in the prices of the goods a country buys from abroad.

The Import Price Index measures the average change in the prices of the goods a country buys from abroad. It shows how foreign price shocks and currency moves reach the domestic economy, ahead of the Producer and Consumer Price Indices.

Each country's index comes monthly from its official publisher: Eurostat (2021 = 100) for the euro area, the European Union and other European countries, the Bureau of Labor Statistics (2000 = 100) for the United States and the Bank of Japan (2020 = 100) for Japan.

None of the indices is seasonally adjusted, so changes are best taken year over year (the growth over a lag of 12 on monthly data), as decimals (0.057 for 5.7%). The base year differs per country, so compare growth rather than levels.

**Also known as:** import prices, MPI.

**References:**

- paper | [Eurostat, Short-term business statistics (sts), metadata](https://ec.europa.eu/eurostat/cache/metadata/en/sts_esms.htm){:target="_blank"}
- source | Eurostat, [Import prices in industry, monthly data](https://ec.europa.eu/eurostat/databrowser/view/sts_inpi_m/default/table){:target="_blank"} (`sts_inpi_m`)
- source | FRED (Federal Reserve Bank of St. Louis), [Import price index, United States](https://fred.stlouisfed.org/series/IR){:target="_blank"} (IR)
- source | U.S. Bureau of Labor Statistics, [Import price index, United States](https://data.bls.gov/timeseries/EIUIR){:target="_blank"} (EIUIR)
- source | Bank of Japan, [Corporate Goods Price Index, import price index](https://www.stat-search.boj.or.jp/index_en.html){:target="_blank"} (PR01, PRCG20_2600000000)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is quarterly when the
Economics class was initialized with quarterly=True and monthly otherwise.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Import Price Index per country.

**Notes:**

- The BLS API returns about the last three years; with a FRED API key the full history comes from FRED.
- Quarterly and yearly values are the average of the months, for complete periods only.
- The import price index of each publisher:
- Eurostat for the euro area, the European Union and around 20 European countries:
the import prices of industrial products (mining, manufacturing and energy
supply), indexed to 100 in 2021. For the euro area these include imports from other members.
- The Bureau of Labor Statistics for the United States: the import price index of
all commodities, indexed to 100 in 2000, with the full history through FRED.
- The Bank of Japan for Japan: the import price index in yen, indexed to 100 in 2020, from 1960.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-10-01', end_date='2026-09-30')

economics.get_import_price_index(
    countries=['United States', 'Euro Area', 'Japan'],
    period='monthly',
    growth=True,
    lag=12,
)
```

Which returns:

|         |   United States |   Euro Area |   Japan |
|:--------|----------------:|------------:|--------:|
| 2025-10 |                 |     -0.0231 | -0.016  |
| 2025-11 |         -0.0007 |     -0.0291 | -0.017  |
| 2025-12 |          0      |     -0.036  |  0.0018 |
| 2026-01 |          0.0021 |     -0.0357 |  0.0072 |
| 2026-02 |          0.0099 |     -0.033  |  0.0283 |
| 2026-03 |          0.0226 |      0.015  |  0.0831 |
| 2026-04 |          0.0452 |      0.0617 |  0.217  |
| 2026-05 |          0.0688 |      0.073  |  0.2642 |
| 2026-06 |          0.0675 |      0.0604 |  0.3042 |
| 2026-07 |          0.0602 |      0.064  |  0.2939 |
| 2026-08 |          0.0674 |      0.0835 |  0.2506 |
| 2026-09 |          0.081  |      0.1072 |  0.2376 |

---

## get_terms_of_trade
Get the terms of trade of a variety of countries: the prices a country receives for its exports relative to the prices it pays for its imports, how many imports a unit of exports buys.

The terms of trade are the prices a country receives for its exports relative to the prices it pays for its imports: how many imports a unit of exports buys. Rising terms of trade raise a country's real income without any change in what it produces. An oil exporter gains when oil prices rise and an energy importer such as the euro area loses, as in 2022.

The formula is as follows:

$$
\text{Terms of Trade} = \frac{\text{Export Price Index}}{\text{Import Price Index}} \cdot 100
$$

The export and import price indices are those of the export price index and the import price index, monthly from each country's official publisher: Eurostat (2021 = 100), the Bureau of Labor Statistics for the United States (2000 = 100) and the Bank of Japan for Japan (2020 = 100). Both indices of a country have the same base year, so the terms of trade are 100 in that year. They cover goods (for Eurostat industrial goods), not services.

A value above 100 means export prices have risen relative to import prices since the base year, so a unit of exports buys more imports, and a fall below 100 costs real income even when output is unchanged. The terms of trade show in the current account and, for commodity exporters, in the exchange rate, so read a fall beside those.

**Also known as:** terms of trade index, TOT, export to import price ratio, net barter terms of trade.

**References:**

- paper | International Monetary Fund (2009). Export and Import Price Index Manual: Theory and Practice. Chapter 18, "Terms of Trade and Real Gross Domestic Income".
- source | Eurostat, [Producer prices in industry, non-domestic market, monthly data](https://ec.europa.eu/eurostat/databrowser/view/sts_inppnd_m/default/table){:target="_blank"} (`sts_inppnd_m`)
- source | FRED (Federal Reserve Bank of St. Louis), [Export price index, United States](https://fred.stlouisfed.org/series/IQ){:target="_blank"} (IQ)
- source | U.S. Bureau of Labor Statistics, [Export price index, United States](https://data.bls.gov/timeseries/EIUIQ){:target="_blank"} (EIUIQ)
- source | Bank of Japan, [Corporate Goods Price Index, export price index](https://www.stat-search.boj.or.jp/index_en.html){:target="_blank"} (PR01, PRCG20_2400000000)
- source | Eurostat, [Import prices in industry, monthly data](https://ec.europa.eu/eurostat/databrowser/view/sts_inpi_m/default/table){:target="_blank"} (`sts_inpi_m`)
- source | FRED (Federal Reserve Bank of St. Louis), [Import price index, United States](https://fred.stlouisfed.org/series/IR){:target="_blank"} (IR)
- source | U.S. Bureau of Labor Statistics, [Import price index, United States](https://data.bls.gov/timeseries/EIUIR){:target="_blank"} (EIUIR)
- source | Bank of Japan, [Corporate Goods Price Index, import price index](https://www.stat-search.boj.or.jp/index_en.html){:target="_blank"} (PR01, PRCG20_2600000000)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is quarterly when the
Economics class was initialized with quarterly=True and monthly otherwise.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average).
Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods.
Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least two years of monthly and three years of quarterly
data before the start date, so a longer window needs an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The terms of trade as an index (100 in the base year of the price indices), a column per
country.

**Notes:**

- The BLS indices cover the last three years without a FRED API key.
- The indices are not seasonally adjusted, which matters little for their ratio.
- Quarterly and yearly values are the ratio of the averages of the months, for complete periods only.
- For the terms of trade, Eurostat covers the euro area, the European Union and around 35 European countries (the
industrial producer prices on the non-domestic market over the import prices of industrial products, both 2021 =
100), the Bureau of Labor Statistics the United States (the export and import price indices of all commodities,
2000 = 100) and the Bank of Japan Japan (in yen, 2020 = 100).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2021-01-01', end_date='2025-12-31')

economics.get_terms_of_trade(
    countries=['Euro Area', 'Germany', 'Spain', 'Japan'], period='yearly'
)
```

Which returns:

|      |   Euro Area |   Germany |    Spain |   Japan |
|:-----|------------:|----------:|---------:|--------:|
| 2021 |     99.9833 |  100      | 100.008  | 89.0671 |
| 2022 |     93.6775 |   92.9962 |  93.4469 | 74.4419 |
| 2023 |     99.769  |  100.381  |  96.8774 | 81.2096 |
| 2024 |    101.58   |  102.155  |  97.3472 | 84.6061 |
| 2025 |    102.809  |  103.835  |  98.9871 | 87.777  |

---

## get_house_prices
Get the house price index of a variety of countries: how the prices of residential property move over time.

A house price index tracks how the prices of residential property move over time. In most cases the nominal index covers the sales of newly-built and existing dwellings, following the recommendations of the RPPI (Residential Property Prices Indices) manual. The real index is the nominal index divided by the consumers' expenditure deflator of each country from the OECD national accounts database, so it shows house prices after inflation.

All indices are based on 2015 = 100.

Two of the OECD's analytical house price indicators value housing against fundamentals. The price-to-income ratio sets house prices against the nominal disposable income per head, and the price-to-rent ratio sets them against rents, the housing counterpart of a price-earnings ratio. Both are indices with 2015 = 100, so a value of 120 means housing is 20% more expensive relative to incomes or rents than in 2015, and a ratio far above its long-term average means housing is expensive against its own history.

The formula for each ratio is as follows, with Income Index the nominal disposable income per head index:

$$
\text{Price to Income Ratio} = \frac{\text{Nominal House Price Index}}{\text{Income Index}} \cdot 100
$$

$$
\text{Price to Rent Ratio} = \frac{\text{Nominal House Price Index}}{\text{Rent Price Index}} \cdot 100
$$

A nominal index that rises while the real one stays flat means inflation accounts for the whole move, since the real index is the nominal one divided by the consumer deflator.

**Also known as:** real estate prices, property prices, housing index, price to income ratio, price to rent ratio, housing affordability, housing valuation.

**References:**

- paper | [OECD, Housing prices](https://www.oecd.org/en/data/indicators/housing-prices.html){:target="_blank"}
- source | OECD, [Analytical house prices indicators, nominal and real house prices and the price-to-income and price-to-rent ratios](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_AN_HOUSE_PRICES%40DF_HOUSE_PRICES&df[ag]=OECD.ECO.MPD){:target="_blank"} (DSD_AN_HOUSE_PRICES@DF_HOUSE_PRICES, HPI, RHP, HPI_YDH, HPI_RPI)
- source | Bank for International Settlements, [Selected residential property prices, China](https://data.bis.org/topics/RPP){:target="_blank"} (WS_SPP)
- source | Global Macro Database, [House price index, nominal and real](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (HPI, rHPI)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>quarterly (bool &#124; None, optional):</u> Whether to return the quarterly data (True) or the
annual data (False). Defaults to None, which returns the quarterly data, the
highest frequency the OECD publishes.
- <u>inflation_adjusted (bool, optional):</u> Whether to return the inflation adjusted data or the nominal data.
Defaults to False.
- <u>measure (str, optional):</u> The measure. Options are: "index" (the house price index), "price_to_income"
(the price-to-income ratio), "price_to_rent" (the price-to-rent ratio). The ratios come from the
OECD and are the same in real terms, so they do not take inflation_adjusted. Defaults to "index".
- <u>gmdb_source (bool &#124; None, optional):</u> Whether to get the data from the Global Macro Database (GMDB),
which is annual. Defaults to None, which uses the OECD for quarterly data and the GMDB for
annual data; asking for the GMDB together with quarterly data logs a warning.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the House Prices.

**Notes:**

- By default the data is quarterly, from the OECD. Without quarterly data the data is annual from the GMDB,
unless the OECD is chosen as the source (also when the Economics class was initialized that way), which
takes the annual data from the OECD.
- The ratios are the columns Price-to-Income Ratio and Price-to-Rent Ratio, from the OECD dataflow
`DSD_AN_HOUSE_PRICES@DF_HOUSE_PRICES`.
- The OECD publishes both house price indices, seasonally adjusted, and is the only source with quarterly data.
Annual data comes from the Global Macro Database (GMDB), unless the OECD is chosen as the source. China's index
comes from the Bank for International Settlements instead: the National Bureau of Statistics' prices of newly
built homes in 70 cities (nominal, or deflated by consumer prices), rebased to 2015 = 100. The OECD's own index
for China kept rising while these prices fell.
- The price-to-income and price-to-rent ratios cover the OECD's members and some partner countries, quarterly or
annual, and not the countries of the GMDB or the BIS.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date='2023-12-31')

economics.get_house_prices(
    countries=['Japan', 'Netherlands', 'Ireland'],
    quarterly=False,
    inflation_adjusted=True
)
```

Which returns:

|      |   Japan |   Netherlands |   Ireland |
|:-----|--------:|--------------:|----------:|
| 2015 | 100     |       100     |   100     |
| 2016 | 102.645 |       106.044 |   108.503 |
| 2017 | 104.009 |       113.945 |   120.785 |
| 2018 | 105.604 |       122.047 |   128.926 |
| 2019 | 106.087 |       126.665 |   128.744 |
| 2020 | 107.773 |       135.898 |   130.088 |
| 2021 | 115.407 |       156.892 |   144.681 |
| 2022 | 121.069 |       150.691 |   145.71  |
| 2023 | 119.632 |       145.341 |   141.362 |

---

## get_rent_prices
Get the housing rent price index of a variety of countries: how the prices paid for renting residential property move over time.

The housing rent price index tracks how the prices paid for renting residential property move over time. It answers how the cost of housing develops for tenants, and, set against house prices, whether buying a home has become more or less expensive than renting one. Together with the house price index it is a key input into measures such as the price to rent ratio.

The OECD publishes it in its analytical house price database from the rent component of each country's consumer price index, seasonally adjusted, as an index with 2015 = 100, quarterly (the default) or yearly.

Rising rents show tight housing markets, where demand from new households and migration outpaces the supply of homes, and they feed directly into consumer price inflation, where housing has a large weight. When house prices rise much faster than rents, the price to rent ratio climbs, which means buyers pay more for the same housing services, either because they expect further price gains or because low mortgage rates make owning cheaper; a ratio far above its long-run average points to house prices that rents do not support. The index compares with its own history, with house prices and with the consumer price index.

**Also known as:** rental prices, housing costs, rent index.

**References:**

- paper | [OECD, Housing prices](https://www.oecd.org/en/data/indicators/housing-prices.html){:target="_blank"}
- paper | Ambrose, B. W., Coulson, N. E. and Yoshida, J. (2015). "The Repeat Rent Index." Review of Economics and Statistics, 97(5), 939-950.
- paper | Adams, B., Loewenstein, L., Montag, H. and Verbrugge, R. J. (2023). "Disentangling Rent Index Differences: Data, Methods, and Scope." Federal Reserve Bank of Cleveland Working Paper 22-38R.
- source | OECD, [Analytical house prices indicators, rent prices](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_AN_HOUSE_PRICES%40DF_HOUSE_PRICES&df[ag]=OECD.ECO.MPD){:target="_blank"} (DSD_AN_HOUSE_PRICES@DF_HOUSE_PRICES, RPI)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>quarterly (bool &#124; None, optional):</u> Whether to return the quarterly data (True) or the
annual data (False). Defaults to None, which returns the quarterly data, the
highest frequency the OECD publishes.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Rent Prices.

**Notes:**

- The rent price index measures the rents that all tenants pay, most of whom are in existing leases, rather than
the rents agreed on new leases, so it lags the market: Ambrose, Coulson and Yoshida (2015) find that rent
indices built from repeated rents on the same units move differently from the official measures, and Adams,
Loewenstein, Montag and Verbrugge (2023) show that an index of rents on new leases leads the consumer price
index measure of rents. Regulated and social housing rents, which change by rule rather than with the market,
carry large weights in some countries, and quality changes of the housing stock are hard to separate from
price changes. The level of 100 is each country's 2015 average, so the index does not compare rent levels
across countries.
- Close relatives are the house prices, including their price to rent and price to income ratios, the consumer
price index, the inflation rate and the housing starts.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2015-01-01', end_date='2023-12-31')

economics.get_rent_prices(
    countries=['Turkey', 'United States', 'United Kingdom'],
    quarterly=False)
```

Which returns:

|      |   Turkey |   United States |   United Kingdom |
|:-----|---------:|----------------:|-----------------:|
| 2015 |  100     |         100     |          100     |
| 2016 |  108.66  |         103.773 |          101.725 |
| 2017 |  118.577 |         107.731 |          102.699 |
| 2018 |  130.041 |         111.627 |          103.174 |
| 2019 |  143.185 |         115.765 |          103.924 |
| 2020 |  156.574 |         119.382 |          105.399 |
| 2021 |  172.625 |         122.062 |          107.148 |
| 2022 |  221.217 |         129.426 |          110.897 |
| 2023 |  405.025 |         139.72  |          117.271 |

---

## get_commercial_real_estate_prices
Get the year-on-year growth of commercial real estate prices of around twenty economies: how the prices of offices, retail, industrial and apartment buildings change.

Commercial real estate prices are the prices of offices, retail, industrial and apartment buildings, as distinct from residential house prices (see the house prices, a different asset class and market). Their year-on-year growth, in nominal terms, shows how this market moves.

The prices come from the commercial property price indices the Bank for International Settlements collects from national sources, for around twenty economies: the euro area, the United States (from 1945), Japan, Denmark, the Netherlands, Germany, France, Spain and around ten more.

The commercial property price indices are transaction-based indices rather than the appraisal-smoothed indices of institutional benchmarks such as the NCREIF Property Index, which is not freely available anywhere. Appraisals lag and smooth market values (Geltner, 1993), so expect more volatility and less autocorrelation than an appraisal-based series would show.

The growth is over a year, so a positive value means commercial property costs more than a year earlier. The national indices differ in method and coverage, so the direction of the growth is more comparable across countries than the size of a move.

**Also known as:** commercial property price index, CRE price index.

**References:**

- paper | Geltner, D. (1993). "Estimating Market Values from Appraised Values without Assuming an Efficient Market." Journal of Real Estate Research, 8(3), 325-345.
- source | Bank for International Settlements, [Commercial property prices](https://data.bis.org/topics/CPP){:target="_blank"} (WS_CPP)
- source | FRED (Federal Reserve Bank of St. Louis), [Commercial Real Estate Prices for United States](https://fred.stlouisfed.org/series/COMREPUSQ159N){:target="_blank"} (COMREPUSQ159N)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The quarterly change in commercial real estate prices on a year
earlier, as a decimal fraction, with a column per country.

**Notes:**

- Per country the commercial property price index is a nominal one of commercial property, preferably of all
commercial property in the whole country. The United Arab Emirates and Argentina publish prices per square metre
rather than an index, so they have no column. When a FRED API key is set on the Economics class, the United
States comes from FRED's series sourced from the IMF's Financial Soundness Indicators instead.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-01-01', end_date="2025-12-31")

economics.get_commercial_real_estate_prices(countries=['United States', 'Euro Area', 'Japan', 'Germany'])
```

Which returns:

|        |   United States |   Euro Area |   Japan |   Germany |
|:-------|----------------:|------------:|--------:|----------:|
| 2025Q1 |         -0.027  |      0.0232 |  0.0289 |    0.0221 |
| 2025Q2 |         -0.0494 |      0.0331 |  0.0197 |    0.0266 |
| 2025Q3 |          0.0209 |      0.0173 |  0.0222 |    0.0264 |
| 2025Q4 |          0.0109 |      0.0189 |  0.0104 |    0.0207 |

---

## get_commodity_prices
Get the World Bank's monthly commodity prices from 1960 (The Pink Sheet): the average price of each month in US dollars of around seventy commodities.

The World Bank's Pink Sheet is the monthly history of commodity prices from 1960: the average price of each month, in US dollars, of around seventy commodities.

Deflated with a country's prices, the prices are in real terms: in the money of the latest month of that country's consumer price index up to the end date, so that the gold price of 1980 can be compared with today's.

The prices can also be in another currency than the US dollar, such as the euro, the pound sterling, the yen, the Swiss franc or the renminbi. Each month's average price is converted at the average exchange rate of the same month, so that both cover the same days. The same units then hold in that currency (euros per barrel, euro cents per sheet of plywood), except for the Natural gas index, which is not converted.

The formula is as follows, with $$\text{CPI}_{\text{Latest}}$$ the index of the latest month:

$$
\text{Price in Currency} = \text{Price in US Dollars} \cdot \text{Exchange Rate}
$$

$$
\text{Real Price} = \frac{\text{Price} \cdot \text{CPI}_{\text{Latest}}}{\text{CPI}}
$$

Where the Exchange Rate is the average of the month in units of the currency per US dollar (e.g. 0.854 euro per US dollar, an EUR/USD rate of 1.171) and the Price is the price in US dollars, or in the currency when one is given.

Compare a commodity with its own history, since the units differ and the levels cannot be set against each other. A real price well above its own long-run range says the commodity is dear in today's money, and the Pink Sheet's monthly averages smooth out the spikes within a month.

**Also known as:** Pink Sheet, commodity price history, long-run gold price, real gold price, real oil price, inflation-adjusted commodity prices, oil price in euros, gold price in local currency.

**References:**

- source | World Bank, [Commodity Price Data (The Pink Sheet), monthly prices](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (CMO-Historical-Data-Monthly)
- source | Bank for International Settlements, [US dollar exchange rates, monthly averages](https://data.bis.org/topics/XRU){:target="_blank"} (WS_XRU)
- source | Eurostat, [HICP, monthly data (index)](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table){:target="_blank"} (`prc_hicp_minr`)
- source | Office for National Statistics, [CPI index 00: all items](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7bt/mm23){:target="_blank"} (D7BT)
- source | Statistics Bureau of Japan, [Consumer Price Index, all items](https://www.stat.go.jp/data/cpi/){:target="_blank"} (zmiYYYYaa)
- source | Bank for International Settlements, [Consumer prices](https://data.bis.org/topics/CPI){:target="_blank"} (WS_LONG_CPI)
- source | U.S. Bureau of Labor Statistics, [CPI-U, all items and components, not seasonally adjusted](https://data.bls.gov/timeseries/CUUR0000SA0){:target="_blank"} (CUUR0000SA0, CUUR0000SA0L1E, CUUR0000SA0E, CUUR0000SAF1, CUUR0000SAC, CUUR0000SAS, CUUR0000SAH1)
- source | FRED (Federal Reserve Bank of St. Louis), [CPI-U, all items and components, not seasonally adjusted](https://fred.stlouisfed.org/series/CPIAUCNS){:target="_blank"} (CPIAUCNS, CPILFENS, CPIENGNS, CPIUFDNS, CUUR0000SAC, CUUR0000SAS, CUUR0000SAH1)

**Args:**

- <u>commodity (str &#124; list[str] &#124; None, optional):</u> The commodities, e.g. "Gold" or
["Gold", "Crude oil Brent"], as named by the World Bank without commas ("Crude
oil, Brent" is "Crude oil Brent"), in any casing. Defaults to None, which
returns all of them.
- <u>currency (str &#124; None, optional):</u> The ISO 4217 code of the currency to express
the prices in, e.g. "EUR", "GBP", "JPY", "CHF" or "CNY", converted at the BIS
average exchange rate of each month. Defaults to None, which keeps the US
dollar prices of the World Bank ("USD" does the same).
- <u>deflate_with (str &#124; None, optional):</u> The country whose consumer price index the
prices are deflated with, after the conversion into currency, e.g. "United
States" for US dollar prices or "Euro Area" for euro prices. Defaults to None,
which returns nominal prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>growth (bool, optional):</u> Whether to calculate the growth. Defaults to False.
- <u>lag (int, optional):</u> The lag in months for the growth, e.g. 12 for the change
over a year. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result.
Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The monthly prices with a column per commodity.

**Notes:**

- World Bank, "Commodity Markets: The Pink Sheet", monthly prices, licensed under
CC BY 4.0.
- The prices are monthly averages: a peak within a month, such as gold's $850 London
fix of 21 January 1980, is higher than the average of its month.
- BIS, "Bilateral exchange rates" (`WS_XRU`), the monthly averages (collection A) in
units of national currency per US dollar. A price converted at the rate of the end of
each month, or at the latest rate, differs from it by the move of the currency within
the month.
- A currency is converted for the months the BIS has a rate for: from June 1974 for
the euro (the BIS euro area series) and from the start of its BIS history for the
others; earlier months are NaN.
- A month after the latest month of the consumer price index, which is published a few weeks late, keeps its
nominal price, and a month the consumer price index skipped has no real price.
- A month without an exchange rate, such as the latest month before the BIS publishes its average a few days
after the month ends, has no price in the currency (NaN), and a warning names those months.
- The units are those of the World Bank: US dollars per barrel ($/bbl) for crude oil, per million British
thermal units ($/mmbtu) for natural gas, per troy ounce ($/troy oz) for gold, silver and platinum, per metric
ton ($/mt) for coal, base metals, grains, oils and fertilizers, per kilogram ($/kg) for cocoa, coffee, tea,
sugar, meat, fruit, cotton and rubber, per dry metric ton unit ($/dmtu) for iron ore, per cubic meter for logs
and sawnwood and cents per sheet for plywood. The Natural gas index is an index (2010=100).
- Prices that are both converted and deflated are converted first and deflated after, so the deflating country
is the country whose money the currency is: euros deflated with the Euro Area give prices in euros of the
latest month of the euro area consumer price index.
- The commodities of the World Bank's Pink Sheet include crude oil (Brent, WTI, Dubai), natural gas, coal, gold,
silver, platinum, copper, aluminum, iron ore, nickel, zinc, grains, softs and fertilizers. Futures prices from
exchanges reach back to 2000 at most, which leaves out the commodity booms and busts of the 1970s and 1980s,
such as gold's peak of January 1980 and the oil shocks.
- The exchange rates to convert commodity prices come from the Bank for International Settlements (BIS), which
publishes the monthly averages of around 130 currencies against the US dollar from the central banks (the euro
as the euro area series, from June 1974).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="2025-10-01", end_date="2026-10-31")

economics.get_commodity_prices(commodity=["Crude oil Brent", "Gold"], currency="EUR")
```

Which returns:

|         |   Crude oil Brent |    Gold |
|:--------|------------------:|--------:|
| 2025-10 |           55.6312 | 3489.2  |
| 2025-11 |           55.017  | 3535.45 |
| 2025-12 |           53.551  | 3680.24 |
| 2026-01 |           56.9133 | 4049.53 |
| 2026-02 |           60.133  | 4245.68 |
| 2026-03 |           89.7212 | 4201.41 |
| 2026-04 |          102.854  | 4032.99 |
| 2026-05 |           92.0936 | 3929.61 |
| 2026-06 |           74.1506 | 3671.06 |
| 2026-07 |           73.0464 | 3567.36 |
| 2026-08 |           78.4106 | 3804.94 |
| 2026-09 |          101.456  | 3751.61 |
| 2026-10 |          111.593  | 3664.7  |

---

## get_exchange_rates
Get the exchange rates of a variety of countries: the price of one US dollar in each national currency.

An exchange rate is the price of one currency in another. Here it is the price of one US dollar in each national currency, the way most exchange rates are quoted. It answers how much of its own currency a country needs to buy a dollar, which sets the value of its trade, its foreign debt and its foreign investments.

A rise means the national currency weakens against the dollar, as more of it is needed to buy one dollar, and a fall that it strengthens. A weaker currency makes a country's exports cheaper abroad and its imports dearer at home, raises the burden of debt in dollars, and raises the value of foreign assets in national currency. A rate compares with its own history, in percentage changes, and against inflation differentials: purchasing power parity holds that, over long periods, exchange rates move to offset differences in inflation.

An average exchange rate and an end-of-period exchange rate answer different questions: the average fits flows such as trade and income over a period, the end-of-period rate stocks such as debt and reserves at a date, and in a period of sharp moves the two differ widely.

**Also known as:** currency exchange, FX rates, foreign exchange rates.

**References:**

- paper | [OECD, Exchange rates](https://www.oecd.org/en/data/indicators/exchange-rates.html){:target="_blank"}
- paper | Meese, R. A. and Rogoff, K. (1983). "Empirical Exchange Rate Models of the Seventies: Do They Fit Out of Sample?" Journal of International Economics, 14(1-2), 3-24.
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Bank for International Settlements, [US dollar exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} (WS_XRU)
- source | Global Macro Database, [Exchange rate against the US dollar](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (USDfx)
- source | OECD, [Financial market statistics, exchange rates](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_FINMARK&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_FINMARK, CC)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "daily" (daily data),
"weekly" (weekly data), "monthly" (monthly data), "quarterly" (quarterly data), "yearly"
(yearly data). Defaults to None, which is quarterly when the Economics class
was initialized with quarterly=True and otherwise the highest frequency available: daily.
- <u>gmdb_source (bool &#124; None, optional):</u> Whether to get the data from the Global Macro Database (GMDB).
Defaults to None, which uses the GMDB for yearly data when gmdb_source is True on the Economics class (its default) and the OECD otherwise.
- <u>end_of_period (bool, optional):</u> Whether to return the rate at the end of each month,
quarter or year instead of its average. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Exchange Rates.

**Notes:**

- The OECD source omits the United States itself, since the rate is trivially 1, whereas the GMDB source
carries it as 1.0. Only the OECD source supports monthly and quarterly frequency; the GMDB is annual only, so
the period has no effect when it is the source.
- The BIS rates need no API key. Weekly and quarterly or yearly end-of-period rates take the last observation
of each period.
- A rate against the dollar mixes the country's own news with the dollar's moves against every currency, so a
rise in all rates at once points to a stronger dollar rather than to weak economies; the real effective
exchange rate removes both the dollar and inflation. Currency reforms that replace an old currency by a new
one, and fixed or managed rates that jump when they are abandoned, break long histories, and official rates
can differ from the rates paid in parallel markets under capital controls.
- Close relatives are the real effective exchange rate, the foreign exchange reserves, the terms of trade, the
current account balance and the inflation rate.
- The OECD publishes exchange rates as averages over each month, quarter or year and the Global Macro Database
(GMDB) the averages over each year, both in national currency per US dollar. The Bank for International
Settlements (BIS) publishes daily rates for around 80 currencies, with history back to 1945 for some, and the
rates at the end of each month for around 130, back to the 1950s for most. Its rates give daily and weekly data
and the rate at the end of each month, quarter or year (end of period). The United States itself has no rate
against the dollar.
- Over shorter horizons exchange rates are hard to forecast: Meese and Rogoff (1983) find that the structural
exchange rate models of the time did not forecast better than a random walk out of sample.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2000-01-01', end_date='2010-12-31')

economics.get_exchange_rates(countries=['Japan', 'Indonesia', "China"], period='yearly')
```

Which returns:

|      |    Japan |   Indonesia |   China |
|:-----|---------:|------------:|--------:|
| 2000 | 107.746  |     8401.53 |  8.2771 |
| 2001 | 121.409  |    10252.9  |  8.277  |
| 2002 | 125.138  |     9315.13 |  8.277  |
| 2003 | 115.929  |     8570.07 |  8.277  |
| 2004 | 108.158  |     8945.34 |  8.2777 |
| 2005 | 110.181  |     9714.85 |  8.1924 |
| 2006 | 116.307  |     9170.49 |  7.9737 |
| 2007 | 117.774  |     9138.88 |  7.6063 |
| 2008 | 103.444  |     9682.61 |  6.9485 |
| 2009 |  93.5426 |    10397.6  |  6.8311 |
| 2010 |  87.7075 |     9082.76 |  6.7678 |

---

## get_real_effective_exchange_rate
Get the Real Effective Exchange Rate (REER) of a variety of countries from the Global Macro Database (GMDB): the value of a currency against those of its trading partners, adjusted for inflation.

The Real Effective Exchange Rate (REER) is the value of a currency against those of its trading partners, weighted by trade and adjusted for inflation. It answers whether a country's goods and services have become dearer or cheaper against those of its competitors, the summary measure of its price competitiveness.

Unlike a simple bilateral exchange rate, it captures a currency's overall competitiveness.

The Global Macro Database (GMDB) publishes it as an annual index with 2015 = 100 for every country.

A rising REER means a country's exports become more expensive (and its imports cheaper) relative to its trading partners after accounting for inflation differentials, and a falling REER the opposite. A real appreciation can come from a stronger nominal currency or from inflation above that of trading partners, as in a country that keeps a fixed exchange rate while its prices rise faster. The index compares with its own history: a level far above its long-run average suggests a currency that is expensive in real terms, and a lasting real appreciation tends to weigh on exports and the trade balance with a lag.

**Also known as:** REER, trade-weighted exchange rate, currency competitiveness index.

**References:**

- paper | Chinn, M. D. (2006). "A Primer on Real Effective Exchange Rates: Determinants, Overvaluation, Trade Flows and Competitive Devaluation." Open Economies Review, 17(1), 115-143.
- paper | Klau, M. and Fung, S. S. (2006). "The New BIS Effective Exchange Rate Indices." BIS Quarterly Review, March 2006: [https://www.bis.org/publ/qtrpdf/r_qt0603e.pdf](https://www.bis.org/publ/qtrpdf/r_qt0603e.pdf){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Real effective exchange rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (REER)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Real Effective Exchange Rate

**Notes:**

- The level of 100 of the real effective exchange rate is the 2015 average of each country, so two countries'
indices do not show which currency is more overvalued, only how each has moved since. The choice of price
index changes the result: consumer prices include non-traded services and taxes, while unit labour costs or
export prices track competitiveness in traded goods more closely. Trade weights from one period age as trade
patterns shift, for example as a new competitor grows, and countries whose trade is mostly in commodities
priced in US dollars are less affected by their REER than the index suggests. Annual averages hide large moves
within the year.
- Close relatives are the exchange rates, the terms of trade, the current account balance, the exports and
imports, the unit labour costs and the inflation rate.
- The Real Effective Exchange Rate starts from the nominal exchange rates against each trading partner, weights
them by the partner's share in the country's trade (often including competition in third markets) and corrects
each for the gap between the country's and the partner's price level, usually measured with consumer prices;
Chinn (2006) sets out the construction and its variants, and Klau and Fung (2006) the trade weights of the Bank
for International Settlements' indices.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2018-01-01', end_date="2025-12-31")

economics.get_real_effective_exchange_rate(countries=['United States', 'Japan', 'Netherlands'])
```

Which returns:

|      |   United States |    Japan |   Netherlands |
|:-----|----------------:|---------:|--------------:|
| 2018 |         103.02  | 107.295  |       104.015 |
| 2019 |         105.92  | 110.309  |       103.969 |
| 2020 |         107.337 | 111.285  |       106.116 |
| 2021 |         105.222 | 101.827  |       106.389 |
| 2022 |         115.234 |  87.8727 |       106.548 |
| 2023 |         116.036 |  83.6944 |       107.665 |
| 2024 |         118.848 |  79.2776 |       109.002 |
| 2025 |         119.249 |  80.8126 |       111.404 |

---

## get_money_supply
Get the money supply of a variety of countries: the amount of money in circulation, from cash to the broader aggregates.

Money is whatever households and companies can spend directly or turn into spending quickly: cash, bank deposits and other liquid assets. Central banks watch how it relates to spending and prices, as the quantity theory of money links the growth of money to inflation.

The Money Supply is the stock of money in circulation in a country, measured in five aggregates from the narrowest, M0, to the broadest, M4, each adding assets that are a little less liquid than the one before. Friedman and Schwartz (1963) traced the money stock of the United States over almost a century and found that its swings went together with those of income and prices, most dramatically when it fell by about a third in the contraction of 1929-1933.

The formula for the Money Supply starts from the narrowest aggregate, $$M_{0}$$, the physical currency plus the accounts at the central bank that can be exchanged for it:

$$
M_{0} = \text{Currency} + \text{Central Bank Reserves}
$$

The narrow money, $$M_{1}$$, is the currency held outside the banks plus the demand deposits, the checking or current accounts:

$$
M_{1} = \text{Currency} + \text{Demand Deposits}
$$

The broader $$M_{2}$$ adds most savings accounts, money market accounts, retail money market funds and small time deposits:

$$
M_{2} = M_{1} + \text{Savings Deposits} + \text{Small Time Deposits} + \text{Retail Money Market Funds}
$$

The broad money, $$M_{3}$$, adds the large time deposits, the institutional money market funds, the short-term repurchase agreements and other larger liquid assets. $$M_{4}$$, which only some countries publish, adds further liquid deposits such as those at building societies and other non-bank deposit takers; the United Kingdom uses M4 as its measure of broad money:

$$
M_{3} = M_{2} + \text{Large Time Deposits} + \text{Institutional Money Market Funds} + \text{Repurchase Agreements}
$$

$$
M_{4} = M_{3} + \text{Other Liquid Deposits}
$$

The exact definitions differ by country. The level is in national currency, so it compares across countries through its growth rather than its size.

The Velocity of Money is how many times a year the money stock turns over to buy what the economy produces: the nominal GDP over the money supply. Fisher (1911) wrote it into the equation of exchange, Money Supply * Velocity of Money = Price Level * Real GDP, and Friedman (1956) treated it as a stable function of a few variables, which made money growth a guide to inflation.

The formula for the Velocity of Money is as follows:

$$
\text{Velocity of Money} = \frac{\text{Nominal GDP}}{\text{Money Supply}}
$$

Where Nominal GDP is the value of the output of the year at current prices and Money Supply the aggregate in the same currency. A falling velocity means money is held rather than spent, so money growth passes less into prices; a velocity that is not stable weakens money growth as a guide to inflation.

The Excess Money Growth is how much faster the money supply grows than nominal GDP: the money that is not absorbed by the growth of spending at a stable velocity. Hallman, Porter and Small (1991) build their P-star model on it, reading money in excess of what output at a stable velocity needs as pressure on the price level.

The formula for the Excess Money Growth is as follows:

$$
\text{Excess Money Growth} = \frac{\text{Money Supply}}{\text{Money Supply}_{t-1}} - \frac{\text{Nominal GDP}}{\text{Nominal GDP}_{t-1}}
$$

Where Money Supply(t-1) and Nominal GDP(t-1) are those of the year before, so both are simple annual growth rates, not compounded or in logs. It is close to minus the growth of the velocity. A positive value means money grows faster than spending, which the P-star model reads as pressure on the price level; a negative value means velocity rises or money tightens.

**Also known as:**

- Money Supply: M0, M1, M2, M3, M4, money stock, monetary aggregate, broad money, narrow money
- Velocity of Money: income velocity, money velocity, velocity of circulation
- Excess Money Growth: excess money, money growth gap

**References:**

- paper | Money Supply: Friedman, M. and A. J. Schwartz (1963). "A Monetary History of the United States, 1867-1960." Princeton University Press.
- paper | Velocity of Money: Fisher, I. (1911). "The Purchasing Power of Money." Macmillan.
- paper | Velocity of Money, Excess Money Growth: Friedman, M. (1956). "The Quantity Theory of Money: A Restatement." In Studies in the Quantity Theory of Money, University of Chicago Press.
- paper | Velocity of Money, Excess Money Growth: Hallman, J. J., Porter, R. D., & Small, D. H. (1991). "Is the Price Level Tied to the M2 Monetary Aggregate in the Long Run?" American Economic Review, 81(4), 841-858.
- source | Global Macro Database, [Money supply and nominal GDP](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (M0, M1, M2, M3, M4, nGDP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>measure (str &#124; None, optional):</u> Which single aggregate to return. Options are: "M0" (currency and central
bank reserves), "M1" (narrow money), "M2" (M1 plus savings, money market and small time deposits),
"M3" (broad money), "M4" (M3 plus other liquid deposits). Defaults to None, which returns all
five with the aggregate as the first level of the column index.
- <u>method (str, optional):</u> What to return for each aggregate. Options are: "level" (Money Supply, in
millions of national currency), "velocity" (Velocity of Money, nominal GDP over the money supply),
"excess_growth" (Excess Money Growth, the growth of the money supply minus the growth of nominal
GDP, as a decimal). Defaults to "level".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Money Supply

**Notes:**

- The aggregates are annual and expressed in millions of national currency, so levels are not
comparable across countries with different currencies, but growth rates are. Not every country
publishes every aggregate; the ones it does not are NaN.
- The nominal GDP of the velocity and the excess money growth is the Global Macro Database's, in
the same national currency, on the years of the money supply.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2010-01-01', end_date='2020-12-31')

money_supply = economics.get_money_supply(
    countries=['Netherlands', 'Germany', 'United States'],
    measure='M2'
)
```

Which returns:

|      |   Netherlands |    Germany |   United States |
|:-----|--------------:|-----------:|----------------:|
| 2010 |        701718 | 1.9878e+06 |     8.4731e+06  |
| 2011 |        727265 | 2.1053e+06 |     8.8445e+06  |
| 2012 |        746482 | 2.2556e+06 |     9.7533e+06  |
| 2013 |        741372 | 2.3144e+06 |     1.05023e+07 |
| 2014 |        743043 | 2.4272e+06 |     1.11275e+07 |
| 2015 |        822382 | 2.6518e+06 |     1.18062e+07 |
| 2016 |        841302 | 2.8022e+06 |     1.25222e+07 |
| 2017 |        851237 | 2.9236e+06 |     1.33189e+07 |
| 2018 |        846513 | 3.0562e+06 |     1.39024e+07 |
| 2019 |        889033 | 3.1968e+06 |     1.44602e+07 |
| 2020 |        974276 | 3.4582e+06 |     1.5425e+07  |

---

## get_central_bank_policy_rate
Get the central bank policy rate of a variety of countries: the rate a central bank sets to steer inflation and the economy.

The central bank policy rate is the interest rate a central bank steers money markets with, such as its target for overnight lending between banks or the rate it pays on deposits, depending on its framework. Monetary authorities use it to control inflation, stabilize the currency and steer the economy.

The Bank for International Settlements (BIS) publishes the daily policy rates of around fifty central banks, including the Federal Reserve, the European Central Bank (as "Euro Area"), the Bank of England and the Bank of Japan, some back to the 1940s. For the United States the rate is the midpoint of the target range for the federal funds rate.

The rate is a decimal fraction per annum (0.05375 for 5.375%), like every other rate in the Finance Toolkit.

A change in the policy rate is a decision, so the path of moves says more than one month's level.

**Also known as:** policy rate, benchmark rate, base rate.

**References:**

- source | Bank for International Settlements, [Central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} (WS_CBPOL)
- source | Bank of England, [Official Bank Rate](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (IUDBEDR)
- source | European Central Bank, [Deposit facility rate](https://data.ecb.europa.eu/data/datasets/FM){:target="_blank"} (FM/D.U2.EUR.4F.KR.DFR.LEV)
- source | Global Macro Database, [Central bank policy rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (cbrate)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "daily" (daily data),
"weekly" (weekly data), "monthly" (monthly data), "quarterly" (quarterly data), "yearly"
(yearly data). Defaults to None, which is quarterly when the Economics class
was initialized with quarterly=True and otherwise the highest frequency available: daily.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Central Bank Policy Rate

**Notes:**

- By default the rates are daily. Days are business days: the weekends some central banks list in the BIS
data are left out for all. Weekly, monthly and quarterly data take the rate on the last business day of each
period, so the current week, month or quarter shows the rate so far.
- The BIS updates its series about once a week. The days since are added from the Bank of England (Bank Rate)
and the European Central Bank, which publish their rates the same day, when both publishers agree on the
month before; other countries end at the latest BIS update.
- For the policy rate of the United States the BIS reports the midpoint of the Federal Reserve's target range for
the federal funds rate (0.03875 for a range of 3.75% to 4.00%). For the euro area it reports the main
refinancing rate up to 17 September 2024 and the deposit facility rate from 18 September 2024, when the ECB
began steering money markets with that rate. Yearly data comes from the Global Macro Database (GMDB) instead,
except for the euro area and, from the year they adopted the euro, its members: those are the BIS rate on the
last day of each year (4.50% for 2023 and 3.00% for 2024). The fall between these two years is partly the change
from the main refinancing rate to the deposit facility rate (3.15% and 3.00% at the end of 2024). The current
year holds the rate so far. Projections are the Global Macro Database's, which has none for the euro area as a
whole. When the BIS cannot be reached, the euro area rates are empty.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2021-01-01', end_date='2025-12-31')

economics.get_central_bank_policy_rate(countries=['Netherlands', 'Germany', 'United States'], period='yearly')
```

Which returns:

|      |   Netherlands |   Germany |   United States |
|:-----|--------------:|----------:|----------------:|
| 2021 |         0     |     0     |          0.0012 |
| 2022 |         0.025 |     0.025 |          0.0438 |
| 2023 |         0.045 |     0.045 |          0.0538 |
| 2024 |         0.03  |     0.03  |          0.0438 |
| 2025 |         0.02  |     0.02  |          0.0362 |

---

## get_short_term_interest_rate
Get the short-term interest rate of a variety of countries: the 3-month rate at which banks lend to each other or governments borrow.

The short-term interest rate is the interest rate on money lent for three months: in most countries the three-month interbank offered rate, such as EURIBOR for the euro area, and where a country has none, a three-month money market or Treasury bill rate. It answers what money costs over the next few months, which closely follows the central bank's policy rate and the market's expectation of it.

The OECD publishes the rates as averages of daily rates, monthly, quarterly or yearly, and the Global Macro Database (GMDB) is an alternative source with yearly data. Both give the rate as a decimal fraction per annum (0.0513 for 5.13%), so the two are directly interchangeable.

The three-month rate rises when the central bank raises its policy rate or when markets expect it to, so it moves ahead of policy decisions that are well signalled. It is the short end of the yield curve and the benchmark for many variable-rate loans, and with the long-term interest rate it gives the slope of the yield curve. Taking inflation out gives the real interest rate, which says more about how tight policy is than the nominal rate. The rate compares with its own history, with the policy rate and with the rates of countries with a similar inflation record.

**Also known as:** 3-month rate, money market rate, short-term yield.

**References:**

- paper | [OECD, Short-term interest rates](https://www.oecd.org/en/data/indicators/short-term-interest-rates.html){:target="_blank"}
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Short-term interest rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (strate)
- source | OECD, [Financial market statistics, 3-month interbank rate](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_FINMARK&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_FINMARK, IR3TIB)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is quarterly when the
Economics class was initialized with quarterly=True and monthly otherwise.
- <u>gmdb_source (bool &#124; None, optional):</u> Whether to get the data from the Global Macro Database (GMDB).
Defaults to None, which uses the GMDB for yearly data when gmdb_source is True on the Economics class (its default) and the OECD otherwise.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Short Term Interest Rate.

**Notes:**

- Only the OECD source supports monthly and quarterly frequency; the GMDB is annual only, so the period has no
effect when it is the source.
- An interbank rate includes a premium for the credit risk of banks and for the three-month term, so in a
banking crisis it can rise while the central bank cuts its rate, and it then says more about stress in banks
than about policy. Several currencies have replaced their interbank offered rates with overnight rates on
transactions, which changes the definitions behind national series. Euro area members share one short-term
rate, so their rates differ only before they joined. Under capital controls or administered rates the series
can stay flat for years without reflecting market conditions.
- Close relatives are the central bank policy rate, the overnight rate, the long-term interest rate, the yield
curve slope, the real interest rate and the Taylor rule.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2023-05-01', end_date="2025-12-31")

economics.get_short_term_interest_rate(
    countries=['Japan', 'United States', 'China'],
    gmdb_source=False,
    period='quarterly'
)
```

Which returns:

|        |   Japan |   United States |   China |
|:-------|--------:|----------------:|--------:|
| 2023Q2 | -0.0001 |          0.0513 |  0.0289 |
| 2023Q3 |  0.0001 |          0.0543 |  0.0261 |
| 2023Q4 |  0.0002 |          0.054  |  0.0288 |
| 2024Q1 |  0.0005 |          0.0526 |  0.0267 |
| 2024Q2 |  0.0013 |          0.0531 |  0.0235 |
| 2024Q3 |  0.0023 |          0.051  |  0.021  |
| 2024Q4 |  0.0033 |          0.0454 |  0.0205 |
| 2025Q1 |  0.0079 |          0.0432 |  0.0202 |
| 2025Q2 |  0.0078 |          0.0431 |  0.0188 |
| 2025Q3 |  0.0079 |          0.042  |  0.0171 |
| 2025Q4 |  0.009  |          0.0386 |  0.0168 |

---

## get_long_term_interest_rate
Get the long-term interest rate of a variety of countries: the yield on 10-year government bonds.

The long-term interest rate is the yield on government bonds with ten years to maturity, as priced in the market rather than the coupon at which they were issued. It sets the cost of long-term borrowing in a country: it holds the expected path of short-term rates over the decade, a term premium for lending that long and, for some governments, a premium for credit risk. Lower long-term rates make investment in new equipment and buildings cheaper to finance and higher rates make it dearer.

The OECD publishes the rates as averages of daily rates, and the Global Macro Database (GMDB) is an alternative source. Both give the rate as a decimal fraction per annum (0.0357 for 3.57%), so the two are directly interchangeable. Daily and weekly rates are par yields with semi-annual compounding, except the zero-coupon rate of the euro area with annual compounding.

A higher yield means a higher cost of long-term government borrowing and of the long loans that depend on it. Read it against the central bank policy rate: a long rate above the policy rate means markets expect higher short rates or ask a premium for holding long bonds.

**Also known as:** 10-year yield, government bond rate, long-term yield.

**References:**

- paper | [OECD, Long-term interest rates](https://www.oecd.org/en/data/indicators/long-term-interest-rates.html){:target="_blank"}
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)
- source | Bank of England, [10 year nominal par yield](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (IUDMNPY)
- source | Japan Ministry of Finance, [Interest Rate of Japanese Government Bonds, 10-year](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/){:target="_blank"} (jgbcme)
- source | European Central Bank, [Euro area yield curve, 10-year spot rate of all central government bonds](https://data.ecb.europa.eu/data/datasets/YC){:target="_blank"} (YC/B.U2.EUR.4F.G_N_C.SV_C_YM.SR_10Y)
- source | Global Macro Database, [Long-term interest rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (ltrate)
- source | OECD, [Financial market statistics, long-term government bond yield](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_FINMARK&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_FINMARK, IRLT)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "daily" (daily data),
"weekly" (weekly data), "monthly" (monthly data), "quarterly" (quarterly data), "yearly"
(yearly data). Defaults to None, which is quarterly when the Economics class
was initialized with quarterly=True and otherwise the highest frequency available: daily
when only the United States, the United Kingdom, Japan and the Euro Area are requested,
and the monthly OECD data when other countries are requested or countries is None.
- <u>gmdb_source (bool &#124; None, optional):</u> Whether to get the data from the Global Macro Database (GMDB).
Not used for daily and weekly data.
Defaults to None, which uses the GMDB for yearly data when gmdb_source is True on the Economics class (its default) and the OECD otherwise.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Long Term Interest Rate.

**Notes:**

- Only the OECD source supports monthly and quarterly frequency; the GMDB is annual only, so the period has no
effect when it is the source.
- Weekly data takes the yield on the last trading day of each week. Countries without a daily source are not
included in daily or weekly data.
- A few countries report a national long-term rate to the OECD that is not a 10-year government bond yield, such
as Brazil, whose series is the TJLP (Taxa de Juros de Longo Prazo), the long-term lending rate of the national
development bank BNDES.
- Daily and weekly 10-year long-term interest rates come from the issuers themselves: the U.S. Department of the
Treasury (par yield, from 1990), the Bank of England (nominal par yield of gilts, from 1993), the Japanese
Ministry of Finance (JGBs, from 1974) and the European Central Bank (the euro area yield curve of all central
government bonds, from 2004). The euro area rate is the 10-year zero-coupon rate of the ECB's Svensson curve,
converted from continuous to annual compounding, while the other three are par yields of bonds paying coupons
twice a year, quoted with semi-annual (bond-equivalent) compounding. Other countries have no daily source.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2023-05-01', end_date='2023-12-31')

economics.get_long_term_interest_rate(
    countries=['Japan', 'United States', 'Germany'],
    gmdb_source=False,
    period='monthly'
)
```

Which returns:

|         |   Japan |   United States |   Germany |
|:--------|--------:|----------------:|----------:|
| 2023-05 |  0.0043 |          0.0357 |    0.0234 |
| 2023-06 |  0.004  |          0.0375 |    0.0238 |
| 2023-07 |  0.0059 |          0.039  |    0.0246 |
| 2023-08 |  0.0064 |          0.0417 |    0.0255 |
| 2023-09 |  0.0076 |          0.0438 |    0.0266 |
| 2023-10 |  0.0095 |          0.048  |    0.0282 |
| 2023-11 |  0.0066 |          0.045  |    0.026  |
| 2023-12 |  0.0062 |          0.0402 |    0.021  |

---

## get_overnight_rate
Get the overnight rate of a variety of countries: the rate at which banks and other institutions borrow money for a single day.

The overnight rate is the interest rate on money borrowed for a single day, the shortest rate of a money market and the rate central banks steer with their policy rate.

Each currency has its own benchmark, published by its central bank: €STR for the Euro Area, SONIA for the United Kingdom, TONA for Japan and SOFR for the United States.

The rates are decimal fractions per annum (0.0244 for 2.44%).

Compounded day by day, the rates give the growth of 1 deposited on the first day of the date range: the cash return of money deposited at the overnight rate, before costs and taxes. This is the method of the compounded €STR index of the European Central Bank and the SOFR Index of the New York Fed. The formula is as follows:

$$
\text{Growth} = \text{Growth}_{t-1} \cdot \left(1 + \frac{\text{Overnight Rate}_{t-1} \cdot \text{Days}_{t-1}}{\text{Day Count}}\right)
$$

Days(t-1) is the number of calendar days the previous rate applies to (three over a weekend) and the Day Count is that of each money market: 360 for €STR and SOFR (ACT/360) and 365 for SONIA and TONA (ACT/365). The value on a day includes the interest up to that day, so the first day is 1.

The compounded growth of one unit shows what money deposited at the overnight rate earned, which is the figure to set against inflation. Three of the benchmarks are unsecured overnight borrowing rates and SOFR is secured by Treasuries, so a gap between two countries' overnight rates partly reflects which benchmark is measured rather than a difference in policy.

**Also known as:** €STR, ESTR, SONIA, TONA, SOFR, overnight risk-free rate.

**References:**

- source | European Central Bank, [Euro short-term rate (€STR)](https://data.ecb.europa.eu/data/datasets/EST){:target="_blank"} (EST/B.EU000A2X2A25.WT)
- source | Bank of England, [Sterling Overnight Index Average (SONIA)](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (IUDSOIA)
- source | Bank of Japan, [Uncollateralized overnight call rate (TONA)](https://www.stat-search.boj.or.jp/index_en.html){:target="_blank"} (FM01, STRDCLUCON)
- source | Federal Reserve Bank of New York, [Secured Overnight Financing Rate](https://www.newyorkfed.org/markets/reference-rates/sofr){:target="_blank"} (SOFR)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily" (daily data), "weekly" (weekly
data), "monthly" (monthly data). Defaults to "daily".
- <u>cumulative (bool, optional):</u> Whether to return the growth of 1 deposited at the
overnight rate on the first day of the date range instead of the rate.
Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the overnight rate per country.

**Notes:**

- Weekly and monthly periods take the rate, or the cumulative value, on the last day of each period (weeks
end on Friday).
- Of the overnight rate benchmarks, three are unsecured: they measure what banks pay to borrow overnight from
other banks and financial institutions. SOFR is secured instead: it is the cost of borrowing cash overnight
against US Treasury securities in the repo market.
- The overnight rate benchmark of each currency:
- Euro Area: the euro short-term rate (€STR) from the European Central Bank, since
October 2019.
- United Kingdom: the Sterling Overnight Index Average (SONIA) from the Bank of
England, since 1997.
- Japan: the uncollateralized overnight call rate, the Tokyo Overnight Average
Rate (TONA), from the Bank of Japan, since 1985.
- United States: the Secured Overnight Financing Rate (SOFR) from the Federal
Reserve Bank of New York, since April 2018.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-04-01', end_date='2026-09-30')

economics.get_overnight_rate(period='monthly')
```

Which returns:

|         |   Euro Area |   Japan |   United Kingdom |   United States |
|:--------|------------:|--------:|-----------------:|----------------:|
| 2026-04 |      0.0193 |  0.0073 |           0.0373 |          0.0366 |
| 2026-05 |      0.0193 |  0.0073 |           0.0373 |          0.0363 |
| 2026-06 |      0.0218 |  0.0098 |           0.0373 |          0.0368 |
| 2026-07 |      0.0218 |  0.0098 |           0.0373 |          0.0366 |
| 2026-08 |      0.0218 |  0.0098 |           0.0373 |          0.0368 |
| 2026-09 |      0.0244 |  0.0123 |           0.0373 |          0.039  |

---

## get_real_interest_rate
Get the real interest rate of a variety of countries: the nominal interest rate minus inflation, the true cost of borrowing or return on savings.

The real interest rate is the nominal interest rate minus inflation: the true cost of borrowing or return on savings. A negative real interest rate means that, after inflation, savers lose purchasing power and borrowers are subsidized in real terms, as in many countries during the 2021-2022 inflation surge.

The formula is as follows (the Fisher equation, approximation):

$$
\text{Real Interest Rate} = \text{Nominal Interest Rate} - \text{Inflation Rate}
$$

The nominal rate is the long-term interest rate (the 10-year government bond yield, the default), the short-term interest rate (the 3-month money market rate) or the central bank policy rate, and the inflation rate the year-over-year change in consumer prices. Both are decimal fractions (0.05 for 5%), so the result is one as well (-0.0016 for a real rate of -0.16%).

The gap to the natural rate of interest (r-star) shows the stance of monetary policy: a real policy rate above the natural rate restrains the economy, one below it stimulates (Holston, Laubach and Williams, 2017). The natural rate is the New York Fed's estimate for the United States, Canada and the euro area.

The formula for the gap to the natural rate is as follows:

$$
\text{Real Interest Rate Gap} = \text{Real Interest Rate} - \text{Natural Rate of Interest}
$$

A positive gap means the real rate restrains the economy and a negative one stimulates it. The natural rate is an estimate revised with each quarter's data, so read the trend of the gap rather than its level.

**Also known as:** inflation-adjusted interest rate, ex post real rate.

**References:**

- paper | Holston, K., Laubach, T., & Williams, J. C. (2017). Measuring the Natural Rate of Interest: International Trends and Determinants. Journal of International Economics, 108, S59-S75.
- source | Bank for International Settlements, [Central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} (WS_CBPOL)
- source | Bank of England, [Official Bank Rate](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (IUDBEDR)
- source | European Central Bank, [Deposit facility rate](https://data.ecb.europa.eu/data/datasets/FM){:target="_blank"} (FM/D.U2.EUR.4F.KR.DFR.LEV)
- source | Global Macro Database, [Short-term interest rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (strate)
- source | OECD, [Financial market statistics, 3-month interbank rate](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_FINMARK&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_FINMARK, IR3TIB)
- source | Global Macro Database, [Long-term interest rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (ltrate)
- source | OECD, [Financial market statistics, long-term government bond yield](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_FINMARK&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_FINMARK, IRLT)
- source | Global Macro Database, [Central bank policy rate and inflation rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (cbrate, infl)
- source | Eurostat, [HICP, monthly data (annual rate of change)](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table){:target="_blank"} (`prc_hicp_minr`)
- source | Office for National Statistics, [CPI annual rate 00: all items](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7g7/mm23){:target="_blank"} (D7G7)
- source | Statistics Bureau of Japan, [Consumer Price Index, all items](https://www.stat.go.jp/data/cpi/){:target="_blank"} (zmiYYYYaa)
- source | Bank for International Settlements, [Consumer prices](https://data.bis.org/topics/CPI){:target="_blank"} (WS_LONG_CPI)
- source | International Monetary Fund, [Consumer Price Index, year-over-year change](https://data.imf.org/en/datasets/IMF.STA:CPI){:target="_blank"} (CPI, YOY_PCH_PA_PT)
- source | U.S. Bureau of Labor Statistics, [CPI-U, all items and components, not seasonally adjusted](https://data.bls.gov/timeseries/CUUR0000SA0){:target="_blank"} (CUUR0000SA0, CUUR0000SA0L1E, CUUR0000SA0E, CUUR0000SAF1, CUUR0000SAC, CUUR0000SAS, CUUR0000SAH1)
- source | FRED (Federal Reserve Bank of St. Louis), [CPI-U, all items and components, not seasonally adjusted](https://fred.stlouisfed.org/series/CPIAUCNS){:target="_blank"} (CPIAUCNS, CPILFENS, CPIENGNS, CPIUFDNS, CUUR0000SAC, CUUR0000SAS, CUUR0000SAH1)
- source | Federal Reserve Bank of New York, [Holston-Laubach-Williams and Laubach-Williams estimates of the natural rate of interest](https://www.newyorkfed.org/research/policy/rstar){:target="_blank"} (Holston_Laubach_Williams_current_estimates, Laubach_Williams_current_estimates)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rate_type (str, optional):</u> Which nominal interest rate to use. Options are: "long_term" (10-year
government bond yield), "short_term" (3-month money market rate), "policy" (central bank policy
rate). Defaults to "long_term".
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data), "yearly"
(yearly data). Defaults to None, which is the monthly data.
- <u>natural_rate_gap (bool, optional):</u> Whether to return the real interest rate minus the natural rate of
interest of Holston, Laubach and Williams, for the United States, Canada and the euro area. Defaults
to False.
- <u>gmdb_source (bool &#124; None, optional):</u> Whether to get the yearly long or short-term
rate from the Global Macro Database (GMDB) instead of the OECD. Defaults to
None, which falls back to the gmdb_source set on the Economics class (True by
default).
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Real Interest Rate

**Notes:**

- By default the data is monthly. A month the inflation rate is not published yet is empty.
- The natural rate is quarterly, so a month takes the estimate of its quarter and a year the average of its
quarters; the months after the latest estimate are empty.
- The real interest rate here is the ex post real rate: the nominal rate minus the inflation realised in the
same year, not the inflation investors expected when the rate was set. It shows how savers and borrowers
actually fared; the ex ante real rate subtracts the expected inflation instead, such as the yield on
inflation-linked bonds (the real yield curve) or the nominal rate minus survey or breakeven inflation
expectations (the inflation expectations, the breakeven inflation expectations).
- The rate type changes what the figure measures: the policy rate in real terms shows the stance of policy, and
the long rate the real cost of long borrowing, so compare the same type over time. The monthly inflation is
the year over year change of that month, so a jump in prices lowers the real rate at once, while the nominal
rate moves only when markets reprice it.
- Monthly, the year-over-year inflation rate (of national statistical offices, Eurostat for the euro area and the
BIS) is subtracted from the OECD's monthly long or short-term rate, the monthly average of the daily rates, or
from the policy rate at the end of the month (see the central bank policy rate). For the euro area these are the
OECD's euro area 10-year yield and 3-month EURIBOR, or the ECB's policy rate (the main refinancing rate up to 17
September 2024 and the deposit facility rate from 18 September 2024), minus euro area inflation (Eurostat's
HICP). Yearly, the annual inflation rate of the Global Macro Database (GMDB) is subtracted from its annual long
or short-term rate (or the OECD's as the source) or the end-of-year policy rate (from the BIS for the euro area
and its members).
- The natural rate is the New York Fed's one-sided Holston-Laubach-Williams estimate (the natural rate of
interest) for the United States, Canada and the euro area. Their own real rate is the policy rate minus expected
inflation (a moving average of past core inflation), where the real interest rate here subtracts the inflation
of the same year, so the two differ when inflation turns.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-01-01', end_date='2026-09-30')

economics.get_real_interest_rate(
    countries=['United States', 'Euro Area', 'Japan'], rate_type='policy'
)
```

Which returns:

|         |   United States |   Euro Area |   Japan |
|:--------|----------------:|------------:|--------:|
| 2026-01 |          0.0124 |      0.003  | -0.0079 |
| 2026-02 |          0.0121 |      0.001  | -0.0054 |
| 2026-03 |          0.0037 |     -0.006  | -0.0073 |
| 2026-04 |         -0.0019 |     -0.01   | -0.006  |
| 2026-05 |         -0.0062 |     -0.012  | -0.0074 |
| 2026-06 |          0.0009 |     -0.0055 | -0.0064 |
| 2026-07 |          0.0026 |     -0.0065 | -0.0095 |
| 2026-08 |          0.0023 |     -0.0095 | -0.0089 |
| 2026-09 |          0.0014 |     -0.013  | -0.009  |

---

## get_yield_curve_slope
Get the yield curve slope of a variety of countries: the 10-year government bond yield minus the 3-month money market rate, the shape of the yield curve in one number.

The yield curve slope is the 10-year government bond yield minus the 3-month money market rate: the shape of the yield curve in one number. It answers whether markets price interest rates to rise or fall over the coming years and how tight monetary policy is against that path, and it is one of the most studied recession signals.

The formula for the yield curve slope is as follows:

$$
\text{Yield Curve Slope} = \text{Long Term Interest Rate} - \text{Short Term Interest Rate}
$$

Where the long-term interest rate is the yield on 10-year government bonds and the short-term interest rate the 3-month interbank rate. Both rates are decimal fractions (0.05 for 5%) whichever source is used, so the slope is one as well (-0.0122 for an inversion of 1.22 percentage points), as with the Misery Index and the real interest rate.

A positive slope means long-term rates exceed short-term rates, the usual shape, as investors want a premium for lending longer. A negative, inverted curve, where short-term rates exceed long-term rates, means policy is tight against what markets expect for later years, and it has preceded US recessions: Estrella and Hardouvelis (1991) find that the spread predicts US output growth, and Estrella and Mishkin (1998) that the term spread predicts recessions two to six quarters ahead better than other financial and macroeconomic indicators. The slope compares with its own history and, translated into a probability, with the yield curve recession probability.

**Also known as:** term spread, 10Y-3M spread, curve inversion, inverted yield curve.

**References:**

- paper | Estrella, A. and Hardouvelis, G. A. (1991). "The Term Structure as a Predictor of Real Economic Activity." The Journal of Finance, 46(2), 555-576.
- paper | Estrella, A. and Mishkin, F. S. (1998). "Predicting U.S. Recessions: Financial Variables as Leading Indicators." Review of Economics and Statistics, 80(1), 45-61.
- source | Global Macro Database, [Long-term interest rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (ltrate)
- source | OECD, [Financial market statistics, long-term government bond yield](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_FINMARK&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_FINMARK, IRLT)
- source | Global Macro Database, [Short-term interest rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (strate)
- source | OECD, [Financial market statistics, 3-month interbank rate](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_FINMARK&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_FINMARK, IR3TIB)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is quarterly when the
Economics class was initialized with quarterly=True and monthly otherwise.
- <u>gmdb_source (bool &#124; None, optional):</u> Whether to get the data from the Global Macro Database (GMDB),
which is annual. Defaults to None, which uses the GMDB only for yearly data and only when the
gmdb_source set on the Economics class is True (its default); monthly and quarterly data, or
gmdb_source=False on the class, come from the OECD. True uses the GMDB whatever the period,
False always the OECD.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Yield Curve Slope

**Notes:**

- The OECD rates are at the requested frequency, monthly by default.
- The slope here uses the 3-month interbank rate, which carries a premium for bank credit risk, so it is lower
than a slope against Treasury bills and inverts sooner in banking stress. For euro area members the short rate
is common while the 10-year yields differ, so a member's slope includes its sovereign credit spread. The
10-year yield contains a term premium that has varied over time, so the same slope can reflect different
expectations; quantitative easing, which lowers long yields directly, can flatten the curve without a weaker
outlook. The evidence comes mostly from the United States, the lead time varies from one cycle to the next,
and an inversion does not say when a recession starts.
- Close relatives are the yield curve recession probability, the long-term and short-term interest rates, the
term premium within the yield decomposition, the recession indicator and the Sahm rule.
- The long and short-term interest rates of the yield curve slope are the OECD's, monthly, quarterly or yearly
averages of daily rates, or both the Global Macro Database's annual rates.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2021-01-01', end_date='2023-12-31')

economics.get_yield_curve_slope(
    countries=['United States', 'Germany', 'Japan'],
    period='yearly'
)
```

Which returns:

|      |   United States |   Germany |   Japan |
|:-----|----------------:|----------:|--------:|
| 2021 |          0.0139 |    0.0018 | -0      |
| 2022 |          0.0071 |    0.008  |  0.0016 |
| 2023 |         -0.0122 |   -0.01   |  0.0049 |

---

## get_taylor_rule
Get the Taylor rule rate of a variety of countries: the policy rate that inflation and the output gap call for, next to the policy rate the central bank set.

A monetary policy rule sets the short-term policy rate from a few observable figures, mainly inflation and the output gap, the gap between what the economy produces and what it could produce at full employment without raising inflation. Central banks do not follow such rules mechanically, but they use them as a benchmark: comparing the rate a rule calls for with the policy rate the central bank set shows whether policy is looser or tighter than the rule. Once fully adjusted, the rules raise the policy rate by more than one for one with inflation, so that the real rate rises when inflation does, and lower it when output falls below its potential. They have no lower bound, so they can call for a negative policy rate.

The Taylor Rule of Taylor (1993) sets the nominal policy rate at the neutral real rate plus inflation, raised by half of the gap of inflation to its target and by half of the output gap. Taylor showed that this simple rule described the federal funds rate from 1987 to 1992 closely.

The formula for the Taylor Rule is as follows:

$$
\text{Taylor Rule Rate} = \text{Neutral Rate} + \text{Inflation Rate} + 0.5 \cdot (\text{Inflation Rate} - \text{Inflation Target}) + 0.5 \cdot \text{Output Gap}
$$

Where the Neutral Rate is the real policy rate that neither stimulates nor restrains the economy, the Inflation Rate the inflation over the year, the Inflation Target the central bank's target and the Output Gap the output gap as a fraction of potential output, all as annual rates. Taylor used a Neutral Rate and an Inflation Target of 2% and the inflation of the GDP deflator over the previous four quarters. With inflation at target and a closed output gap, the rule calls for a nominal rate of 4%; a policy rate below the rule's rate means policy is looser than the rule.

The Balanced Approach Rule weighs the output gap fully, with a weight of 1.0 instead of 0.5, so that it responds as strongly to a shortfall of output, and so of employment, as to inflation above target. Yellen (2012, 2017) used it to describe the Federal Reserve's balanced approach to its dual mandate of maximum employment and stable prices.

The formula for the Balanced Approach Rule is as follows:

$$
\text{Balanced Approach Rate} = \text{Neutral Rate} + \text{Inflation Rate} + 0.5 \cdot (\text{Inflation Rate} - \text{Inflation Target}) + 1.0 \cdot \text{Output Gap}
$$

Where the Neutral Rate is the real policy rate that neither stimulates nor restrains the economy, the Inflation Rate the inflation over the year, the Inflation Target the central bank's target and the Output Gap the output gap as a fraction of potential output, all as annual rates. In a recession it calls for a lower rate than the Taylor Rule, and in a boom for a higher one.

The Inertial Taylor Rule moves the policy rate only part of the way from where it was to the rate of the Balanced Approach Rule, as central banks adjust their rates in small steps. Clarida, Galí and Gertler (1999) describe this interest rate smoothing, and the Federal Reserve Board shows the inertial rule with a weight of 0.85 on the previous quarter's policy rate.

The formula for the Inertial Taylor Rule starts from the rate of the Balanced Approach Rule, with the Neutral Rate the real policy rate that neither stimulates nor restrains the economy, the Inflation Rate the inflation over the year, the Inflation Target the central bank's target and the Output Gap the output gap as a fraction of potential output, all as annual rates:

$$
\text{Balanced Approach Rate} = \text{Neutral Rate} + \text{Inflation Rate} + 0.5 \cdot (\text{Inflation Rate} - \text{Inflation Target}) + 1.0 \cdot \text{Output Gap}
$$

It then weighs that rate against Policy Rate(t-1), the policy rate a year earlier. With $$\rho$$ the weight each quarterly adjustment puts on the rate of the quarter before, four adjustments in a year put $$\rho^{4}$$ on the rate of a year earlier (0.52 at 0.85):

$$
\text{Inertial Taylor Rule Rate} = \rho^{4} \cdot \text{Policy Rate}_{t-1} + \left(1 - \rho^{4}\right) \cdot \text{Balanced Approach Rate}
$$

It stays close to the actual policy rate and follows the other rules with a delay, so a large gap between it and the policy rate means the central bank moved much faster or slower than its usual pace.

**Also known as:**

- Taylor Rule: Taylor rule rate, Taylor (1993) rule, monetary policy rule, rule-implied policy rate
- Balanced Approach Rule: balanced-approach rule, Taylor (1999) rule
- Inertial Taylor Rule: inertial rule, interest rate smoothing rule, smoothed Taylor rule

**References:**

- paper | Taylor Rule: Taylor, J. B. (1993). "Discretion versus Policy Rules in Practice." Carnegie-Rochester Conference Series on Public Policy, 39, 195-214.
- paper | Balanced Approach Rule: Yellen, J. L. (2012). "Perspectives on Monetary Policy." Speech at the Boston Economic Club, 6 June 2012.
- paper | Balanced Approach Rule: Yellen, J. L. (2017). "The Economic Outlook and the Conduct of Monetary Policy." Speech at the Stanford Institute for Economic Policy Research, 19 January 2017.
- paper | Inertial Taylor Rule: Clarida, R., J. Galí and M. Gertler (1999). "The Science of Monetary Policy: A New Keynesian Perspective." Journal of Economic Literature, 37(4), 1661-1707.
- paper | Balanced Approach Rule, Inertial Taylor Rule: Board of Governors of the Federal Reserve System. "Policy Rules and How Policymakers Use Them." [https://www.federalreserve.gov/monetarypolicy/policy-rules-and-how-policymakers-use-them.htm](https://www.federalreserve.gov/monetarypolicy/policy-rules-and-how-policymakers-use-them.htm){:target="_blank"}
- source | Global Macro Database, [Inflation rate](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (infl)
- source | OECD, [Economic Outlook, output gap of the total economy](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_EO%40DF_EO&df[ag]=OECD.ECO.MAD){:target="_blank"} (DSD_EO@DF_EO, GAP)
- source | Bank for International Settlements, [Central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} (WS_CBPOL)
- source | Bank of England, [Official Bank Rate](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (IUDBEDR)
- source | European Central Bank, [Deposit facility rate](https://data.ecb.europa.eu/data/datasets/FM){:target="_blank"} (FM/D.U2.EUR.4F.KR.DFR.LEV)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None,
which includes every country with an inflation rate and an output gap.
- <u>method (str, optional):</u> The rule. Options are: "original" (Taylor Rule, Taylor's 1993 rule),
"balanced" (Balanced Approach Rule, the full weight on the output gap), "inertial" (Inertial
Taylor Rule, the balanced approach rule adjusted gradually). Defaults to "original".
- <u>neutral_rate (float, optional):</u> The neutral real policy rate, as a decimal. Defaults to 0.02.
- <u>inflation_target (float, optional):</u> The inflation target, as a decimal. Defaults to 0.02.
- <u>smoothing (float, optional):</u> The weight of the previous quarter's policy rate in the inertial rule,
between 0 and 1. Only applies to the inertial rule. Defaults to 0.85.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "pct_change", "yoy", "zscore:60" or "hp_cycle" (Hodrick-Prescott),
before growth and the date range, on the history before the start date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Inflation Rate, Output Gap, Policy Rate, Taylor Rule Rate and Policy Rate Gap per
country and year.

**Notes:**

- The inputs are yearly, as the output gap is: the inflation rate is the annual CPI inflation of
the Global Macro Database, the output gap the OECD Economic Outlook's estimate (as a fraction of
potential GDP, with the OECD's projection for the current year) and the policy rate the average
over the year of the daily central bank policy rates of the Bank for International Settlements
(the year to date for the current year), with the ECB's rate for the members of the euro area
from the year they adopted the euro.
- The smoothing is a weight per quarter, so the inertial rule puts smoothing ^ 4 on the previous
year's policy rate. The Taylor Rule Rate column holds the rate of the chosen rule.
- The Policy Rate Gap is the policy rate minus the Taylor rule rate: negative when policy is
looser than the rule. Every value is a decimal (0.05 for 5%).
- The Federal Reserve Board uses core PCE inflation and estimates of the neutral rate below 2%.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2018-01-01', end_date='2025-12-31')

economics.get_taylor_rule(countries=['United States', 'Germany'])['United States']
```

Which returns:

|      |   Inflation Rate |   Output Gap |   Policy Rate |   Taylor Rule Rate |   Policy Rate Gap |
|:-----|-----------------:|-------------:|--------------:|-------------------:|------------------:|
| 2018 |           0.0244 |       0.0002 |        0.0178 |             0.0467 |           -0.0289 |
| 2019 |           0.0181 |       0.0015 |        0.0216 |             0.038  |           -0.0164 |
| 2020 |           0.0125 |      -0.0422 |        0.0041 |             0.0077 |           -0.0035 |
| 2021 |           0.0468 |      -0.0073 |        0.0012 |             0.0766 |           -0.0753 |
| 2022 |           0.0799 |      -0.0066 |        0.0174 |             0.1266 |           -0.1092 |
| 2023 |           0.0413 |      -0.002  |        0.0507 |             0.0709 |           -0.0202 |
| 2024 |           0.0295 |       0.0014 |        0.0519 |             0.055  |           -0.0031 |
| 2025 |           0.0271 |      -0.0006 |        0.0425 |             0.0503 |           -0.0078 |

---

## get_yield_curve_recession_probability
Get the yield curve recession probability: the chance of a US recession twelve months ahead that the spread of the 10-year Treasury yield over the 3-month Treasury bill implies, as the New York Fed calculates it.

The yield curve recession probability is the chance of a US recession twelve months ahead that the spread of the 10-year Treasury yield over the 3-month Treasury bill implies. Estrella and Mishkin (1996, 1998) showed that this term spread predicts US recessions two to six quarters ahead better than other financial and macroeconomic indicators.

The Federal Reserve Bank of New York publishes the probability each month from a probit fitted on the monthly average spread, the form Estrella and Trubin (2006) use, with an intercept of -0.5333 and a slope of -0.6330 on the spread in percentage points. These are the New York Fed's coefficients: they reproduce every probability of its published file (allmonth.xls). Estrella and Trubin's own estimate on 1959-2005 Treasury data is -0.6045 and -0.7374.

The 3-month yield is the bond-equivalent yield of the 3-month bill, both yields are monthly averages and the term spread is in percentage points. N is the standard normal cumulative distribution function, Bill Yield and Bill Discount Rate are those of the 3-month bill and Bond Yield the 10-year yield. The formula is as follows:

$$
\text{Bill Yield} = \frac{365 \cdot \text{Bill Discount Rate}}{360 - 91 \cdot \text{Bill Discount Rate}}
$$

$$
\text{Term Spread} = \text{Bond Yield} - \text{Bill Yield}
$$

$$
\text{Recession Probability}_{t+12} = N(-0.5333 - 0.6330 \cdot \text{Term Spread})
$$

The probability of a month is that of a recession twelve months later (the New York Fed dates it in the month it forecasts), between 0 and 1. Yields and the spread are decimals (0.01 for 1%).

**Also known as:** recession probability, yield curve model, term spread probit, New York Fed recession probability.

**References:**

- paper | Estrella, A. and Mishkin, F. S. (1996). "The Yield Curve as a Predictor of U.S. Recessions." Current Issues in Economics and Finance, 2(7), Federal Reserve Bank of New York.
- paper | Estrella, A. and Mishkin, F. S. (1998). "Predicting U.S. Recessions: Financial Variables as Leading Indicators." Review of Economics and Statistics, 80(1), 45-61.
- paper | Estrella, A. and Trubin, M. R. (2006). "The Yield Curve as a Leading Indicator: Some Practical Issues." Current Issues in Economics and Finance, 12(5), Federal Reserve Bank of New York.
- paper | Federal Reserve Bank of New York. Recession probability file (allmonth.xls), the source of the coefficients.
- paper | Federal Reserve Bank of New York. "The Yield Curve as a Leading Indicator." [https://www.newyorkfed.org/research/capital_markets/ycfaq](https://www.newyorkfed.org/research/capital_markets/ycfaq){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [Market Yield on U.S. Treasury Securities at 10-Year Constant Maturity](https://fred.stlouisfed.org/series/GS10){:target="_blank"} (GS10)
- source | FRED (Federal Reserve Bank of St. Louis), [3-Month Treasury Bill Secondary Market Rate, Discount Basis](https://fred.stlouisfed.org/series/TB3MS){:target="_blank"} (TB3MS)
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)

**Args:**

- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "pct_change", "yoy", "zscore:60" or "hp_cycle" (Hodrick-Prescott),
before growth and the date range, on the history before the start date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The 10-Year Yield, 3-Month Yield, Term Spread and Recession Probability per month.

**Notes:**

- With a FRED API key the rates are the New York Fed's own: the monthly average 10-year constant maturity
yield (GS10) and the 3-month bill secondary market rate (TB3MS), converted from its discount basis, from
1934. Without one they are the monthly averages of the U.S. Department of the Treasury's daily par yield
curve from 1990, whose 3-month yield is already bond-equivalent and runs up to about 0.07 percentage points
above the converted secondary market rate, about 0.01 of probability.
- The current month is the average of its days so far.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2026-01-01',
    end_date='2026-10-31',
    fred_api_key='FRED_API_KEY',
)

economics.get_yield_curve_recession_probability()
```

Which returns:

|         |   10-Year Yield |   3-Month Yield |   Term Spread |   Recession Probability |
|:--------|----------------:|----------------:|--------------:|------------------------:|
| 2026-01 |          0.0421 |          0.0365 |        0.0056 |                  0.1878 |
| 2026-02 |          0.0413 |          0.0368 |        0.0045 |                  0.2073 |
| 2026-03 |          0.0425 |          0.0369 |        0.0056 |                  0.188  |
| 2026-04 |          0.0432 |          0.0369 |        0.0063 |                  0.1763 |
| 2026-05 |          0.0448 |          0.0368 |        0.008  |                  0.1498 |
| 2026-06 |          0.0447 |          0.0375 |        0.0072 |                  0.1606 |
| 2026-07 |          0.046  |          0.0382 |        0.0078 |                  0.1519 |
| 2026-08 |          0.0468 |          0.0381 |        0.0087 |                  0.1388 |
| 2026-09 |          0.0499 |          0.0403 |        0.0096 |                  0.1276 |
| 2026-10 |          0.0513 |          0.0415 |        0.0098 |                  0.1242 |

---

## get_mortgage_rate_30_year
Get the weekly average 30-year fixed mortgage rate in the United States (Freddie Mac's Primary Mortgage Market Survey): what new home buyers pay to borrow.

The 30-year fixed mortgage rate is the rate US households borrow at to buy a home, and one of the clearest single transmission points from Federal Reserve policy to the real economy. It answers what a new home buyer pays to borrow, which drives housing affordability and demand.

Freddie Mac publishes it weekly in its Primary Mortgage Market Survey, on Thursdays, as the average of the rates on loans offered from the previous Thursday through Wednesday, not seasonally adjusted, and FRED republishes it. The rate is a decimal fraction per annum (0.0648 for 6.48%).

The 30-year mortgage rate moves with, but is not identical to, the 10-year Treasury yield plus a credit and prepayment spread, since most 30-year mortgages are repaid or refinanced long before they mature. That spread widens when rates are volatile, as the prepayment option borrowers hold is worth more, and when demand for mortgage-backed securities weakens. A higher rate raises the monthly payment of a new loan and prices marginal buyers out of the market before builders scale back new projects, so it is the interest-rate complement to housing starts. It compares with its own history, with the 10-year Treasury yield and with the outstanding mortgage rates households actually pay.

**Also known as:** 30-year mortgage rate, Freddie Mac PMMS rate.

**References:**

- paper | [Freddie Mac, About the Primary Mortgage Market Survey](https://www.freddiemac.com/pmms/about-pmms){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [30-Year Fixed Rate Mortgage Average in the United States](https://fred.stlouisfed.org/series/MORTGAGE30US){:target="_blank"} (MORTGAGE30US)
- source | Freddie Mac, [Primary Mortgage Market Survey, 30-year fixed rate](https://www.freddiemac.com/pmms/docs/PMMS_history.csv){:target="_blank"} (PMMS_history)

**Args:**

- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A single-column ("United States") DataFrame of the weekly
average 30-year fixed mortgage rate, as a decimal fraction per annum.

**Notes:**

- FRED publishes the rate in percentage points; it is rescaled so that every rate the Finance Toolkit returns
is a decimal fraction.
- The data comes from Freddie Mac's Primary Mortgage Market Survey directly without a FRED API key, and from
FRED when a FRED API key is set on the Economics class; both give the same figures.
- The 30-year mortgage rate applies to new loans only: most households hold fixed-rate mortgages taken out
earlier, so a rise reaches their payments only when they move or refinance, and the gap between the new and
the outstanding rate can lock owners into their homes. It is the rate for a well-qualified borrower; others
pay more, and the points and fees paid upfront to lower the rate are not in it. Freddie Mac moved the survey
from a weekly poll of lenders to the rates in loan applications, so the long history joins two methods. Weekly
figures move with single days of bond market volatility.
- Close relatives are the outstanding mortgage rates, the housing starts, the house prices, the long-term
interest rate and the central bank policy rate.
- The 30-year fixed mortgage rates of Freddie Mac come from the applications lenders submit to Freddie Mac for
conventional, conforming, fixed-rate loans to buy an owner-occupied single-family home, for borrowers with good
to excellent credit and a 20% down payment.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2020-01-01', end_date="2025-12-31")

economics.get_mortgage_rate_30_year()
```

Which returns:

| Date       |   United States |
|:-----------|----------------:|
| 2025-12-04 |          0.0619 |
| 2025-12-11 |          0.0622 |
| 2025-12-18 |          0.0621 |
| 2025-12-24 |          0.0618 |
| 2025-12-31 |          0.0615 |

---

## get_outstanding_mortgage_rates
Get the distribution of the interest rates US homeowners pay on the mortgages they already have, from the National Mortgage Database of the FHFA.

The outstanding mortgage rates are the interest rates US homeowners pay on the mortgages they already have.

The National Mortgage Database (NMDB) of the FHFA gives the share of the mortgages outstanding at the end of each quarter with a contract interest rate below 3%, between 3% and 4%, 4% and 5%, 5% and 6%, and at or above 6%, next to their average rate, the contract interest rate at origination, a nominal annual rate (compounded monthly).

This is the measure of the mortgage rate "lock-in": a homeowner with a rate well below the rate on a new mortgage (see the 30-year mortgage rate) gives that rate up when moving, so the further the outstanding rates lie below the market rate, the fewer existing homes come up for sale.

The Market Rate Gap compares the two: the 30-year fixed rate on a new mortgage (the quarterly average of Freddie Mac's weekly Primary Mortgage Market Survey, the 30-year mortgage rate) minus the average rate of the outstanding mortgages. A positive gap means the average homeowner would pay more on a new mortgage.

The cumulative share below X% (4, 5 or 6) adds up the published buckets below it, with $$\text{Share Below}_{3}$$ the share below 3% and $$\text{Share}_{k}$$ the share from k% up to ($$k + 1$$)%. The Market Rate is the average of the weekly 30-year fixed mortgage rates $$\text{Rate}_{w}$$ surveyed in the quarter. The formula is as follows:

$$
\text{Share Below}_{X} = \text{Share Below}_{3} + \sum_{k=3}^{X - 1} \text{Share}_{k}
$$

$$
\text{Market Rate} = \operatorname{mean}\left(\text{Rate}_{w}\right)
$$

$$
\text{Market Rate Gap} = \text{Market Rate} - \text{Average Rate}
$$

A wider gap means more homeowners hold loans far below the market rate and are less likely to move, and the shares below each rate bucket show where those loans sit. The gap alone is not enough: it matters only when a large share of the loans sit below the market rate.

**Also known as:** mortgage rate lock-in, outstanding mortgage rate distribution.

**References:**

- paper | Batzer, R.M., Coste, J.R., Doerner, W.M., & Seiler, M.J. (2024). "The Lock-In Effect of Rising Mortgage Rates." FHFA Working Paper 24-03.
- paper | Fonseca, J., & Liu, L. (2024). "Mortgage Lock-In, Mobility, and Labor Reallocation." The Journal of Finance, 79(6), 3729-3772.

**Args:**

- <u>market (str, optional):</u> The market of the mortgages. Options are: "all" (every mortgage),
"enterprise" (Fannie Mae and Freddie Mac), "government" (government-backed mortgages),
"other conventional" (other conventional mortgages).
Defaults to "all".
- <u>region (str, optional):</u> The area. Options are: "United States" (the country), "Northeast",
"Midwest", "South", "West" (the census regions), "New England", "Middle Atlantic", "East North
Central", "West North Central", "South Atlantic", "East South Central", "West South Central",
"Mountain", "Pacific" (the census divisions), "United States Rural" (rural areas), "United
States Non-Rural" (non-rural areas). Defaults to "United States".
- <u>weighting (str, optional):</u> How the shares and the average rate are weighted. Options are: "loans"
(by the number of mortgages), "balance" (by their unpaid principal balance). Defaults to
"loans".
- <u>cumulative (bool, optional):</u> Whether to return the share of mortgages below 3%,
4%, 5% and 6% instead of the share per bucket. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The quarterly shares of the outstanding mortgages per rate bucket
("Below 3%", "3% to 4%", "4% to 5%", "5% to 6%" and "6% and Above", or "Below 3%"
to "Below 6%" cumulatively), their "Average Rate", the "Market Rate" of a
new 30-year fixed mortgage and the "Market Rate Gap" between the two, all as
decimals (0.192 for 19.2%).

**Notes:**

- The FHFA publishes the shares in percent with one decimal and the average rate
with one decimal (4.4%), so the buckets add up to 100% within rounding (100.1%
for example) and a cumulative share is the sum of the rounded buckets below it.
The average rate moves in steps of 0.1 point, so it can stay the same for several
quarters, and the NMDB has no finer measure of it; the shares, such as the share
below 4%, show the slower drift within such a step. The Market Rate Gap carries the
same rounding of up to 0.05 point.
- The Market Rate is the average of the weekly surveys dated (on a Thursday) in the
quarter, 12 to 14 of them, and the Average Rate is that of the mortgages
outstanding at the end of the quarter, so both belong to the same quarter. The
Market Rate is that of a conventional conforming 30-year fixed mortgage for
every market, region and weighting.
- The NMDB is published about three months after a quarter ends, so the table, the
Market Rate included, ends at the latest quarter of the NMDB.
- See the data: [https://www.fhfa.gov/data/national-mortgage-database-aggregate-statistics](https://www.fhfa.gov/data/national-mortgage-database-aggregate-statistics){:target="_blank"}
- The share of mortgages below 3%, 4%, 5% and 6% (cumulative) is to be compared with the rate on a new mortgage.
- Batzer, Coste, Doerner and Seiler (2024) measure the lock-in of a mortgage as the points by which the market
rate exceeds its origination rate (each point lowers the probability of a sale by 18.1%); Fonseca and Liu
(2024) use the same difference with the opposite sign, the mortgage rate delta.
- The NMDB is a 1-in-20 sample of the closed-end first-lien residential mortgages reported to one of the three
national credit bureaus, quarterly from 2013 Q1 and published about three months after the quarter ends. The
rate is the contract interest rate at origination, a nominal annual rate (compounded monthly for the usual
monthly payments), so an adjustable rate mortgage counts at its initial rate. Each market is a subset of all
mortgages, as the FHFA defines them:
- All Mortgages: every closed-end first-lien single-family mortgage in the NMDB.
- Enterprise: the mortgages acquired by Fannie Mae and Freddie Mac (that are not
guaranteed by a government agency).
- Government: the government insured, guaranteed or direct mortgages (FHA, VA,
USDA).
- Other Conventional: the remaining conventional mortgages (jumbo mortgages, bank
portfolios, private label pools, credit unions and the Federal Home Loan Bank
programs).
- The shares of the outstanding mortgages come in two weightings, as the FHFA publishes them: by the number of
mortgages ("loans", VALUE1 in the NMDB files, "weighted by the number of mortgages at the end of the quarter")
and by the unpaid principal balance ("balance", VALUE2, "weighted by the value of the unpaid principal balance
(UPB) of the mortgage as of the end of the quarter"), see the NMDB Aggregate Statistics Data Dictionary.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-01-01', end_date="2026-06-30")

economics.get_outstanding_mortgage_rates(cumulative=True)[
    ["Below 3%", "Below 4%", "Average Rate", "Market Rate", "Market Rate Gap"]
]
```

Which returns:

| Date   |   Below 3% |   Below 4% |   Average Rate |   Market Rate |   Market Rate Gap |
|:-------|-----------:|-----------:|---------------:|--------------:|------------------:|
| 2025Q1 |      0.205 |      0.531 |          0.043 |        0.0683 |            0.0253 |
| 2025Q2 |      0.202 |      0.521 |          0.043 |        0.0679 |            0.0249 |
| 2025Q3 |      0.198 |      0.51  |          0.044 |        0.0657 |            0.0217 |
| 2025Q4 |      0.195 |      0.501 |          0.044 |        0.0623 |            0.0183 |
| 2026Q1 |      0.193 |      0.494 |          0.044 |        0.0611 |            0.0171 |
| 2026Q2 |      0.192 |      0.491 |          0.044 |        0.0641 |            0.0201 |

---

## get_real_yield_curve
Get the real yield curve of a variety of countries: the yields of inflation-linked government bonds, which pay a return on top of inflation, by maturity.

The real yield curve is the yields of inflation-linked government bonds by maturity: bonds that pay a return on top of inflation. Together with the nominal curve (see the government bond yield curve) it gives the inflation the bond market expects (see the breakeven inflation expectations).

Every curve comes from the official source: the U.S. Department of the Treasury for TIPS, the Bank of England for index-linked gilts and the Deutsche Bundesbank for German federal securities. Index-linked gilts pay the Retail Prices Index (RPI) and the German bonds are indexed to euro area inflation.

Yields are decimal fractions per annum (0.0174 for 1.74%).

A rise in the real curve with the nominal curve unchanged means the breakeven inflation fell. The nominal minus real gap is the breakeven inflation, which also carries an inflation risk and a liquidity premium, so a move in it is not a pure change in expected inflation.

**Also known as:** TIPS yield curve, real Treasury yield curve, index-linked gilt curve, Bund linker real yields, inflation-linked bond yields.

**References:**

- source | U.S. Department of the Treasury, [Daily Treasury Par Real Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve){:target="_blank"} (par-real-yield-curve-rates)
- source | Bank of England, [UK real and implied inflation spot curves](https://www.bankofengland.co.uk/statistics/yield-curves){:target="_blank"} (yield curve archive)
- source | Deutsche Bundesbank, [yields of inflation-linked federal securities and the term structure](https://www.bundesbank.de/en/statistics/money-and-capital-markets){:target="_blank"} (BBSIS, BBSSY)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to retrieve, from
"United States", "United Kingdom" and "Germany". Defaults to None, which
retrieves every country.
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily" (daily data), "weekly" (weekly
data), "monthly" (monthly data). Defaults to "daily".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The real yields as decimals, indexed by date with a column per
country and maturity.

**Notes:**

- There is one column per country and maturity. Weekly and monthly periods take the curve on the last trading
day of each period.
- The real yield curves and their maturities:
- United States: the U.S. Department of the Treasury's real par yield curve of
Treasury Inflation-Protected Securities (TIPS), 5, 7, 10, 20 and 30 years, from
2003, the figures FRED republishes a day later as DFII.
- United Kingdom: the Bank of England's real spot curve of index-linked gilts, 3 to
40 years, from 1985. Index-linked gilts pay the Retail Prices Index (RPI).
- Germany: the real yields of the inflation-linked German federal securities the
Bundesbank publishes, interpolated to constant maturities between 3 and 30 years
from 2014. Germany has four to six of these bonds outstanding at a time, so only
the maturities between its shortest (at least two years) and longest bond are
filled. The bonds are indexed to euro area inflation (HICP excluding tobacco).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-04-01', end_date='2026-09-30')

real_yield_curve = economics.get_real_yield_curve(period='monthly')

real_yield_curve.xs('10Y', axis=1, level='Maturity')
```

Which returns:

|         |   United States |   United Kingdom |   Germany |
|:--------|----------------:|-----------------:|----------:|
| 2026-04 |          0.0194 |           0.0154 |    0.0075 |
| 2026-05 |          0.0207 |           0.0155 |    0.0084 |
| 2026-06 |          0.022  |           0.0172 |    0.0095 |
| 2026-07 |          0.0247 |           0.0188 |    0.0106 |
| 2026-08 |          0.0244 |           0.0184 |    0.0108 |
| 2026-09 |          0.0293 |           0.02   |    0.0132 |

---

## get_breakeven_inflation_expectations
Get the market-implied (Q-measure) breakeven inflation of a variety of countries by maturity: the inflation at which nominal and inflation-linked government bonds earn the same.

Breakeven inflation is the inflation at which nominal and inflation-linked government bonds of the same maturity earn the same. It is the inflation the bond market implies (under the Q-measure), including an inflation risk premium; see the inflation expectations for the expectations of professional forecasters instead.

Every curve comes from the official source: the U.S. Department of the Treasury for the United States (with the 5-year, 5-year forward rate), the Bank of England for the United Kingdom and the Deutsche Bundesbank for Germany. The curve of the United Kingdom is measured against the Retail Prices Index and that of Germany against euro area inflation.

Rates are decimal fractions per annum (0.0221 for 2.21%).

Investors compare breakeven inflation with their own inflation view to choose between nominal and inflation-linked bonds. Besides the inflation risk premium, it holds a liquidity premium: inflation-linked bonds trade less easily than nominal bonds, which lowers breakevens, most visibly in market stress (2008, March 2020), when they fell further than inflation expectations did.

**Also known as:** breakeven inflation rate, market-implied inflation expectations, UK implied inflation, euro area breakeven inflation, Bund linker breakeven.

**References:**

- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)
- source | U.S. Department of the Treasury, [Daily Treasury Par Real Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve){:target="_blank"} (par-real-yield-curve-rates)
- source | Bank of England, [UK real and implied inflation spot curves](https://www.bankofengland.co.uk/statistics/yield-curves){:target="_blank"} (yield curve archive)
- source | Deutsche Bundesbank, [yields of inflation-linked federal securities and the term structure](https://www.bundesbank.de/en/statistics/money-and-capital-markets){:target="_blank"} (BBSIS, BBSSY)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to retrieve, from
"United States", "United Kingdom" and "Germany". Defaults to None, which
retrieves every country.
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily" (daily data), "weekly" (weekly
data), "monthly" (monthly data). Defaults to "daily".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The breakeven inflation as decimals, indexed by date with a column
per country and maturity.

**Notes:**

- There is one column per country and maturity. Weekly and monthly periods take the curve on the last trading
day of each period.
- The breakeven inflation curves and their maturities:
- United States: the U.S. Department of the Treasury's nominal minus real (TIPS) par
yields, 5, 7, 10, 20 and 30 years from 2003, plus the 5-year, 5-year forward rate
("5Y5Y"), the average inflation expected over the five years starting five years
from now, with the formulas FRED uses for T5YIE, T10YIE and T5YIFR.
- United Kingdom: the Bank of England's implied inflation spot curve, 3 to 40 years,
from 1985. It is measured against the Retail Prices Index (RPI), which index-linked
gilts pay and which has run above CPI inflation.
- Germany: the nominal term structure of German federal securities at the remaining
maturity of each inflation-linked federal security minus its real yield,
interpolated to constant maturities between 3 and 30 years from 2014. The bonds are
indexed to euro area inflation (HICP excluding tobacco), which makes this the
euro area's market-implied inflation expectation, priced off its benchmark issuer,
and a free proxy for euro area inflation swaps, which are licensed data. Only the
maturities between the shortest (at least two years) and longest bond are filled.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-04-01', end_date='2026-09-30')

breakeven_inflation = economics.get_breakeven_inflation_expectations(period='monthly')

breakeven_inflation.xs('10Y', axis=1, level='Maturity')
```

Which returns:

|         |   United States |   United Kingdom |   Germany |
|:--------|----------------:|-----------------:|----------:|
| 2026-04 |          0.0246 |           0.0352 |    0.0234 |
| 2026-05 |          0.0238 |           0.0331 |    0.0211 |
| 2026-06 |          0.0224 |           0.0311 |    0.019  |
| 2026-07 |          0.0228 |           0.0322 |    0.0208 |
| 2026-08 |          0.0231 |           0.033  |    0.0221 |
| 2026-09 |          0.0236 |           0.0341 |    0.0224 |

---

## get_yield_decomposition
Decompose the nominal government bond yield into the real yield and the breakeven inflation: how much of the yield pays for expected inflation.

A nominal government bond yield consists of two parts: the real yield of the inflation-linked bond of the same maturity and the breakeven inflation, the part the market demands for inflation.

- Nominal Yield = Real Yield + Breakeven Inflation

A rise of the nominal yield is either a rise of real rates (tighter monetary policy, stronger growth, more supply of bonds) or of inflation compensation (a higher expectation of inflation or a larger inflation risk premium), and the split says which: a 5-year US yield up 0.14 with an unchanged breakeven rose on real rates alone. Next to each part comes its change since the previous period.

The curves are those of the real yield curve and the breakeven inflation expectations, from the official sources: the U.S. Department of the Treasury (par yields, 5 to 30 years), the Bank of England (spot rates, 3 to 40 years) and, for Germany, the Bundesbank (constant maturities between 3 and 30 years). Each source's breakeven is its nominal yield minus its real yield, so the parts add up to the nominal yield in that source's own compounding. UK breakevens are measured against the Retail Prices Index (RPI) and German ones against euro area inflation (HICP excluding tobacco).

**Also known as:** nominal yield decomposition, inflation compensation.

**References:**

- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)
- source | U.S. Department of the Treasury, [Daily Treasury Par Real Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve){:target="_blank"} (par-real-yield-curve-rates)
- source | Bank of England, [UK real and implied inflation spot curves](https://www.bankofengland.co.uk/statistics/yield-curves){:target="_blank"} (yield curve archive)
- source | Deutsche Bundesbank, [yields of inflation-linked federal securities and the term structure](https://www.bundesbank.de/en/statistics/money-and-capital-markets){:target="_blank"} (BBSIS, BBSSY)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries, from the United
States, the United Kingdom and Germany. Defaults to None, which is all three.
- <u>maturities (list[str] &#124; str, optional):</u> The maturities, such as "5Y" or
["5Y", "10Y"], each one both curves of a country have. Defaults to "10Y".
- <u>period (str, optional):</u> The frequency of the data: the curve on the last trading day of
each week or month. Options are: "daily" (daily data), "weekly" (weekly data), "monthly" (monthly
data). Defaults to "daily".
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "pct_change", "yoy", "zscore:60" or "hp_cycle" (Hodrick-Prescott),
before growth and the date range, on the history before the start date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int &#124; list[int], optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class (4 unless set otherwise).
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Nominal Yield, Real Yield, Breakeven Inflation and their Nominal
Change, Real Change and Breakeven Change per country and maturity, with the dates
as the index.

**Notes:**

- The changes are the difference with the previous period the country has a curve for, in decimals (0.0014
for 14 basis points), so a market holiday is not a change. The first period of the date range has no change.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-11-02', end_date='2026-11-10')

economics.get_yield_decomposition(
    countries=['United States', 'Germany'], maturities='5Y'
).xs(('United States', '5Y'), axis=1)
```

Which returns:

|            |   Nominal Yield |   Real Yield |   Breakeven Inflation |   Nominal Change |   Real Change |   Breakeven Change |
|:-----------|----------------:|-------------:|----------------------:|-----------------:|--------------:|-------------------:|
| 2026-11-02 |          0.047  |       0.0231 |                0.0239 |                  |               |                    |
| 2026-11-03 |          0.0474 |       0.0235 |                0.0239 |           0.0004 |        0.0004 |             0      |
| 2026-11-04 |          0.0469 |       0.0239 |                0.023  |          -0.0005 |        0.0004 |            -0.0009 |
| 2026-11-05 |          0.0459 |       0.0233 |                0.0226 |          -0.001  |       -0.0006 |            -0.0004 |
| 2026-11-06 |          0.0464 |       0.0235 |                0.0229 |           0.0005 |        0.0002 |             0.0003 |
| 2026-11-09 |          0.0467 |       0.0242 |                0.0225 |           0.0003 |        0.0007 |            -0.0004 |
| 2026-11-10 |          0.0481 |       0.0256 |                0.0225 |           0.0014 |        0.0014 |             0      |

---

## get_model_inflation_expectations
Get the US inflation expected over the next 1 to 30 years by the model of the Federal Reserve Bank of Cleveland, which combines Treasury yields, inflation data, inflation swaps and survey forecasts, monthly from 1982.

Model-based inflation expectations are the inflation expected over the next 1 to 30 years as a model of the Federal Reserve Bank of Cleveland estimates them, monthly from 1982, from Treasury yields, inflation data, inflation swaps and survey forecasts. Breakeven inflation (see the breakeven inflation expectations) is the gap between nominal and real Treasury yields, which also holds an inflation risk premium and the liquidity premium of TIPS; survey forecasts (see the inflation expectations) hold neither but come from a few forecasters a few times a year. The Cleveland Fed's model splits the nominal Treasury yields into the expected inflation, the inflation risk premium, the real risk premium and the real interest rate.

The expected inflation of each horizon is the average yearly CPI inflation over the next 1 to 30 years, a decimal fraction (0.0304 for 3.04%).

Reading the horizons against each other shows the expected path of inflation, and a long horizon above a short one says the model expects inflation to pick up. Because the model splits the Treasury yields into expected inflation and premia from estimated inputs, compare it with the breakeven and survey measures, since the three can disagree when the premia change.

**Also known as:** Cleveland Fed inflation expectations, model-based inflation expectations, expected inflation term structure.

**References:**

- paper | Haubrich, J., Pennacchi, G., & Ritchken, P. (2012). Inflation Expectations, Real Rates, and Risk Premia: Evidence from Inflation Swaps. The Review of Financial Studies, 25(5), 1588-1629. [https://doi.org/10.1093/rfs/hhs003](https://doi.org/10.1093/rfs/hhs003){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [Expected Inflation, 1 to 30 years (Federal Reserve Bank of Cleveland)](https://fred.stlouisfed.org/series/EXPINF1YR){:target="_blank"} (EXPINF1YR to EXPINF30YR)

**Args:**

- <u>maturity_years (list[int] &#124; str &#124; None, optional):</u> The horizons in years, from 1 to 30, e.g. [1, 5, 10]
(or "1,5,10"). Defaults to None, which retrieves 1, 2, 5, 10, 20 and 30 years.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history from 1982, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The expected inflation as decimals, indexed by month with a column per horizon ("1Y" to
"30Y").

**Notes:**

- The data is the Federal Reserve Bank of Cleveland's, retrieved from FRED, one series per horizon; it
requires a FRED API key.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2026-05-01', end_date='2026-11-30', fred_api_key="your_fred_api_key"
)

economics.get_model_inflation_expectations()
```

Which returns:

|         |     1Y |     2Y |     5Y |    10Y |    20Y |    30Y |
|:--------|-------:|-------:|-------:|-------:|-------:|-------:|
| 2026-05 | 0.0354 | 0.0298 | 0.026  | 0.0249 | 0.0249 | 0.0252 |
| 2026-06 | 0.0304 | 0.0276 | 0.0253 | 0.0247 | 0.0249 | 0.0252 |
| 2026-07 | 0.0239 | 0.0244 | 0.0243 | 0.0244 | 0.0249 | 0.0253 |
| 2026-08 | 0.024  | 0.0247 | 0.0249 | 0.025  | 0.0254 | 0.0257 |
| 2026-09 | 0.0266 | 0.0264 | 0.026  | 0.0258 | 0.026  | 0.0261 |
| 2026-10 | 0.0298 | 0.0288 | 0.0278 | 0.0274 | 0.0271 | 0.027  |
| 2026-11 | 0.0304 | 0.0287 | 0.0272 | 0.0267 | 0.0265 | 0.0266 |

---

## get_inflation_expectations
Get the inflation professional forecasters expect over the longer term, from surveys.

Survey-based inflation expectations are the inflation professional forecasters expect over the longer term. Where breakeven inflation (see the breakeven inflation expectations) is the bond market's expectation, priced daily and including risk premia, these are the forecasters' own expectations, with no inflation risk or liquidity premium in them and a longer history.

Every series comes from the official source:

- Germany: the inflation Consensus Economics' forecasters expect over 5 and 10 years, monthly from 1989. The Bundesbank publishes the expected real interest rate, the yield on debt securities outstanding issued by German residents with a residual maturity of 5 to 6 (or 9 to 10) years minus the expected inflation, so adding that yield back gives the expected inflation.
- Euro Area: the average longer-term (five years ahead) HICP inflation forecast of the ECB's quarterly Survey of Professional Forecasters, from 1999.

Rates are decimal fractions (0.0223 for 2.23%).

A higher survey inflation expectation means forecasters see faster price rises over the longer term. Compare it with the central bank's inflation target and with breakeven inflation: the survey moves in steps as forecasters revise, so a move in the breakeven that it does not share points to the bond market's premia rather than to the outlook.

**Also known as:** survey-based inflation expectations, long-term inflation expectations, Consensus Economics inflation forecasts, Survey of Professional Forecasters.

**References:**

- paper | [European Central Bank, Survey of Professional Forecasters](https://www.ecb.europa.eu/stats/ecb_surveys/survey_of_professional_forecasters/html/index.en.html){:target="_blank"}
- source | Deutsche Bundesbank, [survey-based inflation expectations](https://www.bundesbank.de/en/statistics/money-and-capital-markets){:target="_blank"} (BBSEI)
- source | European Central Bank, [Survey of Professional Forecasters, longer-term HICP inflation expectations](https://data.ecb.europa.eu/data/datasets/SPF){:target="_blank"} (SPF/Q.U2.HICP.POINT.LT.Q.AVG)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to retrieve, from
"Germany" and "Euro Area". Defaults to None, which retrieves every country.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data). Quarterly data takes the last month of each quarter. Defaults to None,
which is quarterly when the Economics class was initialized with quarterly=True and otherwise the
highest frequency available: monthly.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The expected inflation as decimals, indexed by month or quarter with
a column per country and horizon.

**Notes:**

- There is one column per country and horizon. With monthly data each survey round of the ECB is shown from
the first month of its quarter until the next round.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-04-01', end_date='2026-09-30')

economics.get_inflation_expectations().xs('5Y', axis=1, level='Maturity')
```

Which returns:

|         |   Germany |   Euro Area |
|:--------|----------:|------------:|
| 2026-04 |    0.0218 |      0.0203 |
| 2026-05 |    0.0216 |      0.0203 |
| 2026-06 |    0.0212 |      0.0203 |
| 2026-07 |    0.0218 |      0.0204 |
| 2026-08 |    0.0219 |      0.0204 |
| 2026-09 |    0.0223 |      0.0204 |

---

## get_central_bank_balance_sheet
Get the total assets of the central banks: how large the balance sheets are that they expanded with asset purchases and lending, and shrink with quantitative tightening.

A central bank's balance sheet grows when it buys assets or lends to banks, as in quantitative easing, and shrinks when it lets them run off, as in quantitative tightening. Its total assets show how large that footprint is.

Each balance sheet comes from the central bank's own publication, in millions of its currency, at the frequency it publishes, for the United States, the Euro Area, Japan, the United Kingdom, Canada and Australia.

The levels are in different currencies, so compare countries through their growth.

**Also known as:** central bank assets, Fed balance sheet, WALCL, H.4.1, Eurosystem balance sheet.

**References:**

- source | Federal Reserve Board, [H.4.1 Factors Affecting Reserve Balances, total assets](https://www.federalreserve.gov/releases/h41/){:target="_blank"} (`RESPPMA_N.WW`)
- source | European Central Bank, [Eurosystem weekly financial statement, total assets](https://data.ecb.europa.eu/data/datasets/ILM){:target="_blank"} (ILM/W.U2.C.T000000.Z5.Z01)
- source | Bank of Japan, [Bank of Japan Accounts, total assets](https://www.stat-search.boj.or.jp/index_en.html){:target="_blank"} (BS01, MABJMTA)
- source | Bank of England, [Bank of England balance sheet, total assets](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (RPQB75A)
- source | Bank of Canada, [Assets and liabilities, total assets](https://www.bankofcanada.ca/valet/observations/V36610/json){:target="_blank"} (V36610)
- source | Reserve Bank of Australia, [Reserve Bank of Australia Liabilities and Assets, total assets](https://www.rba.gov.au/statistics/tables/csv/a1-data.csv){:target="_blank"} (A1, ARBAATAW)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to retrieve, from "United States", "Euro Area",
"Japan", "United Kingdom", "Canada" and "Australia". Defaults to None, which retrieves every country.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "weekly" (weekly data), "monthly"
(monthly data), "quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is
weekly when every country asked for publishes weekly and monthly otherwise, or quarterly when the
Economics class was initialized with quarterly=True.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history of each balance sheet, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The total assets in millions of each country's currency, indexed by week, month, quarter or
year with a column per country.

**Notes:**

- Longer periods take the balance sheet at the end of each period: the last week, month or quarter published
in it.
- The total assets of each central bank balance sheet:
- United States: the Federal Reserve's total assets on Wednesday of every week, from the consolidated
statement of condition of all Federal Reserve Banks in the H.4.1 release, from December 2002.
- Euro Area: the total assets of the Eurosystem (the ECB and the national central banks of the euro area) in
its weekly consolidated financial statement, drawn up each Friday, from 1999.
- Japan: the Bank of Japan's total assets at the end of every month, from the Bank of Japan Accounts, from
April 1998.
- United Kingdom: the total assets of the Bank of England's consolidated balance sheet at the end of every
quarter from September 2013, published about five quarters after the quarter ends.
- Canada: the Bank of Canada's total assets on Wednesday of every week, from December 1980.
- Australia: the Reserve Bank of Australia's total assets on Wednesday of every week (statistical table
A1), from July 2013.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2024-01-01', end_date='2025-06-30')

economics.get_central_bank_balance_sheet(period='quarterly')
```

Which returns:

|        |   United States |   Euro Area |     Japan |   United Kingdom |   Canada |   Australia |
|:-------|----------------:|------------:|----------:|-----------------:|---------:|------------:|
| 2024Q1 |         7484739 |     6619689 | 756423100 |           939418 |   306791 |      531303 |
| 2024Q2 |         7231163 |     6522003 | 753670900 |           933372 |   272975 |      425914 |
| 2024Q3 |         7080059 |     6398397 | 753299200 |           903340 |   278711 |      428716 |
| 2024Q4 |         6885963 |     6357247 | 747992000 |           855095 |   280744 |      418331 |
| 2025Q1 |         6740253 |     6246998 | 729766900 |           861868 |   250021 |      423310 |
| 2025Q2 |         6662200 |     6232169 | 717494200 |           855389 |   245352 |      401165 |

---

## get_net_liquidity
Get US net liquidity: the Federal Reserve's total assets less the Treasury General Account and the overnight reverse repo, the part of the Fed's balance sheet that reaches banks and markets, daily with each component.

US net liquidity is the part of the Federal Reserve's balance sheet that reaches banks and markets: its total assets less the Treasury General Account and the overnight reverse repo. Money in the Treasury General Account (TGA, the cash account of the Treasury at the Fed) and in the overnight reverse repo (ON RRP) facility is drained from the banking system, so a rising TGA or ON RRP lowers bank reserves even when the balance sheet does not change, as the H.4.1 release's factors supplying and absorbing reserve balances show.

The difference is a market convention for the dollar liquidity available to markets, not an official statistic. In 2021-2022 the TGA and the ON RRP facility each swung by more than a trillion dollars while the Fed's assets grew and then shrank.

Board of Governors of the Federal Reserve System. Factors Affecting Reserve Balances (H.4.1), table 1.

The formula is as follows:

$$
\text{Net Liquidity} = \text{Federal Reserve Total Assets} - \text{Treasury General Account} - \text{Overnight Reverse Repo}
$$

The Treasury's cash and the money funds' parking move the measure as well as the Fed's asset purchases, so split net liquidity into its components before reading a policy effect.

**Also known as:** Fed net liquidity, dollar liquidity.

**References:**

- source | Federal Reserve Board, [H.4.1 Factors Affecting Reserve Balances, total assets](https://www.federalreserve.gov/releases/h41/){:target="_blank"} (`RESPPMA_N.WW`)
- source | U.S. Department of the Treasury, [Daily Treasury Statement, Treasury General Account closing balance](https://fiscaldata.treasury.gov/datasets/daily-treasury-statement/){:target="_blank"} (`operating_cash_balance`)
- source | Federal Reserve Bank of New York, [Overnight reverse repurchase agreements, amount accepted](https://www.newyorkfed.org/markets/desk-operations/reverse-repo){:target="_blank"} (rp/results)

**Args:**

- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "daily" (daily data), "weekly"
(weekly data), "monthly" (monthly data), "quarterly" (quarterly data), "yearly" (yearly data).
Defaults to None, which is daily, or quarterly when the Economics class was initialized with
quarterly=True.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history from 2005, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Federal Reserve's total assets ("Fed Total Assets"), the "Treasury General Account", the
"Overnight Reverse Repo" and the "Net Liquidity" in millions of US dollars, indexed by business day (or
period).

**Notes:**

- The data ends on the last business day every component is published for. Weekly, monthly, quarterly and
yearly periods take the last business day of each period.
- The Federal Reserve's assets are matched on the liability side mainly by bank reserves, currency, the Treasury
General Account (TGA, the Treasury's cash account at the Fed) and overnight reverse repurchase agreements (ON
RRP, cash money market funds and others place with the Fed overnight).
- Every component comes from its publisher, daily from October 2005, when the Daily Treasury Statement starts:
- Federal Reserve Total Assets: the Wednesday level of the consolidated statement of condition of all Federal
Reserve Banks in the weekly H.4.1 release (the series FRED republishes as WALCL), held from each Wednesday
until the next. The release follows on Thursday, so the latest days use the last Wednesday published.
- Treasury General Account: the closing balance of the Treasury's account at the Federal Reserve in the Daily
Treasury Statement, published the next business day.
- Overnight Reverse Repo: the amount accepted in the New York Fed's overnight reverse repo operations of the
day, published the same afternoon; zero before the facility opened in 2013.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-11-16', end_date='2026-11-30')

economics.get_net_liquidity()
```

Which returns:

|            |   Fed Total Assets |   Treasury General Account |   Overnight Reverse Repo |   Net Liquidity |
|:-----------|-------------------:|---------------------------:|-------------------------:|----------------:|
| 2026-11-16 |            6758867 |                     895774 |                      182 |         5862911 |
| 2026-11-17 |            6758867 |                     921222 |                      351 |         5837294 |
| 2026-11-18 |            6741452 |                     892310 |                      331 |         5848811 |
| 2026-11-19 |            6741452 |                     891223 |                      405 |         5849824 |
| 2026-11-20 |            6741452 |                     880764 |                      401 |         5860287 |
| 2026-11-23 |            6741452 |                     898796 |                      350 |         5842306 |
| 2026-11-24 |            6741452 |                     958390 |                      301 |         5782761 |
| 2026-11-25 |            6732044 |                     923563 |                      300 |         5808181 |
| 2026-11-27 |            6732044 |                     965602 |                      350 |         5766092 |
| 2026-11-30 |            6732044 |                    1031763 |                      242 |         5700039 |

---

## get_natural_rate_of_interest
Get the natural rate of interest (r-star): the real short-term interest rate that neither stimulates nor restrains the economy once it grows at its potential with stable inflation, as the New York Fed estimates it every quarter.

The natural rate of interest cannot be observed, so it is estimated from what it does: a real rate above the natural rate pushes output below its potential, and output below potential lowers inflation. It is the neutral level of the policy rate, as in the Taylor rule. The estimates are uncertain and are revised as data arrive, so they are better read as a broad trend than as a precise level.

The New York Fed publishes the one-sided estimates, which use only the data up to each quarter, and re-estimates the whole history with every quarter's data, so past values are revised.

The Laubach-Williams Natural Rate of Laubach and Williams (2003) is estimated with a Kalman filter together with potential output and its trend growth, from an IS curve, in which a real rate above the natural rate lowers output relative to potential, and a Phillips curve, in which output above potential raises inflation. The natural rate follows the trend growth of the economy and other determinants, such as savings and the demand for safe assets, which follow a random walk.

The formula for the Laubach-Williams Natural Rate defines the Output Gap as the gap between the log of real GDP and the log of potential real GDP:

$$
\text{Output Gap} = \text{Log Real GDP} - \text{Log Potential Real GDP}
$$

The natural rate moves with the Trend Growth of potential output, at an annual rate and with an estimated weight c, and with the Other Determinants:

$$
\text{Natural Rate} = c \cdot \text{Trend Growth} + \text{Other Determinants}
$$

Laubach and Williams found that the natural rate of the United States varied considerably over time and moved with the trend growth rate of output. It covers the United States only.

A higher Laubach-Williams Natural Rate means a higher real short rate is needed before policy restrains the United States economy. Compare the real policy rate with it, and read the trend rather than one quarter, since each release re-estimates the past.

The Holston-Laubach-Williams Natural Rate of Holston, Laubach and Williams (2017) applies the Laubach-Williams model to the United States, Canada and the euro area, with the trend growth entering one for one. Since 2023 it accounts for the COVID-19 pandemic with a time-varying volatility and a supply shock indicator.

The formula for the Holston-Laubach-Williams Natural Rate defines the Output Gap as the gap between the log of real GDP and the log of potential real GDP:

$$
\text{Output Gap} = \text{Log Real GDP} - \text{Log Potential Real GDP}
$$

The natural rate is the Trend Growth of potential output, at an annual rate, plus the Other Determinants:

$$
\text{Natural Rate} = \text{Trend Growth} + \text{Other Determinants}
$$

Holston, Laubach and Williams find that the natural rate fell to historically low levels in all three economies in the decades before the pandemic, partly with a slower trend growth, and that the declines resemble each other, which points to global forces.

A real short rate above the estimate restrains output and one below it stimulates it, so comparing the real rate with this estimate reads the stance of policy. The estimates are uncertain and revised as each quarter's data arrive, so read the trend rather than the level, and expect an earlier date to differ from the first published figure.

The output gap is the gap of output from its potential, so a positive value means output above potential and a negative one below it. It enters the estimate through the IS and Phillips relations, so read it with the natural rate rather than alone.

**Also known as:**

- Laubach-Williams Natural Rate: LW, Laubach-Williams r-star, r*, neutral real rate
- Holston-Laubach-Williams Natural Rate: HLW, r-star, r*, neutral rate of interest, equilibrium real interest rate

**References:**

- paper | Laubach-Williams Natural Rate: Laubach, T., & Williams, J. C. (2003). "Measuring the Natural Rate of Interest." Review of Economics and Statistics, 85(4), 1063-1070.
- paper | Holston-Laubach-Williams Natural Rate: Holston, K., Laubach, T., & Williams, J. C. (2017). "Measuring the Natural Rate of Interest: International Trends and Determinants." Journal of International Economics, 108, S59-S75.
- paper | Holston-Laubach-Williams Natural Rate: Holston, K., Laubach, T., & Williams, J. C. (2023). "Measuring the Natural Rate of Interest after COVID-19." Federal Reserve Bank of New York Staff Reports, no. 1063.
- source | Federal Reserve Bank of New York, [Holston-Laubach-Williams and Laubach-Williams estimates of the natural rate of interest](https://www.newyorkfed.org/research/policy/rstar){:target="_blank"} (Holston_Laubach_Williams_current_estimates, Laubach_Williams_current_estimates)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to retrieve, from "United States", "Canada"
and "Euro Area" (only the United States for the Laubach-Williams model). Defaults to None, which
retrieves every country the model covers.
- <u>model (str, optional):</u> The model of the estimates. Options are: "holston_laubach_williams"
(Holston-Laubach-Williams Natural Rate, for the United States, Canada and the euro area),
"laubach_williams" (Laubach-Williams Natural Rate, for the United States). Defaults to
"holston_laubach_williams".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history from 1961, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The natural rate, trend growth, other determinants and output gap as decimals, indexed by
quarter with a (Country, Component) column each.

**Notes:**

- The estimates are the Federal Reserve Bank of New York's (Measuring the Natural Rate of
Interest, [https://www.newyorkfed.org/research/policy/rstar](https://www.newyorkfed.org/research/policy/rstar){:target="_blank"}), not official forecasts of the New
York Fed. Trend growth is annualized; every component is a decimal (0.01 for 1%).
- With growth=True the change is the relative change of each component, which a rate near zero
makes large: lag-differences are often more telling (transform="diff").

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-01-01', end_date='2026-06-30')

economics.get_natural_rate_of_interest().xs('Natural Rate', axis=1, level='Component')
```

Which returns:

|        |   United States |   Canada |   Euro Area |
|:-------|----------------:|---------:|------------:|
| 2025Q1 |          0.0079 |   0.0203 |      0.0027 |
| 2025Q2 |          0.0091 |   0.0191 |      0.0017 |
| 2025Q3 |          0.0105 |   0.0192 |      0.0021 |
| 2025Q4 |          0.0089 |   0.0181 |      0.0008 |
| 2026Q1 |          0.0109 |   0.0172 |      0      |
| 2026Q2 |          0.0101 |   0.0176 |      0.0009 |

---

## get_consumer_inflation_expectations
Get the inflation US households expect one, three and five years ahead, monthly from the New York Fed's Survey of Consumer Expectations: the median, the spread of the expectations and the typical point prediction.

Consumer inflation expectations are the inflation US households expect one, three and five years ahead. The New York Fed's Survey of Consumer Expectations asks a rotating panel of about 1,300 US household heads every month how likely they think each range of inflation is over the next twelve months and over the twelve months starting two (and, from 2022, four) years from now. The three-year-ahead expectation is therefore the inflation over the twelve months two years from now, and the five-year-ahead one over the twelve months four years from now, not the average over the years until then.

The New York Fed fits a distribution to each respondent's probabilities and reports the median across respondents of the mean of those distributions, with the 25th and 75th percentile across respondents as a measure of disagreement; the point prediction is the single number a respondent gives when asked directly.

The 25th and 75th percentiles bound the middle half of the respondents' expectations, so a wider range means households disagree more about inflation, which is a separate signal from the median moving up or down.

**Also known as:** SCE, household inflation expectations, New York Fed survey.

**References:**

- paper | Armantier, O., Topa, G., van der Klaauw, W., & Zafar, B. (2017). "An Overview of the Survey of Consumer Expectations." Federal Reserve Bank of New York Economic Policy Review, 23(2), 51-72.
- paper | Coibion, O., & Gorodnichenko, Y. (2015). "Is the Phillips Curve Alive and Well after All? Inflation Expectations and the Missing Disinflation." American Economic Journal: Macroeconomics, 7(1), 197-232.
- paper | D'Acunto, F., Malmendier, U., Ospina, J., & Weber, M. (2021). "Exposure to Grocery Prices and Inflation Expectations." Journal of Political Economy, 129(5), 1615-1639.
- source | Survey of Consumer Expectations, [New York Fed, one, three and five-year-ahead inflation expectations](https://www.newyorkfed.org/microeconomics/sce){:target="_blank"} (frbny-sce-data)

**Args:**

- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly" (monthly data),
"quarterly" (quarterly data), "yearly" (yearly data). Defaults to None, which is monthly, or quarterly
when the Economics class was initialized with quarterly=True.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history from 2013, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The expected inflation as decimals, indexed by month (or period) with a (Statistic, Horizon)
column each: the "Median", "25th Percentile" and "75th Percentile" across respondents and the "Median
Point Prediction", one, three and five years ahead ("1Y", "3Y", "5Y").

**Notes:**

- Quarterly and yearly periods take the last month of each period.
- Source: Survey of Consumer Expectations, © 2013-2026 Federal Reserve Bank of New York (FRBNY). The SCE data
are available without charge at [http://www.newyorkfed.org/microeconomics/sce](http://www.newyorkfed.org/microeconomics/sce){:target="_blank"} and may be used subject to
license terms posted there. FRBNY disclaims any responsibility for this analysis and interpretation of
Survey of Consumer Expectations data.
- Household expectations run above those of professional forecasters (see the inflation expectations) and of the
bond market (see the breakeven inflation expectations), and react more to the prices households pay often,
such as gasoline (Coibion and Gorodnichenko, 2015) and groceries (D'Acunto, Malmendier, Ospina and Weber,
2021).

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-05-01', end_date='2026-10-31')

economics.get_consumer_inflation_expectations(show_columns='Median')
```

Which returns:

|         |     1Y |     3Y |     5Y |
|:--------|-------:|-------:|-------:|
| 2026-05 | 0.0346 | 0.0313 | 0.0302 |
| 2026-06 | 0.0367 | 0.0334 | 0.03   |
| 2026-07 | 0.0363 | 0.0326 | 0.0302 |
| 2026-08 | 0.0358 | 0.0319 | 0.0301 |
| 2026-09 | 0.039  | 0.0325 | 0.03   |
| 2026-10 | 0.0391 | 0.0329 | 0.03   |

---

## get_sovereign_debt_crisis
Get the sovereign debt crisis dummy of a variety of countries from the Global Macro Database (GMDB): whether a country was in a sovereign debt crisis in each year.

A sovereign debt crisis is a year in which a country defaults on or restructures its government debt. The series answers whether, and how often, a government failed to pay its creditors on the original terms, the history that shapes the risk premium on its debt and the conditions it can borrow on.

The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) dates these crises in the style of Reinhart and Rogoff, as a yearly binary series rather than a continuous economic one: 1 marks a year in which a country was in a sovereign debt crisis and 0 a year in which it was not, and the year is blank where the GMDB has no record.

The dummy shows where crises cluster, in time and across countries, and serves as the event to study what comes before and after a default. Reinhart and Rogoff (2011) find that banking crises often precede or accompany sovereign debt crises, as governments take over the debts of banks and see revenue fall in the recession. A country's record compares with its own history and with countries of a similar income level.

**Also known as:** sovereign default, debt crisis dummy.

**References:**

- paper | Reinhart, C. M. and Rogoff, K. S. (2009). This Time Is Different: Eight Centuries of Financial Folly. Princeton University Press.
- paper | Reinhart, C. M. and Rogoff, K. S. (2011). "From Financial Crash to Debt Crisis." American Economic Review, 101(5), 1676-1706.
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Sovereign debt crisis](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (SovDebtCrisis)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Sovereign Debt Crisis dummy

**Notes:**

- The crisis dating stops short of the present and ends in a different year per country (2017 for Argentina,
for example), so the years after it are NaN rather than 0.
- Reinhart and Rogoff (2009) define a sovereign default as the failure to pay principal or interest on the due
date or within the grace period, and count a restructuring, the rescheduling of debt on terms less favourable to
creditors than the original ones, as a default too. A crisis can last several years, from the default until the
debt is settled.
- The sovereign debt crisis dummy treats a small missed payment and a deep restructuring with large losses for
creditors the same, and says nothing about the size of the haircut or of the debt involved. Datings differ
across chronologies, in which defaults count (external debt only, or domestic debt as well, which Reinhart and
Rogoff include) and in when a crisis ends, so the same country can show different crisis years in different
sources. Inflating debt away or forcing domestic banks to hold government bonds reduces the real value of debt
without a formal default and is not counted. Recent years are filled in with a lag.
- Close relatives are the banking crisis and currency crisis indicators, the government debt to GDP ratio, the
government debt dynamics, the government interest expenditure to revenue ratio and the long-term interest rate.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2005-12-31")

economics.get_sovereign_debt_crisis(countries=["Argentina", "Ecuador", "Greece"])
```

Which returns:

|      |   Argentina |   Ecuador |   Greece |
|:-----|------------:|----------:|---------:|
| 1999 |           0 |         1 |        0 |
| 2000 |           0 |         0 |        0 |
| 2001 |           1 |         0 |        0 |
| 2002 |           0 |         0 |        0 |
| 2003 |           0 |         0 |        0 |
| 2004 |           0 |         0 |        0 |
| 2005 |           1 |         0 |        0 |

---

## get_currency_crisis
Get the currency crisis dummy of a variety of countries from the Global Macro Database (GMDB): whether a country was in a currency crisis in each year.

A currency crisis is a year in which a country's exchange rate depreciates sharply and disorderly or collapses. The series answers whether a country's currency lost a large part of its value in a year, an event that raises the burden of foreign-currency debt, feeds into inflation and often comes with a recession.

The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) dates these crises in the style of Reinhart and Rogoff, as a yearly binary series rather than a continuous economic one: 1 marks a year in which a country was in a currency crisis and 0 a year in which it was not, and the year is blank where the GMDB has no record. Reinhart and Rogoff (2009) date a currency crash as an annual depreciation against the US dollar, or the relevant anchor currency, of 15% or more.

The dummy shows where crises cluster, in time and across countries, and serves as the event to study what comes before and after a collapse. Kaminsky and Reinhart (1999) find that currency crises often follow the start of banking crises, the twin crises, and that both tend to follow a boom in credit. A country's record compares with its own history and with countries that share its exchange rate regime and inflation record.

**Also known as:** currency collapse, exchange rate crisis dummy.

**References:**

- paper | Reinhart, C. M. and Rogoff, K. S. (2009). This Time Is Different: Eight Centuries of Financial Folly. Princeton University Press.
- paper | Frankel, J. A. and Rose, A. K. (1996). "Currency Crashes in Emerging Markets: An Empirical Treatment." Journal of International Economics, 41(3-4), 351-366.
- paper | Laeven, L. and Valencia, F. (2020). "Systemic Banking Crises Database II." IMF Economic Review, 68(2), 307-361.
- paper | Kaminsky, G. L. and Reinhart, C. M. (1999). "The Twin Crises: The Causes of Banking and Balance-of-Payments Problems." American Economic Review, 89(3), 473-500.
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Currency crisis](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (CurrencyCrisis)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Currency Crisis dummy

**Notes:**

- The crisis dating stops short of the present and ends in a different year per country, so the years after
it are NaN rather than 0.
- Other chronologies use larger thresholds combined with an acceleration of the depreciation: Frankel and Rose
(1996) count a depreciation of at least 25% that is also an increase of at least 10% in the rate of
depreciation, and Laeven and Valencia (2020) one of at least 30% that is also at least 10 percentage points
above the year before.
- A threshold on the depreciation alone counts any large fall, including steady depreciations in countries with
high inflation that are not crises in the usual sense, which is why other chronologies add the acceleration
condition. It misses attacks that a central bank defends with reserves or sharp rate rises, and the
depreciations that capital controls or an official rate hide while a parallel market rate collapses. A dummy
treats a 16% fall and a collapse of the currency alike, and different chronologies give different crisis years
for the same country. Recent years are filled in with a lag.
- Close relatives are the banking crisis and sovereign debt crisis indicators, the exchange rates, the real
effective exchange rate, the foreign exchange reserves and the current account balance to GDP ratio.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='1990-01-01', end_date="2025-12-31")

economics.get_currency_crisis(countries='Turkey')
```

Which returns:

|      |   Turkey |
|:-----|---------:|
| 2015 |        0 |
| 2016 |        0 |
| 2017 |        0 |
| 2018 |          |
| 2019 |          |

---

## get_banking_crisis
Get the banking crisis dummy of a variety of countries from the Global Macro Database (GMDB): whether a country was in a systemic banking crisis in each year.

A systemic banking crisis is a year of bank runs, large-scale bank failures or government intervention to prevent them. The series answers whether a country's banking system was in distress in a year, an event that typically comes with a deep recession, a sharp rise in public debt and a long recovery.

The Global Macro Database (GMDB) of Müller, Xu, Lehbib and Chen (2025) dates these crises in the style of Reinhart and Rogoff, as a yearly binary series rather than a continuous economic one: 1 marks a year in which a country was in a systemic banking crisis and 0 a year in which it was not, and the year is blank where the GMDB has no record.

The dummy shows where crises cluster, in time and across countries, and serves as the event to study what comes before and after a banking crisis. Kaminsky and Reinhart (1999) find that banking crises often precede currency crises and that both tend to follow a boom in credit, and Reinhart and Rogoff (2011) that banking crises often precede or accompany sovereign debt crises, as governments take over the debts of banks. The record compares with the country's own history and with that of countries with similar financial systems, and alongside the credit to GDP gap, the leading signal of credit booms.

**Also known as:** banking panic, financial crisis dummy, systemic banking crisis.

**References:**

- paper | Reinhart, C. M. and Rogoff, K. S. (2009). This Time Is Different: Eight Centuries of Financial Folly. Princeton University Press.
- paper | Reinhart, C. M. and Rogoff, K. S. (2011). "From Financial Crash to Debt Crisis." American Economic Review, 101(5), 1676-1706.
- paper | Laeven, L. and Valencia, F. (2020). "Systemic Banking Crises Database II." IMF Economic Review, 68(2), 307-361.
- paper | Kaminsky, G. L. and Reinhart, C. M. (1999). "The Twin Crises: The Causes of Banking and Balance-of-Payments Problems." American Economic Review, 89(3), 473-500.
- paper | Müller, K., Xu, C., Lehbib, M. and Chen, Z. (2025). "The Global Macro Database: A New International Macroeconomic Dataset." NBER Working Paper 33714.
- paper | [Global Macro Database, Documentation](https://www.globalmacrodata.com/documentation.html){:target="_blank"}
- source | Global Macro Database, [Banking crisis](https://www.globalmacrodata.com/documentation.html){:target="_blank"} (BankingCrisis)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> A list of countries or a single country to include in the results. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over trailing periods (e.g. a trailing-4-quarter sum). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>gmdb_forecasts (bool, optional):</u> Whether to include the years the Global Macro
Database projects, from the IMF's World Economic Outlook, up to five years
ahead. Only applies to data from the Global Macro Database. Defaults to
False, which ends a series with its last observation.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Banking Crisis dummy

**Notes:**

- The crisis dating stops short of the present and ends in a different year per country, so the years after
it are NaN rather than 0.
- Reinhart and Rogoff (2009) date a systemic banking crisis by events: bank runs that lead to the closure, merger
or public takeover of financial institutions, or, without runs, the closure, merger, takeover or large-scale
government assistance of an important financial institution that marks the start of a string of similar
outcomes. Laeven and Valencia (2020) require both significant signs of distress in the banking system and
significant policy intervention, such as extensive liquidity support, large guarantees or nationalisations,
which gives a stricter, policy-based dating.
- Dating a banking crisis by events depends on when interventions become visible, so the start of a crisis can be
dated late, after problems built up for years, and its end is uncertain. A dummy treats a crisis in a few banks
the same as the collapse of the whole system and says nothing about its fiscal cost or the loss of output.
Chronologies differ on which episodes count as systemic and on their years, so the same country can show
different crisis years in different sources, and recent years are filled in with a lag.
- Close relatives are the sovereign debt crisis and currency crisis indicators, the credit to GDP gap, the credit
to GDP ratio, the debt service ratio and the financial stress indices.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2005-01-01', end_date="2025-12-31")

economics.get_banking_crisis(countries=['United States', 'United Kingdom'])
```

Which returns:

|      |   United States |   United Kingdom |
|:-----|----------------:|-----------------:|
| 2005 |               0 |                0 |
| 2006 |               0 |                0 |
| 2007 |               1 |                0 |
| 2008 |               0 |                1 |
| 2009 |               0 |                0 |
| 2010 |               0 |                0 |
| 2011 |               0 |                0 |
| 2012 |               0 |                0 |
| 2013 |               0 |                0 |
| 2014 |               0 |                0 |
| 2015 |               0 |                0 |
| 2016 |               0 |                0 |
| 2017 |               0 |                0 |
| 2018 |               0 |                0 |
| 2019 |               0 |                0 |
| 2020 |               0 |                0 |
| 2021 |               0 |                0 |
| 2022 |               0 |                0 |
| 2023 |               0 |                0 |
| 2024 |               0 |                0 |
| 2025 |               0 |                0 |

---

## get_credit_to_gdp_gap
Get the credit-to-GDP gap: how far the ratio of credit to the private non-financial sector to GDP lies above or below its long-term trend, in percentage points of GDP.

The credit-to-GDP gap is how far the ratio of credit to the private non-financial sector to GDP lies above or below its long-term trend, in percentage points of GDP. The trend is a one-sided Hodrick-Prescott filter with a smoothing parameter of 400,000, which only uses the quarters up to each point, so the gap is what was known at the time.

The credit is all credit to households and non-financial corporations from all lenders, banks and non-banks, at market value. The Bank for International Settlements compiles the gap for around 45 economies, quarterly and back to the 1950s for some.

A gap that stays above two percentage points of GDP has preceded most banking crises of the past decades, often by several years, which is why Basel III uses it as the guide for the countercyclical capital buffer: banks hold extra capital when the gap is wide (Drehmann and Tsatsaronis, 2014). A negative gap means credit grew slower than its trend, as it did in most advanced economies after the 2008 crisis.

**Also known as:** credit gap, Basel gap, credit-to-GDP deviation from trend.

**References:**

- paper | Drehmann, M. and Tsatsaronis, K. (2014). "The credit-to-GDP gap and countercyclical capital buffers: questions and answers." BIS Quarterly Review, March 2014: [https://www.bis.org/publ/qtrpdf/r_qt1403g.htm](https://www.bis.org/publ/qtrpdf/r_qt1403g.htm){:target="_blank"}
- source | Bank for International Settlements, [Credit-to-GDP gaps](https://data.bis.org/topics/CREDIT_GAPS){:target="_blank"} (WS_CREDIT_GAP)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The quarterly credit-to-GDP gap as a decimal fraction of GDP
(-0.05 for five percentage points below the trend), with a column per country.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-01-01', end_date="2025-12-31")

economics.get_credit_to_gdp_gap(countries=['United States', 'Euro Area', 'China', 'Japan'])
```

Which returns:

|        |   United States |   Euro Area |   China |   Japan |
|:-------|----------------:|------------:|--------:|--------:|
| 2025Q1 |         -0.126  |     -0.1909 | -0.0443 |  0.0461 |
| 2025Q2 |         -0.1236 |     -0.1894 | -0.053  |  0.0335 |
| 2025Q3 |         -0.12   |     -0.1873 | -0.0639 |  0.0418 |
| 2025Q4 |         -0.1159 |     -0.1815 | -0.0769 |  0.0587 |

---

## get_debt_service_ratio
Get the debt service ratio: the share of income that goes to interest payments and repayments of debt.

The debt service ratio is the share of income that goes to interest payments and repayments of debt. It captures both how much is borrowed and at what rate, so it rises when rates go up even if the debt itself does not. It is a leading indicator of financial stress: a high debt service ratio held back spending and preceded the downturns after several credit booms (Drehmann and Juselius, 2012).

The Bank for International Settlements computes it for the private non-financial sector of around 30 economies, and for households and non-financial corporations separately for about half of them, quarterly from 1999. The debt service is interest plus amortisation, assuming the average remaining maturity of the debt, and the income is disposable income plus interest paid for households, and gross operating surplus plus interest paid for corporations.

The ratio is a decimal share of income, so 0.15 means 15% of income goes to interest and repayments. Repayments count with interest, so a longer average maturity lowers the ratio at a given debt, and a fall can reflect a longer maturity rather than a lighter debt load.

**Also known as:** DSR, debt service burden, debt service-to-income ratio.

**References:**

- paper | Drehmann, M. and Juselius, M. (2012). "Do debt service costs affect macroeconomic and financial stability?" BIS Quarterly Review, September 2012: [https://www.bis.org/publ/qtrpdf/r_qt1209e.htm](https://www.bis.org/publ/qtrpdf/r_qt1209e.htm){:target="_blank"}
- paper | Drehmann, M., Illes, A., Juselius, M., & Santos, M. (2015). "How Much Income Is Used for Debt Payments? A New Database for Debt Service Ratios." BIS Quarterly Review, September 2015: [https://www.bis.org/publ/qtrpdf/r_qt1509h.htm](https://www.bis.org/publ/qtrpdf/r_qt1509h.htm){:target="_blank"}
- source | Bank for International Settlements, [Debt service ratios](https://data.bis.org/topics/DSR){:target="_blank"} (WS_DSR)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>borrowers (str, optional):</u> The borrowing sector. Options are: "private" (households and
non-financial corporations together), "households" (households), "corporations" (non-financial
corporations). Defaults to "private", the sector with the
widest coverage.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The quarterly debt service ratio as a decimal fraction of income,
with a column per country.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-01-01', end_date="2025-12-31")

economics.get_debt_service_ratio(countries=['United States', 'Germany', 'China', 'Japan'])
```

Which returns:

|        |   United States |   Germany |   China |   Japan |
|:-------|----------------:|----------:|--------:|--------:|
| 2025Q1 |           0.14  |     0.123 |   0.189 |   0.15  |
| 2025Q2 |           0.14  |     0.123 |   0.189 |   0.15  |
| 2025Q3 |           0.139 |     0.123 |   0.188 |   0.152 |
| 2025Q4 |           0.139 |     0.122 |   0.188 |   0.154 |

---

## get_credit_to_gdp_ratio
Get the total credit to a non-financial sector as a share of GDP: all loans and debt securities owed by households, non-financial corporations or the government.

Total credit to a non-financial sector is all the loans and debt securities that households, non-financial corporations or the government owe, as a share of GDP. The lender can be anyone: banks, other financial institutions, foreign lenders or bond holders. It measures how leveraged an economy is and where the debt sits, such as the high corporate debt in China or the high household debt in Australia and Canada.

Unlike bank lending alone, it also counts market and cross-border funding, so it is comparable across countries where companies borrow from banks (the euro area, Japan) and where they issue bonds (the United States). The Bank for International Settlements compiles it from national financial accounts for around 45 economies, quarterly and back to the 1940s for some.

**Also known as:** total credit to GDP, debt to GDP by sector, private debt to GDP, leverage ratio of the economy.

**References:**

- paper | Bank for International Settlements, How much does the private sector really borrow - a new database for total credit to the private non-financial sector. BIS Quarterly Review, March 2013: [https://www.bis.org/publ/qtrpdf/r_qt1303h.htm](https://www.bis.org/publ/qtrpdf/r_qt1303h.htm){:target="_blank"}
- source | Bank for International Settlements, [Total credit to the non-financial sector](https://data.bis.org/topics/TOTAL_CREDIT){:target="_blank"} (WS_TC)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>borrowers (str, optional):</u> The borrowing sector. Options are: "private" (households and
non-financial corporations), "households" (households), "corporations" (non-financial
corporations), "government" (the government, at nominal value), "non_financial" (all three
together). Defaults to "private", the measure behind the
credit-to-GDP gap.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The quarterly credit as a decimal fraction of GDP (1.5 for 150% of
GDP), with a column per country.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2025-01-01', end_date="2025-12-31")

economics.get_credit_to_gdp_ratio(countries=['United States', 'Euro Area', 'China', 'Japan'])
```

Which returns:

|        |   United States |   Euro Area |   China |   Japan |
|:-------|----------------:|------------:|--------:|--------:|
| 2025Q1 |           1.416 |       1.553 |   2.019 |   1.71  |
| 2025Q2 |           1.41  |       1.545 |   2.018 |   1.701 |
| 2025Q3 |           1.406 |       1.537 |   2.015 |   1.713 |
| 2025Q4 |           1.402 |       1.533 |   2.008 |   1.734 |

---

## get_credit_impulse
Get the credit impulse of a variety of countries: the change in the flow of new credit as a share of GDP, a leading indicator of private demand.

The credit impulse is the change in the flow of new credit as a share of GDP, a leading indicator of private demand. Spending follows new borrowing, not the stock of debt, so GDP growth moves with the change in the flow of credit. Biggs, Mayer and Pick (2009) show that this explains recoveries without credit growth: demand recovers once borrowing stops falling, while the stock of credit still shrinks.

The new credit is that of the last year, against the GDP of that year, and the impulse compares it with the year before, the year-over-year impulse of Biggs. The formula is as follows, with $$X_{t-4}$$ the value four quarters earlier:

$$
\text{New Credit} = \text{Credit} - \text{Credit}_{t-4}
$$

$$
\text{Credit Impulse} = \frac{\text{New Credit}}{\text{GDP}} - \frac{\text{New Credit}_{t-4}}{\text{GDP}_{t-4}}
$$

Credit is the Bank for International Settlements' total credit to the non-financial sector (see the credit to GDP ratio) in national currency, adjusted for breaks, from all lenders, quarterly for around 45 economies.

The impulse is a decimal share of GDP, so 0.02 means new credit was two percentage points of GDP higher than a year before. Each value needs the same quarter of the year before, so the first values come a year after the credit series starts.

**Also known as:** credit impulse, change in new credit, credit flow, second derivative of credit, Chinese credit impulse.

**References:**

- paper | Biggs, M., Mayer, T., & Pick, A. (2009). "Credit and Economic Recovery." De Nederlandsche Bank Working Paper No. 218.
- source | Bank for International Settlements, [Total credit to the non-financial sector](https://data.bis.org/topics/TOTAL_CREDIT){:target="_blank"} (WS_TC)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the data. Defaults to None.
- <u>borrowers (str, optional):</u> The borrowing sector. Options are: "private" (households and
non-financial corporations), "households" (households), "corporations" (non-financial
corporations), "government" (the government, at nominal value), "non_financial" (all three
together). Defaults to "private".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of quarterly impulses before the start date, so a longer
window needs an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The quarterly credit impulse as a decimal fraction of GDP (0.02 for 2% of GDP), with a
column per country.

**Notes:**

- GDP is the sum of the last four quarters that the BIS divides the credit by, taken from its credit-to-GDP
ratio, which it rounds to a tenth of a percentage point, so GDP is exact to about a twentieth of a percent.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2024-01-01', end_date="2025-12-31")

economics.get_credit_impulse(countries=['United States', 'Euro Area', 'China', 'Japan'])
```

Which returns:

|        |   United States |   Euro Area |   China |   Japan |
|:-------|----------------:|------------:|--------:|--------:|
| 2024Q1 |         -0.0339 |     -0.0333 | -0.0221 |  0.0169 |
| 2024Q2 |         -0.0123 |     -0.0149 | -0.0248 |  0.015  |
| 2024Q3 |          0.002  |      0.0043 | -0.0211 | -0.0175 |
| 2024Q4 |         -0.0043 |      0.0035 | -0.0195 | -0.0074 |
| 2025Q1 |         -0.0059 |      0.0162 | -0.0172 | -0.0299 |
| 2025Q2 |         -0.0108 |      0.009  | -0.0102 | -0.0203 |
| 2025Q3 |         -0.0125 |      0.0094 | -0.0184 |  0.0369 |
| 2025Q4 |          0.0156 |      0.0068 | -0.0204 |  0.037  |

---

## get_implied_volatility
Get the implied volatility the option markets price, by market and time to expiry: the volatility indices of Cboe, STOXX and ICE.

Implied volatility is the volatility the option markets price: the market's expectation of how much prices will move until the options expire. Its term structure, how it rises or falls with the time to expiry, is the market-consistent target for calibrating the volatility of equity, rate and commodity models.

The volatility indices of Cboe, STOXX and ICE publish implied volatility per market and maturity.

The markets and their maturities:

- "US Equity" (S&P 500): 9 days to 1 year.
- "Euro Area Equity" (EURO STOXX 50): 1 to 24 months.
- "Emerging Markets Equity", "US Equity Volatility", "US Treasury Bonds", "Crude Oil" and "Gold": 1 month.
- "US Treasury Rates": the MOVE index, 1 month.
- "Japan Government Bonds": 1 month.

The volatility is a decimal fraction per annum (0.155 for a VIX of 15.5), and the MOVE a decimal yield change per annum (0.0105 for a MOVE of 105 basis points). The Cboe SKEW index is not included since it is not a volatility.

The volatility is read across the maturities as a curve, where a rising curve means options price more volatility further out than now. Each index measures a different market, such as bonds or oil, so a level is comparable only with the same index's history.

**Also known as:** VIX, VSTOXX, MOVE index, volatility term structure, implied volatility index, fear index.

**References:**

- paper | Whaley, R. E. (1993). "Derivatives on Market Volatility: Hedging Tools Long Overdue." The Journal of Derivatives, 1(1), 71-84.
- source | Cboe, [volatility indices](https://www.cboe.com/us/indices/){:target="_blank"} (VIX9D, VIX, VIX3M, VIX6M, VIX1Y, VXEEM, VVIX, VXTLT, OVX, GVZ)
- source | STOXX, [VSTOXX sub-indices](https://www.stoxx.com/document/Indices/Current/HistoricalData/h_v6i1.txt){:target="_blank"} (V6I1 to V6I8)
- source | FinancialModelingPrep, [Index Historical Price, ICE BofA MOVE and S&P/JPX JGB VIX (^MOVE, ^SPJGBV)](https://site.financialmodelingprep.com/developer/docs/stable/index-historical-price-eod-light){:target="_blank"} (historical-price-eod/light)

**Args:**

- <u>markets (list[str] &#124; str &#124; None, optional):</u> The markets to retrieve. Options are:
"US Equity", "Euro Area Equity", "Emerging Markets Equity", "US Equity
Volatility", "US Treasury Bonds", "Crude Oil", "Gold", "US Treasury Rates" and
"Japan Government Bonds". Defaults to None, which retrieves every market, with
"US Treasury Rates" (the MOVE) and "Japan Government Bonds" (the JGB VIX) only
when an API key is set.
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily" (daily data), "weekly" (weekly
data), "monthly" (monthly data). Defaults to "daily".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>trailing (int, optional):</u> The trailing window size to use for summing the data over
trailing periods. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: at least a year of daily and weekly, two years of monthly
and three years of quarterly data before the start date, so a longer window needs
an earlier start_date. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The implied volatility as decimals, indexed by date with a column per
market and maturity.

**Notes:**

- The MOVE and the JGB VIX require a FinancialModelingPrep API key on the Economics class.
- There is one column per market and maturity. Weekly and monthly periods take the value on the last trading
day of each period.
- "US Equity" is the Cboe VIX family on S&P 500 options: 9 days (VIX9D, from 2011), 1 month (VIX, from 1990), 3
months (VIX3M), 6 months (VIX6M) and 1 year (VIX1Y, from 2007). "Euro Area Equity" is the VSTOXX sub-indices
on EURO STOXX 50 options, from 1999.
- "Emerging Markets Equity" comes from options on the MSCI Emerging Markets ETF (Cboe VXEEM, from 2011), "US
Equity Volatility" is the volatility of the VIX itself (Cboe VVIX, from 2006) and "US Treasury Bonds" the
price volatility of long Treasuries from options on the 20+ year Treasury bond ETF (Cboe VXTLT, from 2004).
"Crude Oil" and "Gold" come from options on the oil and gold ETFs (Cboe OVX and GVZ, from 2009).
- "US Treasury Rates" is the ICE BofA MOVE index, the normal (basis point) volatility of Treasury yields implied
by 1-month options on 2, 5, 10 and 30-year Treasuries, from 2002. "Japan Government Bonds" is the S&P/JPX JGB
VIX, from options on JGB futures, from 2015.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-04-01', end_date='2026-09-30')

implied_volatility = economics.get_implied_volatility(
    markets=['US Equity', 'Euro Area Equity'], period='monthly'
)

implied_volatility['US Equity']
```

Which returns:

|         |     9D |     1M |     3M |     6M |     1Y |
|:--------|-------:|-------:|-------:|-------:|-------:|
| 2026-04 | 0.1437 | 0.1689 | 0.2008 | 0.2261 | 0.2365 |
| 2026-05 | 0.1259 | 0.1532 | 0.1866 | 0.216  | 0.2306 |
| 2026-06 | 0.1373 | 0.1645 | 0.19   | 0.215  | 0.2303 |
| 2026-07 | 0.1305 | 0.1599 | 0.1902 | 0.2134 | 0.2294 |
| 2026-08 | 0.1234 | 0.1492 | 0.1753 | 0.2017 | 0.2187 |
| 2026-09 | 0.142  | 0.1634 | 0.1837 | 0.2035 | 0.218  |

---

## get_stress_test_scenario
Get the scenarios regulators publish for their stress tests: documented paths of the economy and financial markets under a baseline and an adverse scenario.

A stress test scenario is a documented path of the economy and financial markets under a baseline and an adverse scenario, as regulators publish them for their stress tests. They are the stresses banks and insurers are tested against, and serve as calibration and validation targets for scenario generators.

Two authorities publish them: the Federal Reserve for its supervisory stress test, quarterly over 13 quarters, and the European Systemic Risk Board (ESRB) for the EU-wide bank stress test of the EBA, yearly over three years.

The Federal Reserve's growth and inflation variables (GDP, disposable income and CPI, and the international GDP growth and inflation) are annualized quarter-on-quarter rates, as the Federal Reserve publishes them, so a "Real GDP growth" of -0.054 is a quarterly contraction of about 1.4%.

Growth rates, inflation, interest rates, spreads and the VIX are decimal fractions (0.054 for 5.4%); price index levels, the stock market index and exchange rates are as published.

A scenario is an assumed path, so a result under it shows how a bank or insurer would fare on that path and not how likely the path is. Read the adverse path against the baseline to judge how severe the stress is, since the two authorities define their variables differently.

**Also known as:** supervisory scenarios, CCAR, DFAST, EBA stress test, adverse scenario, severely adverse scenario.

**References:**

- source | Federal Reserve Board, [Supervisory stress test scenarios](https://www.federalreserve.gov/supervisionreg/dfast-archive.htm){:target="_blank"} (Supervisory_Baseline, Supervisory_Severely_Adverse, Historic)
- source | European Systemic Risk Board, [EU-wide stress test macro-financial scenario](https://www.esrb.europa.eu/mppa/stress/html/index.en.html){:target="_blank"} (macrofinancialscenario)

**Args:**

- <u>scenario (str, optional):</u> The stress test scenario. Options are: "baseline" (the baseline
scenario), "adverse" (the adverse scenario, for the Federal Reserve its severely adverse
scenario), "historic" (the history or starting point of the variables). Defaults to
"adverse".
- <u>authority (str, optional):</u> The authority that sets the scenarios. Options are:
"federal_reserve" (the Federal Reserve), "esrb" (the European Systemic Risk Board). Defaults
to "federal_reserve".
- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries (or regions) to
include. Defaults to None, which includes all of them.
- <u>year (int &#124; None, optional):</u> The year of the Federal Reserve's stress test, from
2025. Defaults to None, which takes the latest.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The scenario, indexed by quarter or year with a column per country
and variable.

**Notes:**

- The year of the Federal Reserve's test defaults to the latest.
- The columns are per country (or region, index, commodity or currency pair) and variable.
- The variables of each stress test scenario:
- The Federal Reserve: its supervisory stress test, quarterly over 13 quarters. For
the United States: real and nominal GDP and disposable income growth,
unemployment, CPI inflation, the 3-month, 5-year and 10-year Treasury rates, the
BBB corporate yield, the mortgage and prime rate, the Dow Jones Total Stock Market
Index, house and commercial real estate price indices and the VIX; for the euro
area, developing Asia, Japan and the United Kingdom: GDP growth, inflation and the
dollar exchange rate. The historic scenario holds the history of the same
variables from 1976. Each year's test is published in February, from 2025.
- The European Systemic Risk Board (ESRB): the macro-financial scenario it designs
for the EU-wide bank stress test of the EBA, yearly over three years: GDP growth,
inflation, unemployment, residential and commercial real estate prices and
long-term rates for every EU member and the main other economies, stock prices by
region, commodity prices, iTraxx credit spreads and euro exchange rates. The
historic scenario holds the starting point. Only the latest exercise is available.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(end_date="2025-12-31")

stress_test = economics.get_stress_test_scenario(countries='United States')

stress_test['United States'][
    ['Real GDP growth', 'Unemployment rate', '10-year Treasury yield', 'BBB corporate yield']
].head()
```

Which returns:

|        |   Real GDP growth |   Unemployment rate |   10-year Treasury yield |   BBB corporate yield |
|:-------|------------------:|--------------------:|-------------------------:|----------------------:|
| 2026Q1 |            -0.054 |               0.059 |                    0.031 |                 0.075 |
| 2026Q2 |            -0.049 |               0.072 |                    0.027 |                 0.082 |
| 2026Q3 |            -0.038 |               0.082 |                    0.024 |                 0.081 |
| 2026Q4 |            -0.027 |               0.09  |                    0.023 |                 0.079 |
| 2027Q1 |            -0.014 |               0.095 |                    0.023 |                 0.075 |

---

## get_market_risk_premium
Get the market risk premium per country: the extra return investors demand for holding equities over a risk-free investment.

The market risk premium is the extra return investors demand for holding equities over a risk-free investment. It answers what return an equity investor in a given country should require on top of the risk-free rate, the input that turns a beta into a cost of equity.

The table gives two premiums per country: the country risk premium, which compensates for the additional risk of the country itself, and the total equity risk premium, which is the premium of a mature market plus that country risk premium. Both follow the approach of Damodaran (2012): the mature market premium is the equity risk premium of a market with no default risk, and the country risk premium is the country's default spread, from its sovereign rating or credit default swaps, scaled by how much more volatile its equities are than its government bonds. The result is a table with one row per country, the latest estimates rather than a history, with both premiums as decimal fractions (0.0446 for 4.46%).

The formula for the total equity risk premium is as follows:

$$
\text{Total Equity Risk Premium} = \text{Mature Market Equity Risk Premium} + \text{Country Risk Premium}
$$

Where the country risk premium is zero for a market without default risk, so its total premium equals the mature market premium.

**Also known as:** equity risk premium, MRP.

**References:**

- paper | Damodaran, A. (2012). Investment Valuation: Tools and Techniques for Determining the Value of Any Asset. Wiley, 3rd edition.
- paper | Damodaran, A. (2024). "Equity Risk Premiums (ERP): Determinants, Estimation, and Implications - The 2024 Edition." SSRN Working Paper.
- paper | [Damodaran, A., Country Default Spreads and Risk Premiums](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ctryprem.html){:target="_blank"}
- source | FinancialModelingPrep, [Market Risk Premium](https://site.financialmodelingprep.com/developer/docs/stable/market-risk-premium){:target="_blank"} (market-risk-premium)

**Args:**

- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The country and total equity risk premium per country, as decimals
(0.0446 for 4.46%).

**Notes:**

- The same data is available from the Toolkit's market risk premium; both share one cached copy. This requires a
FinancialModelingPrep API key, passed when initializing.
- The market risk premium is a key input of the Capital Asset Pricing Model (CAPM) and with that of the cost of
equity and the WACC. In the CAPM the cost of equity is the risk-free rate plus beta times the total equity
risk premium. The premium that applies to a company is that of the country where it earns its revenue rather
than where it is listed (weighted by revenue for a company active in several countries), with a risk-free rate
consistent with the one the premium was estimated against.
- The premiums are estimates, not observed prices: the mature market premium depends on the method behind it,
and historical and implied premiums differ, while a premium based on ratings moves in steps when a rating
changes and lags the market. The premiums are in US dollar terms, so a cost of equity in another currency
needs the inflation difference between the two added. Adding a country premium on top of a beta estimated
against a local index can count country risk twice, and a snapshot taken at one date is stale after a market
shock.
- Close relatives are the implied equity risk premium, the excess CAPE yield, the equity-bond yield gap and the
cost of equity and weighted average cost of capital of the Toolkit.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(api_key="FINANCIAL_MODELING_PREP_KEY", end_date="2025-12-31")

market_risk_premium = economics.get_market_risk_premium()

market_risk_premium.loc[["United States", "Germany", "Japan", "Brazil", "India"]]
```

Which returns:

| Country       | Continent     |   Country Risk Premium |   Total Equity Risk Premium |
|:--------------|:--------------|-----------------------:|----------------------------:|
| United States | North America |                 0.0023 |                      0.0446 |
| Germany       | Europe        |                 0      |                      0.0423 |
| Japan         | Asia          |                 0.0091 |                      0.0514 |
| Brazil        | South America |                 0.0324 |                      0.0747 |
| India         | Asia          |                 0.0285 |                      0.0708 |

---

## get_ofr_financial_stress_index
Get the OFR Financial Stress Index: how stressed global financial markets are, daily from 2000, with the contribution of credit, equity valuation, safe assets, funding and volatility, and of the United States, other advanced economies and emerging markets.

The OFR Financial Stress Index measures how stressed global financial markets are, daily from 2000.

The Office of Financial Research builds it from 33 financial market variables (yield spreads, valuation measures, interest rates, implied and realized volatilities) with a dynamic factor model, which weights each variable by how it moves with the others, measured against its own history.

Zero is average stress, a positive value stress above average and a negative value stress below it. The index peaked at 29 in October 2008 and at 10 in March 2020.

The index is the sum of the contributions of its five categories, and also of its three regions. The formula is as follows:

$$
\text{Financial Stress Index} = \text{Credit} + \text{Equity Valuation} + \text{Safe Assets} + \text{Funding} + \text{Volatility}
$$

$$
\text{Financial Stress Index} = \text{United States} + \text{Other Advanced Economies} + \text{Emerging Markets}
$$

The categories are credit spreads (Credit), stock valuations (Equity Valuation), how easily financial institutions can fund their activities (Funding), the valuations of assets considered stores of value (Safe Assets), and implied and realized volatility in equity, credit, currency and commodity markets (Volatility).

A positive value is stress above the index's average and a negative one stress below it, so the level is read against zero and the change shows whether stress is building. The category contributions show what drives a move, and because the index is built from market prices, it tracks how markets price risk rather than the state of the real economy.

**Also known as:** OFR FSI, OFR stress index.

**References:**

- paper | Monin, P. J. (2017). The OFR Financial Stress Index. Office of Financial Research Working Paper 17-04.
- paper | Office of Financial Research (2023). The Transition to Alternative Reference Rates in the OFR Financial Stress Index. Office of Financial Research Working Paper.
- source | Office of Financial Research, [OFR Financial Stress Index](https://www.financialresearch.gov/financial-stress-index/){:target="_blank"} (fsi)

**Args:**

- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "daily" (daily data), "weekly"
(weekly data), "monthly" (monthly data), "quarterly" (quarterly data), "yearly" (yearly data).
Defaults to None, which is daily, or quarterly when the Economics class was initialized with
quarterly=True.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history from 2000, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The index and the contributions to it (index points, zero is average
stress), indexed by date with a column each.

**Notes:**

- Weekly, monthly, quarterly and yearly periods take the index on the last day of each period.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-05-01', end_date='2026-10-31')

economics.get_ofr_financial_stress_index(
    period='monthly',
    show_columns=['Financial Stress Index', 'Credit', 'Equity Valuation', 'Safe Assets', 'Funding', 'Volatility'],
)
```

Which returns:

|         |   Financial Stress Index |   Credit |   Equity Valuation |   Safe Assets |   Funding |   Volatility |
|:--------|-------------------------:|---------:|-------------------:|--------------:|----------:|-------------:|
| 2026-05 |                   -2.976 |   -1.203 |             -0.617 |        -0.346 |    -0.07  |       -0.741 |
| 2026-06 |                   -2.39  |   -1.166 |             -0.609 |        -0.327 |    -0.036 |       -0.252 |
| 2026-07 |                   -2.568 |   -1.129 |             -0.57  |        -0.292 |    -0.034 |       -0.542 |
| 2026-08 |                   -2.767 |   -1.158 |             -0.584 |        -0.318 |    -0.119 |       -0.587 |
| 2026-09 |                   -2.349 |   -1.032 |             -0.552 |        -0.28  |    -0.153 |       -0.332 |
| 2026-10 |                   -1.392 |   -0.836 |             -0.47  |        -0.284 |     0.045 |        0.151 |

---

## get_financial_conditions_index
Get the Chicago Fed National Financial Conditions Index (NFCI): how tight or loose US financial conditions are, weekly from 1971, with the adjusted index (ANFCI) and the risk, credit, leverage and nonfinancial leverage subindexes.

The Chicago Fed National Financial Conditions Index (NFCI) measures how tight or loose US financial conditions are, weekly from 1971.

The NFCI is a weighted average of 105 measures of financial activity in money, debt and equity markets and the traditional and shadow banking systems, estimated with a dynamic factor model. It is scaled to an average of zero and a standard deviation of one since 1971: positive values are financial conditions tighter than average, negative values looser than average.

The adjusted index (ANFCI) removes from each measure the part explained by economic activity and inflation, so a positive value is conditions tighter than the state of the economy implies. The subindexes cover volatility and funding risk in the financial sector (Risk), credit conditions (Credit), and debt and equity measures of leverage (Leverage); the nonfinancial leverage subindex holds the leverage measures of households and nonfinancial businesses, an early sign of financial imbalances.

**Also known as:** NFCI, ANFCI, Chicago Fed financial conditions index.

**References:**

- paper | Brave, S., & Butters, R. A. (2011). Monitoring Financial Stability: A Financial Conditions Index Approach. Economic Perspectives, 35(1), 22-43. Federal Reserve Bank of Chicago.
- paper | Brave, S., & Butters, R. A. (2012). Diagnosing the Financial System: Financial Conditions and Financial Stress. International Journal of Central Banking, 8(2), 191-239.
- source | FRED (Federal Reserve Bank of St. Louis), [Chicago Fed National Financial Conditions Index](https://fred.stlouisfed.org/series/NFCI){:target="_blank"} (NFCI)
- source | FRED (Federal Reserve Bank of St. Louis), [Chicago Fed Adjusted National Financial Conditions Index](https://fred.stlouisfed.org/series/ANFCI){:target="_blank"} (ANFCI)
- source | FRED (Federal Reserve Bank of St. Louis), [Chicago Fed NFCI risk, credit, leverage and nonfinancial leverage subindices](https://fred.stlouisfed.org/series/NFCIRISK){:target="_blank"} (NFCIRISK, NFCICREDIT, NFCILEVERAGE, NFCINONFINLEVERAGE)

**Args:**

- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "weekly" (weekly data),
"monthly" (monthly data), "quarterly" (quarterly data), "yearly" (yearly data). Defaults to None,
which is weekly, or quarterly when the Economics class was initialized with quarterly=True.
- <u>aggregation (str, optional):</u> How the weeks are combined into a longer period. Options are: "mean"
(the average of its weeks), "max" (the highest week), "min" (the lowest week), "last" (the last
week). Defaults to "mean".
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history from 1971, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The indices in standard deviations from their average, indexed by the
Friday each week ends (or by period), with the columns "NFCI", "ANFCI", "Risk",
"Credit", "Leverage" and "Nonfinancial Leverage".

**Notes:**

- The data is the Federal Reserve Bank of Chicago's, retrieved from FRED, which republishes it with
attribution to the Chicago Fed; it requires a FRED API key.
- Monthly, quarterly and yearly periods combine the weeks ending in each period (by default their average, as
FRED does), once all of its weeks are published.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(
    start_date='2026-05-01', end_date='2026-10-31', fred_api_key="your_fred_api_key"
)

economics.get_financial_conditions_index(period='monthly')
```

Which returns:

|         |    NFCI |   ANFCI |    Risk |   Credit |   Leverage |   Nonfinancial Leverage |
|:--------|--------:|--------:|--------:|---------:|-----------:|------------------------:|
| 2026-05 | -0.5036 | -0.4782 | -0.589  |  -0.0278 |     0.2278 |                 -0.5846 |
| 2026-06 | -0.503  | -0.52   | -0.5908 |  -0.0298 |     0.243  |                 -0.567  |
| 2026-07 | -0.5226 | -0.5432 | -0.603  |  -0.04   |     0.1474 |                 -0.5398 |
| 2026-08 | -0.5405 | -0.5455 | -0.622  |  -0.0498 |     0.1155 |                 -0.5115 |
| 2026-09 | -0.5202 | -0.5025 | -0.6075 |  -0.0348 |     0.15   |                 -0.4895 |
| 2026-10 | -0.475  | -0.4638 | -0.5506 |  -0.0114 |     0.1238 |                 -0.469  |

---

## get_economic_policy_uncertainty
Get the Economic Policy Uncertainty index of Baker, Bloom and Davis: how much newspapers write about uncertainty over economic policy, monthly for 20 countries and the world.

The Economic Policy Uncertainty index of Baker, Bloom and Davis measures how much newspapers write about uncertainty over economic policy, monthly for 20 countries and the world. It counts the newspaper articles that contain terms about the economy, about policy (such as legislation, deficit, regulation or central bank) and about uncertainty.

Each newspaper's monthly count is divided by its number of articles, scaled to a standard deviation of one, averaged over the newspapers and normalized to an average of 100 over a base period (1985 to 2009 for the United States). The Share is that of each newspaper and month, with Articles the articles about the economy, policy and uncertainty; the Scaled Share divides it by the newspaper's standard deviation of the share over the base period (Share Deviation); Average Scaled Share is the average over the newspapers and Base Average its average over the base period. The formula is as follows:

$$
\text{Share} = \frac{\text{Articles}}{\text{All Articles}}
$$

$$
\text{Scaled Share} = \frac{\text{Share}}{\text{Share Deviation}}
$$

$$
\text{Economic Policy Uncertainty} = \frac{100 \cdot \text{Average Scaled Share}}{\text{Base Average}}
$$

An index of 200 is twice the attention to policy uncertainty of an average month. In the United States it reached its highest in April 2025, with the tariff increases, above its peak at the start of the COVID-19 pandemic. The world index is the GDP-weighted average of the national indices (Davis, 2016), with GDP at market exchange rates.

Several national indices are built by other authors with the same method, as cited in the data file.

**Also known as:** EPU, policy uncertainty, economic uncertainty, global economic policy uncertainty, GEPU.

**References:**

- paper | Baker, S. R., Bloom, N., & Davis, S. J. (2016). Measuring Economic Policy Uncertainty. The Quarterly Journal of Economics, 131(4), 1593-1636.
- paper | Davis, S. J. (2016). An Index of Global Economic Policy Uncertainty. Macroeconomic Review, October.
- source | Economic Policy Uncertainty (Baker, [Bloom and Davis), Global and national Economic Policy Uncertainty indices](https://www.policyuncertainty.com/){:target="_blank"} (All_Country_Data, US_Policy_Uncertainty_Data)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include, e.g. 'United States' or
['Germany', 'World']. Defaults to None, which returns all of them.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The index levels (an average of 100 over the base period), indexed by
month with a column per country and a "World" column.

**Notes:**

- The United States is the news-based index of the US data file, which is published a few months before the
other countries are and holds the latest revision of its recent months; some recent months of other
countries are imputed by the authors until their newspapers are complete.
- The data is licensed under CC BY 4.0.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-02-01', end_date='2026-07-31')

economics.get_economic_policy_uncertainty(
    countries=['United States', 'United Kingdom', 'Germany', 'China', 'World']
)
```

Which returns:

|         |   United States |   United Kingdom |   Germany |   China |   World |
|:--------|----------------:|-----------------:|----------:|--------:|--------:|
| 2026-02 |         374.192 |          195.583 |   859.851 | 337.588 | 350.906 |
| 2026-03 |         374.656 |          346.48  |  1213.87  | 570.774 | 445.854 |
| 2026-04 |         298.612 |          252.961 |  1067.49  | 330.64  | 342.433 |
| 2026-05 |         328.46  |          372.71  |   901.629 | 267.232 | 321.59  |
| 2026-06 |         269.787 |          296.896 |   940.253 | 231.453 | 282.716 |
| 2026-07 |         222.611 |          288.646 |   720.552 | 217.053 | 241.69  |

---

## get_geopolitical_risk_index
Get the Geopolitical Risk (GPR) index of Caldara and Iacoviello: how much leading newspapers write about wars, terrorism and tensions between states, monthly from 1985 (or 1900), with its threats and acts and the share of articles about each of 44 countries.

The Geopolitical Risk (GPR) index of Caldara and Iacoviello measures how much leading newspapers write about wars, terrorism and tensions between states, monthly from 1985, or from 1900 for the historical index.

The GPR index counts the articles of ten US, British and Canadian newspapers (three for the historical index) that mention adverse geopolitical events or risks in eight categories, as a share of all articles.

The threats index covers war threats, peace threats, military buildups, nuclear threats and terror threats; the acts index the beginning and escalation of wars and terror acts. The share per country counts the articles that also mention each of 44 countries or their largest cities.

The Share is that of each month, with Articles the articles about geopolitical risk, Base Average the average share over 1985 to 2019 and Country Articles the articles about geopolitical risk that mention the country. The formula is as follows:

$$
\text{Share} = \frac{\text{Articles}}{\text{All Articles}}
$$

$$
\text{Geopolitical Risk Index} = \frac{100 \cdot \text{Share}}{\text{Base Average}}
$$

$$
\text{Country Share} = \frac{\text{Country Articles}}{\text{All Articles}}
$$

The index is normalized to an average of 100 over 1985 to 2019 (1900 to 2019 for the historical index). It peaked after the attacks of 11 September 2001, in the Gulf War of 1991, at the start of the Iraq war in 2003 and at the Russian invasion of Ukraine in 2022.

**Also known as:** GPR, geopolitical risk, war risk, geopolitical threats, geopolitical acts.

**References:**

- paper | Caldara, D., & Iacoviello, M. (2022). Measuring Geopolitical Risk. American Economic Review, 112(4), 1194-1225.
- source | Geopolitical Risk Index (Caldara and Iacoviello), [Geopolitical Risk Index and its country shares](https://www.matteoiacoviello.com/gpr.htm){:target="_blank"} (GPR, GPRH)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include in the share of articles, e.g.
'Russia' or ['Israel', 'World']. Defaults to None, which returns all of them. The index has the
World only.
- <u>measure (str, optional):</u> What to return. Options are: "index" (the world index with its threats and
acts), "share" (the share of articles about geopolitical risk, for the world and per country, as a
decimal). Defaults to "index".
- <u>historical (bool, optional):</u> Whether to return the historical index from 1900, based on three
newspapers, rather than the recent index from 1985, based on ten. Defaults to False.
- <u>rolling (int, optional):</u> The rolling window size to use for smoothing the data (simple
moving average). Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott). They run before growth and the date range, on the
history fetched with it: the full history, so any window fits. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Economics class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The index levels (an average of 100 over the base period) with a
"World", "World Threats" and "World Acts" column, or the shares of articles as
decimals with a column per country and a "World" column, indexed by month.

**Notes:**

- The data is open access under the Creative Commons BY license, crediting the authors and
[https://www.matteoiacoviello.com/gpr.htm](https://www.matteoiacoviello.com/gpr.htm){:target="_blank"}.

**As an example:**

```python
from financetoolkit import Economics

economics = Economics(start_date='2026-06-01', end_date='2026-11-30')

economics.get_geopolitical_risk_index()
```

Which returns:

|         |   World |   World Threats |   World Acts |
|:--------|--------:|----------------:|-------------:|
| 2026-06 | 178     |         212.192 |      184.131 |
| 2026-07 | 168.686 |         192.279 |      181.617 |
| 2026-08 | 125.746 |         139.015 |      127.285 |
| 2026-09 | 156.369 |         181.973 |      154.822 |
| 2026-10 | 159.205 |         165.463 |      173.762 |
| 2026-11 | 119.036 |         133.369 |      113.275 |

---


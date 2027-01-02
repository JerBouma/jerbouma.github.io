---
title: Discovery
seo_title: "Stock Screener and Market Data in Python | Finance Toolkit"
seo_title_suffix: false
excerpt: The Discovery Module contains lists of companies, cryptocurrencies, forex, commodities, etfs and indices including screeners, quotes, performance metrics and more to find and select tickers to use in the Finance Toolkit.
description: "Screen stocks and pull quotes, lists of stocks, ETFs, indices and crypto in Python with the Finance Toolkit's Discovery module, with every parameter explained."
author_profile: false
permalink: /projects/financetoolkit/docs/discovery
classes: wide-sidebar
layout: single
redirect_from:
    - /discovery
    - /projects/financetoolkit/discovery-notebook
    - /projects/financetoolkit/discovery-module
sidebar:
    nav: "financetoolkit-docs-discovery"
---

The Discovery module helps you find what to analyze before you load it into the Finance Toolkit. It has a [stock screener](/projects/financetoolkit/docs/discovery/stock-screener), lists of companies, ETFs, indices, currencies, commodities and cryptocurrencies, and current quotes, news and calendars.

{% include ft-docs-start.html %}

{% include financetoolkit-getting-started/discovery.md %}

## get_stock_screener
Screen stocks based on a set of criteria.

A stock screener narrows the whole market down to the companies that meet a set of criteria, as a starting point for further analysis. Financial Modeling Prep screens the companies it covers on:

- Market capitalization (a lower and an upper bound)
- Price (a lower and an upper bound)
- Beta (a lower and an upper bound)
- Volume (a lower and an upper bound)
- Dividend (a lower and an upper bound)
- Classification (sector, industry, country, exchange and whether it is an ETF)

The companies that pass can then be filtered further with the Finance Toolkit, by calculating the ratios that matter for the analysis. The largest companies come first, and market capitalizations are compared in US dollars, so listings in different currencies are screened and ranked on equal terms.

A company on the list met the criteria when the screen was run. The list changes with prices and with the exchange rates that convert market caps to US dollars, so the same screen on another day can give different companies. A company that passes is a candidate for analysis, not a recommendation, and a company missing from a list that was cut at its limit has not been ruled out.

**Also known as:** stock screener, equity screener.

**References:**

- source | FinancialModelingPrep, [Stock Screener](https://site.financialmodelingprep.com/developer/docs/stable/search-company-screener){:target="_blank"} (company-screener)
- source | FinancialModelingPrep, [Available Exchanges](https://site.financialmodelingprep.com/developer/docs/stable/available-exchanges){:target="_blank"} (available-exchanges)
- source | FinancialModelingPrep, [Stock Batch Quote](https://site.financialmodelingprep.com/developer/docs/stable/batch-quote){:target="_blank"} (batch-quote)
- source | FinancialModelingPrep, [Company Profile Data (profile), for the currency of the lines in London](https://site.financialmodelingprep.com/developer/docs/stable/profile-symbol){:target="_blank"}

**Args:**

- <u>market_cap_higher (int &#124; None):</u> The minimum market capitalization of the stock in US dollars
(not in millions), e.g. 1_000_000_000 for $1 billion. Defaults to None, which applies no filter.
- <u>market_cap_lower (int &#124; None):</u> The maximum market capitalization of the stock in US dollars.
The screener returns the largest companies first, so this bound is only sent to it
when the currency of the listings is known: with an exchange (other than London, whose
lines trade in several currencies), or with a country and primary_only. Otherwise it is applied to the companies returned. Defaults to None,
which applies no filter.
- <u>price_higher (float &#124; None):</u> The minimum price of the stock, in the unit each listing is quoted in
(its "Price Currency"): pence for most listings in London. Defaults to None, which applies no filter.
- <u>price_lower (float &#124; None):</u> The maximum price of the stock, in the unit each listing is quoted in.
Defaults to None, which applies no filter.
- <u>beta_higher (float &#124; None):</u> The minimum beta of the stock. Defaults to None, which applies no filter.
- <u>beta_lower (float &#124; None):</u> The maximum beta of the stock. Defaults to None, which applies no filter.
- <u>volume_higher (int &#124; None):</u> The minimum volume of the stock, in shares traded. Defaults to None, which
applies no filter.
- <u>volume_lower (int &#124; None):</u> The maximum volume of the stock. Defaults to None, which applies no filter.
- <u>dividend_higher (float &#124; None):</u> The minimum dividend of the stock, as an amount per share
over the last annual period rather than as a yield, in the unit each listing is quoted in
(pence for most listings in London). Defaults to None, which applies no filter.
- <u>dividend_lower (float &#124; None):</u> The maximum dividend of the stock. Defaults to None, which applies no filter.
- <u>sector (str &#124; None):</u> The sector to restrict the screen to. Options are: "Basic Materials", "Communication
Services", "Consumer Cyclical", "Consumer Defensive", "Energy", "Financial Services", "Healthcare",
"Industrials", "Real Estate", "Technology", "Utilities". Defaults to None, which applies no filter.
- <u>industry (str &#124; None):</u> The industry to restrict the screen to, e.g. "Biotechnology". Defaults to None, which
applies no filter.
- <u>country (str &#124; None):</u> The country to restrict the screen to, as a two-letter code ("US")
or a name ("United States"). Defaults to None, which applies no filter.
- <u>exchange (str &#124; None):</u> The exchange code to restrict the screen to, e.g. "NASDAQ". Defaults to None, which
applies no filter.
- <u>is_etf (bool &#124; None):</u> True to screen ETFs only. Defaults to None, which screens stocks only (no ETFs
or funds), as does False.
- <u>limit (int):</u> The maximum number of companies to return. Defaults to 1000.
- <u>primary_only (bool):</u> Whether to keep only the home listing of each company (on an
exchange in its own country, the most traded one among several) rather than
every listing (e.g. ING in Amsterdam, New York, Toronto and Frankfurt).
Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with all the symbols that match the query. An empty
dataframe is returned when nothing matches.

**Notes:**

- The result is capped at the limit, the largest companies first, 1000 by default. When more companies
match, the log warns that the list was truncated; narrow the criteria or raise the limit to see the
remainder.
- Market caps are in each listing's own currency in "Market Cap" and in US dollars in "Market Cap (USD)",
which the market cap bounds and the ranking use. "Currency" is the currency of the market cap and
"Price Currency" the unit of the price and the dividend, which differ for a listing quoted in a
minor unit: a London share in pence (GBp) has its market cap in pounds (GBP). A line in London can
trade in another currency than the pound (Toyota's TYT.L in yen), so its currency is that of its
profile.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

discovery.get_stock_screener(
    market_cap_higher=1000000,
    market_cap_lower=200000000000,
    price_higher=100,
    price_lower=200,
    beta_higher=1,
    beta_lower=1.5,
    volume_higher=100000,
    volume_lower=2000000,
    dividend_higher=1,
    dividend_lower=2,
    is_etf=False
)[["Name", "Market Cap", "Beta", "Price", "Dividend", "Price Currency"]]
```

Which returns:

| Symbol   | Name                                |   Market Cap |   Beta |   Price |   Dividend | Price Currency   |
|:---------|:------------------------------------|-------------:|-------:|--------:|-----------:|:-----------------|
| WPM.TO   | Wheaton Precious Metals Corp.       |  8.99385e+10 | 1.226  |  198.02 |     1.0896 | CAD              |
| A        | Agilent Technologies, Inc.          |  5.19646e+10 | 1.211  |  184.37 |     1.02   | USD              |
| ODFL     | Old Dominion Freight Line, Inc.     |  3.74828e+10 | 1.131  |  181.92 |     1.16   | USD              |
| TPR      | Tapestry, Inc.                      |  2.52112e+10 | 1.408  |  128.29 |     1.725  | USD              |
| PHM      | PulteGroup, Inc.                    |  2.35926e+10 | 1.155  |  128.16 |     1.04   | USD              |
| TOL      | Toll Brothers, Inc.                 |  1.34129e+10 | 1.28   |  145.56 |     1.03   | USD              |
| RRX      | Regal Rexnord Corporation           |  1.09592e+10 | 1.07   |  164.56 |     1.4    | USD              |
| ALSN     | Allison Transmission Holdings, Inc. |  1.08524e+10 | 1.006  |  132.13 |     1.16   | USD              |
| SSD      | Simpson Manufacturing Co., Inc.     |  8.04911e+09 | 1.339  |  198.54 |     1.18   | USD              |
| VCTR     | Victory Capital Holdings, Inc.      |  7.72549e+09 | 1.085  |  125    |     1.98   | USD              |
| AWI      | Armstrong World Industries, Inc.    |  7.71752e+09 | 1.095  |  184.48 |     1.39   | USD              |
| TKR      | The Timken Company                  |  7.53122e+09 | 1.182  |  109.72 |     1.43   | USD              |
| AGCO     | AGCO Corporation                    |  7.37636e+09 | 1.093  |  106.98 |     1.19   | USD              |
| JCOM     | Ziff Davis, Inc.                    |  6.75066e+09 | 1.0328 |  142.84 |     1.76   | USD              |
| EXP      | Eagle Materials Inc.                |  5.70644e+09 | 1.288  |  187.72 |     1      | USD              |
| CAKE     | The Cheesecake Factory Incorporated |  5.41081e+09 | 1.122  |  108.53 |     1.2    | USD              |
| ENS      | EnerSys                             |  4.88214e+09 | 1.248  |  137.19 |     1.075  | USD              |
| SIG      | Signet Jewelers Limited             |  3.79736e+09 | 1.068  |  102.3  |     1.37   | USD              |
| ALG      | Alamo Group Inc.                    |  1.84274e+09 | 1.066  |  151.48 |     1.36   | USD              |

---

## get_stock_shares_float
Get the shares float of every company: the number of shares available for trading next to the shares outstanding.

The shares float is the number of a company's shares that are available for trading.

Financial Modeling Prep publishes the shares float for every company it covers, next to the number of shares outstanding and the date of the figures. The free float is the share of the outstanding shares that is available for trading, as a decimal (0.85 is 85%).

A free float of one means every outstanding share can trade, and a lower value means part of the company is held by holders who do not trade it, such as a controlling owner, so the traded part is a smaller share of the company. The float and the outstanding shares are dated by the figures' date, so compare a float with the outstanding shares of the same date rather than with a later count.

**References:**

- source | FinancialModelingPrep, [All Shares Float](https://site.financialmodelingprep.com/developer/docs/stable/all-shares-float){:target="_blank"} (shares-float-all)

**Args:**

- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the shares float for each company.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

shares_float = discovery.get_stock_shares_float()

shares_float.iloc[50000:50010]
```

Which returns:

| Symbol   | Date                |   Free Float |   Float Shares |   Outstanding Shares |
|:---------|:--------------------|-------------:|---------------:|---------------------:|
| IDWR.L   | 2026-11-16 17:32:35 |              |                |          9.11957e+07 |
| IDX      | 2026-11-16 23:32:25 |              |                |          3.45107e+06 |
| IDX.AX   | 2026-11-16 17:06:10 |     0.909021 |    3.39173e+08 |          3.73119e+08 |
| IDXAF    | 2026-11-16 09:56:30 |     0.68609  |    5.30409e+07 |          7.73089e+07 |
| IDXG     | 2026-11-17 01:05:50 |     0.783684 |    4.62527e+06 |          5.90196e+06 |
| IDXQX    | 2026-11-16 03:17:15 |              |                |          4.23143e+07 |
| IDXX     | 2026-11-16 08:17:45 |     0.99621  |    7.84877e+07 |          7.87863e+07 |
| IDY      | 2020-10-23 18:08:55 |              |                |          1.09281e+06 |
| IDYA     | 2026-11-16 14:12:30 |     0.93357  |    9.02712e+07 |          9.66946e+07 |
| IDYLF    | 2026-11-16 23:55:30 |     0.477036 |    4.92996e+06 |          1.03346e+07 |

---

## get_sectors_performance
Get the historical performance of every sector, one column per sector.

The sectors performance is the history of every sector side by side, one column per sector: the average daily price change of the companies of each sector listed on one exchange (NASDAQ by default), as a decimal (0.0125 is +1.25%). Where the sector performance gives either one date's snapshot of every sector or the history of a single sector, this lines up the histories of all sectors, which shows which parts of the market lead and which lag over time.

Each value is the average change of a sector's companies on that day, so a line above the others means that sector rose more on that day, not that it led over the period. Compounding the daily values gives an approximate performance over a longer span, since each value is an average of the companies' moves and not an index return, and one day is noisy, so read the path of the lines rather than a single point.

Without a date range, the result covers the last year up to today.

**References:**

- source | FinancialModelingPrep, [Historical Market Sector Performance](https://site.financialmodelingprep.com/developer/docs/stable/historical-sector-performance){:target="_blank"} (historical-sector-performance)

**Args:**

- <u>start_date (str &#124; None):</u> The start date to filter data with, e.g. "2024-01-01".
Defaults to None, which uses the date a year ago.
- <u>end_date (str &#124; None):</u> The end date to filter data with, e.g. "2024-12-31".
Defaults to None, which uses today.
- <u>exchange (str, optional):</u> The exchange whose companies are averaged. Options are: "NASDAQ" (Nasdaq),
"NYSE" (New York Stock Exchange), "AMEX" (NYSE American). Defaults to "NASDAQ".
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the sectors performance for each sector.

**Notes:**

- One API call is made per sector.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

sectors_performance = discovery.get_sectors_performance()

sectors_performance.tail()
```

Which returns:

| Date                |   Basic Materials |   Communication Services |   Consumer Cyclical |   Consumer Defensive |       Energy |   Financial Services |   Healthcare |   Industrials |   Real Estate |   Technology |   Utilities |
|:--------------------|------------------:|-------------------------:|--------------------:|---------------------:|-------------:|---------------------:|-------------:|--------------:|--------------:|-------------:|------------:|
| 2026-11-10 00:00:00 |        0.00766678 |             -0.000579755 |          0.0152907  |          0.00177333  |  0.00536171  |           0.00510942 |  -0.00311315 |    0.0195985  |   0.00693261  |  -0.00235296 |  0.00107415 |
| 2026-11-11 00:00:00 |        0.0049664  |             -0.00769347  |         -0.00641159 |          0.00740712  |  0.00138152  |           0.00914104 |   0.0131706  |   -0.0133056  |   0.00195094  |   0.00311834 |  0.00674619 |
| 2026-11-12 00:00:00 |       -0.0139384  |              0.00574992  |          0.0069575  |         -0.00495906  | -0.000496598 |          -0.00764824 |  -0.0117068  |    0.00451085 |   0.00695833  |   0.015018   |  0.0227593  |
| 2026-11-13 00:00:00 |       -0.00124148 |             -0.00137442  |         -0.0150488  |          0.010745    |  0.00453935  |           0.00192342 |  -0.0031631  |   -0.0066374  |  -0.0182614   |  -0.0111599  | -0.0128275  |
| 2026-11-16 00:00:00 |       -0.0105583  |             -0.0261657   |         -0.0172101  |         -0.000317526 | -0.0207931   |          -0.004043   |  -0.0177063  |   -0.0092908  |   0.000393979 |  -0.0123701  | -0.00394424 |

---

## get_biggest_gainers
Get the stocks whose price rose the most today.

The biggest gainers are the stocks whose price rose the most during today's session, as Financial Modeling Prep ranks them. Each comes with its symbol, name and price and the change in price, in currency and as a percentage.

The largest moves mostly follow news about the company itself, such as earnings, a takeover bid, a trial result or a change in guidance, and are most often found among small, thinly traded stocks, where a few orders move the price far. A gain on low volume says less than one on heavy trading, so the list is a starting point to look for the reason behind the move rather than a signal.

**References:**

- source | FinancialModelingPrep, [Biggest Stock Gainers](https://site.financialmodelingprep.com/developer/docs/stable/biggest-gainers){:target="_blank"} (biggest-gainers)
- source | FinancialModelingPrep, [Stock Batch Quote (batch-quote), with an index](https://site.financialmodelingprep.com/developer/docs/stable/batch-quote){:target="_blank"}
- source | FinancialModelingPrep, [S&P 500, Nasdaq and Dow Jones Index (sp500-constituent, nasdaq-constituent, dowjones-constituent), with an index](https://site.financialmodelingprep.com/developer/docs/stable/sp-500){:target="_blank"}

**Args:**

- <u>index (str &#124; None):</u> The index whose members are ranked instead of the whole market. Options are:
"S&P 500" (the S&P 500), "NASDAQ 100" (the NASDAQ 100), "Dow Jones" (the Dow Jones Industrial
Average). Defaults to None, which gives the market-wide list.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the biggest gainers for the day.

**Notes:**

- Without an API key, or with the limit of its plan reached, the market-wide list comes from
Yahoo Finance, which includes US stocks with a market capitalization of at least $2 billion.
- The change percentage ("Change %") is a decimal (0.0125 is +1.25%).
- With an index, the members are ranked from their own quotes (Stock Batch Quote),
sorted on the change percentage, the largest rise first.
Members without a quote are left out with a warning that names them.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

biggest_gainers = discovery.get_biggest_gainers()

biggest_gainers.head(10)
```

Which returns:

| Symbol   |   Price | Name                           |   Change |   Change % | Exchange   |
|:---------|--------:|:-------------------------------|---------:|-----------:|:-----------|
| AIOK     | 12.02   | AI OKTO Corp.                  |   7.77   |   1.82824  | NASDAQ     |
| CLRO     |  3.25   | ClearOne, Inc.                 |   1.33   |   0.692708 | NASDAQ     |
| LYCA     | 30      | Lycia Therapeutics Inc.        |  12      |   0.666667 | NASDAQ     |
| BOLT     |  6.27   | Bolt Biotherapeutics, Inc.     |   2.08   |   0.49642  | NASDAQ     |
| MYND     |  0.24   | Mynd.ai, Inc.                  |   0.0772 |   0.474201 | AMEX       |
| ESLA     |  0.985  | Estrella Immunopharma, Inc.    |   0.2582 |   0.355256 | NASDAQ     |
| GPUS     |  0.1689 | Hyperscale Data, Inc.          |   0.0429 |   0.340476 | AMEX       |
| JYD      |  1.83   | Jayud Global Logistics Limited |   0.45   |   0.326087 | NASDAQ     |
| HTCO     |  1.53   | High-Trend International Group |   0.36   |   0.307692 | NASDAQ     |
| IMC      |  8.99   | IMC Rare Earths Ltd            |   1.99   |   0.284286 | AMEX       |

---

## get_biggest_losers
Get the stocks whose price fell the most today.

The biggest losers are the stocks whose price fell the most during today's session, as Financial Modeling Prep ranks them. Each comes with its symbol, name and price and the change in price, in currency and as a percentage.

The largest falls mostly follow news about the company itself, such as disappointing earnings, a profit warning, a failed trial or an investigation, and are most often found among small, thinly traded stocks. The list is a starting point to look for the reason behind the fall: a fall on news that changes the company's prospects can last, while one driven by a market-wide sell-off or thin trading may reverse.

**References:**

- source | FinancialModelingPrep, [Biggest Stock Losers](https://site.financialmodelingprep.com/developer/docs/stable/biggest-losers){:target="_blank"} (biggest-losers)
- source | FinancialModelingPrep, [Stock Batch Quote (batch-quote), with an index](https://site.financialmodelingprep.com/developer/docs/stable/batch-quote){:target="_blank"}
- source | FinancialModelingPrep, [S&P 500, Nasdaq and Dow Jones Index (sp500-constituent, nasdaq-constituent, dowjones-constituent), with an index](https://site.financialmodelingprep.com/developer/docs/stable/sp-500){:target="_blank"}

**Args:**

- <u>index (str &#124; None):</u> The index whose members are ranked instead of the whole market. Options are:
"S&P 500" (the S&P 500), "NASDAQ 100" (the NASDAQ 100), "Dow Jones" (the Dow Jones Industrial
Average). Defaults to None, which gives the market-wide list.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the biggest losers for the day.

**Notes:**

- Without an API key, or with the limit of its plan reached, the market-wide list comes from
Yahoo Finance, which includes US stocks with a market capitalization of at least $2 billion.
- The change percentage ("Change %") is a decimal (0.0125 is +1.25%).
- With an index, the members are ranked from their own quotes (Stock Batch Quote),
sorted on the change percentage, the largest fall first.
Members without a quote are left out with a warning that names them.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

biggest_losers = discovery.get_biggest_losers()

biggest_losers.head(10)
```

Which returns:

| Symbol   |   Price | Name                                         |   Change |   Change % | Exchange   |
|:---------|--------:|:---------------------------------------------|---------:|-----------:|:-----------|
| AARD     |  1.39   | Aardvark Therapeutics, Inc. Common Stock     |  -2.56   |  -0.648101 | NASDAQ     |
| SHFS     |  0.1324 | SHF Holdings, Inc.                           |  -0.2105 |  -0.613882 | NASDAQ     |
| KCAI     | 15      | KraneShares China Alpha Index ETF            | -17.055  |  -0.532054 | AMEX       |
| DAVI     |  6      | Davion Healthcare Plc                        |  -5.65   |  -0.484978 | NASDAQ     |
| POM      |  1.17   | Pomdoctor Limited                            |  -0.86   |  -0.423645 | NASDAQ     |
| NCPL     |  1.33   | Netcapital Inc.                              |  -0.9    |  -0.403587 | NASDAQ     |
| ADVGX    |  9.02   | North Square Select Small Cap Fund - Class I |  -5.97   |  -0.398265 | NASDAQ     |
| NANO     |  6.13   | Forge Nano Holdings Inc. Common Stock        |  -3.97   |  -0.393069 | NASDAQ     |
| MGNX     |  2.25   | MacroGenics, Inc.                            |  -1.38   |  -0.380165 | NASDAQ     |
| LNAI     |  0.2946 | Lunai Bioworks Inc.                          |  -0.1754 |  -0.373192 | NASDAQ     |

---

## get_most_active_stocks
Get the stocks traded the most today.

The most active stocks are the stocks traded the most during today's session, as Financial Modeling Prep ranks them. Each comes with its symbol, name and price and the change in price, in currency and as a percentage.

Heavy trading shows where the market's attention is: large companies trade the most shares on an ordinary day, while an unknown name on the list points to news or a large price move. Volume confirms a price move, so a stock that moves far on heavy trading tells more than one that moves on few shares.

**References:**

- source | FinancialModelingPrep, [Top Traded Stocks](https://site.financialmodelingprep.com/developer/docs/stable/most-active){:target="_blank"} (most-actives)
- source | FinancialModelingPrep, [Stock Batch Quote (batch-quote), with an index](https://site.financialmodelingprep.com/developer/docs/stable/batch-quote){:target="_blank"}
- source | FinancialModelingPrep, [S&P 500, Nasdaq and Dow Jones Index (sp500-constituent, nasdaq-constituent, dowjones-constituent), with an index](https://site.financialmodelingprep.com/developer/docs/stable/sp-500){:target="_blank"}

**Args:**

- <u>index (str &#124; None):</u> The index whose members are ranked instead of the whole market. Options are:
"S&P 500" (the S&P 500), "NASDAQ 100" (the NASDAQ 100), "Dow Jones" (the Dow Jones Industrial
Average). Defaults to None, which gives the market-wide list.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the most active stocks for the day.

**Notes:**

- Without an API key, or with the limit of its plan reached, the market-wide list comes from
Yahoo Finance, which includes US stocks with a market capitalization of at least $2 billion.
- The change percentage ("Change %") is a decimal (0.0125 is +1.25%).
- With an index, the members are ranked from their own quotes (Stock Batch Quote),
sorted on the number of shares traded today, the most first.
Members without a quote are left out with a warning that names them.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

most_active_stocks = discovery.get_most_active_stocks()

most_active_stocks.head(10)
```

Which returns:

| Symbol   |    Price | Name                                     |   Change |   Change % | Exchange   |
|:---------|---------:|:-----------------------------------------|---------:|-----------:|:-----------|
| GPUS     |   0.1689 | Hyperscale Data, Inc.                    |   0.0429 |  0.340476  | AMEX       |
| XXII     |   0.1977 | 22nd Century Group, Inc.                 |  -0.018  | -0.0834492 | NASDAQ     |
| SHFS     |   0.1324 | SHF Holdings, Inc.                       |  -0.2105 | -0.613882  | NASDAQ     |
| NVD      |   4.19   | GraniteShares 2x Short NVDA Daily ETF    |   0.04   |  0.0096386 | NASDAQ     |
| LUCD     |   0.411  | Lucid Diagnostics Inc.                   |   0.0833 |  0.254196  | NASDAQ     |
| SPCX     | 147.49   | Space Exploration Technologies Corp.     |   2.74   |  0.0189292 | NASDAQ     |
| T        |  20.93   | AT&T Inc.                                |  -1.81   | -0.0795954 | NYSE       |
| SOXL     |  83.56   | Direxion Daily Semiconductor Bull 3X ETF |   1.45   |  0.0176592 | AMEX       |
| NU       |  15.16   | Nu Holdings Ltd.                         |   0.43   |  0.0291921 | NYSE       |
| NOK      |   8.14   | Nokia Oyj                                |   0.26   |  0.0329949 | NYSE       |

---

## get_delisted_stocks
Get a page of the delisted stocks, including their IPO date and delisting date.

Delisted stocks are companies whose shares no longer trade on an exchange. Financial Modeling Prep lists them with the date they went public and the date they were delisted, which helps to keep the companies that disappeared in an analysis of the past.

Leaving them out gives survivorship bias: a backtest on today's listed companies only includes the ones that survived, and so overstates the returns a strategy would have earned. A delisting can follow a takeover, a move to another exchange or a bankruptcy, and the list does not say which.

**References:**

- source | FinancialModelingPrep, [Delisted Companies](https://site.financialmodelingprep.com/developer/docs/stable/delisted-companies){:target="_blank"} (delisted-companies)

**Args:**

- <u>page (int):</u> The page of results to retrieve, starting at 0. Defaults to 0.
- <u>limit (int):</u> The number of results per page, capped at 100 by the API. Defaults to 100.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with one page of delisted stocks.

**Notes:**

- The endpoint hands out at most 100 rows per call, so this is one page of the list rather than the whole
of it. Walk the pages upwards until an empty frame comes back to collect everything.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

delisted_stocks = discovery.get_delisted_stocks()

delisted_stocks.head(10)
```

Which returns:

| Symbol    | Name                                                     | Exchange   | IPO Date   | Delisted Date   |
|:----------|:---------------------------------------------------------|:-----------|:-----------|:----------------|
| 472230.KQ | SK Securities No.11 SPAC                                 | KOE        | 2024-03-04 | 2026-10-12      |
| 473050.KQ | Yuanta SPAC 15                                           | KOE        | 2024-02-29 | 2026-10-12      |
| 7183.T    | Anshin Guarantor Service Co., Ltd.                       | JPX        | 2015-11-20 | 2026-10-09      |
| 7490.T    | Nissin Shoji Co.,Ltd.                                    | JPX        | 2001-01-19 | 2026-10-09      |
| 9691.T    | Ryomo Systems Co.,Ltd.                                   | JPX        | 2000-01-06 | 2026-10-09      |
| ACVA      | ACV Auctions Inc.                                        | NYSE       | 2021-03-24 | 2026-10-16      |
| ADDS      | Hedgeye Index Adds ETF                                   | AMEX       | 2026-05-28 | 2026-10-20      |
| AELV      | Harbor AlphaEdge Large Cap Value ETF                     | AMEX       | 2026-08-31 | 2026-10-15      |
| ALARF.PA  | Adeunis Société anonyme                                  | PAR        | 2017-10-16 | 2026-10-15      |
| ALBG      | Themes ETF Trust - Leverage Shares 2X Long ALB Daily ETF | NASDAQ     | 2026-01-13 | 2026-10-20      |

---

## get_index_constituents
Get the members of the S&P 500, the NASDAQ 100 or the Dow Jones Industrial Average, today or on a past date.

The constituents of an index are the companies it holds.

Financial Modeling Prep publishes the constituents for the S&P 500, the NASDAQ 100 and the Dow Jones Industrial Average, each member with its sector, sub-sector, headquarters, the date it was added, its CIK and its founding year. Loaded into a Toolkit, the symbols make up the whole index, for example to measure market breadth from every constituent or to rank them by relative strength.

Today's members alone bias any history computed from them: the companies removed from the index since, often after falling behind, are left out (survivorship bias), the more so the further back it goes. The members on a past date avoid this. They are today's members with every later change undone, from the newest back, using the dated index constituent changes: a company added since is taken out and a company removed since is put back, with the date it left the index, so a backtest can hold each company only while it was a member.

**Also known as:** index members, index components, point-in-time index constituents.

**References:**

- source | FinancialModelingPrep, [S&P 500 Index](https://site.financialmodelingprep.com/developer/docs/stable/sp-500){:target="_blank"} (sp500-constituent)
- source | FinancialModelingPrep, [Nasdaq Index](https://site.financialmodelingprep.com/developer/docs/stable/nasdaq){:target="_blank"} (nasdaq-constituent)
- source | FinancialModelingPrep, [Dow Jones Index](https://site.financialmodelingprep.com/developer/docs/stable/dow-jones){:target="_blank"} (dowjones-constituent)
- source | FinancialModelingPrep, [Historical S&P 500](https://site.financialmodelingprep.com/developer/docs/stable/historical-sp-500){:target="_blank"} (historical-sp500-constituent)
- source | FinancialModelingPrep, [Historical Nasdaq](https://site.financialmodelingprep.com/developer/docs/stable/historical-nasdaq){:target="_blank"} (historical-nasdaq-constituent)
- source | FinancialModelingPrep, [Historical Dow Jones](https://site.financialmodelingprep.com/developer/docs/stable/historical-dow-jones){:target="_blank"} (historical-dowjones-constituent)

**Args:**

- <u>index (str, optional):</u> The index. Options are: "S&P 500" (the S&P 500), "NASDAQ 100" (the NASDAQ 100),
"Dow Jones" (the Dow Jones Industrial Average). Defaults to "S&P 500".
- <u>date (str &#124; None, optional):</u> The date (YYYY-MM-DD) to list the members of. A
change takes effect on its own date, so the members on a change's date include
it. Defaults to None, today's members.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The constituents, indexed by symbol. On a past date, the companies
no longer in the index have the name they were removed under and no sector or
other details, and every member has the date it last joined up to the date
('Date Added') and the date it left after it ('Date Removed', empty while it is
still a member).

**Notes:**

- The reconstruction is as accurate as the change log of Financial Modeling Prep,
which covers only these three indices. It starts in 1957 for the S&P 500, 1985
for the NASDAQ 100 and 1994 for the Dow Jones; an earlier date raises an error.
- Removed companies carry the ticker recorded at their removal, which can differ
from the ticker they traded under before (Lehman Brothers is LEHMQ, its ticker
after the bankruptcy) or have been reused by another company since.
- Small gaps in the log (a removal recorded without its addition, or the other way
round) add up the further back the date is: the S&P 500 counts 503 to 505
members from 2015 onwards, 500 in 2008 and 494 in 2000.
- Market breadth from every constituent is `toolkit.technicals.get_market_breadth` on a Toolkit of the
symbols. The date a company left the index is in 'Date Removed'.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

constituents = discovery.get_index_constituents("S&P 500", date="2008-09-01")

constituents.loc[
    ["AAPL", "FNMA", "LEHMQ", "MER", "WB"], ["Name", "Date Added", "Date Removed"]
]
```

Which returns:

| Symbol   | Name                    | Date Added   | Date Removed   |
|:---------|:------------------------|:-------------|:---------------|
| AAPL     | Apple Inc.              | 1982-11-18   |                |
| FNMA     | Fannie Mae (FNMA)       | 1988-08-11   | 2008-09-10     |
| LEHMQ    | Lehman Brothers Holding | 1998-01-09   | 2008-09-16     |
| MER      | Merrill Lynch & Co      | 1982-04-08   | 2008-12-31     |
| WB       | Wachovia Corp.          | 1993-09-30   | 2008-12-31     |

---

## get_index_constituent_changes
Get the dated additions to and removals from the S&P 500, the NASDAQ 100 or the Dow Jones Industrial Average.

The members of an index change over time: a company is added, removed, or replaced by another, for reasons such as an acquisition or a change in market capitalization. Financial Modeling Prep records these dated changes for the S&P 500, the NASDAQ 100 and the Dow Jones Industrial Average, each with the company added, the company removed, the kind of change (an addition, a removal or a replacement of one by the other) and its reason.

The changes show the turnover of an index and the companies that left it, which today's members leave out (survivorship bias). They are also what the index constituents undo to reconstruct the members on a past date.

**Also known as:** index additions and deletions, index rebalancing history.

**References:**

- source | FinancialModelingPrep, [Historical S&P 500](https://site.financialmodelingprep.com/developer/docs/stable/historical-sp-500){:target="_blank"} (historical-sp500-constituent)
- source | FinancialModelingPrep, [Historical Nasdaq](https://site.financialmodelingprep.com/developer/docs/stable/historical-nasdaq){:target="_blank"} (historical-nasdaq-constituent)
- source | FinancialModelingPrep, [Historical Dow Jones](https://site.financialmodelingprep.com/developer/docs/stable/historical-dow-jones){:target="_blank"} (historical-dowjones-constituent)

**Args:**

- <u>index (str, optional):</u> The index. Options are: "S&P 500" (the S&P 500), "NASDAQ 100" (the NASDAQ 100),
"Dow Jones" (the Dow Jones Industrial Average). Defaults to "S&P 500".
- <u>start_date (str &#124; None, optional):</u> The first date (YYYY-MM-DD) to include.
Defaults to None, the first change recorded.
- <u>end_date (str &#124; None, optional):</u> The last date (YYYY-MM-DD) to include. Defaults
to None, the latest change.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The changes in date order, indexed by date, with the added and
removed ticker and company, the kind of change and its reason. An addition
has no removed company and a removal no added one.

**Notes:**

- The log of Financial Modeling Prep covers only these three indices. It starts
in 1957 for the S&P 500, 1985 for the NASDAQ 100 and 1994 for the Dow Jones; the
earliest entries record when the members of that time first joined.
- Tickers are those recorded at the time of the change, which can differ from the
ticker a company trades under today or have been reused since.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

changes = discovery.get_index_constituent_changes(
    "Dow Jones", start_date="2020-01-01", end_date="2026-10-31"
)

changes[["Added Ticker", "Removed Ticker", "Change Type"]]
```

Which returns:

| Date       | Added Ticker   | Removed Ticker   | Change Type   |
|:-----------|:---------------|:-----------------|:--------------|
| 2020-08-31 |                | PFE              | Removal       |
| 2020-08-31 | AMGN           |                  | Addition      |
| 2020-08-31 |                | XOM              | Removal       |
| 2020-08-31 | HON            |                  | Addition      |
| 2020-08-31 |                | RTX              | Removal       |
| 2020-08-31 | CRM            |                  | Addition      |
| 2024-02-26 | AMZN           | WBA              | Replacement   |
| 2024-11-08 | SHW            | DOW              | Replacement   |
| 2024-11-08 | NVDA           | INTC             | Replacement   |
| 2026-06-29 | GOOGL          | VZ               | Replacement   |

---

## get_stock_news
Get the latest stock market news articles.

Stock market news is the stream of articles financial publishers write about listed companies and the market. Financial Modeling Prep collects the latest articles, each with the ticker it concerns (when there is one), the publisher, the title, a short snippet and the link to the article.

Symbol is the ticker the provider tags to an article, which can be one of several companies the title compares, as the BKNG row in the example is for a story about Advance Auto Parts and Booking Holdings. The rows are newest first by Published Date, so they show what was published recently and not what the market did.

**Also known as:** stock news feed.

**References:**

- source | FinancialModelingPrep, [Stock News](https://site.financialmodelingprep.com/developer/docs/stable/stock-news){:target="_blank"} (news/stock-latest)

**Args:**

- <u>pages (int, optional):</u> The number of pages to collect, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>start_date (str &#124; None, optional):</u> The start date to filter data with.
Defaults to None, which sets no start date.
- <u>end_date (str &#124; None, optional):</u> The end date to filter data with. Defaults to None, which sets no end date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the latest stock market news articles.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

stock_news = discovery.get_stock_news(limit=5)

stock_news[["Symbol", "Publisher", "Title"]]
```

Which returns:

| Published Date      | Symbol   | Publisher       | Title                                                                                                        |
|:--------------------|:---------|:----------------|:-------------------------------------------------------------------------------------------------------------|
| 2026-10-24 14:21:24 | MSFT     | Seeking Alpha   | Microsoft Q1: A $744 Billion AI Reckoning Is Coming                                                          |
| 2026-10-24 14:19:01 | BKNG     | The Motley Fool | Advance Auto Parts vs. Booking Holdings: Which Consumer Stock Is a Better Buy in 2026?                       |
| 2026-10-24 14:15:00 | MGHL     | The Motley Fool | Energy Transfer vs. Kinder Morgan: Which Natural Gas Pipeline Stock Is the Better Buy for the AI Power Boom? |
| 2026-10-24 14:10:02 | AAP      | The Motley Fool | Advance Auto Parts vs. Dick's Sporting Goods: Are Consumers Focusing on Car Repair or Exercise More in 2026? |
| 2026-10-24 14:02:45 | LOT      | MarketBeat      | Lotus Technology Targets EBIT Profitability Before 2030 as Deliveries, Margins Improve                       |

---

## get_general_news
Get the latest general news articles, spanning macroeconomic and broad market coverage rather than a specific ticker.

General news is the stream of articles about the economy and the market as a whole rather than about a single company, as Financial Modeling Prep collects it.

Read the headlines as what was published about the economy and the market, newest first by Published Date, with their publisher and link. A count of headlines on one topic shows how much was written, not how much it matters, and the list does not say whether any story moved prices.

**Also known as:** general market news.

**References:**

- source | FinancialModelingPrep, [General News](https://site.financialmodelingprep.com/developer/docs/stable/general-news){:target="_blank"} (news/general-latest)

**Args:**

- <u>pages (int, optional):</u> The number of pages to collect, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the latest general news articles.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

general_news = discovery.get_general_news(limit=5)

general_news[["Publisher", "Title"]]
```

Which returns:

| Published Date      | Publisher                     | Title                                                                                 |
|:--------------------|:------------------------------|:--------------------------------------------------------------------------------------|
| 2026-10-24 10:51:32 | Seeking Alpha                 | Setbacks Mounting On The AI Data Center Front                                         |
| 2026-10-24 10:28:42 | Investors Business Daily      | Stock Market Action Plan: A Preelection Week Primer                                   |
| 2026-10-24 09:00:00 | Seeking Alpha                 | Buying Main Street's Pain Won't Work This Time                                        |
| 2026-10-24 08:03:04 | Bloomberg Markets and Finance | Making Advanced MicroChips Takes a Global Ecosystem                                   |
| 2026-10-24 08:00:00 | Market Watch                  | AI fever ignites a boom in thematic ETFs as fund managers hunt for their next big hit |

---

## get_press_releases
Get the latest official company press releases, such as earnings announcements, mergers, and other corporate communications.

A press release is an official statement a company issues itself, for example to announce its earnings, a merger or another corporate event. Unlike news articles, they come straight from the company. Financial Modeling Prep collects the latest releases across all companies.

A release is a statement a company issued itself, with Symbol the company, so it shows that the company announced something and not that the announcement is true or moved the price. The list is newest first across all companies, and one release can appear more than once, as a retransmission does in the search example.

**Also known as:** corporate announcements, company press releases.

**References:**

- source | FinancialModelingPrep, [Press Releases](https://site.financialmodelingprep.com/developer/docs/stable/press-releases){:target="_blank"} (news/press-releases-latest)

**Args:**

- <u>pages (int, optional):</u> The number of pages to collect, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>start_date (str &#124; None, optional):</u> The start date to filter data with.
Defaults to None, which sets no start date.
- <u>end_date (str &#124; None, optional):</u> The end date to filter data with. Defaults to None, which sets no end date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the latest company press releases.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

press_releases = discovery.get_press_releases(limit=5)

press_releases[["Symbol", "Publisher", "Title"]]
```

Which returns:

| Published Date      | Symbol   | Publisher     | Title                                                                                                                                                                                        |
|:--------------------|:---------|:--------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2026-10-24 12:42:00 | FTK      | Newsfile Corp | FTK FINAL DEADLINE: ROSEN, GLOBAL INVESTOR COUNSEL, Encourages Flotek Industries, Inc. Investors to Secure Counsel Before Important October 26 Deadline in Securities Class Action - FTK     |
| 2026-10-24 12:23:00 | HIMS     | Newsfile Corp | HIMS DEADLINE NOTICE: ROSEN, LEADING TRIAL ATTORNEYS, Encourages Hims & Hers Health, Inc. Investors to Secure Counsel Before Important November 2 Deadline in Securities Class Action - HIMS |
| 2026-10-24 12:01:00 | PZZA     | Business Wire | PZZA Deadline: Rosen Law Firm Urges Papa John's International, Inc. (NASDAQ: PZZA) Stockholders to Contact the Firm for Information About Their Rights                                       |
| 2026-10-24 11:20:00 | ASTS     | PRNewsWire    | ASTS Deadline in 20 Days: AST SpaceMobile, Inc Class Action Lawsuit: Investors Face November 13, 2026, Deadline - Kessler Topaz Meltzer & Check, LLP                                         |
| 2026-10-24 11:18:00 | PFE      | Business Wire | Pfizer's 25-Valent Pediatric Pneumococcal Conjugate Vaccine Candidate Shows Robust Phase 2 Data at IDWeek 2026                                                                               |

---

## get_crypto_news
Get the latest cryptocurrency news articles.

Cryptocurrency news is the stream of articles about digital assets and the markets they trade in, as Financial Modeling Prep collects it.

Articles are about digital assets, newest first by Published Date, and Symbol is the coin the provider tags to an article. Coverage can lead a price or follow it, and the list does not say which, so a burst of articles on one coin shows attention and not the direction of its price.

**Also known as:** crypto news feed, digital asset news.

**References:**

- source | FinancialModelingPrep, [Crypto News](https://site.financialmodelingprep.com/developer/docs/stable/crypto-news){:target="_blank"} (news/crypto-latest)

**Args:**

- <u>pages (int, optional):</u> The number of pages to collect, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the latest cryptocurrency news articles.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

crypto_news = discovery.get_crypto_news(limit=5)

crypto_news[["Symbol", "Publisher", "Title"]]
```

Which returns:

| Published Date      | Symbol   | Publisher    | Title                                                                                                                     |
|:--------------------|:---------|:-------------|:--------------------------------------------------------------------------------------------------------------------------|
| 2026-10-24 14:30:07 | BTCUSD   | Bitcoin      | Bitcoin Price Sinks to $79,146 as Liquidations Rock Weekend Trading                                                       |
| 2026-10-24 14:24:15 | AVAXUSD  | CryptoTicker | Avalanche (AVAX) 10.3 Percent Weaker in Seven Days, Grayscale Opens In-Kind Subscriptions From $235,800: What Matters Now |
| 2026-10-24 14:22:33 | GAINSUSD | Tokenpost    | MemeCore Rises 25.65% to Lead Gains Among Top 90 Cryptocurrencies                                                         |
| 2026-10-24 14:21:36 | XRPUSD   | Tokenpost    | Mason Versluis Puts $5.89 XRP Expectation in Bull-Run Post                                                                |
| 2026-10-24 14:19:04 | WOOUSD   | Tokenpost    | WOO Network Token (WOO) Rose 12.63% in Five Minutes to $0.01195                                                           |

---

## get_forex_news
Get the latest forex news articles.

Forex news is the stream of articles about currencies and the foreign exchange market, as Financial Modeling Prep collects it.

Articles are about currencies and the foreign exchange market, newest first, and a pair in Symbol is the provider's tag rather than a measure of how far the story moved the rate. Read a headline with the rate of the pair it names, since the list does not show whether the rate moved before or after the article.

**Also known as:** forex news feed, currency market news.

**References:**

- source | FinancialModelingPrep, [Forex News](https://site.financialmodelingprep.com/developer/docs/stable/forex-news){:target="_blank"} (news/forex-latest)

**Args:**

- <u>pages (int, optional):</u> The number of pages to collect, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the latest forex news articles.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

forex_news = discovery.get_forex_news(limit=5)

forex_news[["Symbol", "Publisher", "Title"]]
```

Which returns:

| Published Date      | Symbol   | Publisher    | Title                                                                   |
|:--------------------|:---------|:-------------|:------------------------------------------------------------------------|
| 2026-10-24 13:05:25 | XAUUSD   | Forexcom     | Gold Does Something it Hasn't Done in a Year, is Larger Risk-Off Afoot? |
| 2026-10-24 03:02:41 | EURUSD   | Action Forex | EUR/USD Weekly Outlook                                                  |
| 2026-10-24 02:55:26 | GBPUSD   | Action Forex | GBP/USD Weekly Outlook                                                  |
| 2026-10-24 02:51:02 | USDCHF   | Action Forex | USD/CHF Weekly Outlook                                                  |
| 2026-10-24 02:46:58 | AUDUSD   | Action Forex | AUD/USD Weekly Report                                                   |

---

## search_stock_news
Search stock market news articles by one or more ticker symbols.

The stock news search finds the articles financial publishers wrote about specific companies, as Financial Modeling Prep collects them, where the latest stock news covers the market as a whole. Each article comes with the ticker it concerns, the publisher, the title, a short snippet and the link to the article, and the search can be narrowed to a date range.

The rows are articles the provider tags to the symbols given, newest first, so the Symbol column confirms the tag but not that the list covers all of a company's coverage. An article that compares two companies can carry one of their tickers, and a ticker with few rows can reflect how articles are tagged rather than a quiet company.

**Also known as:** stock news search.

**Args:**

- <u>symbols (str &#124; list[str] &#124; None, optional):</u> One or more ticker symbols, e.g. "AAPL" or
["AAPL", "MSFT"]. Defaults to None, which returns the latest articles of every
symbol, as the Toolkit's stock news does.
- <u>pages (int, optional):</u> The number of pages to collect, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>start_date (str &#124; None, optional):</u> The start date to filter data with.
Defaults to None, which sets no start date.
- <u>end_date (str &#124; None, optional):</u> The end date to filter data with. Defaults to None, which sets no end date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with stock news articles matching the given symbols.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

stock_news = discovery.search_stock_news(symbols="AAPL", limit=5)

stock_news[["Symbol", "Publisher", "Title"]]
```

Which returns:

| Published Date      | Symbol   | Publisher        | Title                                                                                                              |
|:--------------------|:---------|:-----------------|:-------------------------------------------------------------------------------------------------------------------|
| 2026-10-24 13:17:00 | AAPL     | The Motley Fool  | Apple Joins Nvidia in the $5 Trillion Club. Here's Which Stock I Think Can Get to $10 Trillion First.              |
| 2026-10-24 11:50:52 | AAPL     | 24/7 Wall Street | PC Sales Just Crashed 21% as AI Eats the World's Memory Chips                                                      |
| 2026-10-24 07:15:37 | AAPL     | 24/7 Wall Street | Apple Just Passed Nvidia as the World's Most Valuable Company on iPhone Duo Day                                    |
| 2026-10-24 03:45:00 | AAPL     | The Motley Fool  | Apple Is One of the Most Profitable Businesses in the World. Here's Why the Stock Is Worth $295 a Share Right Now. |
| 2026-10-23 17:30:02 | AAPL     | The Motley Fool  | Will Apple Take Over Your (Smart) Home?                                                                            |

---

## search_press_releases
Search company press releases by one or more ticker symbols.

A press release is an official statement a company issues itself, for example to announce its earnings, a merger or another corporate event. The press release search finds the releases of specific companies, as Financial Modeling Prep collects them, and can be narrowed to a date range.

Releases are tagged to the symbols given, newest first, and a tag can be wrong: the AAPL row in the example is a release by another company, QIMC, so read the Title and the link as well. A short list means fewer releases were found in the date range and page, not that the company issued few.

**Also known as:** press release search.

**Args:**

- <u>symbols (str &#124; list[str] &#124; None, optional):</u> One or more ticker symbols, e.g. "AAPL" or
["AAPL", "MSFT"]. Defaults to None, which returns the latest press releases of
every company, as the Toolkit's press releases do.
- <u>pages (int, optional):</u> The number of pages to collect, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>start_date (str &#124; None, optional):</u> The start date to filter data with.
Defaults to None, which sets no start date.
- <u>end_date (str &#124; None, optional):</u> The end date to filter data with. Defaults to None, which sets no end date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with press releases matching the given symbols.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

press_releases = discovery.search_press_releases(symbols="AAPL", limit=5)

press_releases[["Symbol", "Publisher", "Title"]]
```

Which returns:

| Published Date      | Symbol   | Publisher     | Title                                                                                                                                                                   |
|:--------------------|:---------|:--------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2026-10-07 07:30:00 | AAPL     | Newsfile Corp | RETRANSMISSION: QIMC Announces Thermogenic Wet-Gas Signature in 86% of Soil-Gas Samples at New Salem-Apple River, Nova Scotia, Next to Its 30% Clean Hydrogen Discovery |
| 2026-10-06 09:00:00 | AAPL     | Newsfile Corp | QIMC Announces Thermogenic Wet-Gas Signature in 86% of Soil-Gas Samples at New Salem-Apple River, Nova Scotia, Next to Its 30% Clean Hydrogen Discovery                 |

---

## search_crypto_news
Search cryptocurrency news articles by one or more coin/token symbols.

The crypto news search finds the articles about specific coins and tokens, as Financial Modeling Prep collects them, where the latest crypto news covers the digital asset market as a whole. It can be narrowed to a date range.

The rows are articles tagged to the coins given, and BTCUSD and ETHUSD are searched when none is given. An Ether headline can carry the BTCUSD tag, as one row of the example does, so the tag says which coin the search matched and the title says what the article is about.

**Also known as:** crypto news search.

**Args:**

- <u>symbols (str &#124; list[str] &#124; None, optional):</u> One or more crypto symbols, e.g. "BTCUSD" or
["BTCUSD", "ETHUSD"]. Defaults to None, which uses Bitcoin and Ether (BTCUSD and
ETHUSD), the two largest cryptocurrencies by market value.
- <u>pages (int, optional):</u> The number of pages to collect, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>start_date (str &#124; None, optional):</u> The start date to filter data with.
Defaults to None, which sets no start date.
- <u>end_date (str &#124; None, optional):</u> The end date to filter data with. Defaults to None, which sets no end date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with crypto news articles matching the given symbols.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

crypto_news = discovery.search_crypto_news(symbols="BTCUSD", limit=5)

crypto_news[["Symbol", "Publisher", "Title"]]
```

Which returns:

| Published Date      | Symbol   | Publisher    | Title                                                                               |
|:--------------------|:---------|:-------------|:------------------------------------------------------------------------------------|
| 2026-10-24 14:30:07 | BTCUSD   | Bitcoin      | Bitcoin Price Sinks to $79,146 as Liquidations Rock Weekend Trading                 |
| 2026-10-24 14:14:02 | BTCUSD   | CryptoTicker | Ether Below $2,300: Twice as Weak as Bitcoin                                        |
| 2026-10-24 14:05:00 | BTCUSD   | Cointribune  | Bitcoin Sinks to $79,750 As Crypto Liquidations Surge                               |
| 2026-10-24 14:02:02 | BTCUSD   | Tokenpost    | Tether Gets 15 Commitments for Bitcoin (BTC) Mining Toolkit Integrations            |
| 2026-10-24 13:44:36 | BTCUSD   | The Block    | Crypto longs lose $404 million in four hours as bitcoin briefly slips below $80,000 |

---

## search_forex_news
Search forex news articles by one or more currency pair symbols.

The forex news search finds the articles about specific currency pairs, as Financial Modeling Prep collects them, where the latest forex news covers the foreign exchange market as a whole. It can be narrowed to a date range.

Only articles tagged to the pairs given appear, and the seven major pairs (EURUSD, USDJPY, GBPUSD, USDCHF, AUDUSD, USDCAD and NZDUSD) are searched when none is given, newest first. A pair with no rows has no tagged article in the date range, which does not show that the pair was quiet.

**Also known as:** forex news search.

**Args:**

- <u>symbols (str &#124; list[str] &#124; None, optional):</u> One or more forex pairs, e.g. "EURUSD" or
["EURUSD", "GBPUSD"]. Defaults to None, which uses the seven major pairs: EURUSD,
USDJPY, GBPUSD, USDCHF, AUDUSD, USDCAD and NZDUSD.
- <u>pages (int, optional):</u> The number of pages to collect, each page is a
separate API call, e.g. pages=5 makes 5 calls. Defaults to 1.
- <u>limit (int, optional):</u> The number of articles to return per page. Defaults to 100.
- <u>start_date (str &#124; None, optional):</u> The start date to filter data with.
Defaults to None, which sets no start date.
- <u>end_date (str &#124; None, optional):</u> The end date to filter data with. Defaults to None, which sets no end date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with forex news articles matching the given symbols.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

forex_news = discovery.search_forex_news(symbols="EURUSD", limit=5)

forex_news[["Symbol", "Publisher", "Title"]]
```

Which returns:

| Published Date      | Symbol   | Publisher    | Title                                                                                       |
|:--------------------|:---------|:-------------|:--------------------------------------------------------------------------------------------|
| 2026-10-24 03:02:41 | EURUSD   | Action Forex | EUR/USD Weekly Outlook                                                                      |
| 2026-10-23 14:34:11 | EURUSD   | FX Street    | EUR/USD Weekly Forecast: Next bounce could be a trap                                        |
| 2026-10-23 14:01:37 | EURUSD   | FX Street    | EUR/USD Price Forecast: 200-week SMA offers last line of defense against deeper losses      |
| 2026-10-23 12:51:14 | EURUSD   | FXEmpire     | U.S. Dollar Rebounds As Oil Prices Gain 3%: Analysis For EUR/USD, GBP/USD, USD/CAD, USD/JPY |
| 2026-10-23 09:46:41 | EURUSD   | FX Street    | Euro: Fiscal risks cap upside against US Dollar – BBH                                       |

---

## get_ipo_calendar
Get the calendar of upcoming and recent initial public offerings (IPOs), including expected pricing, exchange, and share count.

An initial public offering (IPO) is the first sale of a company's shares to the public, after which they trade on an exchange. The IPO calendar of Financial Modeling Prep lists the offerings that are coming up and those that recently took place, with the expected pricing, the exchange and the number of shares. It differs from the "IPO Date" on a company's profile, which only shows a single past date.

An offering is listed in date order by its Date, and Status shows its stage (Priced in the example), with Shares, Price Range, Deal Size and Market Cap blank until the provider has them. The Price Range is the range an offering was set at, not the price it later traded at, and Date (ISO) can fall a day after Date for the same offering, so compare rows on the same column.

**Also known as:** IPO pipeline, upcoming listings.

**References:**

- source | FinancialModelingPrep, [IPOs Calendar](https://site.financialmodelingprep.com/developer/docs/stable/ipos-calendar){:target="_blank"} (ipos-calendar)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The start date to filter data with.
Defaults to None, which sets no start date.
- <u>end_date (str &#124; None, optional):</u> The end date to filter data with. Defaults to None, which sets no end date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with upcoming and recent IPOs.

**Notes:**

- A date range longer than 90 days is retrieved in parts of 90 days, one request each.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

ipo_calendar = discovery.get_ipo_calendar(start_date="2024-01-01", end_date="2024-06-01")

ipo_calendar.head()
```

Which returns:

| Symbol    | Date                | Date (ISO)               | Company                  | Exchange   | Status   |        Shares | Price Range   |   Deal Size |    Market Cap |
|:----------|:--------------------|:-------------------------|:-------------------------|:-----------|:---------|--------------:|:--------------|------------:|--------------:|
| ARTMS.IS  | 2024-03-03 00:00:00 | 2024-03-04T00:00:00.000Z | ARTEMIS HALI             | IST        | Priced   |               | 57.00 - 57.00 |             |   1.20534e+09 |
| 472230.KQ | 2024-03-03 00:00:00 | 2024-03-04T00:00:00.000Z | SK Securities No.11 SPAC | KOE        | Priced   |   3.89671e+06 | 2000 - 2130   |     8.3e+09 |   8.7255e+09  |
| 0JUZ.L    | 2024-03-03 00:00:00 | 2024-03-04T00:00:00.000Z | Edgio, Inc.              | LSE        | Priced   |               | 10.07 - 10.07 |             |   9.22057e+08 |
| PLAN.NS   | 2024-03-04 00:00:00 | 2024-03-05T00:00:00.000Z | Platinum Industries Ltd  | NSE        | Priced   |   1.05843e+07 | 171 - 226.75  |     2.4e+09 |               |
| 473370.KQ | 2024-03-04 00:00:00 | 2024-03-05T00:00:00.000Z | BNK SPAC 2               | KOE        | Priced   |   4.12776e+06 | 2000 - 2035   |     8.4e+09 |   8.44105e+09 |

---

## get_ipo_disclosures
Get the regulatory filings companies make ahead of an initial public offering (IPO).

Before an initial public offering (IPO), a company files disclosures with the SEC that register the offering. Financial Modeling Prep lists these filings with the filing date, the date they became effective and the company's CIK number, and links to the official SEC documents.

A row is one SEC filing ahead of an offering, listed in symbol order, so read its Filing, Accepted and Effectiveness dates for timing. The Form column names the SEC form, and the example rows are all CERT filings, so a row is a filing and not necessarily the registration itself, and an effectiveness date does not mean shares were sold.

**Also known as:** pre-IPO SEC filings, IPO disclosures.

**References:**

- source | FinancialModelingPrep, [IPOs Disclosure](https://site.financialmodelingprep.com/developer/docs/stable/ipos-disclosure){:target="_blank"} (ipos-disclosure)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The start date to filter data with.
Defaults to None, which sets no start date.
- <u>end_date (str &#124; None, optional):</u> The end date to filter data with. Defaults to None, which sets no end date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with IPO disclosure filings.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

ipo_disclosures = discovery.get_ipo_disclosures(start_date="2024-01-01", end_date="2024-06-01")

ipo_disclosures.head()
```

Which returns:

| Symbol   | Filing Date   | Accepted Date   | Effectiveness Date   |        CIK | Form   | URL                                                                                    |
|:---------|:--------------|:----------------|:---------------------|-----------:|:-------|:---------------------------------------------------------------------------------------|
| AAIT     | 2024-05-23    | 2024-05-23      | 2024-05-23           | 0001100663 | CERT   | https://www.sec.gov/Archives/edgar/data/1100663/000141783524000090/8A_Cert_IBMS.pdf    |
| AAIT     | 2024-03-21    | 2024-03-20      | 2024-03-21           | 0001100663 | CERT   | https://www.sec.gov/Archives/edgar/data/1100663/000135445724000177/IBAT_8-ACert.pdf    |
| AAIT     | 2024-03-14    | 2024-03-14      | 2024-03-14           | 0001100663 | CERT   | https://www.sec.gov/Archives/edgar/data/1100663/000141783524000057/8A_Cert_iShares.pdf |
| AAIT     | 2024-05-23    | 2024-05-23      | 2024-05-23           | 0001100663 | CERT   | https://www.sec.gov/Archives/edgar/data/1100663/000141783524000091/8A_Cert_IBHK.pdf    |
| AAIT     | 2024-05-22    | 2024-05-22      | 2024-05-22           | 0001100663 | CERT   | https://www.sec.gov/Archives/edgar/data/1100663/000114336224000162/IBDZIBIK052224.pdf  |

---

## get_ipo_prospectuses
Get the prospectuses of initial public offerings (IPOs): the price of the offering and the proceeds it raises.

A prospectus is the document a company files with the SEC for its initial public offering (IPO), setting out the terms of the offering. Financial Modeling Prep takes from these filings the public offering price, the discounts and commissions, and the proceeds before expenses, with links to the official SEC prospectus documents.

A row is the prospectus of one symbol, listed in symbol order, and the ACON and ACONW rows of the example share the same price, CIK and totals, so the terms belong to the offering and repeat across its symbols. IPO Date can be earlier than the Filing Date (ACON is dated 2022 in a 2024 filing), so it does not date this offering, and the proceeds are the terms set in the filing rather than a later trading result.

**Also known as:** IPO prospectus, S-1 and 424B4 filings.

**References:**

- source | FinancialModelingPrep, [IPOs Prospectus](https://site.financialmodelingprep.com/developer/docs/stable/ipos-prospectus){:target="_blank"} (ipos-prospectus)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The start date to filter data with.
Defaults to None, which sets no start date.
- <u>end_date (str &#124; None, optional):</u> The end date to filter data with. Defaults to None, which sets no end date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with IPO prospectus filings.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

ipo_prospectuses = discovery.get_ipo_prospectuses(start_date="2024-01-01", end_date="2024-06-01")

ipo_prospectuses.head()
```

Which returns:

| Symbol   | Accepted Date   | Filing Date   | IPO Date   |        CIK |   Public Price Per Share |   Public Price Total |   Discounts and Commissions Per Share |   Discounts and Commissions Total |   Proceeds Before Expenses Per Share |   Proceeds Before Expenses Total | Form   | URL                                                                                   |
|:---------|:----------------|:--------------|:-----------|-----------:|-------------------------:|---------------------:|--------------------------------------:|----------------------------------:|-------------------------------------:|---------------------------------:|:-------|:--------------------------------------------------------------------------------------|
| ACON     | 2024-02-27      | 2024-02-27    | 2022-04-21 | 0001635077 |                     0.58 |           3.0015e+06 |                                  0.04 |                            210105 |                                 0.54 |                          2791.39 | 424B4  | https://www.sec.gov/Archives/edgar/data/1635077/000168316824001189/aclarion_424b4.htm |
| ACONW    | 2024-02-27      | 2024-02-27    | 2024-02-25 | 0001635077 |                     0.58 |           3.0015e+06 |                                  0.04 |                            210105 |                                 0.54 |                          2791.39 | 424B4  | https://www.sec.gov/Archives/edgar/data/1635077/000168316824001189/aclarion_424b4.htm |

---

## get_stock_splits_calendar
Get the calendar of upcoming and recent stock splits across all companies, including the split date and ratio.

A stock split divides each share into several, or in a reverse split combines several into one, which changes the number of shares but not the value of the company. The splits calendar of Financial Modeling Prep lists the upcoming and recent splits of all companies with their date and ratio, in the same way as the earnings and dividend calendars.

A split is one row on its Date, in date order, with the ratio as Numerator over Denominator, read as the Toolkit's stock splits are: 3 over 2 gives 1.5 times the shares, and a numerator below the denominator is a reverse split. Split Type says stock-split for every row of the example, including the 1 over 8 row, so the ratio gives the direction, and a future date is an expected split that can still change.

**Also known as:** split calendar, upcoming stock splits.

**References:**

- source | FinancialModelingPrep, [Stock Splits Calendar](https://site.financialmodelingprep.com/developer/docs/stable/splits-calendar){:target="_blank"} (splits-calendar)

**Args:**

- <u>start_date (str &#124; None, optional):</u> The start date to filter data with.
Defaults to None, which sets no start date.
- <u>end_date (str &#124; None, optional):</u> The end date to filter data with. Defaults to None, which sets no end date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with upcoming and recent stock splits.

**Notes:**

- A date range longer than 90 days is retrieved in parts of 90 days, one request each.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

splits_calendar = discovery.get_stock_splits_calendar(start_date="2024-01-01", end_date="2024-06-01")

splits_calendar.head()
```

Which returns:

| Symbol    | Date                |   Numerator |   Denominator | Split Type   |
|:----------|:--------------------|------------:|--------------:|:-------------|
| 005810.KS | 2024-03-04 00:00:00 |           3 |             2 | stock-split  |
| 1160.HK   | 2024-03-04 00:00:00 |          73 |            56 | stock-split  |
| 1ET.F     | 2024-03-04 00:00:00 |           1 |             3 | stock-split  |
| DOHOME.BK | 2024-03-04 00:00:00 |          23 |            22 | stock-split  |
| IFBD      | 2024-03-04 00:00:00 |           1 |             8 | stock-split  |

---

## get_sector_performance
Get the average daily price change of the companies in each sector of an exchange, as a decimal (0.0125 means +1.25%).

Sector performance is the average daily price change of the companies in a sector listed on one exchange, which shows which parts of the market lead and which lag, as a decimal (0.0125 means +1.25%).

It comes as a snapshot of every sector on one date or as the history of one sector over time, not both at once. Without a date or a sector, it is the snapshot of the latest business day that has one, looking back up to five business days (a market holiday has none).

A positive value means the sector's companies rose on average that day and a negative one that they fell. The snapshot is listed by sector name, so sort it by Average Change to rank the sectors for that day, and compare that ranking with the sectors' history, since one session is noisy.

**Also known as:** sector returns.

**References:**

- source | FinancialModelingPrep, [Market Sector Performance Snapshot](https://site.financialmodelingprep.com/developer/docs/stable/sector-performance-snapshot){:target="_blank"} (sector-performance-snapshot)
- source | FinancialModelingPrep, [Historical Market Sector Performance](https://site.financialmodelingprep.com/developer/docs/stable/historical-sector-performance){:target="_blank"} (historical-sector-performance)

**Args:**

- <u>date (str, optional):</u> The date to retrieve a snapshot for, e.g. "2024-02-01". Defaults to None,
which uses the latest business day with a snapshot unless a sector is given.
- <u>sector (str, optional):</u> The sector to retrieve the history for. Options are: "Basic Materials",
"Communication Services", "Consumer Cyclical", "Consumer Defensive", "Energy", "Financial Services",
"Healthcare", "Industrials", "Real Estate", "Technology", "Utilities". Defaults to None.
- <u>start_date (str, optional):</u> The start of the history of one sector. Defaults to None,
which uses the date a year ago.
- <u>end_date (str, optional):</u> The end of the history of one sector. Defaults to None, which
uses today.
- <u>exchange (str, optional):</u> The exchange whose companies are averaged. Options are: "NASDAQ" (Nasdaq),
"NYSE" (New York Stock Exchange), "AMEX" (NYSE American). Defaults to "NASDAQ".
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with sector performance, indexed by Sector
(snapshot) or Date (historical).

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

sector_snapshot = discovery.get_sector_performance(date="2024-02-01")

sector_snapshot.head()

sector_history = discovery.get_sector_performance(sector="Energy")

sector_history.tail()
```

Which returns:

| Date                | Sector   | Exchange   |   Average Change |
|:--------------------|:---------|:-----------|-----------------:|
| 2026-10-19 00:00:00 | Energy   | NASDAQ     |      -0.00464467 |
| 2026-10-20 00:00:00 | Energy   | NASDAQ     |      -0.00762765 |
| 2026-10-21 00:00:00 | Energy   | NASDAQ     |      -0.00226659 |
| 2026-10-22 00:00:00 | Energy   | NASDAQ     |      -0.019561   |
| 2026-10-23 00:00:00 | Energy   | NASDAQ     |       0.0308545  |

---

## get_industry_performance
Get the average daily price change of the companies in each industry of an exchange, as a decimal (0.0125 means +1.25%).

Industry performance is the average daily price change of the companies in an industry. It shows which parts of the market lead and which lag, in finer detail than sector performance. Financial Modeling Prep calculates it per exchange, as a decimal (0.0125 means +1.25%).

It comes as a snapshot of every industry on one date or as the history of one industry over time, not both at once. Without a date or an industry, it is the snapshot of the latest business day that has one, looking back up to five business days (a market holiday has none).

A positive value means the industry's companies rose on average that day and a negative one that they fell. The snapshot comes in alphabetical order of industry, so sorting it by Average Change is what ranks the industries, and that ranking of one day's moves is best checked against the same industries' history.

**Also known as:** industry returns.

**References:**

- source | FinancialModelingPrep, [Industry Performance Snapshot](https://site.financialmodelingprep.com/developer/docs/stable/industry-performance-snapshot){:target="_blank"} (industry-performance-snapshot)
- source | FinancialModelingPrep, [Historical Industry Performance](https://site.financialmodelingprep.com/developer/docs/stable/historical-industry-performance){:target="_blank"} (historical-industry-performance)

**Args:**

- <u>date (str, optional):</u> The date to retrieve a snapshot for, e.g. "2024-02-01". Defaults to None,
which uses the latest business day with a snapshot unless an industry is given.
- <u>industry (str, optional):</u> The industry to retrieve the history for, e.g. "Biotechnology". Defaults to None.
- <u>start_date (str, optional):</u> The start of the history of one industry. Defaults to None,
which uses the date a year ago.
- <u>end_date (str, optional):</u> The end of the history of one industry. Defaults to None, which
uses today.
- <u>exchange (str, optional):</u> The exchange whose companies are averaged. Options are: "NASDAQ" (Nasdaq),
"NYSE" (New York Stock Exchange), "AMEX" (NYSE American). Defaults to "NASDAQ".
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with industry performance, indexed by Industry
(snapshot) or Date (historical).

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

industry_snapshot = discovery.get_industry_performance(date="2024-02-01")

industry_snapshot.head()

industry_history = discovery.get_industry_performance(industry="Biotechnology")

industry_history.tail()
```

Which returns:

| Date                | Industry      | Exchange   |   Average Change |
|:--------------------|:--------------|:-----------|-----------------:|
| 2026-10-19 00:00:00 | Biotechnology | NASDAQ     |       0.00476346 |
| 2026-10-20 00:00:00 | Biotechnology | NASDAQ     |       0.0238001  |
| 2026-10-21 00:00:00 | Biotechnology | NASDAQ     |       0.00810473 |
| 2026-10-22 00:00:00 | Biotechnology | NASDAQ     |       0.00288922 |
| 2026-10-23 00:00:00 | Biotechnology | NASDAQ     |      -0.00890932 |

---

## get_sector_pe
Get the price-to-earnings (P/E) ratio of the companies in each sector of an exchange, how richly each sector is valued.

The price-to-earnings (P/E) ratio of a sector sets the share prices of its companies against their earnings, and so shows how richly the market values that sector. Financial Modeling Prep calculates it per exchange.

Sectors differ in growth, risk and payout, so a technology sector trades on a higher P/E than utilities or energy in most years; a sector's P/E says most against its own history, where a P/E far above its usual level means the market expects higher earnings growth or accepts a lower return. Earnings fall in a recession before prices do, so a cyclical sector can show its highest P/E near the bottom of its earnings, and sectors whose companies lose money get a P/E that is very high or not meaningful.

It comes as a snapshot of every sector on one date or as the history of one sector over time, not both at once. Without a date or a sector, it is the snapshot of the latest business day that has one, looking back up to five business days (a market holiday has none).

**Also known as:** sector P/E, sector price-to-earnings ratio.

**References:**

- source | FinancialModelingPrep, [Sector PE Snapshot](https://site.financialmodelingprep.com/developer/docs/stable/sector-pe-snapshot){:target="_blank"} (sector-pe-snapshot)
- source | FinancialModelingPrep, [Historical Sector PE](https://site.financialmodelingprep.com/developer/docs/stable/historical-sector-pe){:target="_blank"} (historical-sector-pe)

**Args:**

- <u>date (str, optional):</u> The date to retrieve a snapshot for, e.g. "2024-02-01". Defaults to None,
which uses the latest business day with a snapshot unless a sector is given.
- <u>sector (str, optional):</u> The sector to retrieve the history for. Options are: "Basic Materials",
"Communication Services", "Consumer Cyclical", "Consumer Defensive", "Energy", "Financial Services",
"Healthcare", "Industrials", "Real Estate", "Technology", "Utilities". Defaults to None.
- <u>start_date (str, optional):</u> The start of the history of one sector. Defaults to None,
which uses the date a year ago.
- <u>end_date (str, optional):</u> The end of the history of one sector. Defaults to None, which
uses today.
- <u>exchange (str, optional):</u> The exchange whose companies are averaged. Options are: "NASDAQ" (Nasdaq),
"NYSE" (New York Stock Exchange), "AMEX" (NYSE American). Defaults to "NASDAQ".
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with sector P/E ratios, indexed by Sector
(snapshot) or Date (historical).

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

sector_pe = discovery.get_sector_pe(date="2024-02-01")

sector_pe.head()

sector_pe_history = discovery.get_sector_pe(sector="Energy")

sector_pe_history.tail()
```

Which returns:

| Date                | Sector   | Exchange   |   PE Ratio |
|:--------------------|:---------|:-----------|-----------:|
| 2026-10-19 00:00:00 | Energy   | NASDAQ     |    14.6685 |
| 2026-10-20 00:00:00 | Energy   | NASDAQ     |    14.5791 |
| 2026-10-21 00:00:00 | Energy   | NASDAQ     |    14.6875 |
| 2026-10-22 00:00:00 | Energy   | NASDAQ     |    14.2938 |
| 2026-10-23 00:00:00 | Energy   | NASDAQ     |    14.8163 |

---

## get_industry_pe
Get the price-to-earnings (P/E) ratio of the companies in each industry of an exchange, how richly each industry is valued.

The price-to-earnings (P/E) ratio of an industry sets the share prices of its companies against their earnings, and so shows how richly the market values that industry. Financial Modeling Prep calculates it per exchange.

An industry's P/E is the benchmark for the P/E of the companies in it: a company on a P/E below its industry's is cheaper than its peers, unless it grows more slowly or carries more risk. The P/E says most against the industry's own history, as industries differ in growth and risk, and an industry whose companies lose money or whose earnings are near a cyclical low gets a P/E that is very high or not meaningful.

It comes as a snapshot of every industry on one date or as the history of one industry over time, not both at once. Without a date or an industry, it is the snapshot of the latest business day that has one, looking back up to five business days (a market holiday has none).

**Also known as:** industry P/E, industry price-to-earnings ratio.

**References:**

- source | FinancialModelingPrep, [Industry PE Snapshot](https://site.financialmodelingprep.com/developer/docs/stable/industry-pe-snapshot){:target="_blank"} (industry-pe-snapshot)
- source | FinancialModelingPrep, [Historical Industry PE](https://site.financialmodelingprep.com/developer/docs/stable/historical-industry-pe){:target="_blank"} (historical-industry-pe)

**Args:**

- <u>date (str, optional):</u> The date to retrieve a snapshot for, e.g. "2024-02-01". Defaults to None,
which uses the latest business day with a snapshot unless an industry is given.
- <u>industry (str, optional):</u> The industry to retrieve the history for, e.g. "Biotechnology". Defaults to None.
- <u>start_date (str, optional):</u> The start of the history of one industry. Defaults to None,
which uses the date a year ago.
- <u>end_date (str, optional):</u> The end of the history of one industry. Defaults to None, which
uses today.
- <u>exchange (str, optional):</u> The exchange whose companies are averaged. Options are: "NASDAQ" (Nasdaq),
"NYSE" (New York Stock Exchange), "AMEX" (NYSE American). Defaults to "NASDAQ".
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with industry P/E ratios, indexed by Industry
(snapshot) or Date (historical).

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

industry_pe = discovery.get_industry_pe(date="2024-02-01")

industry_pe.head()

industry_pe_history = discovery.get_industry_pe(industry="Biotechnology")

industry_pe_history.tail()
```

Which returns:

| Date                | Industry      | Exchange   |   PE Ratio |
|:--------------------|:--------------|:-----------|-----------:|
| 2026-10-19 00:00:00 | Biotechnology | NASDAQ     |    14.4179 |
| 2026-10-20 00:00:00 | Biotechnology | NASDAQ     |    14.6683 |
| 2026-10-21 00:00:00 | Biotechnology | NASDAQ     |    14.7217 |
| 2026-10-22 00:00:00 | Biotechnology | NASDAQ     |    15.0816 |
| 2026-10-23 00:00:00 | Biotechnology | NASDAQ     |    15.0327 |

---

## get_industry_statistics
Get Aswath Damodaran's industry averages: betas, the cost of capital, margins and valuation multiples for each of his roughly 95 industries and the market as a whole, per region.

Damodaran's industry averages are the averages of betas, the cost of capital, margins and valuation multiples that Aswath Damodaran publishes for each of his roughly 95 industries and for the market as a whole, per region. They are the inputs of a bottom-up valuation: a company's beta is better estimated from the unlevered beta of its industry, relevered at its own debt-to-equity ratio, than from a regression on its own noisy returns, and its multiples and margins read best next to those of its industry.

The averages come in eight datasets: betas, total betas, cost of capital, margins, price to earnings, price to book, price to sales and enterprise value multiples.

A company's own figure is read against its industry's and the same region's: a beta above the industry's means more sensitivity to the market than its peers, and a multiple above the industry's average means the market pays more for each unit of its earnings or sales. The averages are fixed at the start of the year, so compare a company's figures with the industry's figures of the same year.

**Also known as:** Damodaran industry data, industry averages.

**References:**

- paper | Damodaran, A. (2012). Investment Valuation: Tools and Techniques for Determining the Value of Any Asset (3rd ed.). Wiley.
- paper | Damodaran, A. (2002). Estimating Risk Parameters. NYU Stern Working Paper.
- paper | Damodaran computes its industry averages from the financial statements and prices of all listed companies (about 6,000 in the United States and 48,000 globally) at the start of each year, and publishes them every January. The figures are therefore a snapshot at the start of the current year and do not change during it.

**Args:**

- <u>dataset (str, optional):</u> The dataset. Options are: "betas" (levered and unlevered betas),
"total_betas" (betas that include the firm-specific risk), "cost_of_capital" (cost of equity, debt
and capital), "margins" (operating and net margins), "price_to_earnings" (price-to-earnings
ratios), "price_to_book" (price-to-book ratios), "price_to_sales" (price-to-sales ratios),
"enterprise_value_multiples" (enterprise value multiples). Defaults to "cost_of_capital".
- <u>region (str, optional):</u> The region. Options are: "United States" (United States), "Europe"
(Europe), "Japan" (Japan), "Australia, New Zealand and Canada" (Australia, New Zealand and
Canada), "Emerging Markets" (emerging markets), "China" (China), "India" (India), "Global" (the
world). Defaults to "United States".
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per industry, indexed by Industry, followed by the
"Total Market" and "Total Market (without financials)" rows, with the
Number of Firms and the dataset's figures as columns.

**Raises:**

ValueError: When the dataset or region is not available.

**Notes:**

- The yearly beta history at the end of Damodaran's beta files is left out:
its label differs per region, so it cannot be named reliably.
- The averages are simple averages across the firms of an industry for
betas, and aggregates (sums of the numerators over sums of the
denominators) for margins and multiples, as Damodaran computes them.
- The source is Damodaran's data page, [https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html){:target="_blank"},
which also lists the companies in each industry.
- The Betas dataset holds the average levered Beta (2-year and 5-year weekly regressions), D/E Ratio, Effective
Tax rate, Unlevered beta, Cash/Firm value, the Unlevered beta corrected for cash, HiLo Risk and the standard
deviations of equity and operating income.
- Total betas gives the market betas next to the Total Unlevered and Levered Beta, the beta divided by the
correlation with the market.
- Cost of capital holds Beta, Cost of Equity, E/(D+E), Cost of Debt, Tax Rate, After-tax Cost of Debt, D/(D+E)
and Cost of Capital, from the treasury rate and implied equity risk premium of the start of the year.
- Margins holds gross, net, operating (unadjusted, lease adjusted, lease and R&D adjusted, before and after tax)
and EBITDA margins, and expense ratios.
- Price to earnings holds the Current, Trailing and Forward PE, aggregate multiples, the expected growth of the
next five years and the PEG Ratio; price to book holds PBV, ROE, EV/ Invested Capital and ROIC; price to sales
holds Price/Sales, Net Margin, EV/Sales and the pre-tax operating margin.
- Enterprise value multiples holds EV/EBITDAR&D, EV/EBITDA, EV/EBIT and EV/EBIT (1-t), for firms with a positive
EBITDA and for all firms.
- The column names are Damodaran's own. The Unlevered beta is the beta of the business without its debt, the
Unlevered beta corrected for cash also takes out the cash, which has a beta of about zero, and Cash/Firm value
is the share of the cash in the value of the firm. HiLo Risk measures risk from the spread between the highest
and the lowest share price over the year, a check on the betas that needs no market index. The averages are
aggregate or simple averages over the companies of an industry, so an industry with few companies or a few
very large ones gives a noisy average.
- The regions are the United States, Europe, Japan, Australia, New Zealand and Canada, Emerging Markets, China,
India and Global. Rates, margins and returns are decimals (0.08 is 8%), betas and multiples plain numbers.


**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

cost_of_capital = discovery.get_industry_statistics(
    dataset="cost_of_capital", region="Europe"
)

cost_of_capital.loc[
    ["Semiconductor", "Software (System & Application)", "Utility (General)", "Total Market"],
    ["Beta", "Cost of Equity", "After-tax Cost of Debt", "D/(D+E)", "Cost of Capital"],
].round(4)
```

Which returns:

| Industry                        |   Beta |   Cost of Equity |   After-tax Cost of Debt |   D/(D+E) |   Cost of Capital |
|:--------------------------------|-------:|-----------------:|-------------------------:|----------:|------------------:|
| Semiconductor                   | 1.3221 |           0.1092 |                   0.0427 |    0.1635 |            0.0983 |
| Software (System & Application) | 0.9573 |           0.0899 |                   0.0427 |    0.0632 |            0.087  |
| Utility (General)               | 0.6367 |           0.0731 |                   0.0386 |    0.4786 |            0.0565 |
| Total Market                    | 0.9101 |           0.0875 |                   0.0411 |    0.4031 |            0.0688 |

---

## get_mergers_acquisitions_latest
Get the most recent mergers and acquisitions deal announcements, including the acquirer and target companies and a link to the underlying SEC filing.

A merger or an acquisition is a deal in which one company takes over another, or two companies combine. Financial Modeling Prep lists the most recently announced deals with the acquirer, the target and a link to the underlying SEC filing.

A row is a filing about a deal, indexed by the acquirer's Symbol and listed in symbol order rather than by date, so sort by Transaction Date for timing. One deal can appear on several rows, one for each listed security of the acquirer (the IPXG rows of the example), and the first row of the example names the same company as acquirer and target, so check the names before counting deals.

**Also known as:** M&A announcements, deal announcements.

**References:**

- source | FinancialModelingPrep, [Latest Mergers & Acquisitions](https://site.financialmodelingprep.com/developer/docs/stable/latest-mergers-acquisitions){:target="_blank"} (mergers-acquisitions-latest)

**Args:**

- <u>limit (int, optional):</u> The number of results to return. Defaults to 100.
- <u>page (int, optional):</u> The page number to retrieve. Defaults to 0.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the latest mergers and acquisitions.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

mergers_acquisitions = discovery.get_mergers_acquisitions_latest(limit=5)

mergers_acquisitions[["Company Name", "Targeted Company Name", "Transaction Date"]]
```

Which returns:

| Symbol   | Company Name                            | Targeted Company Name      | Transaction Date   |
|:---------|:----------------------------------------|:---------------------------|:-------------------|
| ADT      | Star Equity Holdings, Inc.              | Star Equity Holdings, Inc. | 2026-10-19         |
| IPXG     | Inflection Point Acquisition Corp. VII* | Intuitive Machines, Inc.   | 2026-10-08         |
| IPXG     | Inflection Point Acquisition Corp. VII* | Intuitive Machines, Inc.   | 2026-10-08         |
| IPXGU    | Inflection Point Acquisition Corp. VII  | Intuitive Machines, Inc.   | 2026-10-08         |
| IPXGW    | Inflection Point Acquisition Corp. VII  | Intuitive Machines, Inc.   | 2026-10-08         |

---

## get_earnings_calendar
Get the earnings releases of all companies in a date range, reported and expected.

The earnings calendar of Financial Modeling Prep holds the earnings releases of all companies in a date range: the reported and estimated earnings per share (EPS) and revenue, with the company name, the exchange of the listing and the company's market capitalisation in US dollars. Companies release their earnings every quarter, and analysts estimate the EPS and revenue beforehand. Upcoming releases only have the estimates, so the calendar also shows which companies report in the coming days.

A week holds thousands of releases, most of them of small companies, and every listing of a company appears (Cisco in New York, Frankfurt and Hong Kong). The largest reporters stand out once only the primary listing of each company (its most traded one) is kept and the releases are sorted by market cap, or once a minimum market cap is set.

A release whose reported EPS is above the estimate beat the analysts' expectation, one below it missed, and one equal to it was in line, while an upcoming release has only the estimate, so the reported figure stays empty until the company reports. Compare EPS only within one listing, since the currency can differ between rows, and read the revenue the same way.

**Also known as:** earnings release dates, earnings dates.

**References:**

- source | FinancialModelingPrep, [Earnings Calendar](https://site.financialmodelingprep.com/developer/docs/stable/earnings-calendar){:target="_blank"} (earnings-calendar)
- source | FinancialModelingPrep, [Stock Batch Quote](https://site.financialmodelingprep.com/developer/docs/stable/batch-quote){:target="_blank"} (batch-quote)

**Args:**

- <u>start_date (str, optional):</u> The start date to filter data with. Defaults to None,
which uses today, or seven days before the end date when only that is given.
- <u>end_date (str, optional):</u> The end date to filter data with. Defaults to None,
which uses seven days after the start date.
- <u>min_market_cap (float, optional):</u> The minimum market cap in US dollars, such as
10e9 for ten billion. Releases without a market cap are left out. Defaults to
None.
- <u>country (str, optional):</u> The country of the company, as a two-letter code ("DE")
or a name ("Germany"). It is looked up with the company screener, which returns
at most 10,000 listings, largest first, so for the United States without a
min_market_cap the smallest companies can be missing. Defaults to None.
- <u>exchange (str, optional):</u> The exchange code of the listing, such as "NASDAQ" or
"XETRA". Defaults to None.
- <u>primary_only (bool, optional):</u> Whether to keep only the primary listing (the most
traded one) of each company. Defaults to False.
- <u>sort_by (str, optional):</u> The order of the releases. Options are: "date" (by date and symbol),
"market_cap" (the largest companies first). Defaults to "date".
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the earnings releases.

**Notes:**

- The listings of a company can show a release on different days (Berkshire Hathaway's in Frankfurt two
days after New York), so the primary listing is chosen from the releases of the week before and after
the range as well.
- Every listing of a company has the market cap of its primary listing, since the one reported for a
depositary receipt or a secondary listing is often far off.
- The country filter uses the country of the company, so it also keeps a company's listings abroad.
- The source returns at most 4,000 releases per request, so a range that holds more is retrieved in parts,
one request each; a long range takes many.
- The EPS and revenue figures are in the currency the source reports them in for each listing, which is the
reporting currency for some listings and the trading currency for others (Richemont's estimated revenue is
in euros in Zurich and in US dollars for its depositary receipt), so they are not converted or used for
ranking.
- `Toolkit.get_earnings_calendar` is the counterpart for the tickers of a Toolkit instance, over their full
history.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

earnings_calendar = discovery.get_earnings_calendar(
    start_date="2026-11-09", end_date="2026-11-13", primary_only=True, sort_by="market_cap"
)

earnings_calendar[["Date", "Name", "Exchange Code", "Market Cap (USD)", "Estimated EPS"]].head()
```

Which returns:

| Symbol   | Date                | Name                                 | Exchange Code   |   Market Cap (USD) |   Estimated EPS |
|:---------|:--------------------|:-------------------------------------|:----------------|-------------------:|----------------:|
| CSCO     | 2026-11-12 00:00:00 | Cisco Systems, Inc.                  | NASDAQ          |        3.72123e+11 |            1.33 |
| AMAT     | 2026-11-12 00:00:00 | Applied Materials, Inc.              | NASDAQ          |        2.77958e+11 |            4.06 |
| 8306.T   | 2026-11-13 00:00:00 | Mitsubishi UFJ Financial Group, Inc. | JPX             |        2.33997e+11 |           67.1  |
| SIE.DE   | 2026-11-12 00:00:00 | Siemens AG                           | XETRA           |        2.28231e+11 |            2.82 |
| ALV.DE   | 2026-11-12 00:00:00 | Allianz SE                           | XETRA           |        1.95238e+11 |            8.89 |

---

## get_sec_filings_8k
Get the most recent 8-K filings with the SEC, the announcements of material company events.

An 8-K is the report a company files with the SEC to announce a material event between its periodic reports, such as results, an acquisition, a change of management or a new financing. That makes the stream of 8-K filings an early signal of company news. Financial Modeling Prep lists the most recent filings across all companies.

A filing reports a material event, and the list follows the provider's order, which is not by date, so sort by Accepted Date for timing. A filing can repeat under several symbols, as MOBXW and CLAYU do in the example, so a company's related securities can share one filing. Has Financials is a flag from the provider and not a reading of the filing, so open the Final Link before relying on any figures in it.

**Also known as:** 8-K filings, current reports.

**References:**

- source | FinancialModelingPrep, [Latest 8-K SEC Filings](https://site.financialmodelingprep.com/developer/docs/stable/8k-latest){:target="_blank"} (sec-filings-8k)

**Args:**

- <u>start_date (str, optional):</u> The start date to filter data with. Defaults to None,
which uses the date 30 days ago.
- <u>end_date (str, optional):</u> The end date to filter data with. Defaults to None, which
uses today.
- <u>limit (int, optional):</u> The number of results to return. Defaults to 100.
- <u>page (int, optional):</u> The page number to retrieve. Defaults to 0.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the latest 8-K filings.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

filings = discovery.get_sec_filings_8k(start_date="2026-10-01", end_date="2026-10-02", limit=5)

filings[["Accepted Date", "Has Financials", "Final Link"]]
```

Which returns:

| Symbol   | Accepted Date       | Has Financials   | Final Link                                                                           |
|:---------|:--------------------|:-----------------|:-------------------------------------------------------------------------------------|
| EQBK     | 2026-10-02 21:50:55 | True             | https://www.sec.gov/Archives/edgar/data/1227500/000119312526412873/d16704dex991.htm  |
| VST      | 2026-10-02 20:12:47 | False            | https://www.sec.gov/Archives/edgar/data/1692819/000114036126038468/ef20083016_8k.htm |
| CODX     | 2026-10-02 19:38:44 | False            | https://www.sec.gov/Archives/edgar/data/1692415/000149315226045652/form8-k.htm       |
| MOBXW    | 2026-10-02 19:20:24 | False            | https://www.sec.gov/Archives/edgar/data/1855467/000149315226045639/form8-k.htm       |
| CLAYU    | 2026-10-02 19:20:24 | False            | https://www.sec.gov/Archives/edgar/data/1855467/000149315226045639/form8-k.htm       |

---

## get_insider_trading_latest
Get the most recent trades by company insiders, as reported in their Form 4 filings.

Company insiders (officers, directors and shareholders owning more than 10%) report their trades in the company's shares to the SEC on Form 4. Financial Modeling Prep lists the most recent of these trades across all companies: who traded, the type of transaction, the number of shares and the price. Purchases by insiders have been followed by higher returns (Lakonishok and Lee, 2001), so clusters of buying in particular can be worth a closer look.

A row is one reported transaction by one insider, so a run of sales by one person is several rows and a cluster is a count of rows, not of people, as the NTRA rows of one seller show in the example. Transaction Type codes the trade (P-Purchase, S-Sale), the list is not re-sorted here, and it does not say why the insider traded, so a row is a filing and not a verdict on the price.

**Also known as:** insider trades, insider transactions, Form 4 filings.

**References:**

- paper | Lakonishok, J. and Lee, I. (2001). "Are Insider Trades Informative?" The Review of Financial Studies, 14(1), 79-111.
- source | FinancialModelingPrep, [Latest Insider Trading](https://site.financialmodelingprep.com/developer/docs/stable/latest-insider-trade){:target="_blank"} (insider-trading/latest)

**Args:**

- <u>date (str, optional):</u> Only return the trades filed on this date. Defaults to None,
which returns the most recent trades.
- <u>limit (int, optional):</u> The number of results to return. Defaults to 100.
- <u>page (int, optional):</u> The page number to retrieve. Defaults to 0.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A dataframe with the latest insider trades.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

insider_trading = discovery.get_insider_trading_latest(limit=5)

insider_trading[["Reporting Name", "Transaction Type", "Securities Transacted", "Price"]]
```

Which returns:

| Symbol   | Reporting Name   | Transaction Type   |   Securities Transacted |    Price |
|:---------|:-----------------|:-------------------|------------------------:|---------:|
| BPRE     | Ruddy Jordan B.  | P-Purchase         |                    2040 |  12.2484 |
| NTRA     | Sheena Jonathan  | S-Sale             |                     200 | 406.5    |
| NTRA     | Sheena Jonathan  | S-Sale             |                     962 | 408.258  |
| NTRA     | Sheena Jonathan  | S-Sale             |                     627 | 409.893  |
| NTRA     | Sheena Jonathan  | S-Sale             |                     605 | 411.317  |

---

## get_congressional_trades_latest
Get the most recent trades members of the United States Congress disclosed, across every company.

Congressional trades are the trades that members of the Senate and the House of Representatives, their spouses and dependent children disclose under the STOCK Act of 2012: every trade over $1,000, within 45 days. Financial Modeling Prep collects the latest disclosures of either chamber: who traded which security, when, which way and for how much. The amount is disclosed as a range, such as $1,001 - $15,000. The trades of specific companies over a date range come from the Toolkit's congressional trades.

A row is a disclosed trade by a member, a spouse or a dependent (Owner says which), and Amount is a range, so read Amount Low and Amount High and do not add the ranges up into a total traded. The Transaction Date comes before the Disclosure Date, often by weeks, and the list is sorted by disclosure, so an older trade can sit above a newer one; a blank Symbol, as in one row of the example, means no ticker was given for the asset.

**Also known as:** recent congressional trading disclosures.

**References:**

- source | FinancialModelingPrep, [Latest Senate Financial Disclosures](https://site.financialmodelingprep.com/developer/docs/stable/senate-latest){:target="_blank"} (senate-latest)
- source | FinancialModelingPrep, [Latest House Financial Disclosures](https://site.financialmodelingprep.com/developer/docs/stable/house-latest){:target="_blank"} (house-latest)

**Args:**

- <u>chamber (str, optional):</u> The chamber whose members' trades to get. Options are: "senate" (the Senate),
"house" (the House of Representatives), "both" (the trades of both). Defaults to "both".
- <u>limit (int, optional):</u> The number of trades to return per chamber. Defaults to 100.
- <u>page (int, optional):</u> The page number to retrieve. Defaults to 0.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The latest trades indexed by symbol, the latest disclosures first, with the Transaction
Date, Disclosure Date, Chamber, the member's Name and District, the Owner, Asset Description and Asset
Type, the Type of trade, the Amount as disclosed with its lower (Amount Low) and upper (Amount High)
bound in US dollars, and the Link to the disclosure.

**Notes:**

- Amount Low and Amount High give the disclosed range as numbers.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

trades = discovery.get_congressional_trades_latest(limit=5)

trades[["Transaction Date", "Chamber", "Name", "Type", "Amount"]]
```

Which returns:

| Symbol   | Transaction Date    | Chamber   | Name                 | Type           | Amount              |
|:---------|:--------------------|:----------|:---------------------|:---------------|:--------------------|
| HD       | 2026-11-24 00:00:00 | House     | David Taylor         | Sale           | $1,001 - $15,000    |
| LRCX     | 2026-11-24 00:00:00 | House     | David Taylor         | Purchase       | $1,001 - $15,000    |
| PG       | 2026-11-24 00:00:00 | House     | David Taylor         | Sale           | $1,001 - $15,000    |
| FWONK    | 2026-11-09 00:00:00 | Senate    | John W. Hickenlooper | Sale (Partial) | $100,001 - $250,000 |
| SIRI     | 2026-11-04 00:00:00 | Senate    | John W. Hickenlooper | Sale (Partial) | $50,001 - $100,000  |
| SIRI     | 2026-10-29 00:00:00 | Senate    | John W. Hickenlooper | Sale (Full)    | $100,001 - $250,000 |
|          | 2026-11-04 00:00:00 | House     | Suzan K. DelBene     | Purchase       | $15,001 - $50,000   |
| NVDA     | 2026-11-07 00:00:00 | Senate    | Rand Paul            | Purchase       | $1,001 - $15,000    |
| NVDA     | 2026-11-05 00:00:00 | Senate    | Rand Paul            | Purchase       | $1,001 - $15,000    |
| ABT      | 2026-09-08 00:00:00 | House     | Harriet Hageman      | Purchase       | $1,001 - $15,000    |

---

## get_exchange_market_hours
Get the regular trading hours of the stock exchanges of the world and whether each is open right now.

The market hours of a stock exchange are the set hours, in its own time zone, during which it trades. Financial Modeling Prep lists the regular opening and closing hours of the exchanges of the world and whether each is open right now. The hours are local times with their offset to UTC (such as 09:30 AM -05:00 for New York in winter), so the sessions of exchanges in different time zones can be compared, for example to see when Europe and the United States trade at the same time. The exchange holidays give the holidays and shortened days of an exchange.

A row is an exchange's regular session with its local hours and UTC offset, and Is Market Open is a reading of the moment the list was fetched (cached for a minute), not a schedule. The hours leave out pre-market and after- hours trading, so a False does not mean nothing can trade, and the offset written in each hour is the one in force when it was fetched, so convert with it rather than with a fixed number of hours.

**Also known as:** trading hours, market hours, exchange sessions.

**References:**

- source | FinancialModelingPrep, [Global Exchange Market Hours](https://site.financialmodelingprep.com/developer/docs/stable/exchange-market-hours){:target="_blank"} (exchange-market-hours)
- source | FinancialModelingPrep, [All Exchange Market Hours](https://site.financialmodelingprep.com/developer/docs/stable/all-exchange-market-hours){:target="_blank"} (all-exchange-market-hours)

**Args:**

- <u>exchange (str &#124; None, optional):</u> The exchange, such as "NASDAQ", "NYSE", "LSE" or "XETRA". Defaults to
None, which returns every exchange.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Name, Opening Hour and Closing Hour (local, with the UTC offset), Timezone and whether
the market Is Market Open now, indexed by exchange.

**Notes:**

The hours are the regular session; pre-market and after-hours trading are not included. Whether a
market is open is kept for a minute in the cache.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

discovery.get_exchange_market_hours()[["Name", "Opening Hour", "Closing Hour", "Is Market Open"]].head()
```

Which returns:

| Exchange   | Name                           | Opening Hour    | Closing Hour    | Is Market Open   |
|:-----------|:-------------------------------|:----------------|:----------------|:-----------------|
| AMEX       | New York Stock Exchange Arca   | 09:30 AM -05:00 | 04:00 PM -05:00 | False            |
| AMS        | Euronext Amsterdam             | 09:00 AM +01:00 | 05:30 PM +01:00 | False            |
| AQS        | Aquis Stock Exchange           | 08:00 AM +00:00 | 04:30 PM +00:00 | False            |
| ASE        | American Stock Exchange        | 09:30 AM -05:00 | 04:00 PM -05:00 | False            |
| ASX        | Australian Securities Exchange | 10:00 AM +11:00 | 04:00 PM +11:00 | True             |

---

## get_exchange_holidays
Get the holidays of a stock exchange: the days it is closed and the days it opens late or closes early.

Exchanges close on some days and shorten others. A closed day has no trading at all, while a shortened day (such as the day after Thanksgiving on the New York exchanges, which close at 13:00) has an adjusted opening or closing time. Financial Modeling Prep lists both for each exchange. Knowing them matters for anything that counts trading days, such as settlement dates, option expiries and the number of days in a return series.

A row marks a day the exchange is closed or shortened, so a row with Is Closed set to False is a trading day with an Adjusted Close Time and not a holiday. The list is the exchange's calendar and not a record of trading, so count trading days as the weekdays not marked closed, and treat a date that is missing as unconfirmed, since the list holds only the dates the provider returns.

**Also known as:** market holidays, trading holidays, exchange calendar.

**References:**

- source | FinancialModelingPrep, [Holidays By Exchange](https://site.financialmodelingprep.com/developer/docs/stable/holidays-by-exchange){:target="_blank"} (holidays-by-exchange)

**Args:**

- <u>exchange (str, optional):</u> The exchange, such as "NYSE", "NASDAQ", "LSE" or "XETRA". Defaults to "NYSE".
- <u>start_date (str &#124; None, optional):</u> The first date, written as YYYY-MM-DD. Defaults to None, which is
today.
- <u>end_date (str &#124; None, optional):</u> The last date, written as YYYY-MM-DD. Defaults to None, which is a year
after the start date.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The holidays indexed by date, with the Exchange, the Name of the holiday, whether the
exchange Is Closed, and the Adjusted Open Time and Adjusted Close Time (local) of a shortened day.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

holidays = discovery.get_exchange_holidays(exchange="NYSE", start_date="2026-01-01", end_date="2026-12-31")

holidays[["Name", "Is Closed", "Adjusted Close Time"]]
```

Which returns:

| Date                | Name                                 | Is Closed   | Adjusted Close Time   |
|:--------------------|:-------------------------------------|:------------|:----------------------|
| 2026-01-19 00:00:00 | Martin Luther King, Jr. Day          | True        |                       |
| 2026-02-16 00:00:00 | Washington's Birthday                | True        |                       |
| 2026-04-03 00:00:00 | Good Friday                          | True        |                       |
| 2026-05-25 00:00:00 | Memorial Day                         | True        |                       |
| 2026-06-19 00:00:00 | Juneteenth                           | True        |                       |
| 2026-07-03 00:00:00 | Independence Day                     | True        |                       |
| 2026-09-07 00:00:00 | Labor Day                            | True        |                       |
| 2026-11-26 00:00:00 | Thanksgiving Day                     | True        |                       |
| 2026-11-27 00:00:00 | Day after Thanksgiving (early close) | False       | 13:00                 |
| 2026-12-24 00:00:00 | Christmas Eve (early close)          | False       | 13:00                 |
| 2026-12-25 00:00:00 | Christmas                            | True        |                       |

---

## get_esg_benchmark
Get the average Environmental, Social, Governance and ESG scores of each sector, the benchmark to compare a company's ESG scores with.

ESG scores rate a company on environmental, social and governance matters, and they differ widely between sectors: the environmental and social risks of an oil producer are not those of a software company. Financial Modeling Prep therefore publishes the average Environmental, Social, Governance and ESG scores of each sector.

A company's scores (the Toolkit's ESG scores) read best against the average of its own sector, as its ESG rating's industry rank does.

**Also known as:** ESG sector averages, ESG industry benchmark.

**References:**

- source | FinancialModelingPrep, [ESG Benchmark Comparison](https://site.financialmodelingprep.com/developer/docs/stable/esg-benchmark){:target="_blank"} (esg-benchmark)

**Args:**

- <u>year (int &#124; None, optional):</u> The fiscal year, such as 2024. Defaults to None, which returns every year.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Period of the averages and the average Environmental Score, Social Score, Governance
Score and ESG Score (0 to 100), indexed by fiscal year and sector.

**Notes:**

The sectors are Financial Modeling Prep's ESG sectors, which are finer than the sectors of the company
profiles (such as "LUXURY GOODS").

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

discovery.get_esg_benchmark(year=2024)[["Period", "ESG Score"]].head()
```

Which returns:

|      |                      | Period   |   ESG Score |
|:-----|:---------------------|:---------|------------:|
| 2024 | ADVERTISING AGENCIES | Q1       |       66.31 |
| 2024 | ADVERTISING AGENCIES | Q3       |       67.02 |
| 2024 | ADVERTISING AGENCIES | FY       |       63.89 |
| 2024 | ADVERTISING AGENCIES | Q2       |       65.86 |
| 2024 | AEROSPACE & DEFENSE  | Q3       |       65.74 |

---

## search_instruments
Find the symbol of a company or other instrument by its name, symbol or identifier.

The instrument search goes through more than 240,000 stocks, ETFs, indices, currencies, cryptocurrencies and commodity futures at once and puts the best match first: an exact symbol, then an exact name, a name that starts with the query, a symbol that does, and names that contain its words in any order. Capitals, accents and punctuation make no difference, so "loreal" and "L'Oréal" find the same company.

An ISIN, CUSIP, FIGI, LEI or SEC CIK number is recognised by its shape and finds every listing that has it.

A company appears once for every exchange it is listed on, and the suffix of the symbol says which listing a row is: ASML.AS trades in Amsterdam in euros and ASML on NASDAQ in US dollars. Mutual funds are not part of the search, only funds that trade on an exchange.

**Also known as:** ticker search, symbol lookup, instrument search.

**References:**

- source | Finance Database, [all asset classes](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}

**Args:**

- <u>query (str):</u> The name, symbol or identifier to search for, such as "ASML" or "US0378331005".
- <u>asset_class (str &#124; list[str] &#124; None):</u> The asset class or classes to search. Options are: "stocks",
"etfs", "indices", "currencies", "cryptocurrencies", "commodities". Defaults to None, which
searches all.
- <u>limit (int):</u> The most instruments to return. Defaults to 25.
- <u>primary_only (bool):</u> Whether to keep only the primary listings of every stock and ETF, which can be
more than one when it trades on several large exchanges. Defaults to False.
- <u>include_delisted (bool):</u> Whether to include instruments that no longer trade. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Name, Asset Class, Currency and Exchange by symbol, the best match first.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

discovery.search_instruments("ASML", limit=10)
```

Which returns:

| Symbol   | Name                      | Asset Class   | Currency   | Exchange   |
|:---------|:--------------------------|:--------------|:-----------|:-----------|
| ASML     | ASML Holding N.V.         | stocks        | USD        | NMS        |
| ASMH     | ASML Holding NV ADRhedged | etfs          | USD        | PCX        |
| ASML.AS  | ASML Holding N.V.         | stocks        | EUR        | AMS        |
| ASMLF    | ASML Holding N.V.         | stocks        | USD        | PNK        |
| ASME.F   | ASML Holding N.V.         | stocks        | EUR        | FRA        |
| ASMF.F   | ASML Holding N.V.         | stocks        | EUR        | FRA        |
| ASME.BE  | ASML Holding N.V.         | stocks        | EUR        | BER        |
| ASME.DE  | ASML Holding N.V.         | stocks        | EUR        | GER        |
| ASME.DU  | ASML Holding N.V.         | stocks        | EUR        | DUS        |
| ASME.HM  | ASML Holding N.V.         | stocks        | EUR        | HAM        |

---

## get_stock_list
List the stocks of the world by sector, industry, country, exchange and size, the largest companies first.

The stock list holds over 95,000 listings on more than 80 exchanges, each with the classification of its company. Every filter takes one value or a list of values, and a stock has to match all filters. Without any filter the list is complete. Every symbol can be loaded into the Toolkit.

The size is a class rather than an amount: from "Mega Cap" for the largest companies down to "Nano Cap". For amounts such as a market capitalization, price or volume, and for filters on them, there is the stock screener.

A company appears once for every exchange it is listed on. A country is that of the company and not of the exchange, so the Dutch companies include ASML on NASDAQ.

**References:**

- source | Finance Database, [equities](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}

**Args:**

- <u>sector (str &#124; list[str] &#124; None):</u> The sector or sectors, such as "Information Technology".
Defaults to None, which keeps all.
- <u>industry_group (str &#124; list[str] &#124; None):</u> The industry group or groups, such as "Semiconductors".
Defaults to None, which keeps all.
- <u>industry (str &#124; list[str] &#124; None):</u> The industry or industries, such as "Banks".
Defaults to None, which keeps all.
- <u>country (str &#124; list[str] &#124; None):</u> The country or countries of the company, such as "Netherlands".
Defaults to None, which keeps all.
- <u>exchange (str &#124; list[str] &#124; None):</u> The exchange or exchanges, by Yahoo Finance's code ("AMS"),
market identifier code ("XAMS") or name ("Euronext Amsterdam", "NASDAQ"). Defaults to None,
which keeps all.
- <u>market_cap_size (str &#124; list[str] &#124; None):</u> The size or sizes of the company. Options are: "Mega Cap",
"Large Cap", "Mid Cap", "Small Cap", "Micro Cap", "Nano Cap". Defaults to None, which keeps all.
- <u>currency (str &#124; list[str] &#124; None):</u> The currency or currencies of the listing, such as "EUR".
Defaults to None, which keeps all.
- <u>description (str &#124; None):</u> Words that all have to be in the description or name, in any order,
such as "lithography". Defaults to None.
- <u>primary_only (bool):</u> Whether to keep only the primary listings of every company, which can be
more than one when it trades on several large exchanges. Defaults to False.
- <u>include_delisted (bool):</u> Whether to include instruments that no longer trade, with a Delisted column
that marks them. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Name, Currency, Sector, Industry Group, Industry, Country, Exchange, Market,
Market Cap Size and ISIN by symbol.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

stock_list = discovery.get_stock_list(
    industry_group="Semiconductors",
    exchange="Euronext Amsterdam",
)

stock_list[["Name", "Industry", "Country", "Market Cap Size"]]
```

Which returns:

| Symbol   | Name                             | Industry                        | Country     | Market Cap Size   |
|:---------|:---------------------------------|:--------------------------------|:------------|:------------------|
| ASML.AS  | ASML Holding N.V.                | Semiconductors & Chip Equipment | Netherlands | Mega Cap          |
| ASM.AS   | ASM International N.V.           | Semiconductors & Chip Equipment | Netherlands | Large Cap         |
| BESI.AS  | BE Semiconductor Industries N.V. | Semiconductors & Chip Equipment | Netherlands | Large Cap         |

---

## get_etf_list
List exchange-traded funds by what they invest in, their provider, exchange and currency.

An exchange-traded fund (ETF) is a fund that trades on an exchange like a stock and usually follows an index. The list holds over 30,000 listings of ETFs and other funds, each with the group it belongs to (such as equities or fixed income), the category within that group and the family, which is the provider that runs the fund.

Every filter takes one value or a list of values, and a fund has to match all filters. A fund appears once for every exchange it is listed on, and the listings of one fund share an ISIN.

**References:**

- source | Finance Database, [ETFs](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}

**Args:**

- <u>category_group (str &#124; list[str] &#124; None):</u> The group or groups, such as "Fixed Income".
Defaults to None, which keeps all.
- <u>category (str &#124; list[str] &#124; None):</u> The category or categories, such as "Developed Markets".
Defaults to None, which keeps all.
- <u>family (str &#124; list[str] &#124; None):</u> The provider or providers, such as "Vanguard Asset Management".
Defaults to None, which keeps all.
- <u>exchange (str &#124; list[str] &#124; None):</u> The exchange or exchanges, by Yahoo Finance's code ("AMS"),
market identifier code ("XAMS") or name ("Euronext Amsterdam", "NASDAQ"). Defaults to None,
which keeps all.
- <u>currency (str &#124; list[str] &#124; None):</u> The currency or currencies of the listing, such as "EUR".
Defaults to None, which keeps all.
- <u>description (str &#124; None):</u> Words that all have to be in the description or name, in any order,
such as "lithography". Defaults to None.
- <u>primary_only (bool):</u> Whether to keep only the primary listings of every fund, which can be
more than one when it trades on several large exchanges. Defaults to False.
- <u>include_delisted (bool):</u> Whether to include instruments that no longer trade, with a Delisted column
that marks them. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Name, Currency, Category Group, Category, Family, Exchange and ISIN by symbol.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

etf_list = discovery.get_etf_list(
    family="Vanguard Asset Management",
    exchange="Euronext Amsterdam",
)

etf_list[["Name", "Category"]].head(10)
```

Which returns:

| Symbol   | Name                                                                   | Category          |
|:---------|:-----------------------------------------------------------------------|:------------------|
| VUSA.AS  | Vanguard S&P 500 UCITS ETF                                             | Large Cap         |
| VWCG.AS  | Vanguard FTSE Developed Europe UCITS ETF EUR Accumulation              | Developed Markets |
| VWRL.AS  | Vanguard FTSE All-World UCITS ETF                                      | Developed Markets |
| VECP.AS  | Vanguard EUR Corporate Bond UCITS ETF                                  | Corporate Bonds   |
| VEUR.AS  | Vanguard FTSE Developed Europe UCITS ETF                               | Developed Markets |
| VETY.AS  | Vanguard EUR Eurozone Government Bond UCITS ETF                        | Government Bonds  |
| VWCE.AS  | Vanguard FTSE All-World UCITS ETF USD Accumulation                     | Developed Markets |
| VHYL.AS  | Vanguard FTSE All-World High Dividend Yield UCITS ETF USD Distributing | Developed Markets |
| VUTY.AS  | Vanguard USD Treasury Bond UCITS ETF                                   | Treasury Bonds    |
| VNRT.AS  | Vanguard FTSE North America UCITS ETF                                  | Developed Markets |

---

## get_index_list
List market indices by what they measure, their exchange and currency.

A market index follows the value of a group of securities, such as the 500 large companies of the S&P 500. The list holds over 80,000 indices of stocks, bonds, commodities and strategies. The well-known ones start with a caret, such as ^GSPC for the S&P 500 and ^AEX for the Dutch AEX.

Every filter takes one value or a list of values, and an index has to match all filters. An index itself cannot be bought: its level is a calculation, and a fund that follows it is found in the list of ETFs.

**References:**

- source | Finance Database, [indices](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}

**Args:**

- <u>category_group (str &#124; list[str] &#124; None):</u> The group or groups, such as "Equities".
Defaults to None, which keeps all.
- <u>category (str &#124; list[str] &#124; None):</u> The category or categories, such as "Large Cap".
Defaults to None, which keeps all.
- <u>exchange (str &#124; list[str] &#124; None):</u> The exchange or exchanges, by Yahoo Finance's code ("AMS"),
market identifier code ("XAMS") or name ("Euronext Amsterdam"). Defaults to None,
which keeps all.
- <u>currency (str &#124; list[str] &#124; None):</u> The currency or currencies of the listing, such as "EUR".
Defaults to None, which keeps all.
- <u>description (str &#124; None):</u> Words that all have to be in the description or name, in any order,
such as "lithography". Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Name, Currency, Category Group, Category and Exchange by symbol.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

index_list = discovery.get_index_list(
    category_group="Equities",
    exchange="AMS",
    description="AEX",
)

index_list.head(10)
```

Which returns:

| Symbol   | Name           | Currency   | Category Group   | Category   | Exchange   |
|:---------|:---------------|:-----------|:-----------------|:-----------|:-----------|
| AEXDI.AS | AEX DI         | EUR        | Equities         | Equities   | AMS        |
| AEXGR.AS | AEX GR         | EUR        | Equities         | Equities   | AMS        |
| AEXNR.AS | AEX NR         | EUR        | Equities         | Equities   | AMS        |
| AEEXT.AS | AEX EXT        | EUR        | Equities         | Equities   | AMS        |
| ^AEX     | AEX-INDEX      | EUR        | Equities         | Large Cap  | AMS        |
| AEXLV.AS | AEX LEVERAGE   | EUR        | Equities         | Trading    | AMS        |
| AEXSH.AS | AEX SHORT GR   | EUR        | Equities         | Trading    | AMS        |
| AEXXB.AS | AEX XBEAR GR   | EUR        | Equities         | Trading    | AMS        |
| AAX.AS   | AEX ALL-SHARE  | EUR        | Equities         | Equities   | AMS        |
| AEXEG.AS | AEX EQUAL W GR | EUR        | Equities         | Equities   | AMS        |

---

## get_crypto_list
List cryptocurrencies with the currency each is priced in.

A cryptocurrency is a digital asset recorded on a blockchain. The symbol is that of the cryptocurrency followed by the currency it is priced in, so BTC-USD is the price of one Bitcoin in US dollars and BTC-EUR the same in euros. The list holds over 6,000 of these pairs, and its order says nothing about their size.

**References:**

- source | Finance Database, [cryptocurrencies](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}

**Args:**

- <u>cryptocurrency (str &#124; list[str] &#124; None):</u> The cryptocurrency or cryptocurrencies by code, such as "BTC".
Defaults to None, which keeps all.
- <u>currency (str &#124; list[str] &#124; None):</u> The currency or currencies the price is in, such as "EUR".
Defaults to None, which keeps all.
- <u>description (str &#124; None):</u> Words that all have to be in the description or name, in any order,
such as "lithography". Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Name, Cryptocurrency and Currency by symbol.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

discovery.get_crypto_list(cryptocurrency=["BTC", "ETH"], currency=["USD", "EUR"])
```

Which returns:

| Symbol   | Name         | Cryptocurrency   | Currency   |
|:---------|:-------------|:-----------------|:-----------|
| BTC-EUR  | Bitcoin EUR  | BTC              | EUR        |
| BTC-USD  | Bitcoin USD  | BTC              | USD        |
| ETH-EUR  | Ethereum EUR | ETH              | EUR        |
| ETH-USD  | Ethereum USD | ETH              | USD        |

---

## get_forex_list
List currency pairs by the currency that is priced and the currency it is priced in.

A currency pair is the price of one unit of the base currency in the quote currency: EURUSD=X is the price of one euro in US dollars, and a rise means the euro became stronger. The list holds over 2,500 pairs.

**References:**

- source | Finance Database, [currencies](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}

**Args:**

- <u>base_currency (str &#124; list[str] &#124; None):</u> The currency or currencies that are priced, such as "EUR".
Defaults to None, which keeps all.
- <u>quote_currency (str &#124; list[str] &#124; None):</u> The currency or currencies the price is in, such as "USD".
Defaults to None, which keeps all.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Name, Base Currency and Quote Currency by symbol.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

discovery.get_forex_list(base_currency="EUR", quote_currency=["USD", "GBP", "JPY", "CHF"])
```

Which returns:

| Symbol   | Name    | Base Currency   | Quote Currency   |
|:---------|:--------|:----------------|:-----------------|
| EURCHF=X | EUR/CHF | EUR             | CHF              |
| EURGBP=X | EUR/GBP | EUR             | GBP              |
| EURJPY=X | EUR/JPY | EUR             | JPY              |
| EURUSD=X | EUR/USD | EUR             | USD              |

---

## get_commodity_list
List the commodity futures that have a daily price history, by category.

A commodity future is a contract to buy or sell a raw material, such as crude oil, gold or wheat, at a fixed price on a later date. Each symbol follows the contract that expires first and moves to the next one when it does, so a jump in the price on such a day is a change of contract and not a return.

The currency says what a price is in, where USX is US cents: a corn price of 450 is 4.50 US dollars per bushel.

**References:**

- source | Yahoo Finance, [Commodities](https://finance.yahoo.com/markets/commodities/){:target="_blank"}

**Args:**

- <u>category (str &#124; None):</u> The category to keep. Options are: "Energy", "Precious Metals", "Industrial
Metals", "Grains and Oilseeds", "Softs", "Livestock", "Dairy". Defaults to None, which keeps all.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Name, Category, Currency and Exchange by symbol.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

discovery.get_commodity_list(category="Energy")
```

Which returns:

| Symbol   | Name                    | Category   | Currency   | Exchange   |
|:---------|:------------------------|:-----------|:-----------|:-----------|
| CL=F     | Crude Oil (WTI)         | Energy     | USD        | NYMEX      |
| BZ=F     | Brent Crude Oil         | Energy     | USD        | NYMEX      |
| NG=F     | Natural Gas (Henry Hub) | Energy     | USD        | NYMEX      |
| QG=F     | E-mini Natural Gas      | Energy     | USD        | NYMEX      |
| TTF=F    | Natural Gas (Dutch TTF) | Energy     | EUR        | NYMEX      |
| RB=F     | Gasoline (RBOB)         | Energy     | USD        | NYMEX      |
| HO=F     | Heating Oil             | Energy     | USD        | NYMEX      |

---

## get_instrument_categories
Count the instruments per sector, industry, country, exchange or other category.

The counts show how the instruments of an asset class are divided, such as the number of stocks per sector, and at the same time which values the filters of the lists take. A selection narrows what is counted: the industries within one sector, or the sectors of one country.

Listings are counted rather than companies, so a company on ten exchanges counts ten times. Instruments without a value for the category are left out, also from the total the shares are based on.

The formula is as follows:

$$
\text{Share} = \frac{\text{Instruments}}{\sum \text{Instruments}}
$$

**References:**

- source | Finance Database, [all asset classes](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}

**Args:**

- <u>asset_class (str):</u> The asset class. Options are: "stocks", "etfs", "indices", "currencies",
"cryptocurrencies". Defaults to "stocks".
- <u>category (str &#124; None):</u> The category to count by. Options are: for stocks "sector",
"industry_group", "industry", "country", "market_cap_size", "exchange", "market", "currency"; for
ETFs "category_group", "category", "family", "exchange", "currency"; for indices
"category_group", "category", "exchange", "currency"; for currencies "base_currency",
"quote_currency"; for cryptocurrencies "cryptocurrency", "currency". Defaults to None, which
is the first one of the asset class.
- <u>sector (str &#124; list[str] &#124; None):</u> The sector or sectors of the stocks to count, such as "Energy".
Defaults to None, which keeps all.
- <u>country (str &#124; list[str] &#124; None):</u> The country or countries of the stocks to count, such as "Japan".
Defaults to None, which keeps all.
- <u>category_group (str &#124; list[str] &#124; None):</u> The group or groups of the ETFs or indices to count, such as
"Equities". Defaults to None, which keeps all.
- <u>primary_only (bool):</u> Whether to keep only the primary listings of every stock and ETF, which can be
more than one when it trades on several large exchanges. Defaults to False.
- <u>include_delisted (bool):</u> Whether to include instruments that no longer trade. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The number of Instruments and their Share by value, the most first.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

discovery.get_instrument_categories("stocks", "industry_group", country="Netherlands")
```

Which returns:

| Industry Group                     |   Instruments |      Share |
|:-----------------------------------|--------------:|-----------:|
| Industrial Goods                   |            78 | 0.102497   |
| Basic Materials                    |            64 | 0.0840999  |
| Semiconductors                     |            63 | 0.0827858  |
| Pharma, Biotech & Life Sciences    |            60 | 0.0788436  |
| Investing, Lending & Payments      |            52 | 0.0683311  |
| Business Services                  |            43 | 0.0565046  |
| Banking                            |            41 | 0.0538765  |
| Food, Drinks & Tobacco             |            41 | 0.0538765  |
| Media, Entertainment & Internet    |            32 | 0.0420499  |
| Energy Production & Services       |            31 | 0.0407359  |
| Software & IT Services             |            30 | 0.0394218  |
| Health Care Equipment & Providers  |            28 | 0.0367937  |
| Insurance                          |            28 | 0.0367937  |
| Staples Retail                     |            28 | 0.0367937  |
| Transport & Logistics              |            23 | 0.0302234  |
| Automotive                         |            20 | 0.0262812  |
| Leisure & Consumer Services        |            18 | 0.0236531  |
| REITs                              |            18 | 0.0236531  |
| Telecommunications                 |            16 | 0.021025   |
| Real Estate Development & Services |            12 | 0.0157687  |
| Utilities                          |            12 | 0.0157687  |
| Retail                             |            10 | 0.0131406  |
| Hardware & Electronics             |             9 | 0.0118265  |
| Consumer Goods & Apparel           |             4 | 0.00525624 |

---

## get_instrument_profile
Show what an instrument is: its description, classification, listing and identifiers.

The profile brings together everything known about a stock, ETF, index, currency or cryptocurrency that does not change by the day. For a company that is its business, sector, industry, country, city, website, size and exchange, and the identifiers other systems use for it: the ISIN, CUSIP, FIGI, LEI and the SEC's CIK number.

Instruments of different asset classes can be compared side by side, where a field that one of them does not have is empty.

**References:**

- source | Finance Database, [all asset classes](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}

**Args:**

- <u>symbols (str &#124; list[str]):</u> The symbol or symbols, such as "ASML.AS" or ["ASML.AS", "BTC-USD"].
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The fields as rows, with a column per symbol.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

profile = discovery.get_instrument_profile(["ASML.AS", "VUSA.AS"])

profile.drop("Summary")
```

Which returns:

|                  | ASML.AS                         | VUSA.AS                    |
|:-----------------|:--------------------------------|:---------------------------|
| Asset Class      | stocks                          | etfs                       |
| Name             | ASML Holding N.V.               | Vanguard S&P 500 UCITS ETF |
| Currency         | EUR                             | EUR                        |
| Sector           | Information Technology          |                            |
| Industry Group   | Semiconductors                  |                            |
| Industry         | Semiconductors & Chip Equipment |                            |
| Exchange         | AMS                             | AMS                        |
| MIC              | XAMS                            | XAMS                       |
| Market           | Euronext Amsterdam              |                            |
| Country          | Netherlands                     |                            |
| City             | Veldhoven                       |                            |
| Zip Code         | 5504 DR                         |                            |
| Website          | http://www.asml.com             |                            |
| Market Cap Size  | Mega Cap                        |                            |
| ISIN             | NL0010273215                    | IE00B3XXRP09               |
| FIGI             | BBG000C1HT47                    |                            |
| Composite FIGI   | BBG000C1HSN8                    |                            |
| Share Class FIGI | BBG001S7Q066                    |                            |
| CIK              | 0000937966                      |                            |
| LEI              | 724500Y6DUVHQD6OXN27            |                            |
| Delisted         | False                           | False                      |
| Primary Listing  | True                            | True                       |
| Listings         | 19                              | 10                         |
| Category Group   |                                 | Equities                   |
| Category         |                                 | Large Cap                  |
| Family           |                                 | Vanguard Asset Management  |

---

## get_listings
List every exchange a stock or ETF trades on, with the symbol and currency of each listing.

One security can trade in several places at once: ASML in Amsterdam in euros, on NASDAQ in US dollars and on a number of German exchanges. All are the same share, so after conversion their prices are close to each other, while the volume and the trading hours differ. This is the place to find the listing in your own currency, or the home listing of a symbol.

Two listings belong together when they share an ISIN, which identifies a security, or a share class FIGI, which identifies a share class across countries. Depositary receipts have an ISIN of their own, so they are usually not among the listings of the share they stand for.

**References:**

- source | Finance Database, [equities and ETFs](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}

**Args:**

- <u>symbol (str):</u> One of the listings, such as "ASML.AS".
- <u>include_delisted (bool):</u> Whether to include listings that no longer trade. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Name, Currency, Exchange, Market, ISIN and Share Class FIGI by symbol, the listing
asked for first.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

discovery.get_listings("ASML.AS", show_columns=["Currency", "Exchange", "Market"])
```

Which returns:

| Symbol   | Currency   | Exchange   | Market                    |
|:---------|:-----------|:-----------|:--------------------------|
| ASML.AS  | EUR        | AMS        | Euronext Amsterdam        |
| ASML     | USD        | NMS        | NASDAQ Global Select      |
| ASMLF    | USD        | PNK        | OTC Markets               |
| ASME.F   | EUR        | FRA        | Frankfurt Stock Exchange  |
| ASME.BE  | EUR        | BER        | Berlin Stock Exchange     |
| ASME.DE  | EUR        | GER        | XETRA                     |
| ASME.DU  | EUR        | DUS        | Dusseldorf Stock Exchange |
| ASME.HM  | EUR        | HAM        | Hamburg Stock Exchange    |
| ASME.MU  | EUR        | MUN        | Munich Stock Exchange     |
| ASME.SG  | EUR        | STU        | Stuttgart Stock Exchange  |
| ASME.TI  | EUR        | TLO        | EuroTLX                   |
| ASML.VI  | EUR        | VIE        | Vienna Stock Exchange     |
| ASML.WA  | PLN        | WSE        | Warsaw Stock Exchange     |
| 1ASML.MI | EUR        | MIL        | Borsa Italiana            |
| ASMLN.MX | MXN        | MEX        | Mexico Stock Exchange     |

---

## get_similar_stocks
Find the peers of a company: those in the same industry and closest to it in size.

Peers are the companies to compare a valuation or a margin with, as they are in the same business. Companies of the same size class come first, then those one class larger or smaller, and so on. Among companies of an equal size those of the same country lead. Every company appears once, whatever the number of its listings and depositary receipts.

The industry comes from a classification with 75 industries, which is broad: the semiconductor industry holds chip designers as well as the makers of the machines, so a selection by hand of the result can be better.

**References:**

- source | Finance Database, [equities](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}

**Args:**

- <u>symbol (str):</u> One of the listings of the company, such as "ASML.AS".
- <u>same_country (bool):</u> Whether to keep only companies of the same country. Defaults to False.
- <u>limit (int):</u> The most companies to return. Defaults to 10.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Name, Currency, Sector, Industry Group, Industry, Country, Exchange, Market,
Market Cap Size and ISIN by symbol.

**As an example:**

```python
from financetoolkit import Discovery

discovery = Discovery()

peers = discovery.get_similar_stocks("ASML.AS")

peers[["Name", "Country", "Market Cap Size"]]
```

Which returns:

| Symbol    | Name                                               | Country       | Market Cap Size   |
|:----------|:---------------------------------------------------|:--------------|:------------------|
| INTC      | Intel Corporation                                  | United States | Mega Cap          |
| NVDA      | NVIDIA Corporation                                 | United States | Mega Cap          |
| AMD       | Advanced Micro Devices, Inc.                       | United States | Mega Cap          |
| LRCX      | Lam Research Corporation                           | United States | Mega Cap          |
| TXN       | Texas Instruments Incorporated                     | United States | Mega Cap          |
| AMAT      | Applied Materials, Inc.                            | United States | Mega Cap          |
| AVGO      | Broadcom Inc.                                      | United States | Mega Cap          |
| MU        | Micron Technology, Inc.                            | United States | Mega Cap          |
| 2330.TW   | Taiwan Semiconductor Manufacturing Company Limited | Taiwan        | Mega Cap          |
| 000660.KS | SK hynix Inc.                                      | South Korea   | Mega Cap          |

---


---
title: ETF
seo_title: "ETF Analysis in Python | Finance Toolkit"
seo_title_suffix: false
excerpt: The ETF module analyzes exchange-traded funds, from their holdings, sector and country weightings to their tracking, concentration, overlap, valuation and liquidity.
description: "Analyze ETFs in Python: holdings, sector and country weights, tracking error, concentration, overlap, valuation and liquidity with the Finance Toolkit."
author_profile: false
permalink: /projects/financetoolkit/docs/etf
classes: wide-sidebar
layout: single
sidebar:
    nav: "financetoolkit-docs-etf"
---

The ETF module analyzes exchange-traded funds: their holdings, sector and country weightings, tracking against what they follow, concentration, the overlap between funds, valuation and liquidity.

Use it in Claude, ChatGPT or another AI assistant through the [Finance Toolkit MCP](/projects/financetoolkit/mcp), or install the Python package:

```python
pip install financetoolkit -U
```

{% include docs-search.html %}

{% include financetoolkit-getting-started/etf.md %}

## get_holdings
Get the holdings of every fund: each asset it holds with the number of shares, the market value and the weight in the fund (as a decimal).

A fund's holdings are the assets it owns, each with the number of shares, the market value and its weight in the fund (as a decimal). They show what the fund is actually exposed to and how concentrated it is; get_concentration and get_overlap summarize the weights.

Financial Modeling Prep publishes the latest holdings of ETFs and other funds, whatever the Toolkit's dates. The date it updated them is not the date of the positions: those can be weeks older, and differ between funds updated on the same day. Tickers that are not an ETF or fund have no holdings and return no data; they are not removed from the Toolkit instance.

Every line of a fund is kept, also the lines that are not a security: cash, collateral, pending dividends, margin, futures with an expiry, the contra lines that offset a future or stand in for a contingent value right, and cash sweep funds (such as "US DOLLAR", "CASH & EQUIVALENTS", "CME E-Mini NASDAQ 100 Index Future 12/18/2026" or "MKTLIQ 12/31/2049"). They are recognized by their name and CUSIP with narrow rules, so "Dollar General Corp", "Future plc" and "Cash America International" stay securities; get_concentration measures the securities only.

Every fund lists its holdings largest first, with the cumulative weight: the running sum of the weights from the fund's largest holding down to each one. The weight of the smallest holdings follows from it: the n smallest weigh the fund's total weight (the cumulative weight of its smallest holding, about 1) minus the cumulative weight of the holding just above them. That says, for example, how many of the smallest holdings weigh as much as the largest one.

The formula is as follows, with the N lines of a fund ranked from the largest (1) to the smallest (N) and Smallest $$\text{Weight}_{n}$$ the weight of the n smallest:

$$
\text{Cumulative Weight}_{i} = \sum_{j=1}^{i} \text{Weight}_{j}
$$

$$
\text{Smallest Weight}_{n} = \text{Total Weight} - \text{Cumulative Weight}_{N-n}
$$

**Also known as:** fund holdings, ETF constituents, fund portfolio.

**References:**

- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)

**Args:**

- <u>overwrite (bool, optional):</u> Whether to retrieve the holdings again. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>limit (int &#124; None, optional):</u> The number of largest holdings (by weight) to keep per
fund, e.g. 10 for the top 10, or of the smallest for a negative number, e.g.
-10. Defaults to None, which keeps every holding. The holdings carry no sector or
country; get_sector_weightings and get_country_weightings break the fund down by
those.
- <u>merge_share_classes (bool, optional):</u> Whether to merge the share classes of one issuer
(e.g. GOOGL and GOOG) into one holding, by the issuer code of their - <u>CUSIP (its first
six characters):</u> the Weight, Shares and Market Value are summed under the label,
Name, ISIN and CUSIP of the issuer's first holding in the fund. Holdings without a
CUSIP stay as they are, and a fund without any CUSIP is not merged (with a logged
warning). The limit then applies to the merged holdings. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the shares, weights
and market values to. Defaults to None, which uses the rounding of the Toolkit.
The smallest holdings of a broad fund weigh less than 0.0001, so they need a
higher rounding (e.g. 8) to keep a weight above zero.

**Returns:**

pd.DataFrame &#124; None: The holdings per fund, indexed by asset (only by asset for a
single fund), with the Name, ISIN, CUSIP, Shares, Weight, Cumulative Weight, Market
Value and Updated At where the source has them, and Security. None without an API
key.

**Notes:**

- "Updated At" is the date Financial Modeling Prep updated the holdings, not the date of the positions. A
holding without a symbol (a bond, cash, a future) is labelled by its ISIN or, without one, its name.
- Security is False for the lines that are not a security.
- With merge_share_classes, a merged issuer moves to the place of its combined weight. Cumulative Weight
runs over all of the fund's lines and before the limit, so it stays the same for a negative limit (the
smallest holdings).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "VTI"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.etf.get_holdings(show_columns=["Name", "Weight", "Cumulative Weight", "Security"]).loc["QQQ"].head()
```

Which returns:

| Asset   | Name           |   Weight |   Cumulative Weight | Security   |
|:--------|:---------------|---------:|--------------------:|:-----------|
| AAPL    | Apple Inc      |   0.0918 |              0.0918 | True       |
| MSFT    | Microsoft Corp |   0.0644 |              0.1562 | True       |
| NVDA    | NVIDIA Corp    |   0.0637 |              0.2199 | True       |
| AMZN    | Amazon.com Inc |   0.0467 |              0.2666 | True       |
| TSLA    | Tesla Inc      |   0.0353 |              0.3019 | True       |

---

## get_holders
Get the ETFs and funds that hold each ticker: the shares and market value each holds and how much of it the ticker makes up, the most shares first.

The holders of a ticker are the ETFs and funds that own it, the reverse of a fund's holdings (get_holdings): each with the shares and market value it holds and how much of the fund the ticker makes up, the most shares first. They show how much of a company is held through index and other exchange traded funds, and so how much of its trading follows their flows rather than news about the company itself: stocks held more by ETFs are more volatile (Ben-David, Franzoni and Moussawi, 2018, "Do ETFs Increase Volatility?").

The holders are those of the latest holdings Financial Modeling Prep publishes, whatever the Toolkit's dates. The tickers are the holdings here (companies, or funds held by other funds), not the funds: a ticker that no ETF or fund holds returns no data, which is logged. They are not removed from the Toolkit instance.

**Also known as:** ETF holders, ETF exposure, ETF ownership, which ETFs hold a stock, reverse ETF lookup.

**References:**

- paper | Ben-David, I., Franzoni, F. and Moussawi, R. (2018). "Do ETFs Increase Volatility?" The Journal of Finance, 73(6), 2471-2535.
- source | FinancialModelingPrep, [ETF Asset Exposure](https://site.financialmodelingprep.com/developer/docs/stable/etf-asset-exposure){:target="_blank"} (etf/asset-exposure)

**Args:**

- <u>overwrite (bool, optional):</u> Whether to retrieve the holders again. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the shares, weights and market values
to. Defaults to None, which uses the rounding of the Toolkit.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame &#124; None: The holders per ticker, indexed by fund with the most Shares first (only by fund for
a single ticker), with the Shares the fund holds, the Weight of the ticker in the fund (a decimal) and
the Market Value of the position in the fund's own currency. None without an API key.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2026-01-01",
    end_date="2026-11-30",
)

toolkit.etf.get_holders().head()
```

Which returns:

| Fund      |      Shares |   Weight |   Market Value |
|:----------|------------:|---------:|---------------:|
| 189400.KS | 5.05495e+13 |   0.0503 |    3.71057e+08 |
| VOO       | 3.87821e+08 |   0.0769 |    1.33655e+11 |
| VFINX     | 3.87821e+08 |   0.0769 |    1.33655e+11 |
| VFIAX     | 3.87821e+08 |   0.0769 |    1.33655e+11 |
| VFFSX     | 3.87821e+08 |   0.0769 |    1.33655e+11 |

---

## get_information
Get everything Financial Modeling Prep publishes about every fund.

Fund information is the set of key facts Financial Modeling Prep publishes about an ETF or fund: its name, identifiers, issuer, asset class, domicile, inception date, expense ratio (as a decimal), assets under management, net asset value, number of holdings, description and website. The expense ratio in particular determines how much of the return is lost to costs every year. The fund profile (get_profile) adds the latest price, the premium or discount to the net asset value and the dollar volume to the key figures.

Tickers that are not an ETF or fund return no data. They are not removed from the Toolkit instance.

**Also known as:** fund profile, ETF profile, fund information.

**References:**

- source | FinancialModelingPrep, [ETF & Mutual Fund Information](https://site.financialmodelingprep.com/developer/docs/stable/information){:target="_blank"} (etf/info)

**Args:**

- <u>overwrite (bool, optional):</u> Whether to retrieve the information again. Defaults to
False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame &#124; None: The information (rows) per fund (columns). None without an API
key.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "VTI"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.etf.get_information().drop(["Description", "Website"])
```

Which returns:

|                         | QQQ                         | VTI                                         |
|:------------------------|:----------------------------|:--------------------------------------------|
| Name                    | Invesco QQQ Trust, Series 1 | Vanguard Morningstar Total Stock Market ETF |
| ISIN                    | US46090E1038                | US9229087690                                |
| CUSIP                   | 46090E103                   | 922908769                                   |
| Asset Class             | Equity                      | Large Cap Equity                            |
| Domicile                | US                          | US                                          |
| ETF Company             | Invesco                     | Vanguard                                    |
| Inception Date          | 1999-03-10                  | 2001-05-24                                  |
| Expense Ratio           | 0.0018                      | 0.0003                                      |
| Assets Under Management | 508484484641                | 2300000000000                               |
| Average Volume          | 39278732                    | 3259438                                     |
| NAV                     | 759.5                       | 381.13                                      |
| NAV Currency            | USD                         | USD                                         |
| Holdings Count          | 102                         | 3598                                        |
| Actively Trading        | True                        | True                                        |
| Updated At              | 2026-10-08T01:48:10.006Z    | 2026-10-08T02:22:30.046Z                    |

---

## get_country_weightings
Get how every fund is allocated across countries, as decimals, the largest weights of the first fund first.

A fund's country weightings show how its assets are spread across countries, as decimals, and with that the currency and political risk the fund carries. Financial Modeling Prep publishes them.

Tickers that are not an ETF or fund return no data, which is logged. They are not removed from the Toolkit instance.

**Also known as:** country allocation, geographic exposure, country exposure.

**References:**

- source | FinancialModelingPrep, [ETF & Fund Country Allocation](https://site.financialmodelingprep.com/developer/docs/stable/country-weighting){:target="_blank"} (etf/country-weightings)

**Args:**

- <u>overwrite (bool, optional):</u> Whether to retrieve the weightings again. Defaults to
False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame &#124; None: The weight per country (rows) and fund (columns). None without
an API key.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "VTI"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.etf.get_country_weightings().head()
```

Which returns:

| Country        |    QQQ |    VTI |
|:---------------|-------:|-------:|
| United States  | 0.9445 | 0.9733 |
| United Kingdom | 0.0164 | 0.0048 |
| Netherlands    | 0.0135 | 0.0003 |
| Canada         | 0.0096 | 0.0007 |
| Singapore      | 0.0074 | 0.0025 |

---

## get_sector_weightings
Get how every fund is allocated across sectors, as decimals, the largest weights of the first fund first.

A fund's sector weightings show how its assets are spread across sectors, as decimals, as Financial Modeling Prep publishes them. They show whether a fund that looks broad is in fact concentrated in a few sectors.

Tickers that are not an ETF or fund return no data, which is logged. They are not removed from the Toolkit instance.

**Also known as:** sector allocation, sector exposure, sector breakdown.

**References:**

- source | FinancialModelingPrep, [ETF Sector Weighting](https://site.financialmodelingprep.com/developer/docs/stable/sector-weighting){:target="_blank"} (etf/sector-weightings)

**Args:**

- <u>overwrite (bool, optional):</u> Whether to retrieve the weightings again. Defaults to
False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame &#124; None: The weight per sector (rows) and fund (columns). None without an
API key.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QQQ", "VTI"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.etf.get_sector_weightings()
```

Which returns:

| Sector                 |      QQQ |      VTI |
|:-----------------------|---------:|---------:|
| Technology             | 0.603104 | 0.365041 |
| Communication Services | 0.117791 | 0.086689 |
| Consumer Cyclical      | 0.098732 | 0.089865 |
| Consumer Defensive     | 0.057355 | 0.042514 |
| Industrials            | 0.055378 | 0.088185 |
| Healthcare             | 0.036579 | 0.099808 |
| Utilities              | 0.010639 | 0.019731 |
| Basic Materials        | 0.009198 | 0.022242 |
| Cash & Others          | 0.004737 | 0.001929 |
| Energy                 | 0.004538 | 0.037377 |
| Financial Services     | 0.001949 | 0.123878 |
| Real Estate            | 0        | 0.022741 |

---

## get_profile
Get the profile of every fund: who issues it, what it holds, what it costs and how large it is.

A fund's profile brings together who issues it, what it holds, what it costs and how large it is: its name, issuer, asset class, domicile, inception date, expense ratio, assets under management, net asset value (NAV), latest price and the premium or discount of that price to the NAV, the number of holdings and the average daily volume and dollar volume (in US dollars).

The expense ratio is what holding the fund costs every year. A premium means buying the fund costs more than its holdings are worth, and a discount that it costs less.

The NAV is the latest Financial Modeling Prep publishes, struck at a New York close (the last 16:00 close before its update), so the premium compares the close on that date with the NAV (SEC Rule 6c-11), not the latest price. A NAV days older than the close mostly shows how the market moved since, not what the fund trades at.

**Also known as:** ETF profile, expense ratio, assets under management, premium discount.

**References:**

- source | FinancialModelingPrep, [ETF & Mutual Fund Information](https://site.financialmodelingprep.com/developer/docs/stable/information){:target="_blank"} (etf/info)
- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | FinancialModelingPrep, [Dividend Adjusted Price Chart](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-dividend-adjusted){:target="_blank"} (historical-price-eod/dividend-adjusted)
- source | FinancialModelingPrep, [Dividends Company](https://site.financialmodelingprep.com/developer/docs/stable/dividends-company){:target="_blank"} (dividends)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>stale_nav (bool, optional):</u> Whether to give the premium for a NAV that is not
current, comparing it with the nearest close available. Defaults to False,
which leaves the premium empty without a close within three days before the
NAV Date.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The profile fields (rows) per fund (columns).

**Notes:**

- The dollar volume of a fund listed in another currency is converted at the exchange rate of every day.
- NAV Date is the New York close the NAV was struck at. The premium is empty without a close within three
days before the NAV Date (an end date in the past), when the NAV is in another currency than the listing
(a close in pence, GBp or GBX, is compared in pounds) and, with a logged warning, when it exceeds 50%
either way, which is a data error rather than a price.
- Including a stale NAV, the premium is given however old the NAV is: it compares the NAV with the last
close on or before the NAV Date, or with the latest close when the prices end before the NAV Date or the
NAV has no date.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["VOO", "QQQ", "AGG"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-10-01",
)

toolkit.etf.get_profile()
```

Which returns:

|                         | VOO                  | QQQ                         | AGG                                  |
|:------------------------|:---------------------|:----------------------------|:-------------------------------------|
| Name                    | Vanguard S&P 500 ETF | Invesco QQQ Trust, Series 1 | iShares Core U.S. Aggregate Bond ETF |
| ETF Company             | Vanguard             | Invesco                     | IShares                              |
| Asset Class             | Large Cap Equity     | Equity                      | Fixed Income                         |
| Domicile                | US                   | US                          | US                                   |
| Inception Date          | 2010-09-07           | 1999-03-10                  | 2003-09-22                           |
| Expense Ratio           | 0.0003               | 0.0018                      | 0.0003                               |
| Assets Under Management | 1700000000000        | 475210352597                | 139388224538                         |
| NAV                     | 698.45               | 704.38                      | 96.07                                |
| NAV Date                | 2026-10-23           | 2026-10-23                  | 2026-10-23                           |
| Price                   | 698.58               | 704.4                       | 95.96                                |
| Premium/Discount        | 0.0002               | 0.0                         | -0.0011                              |
| Holdings Count          | 505                  | 102                         | 13445                                |
| Average Volume          | 8676842.9444         | 49390737.9087               | 9471894.381                          |
| Average Dollar Volume   | 5668940453.2057      | 32197925675.0503            | 933890010.5428                       |

---

## get_tracking
Measure how closely every fund tracks the Benchmark of the Toolkit, which for an index fund should be the index it follows.

Tracking is how closely a fund returns what its benchmark returns, ideally the index the fund follows, as an index fund aims to return what its index returns. Two measures are used:

- Tracking Difference: the annualized return of the fund minus that of the benchmark over the period, as issuers report it. The expense ratio comes out of the fund's return, so an index fund that replicates its index exactly trails it by that much; securities lending income narrows the gap, trading costs widen it.

- Tracking Error: the annualized volatility of the per-period return difference, how far the fund strays from the index from period to period.

Next to these come the correlation, beta and R squared of the fund's returns with the benchmark's. The tracking difference can also be given per calendar year, the return of the fund minus that of the benchmark in each year.

The daily closes of two funds can differ by the timing of their last trade, which adds noise to a daily tracking error; a tracking error from monthly returns avoids most of it.

A fund listed in another currency than the benchmark (a London listing of an S&P 500 fund in pounds against SPY in dollars) is compared with the benchmark converted into the fund's currency at the exchange rate of each date, as the fund's own returns include the move of that currency. The fund and the benchmark still close at different hours, which adds noise to the daily measures; monthly returns are less affected.

**Also known as:** tracking difference, tracking error, index tracking.

**References:**

- paper | Roll, R. (1992). "A Mean/Variance Analysis of Tracking Error." The Journal of Portfolio Management, 18(4), 13-22.
- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | FinancialModelingPrep, [Dividend Adjusted Price Chart](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-dividend-adjusted){:target="_blank"} (historical-price-eod/dividend-adjusted)
- source | FinancialModelingPrep, [Dividends Company](https://site.financialmodelingprep.com/developer/docs/stable/dividends-company){:target="_blank"} (dividends)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>period (str, optional):</u> The return frequency. Options are: "daily" (daily returns), "weekly"
(weekly returns), "monthly" (monthly returns), "quarterly" (quarterly returns), "yearly" (yearly
returns). Defaults to "daily".
- <u>yearly (bool, optional):</u> Whether to return the tracking difference per year.
Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The tracking measures (rows) per fund (columns), or the tracking
difference per year (rows).

**Notes:**

- Set benchmark_ticker to a total return index or to another fund of the same index.
- Each fund is compared with the Benchmark on the dates both have a close, so a fund whose prices stop
within a year (after a ticker change, for example) is measured up to its last close.
- Without an exchange rate the prices are compared as they are, with a logged warning.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["VOO", "IVV", "SPYM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    benchmark_ticker="SPY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

toolkit.etf.get_tracking(period="monthly")
```

Which returns:

|                     |    VOO |    IVV |   SPYM |
|:--------------------|-------:|-------:|-------:|
| Tracking Difference | 0.0008 | 0.0007 | 0.0006 |
| Tracking Error      | 0.0011 | 0.0018 | 0.0017 |
| Correlation         | 1      | 0.9999 | 0.9999 |
| Beta                | 0.9994 | 1.0014 | 0.9996 |
| R Squared           | 0.9999 | 0.9999 | 0.9999 |

---

## get_concentration
Measure how concentrated every fund is in its largest holdings.

A fund's concentration is how much of it sits in its largest holdings: a fund of 500 holdings whose ten largest make up a third of it behaves like a fund of far fewer stocks. It is measured by the number of holdings, the largest holding and its weight, the weight of the ten largest (shares of the fund) and the Herfindahl-Hirschman index, the sum of the squared weights. One over that index is the effective number of holdings: how many equally weighted holdings would give the same concentration.

The measures cover the fund's securities only: cash, collateral, pending dividends, margin, futures, contra lines and cash sweep funds (the lines get_holdings marks as not a Security) are left out, so they neither count as holdings nor carry weight. Their signed total is the cash and derivatives weight, so nothing is hidden: a future and the contra line that offsets it add up to about zero.

The holdings are the latest Financial Modeling Prep publishes, whatever the Toolkit's dates; the date Financial Modeling Prep updated them (see get_holdings) can be weeks after the positions.

The formula for the Herfindahl-Hirschman index is as follows, with $$w_{i}$$ the weight of each of the N holdings, scaled to sum to one so that cash and holdings without a weight do not dilute it:

$$
\text{Herfindahl Hirschman Index} = \sum_{i=1}^{N} \left(\frac{w_{i}}{\sum_{j=1}^{N} w_{j}}\right)^{2}
$$

$$
\text{Effective Number of Holdings} = \frac{1}{\text{Herfindahl Hirschman Index}}
$$

**Also known as:** fund concentration, top 10 weight, Herfindahl index, effective number of holdings.

**References:**

- paper | Hirschman, A.O. (1964). "The Paternity of an Index." The American Economic Review, 54(5), 761.
- paper | Laakso, M. and Taagepera, R. (1979). "'Effective' Number of Parties: A Measure with Application to West Europe." Comparative Political Studies, 12(1), 3-27.
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)

**Args:**

- <u>merge_share_classes (bool, optional):</u> Whether to merge the share classes of one issuer
(e.g. GOOGL and GOOG) into one holding before measuring, by the issuer code of their
CUSIP (its first six characters), so the measures describe the fund's issuers rather
than its securities. Holdings without a CUSIP stay as they are, and a fund without
any CUSIP is not merged (with a logged warning). Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Number of Holdings, Largest Holding, Largest Weight, Top 10 Weight,
Herfindahl-Hirschman Index, Effective Number of Holdings and Cash and Derivatives
Weight (rows) per fund (columns).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["VOO", "QQQ", "RSP"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.etf.get_concentration()
```

Which returns:

|                              | VOO     | QQQ     | RSP      |
|:-----------------------------|:--------|:--------|:---------|
| Number of Holdings           | 514.0   | 101.0   | 504.0    |
| Largest Holding              | AAPL    | AAPL    | MRNA     |
| Largest Weight               | 0.0769  | 0.0918  | 0.0032   |
| Top 10 Weight                | 0.3725  | 0.4593  | 0.0269   |
| Herfindahl-Hirschman Index   | 0.0217  | 0.0313  | 0.002    |
| Effective Number of Holdings | 46.0154 | 31.9602 | 488.5411 |
| Cash and Derivatives Weight  | 0.0006  | 0.0024  | 0.0014   |

---

## get_overlap
Measure how much the funds hold of the same: for every pair of funds the sum, over the holdings they share, of the smaller of the two weights.

The overlap of two funds is how much of them is the same: the sum, over the holdings they share, of the smaller of the two weights. An overlap of 0.8 means 80% of the two portfolios is the same, so holding both adds little diversification. One minus the overlap equals the active share (see get_active_share, which scales the weights) only for funds whose listed weights each add up to one.

The weights are taken as listed, not scaled to add up to one, so the overlap of a fund whose list of holdings is incomplete is at most the weight that list covers, also with itself on the diagonal (1 for a complete list).

The holdings are the latest Financial Modeling Prep publishes, whatever the Toolkit's dates. The date Financial Modeling Prep updated them (see get_holdings) can be weeks after the positions, which can be of different dates per fund, so two funds can be compared on positions some weeks apart.

**Also known as:** ETF overlap, portfolio overlap, holdings overlap.

**References:**

- paper | Cremers, K.J.M., & Petajisto, A. (2009). "How Active Is Your Fund Manager? A New Measure That Predicts Performance." Review of Financial Studies, 22(9), 3329-3365.
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The overlap of every pair of funds, as decimals.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["VOO", "QQQ", "VTI", "SCHD"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.etf.get_overlap()
```

Which returns:

|      |    VOO |    QQQ |    VTI |   SCHD |
|:-----|-------:|-------:|-------:|-------:|
| VOO  | 1      | 0.5186 | 0.8894 | 0.0845 |
| QQQ  | 0.5186 | 1      | 0.4717 | 0.0557 |
| VTI  | 0.8894 | 0.4717 | 1      | 0.0784 |
| SCHD | 0.0845 | 0.0557 | 0.0784 | 1      |

---

## get_active_share
Measure how much each fund's holdings differ from every other fund's: half the sum, over all holdings of either fund, of the absolute difference between their weights.

The active share of a fund, introduced by Cremers and Petajisto (2009), is how much its holdings differ from those of another portfolio: half the sum, over all holdings of either, of the absolute difference between their weights. Against an index fund it shows how far a fund departs from the index: an active share of 0.2 means 20% of the portfolio differs and 80% is the index. Cremers and Petajisto call funds below about 0.6 closet indexers.

The formula for the active share is as follows, over the N holdings of either fund:

$$
\text{Active Share} = \frac{1}{2} \cdot \sum_{i=1}^{N} \left\lvert \text{Weight Fund}_{i} - \text{Weight Other Fund}_{i}\right\rvert
$$

**Also known as:** active share, portfolio difference, deviation from the benchmark.

**References:**

- paper | Cremers, K.J.M., & Petajisto, A. (2009). "How Active Is Your Fund Manager? A New Measure That Predicts Performance." Review of Financial Studies, 22(9), 3329-3365.

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The active share of every fund (rows) against every other fund
(columns), as decimals.

**Notes:**

- The holdings are today's holdings from Financial Modeling Prep. Each fund's weights
are scaled to add up to one, so a fund whose list stops at its largest holdings is
compared by the proportions of those holdings.
- Holdings are matched by symbol, or by ISIN or name when they have none. A company
that two funds hold through different share classes or listings counts as two
holdings.
- For two funds that each hold all of their weight, the active share equals one minus
their overlap (see get_overlap).

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["VOO", "QQQ", "SCHD", "MGK"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.etf.get_active_share()
```

Which returns:

|      |    VOO |    QQQ |   SCHD |    MGK |
|:-----|-------:|-------:|-------:|-------:|
| VOO  | 0      | 0.4508 | 0.9238 | 0.4784 |
| QQQ  | 0.4508 | 0      | 0.945  | 0.3822 |
| SCHD | 0.9238 | 0.945  | 0      | 1      |
| MGK  | 0.4784 | 0.3822 | 1      | 0      |

---

## get_look_through_valuation
Value every fund through its holdings, as the weighted valuation ratios of the companies it holds.

A look-through valuation values a fund through the companies it holds: the price-to-earnings, price-to-book, price-to-sales and price-to-free-cash-flow ratio, the dividend yield and the net profit margin of its largest holdings, weighted by their weight in the fund. The multiples are weighted harmonic means, the multiple of the fund as a whole, so one holding with a very high multiple does not dominate. When the holdings' earnings (or book value, sales or free cash flow) add up to a loss or to about zero, the fund has no meaningful multiple.

The ratios are the trailing twelve month ratios Financial Modeling Prep calculates for every holding. The coverage says how much of the fund the valuation rests on: the share of the fund's weight held in holdings with a usable, non-zero price-to-earnings ratio (or, without price-to-earnings ratios, the first other multiple there is).

**Also known as:** look-through valuation, fund P/E, weighted average P/E, portfolio valuation.

**References:**

- paper | Baker, M. and Ruback, R.S. (1999). "Estimating Industry Multiples." Working paper, Harvard University.
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)
- source | FinancialModelingPrep, [Financial Ratios TTM](https://site.financialmodelingprep.com/developer/docs/stable/metrics-ratios-ttm){:target="_blank"} (ratios-ttm)

**Args:**

- <u>holdings (int, optional):</u> The number of largest holdings to value per fund.
Defaults to 25.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The valuation measures and the coverage (rows) per fund (columns).

**Notes:**

- A fund without a meaningful multiple has NaN, with a logged warning.
- More holdings raise the coverage at the cost of more requests.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["VOO", "QQQ", "SCHD"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.etf.get_look_through_valuation()
```

Which returns:

|                         |     VOO |     QQQ |    SCHD |
|:------------------------|--------:|--------:|--------:|
| Price-to-Earnings       | 26.616  | 31.6436 | 20.7484 |
| Price-to-Book           |  8.3525 | 10.2411 |  4.7307 |
| Price-to-Sales          |  7.5579 |  7.0579 |  2.2584 |
| Price-to-Free-Cash-Flow | 59.957  | 53.445  | 17.0266 |
| Dividend Yield          |  0.0047 |  0.0038 |  0.0308 |
| Net Profit Margin       |  0.3673 |  0.3113 |  0.1583 |
| Coverage                |  0.5324 |  0.7154 |  0.8077 |

---

## get_liquidity
Measure how liquid every fund is to trade, from its daily volume and the price impact of trading it.

A fund's liquidity is how easily it can be traded without moving its price. It is measured over the last year of the period by the average daily volume and dollar volume, that dollar volume relative to the fund's assets under management, and the price impact of trading 100 million dollars in a day: the illiquidity of Amihud (2002), the average absolute daily return per dollar traded, scaled to 100 million.

An ETF can also be traded through its holdings, so a thinly traded fund of liquid holdings is easier to trade than its own volume suggests; a fund whose holdings are themselves illiquid (small companies, high yield bonds) is not.

**Also known as:** ETF liquidity, dollar volume, Amihud illiquidity, price impact.

**References:**

- paper | Amihud, Y. (2002). "Illiquidity and Stock Returns: Cross-Section and Time-Series Effects." Journal of Financial Markets, 5(1), 31-56.

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit for every measure but
the price impact: that of the largest funds is a fraction of a basis point, so it
keeps its full precision unless rounding is given.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The liquidity measures (rows) per fund (columns).

**Notes:**

- The dollar volume of a fund listed in another currency is its traded value in the major unit (pounds for
a close in pence) converted at the exchange rate of every day, and its assets, published in the NAV's
currency (the major unit of the listing currency when the NAV currency is not published), at the latest
rate; without an exchange rate these measures are NaN, with a logged warning.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["VOO", "QQQ", "ARKK"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2025-01-01",
    end_date="2025-12-31",
)

toolkit.etf.get_liquidity(rounding=6)
```

Which returns:

|                               |               VOO |                QQQ |             ARKK |
|:------------------------------|------------------:|-------------------:|-----------------:|
| Average Volume                |    7734399.056000 |    48666218.588000 |  10799597.760000 |
| Average Dollar Volume         | 4400329488.944520 | 26740006060.354679 | 719035298.234000 |
| Dollar Volume to Assets       |          0.004400 |           0.056257 |         0.117432 |
| Price Impact per $100 Million |          0.000179 |           0.000036 |         0.002990 |

---

## get_contribution
Calculate how much every holding or sector of a fund added to or took off its return over the period.

The contribution of a holding to a fund's return is its weight at the start of the period times its return over the period, in decimals and in points of the fund's price (or of an index, e.g. the S&P 500 for SPY). Summed per sector, it answers questions such as "how many points did technology take off the S&P 500 this month?" and shows when a few large holdings carry an index while most of its stocks fall, or the other way around.

The period runs from the close before the Toolkit's start date to the close on its end date, so a start date of January 1 gives the return so far this year. Returns are price returns of the split-adjusted close, as an index level such as the S&P 500 is a price index; dividends are not included.

A fund publishes only its current holdings, so the weights are those of the close the holdings were last published for, rolled back to the start of the period with every holding's own price change relative to the fund's: $$w_{\text{start}} = w$$ × (P_start / P_holdings_date) × (F_holdings_date / $$F_{\text{start}}$$), with F the fund's price. That is exact for a market capitalization weighted index between rebalancings and drifts with every rebalancing, share issuance, buyback and index change in between, so the longer (or the further back) the period, the less precise the split.

The contributions add up to the fund's own price return. A remainder holds what the priced holdings do not explain: cash, holdings without a symbol or price (bonds, futures) and that drift. Each contribution's share of the total says how much of the fund's move it delivered, e.g. 0.18 for a holding that delivered 18%; a share above one or below zero is a holding that moved against the rest.

The prices of holdings listed in another currency than the fund are converted into the fund's currency at the exchange rate of every date, so their returns include the currency's move, as the fund earns them.

**Also known as:** contribution to return, index contribution, attribution of an index move, points contribution, sector contribution.

**References:**

- paper | Bacon, C.R. (2008). "Practical Portfolio Performance Measurement and Attribution." 2nd edition, John Wiley & Sons.
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)
- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | FinancialModelingPrep, [Dividend Adjusted Price Chart](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-dividend-adjusted){:target="_blank"} (historical-price-eod/dividend-adjusted)
- source | FinancialModelingPrep, [Dividends Company](https://site.financialmodelingprep.com/developer/docs/stable/dividends-company){:target="_blank"} (dividends)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>group_by (str, optional):</u> What the contribution is given for. Options are: "holding" (every
holding), "sector" (every sector, from the holdings' company profiles). Defaults to "holding".
- <u>holdings (int &#124; None, optional):</u> The number of largest holdings (by weight) to
price, one request each; the rest counts towards the Remainder. Defaults to
None, which prices every holding with a symbol.
- <u>index (str &#124; None, optional):</u> The ticker of an index whose level at the start of
the period converts the contributions into index points, e.g. "^GSPC" for SPY.
Defaults to None, which gives points of the fund's own price.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Start Weight, Return, Contribution, Points and Share of Total of
every holding or sector, largest contribution first, followed by the Top N subtotal
(with a number of holdings), the Remainder and the Total; indexed by fund and
holding (only by holding for a single fund).

**Notes:**

- The sectors are those of the companies' profiles, which can differ a little from the
index provider's classification (and from get_sector_weightings).
- A broad fund holds hundreds of stocks, each a request for its prices; holdings=
limits that to the largest.
- The holdings date is the last close 16 hours or more before the update, as for the NAV. The "Updated At" of
the holdings (see get_holdings) is the date Financial Modeling Prep updated them, and the positions it
publishes can be weeks older than that update, so the weights can be of an earlier close than the one taken
here.
- The Remainder row holds what the priced holdings do not explain and the Total row is the fund's own price
return, so the rows add up to it. The Share of Total is every row's contribution over that return (NaN when
the fund's return is zero).
- With a number of holdings, a "Top N" row before the Remainder sums the weights, contributions and shares of
the priced holdings shown (with their weighted return) when that number leaves holdings of a fund out; it is
part of the Total rather than added to it.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SPY"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2026-10-01",
    end_date="2026-10-31",
    benchmark_ticker=None,
)

toolkit.etf.get_contribution(group_by="sector", index="^GSPC")
```

Which returns:

|                        |   Start Weight |   Return |   Contribution |    Points |   Share of Total |
|:-----------------------|---------------:|---------:|---------------:|----------:|-----------------:|
| Healthcare             |         0.0931 |   0.0975 |         0.0091 |   69.4351 |          -1.0015 |
| Financial Services     |         0.1127 |   0.0578 |         0.0065 |   49.8441 |          -0.719  |
| Consumer Defensive     |         0.0437 |   0.1158 |         0.0051 |   38.7267 |          -0.5586 |
| Energy                 |         0.0343 |   0.1385 |         0.0048 |   36.4079 |          -0.5251 |
| Consumer Cyclical      |         0.0849 |   0.0423 |         0.0036 |   27.4918 |          -0.3965 |
| Utilities              |         0.019  |   0.1012 |         0.0019 |   14.7438 |          -0.2127 |
| Basic Materials        |         0.0166 |   0.0564 |         0.0009 |    7.1588 |          -0.1033 |
| Real Estate            |         0.0171 |   0.0498 |         0.0009 |    6.5262 |          -0.0941 |
| Industrials            |         0.0737 |  -0.0011 |        -0.0001 |   -0.598  |           0.0086 |
| Communication Services |         0.0979 |  -0.1502 |        -0.0147 | -112.474  |           1.6223 |
| Technology             |         0.4047 |  -0.0644 |        -0.026  | -199.28   |           2.8744 |
| Remainder              |         0.0022 | nan      |        -0.001  |   -7.3105 |           0.1054 |
| Total                  |         1      |  -0.0091 |        -0.0091 |  -69.3287 |           1      |

---

## get_return_excluding
Calculate the return a fund would have had without some of its holdings or sectors.

The return excluding some holdings or sectors is the return a fund would have had without them: the contribution of the other holdings over their weight, Σ contribution / Σ start weight over the holdings that remain, so the rest of the fund reweighted to a whole. It answers "what did the S&P 500 do without technology?" or "without Nvidia?", and shows how much of an index move comes from a few stocks.

The contributions are those of get_contribution: weights rolled back from the fund's current holdings to the start of the period, and price returns from the close before the start date to the close on the end date. The same caveat applies: the longer the period, the more the rolled back weights drift from the fund's actual weights.

Only the priced holdings count. What get_contribution puts in the remainder (cash, holdings without a price and the drift of the rolled back weights) would otherwise all fall on the holdings that remain and, once most of the fund is excluded, dominate their return. The return of all priced holdings, the same calculation without excluding anything, is therefore the like-for-like comparison; for a stock index fund it is close to the fund's own return.

**Also known as:** index ex technology, equal footing return, return without the largest holdings, ex-sector return.

**References:**

- paper | Bacon, C.R. (2008). "Practical Portfolio Performance Measurement and Attribution." 2nd edition, John Wiley & Sons.
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)
- source | FinancialModelingPrep, [Stock Price and Volume Data](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-full){:target="_blank"} (historical-price-eod/full)
- source | FinancialModelingPrep, [Dividend Adjusted Price Chart](https://site.financialmodelingprep.com/developer/docs/stable/historical-price-eod-dividend-adjusted){:target="_blank"} (historical-price-eod/dividend-adjusted)
- source | FinancialModelingPrep, [Dividends Company](https://site.financialmodelingprep.com/developer/docs/stable/dividends-company){:target="_blank"} (dividends)
- source | Yahoo Finance, [historical prices](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html){:target="_blank"} (Ticker.history)

**Args:**

- <u>exclude (str &#124; list[str] &#124; None, optional):</u> The holdings (tickers, e.g. "NVDA") and
sectors (e.g. "Technology", as the companies' profiles name them) to leave out.
Defaults to None, which leaves out the largest holding of each fund (by its
weight at the start of the period), the single stock that moves the fund most.
- <u>holdings (int &#124; None, optional):</u> The number of largest holdings (by weight) to
price, one request each; the rest counts towards the rest of the fund.
Defaults to None, which prices every holding with a symbol.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the Toolkit.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The fund's Return, the Priced Holdings Return, the Excluded Weight
(at the start of the period), the Excluded Contribution and the Return Excluding
them (rows) per fund (columns).

**Notes:**

- The return of all priced holdings is in "Priced Holdings Return" and the fund's own return in "Return".

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SPY", "QQQ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2026-10-01",
    end_date="2026-10-31",
    benchmark_ticker=None,
)

toolkit.etf.get_return_excluding(["NVDA", "MSFT"])
```

Which returns:

|                        |     SPY |     QQQ |
|:-----------------------|--------:|--------:|
| Return                 | -0.0091 | -0.0666 |
| Priced Holdings Return | -0.0095 | -0.0665 |
| Excluded Weight        |  0.1415 |  0.141  |
| Excluded Contribution  | -0.0077 | -0.0076 |
| Return Excluding       | -0.002  | -0.0685 |

---


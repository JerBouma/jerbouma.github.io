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

The ETF module shows what is inside an exchange-traded fund and what it costs you to hold it: the holdings, the sector and country weights, how closely the fund follows its index, how concentrated it is, how liquid it is and how it is valued. The [overlap](/projects/financetoolkit/docs/etf/overlap) between funds shows how much two ETFs hold of the same.

{% include ft-docs-start.html %}

{% include financetoolkit-getting-started/etf.md %}

## get_holdings
Get the holdings of every fund: each asset it holds with the number of shares, the market value and the weight in the fund (as a decimal).

A fund's holdings are the assets it owns, each with the number of shares, the market value and its weight in the fund (as a decimal). They show what the fund is actually exposed to and how concentrated it is; the concentration and the overlap summarize the weights.

Financial Modeling Prep publishes the latest holdings of ETFs and other funds, whatever the Toolkit's dates. The date it updated them is not the date of the positions: those can be weeks older, and differ between funds updated on the same day. Tickers that are not an ETF or fund have no holdings and return no data; they stay among the Toolkit's tickers.

Every line of a fund is kept, also the lines that are not a security: cash, collateral, pending dividends, margin, futures with an expiry, the contra lines that offset a future or stand in for a contingent value right, and cash sweep funds (such as "US DOLLAR", "CASH & EQUIVALENTS", "CME E-Mini NASDAQ 100 Index Future 12/18/2026" or "MKTLIQ 12/31/2049"). They are recognized by their name and CUSIP with narrow rules, so "Dollar General Corp", "Future plc" and "Cash America International" stay securities; the concentration measures the securities only.

Every fund lists its holdings largest first, with the cumulative weight: the running sum of the weights from the fund's largest holding down to each one. The weight of the smallest holdings follows from it: the n smallest weigh the fund's total weight (the cumulative weight of its smallest holding, about 1) minus the cumulative weight of the holding just above them. That says, for example, how many of the smallest holdings weigh as much as the largest one.

The formula is as follows, with the N lines of a fund ranked from the largest (1) to the smallest (N) and $$\text{Smallest Weight}_{n}$$ the weight of the n smallest:

$$
\text{Cumulative Weight}_{i} = \sum_{j=1}^{i} \text{Weight}_{j}
$$

$$
\text{Smallest Weight}_{n} = \text{Total Weight} - \text{Cumulative Weight}_{N-n}
$$

Reading down the cumulative weight shows how the weight is spread across the holdings. The smallest-weight line is a running sum from the bottom of the list, so compare it with the largest holding's weight rather than with any single small holding. Treat the weights as the positions at the date Financial Modeling Prep published them, which can be weeks behind the fund.

**Also known as:** fund holdings, ETF constituents, fund portfolio.

**References:**

- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)
- source | Yahoo Finance, through yfinance, for the funds without a key or plan: the ten largest holdings, by name and weight.

**Args:**

- <u>overwrite (bool, optional):</u> Whether to retrieve the holdings again. Defaults to False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>limit (int &#124; None, optional):</u> The number of largest holdings (by weight) to keep per
fund, e.g. 10 for the top 10, or of the smallest for a negative number, e.g.
-10. Defaults to None, which keeps every holding. The holdings carry no sector or
country; the sector weightings and the country weightings break the fund down by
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
Value and Updated At where the source has them, and Security.

**Notes:**

- "Updated At" is the date Financial Modeling Prep updated the holdings, not the date of the positions. A
holding without a symbol (a bond, cash, a future) is labelled by its ISIN or, without one, its name.
- Security is False for the lines that are not a security.
- With `merge_share_classes`, a merged issuer moves to the place of its combined weight. Cumulative Weight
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

The holders of a ticker are the ETFs and funds that own it, the reverse of a fund's holdings: each with the shares and market value it holds and how much of the fund the ticker makes up, the most shares first. They show how much of a company is held through index and other exchange traded funds, and so how much of its trading follows their flows rather than news about the company itself: stocks held more by ETFs are more volatile (Ben-David, Franzoni and Moussawi, 2018, "Do ETFs Increase Volatility?").

The holders are those of the latest holdings Financial Modeling Prep publishes, whatever the Toolkit's dates. The tickers are the holdings here (companies, or funds held by other funds), not the funds: a ticker that no ETF or fund holds returns no data and stays among the Toolkit's tickers.

The weight of the ticker in each holder is how much of that fund it makes up, so a large weight means the fund is concentrated in the company, while the shares and market value show how much buying and selling the holder can move. Exposure through an index fund reflects that fund's rules rather than a view on the company. Read the list as the latest publication, which can be weeks old.

**Also known as:** ETF holders, ETF ownership.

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

**Notes:**

- The rows are reported as the source gives them and are not checked: some carry implausible figures,
such as more shares than the ETF has in issue, or a weight above 1 next to zero shares.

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

Fund information is the set of key facts Financial Modeling Prep publishes about an ETF or fund: its name, identifiers, issuer, asset class, domicile, inception date, expense ratio (as a decimal), assets under management, net asset value, number of holdings, description and website. It answers what a fund is and what it costs before looking at what it holds or how it performed, the first screen when choosing between funds that track the same market.

The expense ratio in particular determines how much of the return is lost to costs every year: it is taken from the fund's assets bit by bit, so it shows in a lower net asset value rather than as a bill, and a fund with an expense ratio of 0.002 returns about 0.2% a year less than its holdings. The assets under management and the inception date show how established a fund is, the domicile its tax treatment (withholding taxes on dividends depend on where the fund is domiciled) and the number of holdings how diversified it is. The fund profile adds the latest price, the premium or discount to the net asset value and the dollar volume to the key figures.

Compare funds that track the same index on their expense ratio first, then on how closely they track it (the tracking of the same module): the expense ratio is only part of the cost of holding a fund, as trading costs inside the fund, the bid-ask spread paid to buy and sell it, and income from securities lending are not in it, so the tracking difference can be larger or smaller than the expense ratio. Small and young funds carry the risk of being closed, which a low assets under management figure flags.

The figures are as of the data provider's last update, not of the price date, so the assets under management and the net asset value can lag. The asset class and the description come from the fund's own documents and are not checked against its holdings; the holdings, the sector and country weightings and the concentration show what the fund actually owns. Tickers that are not an ETF or fund return no data and stay among the Toolkit's tickers. Ben-David, Franzoni and Moussawi (2017) describe how ETFs are structured and priced, which explains why an ETF's price can differ from its net asset value.

**Also known as:** fund information, ETF information.

**References:**

- paper | Ben-David, I., Franzoni, F. and Moussawi, R. (2017). "Exchange-Traded Funds." Annual Review of Financial Economics, 9, 169-189. [https://doi.org/10.1146/annurev-financial-110716-032538](https://doi.org/10.1146/annurev-financial-110716-032538){:target="_blank"}
- source | FinancialModelingPrep, [ETF & Mutual Fund Information](https://site.financialmodelingprep.com/developer/docs/stable/information){:target="_blank"} (etf/info)
- source | Yahoo Finance, through yfinance, for the funds without a key or plan, which gives the Category of the fund rather than its ISIN, CUSIP, asset class, domicile, website and number of holdings. The NAV and the assets are left empty for a fund that is not listed in US dollars, as their currency is not given.

**Args:**

- <u>overwrite (bool, optional):</u> Whether to retrieve the information again. Defaults to
False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame &#124; None: The information (rows) per fund (columns).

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

A fund's country weightings show how its assets are spread across countries, as decimals, and with that the currency, political and economic risk the fund carries. They answer whether a fund that is sold as global or regional is in fact concentrated in one country, which its name often does not reveal.

The weightings are those Financial Modeling Prep publishes for ETFs and funds, a weight per country as a decimal of the fund. Every country another fund holds is listed for each fund, with a weight of 0 where the fund holds none, and the rows are sorted by the weights of the first fund, the largest first. Tickers that are not an ETF or fund return no data and stay among the Toolkit's tickers.

Read the weightings next to the fund's benchmark and the other funds of the same category: a large weight in one country is a bet on that country's market and currency, and two funds with the same holdings count can differ a lot in where their money is. The look-through exposure of the portfolio module adds the weightings of every fund in a portfolio to its direct holdings, and the sector weightings, the holdings and the concentration show the other dimensions of the same portfolio.

A company is assigned to one country, usually where it is incorporated or listed, not where it earns its revenue, so a multinational listed in the Netherlands counts as Dutch even if most of its sales are in the United States and Asia, and the currency and economic exposure differ from the country weights. Holdings disclosures run behind the actual portfolio, the more so for funds that disclose less often than ETFs, so the weightings show the fund as of its last disclosure, and drift as prices move. Cash, derivatives and other positions without a country may be left out, so the weights need not add up to one. Ben-David, Franzoni and Moussawi (2017) describe how ETFs publish and trade their holdings through the creation and redemption of shares, which is why their holdings, and so their weightings, are known in more detail than those of other funds.

**Also known as:** country allocation, geographic exposure, country exposure.

**References:**

- paper | Ben-David, I., Franzoni, F. and Moussawi, R. (2017). "Exchange-Traded Funds." Annual Review of Financial Economics, 9, 169-189. [https://doi.org/10.1146/annurev-financial-110716-032538](https://doi.org/10.1146/annurev-financial-110716-032538){:target="_blank"}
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

A fund's sector weightings show how its assets are spread across sectors, as decimals, as Financial Modeling Prep publishes them. They show whether a fund that looks broad is in fact concentrated in a few sectors, and so how its returns will react to the business cycle, interest rates or a sector shock: a market-weighted fund carries the sector weights of the market, which can be heavily tilted towards whichever sector has grown largest.

Every sector another fund holds is listed for each fund, with a weight of 0 where the fund holds none, and the rows are sorted by the weights of the first fund, the largest first. Tickers that are not an ETF or fund return no data and stay among the Toolkit's tickers.

Compare the weightings with the fund's benchmark and with other funds of the same category: an overweight in a sector is a bet on it, and two dividend or value funds can hold very different sector mixes. A fund with half its assets in one sector behaves more like a sector fund than its name suggests, which shows in its volatility and in its correlation with that sector. The look-through exposure of the portfolio module adds the sector weightings of the funds in a portfolio to its direct holdings, and the country weightings, the holdings, the concentration and the overlap between funds complete the picture.

The sector names follow Financial Modeling Prep's classification, which can differ from the Global Industry Classification Standard of MSCI and S&P Dow Jones Indices that many fund providers report, so the weights need not match a factsheet sector for sector; a company such as an online retailer or a payments firm can sit in different sectors under different schemes. Each company counts fully towards one sector, however diversified its businesses. Holdings disclosures run behind the actual portfolio, so the weightings show the fund as of its last disclosure. Cash, bonds and derivatives held by the fund have no sector and may be left out, so the weights need not add up to one.

**Also known as:** sector allocation, sector exposure, sector breakdown.

**References:**

- paper | [MSCI, Global Industry Classification Standard](https://www.msci.com/our-solutions/indexes/gics){:target="_blank"}
- paper | Ben-David, I., Franzoni, F. and Moussawi, R. (2017). "Exchange-Traded Funds." Annual Review of Financial Economics, 9, 169-189. [https://doi.org/10.1146/annurev-financial-110716-032538](https://doi.org/10.1146/annurev-financial-110716-032538){:target="_blank"}
- source | FinancialModelingPrep, [ETF Sector Weighting](https://site.financialmodelingprep.com/developer/docs/stable/sector-weighting){:target="_blank"} (etf/sector-weightings)
- source | Yahoo Finance, through yfinance, for the funds without a key or plan. Its weights are those within the stocks of the fund, so they are multiplied by the share of the fund in stocks.

**Args:**

- <u>overwrite (bool, optional):</u> Whether to retrieve the weightings again. Defaults to
False.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame &#124; None: The weight per sector (rows) and fund (columns).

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

Where the fund information describes the fund itself (its identifiers, description and website), the profile adds how it trades: the latest price, the premium or discount and the volume. The expense ratio is what holding the fund costs every year. A premium means buying the fund costs more than its holdings are worth, and a discount that it costs less.

The NAV is the latest one published, struck at a New York close, so the premium compares the close on that date with the NAV (SEC Rule 6c-11), not the latest price. A NAV days older than the close mostly shows how the market moved since, not what the fund trades at.

A premium above zero means the price is above the NAV, so buying the fund costs more than its holdings are worth at that close, and a discount below zero means the reverse. Read the premium beside the volume, since a wide premium is harder to trade in a thinly traded fund, and the expense ratio is the yearly cost of holding the fund whatever the premium.

**Also known as:** ETF profile.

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
NAV Date or when the NAV is likely of the trading day before it.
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
- FinancialModelingPrep publishes the NAV without its date, so NAV Date is the latest New York close the NAV
can be struck at: the last 16:00 close 16 hours or more before the NAV was updated. An issuer can publish
its NAV a trading day later, so a NAV within 0.25% of the close of the trading day before while further
from that of the NAV Date is taken to be of that day and gets no premium, with a logged warning (the
premium is not taken from the close the NAV fits best, which would make every premium small).
- The premium is also empty without a close within three days before the NAV Date (an end date in the
past), when the NAV is in another currency than the listing (a close in pence, GBp or GBX, is compared in
pounds) and, with a logged warning, when it exceeds 50% either way, which is a data error rather than a
price.
- With a currency of the Toolkit, the Price is converted at the rate of its day, the NAV at the rate of the
NAV Date (that of the close it is compared with, so the premium is the fund's own) and the assets,
published in the NAV's currency, at the latest rate.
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

A fund listed in another currency than the benchmark (a London listing of an S&P 500 fund in pounds against SPY in dollars) is compared with the benchmark converted into the fund's currency at the exchange rate of each date, as the fund's own returns include the move of that currency. The daily closes of the fund and the benchmark can differ by the timing of their last trade or the hours of their exchanges, which adds noise to a daily tracking error; a tracking error from monthly returns avoids most of it.

A Tracking Difference below zero means the fund trailed its benchmark over the period, and the gap is usually the costs its return carries, so compare it with the fund's expense ratio. A small Tracking Error with a large difference says the fund follows its index closely but at a cost, while a large Tracking Error says it strays from the index from one period to the next, whatever the difference over the whole period.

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

- Set `benchmark_ticker` to a total return index or to another fund of the same index.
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

The measures cover the fund's securities only: cash, collateral, pending dividends, margin, futures, contra lines and cash sweep funds (the lines the holdings mark as not a Security) are left out, so they neither count as holdings nor carry weight. Their signed total is the cash and derivatives weight, so nothing is hidden: a future and the contra line that offsets it add up to about zero.

The holdings are the latest Financial Modeling Prep publishes, whatever the Toolkit's dates; the date Financial Modeling Prep updated them can be weeks after the positions.

The formula for the Herfindahl-Hirschman index is as follows, with $$w_{i}$$ the weight of each of the N holdings, scaled to sum to one so that cash and holdings without a weight do not dilute it:

$$
\text{Herfindahl Hirschman Index} = \sum_{i=1}^{N} \left(\frac{w_{i}}{\sum_{j=1}^{N} w_{j}}\right)^{2}
$$

$$
\text{Effective Number of Holdings} = \frac{1}{\text{Herfindahl Hirschman Index}}
$$

A higher Herfindahl Hirschman Index means the weight sits in fewer holdings, and the Effective Number of Holdings is the count of equal holdings that would give the same index. Read it beside the number of holdings: a fund with many holdings and a small effective number is concentrated in a few of them, and the weight of the ten largest shows the same from another side. Compare funds only on the same holdings publication, since the list changes with each one.

**Also known as:** fund concentration, portfolio concentration.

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

|                              | VOO    | QQQ     | RSP      |
|:-----------------------------|:-------|:--------|:---------|
| Number of Holdings           | 507.0  | 101.0   | 504.0    |
| Largest Holding              | AAPL   | AAPL    | AGPXX    |
| Largest Weight               | 0.0815 | 0.0749  | 0.0037   |
| Top 10 Weight                | 0.3684 | 0.4431  | 0.0259   |
| Herfindahl-Hirschman Index   | 0.0205 | 0.028   | 0.002    |
| Effective Number of Holdings | 48.88  | 35.7127 | 499.7112 |
| Cash and Derivatives Weight  | 0.0019 | 0.0007  | 0.0032   |

---

## get_overlap
Measure how much the funds hold of the same: for every pair of funds the sum, over the holdings they share, of the smaller of the two weights.

The overlap of two funds is how much of them is the same: the sum, over the holdings they share, of the smaller of the two weights. An overlap of 0.8 means 80% of the two portfolios is the same, so holding both adds little diversification. One minus the overlap equals the active share (see the active share, which scales the weights) only for funds whose listed weights each add up to one.

The weights are taken as listed, not scaled to add up to one, so the overlap of a fund whose list of holdings is incomplete is at most the weight that list covers, also with itself on the diagonal (1 for a complete list). Holdings are matched on an identifier both funds give: the ISIN when both have one, else the CUSIP, else the symbol (or, without one, the name), so a bond one fund lists by name and another by ISIN, or a share listed under two tickers, is one holding.

The holdings are the latest Financial Modeling Prep publishes, whatever the Toolkit's dates. The date Financial Modeling Prep updated them can be weeks after the positions, which can be of different dates per fund, so two funds can be compared on positions some weeks apart.

An overlap near 1 means two funds hold almost the same assets, so holding both adds little diversification, and an overlap near 0 means they share little. The overlap counts only the weights each fund lists, so a fund with an incomplete holdings list shows a lower overlap than it has in fact; check the list's coverage before comparing funds. The positions can be weeks apart, so treat small differences with caution.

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
| VOO  | 1      | 0.513  | 0.8894 | 0.0845 |
| QQQ  | 0.513  | 1      | 0.4679 | 0.0558 |
| VTI  | 0.8894 | 0.4679 | 1      | 0.0784 |
| SCHD | 0.0845 | 0.0558 | 0.0784 | 1      |

---

## get_active_share
Measure how much each fund's holdings differ from every other fund's: half the sum, over all holdings of either fund, of the absolute difference between their weights.

The active share of a fund, introduced by Cremers and Petajisto (2009), is how much its holdings differ from those of another portfolio: half the sum, over all holdings of either, of the absolute difference between their weights. Against an index fund it shows how far a fund departs from the index, and with that whether an active fund's fee buys a portfolio that is actually different from the index; between two funds it shows how much owning both diversifies.

The formula for the active share is as follows, over the N holdings of either fund:

$$
\text{Active Share} = \frac{1}{2} \cdot \sum_{i=1}^{N} \left\lvert \text{Weight Fund}_{i} - \text{Weight Other Fund}_{i}\right\rvert
$$

Where $$\text{Weight Fund}_{i}$$ and $$\text{Weight Other Fund}_{i}$$ are the weights of holding i in the two funds, 0 where a fund does not hold it, from today's holdings of each fund. Each fund's weights are scaled to add up to one, so an incomplete list of holdings is compared by its proportions. The result is a table of every fund (rows) against every other fund (columns), 0 on the diagonal.

An active share of 0 means identical holdings and 1 no holding in common; 0.2 means 20% of the portfolio differs and 80% is the other fund. Cremers and Petajisto call funds below about 0.6 against their benchmark closet indexers, as they charge active fees for a largely passive portfolio, and they find that the funds with the highest active share outperformed their benchmarks; Petajisto (2013) extends that evidence. Read it with the tracking error: a fund can have a high active share and a low tracking error (many small bets across the holdings) or the reverse (a few large sector bets).

Frazzini, Friedman and Pomorski (2016) show that active share depends strongly on the benchmark, as small-cap indices with many small holdings make a high active share easy to reach, and that it does not predict returns once the benchmark is accounted for, so compare funds only against the same benchmark. Holdings of different share classes or listings of the same company count as different holdings unless their identifiers match, which raises the active share. The measure uses holdings only and says nothing about whether the differences paid off. The overlap and the look-through exposure of the portfolio module show which holdings two funds share.

**Also known as:** active share.

**References:**

- paper | Cremers, K.J.M., & Petajisto, A. (2009). "How Active Is Your Fund Manager? A New Measure That Predicts Performance." Review of Financial Studies, 22(9), 3329-3365.
- paper | Petajisto, A. (2013). "Active Share and Mutual Fund Performance." Financial Analysts Journal, 69(4), 73-93. [https://doi.org/10.2469/faj.v69.n4.7](https://doi.org/10.2469/faj.v69.n4.7){:target="_blank"}
- paper | Frazzini, A., Friedman, J. and Pomorski, L. (2016). "Deactivating Active Share." Financial Analysts Journal, 72(2), 14-21. [https://doi.org/10.2469/faj.v72.n2.2](https://doi.org/10.2469/faj.v72.n2.2){:target="_blank"}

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
- Holdings are matched on an identifier both funds give: the ISIN when both have one,
else the CUSIP, else the symbol (or, without one, the name). A share listed under
two tickers is one holding when its ISIN is given; a company that two funds hold
through different share classes counts as two holdings.
- For two funds that each hold all of their weight, the active share equals one minus
their overlap.

**As an example:**

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["VOO", "QQQ", "SCHD", "MGK"], api_key="FINANCIAL_MODELING_PREP_KEY")

toolkit.etf.get_active_share()
```

Which returns:

|      |    VOO |    QQQ |   SCHD |    MGK |
|:-----|-------:|-------:|-------:|-------:|
| VOO  | 0      | 0.487  | 0.9155 | 0.5057 |
| QQQ  | 0.487  | 0      | 0.9442 | 0.4042 |
| SCHD | 0.9155 | 0.9442 | 0      | 1      |
| MGK  | 0.5057 | 0.4042 | 1      | 0      |

---

## get_look_through_valuation
Value every fund through its holdings, as the weighted valuation ratios of the companies it holds.

A look-through valuation values a fund through the companies it holds: the price-to-earnings, price-to-book, price-to-sales and price-to-free-cash-flow ratio, the dividend yield and the net profit margin of its largest holdings, weighted by their weight in the fund. The multiples are weighted harmonic means, the multiple of the fund as a whole, so one holding with a very high multiple does not dominate. When the holdings' earnings (or book value, sales or free cash flow) add up to a loss or to about zero, the fund has no meaningful multiple.

The ratios are the trailing twelve month ratios Financial Modeling Prep calculates for every holding. The coverage says how much of the fund the valuation rests on: the share of the fund's weight held in holdings with a usable, non-zero price-to-earnings ratio (or, without price-to-earnings ratios, the first other multiple there is).

A lower look-through multiple means the holdings are cheaper per unit of earnings, weighted by their size in the fund. Read the coverage next to it, since a valuation resting on a small share of the fund says little about the fund as a whole. Compare the figure with the same multiple of a benchmark index rather than with a fixed level, since the multiples move with the sectors the fund holds.

**Also known as:** look-through valuation, fund P/E, weighted average P/E.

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
| Price-to-Earnings       | 22.4605 | 28.1189 | 19.7013 |
| Price-to-Book           |  7.2329 |  8.8787 |  4.753  |
| Price-to-Sales          |  6.0733 |  6.3907 |  2.2612 |
| Price-to-Free-Cash-Flow | 48.2144 | 51.84   | 16.8959 |
| Dividend Yield          |  0.0067 |  0.0051 |  0.0303 |
| Net Profit Margin       |  0.3521 |  0.2895 |  0.1672 |
| Coverage                |  0.5188 |  0.7108 |  0.814  |

---

## get_liquidity
Measure how liquid every fund is to trade, from its daily volume and the price impact of trading it.

A fund's liquidity is how easily it can be traded without moving its price. It answers how large a position an investor can build or sell in a day, and at what cost, which matters most for large orders and in stressed markets, when liquidity is scarce.

The formula for the fund liquidity is as follows:

$$
\text{Dollar Volume to Assets} = \frac{\operatorname{mean}\left(\text{Dollar Volume}_{t}\right)}{\text{Assets Under Management}}
$$

$$
\text{Price Impact} = \operatorname{mean}\left(\frac{\left\lvert \text{Return}_{t}\right\rvert}{\text{Dollar Volume}_{t}}\right) \cdot 100000000
$$

Where the averages run over the last year of trading days of the period, $$\text{Dollar Volume}_{t}$$ is the close times the volume on day t, in US dollars at that day's exchange rate (in the major unit of the currency, pounds rather than pence), and $$\text{Return}_{t}$$ the daily total return, so a distribution on its ex-date is not counted as a price move. The price impact is the illiquidity measure of Amihud (2002), the average absolute daily return per dollar traded, scaled to trading 100 million dollars in a day. The table also shows the average daily volume in units and in dollars.

A higher dollar volume and a lower price impact mean a more liquid fund. A dollar volume to assets of 0.05 means a twentieth of the fund changes hands on an average day. Amihud's measure reads as the price move that goes with a given amount of trading: a price impact of 0.001 means that a day with 100 million dollars traded went with a move of about 0.1%. Compare funds that track the same market: other things equal, the most traded fund in a category is the cheaper one to trade in size.

An ETF can also be traded through its holdings, so a thinly traded fund of liquid holdings is easier to trade than its own volume suggests: authorized participants create and redeem shares against baskets of the holdings, as Ben-David, Franzoni and Moussawi (2017) describe, and market makers quote large orders on that basis. A fund whose holdings are themselves illiquid (small companies, high yield bonds) is not, and in a stressed market its price can move away from its net asset value. The Amihud measure is an average over days, so a few days with low volume and a large move dominate it, and it attributes the whole price move to trading when much of it comes from news. Volume on the exchange misses block trades arranged with market makers away from it.

**Also known as:** ETF liquidity.

**References:**

- paper | Amihud, Y. (2002). "Illiquidity and Stock Returns: Cross-Section and Time-Series Effects." Journal of Financial Markets, 5(1), 31-56.
- paper | Ben-David, I., Franzoni, F. and Moussawi, R. (2017). "Exchange-Traded Funds." Annual Review of Financial Economics, 9, 169-189. [https://doi.org/10.1146/annurev-financial-110716-032538](https://doi.org/10.1146/annurev-financial-110716-032538){:target="_blank"}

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

A fund publishes only its current holdings, so the weights are those of the close the holdings were last published for, rolled back to the start of the period with every holding's own price change relative to the fund's: $$w_{\text{start}} = w \cdot \left(\frac{P_{\text{start}}}{P_{H}}\right) \cdot \left(\frac{F_{H}}{F_{\text{start}}}\right)$$, with P the holding's price, F the fund's price and H the holdings date. That is exact for a market capitalization weighted index between rebalancings and drifts with every rebalancing, share issuance, buyback and index change in between, so the longer (or the further back) the period, the less precise the split.

The contributions add up to the fund's own price return. A remainder holds what the priced holdings do not explain: cash, holdings without a symbol or price (bonds, futures) and that drift. Each contribution's share of the total says how much of the fund's move it delivered, e.g. 0.18 for a holding that delivered 18%; a share above one means the holding delivered more than the whole move, which the rest of the fund offset, and a share below zero means the holding moved against the fund.

The prices of holdings listed in another currency than the fund are converted into the fund's currency at the exchange rate of every date, so their returns include the currency's move, as the fund earns them.

**Also known as:** contribution to return, index contribution, points contribution.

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
index provider's classification (and from the fund's sector weightings).
- A broad fund holds hundreds of stocks, each a request for its prices; holdings=
limits that to the largest.
- The holdings date is the last close 16 hours or more before the update, as for the NAV. The "Updated At" of
the holdings is the date the data provider updated them, and the positions it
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
| Healthcare             |         0.0917 |   0.0976 |         0.0089 |   68.4436 |          -0.9872 |
| Financial Services     |         0.1124 |   0.0575 |         0.0065 |   49.4652 |          -0.7135 |
| Consumer Defensive     |         0.0433 |   0.1157 |         0.005  |   38.3094 |          -0.5526 |
| Energy                 |         0.0342 |   0.1384 |         0.0047 |   36.2618 |          -0.523  |
| Consumer Cyclical      |         0.0862 |   0.0421 |         0.0036 |   27.7441 |          -0.4002 |
| Utilities              |         0.0186 |   0.102  |         0.0019 |   14.533  |          -0.2096 |
| Basic Materials        |         0.0167 |   0.0555 |         0.0009 |    7.0714 |          -0.102  |
| Real Estate            |         0.0169 |   0.0497 |         0.0008 |    6.4508 |          -0.093  |
| Industrials            |         0.0738 |  -0.0022 |        -0.0002 |   -1.2152 |           0.0175 |
| Communication Services |         0.0977 |  -0.15   |        -0.0147 | -112.163  |           1.6178 |
| Technology             |         0.4083 |  -0.0662 |        -0.027  | -206.704  |           2.9815 |
| Remainder              |         0.0003 |          |         0.0003 |    2.4743 |          -0.0357 |
| Total                  |         1      |  -0.0091 |        -0.0091 |  -69.3287 |           1      |

---

## get_return_excluding
Calculate the return a fund would have had without some of its holdings or sectors.

The return excluding some holdings or sectors is the return a fund would have had without them: the contribution of the other holdings over their weight, Σ contribution / Σ start weight over the holdings that remain, so the rest of the fund reweighted to a whole. It answers "what did the S&P 500 do without technology?" or "without Nvidia?", and shows how much of an index move comes from a few stocks.

The contributions are calculated as in the contribution: weights rolled back from the fund's current holdings to the start of the period, and price returns from the close before the start date to the close on the end date. The same caveat applies: the longer the period, the more the rolled back weights drift from the fund's actual weights.

Only the priced holdings count. What the contribution puts in the remainder (cash, holdings without a price and the drift of the rolled back weights) would otherwise all fall on the holdings that remain and, once most of the fund is excluded, dominate their return. The return of all priced holdings, the same calculation without excluding anything, is therefore the like-for-like comparison; for a stock index fund it is close to the fund's own return.

The return excluding some holdings is a return per unit of weight that stays in the fund. A value above the return of all priced holdings means the excluded holdings were pulling the fund down, and a value below it means they were carrying it up. Read it beside the contributions of the same period, since a few large holdings can explain most of the gap.

**Also known as:** ex-sector return, return excluding holdings.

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


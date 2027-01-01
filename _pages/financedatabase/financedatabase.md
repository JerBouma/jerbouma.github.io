---
permalink: /projects/financedatabase
software:
  name: "Finance Database"
  repository: "https://github.com/JerBouma/FinanceDatabase"
  download: "https://pypi.org/project/financedatabase/"
# schema.org Dataset (Google Dataset Search), rendered in _includes/head/custom.html
dataset:
  name: "Finance Database: equities, ETFs, indices, currencies and cryptocurrencies"
  data: "https://github.com/JerBouma/FinanceDatabase/tree/main/database"
  keywords: ["stock list", "ticker symbols", "sector classification", "industry classification", "ETF list", "stock indices", "ISIN", "FIGI"]
  variables: ["symbol", "name", "summary", "currency", "sector", "industry group", "industry", "exchange", "MIC", "market", "country", "city", "website", "market cap tier", "ISIN", "CUSIP", "FIGI", "ETF category", "ETF family", "index category", "delisted"]
title: Finance Database
seo_title: "Finance Database: 300,000+ Stocks, ETFs and Indices"
seo_title_suffix: false
excerpt: The Finance Database features 300,000+ symbols containing Equities, ETFs, Indices, Currencies and Cryptocurrencies. It therefore allows you to obtain a broad overview of sectors, industries, types of investments and much more.
description: "The Finance Database is an open-source database with 300,000+ symbols: equities, ETFs, indices, currencies and cryptocurrencies, free to use in Python."
classes: wide-sidebar
author_profile: false
redirect_from:
  - /financedatabase
  - /projects/financedatabase/docs
  - /projects/financedatabase/docs/equities
  - /projects/financedatabase/docs/etfs
  - /projects/financedatabase/docs/indices
  - /projects/financedatabase/docs/currencies
  - /projects/financedatabase/docs/cryptos
  - /projects/financedatabase/documentation
  - /projects/financedatabase/getting-started
  - /projects/financedatabase/querying-netherlands
  - /projects/financedatabase/technical-analysis
  - /projects/financedatabase/dupont-analysis
  - /projects/financetoolkit/finance-database
sidebar:
  nav: "financedatabase"
---

<div class="page-header-action"><a href="/projects/financedatabase/explorer"><i class="fas fa-magnifying-glass"></i> Database Explorer</a><a href="https://github.com/JerBouma/FinanceDatabase" target="_blank" rel="noopener"><i class="fab fa-github"></i> View on GitHub</a></div>

{%- assign fd = site.data.projects.maintained | where: "name", "Finance Database" | first %}
{%- assign fd_stars = fd.stats | where: "icon", "fa-star" | first %}
{%- assign fd_dl = fd.stats | where: "icon", "fa-download" | first %}
<div class="ft-hero">
  <div class="mcp-video-wrapper ft-hero__video">
    <video class="mcp-demo-video" autoplay muted playsinline controls preload="auto" width="1920" height="1080"
           poster="/assets/images/projects/financedatabase-launch.jpg"
           aria-label="From the names everyone knows to every symbol in the Finance Database, sorted by asset class, sector, industry and country, down to Tokyo Electron's seven listings: 300,000+ symbols.">
      <source src="/assets/video/financedatabase-launch.mp4" type="video/mp4">
    </video>
  </div>
  <div class="mcp-facts ft-hero__facts">
    <div class="mcp-fact"><strong>300,000+</strong><span>symbols</span></div>
    <div class="mcp-fact"><strong>{{ fd_stars.value }}</strong><span>GitHub stars</span></div>
    <div class="mcp-fact"><strong>{{ fd_dl.value }}</strong><span>downloads</span></div>
  </div>
</div>

As a private investor, the amount of information you can find on the internet is rather daunting. With millions of companies and derivatives on the market, it is hard to understand what types of companies or ETFs are available. The most traded companies and ETFs are easy to find because they are known to the public (for example, Microsoft, Tesla, S&P 500 ETF or an All-World ETF), but what else is out there is often unknown.

**This is why I created the Finance Database**, a database featuring 300,000+ symbols containing Equities, ETFs, Indices, Currencies and Cryptocurrencies, plus the Funds and Money Markets it held until October 2026. It allows you to obtain a broad overview of sectors, industries, types of investments and much more, entirely for free. Everything is stored in CSV files that anyone can read and edit, so the database grows and improves through the community.

The database is explicitly _not_ meant to provide up-to-date fundamentals or stock data, as those are easy to obtain (with the help of this database) through the [Finance Toolkit](/projects/financetoolkit). Instead, it shows which products exist in each country, industry and sector and gives the most essential information about each of them. With this information, you can analyze specific areas of the financial world or find a product that is otherwise hard to find. By using both, it is possible to do a fully-fledged competitive analysis with the tickers found in the Finance Database loaded into the Finance Toolkit.

## Installation

Before installation, consider starring the project on GitHub which helps others find the project as well.

<a href="https://github.com/JerBouma/FinanceDatabase" target="_blank"><img width="1353" alt="image" src="https://github.com/JerBouma/FinanceDatabase/assets/46355364/4132edde-72f9-4e32-adfe-8872207f46ff"></a>

The database is used through the [Finance Toolkit](/projects/financetoolkit), version 2.5.0 or higher (Python 3.11 or newer). It finds the instruments in this database and analyses them in the same package:

```bash
pip install "financetoolkit>=2.5.0" -U
```

Then within Python use:

```python
from financetoolkit import Discovery

discovery = Discovery()
```

No API key is needed to search and filter the database. Each asset class is downloaded once and kept on your computer, see [Questions & Answers](#questions--answers) for how that works. If you use the `financedatabase` package, see [Moving from the financedatabase Package](#moving-from-the-financedatabase-package).

## Functionality
{: .heading-as-h1}
This section is an introduction to the Finance Database. Search and filter the database in your browser with the Database Explorer, then use the same selection in two ways: copy it as Python code (the Finance Toolkit, explained below), or ask for it in plain English through the [MCP server](/projects/financedatabase/mcp) from Claude, ChatGPT or any MCP client.

<div class="hp-actions"><a href="/projects/financedatabase/explorer" class="hp-btn hp-btn--primary"><i class="fas fa-magnifying-glass" aria-hidden="true"></i> Open the Database Explorer</a><a href="/projects/financedatabase/mcp" class="hp-btn hp-btn--ghost"><i class="fas fa-plug" aria-hidden="true"></i> Connect the MCP server</a></div>

A basic example is shown below. Every code snippet in the sections that follow builds on this same `discovery` instance.

```python
from financetoolkit import Discovery

discovery = Discovery()

# Find an instrument by its name, symbol or identifier
discovery.search_instruments("ASML", limit=5)
```

Which returns the best match first:

| Symbol   | Name                      | Asset Class   | Currency   | Exchange   |
|:---------|:--------------------------|:--------------|:-----------|:-----------|
| ASML     | ASML Holding N.V.         | stocks        | USD        | NMS        |
| ASMH     | ASML Holding NV ADRhedged | etfs          | USD        | PCX        |
| ASML.AS  | ASML Holding N.V.         | stocks        | EUR        | AMS        |
| ASMLF    | ASML Holding N.V.         | stocks        | USD        | PNK        |
| ASME.F   | ASML Holding N.V.         | stocks        | EUR        | FRA        |

An ISIN, CUSIP, FIGI, LEI or CIK works as well, such as `discovery.search_instruments("NL0010273215")`. Below the actively listed equities are counted per sector.

{% include ft-chart.html id="sectors" src="/assets/data/financedatabase-charts.json" label="Actively listed equities per sector" %}

These are the functions that use the database:

| Function | What it does |
|:--|:--|
| `search_instruments` | Finds an instrument by name, symbol or identifier |
| `get_stock_list` | Lists equities by sector, industry, country, exchange and size |
| `get_etf_list` | Lists ETFs by category, provider and exchange |
| `get_index_list` | Lists indices by category and exchange |
| `get_crypto_list` | Lists cryptocurrencies by coin and currency |
| `get_forex_list` | Lists currency pairs by base and quote currency |
| `get_instrument_categories` | Shows which values a filter can take, and how many instruments each has |
| `get_instrument_profile` | Shows the description, classification and identifiers of an instrument |
| `get_listings` | Lists every exchange an equity or ETF trades on |
| `get_similar_stocks` | Finds companies in the same industry and of a similar size |

Three things work the same in all of the lists:

- **Lists of values.** Every filter accepts a single value or a list, e.g. `country=["Netherlands", "Belgium"]`, returning the entries that match any of them.
- **`primary_only` and `include_delisted`.** A company is often listed on many exchanges. For equities and ETFs, `primary_only=True` keeps only the primary listing. Delisted symbols are left out unless you pass `include_delisted=True`.
- **`show_columns`.** Keeps only the columns you name, e.g. `show_columns=["Name", "ISIN"]`.

### Exploring the Options

With `get_instrument_categories`, you see which values a filter can take and how many instruments each of them has. For example, the industries of the financial companies in the Netherlands:

```python
# Show the industries of financial companies in the Netherlands
discovery.get_instrument_categories(
    "stocks",
    category="industry",
    sector="Financials",
    country="Netherlands",
)
```

Which returns:

| Industry                     |   Instruments |   Share |
|:-----------------------------|--------------:|--------:|
| Banks                        |            41 |  0.3417 |
| Capital Markets              |            32 |  0.2667 |
| Insurance                    |            28 |  0.2333 |
| Payments & Specialty Finance |            18 |  0.15   |
| Consumer Lending             |             1 |  0.0083 |

These are listings, so a company on ten exchanges counts ten times. In the chart below, each company is counted once.

{% include ft-chart.html id="options" src="/assets/data/financedatabase-charts.json" label="Financial companies in the Netherlands per industry" %}

Equities can be counted by `sector`, `industry_group`, `industry`, `country`, `market_cap_size` (Mega, Large, Mid, Small, Micro and Nano Cap), `exchange`, `market` and `currency`. **Try it in the [Database Explorer](/projects/financedatabase/explorer).**

### Selecting Equities

Given these options, it becomes possible to filter the database on the categories you are interested in. For example, the 'Insurance' companies in the 'United States', one row per company. The `sector` can be omitted here since the industry already implies 'Financials'.

```python
# Select the primary listings of insurance companies in the United States
discovery.get_stock_list(
    country="United States",
    industry="Insurance",
    primary_only=True,
)
```

This returns 120 companies, the largest first. A few of them and a selection of the columns are shown below.

| Symbol   | Name                               | Industry   | Exchange   | Market Cap Size   | ISIN         |
|:---------|:-----------------------------------|:-----------|:-----------|:------------------|:-------------|
| BRK-B    | Berkshire Hathaway Inc.            | Insurance  | NYQ        | Mega Cap          | US0846707026 |
| TRV      | Travelers Companies, Inc.          | Insurance  | NYQ        | Large Cap         | US89417E1091 |
| AIG      | American International Group, Inc. | Insurance  | NYQ        | Large Cap         | US0268747849 |
| AFL      | Aflac Incorporated                 | Insurance  | NYQ        | Large Cap         | US0010551028 |
| ALL      | The Allstate Corporation           | Insurance  | NYQ        | Large Cap         | US0200021014 |

Without `primary_only=True`, the same query returns 444 listings on 21 exchanges, because every exchange a company trades on is shown by default. The primary listing of a company is its listing on the main exchange of its home market, or without one its listing on the largest main exchange abroad. For ASML it is `ASML.AS` on Euronext Amsterdam, not `ASML` on NASDAQ or `ASMLF` over the counter.

To see where a company is listed, use `get_listings`:

```python
# Show every exchange ASML trades on
discovery.get_listings("ASML.AS", show_columns=["Name", "Currency", "Exchange", "Market"])
```

This gives 15 listings, of which the first five are:

| Symbol   | Name              | Currency   | Exchange   | Market                   |
|:---------|:------------------|:-----------|:-----------|:-------------------------|
| ASML.AS  | ASML Holding N.V. | EUR        | AMS        | Euronext Amsterdam       |
| ASML     | ASML Holding N.V. | USD        | NMS        | NASDAQ Global Select     |
| ASMLF    | ASML Holding N.V. | USD        | PNK        | OTC Markets              |
| ASME.F   | ASML Holding N.V. | EUR        | FRA        | Frankfurt Stock Exchange |
| ASME.BE  | ASML Holding N.V. | EUR        | BER        | Berlin Stock Exchange    |

To select the listings on one exchange instead, filter on `exchange`, by its code ("AMS") or its name ("Euronext Amsterdam"). Here for the semiconductor companies in the Netherlands:

```python
# Select the semiconductor companies on Euronext Amsterdam
discovery.get_stock_list(
    country="Netherlands",
    industry="Semiconductors & Chip Equipment",
    exchange="Euronext Amsterdam",
    show_columns=["Name", "Market Cap Size", "ISIN"],
)
```

This gives the following three companies:

| Symbol   | Name                             | Market Cap Size   | ISIN         |
|:---------|:---------------------------------|:------------------|:-------------|
| ASML.AS  | ASML Holding N.V.                | Mega Cap          | NL0010273215 |
| ASM.AS   | ASM International N.V.           | Large Cap         | NL0000334118 |
| BESI.AS  | BE Semiconductor Industries N.V. | Large Cap         | NL0012866412 |

**Try it in the [Database Explorer](/projects/financedatabase/explorer).**

### Searching the Descriptions

If the categorization doesn't lead to the results you are looking for, `description` looks for words in the name and description of an instrument. All words have to be in there, in any order.

```python
# Find the companies that have to do with lithography
discovery.get_stock_list(description="lithography", primary_only=True)
```

This returns 28 companies, such as ASML, KLA Corporation (`KLAC`) and Canon (`7751.T`). Use `get_similar_stocks("ASML.AS")` to find the peers of a company, and `get_instrument_profile("ASML.AS")` for its full description, website and identifiers.

### Exploring Other Asset Classes

The other asset classes have a list of their own. For example, ETFs are selected on `category_group`, `category` and `family`.

```python
# Select the Fixed Income ETFs of Vanguard on Euronext Amsterdam
discovery.get_etf_list(
    category_group="Fixed Income",
    family="Vanguard Asset Management",
    exchange="AMS",
)
```

This returns 31 ETFs, of which a few are shown below with a selection of the columns:

| Symbol   | Name                                                    | Currency   | Category         | ISIN         |
|:---------|:--------------------------------------------------------|:-----------|:-----------------|:-------------|
| VECP.AS  | Vanguard EUR Corporate Bond UCITS ETF                   | EUR        | Corporate Bonds  | IE00BZ163G84 |
| VETY.AS  | Vanguard EUR Eurozone Government Bond UCITS ETF         | EUR        | Government Bonds | IE00BZ163H91 |
| VUTY.AS  | Vanguard USD Treasury Bond UCITS ETF                    | EUR        | Treasury Bonds   | IE00BZ163M45 |
| VEMT.AS  | Vanguard USD Emerging Markets Government Bond UCITS ETF | EUR        | Emerging Markets | IE00BZ163L38 |
| VUDS.AS  | Vanguard US Treasury 1-3 Year Bond UCITS ETF USD Acc    | EUR        | Treasury Bonds   | IE000H3Q3AF6 |

And below all actively listed ETFs are divided over their category groups.

{% include ft-chart.html id="etfs" src="/assets/data/financedatabase-charts.json" label="Actively listed ETFs per category group" %}

The other lists work in the same way: `get_index_list(description="semiconductor")` finds semiconductor indices such as `^SOX`, `get_crypto_list(cryptocurrency="ETH")` shows the currencies Ethereum is quoted in and `get_forex_list(base_currency="EUR")` the currency pairs of the euro. **Try it in the [Database Explorer](/projects/financedatabase/explorer).**

### From Selection to Analysis

Every symbol in the database can be loaded into the rest of the [Finance Toolkit](/projects/financetoolkit), making it possible to do financial analysis on the instruments you've found.

To be able to get started, you need to obtain an API Key from FinancialModelingPrep. This gives access to 30+ years of financial statements, both annual and quarterly. Note that the Free plan is limited to 250 requests each day, 5 years of data and only features companies listed on US exchanges.

<div class="hp-actions" style="justify-content:center"><a href="/fmp" target="_blank" rel="noopener" class="hp-btn hp-btn--primary"><i class="fas fa-key" aria-hidden="true"></i> Obtain an API Key from FinancialModelingPrep</a></div>

Returning to the three semiconductor companies in the Netherlands:

```python
from financetoolkit import Toolkit

# Select the semiconductor companies on Euronext Amsterdam
dutch_semiconductor_companies = discovery.get_stock_list(
    country="Netherlands",
    industry="Semiconductors & Chip Equipment",
    exchange="Euronext Amsterdam",
)

# Load them into the Finance Toolkit
toolkit = Toolkit(
    dutch_semiconductor_companies.index.to_list(),
    api_key="FINANCIAL_MODELING_PREP_KEY",
)

# Obtain historical market data for all tickers
historical_data = toolkit.get_historical_data()

# Select the results for ASML
historical_data.xs("ASML.AS", axis=1, level=1)
```

For example, a portion of the historical data for ASML is shown below.

| date       |   Open |   High |    Low |   Close |   Adj Close |   Volume |   Dividends |   Return |   Cumulative Return |
|:-----------|-------:|-------:|-------:|--------:|------------:|---------:|------------:|---------:|--------------------:|
| 2026-11-10 | 1348   | 1382.4 | 1330.6 |  1361   |      1361   |   719569 |           0 |   0.0128 |              1.8496 |
| 2026-11-11 | 1390   | 1411.8 | 1368.6 |  1403.8 |      1403.8 |   664165 |           0 |   0.0314 |              1.9077 |
| 2026-11-12 | 1369.2 | 1384.8 | 1351   |  1376.8 |      1376.8 |   766995 |           0 |  -0.0192 |              1.871  |
| 2026-11-13 | 1360   | 1373.4 | 1325.2 |  1338.8 |      1338.8 |   699967 |           0 |  -0.0276 |              1.8194 |
| 2026-11-16 | 1325   | 1332   | 1289.4 |  1306.6 |      1306.6 |   704121 |           0 |  -0.0241 |              1.7756 |

And below the cumulative returns of ASM International, ASML and BE Semiconductor Industries are plotted, including the S&P 500 as benchmark.

{% include ft-chart.html id="toolkit" src="/assets/data/financedatabase-charts.json" label="Cumulative returns of ASM International, ASML and BE Semiconductor Industries against the S&P 500" %}

Now let's make it more advanced by calculating the profitability ratios for each company:

```python
# Collect all Profitability Ratios for all tickers
profitability_ratios = toolkit.ratios.collect_profitability_ratios()

# Select the results for ASML
profitability_ratios.loc["ASML.AS"]
```

For example, see some of the profitability ratios of ASML below.

|                                 |   2021 |   2022 |   2023 |   2024 |   2025 |
|:--------------------------------|-------:|-------:|-------:|-------:|-------:|
| Net Profit Margin               | 0.3161 | 0.2656 | 0.2844 | 0.2679 | 0.2942 |
| Income Before Tax Profit Margin | 0.371  | 0.3114 | 0.3365 | 0.3274 | 0.3558 |
| Effective Tax Rate              | 0.1479 | 0.1471 | 0.1548 | 0.1816 | 0.1732 |
| Return on Assets                | 0.2046 | 0.1691 | 0.2056 | 0.171  | 0.1938 |
| Return on Equity                | 0.4901 | 0.5935 | 0.7042 | 0.4743 | 0.5046 |

And below these and other profitability ratios of ASML, each with its latest value, the change over the period and its trend.

{% include ft-chart.html id="ratios" src="/assets/data/financedatabase-charts.json" label="Profitability ratios of ASML" %}

This works for the other asset classes too, such as the ETFs or cryptocurrencies you selected. **This is just a small snippet of what is available within the Finance Toolkit. For more information, see [the Finance Toolkit page](/projects/financetoolkit) or [the example Notebook](/projects/financetoolkit/getting-started).**

### Moving from the financedatabase Package

The `financedatabase` package is succeeded by the Finance Toolkit, which reads the same data. The package keeps working for existing code, but new features go to the Finance Toolkit.

| `financedatabase` | Finance Toolkit |
|:--|:--|
| `fd.Equities().select(...)` | `discovery.get_stock_list(...)` |
| `fd.ETFs().select(...)` | `discovery.get_etf_list(...)` |
| `fd.Indices().select(...)` | `discovery.get_index_list(...)` |
| `fd.Cryptos().select(...)` | `discovery.get_crypto_list(...)` |
| `fd.Currencies().select(...)` | `discovery.get_forex_list(...)` |
| `search(summary="...")` | `description="..."` in the lists |
| `search(name="...")`, `search(isin="...")` | `discovery.search_instruments("...")` |
| `show_options(...)` | `discovery.get_instrument_categories(...)` |
| `only_primary_listing=True` | `primary_only=True` |
| `exclude_delisted=False` | `include_delisted=True` |
| `market="Euronext Amsterdam"` | `exchange="Euronext Amsterdam"` |
| `market_cap="Large Cap"` | `market_cap_size="Large Cap"` |
| `selection.to_toolkit(api_key=...)` | `Toolkit(selection.index.to_list(), api_key=...)` |

The columns have other names too, such as `Name` instead of `name`. Searching with regular expressions or within one chosen column, Polars output, funds and money markets are not in the Finance Toolkit. For those, use the `financedatabase` package or read the files directly.

### Reading the Files Directly

The database is a set of files that any program can read. The folder [`database`](https://github.com/JerBouma/FinanceDatabase/tree/main/database){:target="_blank"} has the CSV files per exchange, and [`compression`](https://github.com/JerBouma/FinanceDatabase/tree/main/compression){:target="_blank"} one compressed CSV per asset class:

```python
import pandas as pd

equities = pd.read_csv(
    "https://raw.githubusercontent.com/JerBouma/FinanceDatabase/main/compression/equities.bz2",
    index_col=0,
    dtype=str,
    keep_default_na=False,
)
```

Keep `dtype=str` and `keep_default_na=False`, as otherwise a symbol such as `NA` is read as a missing value. The files `equities_listings.bz2` and `etfs_listings.bz2` say, per symbol, whether it is the primary listing and on how many exchanges it is listed.

## Questions & Answers
{: .heading-as-h1}
This section includes frequently asked questions. If you have any questions that are not answered here, consider creating an [Issue](https://github.com/JerBouma/FinanceDatabase/issues){:target="_blank"} or reach out to me via the contact details below.

> **How is the data obtained?**

The data is an aggregation of publicly available sources: the official listing directories that exchanges publish (such as Nasdaq Trader, HKEX, NSE, the Japan Exchange Group, ASX, TSX, Deutsche Börse Xetra, Euronext and SIX Swiss Exchange), open reference data (OpenFIGI, SEC EDGAR, GLEIF, the ISO 4217 currency lists, CoinGecko) and contributions from the community. I strictly maintain the rule that all data in this database must be freely accessible to everyone. Data requiring paid subscriptions is never included. Information that companies charge for is typically owned and maintained by those companies, making public sharing of such data a violation of their Terms of Service (ToS). However, publicly available data can be freely shared (read more about [the legality of web scraping](https://techcrunch.com/2022/04/18/web-scraping-legal-court/){:target="_blank"}). This database will always remain <u>completely free</u>.

> **What categorization method is used?**

Equities are classified in this database's own three levels: 11 sectors, which are divided into industry groups and then industries. Every valid combination is listed in [`scripts/categories.json`](https://github.com/JerBouma/FinanceDatabase/blob/main/scripts/categories.json){:target="_blank"}. The categories are curated by hand and from public sources, and the weekly update classifies new companies the same way. All categorizations in the database are independently developed and can be freely modified.

> **How can I find out which countries, sectors and/or industries exist within the database without needing to check the database manually?**

For this you can use `get_instrument_categories` of the Finance Toolkit, which lists the values of a filter with the number of instruments each has. See [Exploring the Options](#exploring-the-options) for more information.

> **When I try to collect data I notice that not all tickers return output, why is that?**

Some tickers are merely holdings of companies and therefore do not really have any data attached to them. Therefore, it makes sense that not all tickers return data. If you are still in doubt, search the ticker on Google to see if there is really no data available. If you can't find anything about the ticker, consider updating the database by visiting the [Contributing Guidelines](https://github.com/JerBouma/FinanceDatabase/blob/main/CONTRIBUTING.md){:target="_blank"}.

> **How is the database kept up to date?**

Every Sunday (and after every change to the database) an automated update runs on GitHub Actions:

| Asset class | What the weekly update does | Source |
|:--|:--|:--|
| **Equities** | Adds new listings on NASDAQ, NYSE and NYSE American and refreshes their market cap tiers; adds new equities in Hong Kong, India, Japan, Australia and Canada. A ticker that is replaced by a new one is marked delisted. Bonds, notes, warrants and other papers that are not company shares are kept out. | [US-Stock-Symbols](https://github.com/rreichel3/US-Stock-Symbols){:target="_blank"}, HKEX, NSE, JPX, ASX, TSX/TSXV |
| **ETFs** | Adds new ETFs in the United States, Hong Kong, India, Japan, Canada, Germany (Xetra), Euronext (Amsterdam, Paris, Brussels, Lisbon, Oslo) and Switzerland. A new line of an existing fund takes its name and categories; blank categories are filled from the fund's other listings or, where clearly decisive, from its name. | Nasdaq Trader, HKEX, NSE, JPX, TSX, Deutsche Börse, Euronext, SIX, Börse Frankfurt |
| **Cryptocurrencies** | Adds the coins in the top 500 by market cap against the usual quote currencies and removes coins that are no longer listed anywhere. | CoinGecko |
| **Currencies** | Adds new currencies (such as SLE or ZWG) with their usual pairs and removes withdrawn ones (such as HRK after Croatia adopted the euro). | ISO 4217 (SIX) |
| **Indices** | Adds the indices Euronext publishes and keeps the categories of ETF iNAVs in line with the index they track. | Euronext |

Each source is applied on its own, so a source that is unavailable or changes its format is skipped for that week without affecting the others, and implausible changes (such as a large share of market cap tiers changing at once) are not applied. Before anything is committed, the update is checked against the previous version of the database and undone if it would introduce duplicate symbols, symbols in two asset classes, changed columns or a large loss of rows. Delisted tickers are kept on purpose, marked as delisted, for historical research. The scripts and their rules are described in [scripts/README.md](https://github.com/JerBouma/FinanceDatabase/blob/main/scripts/README.md){:target="_blank"}.

Not everything can be automated. Classifications of existing companies, corporate events outside the automated sources (mergers, renames, migrations) and exchanges without a public listing directory still rely on the community. If you notice outdated information, please consider contributing through the [Contributing Guidelines](https://github.com/JerBouma/FinanceDatabase/blob/main/CONTRIBUTING.md){:target="_blank"}.

> **What happened to Funds and Money Markets?**

Since October 2026, funds and money markets are no longer maintained. Unlike exchange-listed instruments, mutual and money market funds have no public source that keeps them current worldwide, and the data had become outdated (many funds closed or merged, many new ones missing). Their files remain available as they are, also through `fd.Funds()` and `fd.Moneymarkets()` in the `financedatabase` package, but they are not part of the Finance Toolkit. Funds that trade on a stock exchange under a regular ticker, such as listed open-ended funds in China or listed funds on Euronext Amsterdam, were moved to the ETFs so they stay maintained and searchable.

> **Is the data downloaded every time I use it?**

No. The Finance Toolkit downloads each asset class the first time you use it, which can take up to half a minute for the equities. It keeps the data on your computer and refreshes it daily.

## Contributing
{: .heading-as-h1}
First of all, thank you for taking the time to contribute (or at least read the Contributing Guidelines)!

<div class="hp-actions"><a href="https://github.com/JerBouma/FinanceDatabase/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener" class="hp-btn hp-btn--ghost"><i class="fas fa-code-branch" aria-hidden="true"></i> Find the Contributing Guidelines</a></div>

The Finance Database serves the role of providing anyone with any type of financial product categorization entirely for free. To achieve this, it relies on community involvement to add, edit and remove tickers over time. This is made easy enough that anyone, even those with a lack of coding experience, can contribute because of the use of CSV files that can be manually edited with ease.

Below are those that made significant contributions to the project. Thank you!

| User              | Contribution |
| ----------------- | ------------ |
| [dokson](https://github.com/dokson){:target="_blank"} | Made very significant contributions to the quality of the database in #138, #139, #140, #141, #142, #143, #144, #145, #146 and #147, added the MIC column (#149), enriched the FIGIs and added 709 missing tickers (#150, #151) and fixed the CI workflows (#154). |
| [JonArnfred](https://github.com/JonArnfred){:target="_blank"} | Built the identifier validation that now checks every pull request (#159), filled missing share class FIGIs (#158), made the database workflow preserve CSV values exactly as written (#166) and fixed the test suite (#160). |
| [AlfaStake](https://github.com/AlfaStake){:target="_blank"} | Added ISIN codes for ETFs (#124) and corrected and enriched 229 equity ISINs (#126). |
| [pettijohn](https://github.com/pettijohn){:target="_blank"} | Added missing currencies and company names from SEC data (#135, #136). |
| [desaijimmy](https://github.com/desaijimmy){:target="_blank"} | Made changes to Equities dataset including the Split of Daimler to Mercedes-Benz and Daimler Trucks |
| [nindogo](https://github.com/nindogo){:target="_blank"} | Introduced a variety of new equities from the Nairobi Securities Exchange and introduced the country Kenya into the dataset. |
| [colin99d](https://github.com/colin99d){:target="_blank"} | Helped in the conversion of the Finance Database package to Object-Oriented, making the code much more efficient. |

## Contact
{: .heading-as-h1}
If you have any questions about the Finance Database or would like to share with me what you have been working on, feel free to reach out to me via:

- **Website**: [jeroenbouma.com](/)
- **LinkedIn:** https://www.linkedin.com/in/boumajeroen/
- **Email:** info@jeroenbouma.com

If you'd like to support my efforts, either help me out via the [Contributing Guidelines](https://github.com/JerBouma/FinanceDatabase/blob/main/CONTRIBUTING.md){:target="_blank"} or [Sponsor Me](https://github.com/sponsors/JerBouma){:target="_blank"}.

[![Star History Chart](https://star-history.dera.page/svg?repos=JerBouma/FinanceDatabase&type=Date){: width="800" height="533"}](https://star-history.dera.page/#JerBouma/FinanceDatabase&Date){:target="_blank"}

{% include ft-charts-script.html %}

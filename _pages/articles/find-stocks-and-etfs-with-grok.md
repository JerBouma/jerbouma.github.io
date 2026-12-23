---
title: How to Find and Analyze Stocks and ETFs with Grok
seo_title: "Find and Analyze Stocks and ETFs with Grok"
date: 2027-04-27 15:00:00 +0200
last_modified_at: 2027-02-24
permalink: /articles/find-stocks-and-etfs-with-grok
excerpt: "UniCredit's shares returned 691% from the end of 2021 while its return on equity went from 3.4% to 16.9%. Connect the free Finance Database MCP server to Grok to find every stock, ETF, index or crypto that fits a question, then the Finance Toolkit MCP server to analyze them, in one conversation."
description: "Use Grok as a stock and ETF screener: find 300,000+ instruments with the free Finance Database MCP server, then analyze them with the Finance Toolkit."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [MCP Server, Finance How-to]
share: true
image: /assets/images/projects/FinanceDatabaseMCP.jpg
standfirst: "With a database connected, Grok can look up which stocks belong in a peer group, which listing a FIGI points to and which version of an index you are looking at. Six questions show what comes back when it searches first and then calculates."
key_points:
  - "The Finance Database MCP server searches 300,000+ stocks, ETFs and indices by name, ISIN, CUSIP or FIGI, with every company in one of 11 sectors, 25 industry groups and 75 industries. It needs no key and no sign-in."
  - "With the Finance Toolkit server next to it, one question found Europe's large banks and showed that all thirteen more than doubled since the end of 2021, with UniCredit up 691% as its return on equity rose from 3.4% to 16.9%."
  - "xAI lists connectors for all Grok users, although on Grok Business and Enterprise a team admin has to add them first. The Finance Toolkit server also needs a Financial Modeling Prep key."
cover:
  image: /assets/images/articles/find-stocks-and-etfs-with-grok/cover.jpg
  alt: "A crowded trading floor seen from above, with hundreds of men in suits and straw hats around a round railing in the middle of an arched hall."
  credit: "La Bourse, la corbeille, Agence Rol, 1924, Bibliothèque nationale de France, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:La_Bourse,_la_corbeille_-_btv1b53130911p.jpg"
  creator: "Agence Rol"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
From the end of 2021 to December 2026, UniCredit's shares returned 691%. In the same years its return on equity, the profit it makes on its shareholders' money, went from 3.4% to 16.9%. Investors first paid half of its book value (what the accounts say belongs to the shareholders) and later 1.7 times that value. Grok can find plenty of posts about European banks, but to compare UniCredit with the others it needs a full list of Europe's large banks with their home listings, and what each of them earns on its equity. That list has to be built and the numbers have to be calculated.

The [Finance Database MCP server](/projects/financedatabase/mcp) builds the list. It searches the [Finance Database](/projects/financedatabase), 300,000+ stocks, ETFs, indices and (crypto)currencies, by name or by ISIN, CUSIP or FIGI, which are codes that identify a security. It is free and hosted, and you can use it without an API key or a sign-in. Every company sits in one of 11 sectors, 25 industry groups and 75 industries, and every ETF has a category and an issuer, so 'Europe's large banks' becomes one filter.

Next to that, there is the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which does the calculations on what the database finds: returns on equity, margins, valuations, drawdowns, volatility and correlations. An MCP server is a service that gives an AI assistant extra tools. This article adds both servers to Grok and works through six questions that use them in that order, first the search and then the analysis. It is the Grok edition of [the Claude version of this guide](/articles/find-stocks-and-etfs-with-claude), with six new questions.

<div class="ca-strip">
  <div><strong>2 connectors</strong><span>one to find, one to analyze, in the same chat</span></div>
  <div><strong>300,000+</strong><span>stocks, ETFs, indices, currencies and cryptos to search</span></div>
  <div><strong>1400+</strong><span>financial methods to run on what you find</span></div>
  <div><strong>Free</strong><span>hosted servers, open-source code</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free, hosted and open source</p>
  <p>One URL gives Grok, Claude, ChatGPT, Gemini and other AI assistants a searchable, categorized database of 300,000+ financial instruments, with no API key needed. Add the Finance Toolkit server next to it to analyze the results.</p>
  <p class="article-cta__actions"><a href="/projects/financedatabase/mcp" class="hp-btn hp-btn--primary">Explore the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financedatabase/mcp#installation" class="hp-btn hp-btn--ghost">Install guide</a></p>
</div>

## What You Need

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-comments" aria-hidden="true"></i><p class="ca-card-title">A Grok account</p><p>Connectors work on every Grok account. On Grok Business and Enterprise, a team admin has to add a connector before members can use it.</p></div>
  <div><i class="ca-icon fas fa-magnifying-glass" aria-hidden="true"></i><p class="ca-card-title">The Finance Database server</p><p>For the search. It is free and open source, so it needs no API key, no account and no sign-in.</p></div>
  <div><i class="ca-icon fas fa-calculator" aria-hidden="true"></i><p class="ca-card-title">The Finance Toolkit server</p><p>For the analysis. It needs a <a href="/fmp" target="_blank">Financial Modeling Prep</a> key; the free plan is enough to start.</p></div>
</div>

Connectors are set up on grok.com. A custom connector has to be reachable over the internet, which both hosted servers are, so there is no tunnel or local setup involved.

Both servers also install locally with one `uvx` command, which is described on the [Finance Database](/projects/financedatabase/mcp#local-clients) and [Finance Toolkit](/projects/financetoolkit/mcp#local-clients) server pages. Grok's connectors only accept a public URL though, so the local route is for other clients.

## Connecting Grok

Grok adds an MCP server as a custom connector. You add two of them on grok.com, one for each server:

1. Open [Connectors](https://grok.com/connectors){:target="_blank"}, click **New Connector** and choose **Custom**.
2. Paste the URL of the Finance Database server, and name it *Finance Database* when the form asks for a name. It needs no key, so there is nothing to sign in to:

    ```
    https://financedatabase.jeroenbouma.com/mcp
    ```

3. Click **New Connector** and **Custom** again, and paste the URL of the Finance Toolkit server:

    ```
    https://financetoolkit.jeroenbouma.com/mcp
    ```

4. Complete the sign-in of the Finance Toolkit. A browser window asks for your [FMP API key](/fmp){:target="_blank"}; enter it once.
5. Start a new chat and ask your question. Grok finds the tools of both servers and uses them when your question needs them.
{: .ca-steps}

The Finance Database server follows the database itself, which is updated every week, so the lists stay current without anything to update on your side.

On Grok Business and Enterprise there is one step before this. A team admin with **Team Read-Write** permissions opens [console.x.ai](https://console.x.ai){:target="_blank"}, goes to **Grok Business → Connectors**, clicks **+ Add Connector**, selects **Other** and enters each URL. Members then connect on grok.com as above, each with their own FMP key. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp#remote-grok) page keeps the Grok steps current when its menus change.

## Connecting Through the xAI API

If you build on Grok yourself, the xAI API can call both servers from one request, which xAI calls [remote MCP tools](https://docs.grok.com/docs/guides/tools/remote-mcp-tools){:target="_blank"}. The Finance Database needs nothing more than its URL. The Finance Toolkit has no browser for the sign-in here, so the FMP key goes along in a header that the server reads. In a terminal, with your xAI key in `XAI_API_KEY`:

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Find the large US homebuilders and compare their operating margins since 2019.",
    "tools": [
      {
        "type": "mcp",
        "server_url": "https://financedatabase.jeroenbouma.com/mcp",
        "server_label": "finance-database",
        "allowed_tools": ["equities", "etfs", "indices", "search_instruments"]
      },
      {
        "type": "mcp",
        "server_url": "https://financetoolkit.jeroenbouma.com/mcp",
        "server_label": "finance-toolkit",
        "allowed_tools": ["profitability", "valuation", "market_data", "risk", "performance"],
        "headers": {"x-fmp-api-key": "FINANCIAL_MODELING_PREP_KEY"}
      }
    ]
  }'
```

Without `allowed_tools`, every tool of both servers goes into the model's context, so naming the ones a question needs keeps the request smaller. The FMP key travels with each request through xAI to the server, so treat the script like any other place where you keep a key.

## What You Can Ask

Below are six real questions, and each dashboard is the data the two servers return for that question, run on December 11, 2026, with prices up to December 10. **The question is what you type, the charts are the data that comes back.** Each one starts with a search in the Finance Database that builds the group and continues with several Finance Toolkit calculations on it, and the steps are listed under every question. Paste any of them into Grok as they are, or swap in your own country, sector or issuer.

<div class="ca-nav">
  <a href="#european-banks"><i class="fas fa-building-columns" aria-hidden="true"></i>Europe's banks</a>
  <a href="#homebuilders"><i class="fas fa-house" aria-hidden="true"></i>US homebuilders</a>
  <a href="#factor-etfs"><i class="fas fa-sliders" aria-hidden="true"></i>Factor ETFs</a>
  <a href="#crypto"><i class="fab fa-bitcoin" aria-hidden="true"></i>Seven cryptocurrencies</a>
  <a href="#figi-siemens-energy"><i class="fas fa-fingerprint" aria-hidden="true"></i>One FIGI</a>
  <a href="#nasdaq-100"><i class="fas fa-chart-area" aria-hidden="true"></i>The Nasdaq-100, five ways</a>
</div>

### Did Europe's banks earn their rally? {#european-banks}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find Europe's large banks with their home listings. How did the shares do since the end of 2021, and how much of it came from higher returns on equity and how much from a higher price to book?</p></div>
<div class="mcp-show__meta"><span><b>41</b> banks found</span><span><b>13</b> compared</span><span><b>8</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>equities</code><span>Finance Database: industry Banks, Large and Mega Cap, fourteen European countries, primary listings</span></li><li><code>equities</code><span>Finance Database: Deutsche Bank and Commerzbank on Xetra, HSBC and Barclays in London, for their home tickers</span></li><li><code>profitability</code><span>Return on equity, fiscal 2021 and 2025</span></li><li><code>valuation</code><span>Price to book, fiscal 2021 and 2025</span></li><li><code>market_data</code><span>Month-end prices with dividends since the end of 2021</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="grokfd-banks-return" src="/assets/data/article-charts.json" label="Total return of Europe's large banks since the end of 2021" %}</div>
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="grokfd-banks-value" src="/assets/data/article-charts.json" label="Price to book against return on equity" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="grokfd-banks-roe" src="/assets/data/article-charts.json" label="Return on equity of Europe's large banks in 2021 and 2025" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="grokfd-banks-book" src="/assets/data/article-charts.json" label="Price to book of Europe's large banks in 2021 and 2025" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The search returns 41 banks. Some only came up with a German or US listing, so four needed a second search for their home ticker. All thirteen I compared more than doubled since the end of 2021, dividends included: UniCredit returned 691%, BBVA 466% and Commerzbank 421%, and even the weakest, BNP Paribas and Nordea, returned 120% and 122%. At most of them, return on equity and price to book went up together. UniCredit's return on equity went from 3.4% in 2021 to 16.9% in 2025 and its price to book from 0.49 to 1.68, while BBVA earned 17.9% and traded at 2.01 times its book value at the end of 2025. The four still below book value then all earned 9.1% or less: BNP Paribas (0.72 times, 9.1%), Société Générale (0.76, 7.5%), Deutsche Bank (0.84, 7.9%) and Barclays (0.89, 8.3%). However, a low return doesn't always mean a low price, as Commerzbank trades at 1.20 times book on 7.7% and UBS at 1.69 times on 8.7%.</p></div>
<div class="ca-nums"><span><b>+691%</b>UniCredit since the end of 2021</span><span><b>3.4% → 16.9%</b>its return on equity</span><span><b>4 of 13</b>still below book value</span></div>
</div>

### Which homebuilder handled higher mortgage rates best? {#homebuilders}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find the large US homebuilders. How did their margins and returns on equity hold up since mortgage rates rose in 2022, what are they valued at, and how did the shares do against the S&amp;P 500 since the end of 2020?</p></div>
<div class="mcp-show__meta"><span><b>6</b> companies found</span><span><b>4</b> homebuilders</span><span><b>6</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>equities</code><span>Finance Database: industry Household Durables, United States, Large and Mega Cap, primary listings</span></li><li><code>profitability</code><span>Operating margin and return on equity, fiscal 2019 to 2025</span></li><li><code>valuation</code><span>Price to book, fiscal 2019 to 2025</span></li><li><code>market_data</code><span>Month-end prices with dividends since the end of 2020, plus SPY</span></li><li><code>risk</code><span>Maximum drawdown since January 2021</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="grokfd-homes-growth" src="/assets/data/article-charts.json" label="Value of 100 invested in the large US homebuilders and the S&P 500 since the end of 2020" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="grokfd-homes-business" src="/assets/data/article-charts.json" label="Operating margin and return on equity of the large US homebuilders" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="grokfd-homes-book" src="/assets/data/article-charts.json" label="Price to book of the large US homebuilders" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>Four of the six companies are homebuilders, and the other two are Lennar's class B shares and Somnigroup, a mattress maker. D.R. Horton and Lennar had their best operating margin, the share of revenue left after operating costs, in 2022, at 23.0% and 20.2%, and PulteGroup stayed between 21% and 22% from 2022 to 2024. By 2025 Lennar was down to 8.0% and D.R. Horton to 12.9%, while PulteGroup held 17.3%. Toll Brothers, the luxury builder, went the other way, from 11.6% in 2021 to 18.8% in 2024 and 15.7% in 2025. The shares show the same split. Since the end of 2020, Toll Brothers returned 239% and PulteGroup 203% with dividends, against 103% for the S&amp;P 500. Lennar returned only 13%, partly because its price data leaves out a spin-off, the shares in a new company that it handed to its shareholders. All four fell 41% to 59% at their worst, roughly twice the 24.5% of the S&amp;P 500.</p></div>
<div class="ca-nums"><span><b>23.0% → 12.9%</b>D.R. Horton operating margin, 2022 to 2025</span><span><b>+239%</b>Toll Brothers since the end of 2020</span><span><b>−58.8%</b>Lennar at its worst</span></div>
</div>

### Did any factor beat the market? {#factor-etfs}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Which iShares MSCI USA factor ETFs trade in the US? Compare momentum, quality, minimum volatility, value and size with SPY since the end of 2019, year by year, and check whether minimum volatility fell less.</p></div>
<div class="mcp-show__meta"><span><b>15</b> iShares MSCI USA funds</span><span><b>11</b> in the Factors category</span><span><b>5</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>etfs</code><span>Finance Database: "iShares MSCI USA" in the name, US dollars, US exchanges, with their category</span></li><li><code>market_data</code><span>Month-end prices with distributions since the end of 2019</span></li><li><code>market_data</code><span>Calendar-year returns, 2020 to 2026</span></li><li><code>risk</code><span>Maximum drawdown since January 2020</span></li><li><code>volatility_models</code><span>Annualized volatility since January 2020</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="grokfd-factors-growth" src="/assets/data/article-charts.json" label="Value of 100 invested in five iShares factor ETFs and SPY since the end of 2019" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="grokfd-factors-years" src="/assets/data/article-charts.json" label="Calendar-year returns of the factor ETFs and SPY" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="grokfd-factors-risk" src="/assets/data/article-charts.json" label="Total return against maximum drawdown of the factor ETFs" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>None of the five beat SPY, a fund that tracks the S&P 500, over seven years. Quality came closest, with 140.0% against 140.4%, and value followed with 137.4%. Momentum returned 119.2%, size 98.0% and minimum volatility 71.6%, about half of SPY. Minimum volatility did what its name says over the whole period. Its volatility, a measure of how much the price swings, was 16.2% a year against 20.1% for SPY, and in 2022 it lost 9.4% where SPY lost 18.2%. In the worst fall, the crash of early 2020, it didn't help: the minimum volatility fund (USMV) fell 33.1% from its peak and SPY 33.7%. Value had the weakest start and the strongest finish. It returned −0.2% in 2020, when SPY returned 18.3%. In 2025 it returned 32.7% against 17.7% for SPY, and in 2026 to December 10 it returned 32.3% against 4.0%.</p></div>
<div class="ca-nums"><span><b>140.0% vs 140.4%</b>quality vs SPY since 2019</span><span><b>−33.1% vs −33.7%</b>worst fall, minimum volatility vs SPY</span><span><b>+32.3% vs +4.0%</b>value vs SPY in 2026</span></div>
</div>

### Does owning several cryptocurrencies spread the risk? {#crypto}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find bitcoin, ether, Solana, XRP, BNB, Dogecoin and Cardano quoted in US dollars. How did each do since the end of 2022, year by year and against its worst fall, and how closely do they move with bitcoin?</p></div>
<div class="mcp-show__meta"><span><b>705</b> crypto pairs in US dollars</span><span><b>7</b> compared</span><span><b>7</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>cryptos</code><span>Finance Database: the seven cryptocurrencies, quoted in US dollars</span></li><li><code>market_data</code><span>Month-end prices since the end of 2022, and calendar-year returns</span></li><li><code>risk</code><span>Maximum drawdown since January 2023</span></li><li><code>performance</code><span>Correlation of weekly returns since January 2023</span></li><li><code>volatility_models</code><span>Annualized volatility since January 2023</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="grokfd-crypto-return" src="/assets/data/article-charts.json" label="Total return and maximum drawdown of seven cryptocurrencies since the end of 2022" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="grokfd-crypto-corr" src="/assets/data/article-charts.json" label="Correlation of weekly returns of seven cryptocurrencies" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="grokfd-crypto-years" src="/assets/data/article-charts.json" label="Calendar-year returns of bitcoin, ether, Solana and XRP" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>Since the end of 2022, Solana returned 482% and bitcoin 184%, while ether gained 21% and Dogecoin and Cardano lost 33% and 49%. Year by year the seven moved far more alike. All of them rose in 2023, all but BNB fell in 2025, and in 2026 to December 10 all seven lost between 46% (bitcoin) and 63% (Cardano). A correlation measures how closely two prices move together, with 1 meaning fully in step. Using weekly returns, ether's correlation with bitcoin was 0.78 and that of Solana and Dogecoin 0.71. XRP was the most independent at 0.56. Bitcoin was the calmest of the seven, with a volatility of 47.6% a year and a worst fall of 65.5%. Dogecoin and Cardano lost 90% at their worst.</p></div>
<div class="ca-nums"><span><b>+482% vs +184%</b>Solana vs bitcoin since 2022</span><span><b>0.78</b>ether and bitcoin correlation</span><span><b>7 of 7</b>lower in 2026</span></div>
</div>

### Which company is behind this FIGI? {#figi-siemens-energy}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>A research note lists FIGI BBG00XLWSW84. Which company is it, where else does it trade, and how did it do since it listed in September 2020 compared with Siemens and Vestas? Compare their revenue growth and operating margins.</p></div>
<div class="mcp-show__meta"><span><b>1</b> listing of the FIGI</span><span><b>11</b> matches by name</span><span><b>8</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>search_instruments</code><span>Finance Database: the FIGI, which points to one listing</span></li><li><code>search_instruments</code><span>Finance Database: the composite FIGI, the German listings together</span></li><li><code>search_instruments</code><span>Finance Database: "Siemens Energy" and "Vestas Wind", every listing with its exchange and currency</span></li><li><code>market_data</code><span>Month-end prices with dividends since the end of September 2020</span></li><li><code>risk</code><span>Maximum drawdown since October 2020</span></li><li><code>market_data</code><span>Revenue from the income statement, fiscal 2020 to 2025</span></li><li><code>profitability</code><span>Operating margin, fiscal 2020 to 2025</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="grokfd-energy-growth" src="/assets/data/article-charts.json" label="Value of 100 invested in Siemens Energy, Siemens and Vestas since September 2020" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="grokfd-energy-business" src="/assets/data/article-charts.json" label="Revenue growth and operating margin of Siemens Energy, Siemens and Vestas" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The FIGI belongs to one listing: Siemens Energy on Xetra. Its composite FIGI, one code for its listings in a country, covers the five German exchanges, and a search by name adds Hanover, Vienna, Mexico City and two US over-the-counter lines, next to Siemens Energy India, a separate company listed in Mumbai. Since the end of September 2020, 100 in Siemens Energy became 550 with dividends, against 288 for Siemens and 80 for Vestas. On the way there, the 100 had shrunk to 37 by October 2023, while its wind turbine business was making losses. That was a fall of 79.5% from its peak. The results explain little of the difference with Siemens. Siemens Energy's revenue grew 42% from fiscal 2020 to 2025, about the same as Siemens' 43%. Its operating margin was negative in every year until fiscal 2025, when it reached 4.0%, against 11.5% for Siemens. So the shares rose on the turnaround well before it showed in the margin.</p></div>
<div class="ca-nums"><span><b>550 vs 288</b>100 in Siemens Energy vs Siemens since 2020</span><span><b>37</b>its low, in October 2023</span><span><b>4.0%</b>its first positive operating margin, fiscal 2025</span></div>
</div>

### Which Nasdaq-100 are you looking at? {#nasdaq-100}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find the Nasdaq-100 with its total return, equal weight, technology and ex-technology versions. Compare them since the end of 2015, year by year. How much of the index's return came from its largest companies?</p></div>
<div class="mcp-show__meta"><span><b>136</b> indices with "Nasdaq-100" in the name</span><span><b>5</b> versions compared</span><span><b>11</b> years</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>indices</code><span>Finance Database: "Nasdaq-100" in the name, from currency versions to sector and target variants</span></li><li><code>market_data</code><span>Month-end levels of ^NDX, ^XNDX, ^NDXE, ^NDXT and ^NDXX since the end of 2015</span></li><li><code>market_data</code><span>Calendar-year returns, 2016 to 2026</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="grokfd-nasdaq-growth" src="/assets/data/article-charts.json" label="Five versions of the Nasdaq-100 since the end of 2015" %}</div>
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="grokfd-nasdaq-years" src="/assets/data/article-charts.json" label="Calendar-year returns of four versions of the Nasdaq-100" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>Since the end of 2015, 100 in the Nasdaq-100 became 566 on its price and 625 with dividends. With the same weight for every company it became 355, so the largest companies did far better than the average one. The sector versions, which also weight equally, show where the return came from: 100 in the index's technology companies became 611, and 100 in the other companies 244. The gap between the index and its equal-weight version also differs a lot from year to year. In 2024 the index returned 24.9% while its equal-weight version returned 6.3% and its technology companies, weighted equally, 7.1%, so a handful of the largest names carried that year. In 2022 it went the other way for the non-technology companies, which lost 13.5% while the index lost 33.0%. In 2026, up to December 10, the equal-weight version was ahead of the index, 7.6% against 2.9%.</p></div>
<div class="ca-nums"><span><b>566 vs 355</b>the index vs equal weight since 2015</span><span><b>611 vs 244</b>tech vs the rest, equal weight</span><span><b>24.9% vs 6.3%</b>index vs equal weight in 2024</span></div>
</div>

Every list comes from the open [Finance Database](/projects/financedatabase) and every number from a documented [Finance Toolkit](/projects/financetoolkit/docs) method, so you can check both. The Finance Toolkit server answers many more questions on its own, from telecom debt to the Taylor rule, in [How to Connect Grok to Live Financial Data for Stock Analysis](/articles/connect-grok-to-financial-data). The [Playground](/projects/mcp-chat?server=fd) has the answers the Finance Database server gave to many more searches.

<div class="article-cta">
  <p class="article-cta__title">Ask your own questions</p>
  <p>These six examples use a fraction of what the two servers can do together. Add them to Grok and ask for any market, sector, issuer or fund, and then for the numbers behind it.</p>
  <p class="article-cta__actions"><a href="/projects/financedatabase/mcp" class="hp-btn hp-btn--primary">Connect the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/mcp#remote-grok" class="hp-btn hp-btn--ghost">Finance Toolkit server</a></p>
</div>

## Tips for Better Answers

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-database" aria-hidden="true"></i><p class="ca-card-title">Ask for the database</p><p>Grok can also search the web and X. "Search the Finance Database" or "calculate it" keeps the list and the numbers from the servers.</p></div>
  <div><i class="ca-icon fas fa-building-columns" aria-hidden="true"></i><p class="ca-card-title">Name the exchange</p><p>Most large companies have many listings. "Home listings only" or "on Xetra" gets you the ticker you will actually use.</p></div>
  <div><i class="ca-icon fas fa-ruler" aria-hidden="true"></i><p class="ca-card-title">Use the size tiers</p><p>Market cap comes in tiers: Mega ($200B+), Large ($10B+), Mid ($2B+), Small ($300M+), Micro and Nano. "Large or Mega Cap" is a quick way to cut a long list.</p></div>
  <div><i class="ca-icon fas fa-list-ul" aria-hidden="true"></i><p class="ca-card-title">Ask what exists first</p><p>"Which industries are there in Financials?" shows the exact categories before you filter on one.</p></div>
  <div><i class="ca-icon fas fa-fingerprint" aria-hidden="true"></i><p class="ca-card-title">Use identifiers</p><p>A FIGI points to one listing and a composite FIGI to all of them in one country. An ISIN or CUSIP from a statement works too.</p></div>
  <div><i class="ca-icon fas fa-arrow-down-wide-short" aria-hidden="true"></i><p class="ca-card-title">Ask for the count</p><p>Answers come 25 rows at a time. Ask how many there are in total before you trust a list to be complete.</p></div>
</div>

## Not a Grok User?

Both servers work with any MCP-compatible client. The links below go to the steps for the Finance Database; the [Finance Toolkit MCP server](/projects/financetoolkit/mcp#installation) page has the same steps for the Finance Toolkit, including where to enter your FMP key:

<div class="ca-clients">
  <a href="/articles/find-stocks-and-etfs-with-claude"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/find-stocks-and-etfs-with-chatgpt"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/find-stocks-and-etfs-with-gemini"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financedatabase/mcp#remote-vs-code"><i class="fab fa-microsoft" aria-hidden="true"></i>VS Code and GitHub Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financedatabase/mcp#remote-cursor"><i class="fas fa-i-cursor" aria-hidden="true"></i>Cursor<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financedatabase/mcp#remote-codex"><i class="fas fa-code" aria-hidden="true"></i>Codex CLI<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

If you would rather skip the assistant, the [Finance Database](/projects/financedatabase) Python package gives you the same data in pandas with `pip install financedatabase`. Corrections for wrong classifications and missing symbols are welcome as an issue or pull request on [GitHub](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}.

{% include ft-charts-script.html %}

---
title: How to Find and Analyze Stocks and ETFs with ChatGPT
seo_title: "Find and Analyze Stocks and ETFs with ChatGPT"
date: 2027-01-05 15:00:00 +0100
last_modified_at: 2027-01-02
permalink: /articles/find-stocks-and-etfs-with-chatgpt
excerpt: "ChatGPT names a handful of bitcoin ETFs from memory, while 73 funds with bitcoin in their name trade on the US exchanges. Connect the free Finance Toolkit MCP server to find every stock, ETF or index that fits a question and analyze them in the same conversation."
description: "Use ChatGPT as a stock and ETF screener: find 300,000+ instruments and analyze them with the free Finance Toolkit MCP server."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [MCP Server, Finance How-to]
share: true
image: /assets/images/projects/FinanceDatabaseMCP.jpg
standfirst: "A list from memory misses most of what trades. Six questions show what comes back when ChatGPT can search a database of 300,000+ instruments and then calculate on what it finds."
key_points:
  - "The Finance Toolkit MCP server searches 300,000+ stocks, ETFs and indices by name or ISIN, with every company in one of 11 sectors, 25 industry groups and 75 industries."
  - "The same server does the analysis: one question found 73 bitcoin funds on the US exchanges and showed that the 2x fund lost 71% over a period in which bitcoin itself ended 1% higher."
  - "It connects on a free ChatGPT account, with Codex as a second route, and needs a Financial Modeling Prep key, for which the free plan is enough to start."
cover:
  image: /assets/images/articles/find-stocks-and-etfs-with-chatgpt/cover.jpg
  alt: "A man in a blue robe leans over a chart on a table, dividers in his hand, and looks up towards the window."
  credit: "The Geographer, Johannes Vermeer, 1669, Städel Museum, Frankfurt am Main, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:J._VERMEER_-_El_ge%C3%B3grafo_(Museo_St%C3%A4del,_Fr%C3%A1ncfort_del_Meno,_1669).jpg"
  creator: "Johannes Vermeer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
On the US exchanges, 73 funds carry bitcoin in their name. Most investors could name three or four of them, and a language model that answers from memory doesn't do much better, since it knows the large ones but can't tell which funds were launched or closed after it was trained. Of those 73, 29 sit in the Trading category, which holds the leveraged, short and option-income funds, and those behave very differently from bitcoin itself. From January 2024 to December 2026 bitcoin ended 1% higher, and the fund that promises twice its daily move lost 71%.

That count comes from a database, which ChatGPT doesn't have on its own. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp) (MCP is a standard way to give an AI assistant data and tools) lets ChatGPT search the [Finance Database](/projects/financedatabase), 300,000+ stocks, ETFs, indices and (crypto)currencies, by name or by ISIN. Every company sits in one of 11 sectors, 25 industry groups and 75 industries, and every ETF has a category and an issuer, so 'the large railroads of North America' becomes one filter.

The same server then takes the group it found and calculates margins, returns on capital, valuations, betas, drawdowns and holdings overlap for it. It is free and hosted. This article adds it to ChatGPT and works through six questions that start with the search and continue with the analysis. It is the ChatGPT edition of [the Claude version of this guide](/articles/find-stocks-and-etfs-with-claude), with six new questions.

<div class="ca-strip">
  <div><strong>1 plugin</strong><span>to find and to analyze, in the same chat</span></div>
  <div><strong>300,000+</strong><span>stocks, ETFs, indices, currencies and cryptos to search</span></div>
  <div><strong>1400+</strong><span>financial methods to run on what you find</span></div>
  <div><strong>Free</strong><span>hosted server, open-source code</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free, hosted and open source</p>
  <p>One URL gives ChatGPT, Claude, Cursor and other AI assistants a searchable, categorized database of 300,000+ financial instruments and 1400+ financial methods to analyze them with.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit/mcp" class="hp-btn hp-btn--primary">Explore the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/mcp#remote-chatgpt" class="hp-btn hp-btn--ghost">Install guide</a></p>
</div>

## What You Need

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-comments" aria-hidden="true"></i><p class="ca-card-title">A ChatGPT account</p><p>The free plan is enough. You add the plugin on chatgpt.com, and it then shows up in the phone app as well.</p></div>
  <div><i class="ca-icon fas fa-plug" aria-hidden="true"></i><p class="ca-card-title">The Finance Toolkit server</p><p>For the search and the analysis. It is free, hosted and open source.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>For company data, from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan is enough to start, and a search uses none of its requests.</p></div>
</div>

If you would rather run it yourself, the server also installs locally with one `uvx` command. The steps are on the [Finance Toolkit](/projects/financetoolkit/mcp#local-clients) server page. ChatGPT itself only connects to servers over a public URL, so the local route is for other clients.

## Connecting ChatGPT

The Finance Toolkit is in ChatGPT's plugin directory:

1. Open the [Finance Toolkit plugin](https://chatgpt.com/plugins/plugin_asdk_app_6b23ddd0d210819196d330324292a37e){:target="_blank"} and add it.
2. A browser window asks for your [FMP API key](/fmp){:target="_blank"}, which you only have to enter once.
3. Start a new chat, type `@` and select *Finance Toolkit*.
{: .ca-steps}

The database is updated every week and the server follows it, so the lists stay current and you don't have to update anything yourself.

In a Business, Enterprise or Edu workspace the admin decides which plugins you can use, so ask your admin if you can't add it. You can also [add the server by hand](/projects/financetoolkit/mcp#remote-chatgpt) with its URL, as a custom MCP server.

## Connecting Codex

Codex, OpenAI's coding agent for the terminal, connects to the same server with two commands. The first registers it:

```bash
codex mcp add finance-toolkit --url https://financetoolkit.jeroenbouma.com/mcp
```

The second opens the browser for the one-time FMP key step:

```bash
codex mcp login finance-toolkit
```

Start `codex` and the tools are available in every session.

## What You Can Ask

Below are six real questions, and each dashboard is the data the server returns for that question, run on December 11, 2026, with prices up to December 10. **The question is what you type, the charts are the data that comes back.** Each one starts with a search in the Finance Database that builds the group and continues with several Finance Toolkit calculations on it, and the steps are listed under every question. Paste any of them into ChatGPT as it is, or swap in your own country, sector or issuer.

<div class="ca-nav">
  <a href="#railroads-and-truckers"><i class="fas fa-train" aria-hidden="true"></i>Railroads and truckers</a>
  <a href="#european-defence"><i class="fas fa-shield-halved" aria-hidden="true"></i>Europe's defence stocks</a>
  <a href="#gold-miners"><i class="fas fa-mountain" aria-hidden="true"></i>Gold miners</a>
  <a href="#bitcoin-etfs"><i class="fab fa-bitcoin" aria-hidden="true"></i>Bitcoin ETFs</a>
  <a href="#three-isins"><i class="fas fa-file-invoice" aria-hidden="true"></i>Three ISINs</a>
  <a href="#dax-versions"><i class="fas fa-chart-area" aria-hidden="true"></i>The DAX, two ways</a>
</div>

### Do railroads or truckers earn more on their capital? {#railroads-and-truckers}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find the large railroads and truckers of the United States and Canada. Which one earns the most on the capital it has invested? Compare their operating margins since 2019, their return on invested capital, their valuation and how the shares did since the end of 2020.</p></div>
<div class="mcp-show__meta"><span><b>8</b> companies found</span><span><b>76</b> listings behind them</span><span><b>7</b> years of margins</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>discovery</code><span>Finance Database: industry Rail &amp; Road Transport, Large and Mega Cap, United States and Canada, primary listings</span></li><li><code>profitability</code><span>Operating margin and return on invested capital, fiscal 2019 to 2025</span></li><li><code>valuation</code><span>EV/EBITDA, fiscal 2025</span></li><li><code>market_data</code><span>Month-end prices with dividends since the end of 2020</span></li><li><code>risk</code><span>Maximum drawdown since January 2021</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-rail-capital" src="/assets/data/article-charts.json" label="Return on invested capital against operating margin of North American railroads and truckers" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-rail-margins" src="/assets/data/article-charts.json" label="Operating margins of North American railroads and truckers" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-rail-value" src="/assets/data/article-charts.json" label="EV/EBITDA against return on invested capital" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-rail-market" src="/assets/data/article-charts.json" label="Total return and maximum drawdown since the end of 2020" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The search returns five railroads and three truckers under one industry. The railroads keep 32% to 40% of their revenue as operating income, Union Pacific the most at 40.1%, and no trucker comes close to that. Return on invested capital, the profit earned on the money put into the business, gives another picture. Here Old Dominion, a trucker, comes first with 23.4%, against 15.4% at Union Pacific. Old Dominion is also the most expensive of the eight. Its enterprise value (shares plus net debt) is 19.0 times its EBITDA, the earnings before interest, tax, depreciation and amortisation, against 12.5 to 15.3 times for the railroads. For shareholders XPO, another trucker, did best: it returned 360% since the end of 2020, while the other seven returned 42% to 78%.</p></div>
<div class="ca-nums"><span><b>40.1%</b>Union Pacific operating margin</span><span><b>23.4% vs 15.4%</b>return on capital, Old Dominion vs Union Pacific</span><span><b>+360%</b>XPO since the end of 2020</span></div>
</div>

### How much of Europe's defence rally is a higher multiple? {#european-defence}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find Europe's large defence and aerospace companies with their home listings. How did the shares do since the end of 2021, what happened to their valuation and margins, and which ones fell the hardest along the way?</p></div>
<div class="mcp-show__meta"><span><b>12</b> companies found</span><span><b>23</b> listings on six exchanges</span><span><b>6</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>discovery</code><span>Finance Database: industry Aerospace &amp; Defense, Large and Mega Cap, eight European countries, primary listings</span></li><li><code>discovery</code><span>Finance Database: the same filter on the exchanges of Paris, Frankfurt (Xetra), Milan, London, Stockholm and Oslo, for the home ticker of each</span></li><li><code>market_data</code><span>Month-end prices with dividends since the end of 2021</span></li><li><code>valuation</code><span>EV/EBITDA, fiscal 2021 and 2025</span></li><li><code>profitability</code><span>Operating margin, fiscal 2021 to 2025</span></li><li><code>risk</code><span>Maximum drawdown since January 2022</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="gptfd-defence-return" src="/assets/data/article-charts.json" label="Total return of Europe's large defence and aerospace companies since the end of 2021" %}</div>
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="gptfd-defence-multiple" src="/assets/data/article-charts.json" label="EV/EBITDA of Europe's large defence and aerospace companies in 2021 and 2025" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-defence-margin" src="/assets/data/article-charts.json" label="EV/EBITDA against operating margin" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-defence-fall" src="/assets/data/article-charts.json" label="Maximum drawdown since January 2022" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>Six of the twelve returned more than 680% since the end of 2021, with Saab at the top at 1,201% and Rheinmetall among them. Airbus and MTU Aero Engines, which earn most of their money in civil aviation, roughly doubled. A large part of the rally is a higher price for the same earnings, a higher multiple. Rheinmetall went from 4.1 to 33.2 times EBITDA between 2021 and 2025, while its operating margin rose from 11% to 17%. Safran's multiple hardly changed. Rheinmetall, with one of the highest multiples, also fell the hardest along the way: at its worst it was 64.8% below its peak, against 20.7% for Thales.</p></div>
<div class="ca-nums"><span><b>+1,201%</b>Saab since the end of 2021</span><span><b>4.1x → 33.2x</b>Rheinmetall EV/EBITDA, 2021 to 2025</span><span><b>−64.8%</b>Rheinmetall, largest fall from a peak</span></div>
</div>

### Are gold miners a leveraged bet on gold? {#gold-miners}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find the large gold miners listed in New York and a fund that holds gold itself. Are the miners a leveraged bet on gold? Compare them since the end of 2020, year by year, with their beta to gold and their operating margins.</p></div>
<div class="mcp-show__meta"><span><b>28</b> miners and steelmakers found</span><span><b>6</b> gold producers compared</span><span><b>6</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>discovery</code><span>Finance Database: industry Mining &amp; Metals, Large and Mega Cap, NYSE and Nasdaq, with the business summaries; six gold producers taken from the 28</span></li><li><code>discovery</code><span>Finance Database: "SPDR Gold" in the name, US dollars, which gives GLD</span></li><li><code>market_data</code><span>Month-end prices with dividends since the end of 2020</span></li><li><code>market_data</code><span>Calendar-year returns, 2021 to 2026</span></li><li><code>performance</code><span>Beta of each miner's daily return to GLD since January 2021</span></li><li><code>profitability</code><span>Operating margin, fiscal 2021 to 2025</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-gold-growth" src="/assets/data/article-charts.json" label="Value of 100 invested in gold and three gold miners since the end of 2020" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-gold-beta" src="/assets/data/article-charts.json" label="Beta of six gold miners to gold" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-gold-years" src="/assets/data/article-charts.json" label="Calendar-year returns of gold, Newmont and Gold Fields" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-gold-margins" src="/assets/data/article-charts.json" label="Operating margins of six gold miners" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>From day to day they are, as every one of the six moves more than gold. Their beta, how far a share tends to move when gold moves 1%, runs from 1.44 for Newmont to 1.90 for AngloGold Ashanti and Gold Fields. Over the whole period it depends on the miner. Gold returned 90% since the end of 2020, Newmont 112% and Barrick 80%, less than the metal it digs up, while Gold Fields returned 399%. All of Newmont's gain came from 2025 on. In 2025 gold rose 63.7% and the share 172.8%, after three years in a row in which the share fell while gold never lost more than 1%. Newmont's operating margin also rose steeply after 2023, because the costs of a mine move far less than the gold price.</p></div>
<div class="ca-nums"><span><b>1.44 to 1.90</b>beta of the six miners to gold</span><span><b>+172.8% vs +63.7%</b>Newmont vs gold in 2025</span><span><b>+80% vs +90%</b>Barrick vs gold since the end of 2020</span></div>
</div>

### Is every bitcoin ETF a bet on bitcoin? {#bitcoin-etfs}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Which bitcoin ETFs trade on the US exchanges? Compare three that hold bitcoin, one that holds futures, a leveraged one and a short one with bitcoin itself since the spot funds started trading on 11 January 2024.</p></div>
<div class="mcp-show__meta"><span><b>73</b> funds found</span><span><b>29</b> in the Trading category</span><span><b>6</b> compared with bitcoin</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>discovery</code><span>Finance Database: "bitcoin" in the name, US dollars, listed on Nasdaq, NYSE Arca or Cboe BZX</span></li><li><code>discovery</code><span>Finance Database: bitcoin quoted in US dollars, BTC-USD</span></li><li><code>market_data</code><span>Weekly prices with distributions since 11 January 2024</span></li><li><code>performance</code><span>Calendar-year returns, 2024 to 2026</span></li><li><code>risk</code><span>Maximum drawdown since 11 January 2024</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="gptfd-bitcoin-growth" src="/assets/data/article-charts.json" label="Value of 100 invested in bitcoin and four bitcoin funds since 11 January 2024" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-bitcoin-return" src="/assets/data/article-charts.json" label="Total return of bitcoin and six bitcoin funds since 11 January 2024" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-bitcoin-years" src="/assets/data/article-charts.json" label="Calendar-year returns of bitcoin and three funds" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The two newer funds that hold bitcoin itself, IBIT and FBTC, did what they say. From 11 January 2024 to 10 December 2026 bitcoin ended 1.2% higher, and these two ended almost level with it. Over the same period the futures fund BITO, which holds contracts on bitcoin instead of the coin, lost 12.9%, and the older Grayscale trust GBTC lost 10.4%. Two funds aim for a multiple of bitcoin's move each day and start afresh the next day. Both lost money while bitcoin ended close to where it started: 71.0% for BITX, which aims for twice the move, and 35.3% for BITI, which aims for the opposite. In 2024 bitcoin doubled (+101.4%) and BITX returned 124.9%, well short of twice that.</p></div>
<div class="ca-nums"><span><b>+1.2%</b>bitcoin, January 2024 to December 2026</span><span><b>−71.0%</b>the 2x fund BITX</span><span><b>−35.3%</b>the short fund BITI</span></div>
</div>

### How different are three funds on one statement? {#three-isins}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>My statement lists three funds by ISIN: IE00B4L5Y983, IE00B5BMR087 and IE00B3RBWM25. What are they, where do they trade and how different are they really? Use the Amsterdam listings in euros since the end of 2019.</p></div>
<div class="mcp-show__meta"><span><b>3</b> funds behind the ISINs</span><span><b>32</b> listings</span><span><b>5</b> currencies</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>discovery</code><span>Finance Database: each ISIN, every listing with its exchange and currency</span></li><li><code>market_data</code><span>Month-end prices with dividends of IWDA.AS, CSPX.AS and VWRL.AS since the end of 2019</span></li><li><code>market_data</code><span>Calendar-year returns, 2020 to 2026</span></li><li><code>performance</code><span>Correlation of weekly returns since January 2020</span></li><li><code>risk</code><span>Maximum drawdown since January 2020</span></li><li><code>etf</code><span>Holdings overlap of the three funds</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="gptfd-isin-growth" src="/assets/data/article-charts.json" label="Value of 100 invested in three index funds since the end of 2019, in euros" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-isin-overlap" src="/assets/data/article-charts.json" label="Holdings overlap of the three funds" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-isin-years" src="/assets/data/article-charts.json" label="Calendar-year returns of the three funds in euros" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The three ISINs are the iShares Core MSCI World, the iShares Core S&amp;P 500 and the Vanguard FTSE All-World, with 32 listings between them in five currencies. Held together, they behave almost like one investment. The MSCI World and the All-World fund have 84% of their money in the same holdings at the same weight. The S&amp;P 500 fund has less in common with each of them, though still well over half. The correlation of their weekly returns is 0.97 to 0.995, where 1 means they move exactly in step. At their worst all three stood about a third below their peak. The main difference is how much each fund has in the United States. In euros, 100 at the end of 2019 became 251 in the S&amp;P 500 fund, 226 in MSCI World and 216 in the All-World fund. In only one full year, 2025, was that order fully reversed.</p></div>
<div class="ca-nums"><span><b>84%</b>overlap, MSCI World and FTSE All-World</span><span><b>0.97 to 0.995</b>correlation of weekly returns</span><span><b>251 vs 216</b>100 since 2019, S&amp;P 500 vs All-World</span></div>
</div>

### Which DAX are you comparing with? {#dax-versions}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find the DAX, the CAC 40, the AEX and the FTSE 100, and check whether the DAX exists in more than one version. Compare them since the end of 2015, and the DAX versions year by year.</p></div>
<div class="mcp-show__meta"><span><b>683</b> indices with "DAX" in the name</span><span><b>5</b> indices compared</span><span><b>11</b> years</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>discovery</code><span>Finance Database: "DAX", "CAC 40", "AEX" and "FTSE 100" in the name, one search each</span></li><li><code>market_data</code><span>Month-end levels of ^GDAXI, ^GDAXIP, ^AEX, ^FCHI and ^FTSE since the end of 2015</span></li><li><code>market_data</code><span>Calendar-year returns of the two DAX versions, 2016 to 2026</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-index-growth" src="/assets/data/article-charts.json" label="The DAX in two versions, the AEX, the CAC 40 and the FTSE 100 since the end of 2015" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gptfd-index-gap" src="/assets/data/article-charts.json" label="Calendar-year returns of the DAX with and without dividends" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The first two results of the search are the DAX performance index and the DAX Kursindex, the price index. The DAX that is quoted every day is the first one, with dividends reinvested, and the CAC 40, the AEX and the FTSE 100 are quoted without them. Since the end of 2015 the quoted DAX went from 100 to 238, which looks far better than the 177 of the CAC 40 and the 174 of the FTSE 100. The DAX price index ended at 173, so without dividends the three are level. The gap between the two DAX versions was 2.3 to 4.0 percentage points in every one of the eleven years. The AEX reached 251 without any dividends.</p></div>
<div class="ca-nums"><span><b>238 vs 173</b>DAX with and without dividends</span><span><b>177 and 174</b>CAC 40 and FTSE 100</span><span><b>2.3 to 4.0 points</b>the dividend gap per year</span></div>
</div>

Every list comes from the open [Finance Database](/projects/financedatabase) and every number from a documented [Finance Toolkit](/projects/financetoolkit/docs) method, so you can check both. For questions that start from a ticker or a country, from a cost of capital to macro data, see [How to Connect ChatGPT to Live Financial Data for Stock Analysis](/articles/connect-chatgpt-to-financial-data). The [Playground](/playground) has the answers to many more searches.

<div class="article-cta">
  <p class="article-cta__title">Ask your own questions</p>
  <p>These six examples use a fraction of what the server can do. Add it to ChatGPT and ask for any market, sector, issuer or fund, and then for the numbers behind it.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit/mcp#remote-chatgpt" class="hp-btn hp-btn--primary">Connect the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financedatabase" class="hp-btn hp-btn--ghost">Finance Database</a></p>
</div>

## Tips for Better Answers

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-at" aria-hidden="true"></i><p class="ca-card-title">Select the plugin</p><p>Type <code>@</code> and pick <em>Finance Toolkit</em> at the start of a chat, so the question goes to the server.</p></div>
  <div><i class="ca-icon fas fa-building-columns" aria-hidden="true"></i><p class="ca-card-title">Name the exchange</p><p>Most large companies have many listings. "On Euronext Amsterdam" or "home listings only" gets you the ticker you will actually use.</p></div>
  <div><i class="ca-icon fas fa-ruler" aria-hidden="true"></i><p class="ca-card-title">Use the size tiers</p><p>Market cap comes in tiers: Mega ($200B+), Large ($10B+), Mid ($2B+), Small ($300M+), Micro and Nano. "Large or Mega Cap" is a quick way to cut a long list.</p></div>
  <div><i class="ca-icon fas fa-list-ul" aria-hidden="true"></i><p class="ca-card-title">Ask what exists first</p><p>"Which industries are there in Industrials?" shows the exact categories before you filter on one.</p></div>
  <div><i class="ca-icon fas fa-fingerprint" aria-hidden="true"></i><p class="ca-card-title">Use identifiers</p><p>An ISIN from a statement is the most precise way to find a security. Add the exchange or the currency you hold it in, because one ISIN has many listings.</p></div>
  <div><i class="ca-icon fas fa-arrow-down-wide-short" aria-hidden="true"></i><p class="ca-card-title">Ask for the count</p><p>A list can have hundreds of rows. Ask how many matches there are and for the largest ten first, then narrow it down.</p></div>
</div>

## Not a ChatGPT User?

The server works with any MCP-compatible client. The links below go to the steps for each of them, including where to enter your FMP key:

<div class="ca-clients">
  <a href="/articles/find-stocks-and-etfs-with-claude"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-vs-code"><i class="fab fa-microsoft" aria-hidden="true"></i>VS Code and GitHub Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-cursor"><i class="fas fa-i-cursor" aria-hidden="true"></i>Cursor<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-windsurf"><i class="fas fa-wind" aria-hidden="true"></i>Windsurf<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-codex"><i class="fas fa-code" aria-hidden="true"></i>Codex CLI<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-gemini"><i class="fab fa-google" aria-hidden="true"></i>Gemini CLI<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

If you would rather skip the assistant, the [Finance Toolkit](/projects/financetoolkit) Python package gives you the same data in pandas with `pip install financetoolkit`, as shown on the [Finance Database](/projects/financedatabase) page. If you spot a wrong classification or a missing symbol, an issue or pull request on [GitHub](https://github.com/JerBouma/FinanceDatabase){:target="_blank"} is welcome.

{% include ft-charts-script.html %}

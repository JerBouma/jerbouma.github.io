---
title: How to Connect ChatGPT to Live Financial Data for Stock Analysis
seo_title: "Connect ChatGPT to Live Financial Data"
date: 2026-12-16 15:00:00 +0100
last_modified_at: 2026-12-23
permalink: /articles/connect-chatgpt-to-financial-data
excerpt: "A language model has no financial statements to calculate a cost of capital or a cash conversion cycle from. With the free, hosted Finance Toolkit MCP server you add live financial data and 1400+ analysis methods to ChatGPT as a plugin in five steps, with nothing to install."
description: "Connect ChatGPT to live financial data with the free Finance Toolkit MCP server: five steps, then valuation, solvency, factor exposures and macro data."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [MCP Server, Finance How-to]
share: true
standfirst: "ChatGPT can reason about a cost of capital, but it has no filings or price history to calculate one from. Connected to a server that has both, it can give you the actual number."
key_points:
  - "Five steps add the server to ChatGPT as a plugin, with nothing to install, and a free ChatGPT account is enough."
  - "Ten worked questions show what the server returns, such as a price-to-earnings ratio of 43.7 for Walmart in 2025 against 13.0 for Target."
  - "FMP's free plan allows 250 requests a day and five years of US data, so a broad screen can use it up quickly."
image: /assets/images/projects/FinanceToolkitMCP.jpg
cover:
  image: /assets/images/articles/connect-chatgpt-to-financial-data/cover.jpg
  alt: "Cotton merchants examining samples, keeping the books and reading the newspaper in an office in New Orleans in 1873."
  credit: "A Cotton Office in New Orleans, Edgar Degas, 1873, Musée des Beaux-Arts de Pau, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Edgar_Germain_Hilaire_Degas_016.jpg"
  creator: "Edgar Degas"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
A language model has no price feed and no database of filings. When you ask it for Walmart's price-to-earnings ratio, the number comes from training data that may be a year or more old, or from a web page that used its own definition. It gets harder with a ratio that has to be calculated, such as a cost of capital or a cash conversion cycle, where a model that works from memory tends to produce plausible-sounding mistakes.

This can be solved by giving ChatGPT a tool that fetches the data and does the calculation. The [Model Context Protocol](https://modelcontextprotocol.io){:target="_blank"} (MCP) is the open standard for this, and ChatGPT supports it. I built the [Finance Toolkit MCP server](/projects/financetoolkit/mcp) on top of it. It is a free, hosted server that connects ChatGPT to financial statements, 80+ ratios, valuation models, risk and performance metrics, technical indicators and macro data for 60+ countries. Every calculation runs through the open-source [Finance Toolkit](/projects/financetoolkit), so the chat shows the same number you would get by running the code yourself.

<div class="ca-strip">
  <div><strong>5 steps</strong><span>to add the server to ChatGPT as a plugin</span></div>
  <div><strong>1400+</strong><span>financial methods behind 33 tools, plus 3 for search</span></div>
  <div><strong>10</strong><span>real questions answered below, with charts</span></div>
  <div><strong>Free</strong><span>hosted server, open-source code</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free, hosted and open source</p>
  <p>One URL gives ChatGPT, Claude, Gemini, Grok and other AI assistants access to 1400+ financial methods, financial statements and macro data for 60+ countries.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit/mcp" class="hp-btn hp-btn--primary">Explore the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/mcp#remote-chatgpt" class="hp-btn hp-btn--ghost">Install guide</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fas fa-comments" aria-hidden="true"></i><p class="ca-card-title">A ChatGPT account</p><p>The free plan is enough. You add the server on chatgpt.com, and it then shows up in the phone app as well.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>Company data comes from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of US data) covers only part of this article, as several company questions below go back further than that. Macro data needs no key.</p></div>
</div>

You don't need to turn on Developer Mode first. If **Add custom MCP server** is missing from your Plugins page, the Codex route further down connects the same server.

You enter the FMP key once, on a standard OAuth page the server opens on first use. It is passed along with each request and never stored. If you would rather not use the hosted server, the [local installation](/projects/financetoolkit/mcp#local-clients) runs the same server on your own machine with one `uvx` command.

## Connecting ChatGPT

ChatGPT adds a custom MCP server as a plugin. In the web app:

1. Open [Plugins](https://chatgpt.com/plugins){:target="_blank"}, click the **+** button and select **Add custom MCP server**.
2. Enter a name, e.g. *Finance Toolkit*, and under **Connection** paste the server URL:

    ```
    https://financetoolkit.jeroenbouma.com/mcp
    ```

3. Choose **OAuth** as the authentication. ChatGPT then warns about custom servers; tick **I understand and want to continue**.
4. Select **Create as a plugin** and install it.
5. Start a new chat, type `@` and select *Finance Toolkit*. On the first tool call a browser window asks for your FMP key; enter it once and you are done.
{: .ca-steps}

You don't have to install or update anything, since the hosted server always runs the latest Finance Toolkit release.

In a Business, Enterprise or Edu workspace the admin decides who may add a custom server, so if the **+** button doesn't offer one there, ask your admin. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp#remote-chatgpt) page keeps these steps current when ChatGPT's menus change.

## Connecting Codex

Codex, OpenAI's coding agent for the terminal, connects to the same server with two commands. The first registers it:

```bash
codex mcp add finance-toolkit --url https://financetoolkit.jeroenbouma.com/mcp
```

The second opens the browser for the same one-time key step:

```bash
codex mcp login finance-toolkit
```

Start `codex` and the tools are available in every session. This works well when you want to build on the numbers, because Codex pulls the data through the server and then writes the Python, notebook or report around it.

## What You Can Ask

You don't have to name a tool or an indicator, as ChatGPT picks the right one when you ask in plain English. Below are ten real questions, and each chart is the data the server's tools return for that question, with data up to December 10, 2026. **The question is what you type, the chart is the data that comes back.** Paste any of them into ChatGPT as they are, or swap in your own tickers. The questions differ from the ten in [the Claude version of this guide](/articles/connect-claude-to-financial-data), so together the two articles cover twenty.

<div class="ca-nav">
  <a href="#walmart-costco-target"><i class="fas fa-cart-shopping" aria-hidden="true"></i>Walmart, Costco or Target</a>
  <a href="#home-depot-versus-lowes"><i class="fas fa-hammer" aria-hidden="true"></i>Home Depot vs Lowe's</a>
  <a href="#airline-debt"><i class="fas fa-plane" aria-hidden="true"></i>Airline debt</a>
  <a href="#cost-of-capital"><i class="fas fa-oil-well" aria-hidden="true"></i>Oil majors' cost of capital</a>
  <a href="#dividend-yields"><i class="fas fa-coins" aria-hidden="true"></i>Dividend yields</a>
  <a href="#microsoft-bollinger-bands"><i class="fas fa-chart-line" aria-hidden="true"></i>Microsoft's Bollinger Bands</a>
  <a href="#factor-exposures"><i class="fas fa-layer-group" aria-hidden="true"></i>Factor exposures</a>
  <a href="#etf-overlap"><i class="fas fa-clone" aria-hidden="true"></i>ETF overlap</a>
  <a href="#government-debt"><i class="fas fa-landmark" aria-hidden="true"></i>Government debt</a>
  <a href="#real-house-prices"><i class="fas fa-house" aria-hidden="true"></i>Real house prices</a>
</div>

### Which is the most expensive: Walmart, Costco or Target? {#walmart-costco-target}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare the price-to-earnings ratio and EV/EBITDA of Walmart, Costco and Target over the last six fiscal years. Which one is the most expensive?<span class="ca-q__tool">Finance Toolkit MCP · valuation</span></p></div>

<div class="ca-nums"><span><b>51.8</b>Costco P/E 2025</span><span><b>43.7</b>Walmart P/E 2025</span><span><b>13.0</b>Target P/E 2025</span></div>

Costco has the highest multiple in every year, and the two lines below it moved apart after 2023:

{% include ft-chart.html id="gptft-valuation" src="/assets/data/article-charts.json" label="Price to earnings and EV to EBITDA of Walmart, Costco and Target" %}

Walmart's price-to-earnings ratio went from 28.8 in 2023 to 43.7 in 2025, while Target's fell from 16.3 to 13.0. The second tab shows the same on EV/EBITDA, which compares the value of a company, debt included, with its operating result before depreciation: Walmart rose from 13.0 to 23.1 in two years.

<div class="ca-take"><p>Costco is the most expensive on both multiples, but Walmart's valuation changed the most, with an EV/EBITDA that nearly doubled in two years.</p></div>

### Who ties up cash the longest, Home Depot or Lowe's? {#home-depot-versus-lowes}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Calculate the cash conversion cycle of Home Depot and Lowe's since 2020, with the days of inventory and the days of payables. Who has its cash tied up the longest?<span class="ca-q__tool">Finance Toolkit MCP · efficiency · cash conversion cycle</span></p></div>

The cash conversion cycle counts the days between paying a supplier and being paid by a customer. The two chains end up within two days of each other:

{% include ft-chart.html id="gptft-cash-cycle" src="/assets/data/article-charts.json" label="Cash conversion cycle, days of inventory and days of payables of Home Depot and Lowe's" %}

In 2025 the cycle was 53.9 days at Home Depot and 52.1 at Lowe's, both up from just over 30 days in 2020. The parts differ far more than the total. Lowe's holds its stock for 110.4 days against 81.9 at Home Depot, and pays its suppliers after 60.6 days against 38.9.

<div class="ca-take"><p>Lowe's keeps its stock four weeks longer than Home Depot but also pays its suppliers three weeks later, and the two cycles end up almost the same.</p></div>

### How well can the big US airlines carry their debt? {#airline-debt}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How well can Delta, United and American Airlines carry their debt? Show the EBITDA interest coverage and debt to assets since 2018.<span class="ca-q__tool">Finance Toolkit MCP · solvency</span></p></div>

<div class="ca-nums"><span><b>12.2x</b>Delta coverage 2025</span><span><b>6.3x</b>United</span><span><b>2.1x</b>American</span><span><b>58%</b>American debt to assets</span></div>

EBITDA interest coverage is the number of times the operating result before depreciation pays the interest bill. In 2020 it was negative for all three:

{% include ft-chart.html id="gptft-airlines" src="/assets/data/article-charts.json" label="EBITDA interest coverage and debt to assets of Delta, United and American Airlines" %}

None of the three is back at its 2019 coverage. On the balance sheet Delta has done best: its debt was 26.0% of assets in 2025, below the 26.7% of 2019. American earned its interest 2.1 times in 2025, less than half of the 4.9 times of 2019, and debt still makes up 58% of its assets.

<div class="ca-take"><p>The order is the same as before 2020: Delta carries its debt best, then United, then American. Delta's balance sheet is back at its 2019 level, and American's is not.</p></div>

### What is the cost of capital of ExxonMobil and Chevron? {#cost-of-capital}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What is the weighted average cost of capital of ExxonMobil and Chevron, and how has it moved since 2020? Show the cost of equity and the cost of debt separately.<span class="ca-q__tool">Finance Toolkit MCP · cost of capital · WACC</span></p></div>

<div class="ca-nums"><span><b>6.2%</b>ExxonMobil WACC 2025</span><span><b>6.5%</b>Chevron WACC 2025</span><span><b>6.6% vs 7.1%</b>cost of equity</span></div>

The weighted average cost of capital (WACC) is the average of the return shareholders require and the interest lenders receive, each weighted by its share in the financing. For both oil majors it stayed between 4.8% and 6.5% over six years:

{% include ft-chart.html id="gptft-wacc" src="/assets/data/article-charts.json" label="Weighted average cost of capital, cost of equity and cost of debt of ExxonMobil and Chevron" %}

The WACC looks a lot like the cost of equity because there is so little debt. Debt was 8% of ExxonMobil's capital at market value in 2025 and 13% of Chevron's, so the cost of debt counts for little. The answer also lists each input, from the market value of equity to the tax rate, so you can check a number like this.

<div class="ca-take"><p>With so little debt, the cost of capital of an oil major is essentially its cost of equity, and that moves with beta (how strongly the share moves with the market) and the risk-free rate.</p></div>

### How have the dividend yields of three dividend payers moved? {#dividend-yields}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show the dividend yield of Johnson &amp; Johnson, Procter &amp; Gamble and McDonald's over the last ten years.<span class="ca-q__tool">Finance Toolkit MCP · valuation · dividend yield</span></p></div>

<div class="ca-nums"><span><b>2.5%</b>Johnson &amp; Johnson 2025</span><span><b>2.6%</b>Procter &amp; Gamble</span><span><b>2.3%</b>McDonald's</span></div>

All three stayed between 2.0% and 3.6% for ten years, with a few jumps:

{% include ft-chart.html id="gptft-dividends" src="/assets/data/article-charts.json" label="Dividend yield of Johnson & Johnson, Procter & Gamble and McDonald's" %}

Johnson & Johnson's yield rose to 3.4% in 2024 and was back at 2.5% a year later. A yield is the dividend divided by the share price, so a move like that can come from either side.

<div class="ca-take"><p>A yield alone doesn't say whether the dividend or the price moved, so ask for the dividend per share next to it.</p></div>

### Is Microsoft trading outside its Bollinger Bands? {#microsoft-bollinger-bands}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Is Microsoft trading outside its Bollinger Bands? Show the weekly close with the bands for 2026.<span class="ca-q__tool">Finance Toolkit MCP · volatility · Bollinger Bands</span></p></div>

<div class="ca-nums"><span><b>$441.60</b>close on December 10</span><span><b>$440.71</b>lower band</span><span><b>$486.00</b>20-day average</span></div>

Bollinger Bands sit above and below the average price of the last 20 days, at a distance of two standard deviations (a measure of how much the price swings), so they widen when the price starts to move more. The right-hand side of the chart is where to look:

{% include ft-chart.html id="gptft-bollinger" src="/assets/data/article-charts.json" label="Microsoft's weekly close with its Bollinger Bands in 2026" %}

On December 10 Microsoft closed at $441.60, less than a dollar above its lower band. Of the 50 weekly closes in the chart, five were below the lower band: one in January, two in March and two in the last four weeks. The second one in March, at $354.64, is the lowest weekly close of the year.

<div class="ca-take"><p>Closes below the lower band come in clusters during a fall. They tell you that the move is large compared to the last 20 days, but they don't tell you whether it is over.</p></div>

### Which factor tilts do ExxonMobil, JPMorgan and Netflix have? {#factor-exposures}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Run the Fama and French five-factor model on ExxonMobil, JPMorgan Chase and Netflix for 2021 to 2025. What tilts do they have?<span class="ca-q__tool">Finance Toolkit MCP · performance · Fama and French</span></p></div>

<div class="ca-nums"><span><b>1.02</b>ExxonMobil value slope</span><span><b>0.97</b>JPMorgan Chase</span><span><b>−0.27</b>Netflix</span></div>

The model explains a share's daily return with five factors: the market, size, value, profitability and investment. A slope says how strongly the share moves along with a factor. The value bars separate the three companies the most:

{% include ft-chart.html id="gptft-factors" src="/assets/data/article-charts.json" label="Fama and French five-factor slopes of ExxonMobil, JPMorgan Chase and Netflix" %}

ExxonMobil and JPMorgan Chase move with value stocks (shares that are cheap compared with their book value), with slopes of 1.02 and 0.97, and Netflix moves against them at −0.27. All three have a negative size slope, which is what you expect of large companies. ExxonMobil's market slope of 0.78 is the lowest of the three.

<div class="ca-take"><p>An oil major and a bank share a value tilt of about 1, while Netflix is the growth stock of the three. The chart's Notes give the fit of each regression.</p></div>

### How much do four popular ETFs overlap? {#etf-overlap}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How much do SPY, QQQ, VTI and SCHD overlap in their holdings?<span class="ca-q__tool">Finance Toolkit MCP · etf · overlap</span></p></div>

<div class="ca-nums"><span><b>87%</b>SPY and VTI</span><span><b>51%</b>SPY and QQQ</span><span><b>9%</b>SPY and SCHD</span></div>

The overlap of two funds is the part of their portfolios that sits in the same holdings at the same weight. Each cell is one pair:

{% include ft-chart.html id="gptft-overlap" src="/assets/data/article-charts.json" label="Holdings overlap of SPY, QQQ, VTI and SCHD" %}

SPY and VTI share 87% of their portfolios, and QQQ shares about half with each of them. SCHD, a dividend fund, has less than 9% in common with any of the other three.

<div class="ca-take"><p>Holding SPY next to VTI adds little, since 87% of the two is the same. Of these four, SCHD is the only one with mostly different holdings.</p></div>

### How has government debt developed since 2000? {#government-debt}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show government debt to GDP for the United States, Japan, Italy and Germany since 2000.<span class="ca-q__tool">Finance Toolkit MCP · government · debt to GDP</span></p></div>

<div class="ca-nums"><span><b>214%</b>Japan 2024</span><span><b>135%</b>Italy</span><span><b>122%</b>United States</span><span><b>62%</b>Germany</span></div>

Three of the four lines peak in 2020, and Germany's is the one that doesn't:

{% include ft-chart.html id="gptft-debt" src="/assets/data/article-charts.json" label="Government debt to GDP of the United States, Japan, Italy and Germany since 2000" %}

The United States went from 55% of GDP in 2000 to 122% in 2024, and passed Germany on the way. In 2007 the two were still both close to 64%. Germany's debt ratio peaked at 81% in 2010 and has come down to 62%, close to the 59% it started the century with.

<div class="ca-take"><p>The US debt ratio more than doubled in 24 years, and Germany's is close to where it began.</p></div>

### How have real house prices developed since 2010? {#real-house-prices}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How have real house prices developed in the United States, Germany and the Netherlands since 2010?<span class="ca-q__tool">Finance Toolkit MCP · macroeconomics · house prices</span></p></div>

<div class="ca-nums"><span><b>−21.5%</b>Germany since its 2021 peak</span><span><b>157.9</b>Netherlands, record in 2026 Q1</span><span><b>151.8</b>United States, 2026 Q2</span></div>

Real house prices are prices after inflation, here as an index with 2015 at 100. Germany's line is the one that turned:

{% include ft-chart.html id="gptft-houses" src="/assets/data/article-charts.json" label="Real house prices in the United States, Germany and the Netherlands since 2010" %}

German real house prices peaked at 145.4 at the end of 2021 and stood at 114.1 in the second quarter of 2026, a fall of 21.5%. The Netherlands fell first, to 95.9 in early 2014, and reached a record of 157.9 in the first quarter of 2026. The United States has moved sideways just under its late-2024 high of 154.8.

<div class="ca-take"><p>After inflation, a German house has lost a fifth of its value since 2021, while Dutch prices reached a record in early 2026.</p></div>

Every answer maps to a documented Finance Toolkit method, so you can look up exactly how a number was calculated in the [documentation](/projects/financetoolkit/docs). The [Playground](/projects/mcp-chat?server=ft) has the server's answers to many more questions.

<div class="article-cta">
  <p class="article-cta__title">Ask your own questions</p>
  <p>These ten examples use a fraction of what the server can do. Add it to ChatGPT and ask about any company, index, sector or economy, and the server calculates the answer for you.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit/mcp#remote-chatgpt" class="hp-btn hp-btn--primary">Connect the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/mcp-chat?server=ft" class="hp-btn hp-btn--ghost">More examples</a></p>
</div>

## Tips for Better Answers

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-at" aria-hidden="true"></i><p class="ca-card-title">Select the plugin</p><p>Type <code>@</code> and pick <em>Finance Toolkit</em> at the start of a chat, so the question goes to the server.</p></div>
  <div><i class="ca-icon fas fa-calendar-days" aria-hidden="true"></i><p class="ca-card-title">Name the period</p><p>Saying "since 2020" stops ChatGPT from picking a range for you. Company data follows fiscal years: January for Walmart and Home Depot, August for Costco.</p></div>
  <div><i class="ca-icon fas fa-book" aria-hidden="true"></i><p class="ca-card-title">Ask for the definition</p><p>P/E and WACC have several definitions. Ask "which formula was used?" and look it up, since every one is documented.</p></div>
  <div><i class="ca-icon fas fa-magnifying-glass" aria-hidden="true"></i><p class="ca-card-title">Check the source</p><p>Each answer from the server names its source: the Finance Toolkit for what it calculates, otherwise the publisher of the data. Ask to have it shown.</p></div>
  <div><i class="ca-icon fas fa-gauge" aria-hidden="true"></i><p class="ca-card-title">Mind the free plan</p><p>FMP's free plan allows 250 requests a day and five years of history, so the company questions here that go back more than five years need a paid plan.</p></div>
  <div><i class="ca-icon fas fa-code" aria-hidden="true"></i><p class="ca-card-title">Build on it</p><p>In Codex, ask for the notebook or script around the answer. The numbers still come from the server.</p></div>
</div>

## Not a ChatGPT User?

The same server works with any MCP-compatible client, each with step-by-step instructions on the [Finance Toolkit MCP server](/projects/financetoolkit/mcp#installation) page:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-gemini-app"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-grok"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-copilot"><i class="fab fa-microsoft" aria-hidden="true"></i>Microsoft Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-vs-code"><i class="fas fa-code" aria-hidden="true"></i>VS Code and GitHub Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-cursor"><i class="fas fa-i-cursor" aria-hidden="true"></i>Cursor<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

Clients that can only talk to a server on your own machine (the stdio transport) can use the local installation. If you would rather skip the assistant altogether, the [Finance Toolkit](/projects/financetoolkit) Python library gives you the same 1400+ methods directly. Problems or ideas for a new tool are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

{% include ft-charts-script.html %}

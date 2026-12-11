---
title: How to Connect Gemini to Live Financial Data for Stock Analysis
seo_title: "Connect Gemini to Live Financial Data"
date: 2027-01-13 15:00:00 +0100
last_modified_at: 2027-01-13
permalink: /articles/connect-gemini-to-financial-data
excerpt: "Gemini can explain a return on equity or a yield curve, but the figure itself has to be calculated from filings and prices. With the free, hosted Finance Toolkit MCP server you add live financial data and 1400+ analysis methods to Gemini as a custom app in five steps, with nothing to install."
description: "Connect Gemini to live financial data with the free Finance Toolkit MCP server: five steps, then bank returns, liquidity, beta, the yield curve and macro data."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [MCP Server]
share: true
standfirst: "Gemini can explain what a return on equity or a market beta says, but it has no filings or price history to calculate one from. What does it take to give it the numbers?"
key_points:
  - "Five steps add the server to Gemini as a custom app, with nothing to install. Google lists the feature for personal accounts in the US, in English, and the Gemini CLI is the route for everyone else."
  - "Ten worked questions show what the server returns, such as a market beta of 2.23 for Tesla in 2025 against 0.14 for Procter & Gamble."
  - "FMP's free plan allows 250 requests a day and five years of US data, so a broad screen can use it up quickly."
image: /assets/images/projects/FinanceToolkitMCP.jpg
cover:
  image: /assets/images/articles/connect-gemini-to-financial-data/cover.jpg
  alt: "A scholar in a blue robe reaching for a celestial globe on his desk, with an open book in front of him and light falling in through the window."
  credit: "The Astronomer, Johannes Vermeer, 1668, Musée du Louvre, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Johannes_Vermeer_-_The_Astronomer_-_1668.jpg"
  creator: "Johannes Vermeer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
Ask Gemini for the return on equity of JPMorgan Chase and the number has to come from somewhere. It is either training data that may be a year or more old, or a web page that used its own definition and its own fiscal year. A figure that has to be calculated from daily prices, such as a market beta or a correlation between funds, is harder still, and from memory a model tends to produce plausible-sounding mistakes.

The fix is to give Gemini a tool that fetches the data and does the calculation. The [Model Context Protocol](https://modelcontextprotocol.io){:target="_blank"} (MCP) is the open standard for this, and Gemini supports it. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp) is a free, hosted server that connects Gemini to financial statements, 80+ ratios, valuation models, risk and performance metrics, technical indicators and macro data for 60+ countries. Every calculation runs through the open-source [Finance Toolkit](/projects/financetoolkit), so the number in the chat is the number you would get by running the code yourself.

<div class="ca-strip">
  <div><strong>5 steps</strong><span>to add the server to Gemini as a custom app</span></div>
  <div><strong>1400+</strong><span>financial methods behind 33 tools, plus 3 for search</span></div>
  <div><strong>10</strong><span>real questions answered below, with charts</span></div>
  <div><strong>Free</strong><span>hosted server, open-source code</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free, hosted and open source</p>
  <p>One URL gives Gemini, Claude, ChatGPT, Grok and other AI assistants access to 1400+ financial methods, financial statements and macro data for 60+ countries.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit/mcp" class="hp-btn hp-btn--primary">Explore the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/mcp#remote-gemini-app" class="hp-btn hp-btn--ghost">Install guide</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fas fa-comments" aria-hidden="true"></i><p class="ca-card-title">A Google account that has custom apps</p><p>Google's help centre asks for a personal Google account, an age of 18 or over, a location in the US and Gemini in English, with <strong>History</strong> turned on. Work and school accounts are excluded for now.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>Company data comes from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of US data) covers most of this article. Macro data needs no key.</p></div>
</div>

These conditions come from Google's page on [connecting custom apps to Gemini](https://support.google.com/gemini/answer/17209137){:target="_blank"}, which I checked on December 11, 2026. It names no paid plan. It does say that a custom app can only be connected in the Gemini web app, and that once it is connected it is available in the mobile app as well. If you are outside the US or on a work account, the **Custom apps** section will most likely be missing from your settings, and the Gemini CLI further down is then the route that works.

You enter the FMP key once, on a standard OAuth page the server opens on first use. It is passed along with each request and never stored. If you would rather not use the hosted server, the [local installation](/projects/financetoolkit/mcp#local-clients) runs the same server on your own machine with one `uvx` command.

## Connecting Gemini

Gemini adds an MCP server as a custom app. In the web app:

1. Open [gemini.google.com](https://gemini.google.com){:target="_blank"}, click **Settings** at the bottom and then **Connected Apps**.
2. Under **Custom apps**, use the field that says *Add a custom app link to get started*. If you already have a custom app, click **Add a custom app**.
3. Enter the server URL:

    ```
    https://financetoolkit.jeroenbouma.com/mcp
    ```

4. Click **Next** and follow the on-screen instructions. Gemini asks you to link your Google account to the server, after which a browser window asks for your FMP key. Enter it once and click **Authorize Access**.
5. Start a new chat, type `@` and select the Finance Toolkit, so Gemini uses it for that prompt.
{: .ca-steps}

There is nothing to install and nothing to keep up to date: the hosted server always runs the latest Finance Toolkit release.

Google adds two warnings that are worth reading before you connect any custom app. It does not control or secure third-party MCP servers, and a custom app may request more data than your question strictly needs. The Finance Toolkit server only reads data: it has no tools that write, send or buy anything, and its code is [open source](https://github.com/JerBouma/FinanceToolkit){:target="_blank"}.

Gemini has a second way in, called Developer Mode, under **Settings → Gemini Apps Developer Mode**. There you click **Create new** in the **Choose an app** dialog and paste the same URL under **MCP Server URL**. Google [describes Developer Mode](https://developers.google.com/connected-apps/mcp/dev-mode){:target="_blank"} as a workspace for developers who test and debug their own app, with an event log and the tool schemas next to the chat. It works for the Finance Toolkit too, but for everyday use the Connected Apps route above is the one Google documents. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp#remote-gemini-app) page keeps the steps current when Gemini's menus change.

## Connecting the Gemini CLI

The Gemini CLI, Google's coding agent for the terminal, has none of the account conditions above. One command registers the server:

```bash
gemini mcp add --transport http finance-toolkit https://financetoolkit.jeroenbouma.com/mcp
```

By default this adds the server to the project you are in. With `--scope user` it is available in every project. Start `gemini` and run the following command, which opens the browser for the same one-time key step:

```bash
/mcp auth finance-toolkit
```

After that `/mcp` shows whether the server is connected and which tools it offers. The sign-in needs a browser, so according to the [Gemini CLI documentation](https://www.geminicli.com/docs/tools/mcp-server){:target="_blank"} it does not work over a remote SSH session or in a container without one. The same page says that for unpaid-tier and Google One users the Gemini CLI has been replaced by the Antigravity CLI, so the command above assumes a Gemini CLI that you can still sign in to. The CLI works well for building on the numbers, with the data coming from the server and the Python, notebook or report written around it.

## What You Can Ask

You never have to name a tool or an indicator: you ask in plain English and the assistant chooses from your question. Below are ten real questions. I can't run Gemini for you here, so each chart is the data the server's tools return for that question, with data up to December 10, 2026. **The question is what you type, the chart is the data that comes back.** Paste any of them into Gemini as they are, or swap in your own tickers. The questions differ from the ten in [the Claude version of this guide](/articles/connect-claude-to-financial-data), so the two articles don't repeat each other.

<div class="ca-nav">
  <a href="#bank-returns"><i class="fas fa-building-columns" aria-hidden="true"></i>Bank returns</a>
  <a href="#sportswear-liquidity"><i class="fas fa-shirt" aria-hidden="true"></i>Sportswear liquidity</a>
  <a href="#chipmaker-growth"><i class="fas fa-microchip" aria-hidden="true"></i>Chipmaker growth</a>
  <a href="#free-cash-flow-yield"><i class="fas fa-pills" aria-hidden="true"></i>Pharma cash flow yield</a>
  <a href="#apple-macd"><i class="fas fa-chart-line" aria-hidden="true"></i>Apple's MACD</a>
  <a href="#asset-correlations"><i class="fas fa-table-cells" aria-hidden="true"></i>Asset correlations</a>
  <a href="#market-beta"><i class="fas fa-wave-square" aria-hidden="true"></i>Market beta</a>
  <a href="#yield-curve"><i class="fas fa-arrow-trend-up" aria-hidden="true"></i>The yield curve</a>
  <a href="#gdp-growth"><i class="fas fa-earth-europe" aria-hidden="true"></i>GDP growth</a>
  <a href="#consumer-confidence"><i class="fas fa-basket-shopping" aria-hidden="true"></i>Consumer confidence</a>
</div>

### Which of the big US banks earns the most on its equity? {#bank-returns}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare the return on equity and the return on assets of JPMorgan Chase, Bank of America, Wells Fargo and Citigroup since 2020. Which bank earns the most on its equity?<span class="ca-q__tool">Finance Toolkit MCP · profitability</span></p></div>

<div class="ca-nums"><span><b>16.9%</b>JPMorgan Chase ROE 2024</span><span><b>11.4%</b>Wells Fargo 2025</span><span><b>9.7%</b>Bank of America 2025</span><span><b>6.2%</b>Citigroup 2025</span></div>

Return on equity is the net income per dollar of shareholders' equity. JPMorgan Chase is on top in every year:

{% include ft-chart.html id="gemft-banks" src="/assets/data/article-charts.json" label="Return on equity and return on assets of JPMorgan Chase, Bank of America, Wells Fargo and Citigroup" %}

2021 is the only year in which all four banks earned more than 10% on their equity. Citigroup has been at the bottom since 2023, with 6.2% in 2025. The second tab shows the return on assets, which leaves the leverage out and gives the same order: 1.32% for JPMorgan Chase in 2025 against 0.52% for Citigroup.

<div class="ca-take"><p>The gap between JPMorgan Chase and Citigroup is as wide on assets as on equity, so leverage does not explain it.</p></div>

### Can Nike, Lululemon and Under Armour pay their short-term bills? {#sportswear-liquidity}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show the current ratio and the quick ratio of Nike, Lululemon and Under Armour over the last six fiscal years. Who has the thinnest buffer?<span class="ca-q__tool">Finance Toolkit MCP · liquidity</span></p></div>

<div class="ca-nums"><span><b>2.26</b>Lululemon current ratio 2025</span><span><b>1.96</b>Nike</span><span><b>1.62</b>Under Armour</span><span><b>0.59</b>Under Armour quick ratio</span></div>

The current ratio divides what a company can turn into cash within a year by what it has to pay within a year. On that measure all three look comfortable:

{% include ft-chart.html id="gemft-liquidity" src="/assets/data/article-charts.json" label="Current ratio and quick ratio of Nike, Lululemon and Under Armour" %}

The quick ratio in the second tab leaves the inventory out, which matters for companies that sell clothing by the season. Under Armour's fell from 1.39 in 2023 to 0.59 in 2025, so without selling stock its liquid assets cover 59% of its short-term liabilities. Nike's current ratio came down as well, from 2.72 in 2020 to 1.96.

<div class="ca-take"><p>A current ratio of 1.62 looks fine until the inventory is taken out. For a retailer or a clothing brand, ask for both ratios.</p></div>

### How fast did revenue grow at Nvidia, AMD and Intel? {#chipmaker-growth}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How fast did the revenue of Nvidia, AMD and Intel grow in each fiscal year since 2020?<span class="ca-q__tool">Finance Toolkit MCP · market data · income statement</span></p></div>

<div class="ca-nums"><span><b>+125.9%</b>Nvidia 2023</span><span><b>+65.5%</b>Nvidia 2025</span><span><b>+34.3%</b>AMD 2025</span><span><b>−0.5%</b>Intel 2025</span></div>

The server takes the revenue line of the income statement and returns its change on the year before. Intel's bars point down for four years in a row:

{% include ft-chart.html id="gemft-growth" src="/assets/data/article-charts.json" label="Revenue growth of Nvidia, AMD and Intel per fiscal year" %}

Nvidia's revenue more than doubled in 2023 and again in 2024, after a 2022 in which it grew 0.2%. Intel's revenue fell 20.2% in 2022 and has not grown in a year since, although the decline shrank to 0.5% in 2025. AMD sits between the two, with one year of falling revenue in 2023.

<div class="ca-take"><p>Three chipmakers in the same market, with growth of 65.5%, 34.3% and −0.5% in the same year. Nvidia's fiscal year ends in January, which the chart's Notes explain.</p></div>

### What do Pfizer, Merck and AbbVie generate in cash for their price? {#free-cash-flow-yield}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What is the free cash flow yield of Pfizer, Merck and AbbVie, and how has it moved since 2020?<span class="ca-q__tool">Finance Toolkit MCP · solvency · free cash flow yield</span></p></div>

<div class="ca-nums"><span><b>6.4%</b>Pfizer 2025</span><span><b>4.7%</b>Merck 2025</span><span><b>4.4%</b>AbbVie 2025</span></div>

The free cash flow yield is the cash left after investments, divided by the market value of the company. AbbVie's line is the one with a clear direction:

{% include ft-chart.html id="gemft-fcf-yield" src="/assets/data/article-charts.json" label="Free cash flow yield of Pfizer, Merck and AbbVie" %}

AbbVie's yield fell in every year, from 9.4% in 2020 to 4.4% in 2025. Pfizer dropped to 2.9% in 2023 and was back at 6.4% two years later, the highest of the three. A yield like this falls when the cash flow shrinks or when the share price rises, so asking for the free cash flow itself next to it shows which of the two it was.

<div class="ca-take"><p>AbbVie went from the highest cash flow yield of the three to the lowest in five years. The yield alone doesn't say whether the cash or the price moved.</p></div>

### What does the MACD say about Apple? {#apple-macd}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show the MACD of Apple with its signal line for 2026, once a week. Is the momentum rising or fading?<span class="ca-q__tool">Finance Toolkit MCP · momentum · MACD</span></p></div>

<div class="ca-nums"><span><b>0.69</b>MACD line on December 10</span><span><b>1.81</b>signal line</span><span><b>10.44</b>high of the year, May 29</span></div>

The MACD line is the 12-day average of the price minus the 26-day average, and the signal line is the 9-day average of that difference. The right-hand side of the chart is where to look:

{% include ft-chart.html id="gemft-macd" src="/assets/data/article-charts.json" label="Apple's MACD line and signal line in 2026" %}

On December 10 the MACD line stood at 0.69, below its signal line of 1.81 and far from the 10.44 of late May. Both are still above zero, which means the short average of the price is above the long one. The low of the year was −6.22 on January 23.

<div class="ca-take"><p>The trend in Apple is still up, with fading momentum: the MACD is positive and below its signal line. The MACD describes the last few weeks, so it says little about the next ones.</p></div>

### Do bonds, gold and oil move with US shares? {#asset-correlations}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What is the correlation between SPY, TLT, GLD and USO based on weekly returns from 2021 to 2025?<span class="ca-q__tool">Finance Toolkit MCP · performance · correlation matrix</span></p></div>

<div class="ca-nums"><span><b>0.08</b>shares and Treasuries</span><span><b>0.12</b>shares and gold</span><span><b>−0.23</b>Treasuries and oil</span></div>

A correlation of 1 means two assets always move together, and 0 means the one says nothing about the other. Each cell is one pair of funds:

{% include ft-chart.html id="gemft-correlation" src="/assets/data/article-charts.json" label="Correlation of the weekly returns of SPY, TLT, GLD and USO" %}

No pair comes above 0.18 or below −0.23. Long-dated Treasuries had a correlation of 0.08 with US shares over these five years, so in an average week they neither followed shares nor moved against them. The only negative number is between Treasuries and oil.

<div class="ca-take"><p>Over 2021 to 2025 these four funds moved almost independently of each other. An average over five years hides the weeks in which they fell together, so ask for a rolling correlation next.</p></div>

### How strongly do Tesla, Caterpillar and Procter & Gamble move with the market? {#market-beta}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Calculate the beta of Tesla, Caterpillar and Procter &amp; Gamble against the S&amp;P 500 for each year from 2019 to 2025.<span class="ca-q__tool">Finance Toolkit MCP · performance · beta</span></p></div>

<div class="ca-nums"><span><b>2.23</b>Tesla 2025</span><span><b>1.13</b>Caterpillar 2025</span><span><b>0.14</b>Procter &amp; Gamble 2025</span></div>

A beta of 1 means a share moves one for one with the market, and a beta of 2 that it moves twice as much. The three lines never cross after 2020:

{% include ft-chart.html id="gemft-beta" src="/assets/data/article-charts.json" label="Yearly market beta of Tesla, Caterpillar and Procter & Gamble" %}

Tesla's beta was 1.28 in 2020 and has been above 2 since 2023. Procter & Gamble went the other way, from 0.72 in 2020 to 0.00 in 2024, a year in which its daily returns had nothing to do with those of the S&P 500. Caterpillar stayed close to the market, between 0.78 and 1.43.

<div class="ca-take"><p>A beta changes over time: Tesla's went from 1.28 to 2.23 in five years and Procter & Gamble's fell to zero in 2024, which a single figure over the whole period would hide.</p></div>

### Is the US yield curve still inverted? {#yield-curve}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show the spread between the 10-year and the 2-year US Treasury yield and between the 10-year and the 3-month yield, monthly since 2018. Is the curve still inverted?<span class="ca-q__tool">Finance Toolkit MCP · fixed income · yield curve spread</span></p></div>

<div class="ca-nums"><span><b>+0.15</b>10-year minus 2-year, December 2026</span><span><b>+0.57</b>10-year minus 3-month</span><span><b>25 months</b>below zero, 2022 to 2024</span></div>

The curve is inverted when a short maturity yields more than a long one, which shows as a spread below zero. Both spreads are back above it:

{% include ft-chart.html id="gemft-curve" src="/assets/data/article-charts.json" label="US Treasury yield spreads, 10-year minus 2-year and 10-year minus 3-month" %}

The 10-year yield was below the 2-year yield for 25 months in a row, from July 2022 to July 2024, with a low of −1.06 percentage points in June 2023. Against the 3-month yield the inversion went deeper, to −1.88 points in May 2023, and it came back for a few months in 2025. On December 10, 2026 the spreads stood at 0.15 and 0.57 points.

<div class="ca-take"><p>The curve is no longer inverted, but with 0.15 points between the 2-year and the 10-year yield it is close to flat.</p></div>

### How fast are the large economies growing? {#gdp-growth}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show the year-over-year real GDP growth of the United States, Germany, Japan and the United Kingdom per quarter since 2023.<span class="ca-q__tool">Finance Toolkit MCP · macroeconomics · GDP growth</span></p></div>

<div class="ca-nums"><span><b>2.3%</b>United States, 2026 Q3</span><span><b>1.9%</b>United Kingdom</span><span><b>1.1%</b>Germany</span><span><b>1.1%</b>Japan</span></div>

Real GDP growth is the change in what an economy produces, after inflation, here against the same quarter a year earlier. The US line stays above the other three in every quarter:

{% include ft-chart.html id="gemft-gdp" src="/assets/data/article-charts.json" label="Year-over-year real GDP growth of the United States, Germany, Japan and the United Kingdom" %}

US growth stayed between 2.0% and 3.4% over the whole period. Germany's economy was smaller than a year before, or the same size, in seven quarters in a row, from the start of 2023 to the third quarter of 2024. Its 1.1% in the third quarter of 2026 is the highest German figure in the chart.

<div class="ca-take"><p>The United States grew by at least 2% in every quarter since 2023, and Germany needed until 2026 to get to 1%.</p></div>

### How confident are consumers? {#consumer-confidence}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How has consumer confidence developed in the United States, Germany and the United Kingdom since 2019?<span class="ca-q__tool">Finance Toolkit MCP · macroeconomics · consumer confidence</span></p></div>

<div class="ca-nums"><span><b>96.3</b>United States, November 2026</span><span><b>98.8</b>Germany</span><span><b>98.3</b>United Kingdom</span><span><b>92.3</b>UK low, September 2022</span></div>

The OECD puts each country's household survey on one scale, with 100 as the long-term average. The deepest point in the chart is British:

{% include ft-chart.html id="gemft-confidence" src="/assets/data/article-charts.json" label="Consumer confidence in the United States, Germany and the United Kingdom since 2019" %}

UK confidence fell to 92.3 in September 2022, the month in which Germany's also reached its low of 96.5. Both have recovered since and still sit below 100. The United States went the other way: its lowest reading in the chart is 96.1 in May 2026, below anything it showed in 2020 or 2022, and November was hardly higher at 96.3.

<div class="ca-take"><p>American households are the least confident of the three, while the GDP chart above has their economy growing the fastest.</p></div>

Every answer maps to a documented Finance Toolkit method, so you can look up exactly how a number was calculated in the [documentation](/projects/financetoolkit/docs). The [Playground](/projects/mcp-chat?server=ft) has the server's answers to many more questions.

<div class="article-cta">
  <p class="article-cta__title">Ask your own questions</p>
  <p>These ten examples use a fraction of what the server can do. Add it to Gemini and ask about any company, index, sector or economy: the answers are calculated, not recalled from memory.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit/mcp#remote-gemini-app" class="hp-btn hp-btn--primary">Connect the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/mcp-chat?server=ft" class="hp-btn hp-btn--ghost">More examples</a></p>
</div>

## Tips for Better Answers

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-at" aria-hidden="true"></i><p class="ca-card-title">Select the app</p><p>Type <code>@</code> and pick the Finance Toolkit at the start of a prompt, so the question goes to the server.</p></div>
  <div><i class="ca-icon fas fa-calendar-days" aria-hidden="true"></i><p class="ca-card-title">Name the period</p><p>"Since 2020" leaves no range to guess. Company data follows fiscal years: May for Nike, January for Nvidia and Lululemon.</p></div>
  <div><i class="ca-icon fas fa-book" aria-hidden="true"></i><p class="ca-card-title">Ask for the definition</p><p>Beta and free cash flow have several definitions. Ask "which formula was used?"; every one is documented.</p></div>
  <div><i class="ca-icon fas fa-magnifying-glass" aria-hidden="true"></i><p class="ca-card-title">Check the source</p><p>Each answer from the server names its source: the Finance Toolkit for what it calculates, otherwise the publisher of the data. Ask to have it shown.</p></div>
  <div><i class="ca-icon fas fa-gauge" aria-hidden="true"></i><p class="ca-card-title">Mind the free plan</p><p>FMP's free plan allows 250 requests a day and five years of history, so the questions here that go back further need a paid plan.</p></div>
  <div><i class="ca-icon fas fa-code" aria-hidden="true"></i><p class="ca-card-title">Build on it</p><p>In the Gemini CLI, ask for the notebook or script around the answer; the numbers stay the server's.</p></div>
</div>

## Not a Gemini User?

The same server works with any MCP-compatible client, each with step-by-step instructions on the [Finance Toolkit MCP server](/projects/financetoolkit/mcp#installation) page:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-grok"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-copilot"><i class="fab fa-microsoft" aria-hidden="true"></i>Microsoft Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-vs-code"><i class="fas fa-code" aria-hidden="true"></i>VS Code and GitHub Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-cursor"><i class="fas fa-i-cursor" aria-hidden="true"></i>Cursor<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

Clients that only support the stdio transport can use the local installation. If you would rather skip the assistant altogether, the [Finance Toolkit](/projects/financetoolkit) Python library exposes the same 1400+ methods directly. Problems or ideas for a new tool are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

{% include ft-charts-script.html %}

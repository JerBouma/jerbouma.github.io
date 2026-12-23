---
title: How to Connect Claude to Live Financial Data for Stock Analysis
seo_title: "Connect Claude to Live Financial Data"
date: 2026-09-11
last_modified_at: 2026-12-23
permalink: /articles/connect-claude-to-financial-data
excerpt: "Claude cannot see today's prices or the latest financial statements on its own. With the free, hosted Finance Toolkit MCP server you connect Claude to live financial data and 1400+ analysis methods in about a minute, straight from Claude's connector directory and without installing anything."
description: "Connect Claude to live financial data in a minute with the free Finance Toolkit MCP server: stock analysis, ratios, technical indicators and macro data."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [MCP Server, Finance How-to]
share: true
standfirst: "Ask a language model for a return on invested capital from memory and the answer tends to sound plausible and be wrong. Connected to a server that does the calculation, Claude can give you the actual number."
key_points:
  - "One click in Claude's connector directory connects Claude to 1400+ financial methods in a minute, with nothing to install."
  - "Ten worked questions show what comes back, such as Apple's return on invested capital of 62.0% in 2025 against 25.8% for Microsoft."
  - "FMP's free plan allows 250 requests a day and five years of US data, so a broad screen can use it up quickly."
image: /assets/images/projects/FinanceToolkitMCP.jpg
cover:
  image: /assets/images/articles/connect-claude-to-financial-data/cover.jpg
  alt: "Merchants and brokers trading in the arcaded courtyard of Amsterdam's old Exchange, around 1670."
  credit: "The courtyard of the Old Exchange in Amsterdam, Job Berckheyde, c. 1670, Museum Boijmans Van Beuningen, public domain"
  link: "https://commons.wikimedia.org/wiki/File:Berckheyde,_Job_Adriaensz.%E2%80%94Binnenplaats_van_de_Oude_Beurs_te_Amsterdam_na_1668%E2%80%94c.1670%E2%80%94Museum_Boijmans_Van_Beuningen%E2%80%941043_(OK)%E2%80%94WD_item_Q19924911.jpg"
  creator: "Job Berckheyde"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
updates:
  - date: 2026-11-19
    note: "Corrected the maximum drawdowns of Berkshire Hathaway, Visa, Costco and the S&P 500, which covered a shorter window than the VaR and CVaR, to January 2020 onwards; Berkshire now has the smallest fall and Visa the deepest. Also said that alpha here is the return above the S&P 500, not adjusted for beta, and recalculated the ROIC of Apple and Microsoft with the Finance Toolkit's current definition: 62.0% and 25.8% in 2025, instead of 70.38% and 30.64%."
  - date: 2026-12-23
    note: "Corrected the inflation and rates chart. The policy rates are year-end values, not annual averages, and the euro area line now shows the ECB deposit rate. Inflation for 2024 and 2025 was updated and the incomplete year 2026 removed. The US real rate for 2025 is now about 1.0% instead of 2.4%, and the ECB's, measured against German inflation, is slightly below zero instead of 0.9%."
---
Ask Claude *"what is Apple's operating margin this year?"* and it either explains politely that it has no access to live data, or it gives a confident number from its training data that may be a year or more out of date. Language models are quite good at reasoning about numbers, but they don't have the data themselves. A return on invested capital produced from memory, for example, tends to be a plausible-sounding mistake.

This can be solved by giving Claude a tool that fetches and computes the numbers for it. The [Model Context Protocol](https://modelcontextprotocol.io){:target="_blank"} (MCP) is the open standard Anthropic built for this, and I built the [Finance Toolkit MCP server](/projects/financetoolkit/mcp) on top of it. It is a free, hosted server that connects Claude to financial statements, 80+ ratios, valuation models, risk and performance metrics, technical indicators and macro data for 60+ countries. Every calculation runs through the open-source [Finance Toolkit](/projects/financetoolkit), so Claude reports the same number you would get by running the code yourself.

<div class="ca-strip">
  <div><strong>1 minute</strong><span>to connect Claude from its connector directory</span></div>
  <div><strong>1400+</strong><span>financial methods behind 33 tools, plus 3 for search</span></div>
  <div><strong>10</strong><span>real questions answered below, with charts</span></div>
  <div><strong>Free</strong><span>hosted server, open-source code</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free, hosted and open source</p>
  <p>One URL gives Claude, ChatGPT, Cursor and other AI assistants access to 1400+ financial methods, financial statements and macro data for 60+ countries.</p>
  <p class="article-cta__actions"><a href="https://claude.ai/directory/financetoolkit" target="_blank" rel="noopener" class="hp-btn hp-btn--primary">Connect to Claude <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/mcp" class="hp-btn hp-btn--ghost">Learn More</a></p>
</div>

## What You Can Ask

You don't have to name a tool or an indicator, as Claude picks the right one when you ask in plain English. Below are ten real questions, each answered through the server with data up to October 2, 2026. **The question is what you type, the chart is what comes back.** Paste any of them into Claude as they are, or swap in your own tickers (the guide to [finding stocks and ETFs with Claude](/articles/find-stocks-and-etfs-with-claude) shows how to get a list of them).

<div class="ca-nav">
  <a href="#apple-or-microsoft"><i class="fas fa-building" aria-hidden="true"></i>Apple or Microsoft</a>
  <a href="#coca-cola-versus-pepsico"><i class="fas fa-bottle-water" aria-hidden="true"></i>Coca-Cola vs PepsiCo</a>
  <a href="#growth-priced-into-nvidia"><i class="fas fa-microchip" aria-hidden="true"></i>Nvidia's priced-in growth</a>
  <a href="#carmakers-financial-health"><i class="fas fa-car" aria-hidden="true"></i>Carmakers' financial health</a>
  <a href="#semiconductors-overbought"><i class="fas fa-gauge-high" aria-hidden="true"></i>Are semis overbought?</a>
  <a href="#tesla-moving-averages"><i class="fas fa-chart-line" aria-hidden="true"></i>Tesla's death cross</a>
  <a href="#risk-adjusted-performance"><i class="fas fa-trophy" aria-hidden="true"></i>Big Tech risk-adjusted</a>
  <a href="#downside-risk"><i class="fas fa-shield-halved" aria-hidden="true"></i>Downside risk</a>
  <a href="#unemployment-since-2010"><i class="fas fa-briefcase" aria-hidden="true"></i>Unemployment since 2010</a>
  <a href="#inflation-and-rates"><i class="fas fa-landmark" aria-hidden="true"></i>Inflation and rates</a>
</div>

### Which is more profitable, Apple or Microsoft? {#apple-or-microsoft}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare the gross, operating and net margins of Apple and Microsoft over the last five years. Which one is more profitable?<span class="ca-q__tool">Finance Toolkit MCP · profitability</span></p></div>

Microsoft's margins stay above Apple's by a wide and steady gap:

{% include ft-chart.html id="claude-margins" src="/assets/data/article-charts.json" label="Margins of Apple and Microsoft" %}

So on margins the answer is Microsoft. Without being asked, Claude also checks the return on invested capital, which is the profit earned on the money put into the business. Here Apple comes out ahead, with 62.0% in 2025 against 25.8% for Microsoft.

<div class="ca-take"><p>Microsoft earns more per dollar of revenue and Apple earns more per dollar of capital, which you would miss by looking at only one of the two.</p></div>

### What drives the difference between Coca-Cola and PepsiCo? {#coca-cola-versus-pepsico}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Run a DuPont analysis on Coca-Cola and PepsiCo and explain what drives the difference in return on equity.<span class="ca-q__tool">Finance Toolkit MCP · models · DuPont analysis</span></p></div>

<div class="ca-nums"><span><b>43.2% vs 42.6%</b>ROE 2025</span><span><b>27% vs 9%</b>net margin</span><span><b>0.47 vs 0.91</b>asset turnover</span></div>

A DuPont analysis splits return on equity, the profit per dollar of shareholders' money, into three parts: net margin (profit per dollar of sales), asset turnover (sales per dollar of assets) and the equity multiplier (assets per dollar of equity). In 2025 Coca-Cola and PepsiCo ended up with almost the same return on equity, with three very different parts behind it:

{% include ft-chart.html id="claude-dupont" src="/assets/data/article-charts.json" label="DuPont analysis of Coca-Cola and PepsiCo" %}

Coca-Cola mostly sells concentrate and leaves the capital-heavy bottling to partners, so it keeps 27 cents of every dollar as profit. PepsiCo owns its snack factories and distribution, which means thinner margins, but it turns its assets over almost twice as fast and uses more leverage (an equity multiplier of 5.3 versus 3.4). Switch between the tabs to see each part.

<div class="ca-take"><p>Coca-Cola gets to a similar return on equity through its margin, PepsiCo through volume and leverage.</p></div>

### What growth is priced into Nvidia? {#growth-priced-into-nvidia}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What is the intrinsic value of Nvidia based on a discounted cash flow, and how does it compare to the current share price?<span class="ca-q__tool">Finance Toolkit MCP · models · intrinsic valuation</span></p></div>

A discounted cash flow (DCF) values a company at what its future cash is worth today, so it is only as good as the growth it assumes. Claude therefore runs it at four growth rates (10% cost of capital, 3% terminal growth, five years):

{% include ft-chart.html id="claude-dcf" src="/assets/data/article-charts.json" label="Nvidia DCF value per share at different growth rates" %}

<div class="ca-take"><p>The share price of $233.95 only fits with roughly 40% annual cash flow growth for five years, so it comes down to whether you believe that growth rate.</p></div>

### Which carmaker is in the weakest financial position? {#carmakers-financial-health}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Calculate the Altman Z-Score and Piotroski F-Score for Ford, General Motors and Stellantis.<span class="ca-q__tool">Finance Toolkit MCP · models · Altman Z-Score, Piotroski F-Score</span></p></div>

<div class="ca-nums"><span><b>0.79</b>Ford Z-Score</span><span><b>1.25</b>GM Z-Score</span><span><b>0.86</b>Stellantis Z-Score</span><span><b>2 / 9</b>Stellantis Piotroski</span></div>

The Altman Z-Score combines five ratios into one number for the risk of bankruptcy, and the Piotroski F-Score counts how many of nine tests of financial strength a company passes. All three carmakers ended 2025 below 1.8, the classic distress threshold for the Z-Score:

{% include ft-chart.html id="claude-distress" src="/assets/data/article-charts.json" label="Altman Z-Score and Piotroski F-Score of Ford, GM and Stellantis" %}

Stellantis moved the most, from 2.27 in 2023 to 0.86 in 2025. However, a good answer also mentions that Ford and GM run large car-finance arms, whose loan books inflate liabilities and push the score down structurally.

<div class="ca-take"><p>The trend within each company says more here than the gap between them, and Stellantis deteriorated the most.</p></div>

### Is the semiconductor sector overbought? {#semiconductors-overbought}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Is the semiconductor sector overbought? Look at the RSI for NVDA, AMD, TSM and ASML.<span class="ca-q__tool">Finance Toolkit MCP · momentum · RSI</span></p></div>

<div class="ca-nums"><span><b>71.4</b>AMD</span><span><b>71.6</b>TSMC</span><span><b>61.3</b>Nvidia</span><span><b>62.6</b>ASML</span></div>

The Relative Strength Index (RSI) compares recent price gains with recent losses, and a share with a reading above 70 is usually called overbought. Watch AMD's line, which stayed above 70 from late April to mid-July:

{% include ft-chart.html id="claude-rsi" src="/assets/data/article-charts.json" label="Weekly RSI of NVDA, AMD, TSM and ASML in 2026" %}

That made AMD the outlier of the year, with a peak of 84.6 in May. Nvidia never reached overbought territory in 2026 and touched 38.3 in March.

<div class="ca-take"><p>AMD and TSMC are back above 70, Nvidia and ASML are not. An RSI above 70 tells you the move was strong, it doesn't mean the price has to reverse.</p></div>

### Did Tesla have a golden cross or a death cross? {#tesla-moving-averages}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Has Tesla had a golden cross or a death cross this year based on the 50-day and 200-day moving averages?<span class="ca-q__tool">Finance Toolkit MCP · overlap · moving averages</span></p></div>

<div class="ca-nums"><span><b>April 9</b>death cross</span><span><b>$347.58</b>50-day average</span><span><b>$393.18</b>200-day average</span></div>

A death cross is when the 50-day average price falls below the 200-day average, and a golden cross is the opposite. The crossing to look for is in April, when the short average fell below the long one:

{% include ft-chart.html id="claude-tesla" src="/assets/data/article-charts.json" label="Tesla with its 10-week and 40-week moving averages" %}

That death cross came on April 9, 2026, and there has been no golden cross since. The gap widened again after the July drop to around $311. The price has recovered to about $371, above the short average but still below the long one.

<div class="ca-take"><p>Tesla had a death cross in April and the trend has not turned since.</p></div>

### How did Amazon, Alphabet and Meta do on a risk-adjusted basis? {#risk-adjusted-performance}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compute the Sharpe ratio, Sortino ratio, alpha and beta of Amazon, Alphabet and Meta against the S&P 500 since 2020.<span class="ca-q__tool">Finance Toolkit MCP · performance</span></p></div>

<div class="ca-nums"><span><b>+168%</b>Meta above the S&P 500, 2023</span><span><b>+48%</b>Alphabet above the S&P 500, 2025</span><span><b>1.03</b>Alphabet beta 2025</span></div>

The Sharpe and Sortino ratios measure return per unit of risk, and beta measures how strongly a share moves with the market. All three did badly in 2022, and the lead changed hands in the years after:

{% include ft-chart.html id="claude-performance" src="/assets/data/article-charts.json" label="Sharpe ratio, Sortino ratio, beta and alpha of Amazon, Alphabet and Meta" %}

Meta led in 2023, after its "year of efficiency", and Alphabet in 2025, with the best alpha of the three and the lowest beta. Alpha here is the return above the S&P 500, without an adjustment for beta; with Meta's beta of 1.76 in 2023, part of its lead came from moving more than the market in a rising year. The Sharpe and Sortino ratios are calculated within each year, so compare them with each other rather than with annualised figures elsewhere.

<div class="ca-take"><p>None of the three led throughout, with Meta ahead in 2023 and Alphabet in 2025.</p></div>

### How much downside risk do Berkshire Hathaway, Visa and Costco carry? {#downside-risk}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What is the 95% Value at Risk and the maximum drawdown of Berkshire Hathaway, Visa and Costco since 2020?<span class="ca-q__tool">Finance Toolkit MCP · risk · VaR, CVaR, maximum drawdown</span></p></div>

Value at Risk (VaR) is the daily loss that is exceeded on only one day in twenty, CVaR is the average loss on those days and the maximum drawdown is the largest fall from a peak. Berkshire looks safest on daily risk and on the worst fall since 2020, and Visa riskiest on both:

{% include ft-chart.html id="claude-risk" src="/assets/data/article-charts.json" label="Value at Risk, CVaR and maximum drawdown of Berkshire Hathaway, Visa and Costco" %}

Berkshire has the calmest days, with a daily VaR of −1.83%, close to the S&P 500's −1.76%, and the smallest fall since 2020: −29.6%, against −33.7% for the market. Visa loses the most on its bad days (CVaR −3.93%) and had the deepest fall, −36.4%. The falls of both Berkshire and Visa bottomed with the market on March 23, 2020. Costco's worst fall came two years later, −31.4% from April to May 2022.

<div class="ca-take"><p>Daily risk ranks these three the same way as their worst fall, but only the drawdown tells you when it happened, which for Costco was in 2022 and not in the 2020 crash. It is therefore worth asking for both.</p></div>

### How have unemployment rates developed since 2010? {#unemployment-since-2010}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show me the unemployment rate for the United States, Germany and Japan since 2010.<span class="ca-q__tool">Finance Toolkit MCP · jobs · unemployment rate</span></p></div>

The US line swings the most, while Germany's rose only slightly in 2020:

{% include ft-chart.html id="claude-unemployment" src="/assets/data/article-charts.json" label="Unemployment rate of the United States, Germany and Japan since 2010" %}

US unemployment fell from 9.6% in 2010 to 3.7% in 2019, jumped to 8.1% in 2020 and was back at 3.6% two years later. By 2025 it had risen to 4.4%, while Japan has been flat at about 2.5% for years.

<div class="ca-take"><p>Germany barely moved in 2020 (3.6%) because its short-time work scheme kept people employed while hours were cut.</p></div>

### How do inflation and interest rates compare in the US and the Eurozone? {#inflation-and-rates}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare inflation and central bank interest rates in the Eurozone and the United States over the last few years.<span class="ca-q__tool">Finance Toolkit MCP · macroeconomics, rates</span></p></div>

<div class="ca-nums"><span><b>8.0%</b>US inflation 2022</span><span><b>6.9%</b>Germany 2022</span><span><b>5.38%</b>Fed rate, end of 2023</span></div>

The Federal Reserve raised rates earlier and further, which shows best in the third tab, the real policy rate (the central bank's rate minus inflation):

{% include ft-chart.html id="claude-rates" src="/assets/data/article-charts.json" label="Inflation, policy rates and real policy rates in the US and the Eurozone" %}

For the euro area, German inflation stands in and is set against the ECB's rate. The policy rates are those in force at the end of each year.

<div class="ca-take"><p>The US real rate turned positive in 2023. The ECB's, measured against German inflation, only did so in 2024, after about −2% in 2023, and was slightly below zero again in 2025.</p></div>

Every answer maps to a documented Finance Toolkit method, so you can look up exactly how a number was calculated in the [documentation](/projects/financetoolkit/docs). The [Playground](/projects/mcp-chat?server=ft) has the full conversations for many more questions.

<div class="article-cta">
  <p class="article-cta__title">Ask your own questions</p>
  <p>These ten examples use a fraction of what the server can do. Connect it in a minute and ask about any company, index, sector or economy, and the server calculates the answer for you.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit/mcp" class="hp-btn hp-btn--primary">Connect the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/mcp-chat?server=ft" class="hp-btn hp-btn--ghost">More examples</a></p>
</div>

## Tips for Better Answers

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-calendar-days" aria-hidden="true"></i><p class="ca-card-title">Name the period</p><p>"Since 2020" avoids Claude picking a range for you. Company data follows fiscal years: September for Apple, June for Microsoft.</p></div>
  <div><i class="ca-icon fas fa-book" aria-hidden="true"></i><p class="ca-card-title">Ask for the definition</p><p>P/E and ROIC have several definitions. Ask "which formula was used?" and look it up, as every one is documented.</p></div>
  <div><i class="ca-icon fas fa-link" aria-hidden="true"></i><p class="ca-card-title">Let it chain</p><p>The best answers come from several tool calls in a row: margins, then returns, then valuation. If it stops early, ask it to continue.</p></div>
  <div><i class="ca-icon fas fa-brain" aria-hidden="true"></i><p class="ca-card-title">Pick a capable model</p><p>Every model gets the same data, but a more capable one gives you a deeper interpretation.</p></div>
  <div><i class="ca-icon fas fa-gauge" aria-hidden="true"></i><p class="ca-card-title">Mind the free plan</p><p>FMP's free plan allows 250 requests a day. A broad screen can use that quickly, so start with a few companies.</p></div>
  <div><i class="ca-icon fas fa-code" aria-hidden="true"></i><p class="ca-card-title">Build on it</p><p>Ask for the notebook or script around the answer. The numbers still come from the server.</p></div>
</div>

## Not a Claude User?

The same server works with any MCP-compatible client, each with step-by-step instructions on the [Finance Toolkit MCP server](/projects/financetoolkit/mcp#installation) page:

<div class="ca-clients">
  <a href="/projects/financetoolkit/mcp#remote-chatgpt"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-vs-code"><i class="fab fa-microsoft" aria-hidden="true"></i>VS Code and GitHub Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-cursor"><i class="fas fa-i-cursor" aria-hidden="true"></i>Cursor<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-windsurf"><i class="fas fa-wind" aria-hidden="true"></i>Windsurf<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-codex"><i class="fas fa-code" aria-hidden="true"></i>Codex CLI<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-gemini"><i class="fab fa-google" aria-hidden="true"></i>Gemini CLI<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

Clients that only support the stdio transport can use the local installation. If you would rather skip the assistant altogether, the [Finance Toolkit](/projects/financetoolkit) Python library exposes the same 1400+ methods directly. Problems or ideas for a new tool are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

{% include ft-charts-script.html %}

---
permalink: /projects/financetoolkit/mcp
title: Finance Toolkit MCP Server
seo_title: "Finance Toolkit MCP Server: Financial Data for Claude and AI"
seo_title_suffix: false
excerpt: "Connect Claude, ChatGPT, Cursor, VS Code or any other MCP client to the Finance Toolkit, hosted or on your own machine, and analyze stocks, financial statements, technical indicators and macro data in plain English."
description: "Open-source MCP server for stock analysis: 1400+ financial methods, valuation models, technical indicators and macro data in Claude, ChatGPT or Cursor."
classes: wide-sidebar
author_profile: false
layout: single
last_modified_at: 2026-10-05
redirect_from:
  - /mcp
  - /projects/financetoolkit/mcp/architecture
  - /projects/financetoolkit/mcp-architecture
  - /projects/financetoolkit/mcp-server
sidebar:
  nav: "financetoolkit-mcp"
  connect:
    title: Add it to your assistant
    items:
      - { name: ChatGPT, logo: openai, url: "#remote-server" }
      - { name: Claude, logo: claude, url: "https://claude.ai/directory/financetoolkit" }
      - { name: Gemini, logo: gemini, url: "#remote-server" }
      - { name: Grok, logo: grok, url: "#remote-server" }
      - { name: Copilot, logo: copilot, url: "#remote-server" }
  cta:
    - label: See It in Action
      note: Example chats
      url: /projects/mcp-chat?server=ft
      icon: fas fa-comments
      color: "#0284c7"
    - label: Documentation
      note: Every formula
      url: /projects/financetoolkit/docs
      icon: fas fa-book
      color: "#d67f05"
image: /assets/images/projects/FinanceToolkitMCP.jpg
---

<div class="page-header-action notebook-viewer-actions"><a href="/projects/mcp-chat?server=ft"><i class="fas fa-comments"></i> See It in Action</a><a href="/projects/financetoolkit/docs"><i class="fas fa-book"></i> Documentation</a><a href="https://github.com/JerBouma/FinanceToolkit#mcp-server" target="_blank" rel="noopener"><i class="fab fa-github"></i> View on GitHub</a></div>

<div class="ft-hero ft-hero--compact">
  <div class="mcp-video-wrapper ft-hero__video">
    <video class="mcp-demo-video" autoplay muted playsinline controls preload="auto" width="1920" height="1080"
           poster="/assets/images/projects/financetoolkit-mcp-launch.jpg"
           aria-label="Questions answered with charts by the Finance Toolkit MCP server: every answer fully transparent and reproducible, 1400+ metrics, and it works with Claude, Copilot, Cursor and any other MCP client.">
      <source src="/assets/video/financetoolkit-mcp-launch.mp4" type="video/mp4">
    </video>
  </div>
  <div class="mcp-facts ft-hero__facts">
    <div class="mcp-fact"><strong>1400+</strong><span>metrics in 33 tools, plus 3 for search</span></div>
    <div class="mcp-fact"><strong>Calculated</strong><span>not recalled: the same number in any model</span></div>
    <div class="mcp-fact"><strong>Free</strong><span>hosted, or run locally; MIT-licensed</span></div>
    <div class="mcp-fact"><strong>Any client</strong><span>Claude, ChatGPT, Copilot, Cursor and more</span></div>
  </div>
</div>

Ask an AI assistant for Apple's return on invested capital and you will usually get a number. Whether it is right depends on what the model remembers from its training data, which of the several definitions it picked and whether the arithmetic held up along the way. Ask twice and you may get two different answers.

The Finance Toolkit MCP server takes the calculation out of the model's hands. It is an open-source [Model Context Protocol](https://modelcontextprotocol.io){:target="_blank"} (MCP) server that connects Claude, ChatGPT, GitHub Copilot, Cursor, Gemini and other assistants to the [Finance Toolkit](/projects/financetoolkit): current financial statements and market data, and 1400+ documented methods that turn them into ratios, valuations, risk metrics, technical indicators and macroeconomic series. The assistant decides what to calculate and explains the result; the numbers themselves come from code you can read.

## Why the Finance Toolkit MCP

There is a growing number of MCP servers for financial data, from the official Financial Modeling Prep and Yahoo Finance servers to dozens of community wrappers. Most of them hand the assistant raw data, such as a quote, an income statement or a list of prices, and leave the analysis to the language model. That is exactly where language models are least reliable.

### The Model Reasons, the Code Calculates

A language model is good at understanding your question, choosing what to look at and explaining what the numbers mean. Where it slips is the calculating: sticking to one definition of a ratio, lining up fiscal years and currencies, and doing arithmetic over hundreds of numbers. Without any server, it searches the web and takes whichever numbers it finds, with whatever definition that page used. The Finance Toolkit MCP takes the calculating away from the model:

<div class="mcp-flow">
  <div class="mcp-flow__lanes">
  <div class="mcp-flow__lane mcp-flow__lane--none">
    <div class="mcp-flow__head"><strong>No server</strong></div>
    <ol>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i>Model</span><span class="mcp-flow__text">Reads your question</span></li>
    <li class="mcp-flow__step mcp-flow__step--risk"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i>Model</span><span class="mcp-flow__text">Searches the web for numbers</span><b class="mcp-flow__mark" aria-label="Room for error">!</b></li>
    <li class="mcp-flow__step mcp-flow__step--risk"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i>Model</span><span class="mcp-flow__text">Does the calculations itself</span><b class="mcp-flow__mark" aria-label="Room for error">!</b></li>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i>Model</span><span class="mcp-flow__text">Explains the result</span></li>
    </ol>
    <p class="mcp-flow__sum">Numbers from whichever page it finds, with unknown definitions</p>
  </div>
  <div class="mcp-flow__lane mcp-flow__lane--raw">
    <div class="mcp-flow__head"><strong>Raw data server</strong></div>
    <ol>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i>Model</span><span class="mcp-flow__text">Reads your question</span></li>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--server"><i class="fas fa-database" aria-hidden="true"></i>Server</span><span class="mcp-flow__text">Sends raw data</span></li>
    <li class="mcp-flow__step mcp-flow__step--risk"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i>Model</span><span class="mcp-flow__text">Does the calculations itself</span><b class="mcp-flow__mark" aria-label="Room for error">!</b></li>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i>Model</span><span class="mcp-flow__text">Explains the result</span></li>
    </ol>
    <p class="mcp-flow__sum">One slip or a different definition, and the answer changes</p>
  </div>
  <div class="mcp-flow__lane mcp-flow__lane--ft">
    <div class="mcp-flow__head"><strong>Finance Toolkit MCP</strong></div>
    <ol>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i>Model</span><span class="mcp-flow__text">Reads your question</span></li>
    <li class="mcp-flow__step mcp-flow__step--safe"><span class="mcp-flow__who mcp-flow__who--ft"><i class="fas fa-database" aria-hidden="true"></i>Finance Toolkit</span><span class="mcp-flow__text">Fetches data from trusted sources and lines up fiscal years and currencies</span><b class="mcp-flow__mark"><i class="fas fa-check" aria-hidden="true"></i></b></li>
    <li class="mcp-flow__step mcp-flow__step--safe"><span class="mcp-flow__who mcp-flow__who--ft"><i class="fas fa-calculator" aria-hidden="true"></i>Finance Toolkit</span><span class="mcp-flow__text">Does the calculations</span><b class="mcp-flow__mark"><i class="fas fa-check" aria-hidden="true"></i></b></li>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i>Model</span><span class="mcp-flow__text">Explains the result</span></li>
    </ol>
    <p class="mcp-flow__sum">The same, <a href="/projects/financetoolkit/docs">documented</a> calculation every time</p>
  </div>
  </div>
</div>

The model still decides what to calculate and writes the answer, which is what it is good at. The Finance Toolkit behind the server has been downloaded over 750,000 times, so a number from a chat can be traced back to a calculation that many people already use. If you only need a quote or a headline number, a raw data server is fine. If you want to ask *"which of these banks is the most solvent, and why"* and get an answer you can defend, that is what I built this server for.

### 1400+ Metrics, From Ratios to Macro

Company data comes from [Financial Modeling Prep](/fmp){:target="_blank"}: prices, financial statements, profiles, ESG scores and analyst estimates for stocks and ETFs worldwide, as far as your FMP plan reaches. Macroeconomic data for 60+ countries comes from public sources such as the OECD, the IMF, Eurostat and the Global Macro Database, and from [FRED](https://fred.stlouisfed.org/docs/api/api_key.html){:target="_blank"} with a free FRED key. On top of that sit 1400+ methods in 33 tools, plus three to search them. You never pick one yourself: the assistant chooses from your question.

<div class="mcp-areas">
  <div class="mcp-area">
    <div class="mcp-area__head"><i class="fas fa-scale-balanced" aria-hidden="true"></i><strong>Ratios and Models</strong><span>9 tools</span></div>
    <ul><li>P/E and EV/EBITDA</li><li>ROIC and margins</li><li>DCF and residual income</li><li>WACC</li><li>Altman Z-Score</li><li>Piotroski F-Score</li><li>Beneish M-Score</li></ul>
  </div>
  <div class="mcp-area">
    <div class="mcp-area__head"><i class="fas fa-shield-halved" aria-hidden="true"></i><strong>Risk, Performance and Options</strong><span>9 tools</span></div>
    <ul><li>Value at Risk and CVaR</li><li>Sharpe and Sortino</li><li>Fama-French alphas</li><li>GARCH</li><li>Black-Scholes and Greeks</li><li>CoVaR and SRISK</li><li>ESG scores</li></ul>
  </div>
  <div class="mcp-area">
    <div class="mcp-area__head"><i class="fas fa-chart-line" aria-hidden="true"></i><strong>Technical Indicators</strong><span>4 tools</span></div>
    <ul><li>RSI</li><li>MACD</li><li>Bollinger Bands</li><li>Moving averages</li><li>On-Balance Volume</li><li>McClellan oscillator</li></ul>
  </div>
  <div class="mcp-area">
    <div class="mcp-area__head"><i class="fas fa-chart-pie" aria-hidden="true"></i><strong>Portfolios and ETFs</strong><span>3 tools</span></div>
    <ul><li>Risk parity and HRP</li><li>Black-Litterman</li><li>Efficient frontier</li><li>Walk-forward backtests</li><li>ETF overlap</li><li>Brinson attribution</li></ul>
  </div>
  <div class="mcp-area">
    <div class="mcp-area__head"><i class="fas fa-square-root-variable" aria-hidden="true"></i><strong>Econometrics</strong><span>3 tools</span></div>
    <ul><li>Panel regressions</li><li>VAR and VECM</li><li>ARIMA forecasts</li><li>Unit root tests</li><li>Granger causality</li><li>Difference-in-differences</li></ul>
  </div>
  <div class="mcp-area">
    <div class="mcp-area__head"><i class="fas fa-earth-europe" aria-hidden="true"></i><strong>Macro and Fixed Income</strong><span>5 tools</span></div>
    <ul><li>GDP and inflation</li><li>Central bank rates</li><li>Yield curves</li><li>Government debt</li><li>Unemployment</li><li>Bond duration and spreads</li></ul>
  </div>
</div>

<details class="ft-details" id="all-tools" markdown="1">
  <summary><i class="fas fa-table" aria-hidden="true"></i> <b>All 33 tools and the three search tools</b></summary>

| Category | Tool | Description |
| Fundamentals | `discovery` | Stock and ETF screener, gainers/losers, most active |
| Fundamentals | `market_data` | Historical prices, financial statements, company profile, real-time quote |
| Fundamentals | `environment` | ESG scores, carbon footprint, renewable energy usage |
| Fundamentals | `performance` | Sharpe ratio, Sortino ratio, Alpha, Beta, CAPM, Fama-French, Carhart, market timing, minimum track record length |
| Fundamentals | `risk` | Value at Risk, CVaR, VaR backtests, drawdowns, skewness, kurtosis, L-moments, tail indexes, Hurst exponent |
| Fundamentals | `volatility_models` | GARCH models with forecasts and simulations, realized variance and jump tests, HAR-RV forecast, EWMA volatility |
| Fundamentals | `market_liquidity` | Amihud illiquidity, price impact, Roll and bid-ask spreads, share turnover, VPIN, idiosyncratic volatility |
| Fundamentals | `systemic_risk` | Copulas, tail dependence, CoVaR, marginal expected shortfall, SRISK, absorption ratio, financial turbulence |
| Fundamentals | `options` | Black-Scholes pricing, binomial tree, Greeks, implied volatility, exotic options |
| Portfolios and ETFs | `etf` | ETF holdings, sector and country weightings, overlap, concentration, tracking error, premium or discount to NAV |
| Portfolios and ETFs | `portfolio` | Optimal weights (minimum variance, maximum Sharpe, risk parity, HRP, HERC, nested clustered optimization, Black-Litterman, Michaud resampling and more), efficient frontier, walk-forward backtests, discrete allocation, stress tests, look-through exposure, Brinson attribution |
| Portfolios and ETFs | `portfolio_performance` | Value, returns, positions and money-weighted return of a portfolio from its transactions, holdings, weights or a classic preset such as 60/40 |
| Econometrics | `econometrics` | Regression (OLS to panels, IV, Fama-MacBeth, cointegrating), VAR with lag selection, VECM, ARIMA and exponential smoothing forecasts, seasonal and trend-cycle decompositions, spectral density, local projections, regimes, connectedness, and how unusual a level, a move or a streak is, also for the indicators of other tools |
| Econometrics | `statistical_tests` | Unit root, bubble and cointegration tests, Granger causality, normality, runs, BDS, variance ratio and long memory tests, structural breaks, forecast comparisons and specification tests |
| Econometrics | `causal_inference` | Difference-in-differences, event studies, synthetic control, regression discontinuity, propensity score matching |
| Ratios and Models | `efficiency` | Asset/inventory turnover, days of sales outstanding, cash conversion cycle |
| Ratios and Models | `liquidity` | Current ratio, quick ratio, cash ratio, working capital |
| Ratios and Models | `profitability` | Gross/net/operating margin, ROE, ROA, ROIC, ROCE |
| Ratios and Models | `solvency` | Debt-to-equity, interest coverage, net debt to EBITDA |
| Ratios and Models | `valuation` | P/E, EPS, EV/EBITDA, P/B, P/S, dividend yield, free cash flow yield, market cap to GDP |
| Ratios and Models | `models` | DCF and other valuation models (dividend discount, residual income, APV, reverse DCF), EVA, Tobin's Q, normalized earnings, relative valuation, analyst forecasts, FCFF/FCFE |
| Ratios and Models | `cost_of_capital` | WACC, optimal capital structure, unlevered and bottom-up beta, Fama-French cost of equity, implied cost of capital |
| Ratios and Models | `distress_models` | Altman Z-Score, Ohlson O-Score, Merton distance to default, synthetic credit rating, financial constraint indexes, with their zones |
| Ratios and Models | `quality_models` | Piotroski F-Score, Beneish M-Score, Quality Minus Junk, accruals and earnings quality, DuPont analysis, growth rates, magic formula, rule of 40 |
| Technical Indicators | `momentum` | RSI, MACD, Stochastic oscillator, Williams %R, Aroon |
| Technical Indicators | `overlap` | Moving averages (simple, exponential, weighted, Hull and more), Bollinger Bands, Keltner Channels |
| Technical Indicators | `volatility` | Average True Range, True Range, volatility series |
| Technical Indicators | `breadth` | McClellan oscillator, OBV, Advance/Decline line, Chaikin |
| Macro and Fixed Income | `macroeconomics` | GDP, CPI, inflation, purchasing power, producer, export and import prices, commodity prices, ship transits through chokepoints, trade balances, investment, consumption |
| Macro and Fixed Income | `government` | Government debt, deficit, expenditure (also by function), interest expenditure, revenue, tax rates |
| Macro and Fixed Income | `jobs` | Unemployment, population, poverty, income inequality |
| Macro and Fixed Income | `rates` | Central bank rates, government bond yields, EURIBOR, US Treasury par yield curve, TIPS real yields, nominal yields split into real yield and breakeven inflation |
| Macro and Fixed Income | `fixed_income` | Every US Treasury and thousands of corporate bonds: price, YTM, duration, convexity, Z-spread, key rate duration, par/forward rates, issuer spreads at fixed maturities, mortgage payments and amortization |
| Search | `search_metric_categories` | Lists all categories and the number of tools each contains |
| Search | `search_by_category` | Lists every metric available within a given category |
| Search | `search_metrics` | Finds the right tool and indicator for a question, in analyst wording ("how expensive is the stock", "bankruptcy risk", "option greeks"), abbreviations such as P/E or VaR, and with typos. Every hit comes as a ready call line, and the exact name of an indicator gives its full description and parameters |

</details>

Finding a ticker by company name or ISIN is what the [Finance Database MCP server](/projects/financedatabase/mcp) does: it searches 300,000+ stocks, ETFs and indices and works well next to this one. Every metric is described in the [Finance Toolkit documentation](/projects/financetoolkit/docs), with its formula and an example question.

## Installation

The hosted server needs nothing installed: pick your assistant below, and the first time it uses the Finance Toolkit a browser page asks for your [FMP API key](/fmp){:target="_blank"}, once. To run it on your own machine instead, see the [local server](#local-clients) further down.

The server and the Finance Toolkit are open source under the MIT license, and the hosted server is free to use. The only thing you need is the FMP API key: the free plan is enough to try it out, and the paid plans add the full history, all exchanges and higher request limits. To see what it does before setting anything up, the [Playground](/projects/mcp-chat?server=ft) replays the answers the server gave to hundreds of example questions, with the tool calls, the formulas and the charts.

### Remote Server

<div class="mcp-main">
  <div class="mcp-main__card mcp-main__card--chatgpt">
    <div class="mcp-main__head"><span class="mcp-main__icon"><img src="/assets/images/logos/openai.svg" alt="" width="26" height="26"></span><div><strong>ChatGPT</strong><span>As a custom plugin</span></div></div>
    <ol class="mcp-main__steps">
      <li>Open Plugins, click <b>+</b> and choose <b>Add custom MCP server</b></li>
      <li>Paste the URL <button type="button" class="mcp-copy mcp-copy--chip" data-copy="https://financetoolkit.jeroenbouma.com/mcp" title="Copy the URL"><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy URL</span></button></li>
      <li>Choose <b>OAuth</b> and create it as a plugin</li>
    </ol>
    <a class="mcp-main__btn" href="https://chatgpt.com/plugins" target="_blank" rel="noopener">Open ChatGPT plugins <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    <a class="mcp-main__alt" href="#remote-chatgpt">Full steps</a>
  </div>
  <div class="mcp-main__card mcp-main__card--claude">
    <div class="mcp-main__head"><span class="mcp-main__icon"><img src="/assets/images/logos/claude.svg" alt="" width="26" height="26"></span><div><strong>Claude</strong><span>Claude.ai and Claude Desktop</span></div></div>
    <p>The Finance Toolkit is in Claude's connector directory. Open it, click <b>Connect</b> and enter your FMP API key.</p>
    <a class="mcp-main__btn" href="https://claude.ai/directory/financetoolkit" target="_blank" rel="noopener">Connect in Claude <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    <a class="mcp-main__alt" href="#remote-claude-desktop">Or add it by hand as a custom connector</a>
  </div>
  <div class="mcp-main__card mcp-main__card--gemini">
    <div class="mcp-main__head"><span class="mcp-main__icon"><img src="/assets/images/logos/gemini.svg" alt="" width="26" height="26"></span><div><strong>Gemini</strong><span>As a custom MCP server in Developer Mode</span></div></div>
    <ol class="mcp-main__steps">
      <li>Open <b>Settings → Developer Mode</b> and click <b>Create new</b></li>
      <li>Paste the URL <button type="button" class="mcp-copy mcp-copy--chip" data-copy="https://financetoolkit.jeroenbouma.com/mcp" title="Copy the URL"><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy URL</span></button> and click <b>Next</b></li>
      <li>Link your Google account and enter your FMP API key</li>
    </ol>
    <a class="mcp-main__btn" href="https://gemini.google.com" target="_blank" rel="noopener">Open Gemini <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    <a class="mcp-main__alt" href="#remote-gemini-app">Full steps</a>
  </div>
  <div class="mcp-main__card mcp-main__card--grok">
    <div class="mcp-main__head"><span class="mcp-main__icon"><img src="/assets/images/logos/grok.svg" alt="" width="26" height="26"></span><div><strong>Grok</strong><span>As a custom connector</span></div></div>
    <ol class="mcp-main__steps">
      <li>Open <b>Connectors</b>, click <b>New connector</b> and choose <b>Custom</b></li>
      <li>Paste the URL <button type="button" class="mcp-copy mcp-copy--chip" data-copy="https://financetoolkit.jeroenbouma.com/mcp" title="Copy the URL"><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy URL</span></button></li>
      <li>Save it and sign in with your FMP API key</li>
    </ol>
    <a class="mcp-main__btn" href="https://grok.com/connectors" target="_blank" rel="noopener">Open Grok connectors <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    <a class="mcp-main__alt" href="#remote-grok">Full steps</a>
  </div>
  <div class="mcp-main__card mcp-main__card--copilot mcp-main__card--wide">
    <div class="mcp-main__head"><span class="mcp-main__icon"><img src="/assets/images/logos/copilot.svg" alt="" width="26" height="26"></span><div><strong>Microsoft Copilot</strong><span>Through a Copilot Studio agent</span></div></div>
    <ol class="mcp-main__steps">
      <li>In an agent: <b>Add a tool → Model Context Protocol</b></li>
      <li>Paste the URL <button type="button" class="mcp-copy mcp-copy--chip" data-copy="https://financetoolkit.jeroenbouma.com/mcp" title="Copy the URL"><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy URL</span></button>, choose <b>OAuth 2.0</b></li>
      <li>Sign in with your FMP key and publish the agent</li>
    </ol>
    <div class="mcp-main__actions">
      <a class="mcp-main__btn" href="https://copilotstudio.microsoft.com" target="_blank" rel="noopener">Open Copilot Studio <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
      <a class="mcp-main__alt" href="#remote-copilot">Full steps</a>
    </div>
  </div>
</div>

<p class="mcp-other">Claude Code, Cursor, VS Code, Codex CLI, Gemini CLI, Mistral Le Chat and Devin Desktop have their own steps below. Any other client takes the URL: <button type="button" class="mcp-copy mcp-copy--chip" data-copy="https://financetoolkit.jeroenbouma.com/mcp" title="Copy the URL"><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy URL</span></button></p>

<div class="ft-tabs ft-tabs--guides" data-label="Step-by-step guide for" markdown="1">

<details class="ft-details" id="remote-claude-desktop" markdown="1">
  <summary><i class="fas fa-robot"></i> <h3>Claude (custom connector)</h3></summary>

  The [connector directory](https://claude.ai/directory/financetoolkit){:target="_blank"} is the quickest way in. To add the server by hand instead:

  1. Open **Claude Desktop** or [claude.ai](https://claude.ai){:target="_blank"} and go to **Customize → Connectors**.
  2. Click **+ Add** and select **Add custom connector**.
  3. Enter a name, e.g. *Finance Toolkit*, paste the URL and click **Continue**:
     ```
     https://financetoolkit.jeroenbouma.com/mcp
     ```
  4. Review the detected authentication settings. Claude detects that the server uses OAuth; leave that as it is and click **Continue**.
  5. Click **Add**. The first time Claude uses the connector, a browser window asks for your [FMP API key](/fmp){:target="_blank"}; enter it once and the server remembers it.

  On a Team or Enterprise plan, an owner adds the connector once under **Organization settings → Connectors** (**Add → Custom → Web**), after which members click **Connect** next to it under **Customize → Connectors**.

</details>

<details class="ft-details" id="remote-gemini-app" markdown="1">
  <summary><img class="ft-details__logo" src="/assets/images/logos/gemini.svg" alt=""> <h3>Gemini</h3></summary>

  The Gemini app on the web connects MCP servers through its Developer Mode. Whether it shows up depends on your account and country.

  1. Open [gemini.google.com](https://gemini.google.com){:target="_blank"}, click the gear next to your name at the bottom left and choose **Developer Mode**.
  2. In **Choose an app**, click **Create new**.
  3. Under **MCP server URL**, paste the URL and click **Next**:
     ```
     https://financetoolkit.jeroenbouma.com/mcp
     ```
  4. Gemini asks you to link your Google account to the server. Continue, and a browser window asks for your [FMP API key](/fmp){:target="_blank"}; enter it once and click **Authorize Access**.
  5. In a chat, type **@** to pick the Finance Toolkit, or just ask a financial question.

</details>

<details class="ft-details" id="remote-grok" markdown="1">
  <summary><img class="ft-details__logo ft-details__logo--mono" src="/assets/images/logos/grok.svg" alt=""> <h3>Grok</h3></summary>

  1. Open [Connectors](https://grok.com/connectors){:target="_blank"} on grok.com, click **New connector** and choose **Custom**.
  2. Enter a name, e.g. *Finance Toolkit*, and paste the URL:
     ```
     https://financetoolkit.jeroenbouma.com/mcp
     ```
  3. Save it. The first time Grok uses the connector, a browser window asks for your [FMP API key](/fmp){:target="_blank"}; enter it once.

</details>

<details class="ft-details" id="remote-copilot" markdown="1">
  <summary><img class="ft-details__logo" src="/assets/images/logos/copilot.svg" alt=""> <h3>Microsoft Copilot</h3></summary>

  Microsoft 365 Copilot reaches MCP servers through an agent you build in Copilot Studio, which needs a Copilot Studio licence or trial on your work account.

  1. In [Copilot Studio](https://copilotstudio.microsoft.com){:target="_blank"}, open an agent or click **Create → New agent**.
  2. Go to **Tools**, click **Add a tool**, then **New tool**, and choose **Model Context Protocol**.
  3. Enter a server name, e.g. *Finance Toolkit*, a short description such as *Financial ratios, valuation, risk and macro data*, and paste the URL:
     ```
     https://financetoolkit.jeroenbouma.com/mcp
     ```
  4. Under **Authentication**, choose **OAuth 2.0** and then **Dynamic discovery**: Copilot Studio registers itself with the server, so there's no client ID or secret to fill in. Click **Create**.
  5. Click **Next**, open the **Connection** list and choose **Create new connection**. A browser window asks for your [FMP API key](/fmp){:target="_blank"}; enter it once, then click **Add and configure**.
  6. To use it in Microsoft 365 Copilot or Teams, **Publish** the agent and add it under **Channels → Teams and Microsoft 365 Copilot**. Each person who uses it connects once with their own FMP key.

</details>

<details class="ft-details" id="remote-mistral" markdown="1">
  <summary><img class="ft-details__logo" src="/assets/images/logos/mistral.svg" alt=""> <h3>Mistral Le Chat</h3></summary>

  On a team plan, only an admin can add connectors.

  1. Open [Le Chat](https://chat.mistral.ai){:target="_blank"}, go to **Connectors** and click **+ Add Connector**.
  2. Open the **Custom MCP Connector** tab, enter a name, e.g. *Finance Toolkit*, and paste the URL:
     ```
     https://financetoolkit.jeroenbouma.com/mcp
     ```
  3. Connect it. A browser window asks for your [FMP API key](/fmp){:target="_blank"}; enter it once.

</details>

<details class="ft-details" id="remote-claude-code" markdown="1">
  <summary><i class="fas fa-terminal"></i> <h3>Claude Code</h3></summary>

  1. Run the following command once in your terminal:
     ```bash
     claude mcp add --transport http --scope user finance-toolkit https://financetoolkit.jeroenbouma.com/mcp
     ```
     `--scope user` makes the server available in every project; without it, it only applies to the current one.
  2. Start Claude Code, run `/mcp`, select *finance-toolkit* and choose **Authenticate**. The browser opens for the OAuth step where you enter your [FMP API key](/fmp){:target="_blank"}. You can also run `claude mcp login finance-toolkit` from the terminal.

</details>

<details class="ft-details" id="remote-chatgpt" markdown="1">
  <summary><i class="fas fa-comment-dots"></i> <h3>ChatGPT</h3></summary>

  ChatGPT adds custom MCP servers as plugins. Whether you can add one depends on your plan, and in a Business or Enterprise workspace an admin may need to allow it.

  1. Open [Plugins](https://chatgpt.com/plugins){:target="_blank"}, click the **+** button and select **Add custom MCP server**.
  2. Enter a name, e.g. *Finance Toolkit*, and under **Connection** paste the URL:
     ```
     https://financetoolkit.jeroenbouma.com/mcp
     ```
  3. Choose **OAuth** as the authentication, review the warning and confirm.
  4. Select **Create as a plugin** and install it.
  5. In a chat, type `@` and select *Finance Toolkit*. The first time, a browser window asks for your [FMP API key](/fmp){:target="_blank"}; enter it once.

</details>

<details class="ft-details" id="remote-codex" markdown="1">
  <summary><i class="fas fa-code"></i> <h3>Codex CLI</h3></summary>

  1. Run the following command once in your terminal:
     ```bash
     codex mcp add finance-toolkit --url https://financetoolkit.jeroenbouma.com/mcp
     ```
  2. Authenticate with `codex mcp login finance-toolkit`, which opens the browser for the OAuth step where you enter your [FMP API key](/fmp){:target="_blank"}.
  3. Start `codex` and the Finance Toolkit tools are available in every session.

</details>

<details class="ft-details" id="remote-vs-code" markdown="1">
  <summary><i class="fab fa-microsoft"></i> <h3>VS Code and GitHub Copilot</h3></summary>

  <a class="mcp-client__btn" href="https://vscode.dev/redirect/mcp/install?name=finance-toolkit&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Ffinancetoolkit.jeroenbouma.com%2Fmcp%22%7D">Add to VS Code <i class="fas fa-arrow-right" aria-hidden="true"></i></a>

  The button adds the server in one click. To add it by hand instead:

  1. Open the **Command Palette** (`Cmd+Shift+P` / `Ctrl+Shift+P`) and run **MCP: Add Server**.
  2. Select **HTTP** as the server type.
  3. Enter the URL `https://financetoolkit.jeroenbouma.com/mcp` and the server ID *finance-toolkit*.
  4. Choose where to save it: **Global** makes it available in every workspace, **Workspace** only in the current one.
  5. When the server starts for the first time, VS Code asks you to sign in; the browser then asks for your [FMP API key](/fmp){:target="_blank"}.

</details>

<details class="ft-details" id="remote-cursor" markdown="1">
  <summary><i class="fas fa-i-cursor"></i> <h3>Cursor</h3></summary>

  <a class="mcp-client__btn" href="cursor://anysphere.cursor-deeplink/mcp/install?name=finance-toolkit&config=eyJ1cmwiOiJodHRwczovL2ZpbmFuY2V0b29sa2l0Lmplcm9lbmJvdW1hLmNvbS9tY3AifQ%3D%3D">Add to Cursor <i class="fas fa-arrow-right" aria-hidden="true"></i></a>

  The button adds the server in one click. To add it by hand instead, add the server to `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` in your project, creating the file if needed:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "url": "https://financetoolkit.jeroenbouma.com/mcp"
      }
    }
  }
  ```

  Cursor picks the file up by itself. On the first tool call it opens the browser for the OAuth step where you enter your [FMP API key](/fmp){:target="_blank"}.

</details>

<details class="ft-details" id="remote-windsurf" markdown="1">
  <summary><i class="fas fa-wind"></i> <h3>Devin Desktop (Windsurf)</h3></summary>

  Devin Desktop is the new name of Windsurf.

  1. Add the server to `~/.config/devin/mcp_config.json` (`%APPDATA%\devin\mcp_config.json` on Windows), creating the file if needed:
     ```json
     {
       "mcpServers": {
         "finance-toolkit": {
           "url": "https://financetoolkit.jeroenbouma.com/mcp",
           "transport": "http"
         }
       }
     }
     ```
  2. In the Agents window, open **Customize → MCPs**, set **Install MCPs for** to **This computer** and switch the server on.
  3. Click **Authenticate** when the server asks for it; the browser then asks for your [FMP API key](/fmp){:target="_blank"}.

</details>

<details class="ft-details" id="remote-gemini" markdown="1">
  <summary><i class="fab fa-google"></i> <h3>Gemini CLI</h3></summary>

  1. Run the following command once in your terminal:
     ```bash
     gemini mcp add --transport http finance-toolkit https://financetoolkit.jeroenbouma.com/mcp
     ```
     Alternatively, add the entry to `~/.gemini/settings.json` by hand:
     ```json
     {
       "mcpServers": {
         "finance-toolkit": {
           "httpUrl": "https://financetoolkit.jeroenbouma.com/mcp"
         }
       }
     }
     ```
  2. Start `gemini` and run `/mcp auth finance-toolkit`; the browser opens for the OAuth step where you enter your [FMP API key](/fmp){:target="_blank"}. `/mcp` shows whether the server is connected.

</details>

</div>

### Local Clients

The local server runs on your own machine, for clients that can start a local process. One command sets it up: it finds your clients' config files and writes the entry, your FMP API key included:

<button type="button" class="mcp-copy mcp-copy--wide" data-copy="uvx --from &quot;financetoolkit[mcp]&quot; financetoolkit-mcp-setup" title="Copy the command"><code>uvx --from &quot;financetoolkit[mcp]&quot; financetoolkit-mcp-setup</code><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy</span></button>

To add it by hand instead, choose your client below and replace `FINANCIAL_MODELING_PREP_KEY` in its entry with your [FMP API key](/fmp){:target="_blank"}.

<div class="ft-tabs ft-tabs--guides" data-label="Step-by-step guide for" markdown="1">

<details class="ft-details" id="local-claude-desktop" markdown="1">
  <summary><i class="fas fa-robot"></i> <h3>Claude Desktop</h3></summary>

  <a class="mcp-client__btn" href="https://github.com/JerBouma/FinanceToolkit/releases/latest/download/financetoolkit.mcpb">Download the extension <i class="fas fa-download" aria-hidden="true"></i></a>

  The extension installs with a double-click and asks for your FMP API key. To edit the config file by hand instead:

  Open **Settings → Developer → Edit Config** in Claude Desktop, add the entry inside `mcpServers` of `claude_desktop_config.json` and restart Claude Desktop. The file lives in:

  - macOS: `~/Library/Application Support/Claude/`
  - Windows: `%APPDATA%\Claude\`
  - Linux: `~/.config/Claude/`

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-claude-code" markdown="1">
  <summary><i class="fas fa-terminal"></i> <h3>Claude Code</h3></summary>

  Run the following command once in your terminal; `--scope user` makes the server available in every project:

  ```bash
  claude mcp add --env FINANCIAL_MODELING_PREP_API_KEY=FINANCIAL_MODELING_PREP_KEY --transport stdio --scope user finance-toolkit -- uvx --from "financetoolkit[mcp]" financetoolkit-mcp
  ```

  Or edit `~/.claude.json` (create it if needed) and merge the entry inside the top-level `mcpServers`:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-codex" markdown="1">
  <summary><i class="fas fa-code"></i> <h3>Codex CLI</h3></summary>

  Run the following command once in your terminal:

  ```bash
  codex mcp add finance-toolkit --env FINANCIAL_MODELING_PREP_API_KEY=FINANCIAL_MODELING_PREP_KEY -- uvx --from "financetoolkit[mcp]" financetoolkit-mcp
  ```

  Or add the entry to `~/.codex/config.toml`:

  ```toml
  [mcp_servers.finance-toolkit]
  command = "uvx"
  args = ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"]
  env = { FINANCIAL_MODELING_PREP_API_KEY = "FINANCIAL_MODELING_PREP_KEY" }
  ```

</details>

<details class="ft-details" id="local-vs-code" markdown="1">
  <summary><i class="fab fa-microsoft"></i> <h3>VS Code and GitHub Copilot</h3></summary>

  **Workspace**: create or edit `.vscode/mcp.json` in your workspace root. This file uses `servers` as the top-level key (not `mcpServers`):

  ```json
  {
    "servers": {
      "finance-toolkit": {
        "type": "stdio",
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

  **Global (all workspaces)**: create or edit `~/.copilot/mcp-config.json`, which uses `mcpServers`:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-cursor" markdown="1">
  <summary><i class="fas fa-i-cursor"></i> <h3>Cursor</h3></summary>

  **Workspace**: create or edit `.cursor/mcp.json` in your workspace root:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

  **Global (all projects)**: create or edit `~/.cursor/mcp.json`:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-windsurf" markdown="1">
  <summary><i class="fas fa-wind"></i> <h3>Devin Desktop (Windsurf)</h3></summary>

  Edit `~/.config/devin/mcp_config.json` (`%APPDATA%\devin\mcp_config.json` on Windows; create it if needed), then switch the server on under **Customize → MCPs → This computer**:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-gemini" markdown="1">
  <summary><i class="fab fa-google"></i> <h3>Gemini CLI</h3></summary>

  Edit `~/.gemini/settings.json` (create it if needed):

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

</details>

</div>

## How It Works

You ask a question in plain English. The assistant looks up which calculation fits, asks the server for it and writes its answer around the numbers that come back. This section explains each step in plain words. Under **Technical details** you find how the code does it, for those who want to extend the server or check how it handles their key. The code itself is on [GitHub](https://github.com/JerBouma/FinanceToolkit/tree/main/financetoolkit/mcp_server){:target="_blank"}.

### Finding the Right Calculation

Giving an assistant 1400+ separate tools to choose from would confuse it, so the server groups them by theme into 33 tools, such as `valuation`, `risk` or `macroeconomics`. Each tool takes the name of the metric to calculate, and up to five at once. When the assistant connects, the server tells it to search first: the search tool understands the way analysts phrase things ("how expensive is the stock", "bankruptcy risk"), abbreviations such as P/E and VaR, and typos, and returns the exact call to make. If the assistant still asks the wrong tool, the tool that has the metric answers instead, and a misspelled name is read as the closest one that exists. That is also why smaller models such as Claude Haiku or GPT-5 mini work well with it.

<details class="ft-details ft-details--tech" id="tech-routing" markdown="1">
  <summary><i class="fas fa-code" aria-hidden="true"></i> <b>Technical details</b></summary>

The server lives in `financetoolkit/mcp_server/` and is built around a **router pattern**: rather than exposing each method as its own MCP tool, it registers 33 categorical master tools, each with an `indicator` parameter that selects the metric at call time.

#### Modules

| Module | Role |
|:---|:---|
| `mcp_controller.py` | Entry points (`main`, `setup`, `inspector`), config loading, server assembly, transport wiring |
| `auth/auth_model.py` | Per-request FMP API key resolution, token encryption and verification, OAuth 2.1 routes, HTTP auth middleware |
| `registry/registry_controller.py` | Builds and registers the categorical router tools on the FastMCP instance |
| `inspection/inspection_controller.py` | Static introspection of controller classes: method discovery and signature building |
| `registry/provider_model.py` | Routes tool calls to the correct Finance Toolkit module; manages Toolkit instance caching |
| `registry/tools_model.py` | Registers the three built-in search tools (categories, metrics per category, metric search) |
| `registry/formatting_model.py` | Converts any Finance Toolkit result (DataFrame, Series, dict, scalar) to a compact table of `columns` and `rows`, applies `limit` and `show_columns`, and cuts oversized answers to their most recent rows |
| `registry/coercion_model.py` | Best-effort type coercion for string values arriving from LLMs |
| `registry/diagnostics_model.py` | Collects the warnings and errors logged while a tool call runs, so an answer without data can say why, such as a missing API key or an unreachable source |
| `registry/series_model.py` | Resolves the indicator references the econometrics tool takes as input series |
| `setup/setup_model.py` | Interactive and CLI setup wizard: writes client configs |
| `analytics/` | Optional usage counter and its `/stats` page for a hosted server, with the totals per outcome (data, cut to size, empty, invalid or error) per tool and indicator, without arguments or other user input; off unless `FT_MCP_ANALYTICS=1` |

The data itself is cached by the Finance Toolkit's own SQLite cache (`financetoolkit/cache/`), the same one the Python package uses.

#### The Router Pattern

`ToolRegistry` reads the `tool_groups` list from `config.yaml`. Each entry is converted to a `RouterGroupSpec` NamedTuple that describes one master tool: its name, the controller class to introspect, and how methods are discovered.

For each group, `ControllerInspector` either:
- **Parses the source** of a nominated `collect_*` method on the controller class to find every `self.get_*()` call in the order they appear, or
- **Falls back** to an alphabetical scan of all `get_` methods on the class.

This produces an ordered list of indicator names. `_build_router_wrapper()` then constructs a single `wrapper(**kwargs)` closure that:

1. Reads the `indicator` argument, one name or a list of up to five, and matches it to the method list. An indicator of another tool is answered by that tool, a misspelling is read as the known name, and an unknown name gets suggestions from every tool.
2. Coerces all typed parameters from strings via `coercion_model.coerce_value()`.
3. Validates required inputs (`tickers` for equity tools, date formats).
4. Delegates to `ToolkitProvider.call_method()`.
5. Passes the result through `formatting_model.format_result()` and returns a compact table of `columns` and `rows`, with `_notes` on anything left out, ignored, assumed or converted and `_sources` naming the publishers the data comes from.

The wrapper's `__signature__` is replaced with a proper `inspect.Signature` so that FastMCP can introspect it and generate accurate JSON Schema for the LLM. Each parameter's description comes from the docstrings of the methods behind the tool, so the assistant reads the same explanation as the documentation. With `FT_MCP_COMPACT_TOOLS=1` a tool's description is cut to its first sentence and its parameters lose their descriptions, so a client that loads every tool on each run reads a few hundred characters per tool instead of tens of thousands; `search_metrics` with an indicator's name still gives what it calculates and its parameters.

#### Dispatch Categories

Every tool group has a `category` that controls how `ToolkitProvider` routes the call:

| Category | Behavior |
|:---|:---|
| `ticker` | Instantiates a `Toolkit(tickers=…)` object and calls a method on one of its sub-modules (e.g. `ratios`, `models`, `options`) |
| `toolkit` | Same Toolkit instance, but calls a method directly on the `Toolkit` class (e.g. `get_historical_data`) |
| `standalone` | Instantiates `Economics` or `FixedIncome` directly, no tickers required |
| `discovery` | Instantiates `Discovery(api_key=…)`, no tickers or dates required |
| `mixed` | Per-method routing table: each indicator maps to its own `(module, category)` pair |

#### Search Tools

`UtilityToolRegistry` registers three tools that operate on the tool index rather than routing to a controller:

- `search_metric_categories`: lists all registered categories and the number of tools in each.
- `search_by_category`: lists every indicator within a given category.
- `search_metrics`: ranks individual indicators, not tools, and returns each hit as a ready call line with its tool. The exact name of an indicator returns its full description and parameters instead. It understands analyst wording ("how expensive is the stock", "bankruptcy risk", "option greeks"), abbreviations such as P/E and VaR, and typos.

When a client connects, the server sends instructions that point the assistant to `search_metrics` first.

To explore the tools interactively, run `uvx --from "financetoolkit[mcp]" financetoolkit-mcp-inspector`.

</details>

### What Comes Back

Each answer is a small table with the field names and the values, with rates and ratios written as decimals (0.05 is 5%). The assistant keeps it small by asking only for what it needs: the last five years, a few columns, one value per week instead of per day, a series rebased to 100 or a ranking of the companies within each year. Next to the numbers, every answer says what was left out, assumed or converted (a ticker without data, a fiscal year mapped to a calendar year, a currency conversion) and which publishers the data comes from, so the assistant can mention both. An answer that is still too large is cut to its most recent rows, with a note on how to narrow the question. The data is cached, so asking about the same companies again is quick.

<details class="ft-details ft-details--tech" id="tech-answers" markdown="1">
  <summary><i class="fas fa-code" aria-hidden="true"></i> <b>Technical details</b></summary>

Every indicator tool takes these options:

- `limit` works like head and tail: `5` returns the first five periods, `-5` the last five. With several tickers in rows, it takes them per ticker.
- `show_columns` keeps only the fields you name, in any casing.
- `sample` (`weekly`, `monthly`, `quarterly` or `yearly`) keeps the last row of every period of a daily answer, so a 200-day moving average can be read once a week. It works together with `limit`.
- `indicator` takes up to five indicators of one tool as a list, each answered under its own name with the same arguments.
- `rebase_to` indexes a time series to 100 at its average over a base period: a year, a quarter such as `'2023Q4'`, a month, a day or a range such as `'2019-2020'`.
- `transform` applies steps to a time series in order, such as `sma:12`, `yoy`, `zscore:60`, `percentile:120`, `drawdown`, `compound`, `deseasonalize` (STL) or `hp_trend` and `hp_cycle` (Hodrick-Prescott), chained as `'log,hp_cycle'`.
- `point_in_time` returns financial statements and macroeconomic data as they were published at the time, so a backtest doesn't use figures that came out later.
- The `performance`, `risk`, `volatility_models`, `market_liquidity`, `systemic_risk`, `models`, `cost_of_capital`, `distress_models`, `quality_models` and `portfolio` tools take `risk_free_rate`: the US Treasury yield to use, `13w` (the 13-week bill), `5y`, `10y` (the default) or `30y`.
- An answer over 60,000 characters is cut to its most recent rows, with a note on how to narrow the request.
- Earnings call transcripts come back in full, one company and one fiscal period per call.
- Parameters that make a call very large are capped, such as 10,000 simulated draws or a backtest lookback of 504 days; a call over a limit is refused with the limit. On the hosted server a call stops after 180 seconds and each user has at most three calls running at a time.
- Notes in `_notes` say what was left out, ignored, assumed or converted: tickers without data, unknown columns, data that only exists yearly, a sample yield curve, assumed bond inputs, fiscal years mapped to calendar years and currency conversion.
- `_sources` names the publishers the data comes from, such as the IMF, Eurostat or Financial Modeling Prep.
- `rank=true` ranks the tickers or countries within every period, from the highest value to the lowest, with how far each stands from its neighbour.

#### Caching

`ToolkitProvider` caches `Toolkit` instances by a key derived from tickers, date range, quarterly flag, and a hash of the API key, so repeated calls for the same parameters reuse an existing instance. Standalone module instances are cached the same way. The provider keeps at most 64 `Toolkit` instances and 4 `Economics`, `FixedIncome` and `Discovery` instances, and drops the least recently used one first. An instance unused for 30 minutes is dropped as well and its memory handed back to the operating system, so a server that runs for days doesn't keep data it no longer answers from. An `Economics` instance holds the Global Macro Database, so one copy of that dataset is shared per process. Full DataFrame results are written to and read from `SQLiteCache` with configurable TTL.

</details>

### Your API Key Stays With You

The first time your assistant uses the hosted server, a browser page asks for your [FMP API key](/fmp){:target="_blank"}. The server doesn't store it. It locks the key inside an encrypted token that your assistant keeps and sends along with every question, and the server unlocks it only for the length of that one request. The token lasts 24 hours and renews itself for up to 90 days, so an assistant you use stays signed in. On a local install the key never leaves your computer: it sits in your client's config or in a `.env` file.

A [FRED key](https://fred.stlouisfed.org/docs/api/api_key.html){:target="_blank"} is optional and free. It adds Moody's US corporate bond yields and a few longer US series, such as nonfarm payrolls from 1939; everything else works without it.

<details class="ft-details ft-details--tech" id="tech-keys" markdown="1">
  <summary><i class="fas fa-code" aria-hidden="true"></i> <b>Technical details</b></summary>

The sign-in only applies to a server that runs the server over an HTTP transport (`MCP_TRANSPORT=sse` or `MCP_TRANSPORT=streamable-http`). For local clients running over stdio the API key comes from the environment and no OAuth handshake is needed.

#### Why OAuth

When the server is hosted at a remote URL, MCP clients (Claude Desktop, VS Code, Cursor, …) need a standard way to authenticate without the user manually pasting credentials into a config file. The MCP specification defines an OAuth 2.1 profile for exactly this purpose. The Finance Toolkit server implements that profile in full, including the PKCE extension that protects against authorization code interception.

The server carries **no user database**: it never writes the FMP API key to disk. Instead, the key is sealed inside an encrypted token that the client holds and sends with every request.

#### The OAuth Flow Step by Step

The complete flow from first connection to authorized tool call:

1. **Discovery:** The MCP client connects to `/mcp` or `/sse` without a token. `MCPAuthMiddleware` returns HTTP 401 with a `WWW-Authenticate: Bearer resource_metadata="…/.well-known/oauth-protected-resource"` header. The client fetches that URL to learn the authorization server location, then fetches `/.well-known/oauth-authorization-server` for the full OAuth metadata (authorization endpoint, token endpoint, PKCE methods, scopes).

2. **Dynamic client registration:** The client POSTs its `client_name` and `redirect_uris` to `/oauth/register`. The server returns a `client_id` that holds the name and redirect URIs, signed with a key derived from the server secret, so registration stores nothing and the redirect URIs cannot be swapped: an authorization only goes back to one of the client's own URIs.

3. **Authorization request:** The client generates a PKCE `code_verifier` (a cryptographically random string) and derives `code_challenge = BASE64URL(SHA-256(code_verifier))`. It redirects the user's browser to `/oauth/authorize?client_id=…&redirect_uri=…&code_challenge=…&code_challenge_method=S256&state=…`.

4. **User consent:** The server renders a branded HTML page asking for the user's FMP API key. The user enters the key and clicks "Authorize". The form POSTs to `/oauth/authorize`.

5. **Authorization code issuance:** The server keeps the FMP key, `client_id`, `redirect_uri`, `code_challenge` and `code_challenge_method` in memory under a random, single-use authorization code that expires after 5 minutes. The browser is redirected to `redirect_uri?code=<code>&state=<state>`.

6. **Token exchange:** The client POSTs to `/oauth/token` with `grant_type=authorization_code`, the `code`, and the original `code_verifier`. The server: (a) takes the code out of memory, so it works only once and only before it expires, (b) checks that `client_id` and `redirect_uri` match the authorization, and (c) validates PKCE by computing `BASE64URL(SHA-256(code_verifier))` and comparing it with the stored `code_challenge` using a constant-time `hmac.compare_digest`. If all checks pass, the server issues an access token that lasts 24 hours and a refresh token that lasts 90 days. Both hold the FMP key (and the FRED key, when given) encrypted. When the access token expires, the client POSTs `grant_type=refresh_token` and receives a new pair, so a client in use stays signed in.

7. **Authorized requests:** The client sends every subsequent MCP request with an `Authorization: Bearer <access_token>` header. `MCPAuthMiddleware` intercepts the request, calls `get_api_key_from_request()`, which decrypts the token, checks that it is an access token that has not expired, and reads the FMP key from it. The key is then available to `ToolkitProvider.call_method()` via `resolve_api_key()` for the lifetime of that request only. Nothing is written to disk.

#### Token Encryption

The access and refresh tokens are encrypted with Fernet (AES-128-CBC with an HMAC-SHA256) under a key derived from the server secret, so a token that shows up in a log, a proxy or another client does not reveal the keys. The secret is loaded from the `FT_MCP_SECRET_KEY` environment variable if set, or generated on first run and kept in `~/.config/financetoolkit/.mcp_secret`. Rotating it ends every token at once.

#### API Key Resolution Order

`resolve_api_key()` checks the following sources in priority order for every tool call:

| Priority | Source | Used when |
|:---|:---|:---|
| 1 | `x-fmp-api-key` / `x-financial-modeling-prep-api-key` header | Direct header injection (advanced clients) |
| 2 | `Authorization: Bearer <token>` header | Standard OAuth access token (holds the FMP key, encrypted) |
| 3 | `fmp_api_key` / `api_key` / `fmp_key` query parameter | Query-string access (fallback) |
| 4 | `FINANCIAL_MODELING_PREP_API_KEY` env var | Local stdio transport, or the server's own key for HTTP callers when `FT_MCP_ALLOW_ANONYMOUS=1` is set as well |

When an access token is found in any of these positions, it is decrypted and its expiry checked before the key is read. An expired or invalid token is answered with a 401 so the client signs in again, and is never passed on as a key. Any other string is accepted as a bare API key. The env-var path is checked last so that a per-request key from an OAuth flow always takes precedence. On a local install that variable comes from the client's config: the `env` block of the server entry holds either `FINANCIAL_MODELING_PREP_API_KEY` with the key inline, or `FINANCETOOLKIT_ENV_FILE` with the path to a `.env` file that contains `FINANCIAL_MODELING_PREP_API_KEY=FINANCIAL_MODELING_PREP_KEY`. When both are present, the inline key wins.

The optional FRED key follows the same pattern through `resolve_fred_api_key()`: the `x-fred-api-key` header, a `fred_api_key` claim on the bearer token, a `fred_api_key` / `fred_key` query parameter, and finally the `FRED_API_KEY` environment variable as the server-wide fallback. It is resolved per request and passed to the Economics and Fixed Income modules; when it is absent those modules simply skip the handful of FRED-backed indicators and everything else continues to work. The key is free ([register for one here](https://fred.stlouisfed.org/docs/api/api_key.html){:target="_blank"}). Moody's US corporate bond yields need it, and a few series go back further with it, such as nonfarm payrolls from 1939; most other US series come straight from their publishers without it.

#### Security Properties

- **No server-side credential storage**: the FMP API key lives only in the user's browser during the consent step, in memory for the at most 5 minutes until the authorization code is exchanged, and in the encrypted access token (24 hours) and refresh token (90 days) held by the MCP client. The server never writes it to a database or log.
- **PKCE (S256)**: prevents an attacker who intercepts the authorization code redirect from exchanging the code for a token, because they do not have the `code_verifier` that only the originating client holds.
- **Encrypted tokens**: tokens are encrypted and authenticated, so a forged or tampered token is rejected before any key is read, and a token in a log reveals nothing. An access token only works as an access token and a refresh token only as a refresh token.
- **Constant-time comparison**: `hmac.compare_digest` is used for PKCE validation and for the signed `client_id`, removing timing side-channels.
- **Endpoint isolation**: `MCPAuthMiddleware` only protects `/sse`, `/messages`, and `/mcp`. The discovery endpoints (`/.well-known/*`), OAuth routes (`/oauth/*`), and `/health` are always open so clients can complete the authorization flow without a chicken-and-egg problem.
- **stdio is unaffected**: all of the above is bypassed entirely for local stdio clients. The FMP key is read once at startup from the process environment and never touches the HTTP layer.

</details>

### Running It Yourself

The local server runs the same code on your own computer. You don't need to install Python for it: [uv](https://docs.astral.sh/uv/getting-started/installation/){:target="_blank"} downloads the right Python and the package by itself. The setup command from [Local Clients](#local-clients) finds your assistants' config files, adds the Finance Toolkit next to any servers that are already there and saves your FMP key (and a FRED key, if you have one) in a `.env` file. It also installs the extra packages the `econometrics` tool needs, so that tool works straight away. To share one server with a team, you can host it over HTTP as well; [Hosting the Finance Toolkit MCP Server](/articles/hosting-the-finance-toolkit-mcp-server) walks through that.

<details class="ft-details ft-details--tech" id="tech-self-hosting" markdown="1">
  <summary><i class="fas fa-code" aria-hidden="true"></i> <b>Technical details</b></summary>

#### Startup Sequence

When the server process starts (`uvx … financetoolkit-mcp`), `mcp_controller._build_mcp_app()` runs these steps in order:

1. **Load environment**: resolves the FMP API key from the process environment, a local `.env` file, or the global Finance Toolkit config path (`~/.config/financetoolkit/.env`). When the key is already present in the environment (e.g. injected by the client's `env` block) the file lookup is skipped entirely.
2. **Read `config.yaml`**: a single YAML file in the same package directory drives all registration: which controller classes exist (`module_class_map`), which methods to skip (`skip_methods`), which parameters the wrapper always handles (`init_handled_params`), and the full ordered list of tool groups (`tool_groups`).
3. **Instantiate subsystems**: a `ToolkitProvider` (with its `SQLiteCache`), a `ControllerInspector`, a `ToolRegistry`, and a `UtilityToolRegistry` are all constructed and wired together.
4. **Register tools**: `ToolRegistry.register_all_tools()` registers the router groups, then `UtilityToolRegistry.register_all_tools()` registers the utility tools.
5. **Register OAuth routes**: `register_auth_routes(mcp)` attaches the OAuth 2.1 endpoints and the `/health` route to the FastMCP instance.
6. **Start transport**: the `MCP_TRANSPORT` environment variable selects the runtime mode. `stdio` (the default) is used for local clients; `sse` and `streamable-http` are used for hosted deployments. For HTTP transports, `MCPAuthMiddleware` and `CORSMiddleware` are layered onto the Starlette app before Uvicorn starts. The server listens on `MCP_HOST`, which defaults to `127.0.0.1` (this computer only), and behind a reverse proxy `FORWARDED_ALLOW_IPS` names the proxies whose forwarded headers it trusts. A hosted server also answers a call with a timeout after 180 seconds and lets each user (an API key) run at most three calls at a time. The HTTP transports keep no session: every request stands on its own, and an address pasted with a trailing space or dot still reaches `/mcp`.

#### Setup Wizard

`setup_model.py` powers both the interactive wizard (`financetoolkit-mcp-setup`) and the non-interactive `--client` CLI path. It locates and merges the `finance-toolkit` MCP entry into each client's JSON config file without disturbing other server entries, and writes the FMP API key to `~/.config/financetoolkit/.env`. It picks up a `FRED_API_KEY` from your environment or `.env` file as well. The `financetoolkit[mcp]` package it installs includes the `econometrics` extra, so `statsmodels` and `linearmodels` come along and the `econometrics` tool works out of the box.

#### Hosting It Over HTTP

Start the server with `MCP_TRANSPORT=streamable-http`. Every request stands on its own, so a conversation that resumes after a pause doesn't lose its connection. With `FINANCIAL_MODELING_PREP_API_KEY` set on the server, callers still sign in or bring their own key, unless you also set `FT_MCP_ALLOW_ANONYMOUS=1` to let them use yours.

</details>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Finance Toolkit MCP Server",
  "alternateName": "FinanceToolkit MCP",
  "url": "https://www.jeroenbouma.com/projects/financetoolkit/mcp",
  "applicationCategory": "FinanceApplication",
  "operatingSystem": "Any",
  "softwareVersion": "2.2.0",
  "license": "https://github.com/JerBouma/FinanceToolkit/blob/main/LICENSE",
  "codeRepository": "https://github.com/JerBouma/FinanceToolkit",
  "installUrl": "https://financetoolkit.jeroenbouma.com/mcp",
  "offers": {
    "@type": "Offer",
    "price": "0",
    "priceCurrency": "USD"
  },
  "author": {
    "@type": "Person",
    "name": "Jeroen Bouma",
    "url": "https://www.jeroenbouma.com"
  },
  "description": "Open-source Model Context Protocol server that gives Claude, ChatGPT, Cursor, VS Code and other AI assistants access to 1400+ financial analysis methods: ratios, valuation models, technical indicators, risk metrics and macroeconomic data.",
  "featureList": [
    "1400+ financial methods, models and indicators",
    "Hosted server, no installation required",
    "OAuth 2.1 with PKCE, API key never stored",
    "Macroeconomic data for 60+ countries",
    "Works with any MCP-compatible client"
  ]
}
</script>

{% include mcp-page-script.html %}

{% include ft-charts-script.html %}

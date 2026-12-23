---
title: How to Connect Grok to Live Financial Data for Stock Analysis
seo_title: "Connect Grok to Live Financial Data"
date: 2027-03-30 15:00:00 +0200
last_modified_at: 2027-02-10
permalink: /articles/connect-grok-to-financial-data
excerpt: "Grok reads the news quickly, but a net debt to EBITDA or a Taylor rule rate has to be calculated from filings and data series. With the free, hosted Finance Toolkit MCP server you add live financial data and 1400+ analysis methods to Grok as a custom connector in three steps, with nothing to install."
description: "Connect Grok to live financial data with the free Finance Toolkit MCP server: three steps, then leverage, earnings quality, volatility, bond spreads and macro data."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [MCP Server, Finance How-to]
share: true
standfirst: "Grok can tell you what people are saying about a stock today. With a free server connected, it can also tell you how much debt the company carries, or whether a central bank is behind the curve."
key_points:
  - "Three steps add the server to Grok as a custom connector, with nothing to install. xAI lists connectors for all Grok users; on Grok Business and Enterprise a team admin adds it first."
  - "Ten worked questions show what the server returns, such as a price-to-sales ratio of 101.9 for Palantir in 2025 against 4.9 for Salesforce."
  - "FMP's free plan allows 250 requests a day and five years of US data, so a broad screen can use it up quickly."
image: /assets/images/projects/FinanceToolkitMCP.jpg
cover:
  image: /assets/images/articles/connect-grok-to-financial-data/cover.jpg
  alt: "Six telephone operators with headsets seated in a row at a long manual switchboard, connecting calls with patch cords."
  credit: "Telephone operators, Harris & Ewing, between 1914 and 1917, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:TELEPHONE_OPERATORS_LOC_hec.04117.jpg"
  creator: "Harris & Ewing"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
Ask Grok what AT&T's net debt to EBITDA was in 2022 and it searches the web and X, which it does quickly. The figure you get then comes from a post or an article, with someone else's definition of EBITDA and fiscal year. A figure that has to be calculated, such as a Beneish M-Score (a test for manipulated accounts) or the interest rate a Taylor rule calls for, is rarely written down anywhere, and when a model answers from memory it tends to produce plausible-sounding mistakes.

You can solve this by giving Grok a tool that fetches the data and does the calculation. The [Model Context Protocol](https://modelcontextprotocol.io){:target="_blank"} (MCP) is the open standard for such tools, and Grok supports it through custom connectors. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp) is a free, hosted server that connects Grok to financial statements, 80+ ratios, valuation models, risk and performance metrics, technical indicators and macro data for 60+ countries. Every calculation runs through the open-source [Finance Toolkit](/projects/financetoolkit), so the number in the chat is the number you would get by running the code yourself.

<div class="ca-strip">
  <div><strong>3 steps</strong><span>to add the server to Grok as a custom connector</span></div>
  <div><strong>1400+</strong><span>financial methods behind 33 tools, plus 3 for search</span></div>
  <div><strong>10</strong><span>real questions answered below, with charts</span></div>
  <div><strong>Free</strong><span>hosted server, open-source code</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free, hosted and open source</p>
  <p>One URL gives Grok, Claude, ChatGPT, Gemini and other AI assistants access to 1400+ financial methods, financial statements and macro data for 60+ countries.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit/mcp" class="hp-btn hp-btn--primary">Explore the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/mcp#remote-grok" class="hp-btn hp-btn--ghost">Install guide</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fas fa-comments" aria-hidden="true"></i><p class="ca-card-title">A Grok account</p><p>Connectors work on every Grok account. On Grok Business and Enterprise, a team admin has to add the connector before members can use it.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>Company data comes from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan allows 250 requests a day and five years of US data, and several questions below go back further than that. Macro data needs no key.</p></div>
</div>

Connectors are set up on grok.com. The server has to be reachable over the internet, which the hosted Finance Toolkit server is, so there is no tunnel or local setup involved.

You enter the FMP key once, on a standard OAuth page the server opens on first use. It is passed along with each request and never stored. If you would rather not use the hosted server, the [local installation](/projects/financetoolkit/mcp#local-clients) runs the same server on your own machine with one `uvx` command, but Grok's connectors only accept a public URL, so that route is for other clients.

## Connecting Grok

Grok adds an MCP server as a custom connector. On grok.com:

1. Open [Connectors](https://grok.com/connectors){:target="_blank"}, click **New Connector** and choose **Custom**.
2. Paste the server URL, and give it a name such as *Finance Toolkit* when the form asks for one:

    ```
    https://financetoolkit.jeroenbouma.com/mcp
    ```

3. Complete the sign-in. A browser window asks for your FMP key; enter it once.
4. Start a new chat and ask a financial question. Grok finds the server's tools and uses them when your question needs them.
{: .ca-steps}

You don't have to install or update anything, as the hosted server always runs the latest Finance Toolkit release.

On Grok Business and Enterprise there is one step before this. A team admin with **Team Read-Write** permissions opens [console.x.ai](https://console.x.ai){:target="_blank"}, goes to **Grok Business → Connectors**, clicks **+ Add Connector**, selects **Other** and enters the same URL. Each member then connects their own account on grok.com as above, with their own FMP key. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp#remote-grok) page keeps the steps current when Grok's menus change.

## Connecting Through the xAI API

If you build on Grok yourself, the xAI API can call the same server from a request, with no connector to set up. xAI calls this [remote MCP tools](https://docs.grok.com/docs/guides/tools/remote-mcp-tools){:target="_blank"}. There is no browser for the sign-in here, so the FMP key goes along in a header that the server reads. In a terminal, with your xAI key in `XAI_API_KEY`:

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "What is the net debt to EBITDA of Verizon, AT&T and T-Mobile since 2019?",
    "tools": [{
      "type": "mcp",
      "server_url": "https://financetoolkit.jeroenbouma.com/mcp",
      "server_label": "finance-toolkit",
      "headers": {"x-fmp-api-key": "FINANCIAL_MODELING_PREP_KEY"}
    }]
  }'
```

The key then travels with each request through xAI to the server, so treat the script like any other place where you keep a key. Next to that, all 36 of the server's tools go into the model's context unless you limit them with `allowed_tools`. Naming the few you need, such as `solvency` and `valuation`, keeps the request smaller. This route works well when you want to build on the numbers, for example to have Grok write a notebook or report around the data from the server.

## What You Can Ask

You can ask in plain English without naming a tool or an indicator, because the assistant chooses those from your question. Below are ten real questions, and each chart is the data the server's tools return for that question, with data up to December 10, 2026. **The question is what you type, the chart is the data that comes back.** Paste any of them into Grok as they are, or swap in your own tickers. You can find ten other questions in [the Claude version of this guide](/articles/connect-claude-to-financial-data).

<div class="ca-nav">
  <a href="#telecom-debt"><i class="fas fa-tower-cell" aria-hidden="true"></i>Telecom debt</a>
  <a href="#earnings-quality"><i class="fas fa-magnifying-glass-dollar" aria-hidden="true"></i>Earnings quality</a>
  <a href="#software-valuations"><i class="fas fa-laptop-code" aria-hidden="true"></i>Software valuations</a>
  <a href="#buybacks-and-dividends"><i class="fas fa-hand-holding-dollar" aria-hidden="true"></i>Buybacks and dividends</a>
  <a href="#crypto-volatility"><i class="fab fa-bitcoin" aria-hidden="true"></i>Crypto-linked volatility</a>
  <a href="#arkk-capture"><i class="fas fa-rocket" aria-hidden="true"></i>ARKK in up and down days</a>
  <a href="#sector-returns"><i class="fas fa-layer-group" aria-hidden="true"></i>Sector returns</a>
  <a href="#euro-bond-spreads"><i class="fas fa-euro-sign" aria-hidden="true"></i>Euro bond spreads</a>
  <a href="#household-savings"><i class="fas fa-piggy-bank" aria-hidden="true"></i>Household savings</a>
  <a href="#taylor-rule"><i class="fas fa-landmark" aria-hidden="true"></i>The Taylor rule</a>
</div>

### How much debt do Verizon, AT&T and T-Mobile carry? {#telecom-debt}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What is the net debt to EBITDA of Verizon, AT&amp;T and T-Mobile for each year since 2019? Which one carries the most debt for what it earns?<span class="ca-q__tool">Finance Toolkit MCP · solvency · net debt to EBITDA</span></p></div>

<div class="ca-nums"><span><b>3.67</b>T-Mobile 2025</span><span><b>3.46</b>AT&amp;T</span><span><b>3.42</b>Verizon</span><span><b>11.24</b>AT&amp;T 2022</span></div>

Net debt to EBITDA is the debt minus the cash, divided by a year of earnings before interest, taxes, depreciation and amortization, which is roughly the number of years it would take to pay the debt off. The three lines end up close together:

{% include ft-chart.html id="grokft-telecoms" src="/assets/data/article-charts.json" label="Net debt to EBITDA of Verizon, AT&T and T-Mobile" %}

T-Mobile had the highest ratio in 2020 and 2021, the first years after its merger with Sprint, and reached 5.31 in 2022. AT&T's spike to 11.24 in that same year is an accounting effect, because it wrote down goodwill (it lowered the book value of past acquisitions), which lowered the EBITDA the ratio is calculated on. A year later it was back at 3.40. Verizon's ratio rose from 2.74 in 2019 to 4.27 in 2023 and has come down since.

<div class="ca-take"><p>All three ended 2025 between 3.4 and 3.7 times EBITDA. One year can look alarming because of a write-down, so ask for several years before drawing a conclusion.</p></div>

### Do any of these companies show signs of earnings manipulation? {#earnings-quality}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Calculate the Beneish M-Score of Super Micro Computer, Boeing, Intel and Nike for the last six fiscal years. Does any of them cross the warning threshold?<span class="ca-q__tool">Finance Toolkit MCP · quality models · Beneish M-Score</span></p></div>

<div class="ca-nums"><span><b>0.50</b>Super Micro Computer 2024</span><span><b>−1.00</b>Super Micro Computer 2022</span><span><b>−2.00</b>Nike 2020</span><span><b>−4.75</b>Boeing 2024</span></div>

The Beneish M-Score combines eight changes in the financial statements, such as receivables that grow faster than sales or falling margins, into one score. Messod Beneish found that companies caught manipulating their earnings tended to score above −1.78. One line crosses that level twice:

{% include ft-chart.html id="grokft-beneish" src="/assets/data/article-charts.json" label="Beneish M-Score of Super Micro Computer, Boeing, Intel and Nike" %}

Super Micro Computer scored −1.00 in fiscal 2022 and 0.50 in fiscal 2024, the year in which its auditor resigned and its annual report came months late. Part of that score is plain growth, as its revenue more than doubled that year. Its fiscal 2026 statements, which the chart leaves out because the other three have not reported that year yet, score 0.09. Boeing, Intel and Nike stayed below the threshold in every year, and Nike came closest with −2.00 in 2020.

<div class="ca-take"><p>The M-Score flags statements that look like those of past manipulators. Fast growth alone can push a company over the line, so a high score is a reason to read the filings closely.</p></div>

### What are investors paying for software revenue? {#software-valuations}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare the price-to-sales ratio of Palantir, ServiceNow, Adobe and Salesforce with their revenue growth since 2020.<span class="ca-q__tool">Finance Toolkit MCP · valuation · price to sales, market data · income statement</span></p></div>

<div class="ca-nums"><span><b>101.9</b>Palantir P/S 2025</span><span><b>12.1</b>ServiceNow</span><span><b>5.8</b>Adobe</span><span><b>4.9</b>Salesforce</span></div>

The price-to-sales ratio is the market value of a company divided by a year of revenue. It is the usual yardstick for software companies, because their profits are often small or distorted by stock-based pay. Palantir's line leaves the others behind from 2024 onwards:

{% include ft-chart.html id="grokft-software" src="/assets/data/article-charts.json" label="Price to sales and revenue growth of Palantir, ServiceNow, Adobe and Salesforce" %}

In 2022 Palantir was valued at 7.0 times its revenue, close to Salesforce. By 2025 it was 101.9, while Adobe and Salesforce got cheaper on this measure than in any other year in the chart. The second tab shows part of the reason: Palantir's revenue grew 56.2% in 2025, against 10.5% for Adobe and 9.6% for Salesforce.

<div class="ca-take"><p>Faster growth explains a higher multiple, but Palantir grows about six times as fast as Salesforce, while its price-to-sales ratio is about twenty times as high. Ask for both before comparing valuations.</p></div>

### How much cash do Apple, Alphabet, Meta and JPMorgan return through buybacks? {#buybacks-and-dividends}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show the buyback yield and the dividend yield of Apple, Alphabet, Meta and JPMorgan Chase since 2020. Which returns the most cash to shareholders?<span class="ca-q__tool">Finance Toolkit MCP · valuation · buyback yield, dividend yield</span></p></div>

<div class="ca-nums"><span><b>5.2%</b>JPMorgan Chase 2025, together</span><span><b>2.8%</b>Apple</span><span><b>1.9%</b>Meta</span><span><b>1.5%</b>Alphabet</span></div>

The buyback yield is the money spent on buying back shares, minus new shares issued, as a share of the market value. For the three technology companies it is far larger than the dividend:

{% include ft-chart.html id="grokft-payouts" src="/assets/data/article-charts.json" label="Buyback yield and dividend yield of Apple, Alphabet, Meta and JPMorgan Chase" %}

Meta's buybacks peaked at 8.6% of its market value in 2022, a year in which its share price fell sharply, so the same dollars bought a larger part of the company. Alphabet's buyback yield fell from 5.1% in 2022 to 1.2% in 2025. Alphabet and Meta only started paying a dividend in 2024. JPMorgan Chase had a buyback yield of 3.5% and a dividend yield of 1.7% in 2025.

<div class="ca-take"><p>The bank returned the most cash for its price in 2025. Looking at the dividend yield alone would miss most of what Apple, Alphabet and Meta return.</p></div>

### How volatile are Coinbase, Strategy and Tesla? {#crypto-volatility}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show the volatility of Coinbase, Strategy, Tesla and SPY for each month of 2026.<span class="ca-q__tool">Finance Toolkit MCP · volatility models · volatility</span></p></div>

<div class="ca-nums"><span><b>39.5%</b>Strategy, February</span><span><b>34.9%</b>Coinbase, February</span><span><b>22.0%</b>Tesla, November</span><span><b>9.2%</b>SPY, November</span></div>

Volatility here is the standard deviation of the daily returns within a month, scaled to a month: in other words, how much the price swings. The two companies that move with the price of bitcoin are at the top of the chart in every month but November:

{% include ft-chart.html id="grokft-volatility" src="/assets/data/article-charts.json" label="Monthly volatility of Coinbase, Strategy, Tesla and SPY in 2026" %}

Strategy, the former MicroStrategy, which holds bitcoin on its balance sheet, never went below 18.4% in a month, and Coinbase never below 14.8%. In an ordinary month SPY, a fund that tracks the S&P 500, stayed around 3%. November stands out for SPY and Tesla: SPY's volatility nearly tripled to 9.2%, and Tesla's reached 22.0%, its highest of the year and above that of Coinbase.

<div class="ca-take"><p>Strategy and Coinbase moved five to ten times as much as SPY in most months. Volatility measures the size of the moves, up and down alike.</p></div>

### How does ARKK do on the market's up and down days? {#arkk-capture}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Calculate the upside and downside capture ratios of ARKK and QQQ against the S&amp;P 500 for each year since 2019.<span class="ca-q__tool">Finance Toolkit MCP · performance · capture ratios</span></p></div>

<div class="ca-nums"><span><b>2.24</b>ARKK upside 2026</span><span><b>2.47</b>ARKK downside 2026</span><span><b>1.50 / 1.53</b>QQQ 2026</span></div>

ARKK is the ARK Innovation fund. The upside capture ratio is a fund's average return on the days the S&P 500 rose, divided by that of the S&P 500. The downside capture does the same for the days it fell. Watch the second tab:

{% include ft-chart.html id="grokft-capture" src="/assets/data/article-charts.json" label="Upside and downside capture of ARKK and QQQ" %}

ARK Innovation's downside capture was 2.0 or higher in every year except 2020, so on an average down day it lost at least twice as much as the market. The year that made its name is 2020: on an average up day it rose 1.44 times as much as the market, and on an average down day it fell only as much as the market. QQQ, which follows the Nasdaq-100, moves more than the market too, but its two ratios stay close to each other.

<div class="ca-take"><p>In six of the eight years ARKK captured more of the market's falls than of its rises. A fund like that needs a strong market to keep up, which 2020 had.</p></div>

### Which sectors led the S&P 500 in 2026? {#sector-returns}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Rank the eleven Select Sector SPDR ETFs by their return since the start of 2026 and compare them with the S&amp;P 500.<span class="ca-q__tool">Finance Toolkit MCP · performance · returns</span></p></div>

<div class="ca-nums"><span><b>+38.0%</b>Energy</span><span><b>+3.8%</b>S&amp;P 500</span><span><b>+7.2%</b>Technology</span><span><b>−5.5%</b>Communication Services</span></div>

Each fund holds the S&P 500 companies of one sector, so together they show where the index's return came from. The orange bar is the S&P 500 itself:

{% include ft-chart.html id="grokft-sectors" src="/assets/data/article-charts.json" label="Returns of the S&P 500 sector funds in 2026" %}

Energy rose 38.0% from January 2 to December 10, ten times as much as the index. Consumer staples and health care, two sectors that tend to hold up in bad times, came next with about 17% to 18%. Technology beat the index with 7.2%, while communication services and consumer discretionary, the funds that hold Alphabet, Meta, Amazon and Tesla, lost money.

<div class="ca-take"><p>Six of the eleven sector funds beat the S&P 500's 3.8% in 2026. The two that lost money hold some of the index's largest companies.</p></div>

### Is France now riskier than Italy for bond investors? {#euro-bond-spreads}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show the 10-year government bond yields of Germany, France, Italy and Spain since 2019, and the spread of each over Germany.<span class="ca-q__tool">Finance Toolkit MCP · rates · long-term interest rates</span></p></div>

<div class="ca-nums"><span><b>4.90%</b>France, October 2026</span><span><b>4.68%</b>Italy</span><span><b>4.07%</b>Spain</span><span><b>3.42%</b>Germany</span></div>

The spread over Germany is the extra yield a government pays to borrow for ten years compared with the German government, a market price for the risk investors see. Two lines change places at the end of the chart:

{% include ft-chart.html id="grokft-bonds" src="/assets/data/article-charts.json" label="10-year government bond yields in the euro area and their spread over Germany" %}

In May 2019 Italy paid 2.78 percentage points more than Germany, and France 0.44 points. By October 2026 France's spread had widened to 1.49 points and Italy's narrowed to 1.26, so the French government paid more to borrow for ten years than the Italian one. Spain's spread was 0.66 points. The second tab shows that all four yields rose in 2026, with Germany's at 3.47% in September, its highest in the chart.

<div class="ca-take"><p>From July 2026 onwards France borrowed at a higher 10-year yield than Italy, after paying 1.8 points less on average in 2019.</p></div>

### How much are households saving? {#household-savings}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How has the household savings rate developed in the United States, Germany, the United Kingdom and France since 2015?<span class="ca-q__tool">Finance Toolkit MCP · macroeconomics · household savings rate</span></p></div>

<div class="ca-nums"><span><b>19.0%</b>Germany, 2026 Q2</span><span><b>16.9%</b>France</span><span><b>10.5%</b>United States</span><span><b>9.0%</b>United Kingdom</span></div>

The savings rate is the share of their disposable income that households don't spend. The spike of 2020, when shops closed and governments paid incomes, shows up in all four countries:

{% include ft-chart.html id="grokft-savings" src="/assets/data/article-charts.json" label="Household savings rate in the United States, Germany, the United Kingdom and France" %}

After that the countries went different ways. In the second quarter of 2022, while prices rose quickly, the rate fell to 3.5% in the United Kingdom and to 9.1% in the United States. German and French households kept saving more than before: Germany saved 19.0% of its income in the second quarter of 2026 and France 16.9%, both above their rates of 2019.

<div class="ca-take"><p>Of the four, only American households save a smaller share of their income than in 2019: 10.5%, against 12.5% to 13.9% then.</p></div>

### Were the Federal Reserve and the Bank of England behind the curve? {#taylor-rule}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare the policy rates of the Federal Reserve and the Bank of England with the Taylor rule since 2015. When was policy looser than the rule?<span class="ca-q__tool">Finance Toolkit MCP · rates · Taylor rule</span></p></div>

<div class="ca-nums"><span><b>1.7% vs 12.7%</b>Fed rate and rule, 2022</span><span><b>1.5% vs 15.3%</b>Bank of England, 2022</span><span><b>4.25% vs 6.0%</b>Bank of England, 2025</span></div>

John Taylor's rule of 1993 sets the policy rate from inflation and the output gap, which is how far the economy runs above or below what it can sustain. The rule takes 2% plus inflation, then adds half of the amount by which inflation is above its 2% target (or subtracts it when inflation is below) and half of the output gap. Central banks don't follow it mechanically, but it shows when policy was loose or tight. Each tab is one central bank:

{% include ft-chart.html id="grokft-taylor" src="/assets/data/article-charts.json" label="Policy rates of the Federal Reserve and the Bank of England and the Taylor rule" %}

In 2022 the rule called for 12.7% in the United States and 15.3% in the United Kingdom, while both central banks averaged under 2% that year. By 2024 the Federal Reserve was within 0.3 points of the rule, and the Bank of England's average rate of 5.11% was even above the rule's 4.76%. In 2025 the rule was above both rates again, by 0.8 points in the US and 1.8 points in the UK.

<div class="ca-take"><p>Both central banks were far behind the rule in 2021 and 2022. Some of that gap is deliberate. A rule with fixed weights responds in full to every rise in inflation, including one caused by energy prices, which central banks tend to look past.</p></div>

Every answer maps to a documented Finance Toolkit method, so you can look up exactly how a number was calculated in the [documentation](/projects/financetoolkit/docs). The [Playground](/projects/mcp-chat?server=ft) has the server's answers to many more questions.

<div class="article-cta">
  <p class="article-cta__title">Ask your own questions</p>
  <p>These ten examples use a fraction of what the server can do. Add it to Grok and ask about any company, index, sector or economy, and the server calculates the answer from the data.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit/mcp#remote-grok" class="hp-btn hp-btn--primary">Connect the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/mcp-chat?server=ft" class="hp-btn hp-btn--ghost">More examples</a></p>
</div>

## Tips for Better Answers

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-database" aria-hidden="true"></i><p class="ca-card-title">Ask for the data</p><p>Grok can also search the web and X. Asking it to calculate the figure, or to use the Finance Toolkit, makes sure the number comes from the server.</p></div>
  <div><i class="ca-icon fas fa-calendar-days" aria-hidden="true"></i><p class="ca-card-title">Name the period</p><p>"Since 2019" leaves no range to guess. Company data follows fiscal years, which end in June for Super Micro Computer, May for Nike and January for Salesforce.</p></div>
  <div><i class="ca-icon fas fa-book" aria-hidden="true"></i><p class="ca-card-title">Ask for the definition</p><p>EBITDA and volatility have several definitions. Ask "which formula was used?", as every formula is documented.</p></div>
  <div><i class="ca-icon fas fa-magnifying-glass" aria-hidden="true"></i><p class="ca-card-title">Check the source</p><p>Each answer from the server names its source: the Finance Toolkit for what it calculates, otherwise the publisher of the data. Ask to have it shown.</p></div>
  <div><i class="ca-icon fas fa-gauge" aria-hidden="true"></i><p class="ca-card-title">Mind the free plan</p><p>FMP's free plan allows 250 requests a day and five years of history, so the questions here that go back further need a paid plan.</p></div>
  <div><i class="ca-icon fas fa-code" aria-hidden="true"></i><p class="ca-card-title">Build on it</p><p>Through the xAI API, ask for the notebook or script around the answer. The numbers still come from the server.</p></div>
</div>

## Not a Grok User?

The same server works with any MCP-compatible client, each with step-by-step instructions on the [Finance Toolkit MCP server](/projects/financetoolkit/mcp#installation) page:

<div class="ca-clients">
  <a href="/projects/financetoolkit/mcp#remote-claude-desktop"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-copilot"><i class="fab fa-microsoft" aria-hidden="true"></i>Microsoft Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-vs-code"><i class="fas fa-code" aria-hidden="true"></i>VS Code and GitHub Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-cursor"><i class="fas fa-i-cursor" aria-hidden="true"></i>Cursor<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

Clients that only support the stdio transport can use the local installation. If you would rather skip the assistant altogether, the [Finance Toolkit](/projects/financetoolkit) Python library exposes the same 1400+ methods directly. Problems or ideas for a new tool are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

{% include ft-charts-script.html %}

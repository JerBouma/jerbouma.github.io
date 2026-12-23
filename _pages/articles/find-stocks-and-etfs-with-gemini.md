---
title: How to Find and Analyze Stocks and ETFs with Gemini
seo_title: "Find and Analyze Stocks and ETFs with Gemini"
date: 2027-03-02 15:00:00 +0100
last_modified_at: 2027-01-27
permalink: /articles/find-stocks-and-etfs-with-gemini
excerpt: "Novo Nordisk's revenue grew 87% from 2022 to 2025 and its shares fell by a third. Connect the free Finance Database MCP server to Gemini to find every stock, ETF or index that fits a question, then the Finance Toolkit MCP server to analyze them, in one conversation."
description: "Use Gemini as a stock and ETF screener: find 300,000+ instruments with the free Finance Database MCP server, then analyze them with the Finance Toolkit."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [MCP Server, Finance How-to]
share: true
image: /assets/images/projects/FinanceDatabaseMCP.jpg
standfirst: "Six questions in which Gemini first searches a database of 300,000+ instruments and then calculates on what it finds, from Japan's trading houses to the company behind a CUSIP on a broker statement."
key_points:
  - "The Finance Database MCP server searches 300,000+ stocks, ETFs and indices by name, ISIN, CUSIP or FIGI, with every company in one of 11 sectors, 25 industry groups and 75 industries. It needs no key and no sign-in."
  - "With the Finance Toolkit server next to it, one question found Japan's six large trading houses and showed that five of them traded below their book value in 2019 and all six at 1.5 to 2.15 times it in 2025."
  - "Both servers connect as custom apps in Gemini, with the Gemini CLI as a second route, and the Finance Toolkit server also needs a Financial Modeling Prep key."
cover:
  image: /assets/images/articles/find-stocks-and-etfs-with-gemini/cover.jpg
  alt: "A merchant in a red robe writes in a ledger at his desk, with coins, a pen holder and an inkpot in front of him."
  credit: "Portrait of a Merchant, Jan Gossaert, c. 1530, National Gallery of Art, Washington, CC0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Jan_Gossaert,_Portrait_of_a_Merchant,_c._1530,_NGA_50722.jpg"
  creator: "Jan Gossaert"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---
Between 2022 and 2025, Novo Nordisk's revenue grew 87% while its price to earnings ratio, what investors pay for each dollar of profit, fell from 39 to 15. From the end of 2022 to December 2026 its shares lost a third of their value. An assistant that answers from memory knows the famous names in a sector and roughly what they were worth when it was trained. However, it doesn't know what has happened since, which listings still trade or which identifier belongs to which share.

The [Finance Database MCP server](/projects/financedatabase/mcp) lets Gemini look this up in a database. It searches the [Finance Database](/projects/financedatabase), 300,000+ stocks, ETFs, indices and (crypto)currencies, by name or by ISIN, CUSIP or FIGI (codes that identify a security). It is free and hosted, and it needs no API key and no sign-in. Every company sits in one of 11 sectors, 25 industry groups and 75 industries, and every ETF has a category and an issuer, which means that 'Japan's large trading houses' becomes one filter.

Next to that, there is the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which takes the companies or funds that come out of the search and calculates their margins, returns on equity, valuations, drawdowns and correlations. This article adds both servers to Gemini and works through six questions that use them in that order. It is the Gemini edition of [the Claude version of this guide](/articles/find-stocks-and-etfs-with-claude), with six new questions.

<div class="ca-strip">
  <div><strong>2 custom apps</strong><span>one to find, one to analyze, in the same chat</span></div>
  <div><strong>300,000+</strong><span>stocks, ETFs, indices, currencies and cryptos to search</span></div>
  <div><strong>1400+</strong><span>financial methods to run on what you find</span></div>
  <div><strong>Free</strong><span>hosted servers, open-source code</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free, hosted and open source</p>
  <p>One URL gives Gemini, Claude, ChatGPT, Cursor and other AI assistants a searchable, categorized database of 300,000+ financial instruments, with no API key needed. Add the Finance Toolkit server next to it to analyze the results.</p>
  <p class="article-cta__actions"><a href="/projects/financedatabase/mcp" class="hp-btn hp-btn--primary">Explore the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financedatabase/mcp#installation" class="hp-btn hp-btn--ghost">Install guide</a></p>
</div>

## What You Need

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-comments" aria-hidden="true"></i><p class="ca-card-title">A Google account with custom apps</p><p>Custom apps are added on gemini.google.com, under <strong>Settings &gt; Connected Apps</strong>, with <strong>History</strong> turned on. Once connected, the app works in the phone app as well.</p></div>
  <div><i class="ca-icon fas fa-magnifying-glass" aria-hidden="true"></i><p class="ca-card-title">The Finance Database server</p><p>For the search. It is free and open source, so it needs no API key, no account and no sign-in.</p></div>
  <div><i class="ca-icon fas fa-calculator" aria-hidden="true"></i><p class="ca-card-title">The Finance Toolkit server</p><p>For the analysis. It needs a <a href="/fmp" target="_blank">Financial Modeling Prep</a> key, and the free plan is enough to start.</p></div>
</div>

A custom app is connected in the Gemini web app. If the **Custom apps** section is missing from your settings, for example on a work or school account, the Gemini CLI further down connects the same server.

If you would rather run them yourself, both servers also install locally with one `uvx` command, which is described on the [Finance Database](/projects/financedatabase/mcp#local-clients) and [Finance Toolkit](/projects/financetoolkit/mcp#local-clients) server pages. The Gemini app itself only connects to servers over a public URL, so the local route is for the CLI and other clients.

## Connecting Gemini

Gemini adds an MCP server as a custom app. You add two of them in the web app, one for each server:

1. Open [gemini.google.com](https://gemini.google.com){:target="_blank"}, click **Settings** at the bottom and then **Connected Apps**.
2. Under **Custom apps**, use the field that says *Add a custom app link to get started*, and enter the URL of the Finance Database server:

    ```
    https://financedatabase.jeroenbouma.com/mcp
    ```

3. Click **Next** and follow the on-screen instructions. The Finance Database needs no key, so there is nothing to sign in to.
4. Click **Add a custom app** and enter the URL of the Finance Toolkit server:

    ```
    https://financetoolkit.jeroenbouma.com/mcp
    ```

5. Click **Next**. Gemini asks you to link your Google account to the server, after which a browser window asks for your [FMP API key](/fmp){:target="_blank"}. Enter it once and click **Authorize Access**.
6. Start a new chat, type `@` and select the Finance Database, then `@` again for the Finance Toolkit, so Gemini uses both for that prompt.
{: .ca-steps}

The Finance Database server follows the database itself, which is updated every week, so the lists stay current without anything to update on your side.

Google adds two warnings that are worth reading before you connect any custom app: it says that it does not control or secure third-party MCP servers, and you should only connect one you trust. Both servers only read data. They have no tools that write, send or buy anything, and their code is open source on GitHub. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp#remote-gemini-app) page keeps the Gemini steps current when its menus change.

## Connecting the Gemini CLI

The Gemini CLI, Google's coding agent for the terminal, has none of the account conditions above. Two commands register the servers:

```bash
gemini mcp add --transport http finance-database https://financedatabase.jeroenbouma.com/mcp
gemini mcp add --transport http finance-toolkit https://financetoolkit.jeroenbouma.com/mcp
```

By default they are added to the project you are in, and with `--scope user` they are available in every project. Start `gemini` and run the following command, which opens the browser for the one-time FMP key step of the Finance Toolkit:

```bash
/mcp auth finance-toolkit
```

After that `/mcp` shows both servers and their tools.

## What You Can Ask

Below are six real questions, and each dashboard is the data the two servers return for that question, run on December 11, 2026, with prices up to December 10. **The question is what you type, the charts are the data that comes back.** Each one starts with a search in the Finance Database that builds the group and continues with several Finance Toolkit calculations on it, and the steps are listed under every question. Paste any of them into Gemini as they are, or swap in your own country, sector or issuer.

<div class="ca-nav">
  <a href="#trading-houses"><i class="fas fa-industry" aria-hidden="true"></i>Japan's trading houses</a>
  <a href="#luxury-margins"><i class="fas fa-award" aria-hidden="true"></i>Luxury and apparel</a>
  <a href="#income-etfs"><i class="fas fa-coins" aria-hidden="true"></i>Income ETFs</a>
  <a href="#cusip-novo-nordisk"><i class="fas fa-fingerprint" aria-hidden="true"></i>One CUSIP</a>
  <a href="#country-etfs"><i class="fas fa-globe" aria-hidden="true"></i>Country ETFs</a>
  <a href="#small-caps"><i class="fas fa-chart-area" aria-hidden="true"></i>Small caps, two ways</a>
</div>

### Did Japan's trading houses earn their rally? {#trading-houses}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find Japan's large trading houses. How did the shares do since the end of August 2020 against the Nikkei 225, and how much of it came from higher returns and how much from a higher valuation? Compare their return on equity and price to book.</p></div>
<div class="mcp-show__meta"><span><b>6</b> companies found</span><span><b>7</b> fiscal years</span><span><b>4</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>equities</code><span>Finance Database: industry Industrial Distribution &amp; Rental, Japan, Large and Mega Cap, primary listings</span></li><li><code>profitability</code><span>Return on equity, fiscal 2019 to 2025</span></li><li><code>valuation</code><span>Price to book, fiscal 2019 to 2025</span></li><li><code>market_data</code><span>Month-end prices with dividends since the end of August 2020, plus the Nikkei 225</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="gemfd-traders-growth" src="/assets/data/article-charts.json" label="Value of 100 invested in Japan's six large trading houses and the Nikkei 225 since August 2020" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-traders-book" src="/assets/data/article-charts.json" label="Price to book of Japan's trading houses in 2019 and 2025" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-traders-roe" src="/assets/data/article-charts.json" label="Return on equity against price to book" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The search returns exactly the six trading houses. Since the end of August 2020, 100 yen in Marubeni grew to 936 with dividends. Mitsubishi Corporation reached 786, and Itochu, the lowest of the six, 507. The Nikkei 225 went to 259, without dividends. The return on equity, the yearly profit as a share of what shareholders own, did not rise in step. In fiscal 2025 it ranged from 8.5% at Mitsubishi Corporation to 14.6% at Itochu, and Mitsubishi Corporation's was lower than its 9.8% of 2019. A large part of the rally comes from the higher price investors pay for each yen of equity, and the rest from growth in the equity behind each share and from dividends. That price is the price to book ratio, the market value set against the book value on the balance sheet. In 2019 five of the six traded at 0.61 to 0.75 times their book value, so below what their balance sheets said they were worth. In 2025 all six were at 1.5 to 2.15 times. Mitsubishi Corporation now has the lowest return on equity of the group and the highest price to book.</p></div>
<div class="ca-nums"><span><b>936</b>100 in Marubeni since August 2020</span><span><b>0.67 → 2.15</b>Mitsubishi Corporation price to book, 2019 to 2025</span><span><b>8.5%</b>its return on equity in 2025</span></div>
</div>

### Who still earns a luxury margin? {#luxury-margins}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find Europe's large luxury and apparel companies. Which ones still earn luxury margins, what are they valued at, and how did the shares do since the end of 2021?</p></div>
<div class="mcp-show__meta"><span><b>11</b> companies found</span><span><b>10</b> compared</span><span><b>6</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>equities</code><span>Finance Database: industry Apparel &amp; Luxury Goods, Large and Mega Cap, nine European countries, primary listings</span></li><li><code>equities</code><span>Finance Database: adidas on the German exchanges, for its Xetra ticker</span></li><li><code>profitability</code><span>Operating margin, fiscal 2019 to 2025</span></li><li><code>valuation</code><span>EV/EBITDA, fiscal 2021 and 2025</span></li><li><code>market_data</code><span>Month-end prices with dividends since the end of 2021</span></li><li><code>risk</code><span>Maximum drawdown since January 2022</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-lux-margins" src="/assets/data/article-charts.json" label="Operating margins of Europe's large luxury and apparel companies" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-lux-value" src="/assets/data/article-charts.json" label="EV/EBITDA against operating margin" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-lux-market" src="/assets/data/article-charts.json" label="Total return and maximum drawdown since the end of 2021" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-lux-multiple" src="/assets/data/article-charts.json" label="EV/EBITDA of the luxury companies in 2021 and 2025" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The search returns eleven companies. One of them is Christian Dior, whose figures follow those of LVMH almost to the decimal, so I left it out. That leaves seven luxury houses and three apparel and sportswear makers. The operating margin is the part of revenue left as profit before interest and tax. In 2025 it was 41.8% at Hermès and 29.2% at Moncler. Kering's fell from 29.0% in 2019 to 11.1% in 2025, and Swatch's from 15.4% in 2022 to 2.2%. For most shareholders the years since 2021 were poor. Since the end of 2021 only Richemont (+42%) and H&amp;M (+21%) are higher, dividends included, while Kering lost 73% and LVMH 41%. Hermès, with the best margin of the ten, is 16% lower, because investors pay less for each euro of its profit. Its EV/EBITDA, the value of the whole company including its debt set against its yearly profit before interest, tax, depreciation and amortisation, came down from 37.6 to 28.4. Kering's EV/EBITDA barely moved, from 14.8 to 15.5, because its EBITDA fell along with its share price.</p></div>
<div class="ca-nums"><span><b>41.8% vs 11.1%</b>operating margin, Hermès vs Kering</span><span><b>+42%</b>Richemont since the end of 2021</span><span><b>−73%</b>Kering since the end of 2021</span></div>
</div>

### Do high-income ETFs pay you more? {#income-etfs}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How many dividend and covered call ETFs trade in the US? Compare SCHD, VYM, HDV, JEPI, XYLD and QYLD with the S&amp;P 500 since the end of 2021: what did each return with and without its payouts?</p></div>
<div class="mcp-show__meta"><span><b>179</b> funds with "dividend" in the name</span><span><b>32</b> with "covered call"</span><span><b>7</b> compared</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>etfs</code><span>Finance Database: "dividend", "covered call" and "premium income" in the name, US dollars, US exchanges</span></li><li><code>market_data</code><span>Month-end prices with distributions since the end of 2021</span></li><li><code>market_data</code><span>Month-end prices without distributions, for the price return</span></li><li><code>market_data</code><span>Calendar-year returns, 2022 to 2026</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="gemfd-income-growth" src="/assets/data/article-charts.json" label="Value of 100 invested in dividend and covered call ETFs and the S&P 500 since the end of 2021" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-income-split" src="/assets/data/article-charts.json" label="Price return and total return of six income ETFs and SPY" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-income-years" src="/assets/data/article-charts.json" label="Calendar-year returns of four income ETFs and SPY" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The covered call funds sell call options, which give the buyer the right to buy shares at a set price, and pay out the money they get for them. Their payouts were large, but their prices fell. Since the end of 2021 the price of QYLD fell 25.6%, XYLD 23.6% and JEPI 12.8%, and with every payout reinvested they still ended 32% to 35% higher. That is less than the S&amp;P 500 earned on its price alone, 48.1%, and well short of the 57.8% of SPY with dividends. Selling options didn't protect QYLD much in 2022 either, when it lost 19.1% and SPY 18.2%. The dividend funds saw their prices rise and did better than the covered call funds. HDV did best of the seven, with 76.8% in total, while VYM returned 60.0% and SCHD 52.4%. A high payout says how much of the return arrives in cash and very little about how large that return is.</p></div>
<div class="ca-nums"><span><b>−25.6%</b>QYLD price since the end of 2021</span><span><b>+35.2% vs +57.8%</b>QYLD vs SPY with payouts</span><span><b>+76.8%</b>HDV, the best of the seven</span></div>
</div>

### Which company is behind this CUSIP? {#cusip-novo-nordisk}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>My broker statement shows CUSIP 670100205. Which company is it, where else does it trade, and how did it do since the end of 2022 compared with Eli Lilly? Compare their revenue, margins and price to earnings.</p></div>
<div class="mcp-show__meta"><span><b>7</b> listings of the CUSIP</span><span><b>0</b> of them in Copenhagen</span><span><b>8</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>search_instruments</code><span>Finance Database: the CUSIP, every listing with its exchange and currency</span></li><li><code>search_instruments</code><span>Finance Database: "Novo Nordisk" and "Eli Lilly", for the Copenhagen share and the comparison</span></li><li><code>market_data</code><span>Month-end prices with dividends since the end of 2022</span></li><li><code>risk</code><span>Maximum drawdown since January 2023</span></li><li><code>market_data</code><span>Revenue from the income statement, fiscal 2019 to 2025</span></li><li><code>profitability</code><span>Operating margin, fiscal 2019 to 2025</span></li><li><code>valuation</code><span>Price to earnings, fiscal 2021 to 2025</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="gemfd-novo-growth" src="/assets/data/article-charts.json" label="Value of 100 invested in Novo Nordisk in New York and Copenhagen and in Eli Lilly since the end of 2022" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-novo-business" src="/assets/data/article-charts.json" label="Revenue and operating margin of Novo Nordisk and Eli Lilly" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-novo-pe" src="/assets/data/article-charts.json" label="Price to earnings of Novo Nordisk and Eli Lilly" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The CUSIP belongs to Novo Nordisk's American depositary receipt (a certificate that lets a foreign share trade in the US), NVO in New York, which also trades in Frankfurt, Berlin, Düsseldorf, Munich, Stuttgart and Mexico City. The share itself, the B share in Copenhagen, has its own codes, so it takes a second search by name. Since the end of 2022, NVO lost 33.8% in dollars and the Copenhagen share 32.7% in kroner, while Eli Lilly returned 286%. At their worst both Novo listings were about three quarters below their peak of mid-2024. In the meantime Novo's revenue grew from $25.0 billion in 2022 to $46.7 billion in 2025, with an operating margin that stayed between 41% and 44%. Yet investors pay far less for those earnings. The price to earnings ratio was 14.6 in 2025, against 39.2 in 2022. Lilly grew faster, from $28.5 billion to $65.2 billion, and its margin rose from 25.0% to 45.6%, past Novo's.</p></div>
<div class="ca-nums"><span><b>+87%</b>Novo Nordisk revenue, 2022 to 2025</span><span><b>39.2x → 14.6x</b>its price to earnings</span><span><b>−33.8% vs +286%</b>NVO vs Eli Lilly since 2022</span></div>
</div>

### Which countries beat the US? {#country-etfs}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Which single-country ETFs does iShares list in New York? Compare the main ones with SPY since the end of 2020, with their worst fall, and show how closely they move with US shares.</p></div>
<div class="mcp-show__meta"><span><b>99</b> iShares MSCI funds in New York</span><span><b>13</b> countries compared</span><span><b>4</b> tool calls</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>etfs</code><span>Finance Database: "iShares MSCI" in the name, US dollars, US exchanges</span></li><li><code>market_data</code><span>Month-end prices with distributions since the end of 2020</span></li><li><code>risk</code><span>Maximum drawdown since January 2021</span></li><li><code>performance</code><span>Correlation of weekly returns since January 2021</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="gemfd-country-return" src="/assets/data/article-charts.json" label="Total return of thirteen iShares single-country ETFs and SPY since the end of 2020" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-country-risk" src="/assets/data/article-charts.json" label="Total return against maximum drawdown of the country ETFs" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-country-corr" src="/assets/data/article-charts.json" label="Correlation of weekly returns of nine country ETFs" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>Of the thirteen countries, two did better than the US in dollars since the end of 2020. Taiwan returned 130.8% and Canada 106.0%, against 103.2% for SPY, and the United Kingdom (97.0%) and Mexico (93.2%) came close. Japan, Germany, France, Switzerland, Australia and India returned 40% to 54%, Brazil 22%, and China lost 35.8%, with a fall of 62.8% at its worst. A fund's drawdown is its largest fall from a peak. India's, at 22.7%, was the smallest of all fourteen funds, even smaller than SPY's 24.5%. Correlation shows how closely two funds move together, where 1 means fully in step and 0 means no link. The lower it is with US shares, the more a fund spreads the risk of a US portfolio. On weekly returns, Japan, Germany and Taiwan had a correlation of about 0.70 with US shares, India 0.48, and Brazil and China 0.37. Germany and the United Kingdom moved most closely together, at 0.83.</p></div>
<div class="ca-nums"><span><b>+130.8% vs +103.2%</b>Taiwan vs SPY since 2020</span><span><b>−35.8%</b>China</span><span><b>0.37</b>China and Brazil correlation with US shares</span></div>
</div>

### Which small-cap index are you looking at? {#small-caps}

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Find the Russell 2000, the S&amp;P SmallCap 600 and the iShares funds that follow them. Which index did better since the end of 2015, year by year, and how far are they behind the S&amp;P 500?</p></div>
<div class="mcp-show__meta"><span><b>149</b> indices with "Russell 2000" in the name</span><span><b>81</b> with "S&amp;P SmallCap 600"</span><span><b>11</b> years</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the data</summary><ol><li><code>indices</code><span>Finance Database: "Russell 2000" and "S&amp;P SmallCap 600" in the name, from value and growth to pure and low volatility variants</span></li><li><code>etfs</code><span>Finance Database: iShares small-cap funds on the US exchanges, which gives IWM and IJR</span></li><li><code>market_data</code><span>Month-end levels of ^RUT, ^SP600, ^GSPC, IWM and IJR since the end of 2015</span></li><li><code>market_data</code><span>Calendar-year returns of the three indices, 2016 to 2026</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-small-growth" src="/assets/data/article-charts.json" label="The Russell 2000, the S&P SmallCap 600, their funds and the S&P 500 since 2015" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="gemfd-small-years" src="/assets/data/article-charts.json" label="Calendar-year returns of the two small-cap indices and the S&P 500" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>Over eleven years the two small-cap indices ended almost level. 100 invested at the end of 2015 grew to 240 in the S&amp;P SmallCap 600 and 234 in the Russell 2000, without dividends. With dividends, the iShares funds that follow them, IJR and IWM, reached 283 and 269. In single years the gap was often far larger. In 2021 the S&amp;P 600 returned 25.3% and the Russell 2000 13.7%. In 2020 it was the other way round, with 9.6% against 18.4%, and again in 2025, with 4.2% against 11.3%. The S&amp;P 600 only admits companies with positive earnings, a condition the Russell 2000 does not have, and that is one reason the two can split this far in a single year. Both are far behind the S&amp;P 500, which reached 345 on its price alone.</p></div>
<div class="ca-nums"><span><b>240 vs 234</b>S&amp;P 600 vs Russell 2000 since 2015</span><span><b>11.6 points</b>the gap in 2021</span><span><b>345</b>the S&amp;P 500</span></div>
</div>

Every list comes from the open [Finance Database](/projects/financedatabase) and every number from a documented [Finance Toolkit](/projects/financetoolkit/docs) method, so you can check both. The Finance Toolkit server answers many more questions on its own, from bank returns to the yield curve, in [How to Connect Gemini to Live Financial Data for Stock Analysis](/articles/connect-gemini-to-financial-data). The [Playground](/projects/mcp-chat?server=fd) has the answers the Finance Database server gave to many more searches.

<div class="article-cta">
  <p class="article-cta__title">Ask your own questions</p>
  <p>These six examples use a fraction of what the two servers can do together. Add them to Gemini and ask for any market, sector, issuer or fund, and then for the numbers behind it.</p>
  <p class="article-cta__actions"><a href="/projects/financedatabase/mcp" class="hp-btn hp-btn--primary">Connect the server <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/mcp#remote-gemini-app" class="hp-btn hp-btn--ghost">Finance Toolkit server</a></p>
</div>

## Tips for Better Answers

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-plug" aria-hidden="true"></i><p class="ca-card-title">Select both apps</p><p>Type <code>@</code> and pick the Finance Database and the Finance Toolkit at the start of a prompt, so the question goes to the servers.</p></div>
  <div><i class="ca-icon fas fa-building-columns" aria-hidden="true"></i><p class="ca-card-title">Name the exchange</p><p>Most large companies have many listings. "On the Tokyo exchange" or "home listings only" gets you the ticker you will actually use.</p></div>
  <div><i class="ca-icon fas fa-ruler" aria-hidden="true"></i><p class="ca-card-title">Use the size tiers</p><p>Market cap, the market value of a company, comes in tiers: Mega ($200B+), Large ($10B+), Mid ($2B+), Small ($300M+), Micro and Nano. "Large or Mega Cap" is a quick way to cut a long list.</p></div>
  <div><i class="ca-icon fas fa-list-ul" aria-hidden="true"></i><p class="ca-card-title">Ask what exists first</p><p>"Which industries are there in Consumer Discretionary?" shows the exact categories before you filter on one.</p></div>
  <div><i class="ca-icon fas fa-fingerprint" aria-hidden="true"></i><p class="ca-card-title">Use identifiers</p><p>An ISIN or CUSIP from a statement finds the exact security. A depositary receipt has its own code, so search by name for the home listing.</p></div>
  <div><i class="ca-icon fas fa-arrow-down-wide-short" aria-hidden="true"></i><p class="ca-card-title">Ask for the count</p><p>Answers come 25 rows at a time. Ask how many there are in total before you trust a list to be complete.</p></div>
</div>

## Not a Gemini User?

Both servers work with any MCP-compatible client. The links below go to the steps for the Finance Database, and the [Finance Toolkit MCP server](/projects/financetoolkit/mcp#installation) page has the same steps for the Finance Toolkit, including where to enter your FMP key:

<div class="ca-clients">
  <a href="/articles/find-stocks-and-etfs-with-claude"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/find-stocks-and-etfs-with-chatgpt"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financedatabase/mcp#remote-vs-code"><i class="fab fa-microsoft" aria-hidden="true"></i>VS Code and GitHub Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financedatabase/mcp#remote-cursor"><i class="fas fa-i-cursor" aria-hidden="true"></i>Cursor<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financedatabase/mcp#remote-windsurf"><i class="fas fa-wind" aria-hidden="true"></i>Windsurf<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financedatabase/mcp#remote-codex"><i class="fas fa-code" aria-hidden="true"></i>Codex CLI<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

If you would rather skip the assistant, the [Finance Database](/projects/financedatabase) Python package gives you the same data in pandas with `pip install financedatabase`. Reports of wrong classifications and missing symbols are welcome as an issue or pull request on [GitHub](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}.

{% include ft-charts-script.html %}

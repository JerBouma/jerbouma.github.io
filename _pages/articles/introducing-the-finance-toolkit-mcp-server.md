---
title: Introducing the Finance Toolkit MCP Server
date: 2026-06-12
last_modified_at: 2026-12-22
permalink: /articles/introducing-the-finance-toolkit-mcp-server
excerpt: "The Finance Toolkit MCP server gives Claude, ChatGPT and other AI assistants 1400+ documented financial calculations at one hosted URL. Four worked questions cover semiconductor valuations, European sectors through the 2020 crash, Fama-French factors in South America and Asia's investment cycle."
description: "The free, hosted Finance Toolkit MCP server gives Claude, ChatGPT and other AI assistants 1400+ auditable methods: ratios, risk, factor models and macro data."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [MCP Server]
share: true
standfirst: "Five data providers gave five different P/E ratios for Microsoft on the same day. With the Finance Toolkit MCP server, an AI assistant calculates the number from documented code that you can check yourself."
key_points:
  - "The hosted server puts 1400+ Finance Toolkit methods behind 33 tools plus three search tools, at one URL with nothing to install."
  - "Four worked questions cover nine chipmakers, seven European sector ETFs, 48 Fama-French regressions and six Asian economies, with every tool call listed."
  - "The free FMP plan covers five years of history and 250 requests a day, so the 2015 start of the chip comparison needs a paid plan."
cover:
  image: /assets/images/articles/introducing-the-finance-toolkit-mcp-server/cover.jpg
  alt: "A laptop screen with a green candlestick price chart above a table of trades and their profit and loss."
  credit: "Laptop showing a stock graph, Negative Space, CC0"
  link: "https://commons.wikimedia.org/wiki/File:Blur-chart-data-69760.jpg"
  creator: "Negative Space"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---
On May 6, 2023, Microsoft's Price-to-Earnings ratio was reported as 28.93 by Stockopedia, 32.05 by Morningstar, 32.66 by Macrotrends, 33.67 by the Wall Street Journal, and 34.4 by Companies Market Cap. Every one of those numbers is "correct", since each provider uses its own definition of earnings, its own share count and its own rounding. None of the providers publishes the formula, so there is no way to know which one matches the calculation you actually want. An AI assistant has the same problem when you ask it for this number. It takes one of those figures from a web search or recalls one from its training data, and when it finds nothing it may make up a number that looks plausible.

That inconsistency is why I built the Finance Toolkit, an open-source Python library where every ratio, indicator and model is plain, readable code you can audit. The Finance Toolkit MCP server puts the same 1400+ methods behind the [Model Context Protocol](https://modelcontextprotocol.io){:target="_blank"}, an open standard that lets AI assistants use outside tools. Claude, ChatGPT, Copilot, Cursor and other assistants can then calculate the number with that same code. It is hosted at one URL, so there is nothing to install. This article shows how to connect it and works through four questions, from semiconductor valuations to Asia's investment cycle, with every tool call and result.

**The source code for every calculation is on [GitHub](https://github.com/JerBouma/FinanceToolkit){:target="_blank"}. Installation steps for every client are on the [Finance Toolkit MCP server](/projects/financetoolkit/mcp) page.**

<div class="ca-strip">
  <div><strong>1 URL</strong><span>hosted server, nothing to install</span></div>
  <div><strong>1400+</strong><span>financial methods behind 33 tools, plus 3 search tools</span></div>
  <div><strong>4</strong><span>worked questions below, with every tool call</span></div>
  <div><strong>Free</strong><span>open source, MIT-licensed</span></div>
</div>

## Connecting the Server

The hosted server lives at this URL:

```
https://financetoolkit.jeroenbouma.com/mcp
```

Company data comes from [Financial Modeling Prep](/fmp){:target="_blank"} (FMP), so the server needs an FMP API key. You enter it once, on an OAuth page that opens the first time your assistant calls the server, so you don't have to paste it into a config file. The free plan covers five years of history and 250 requests a day; a paid plan adds the full 30+ years and quarterly data, at a 15% discount through that (affiliate) link. Macroeconomic data needs no key.

In Claude Desktop or claude.ai the steps are the same:

1. Click **Customize** in the left sidebar and open the **Connectors** tab.
2. Click **+** and select **Add custom connector**.
3. Name it *Finance Toolkit*, paste the URL above and click **Add**.
4. Ask a financial question in a new chat. On the first tool call a browser window asks for your FMP key.
{: .ca-steps}

Every other client has its own installation card on the [MCP server page](/projects/financetoolkit/mcp#installation):

<div class="ca-clients">
  <a href="/projects/financetoolkit/mcp#remote-claude-code"><i class="fas fa-terminal" aria-hidden="true"></i>Claude Code<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-chatgpt"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-vs-code"><i class="fab fa-microsoft" aria-hidden="true"></i>VS Code and GitHub Copilot<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-cursor"><i class="fas fa-i-cursor" aria-hidden="true"></i>Cursor<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-windsurf"><i class="fas fa-wind" aria-hidden="true"></i>Windsurf<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/projects/financetoolkit/mcp#remote-gemini"><i class="fab fa-google" aria-hidden="true"></i>Gemini CLI<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

If you would rather run the server on your own machine, the local route uses the same code. One command finds the configuration file of Claude Desktop, Claude Code, VS Code, Cursor, Windsurf or Gemini and writes the entry, including your key:

```bash
uvx --from "financetoolkit[mcp]" financetoolkit-mcp-setup
```

For Claude Desktop there is also a one-click MCPB bundle on the [latest GitHub release](https://github.com/JerBouma/FinanceToolkit/releases/latest){:target="_blank"}. The [local installation cards](/projects/financetoolkit/mcp#local-clients) cover each client by hand.

## One Engine, Two Front Doors

The Python library and the MCP server run the same calculations. The server groups the 1400+ methods into 33 categorical tools, such as `profitability`, `valuation`, `models`, `performance`, `risk`, `momentum` and `macroeconomics`. Each takes an `indicator` that selects the exact metric, for example `valuation` with `indicator='get_price_to_earnings_ratio'`. Three search tools (`search_metric_categories`, `search_by_category` and `search_metrics`) help the assistant find the right one. You ask your question in plain English and the assistant picks the tool, the indicator and the period, so you never have to name a tool yourself.

Every tool call maps to one line of Python, so you can reproduce any answer below. Install the library with `pip install financetoolkit -U`, then:

```python
from financetoolkit import Toolkit

companies = Toolkit(
    tickers=["MSFT", "AAPL"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
)

pe = companies.ratios.get_price_to_earnings_ratio()
```

The server returns the same numbers to every model. Smaller models pick the right tools and report the same figures, while a larger model mostly adds more follow-up calculations and better caveats. You can also [use your own data instead](/projects/financetoolkit/external-datasets) in the Python library.

## What You Can Ask

Below are four questions an analyst or portfolio manager might ask, each answered through the hosted server. Every step lists the tool and indicator that were called, and every chart shows what those calls returned: prices up to October 13, 2026, financial statements up to fiscal 2025 and macroeconomic data up to 2025, retrieved on October 14, 2026. The "What the data shows" box is my reading of those numbers. Below each answer is the same calculation in Python.

<div class="ca-nav ca-nav--4">
  <a href="#semiconductors"><i class="fas fa-microchip" aria-hidden="true"></i>Chipmakers: priced for growth?</a>
  <a href="#europe-2020"><i class="fas fa-gauge-high" aria-hidden="true"></i>Europe's sectors through 2020</a>
  <a href="#fama-french"><i class="fas fa-earth-americas" aria-hidden="true"></i>Fama-French in South America</a>
  <a href="#asia-investment"><i class="fas fa-industry" aria-hidden="true"></i>Asia's investment cycle</a>
</div>

### Which chipmakers are priced for their growth? {#semiconductors}

Semiconductors are a good test for equity ratios, because growth rates differ widely between companies that are nominally in the same business, as the [shift of revenue from Intel to NVIDIA](/articles/semiconductor-sector-analysis-finance-toolkit) shows. EV/EBITDA compares the value of the whole company, debt included, with its operating cash earnings, which makes it less sensitive to leverage and one-off charges than the P/E.

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare NVDA, AMD, AVGO, TSM, ASML, AMAT, QCOM, TXN and INTC. How did the shares do since 2015, how fast did earnings grow last year, how profitable are they, and what does the market pay for them?</p></div>
<div class="mcp-show__meta"><span><b>9</b> companies</span><span><b>5</b> tool calls</span><span><b>11</b> years of prices</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the answer</summary><ol><li><code>performance</code><span>get_returns: yearly and cumulative, rebased to 1 at the end of 2015, with SPY for the S&amp;P 500</span></li><li><code>valuation</code><span>get_price_to_earnings_ratio, fiscal 2021 to 2025</span></li><li><code>valuation</code><span>get_ev_to_ebitda_ratio, fiscal 2021 to 2025</span></li><li><code>valuation</code><span>get_earnings_per_share with growth=true, fiscal 2021 to 2025</span></li><li><code>profitability</code><span>get_operating_margin, fiscal 2021 to 2025</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="mcpi-chips-growth" src="/assets/data/article-charts.json" label="Growth of one dollar invested in nine chipmakers and the S&P 500 since the end of 2015" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcpi-chips-value" src="/assets/data/article-charts.json" label="Earnings per share growth against EV/EBITDA, fiscal 2025" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcpi-chips-multiples" src="/assets/data/article-charts.json" label="P/E and EV/EBITDA of nine chipmakers, fiscal 2025" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcpi-chips-margin" src="/assets/data/article-charts.json" label="Operating margin of six chipmakers, fiscal 2021 to 2025" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>The differences within this one industry are very large. A dollar invested in Nvidia at the end of 2015 grew to $286, and a dollar in AMD to $211. A dollar in Intel grew to only $3.78, which made it the only one of the nine to trail the S&amp;P 500 ($4.54). On fiscal 2025 numbers, Nvidia trades at 34.2 times EBITDA and 38.0 times earnings, with earnings per share (EPS) up 66.7% and an operating margin of 60.4%. AMD (52.1x) and Broadcom (50.2x) are more expensive on EV/EBITDA. Their EPS grew 164% and 286%, but that is partly a rebound from weak years (Broadcom's EPS fell 62.6% in 2024). TSMC has a 50.8% operating margin and 56.7% EPS growth, yet trades at only 17.9 times EBITDA. Only Qualcomm, whose EPS fell 44.1%, is cheaper on that measure. Intel's P/E of −671 is not meaningful: it comes from a very small loss, after its loss per share shrank by 98.75% from 2024. Its operating margin was still −4.2%.</p></div>
<div class="ca-nums"><span><b>$286 vs $3.78</b>$1 since 2015, Nvidia vs Intel</span><span><b>34.2x</b>Nvidia EV/EBITDA, below AMD and Broadcom</span><span><b>50.8%</b>TSMC operating margin at 17.9x EBITDA</span></div>
</div>

Fiscal years are aligned to the calendar year they mostly fall in, so Nvidia's fiscal year to January 2026 shows as 2025, and ASML's and TSMC's statements are converted to US dollars to match their US listings. The server says both in the notes of its answer. In Python:

```python
from financetoolkit import Toolkit

chips = Toolkit(
    tickers=["NVDA", "AMD", "AVGO", "TSM", "ASML", "AMAT", "QCOM", "TXN", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-02",
)

growth_of_one_dollar = chips.performance.get_returns(period="yearly", cumulative=True)
pe = chips.ratios.get_price_to_earnings_ratio()
ev_ebitda = chips.ratios.get_ev_to_ebitda_ratio()
eps_growth = chips.ratios.get_earnings_per_share(growth=True)
operating_margin = chips.ratios.get_operating_margin()
```

### How did Europe's sectors move through the 2020 crash? {#europe-2020}

A momentum indicator is easiest to judge during a market shock, which is why this question looks at seven iShares STOXX Europe 600 sector ETFs listed in Germany: EXV9.DE (Travel & Leisure), EXV1.DE (Banks), EXV4.DE (Health Care), EXI5.DE (Real Estate), EXV3.DE (Technology), EXH9.DE (Utilities) and EXH1.DE (Oil & Gas). The Relative Strength Index (RSI) compares the size of recent gains with recent losses on a scale of 0 to 100: below 30 is conventionally oversold, above 70 overbought. It only needs price data, so it works for ETFs as well as stocks.

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How did European sectors move through the 2020 crash and the recovery? Use the weekly RSI of the iShares STOXX Europe 600 sector ETFs, and add their drawdowns and annual returns for 2020 and 2021.</p></div>
<div class="mcp-show__meta"><span><b>7</b> sector ETFs</span><span><b>3</b> tool calls</span><span><b>108</b> weeks of RSI</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the answer</summary><ol><li><code>momentum</code><span>get_relative_strength_index, weekly, September 2019 to December 2021</span></li><li><code>risk</code><span>get_maximum_drawdown over the daily series, 2020 to 2021</span></li><li><code>performance</code><span>get_returns, yearly, 2020 and 2021</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="mcpi-eu-rsi" src="/assets/data/article-charts.json" label="Weekly RSI of seven STOXX Europe 600 sector ETFs, December 2019 to December 2021" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcpi-eu-drawdown" src="/assets/data/article-charts.json" label="Maximum drawdown of seven European sector ETFs, 2020 to 2021" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcpi-eu-returns" src="/assets/data/article-charts.json" label="Returns of seven European sector ETFs in 2020 and 2021" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>Every sector fell in the same weeks, but they recovered at very different speeds. In the week to March 22, 2020, the RSI of Oil &amp; Gas dropped to 15.4 and Travel &amp; Leisure to 16.1, far below the oversold line of 30. Health Care bottomed at 29.9 a week earlier and was back above 50 by mid-April. Banks stayed below 50 until the week of November 9, 2020, when the first vaccine trial results came out, and Oil &amp; Gas spent all but one week of that stretch below 50 too. Banks ended 2020 down 26.6% and Oil &amp; Gas down 22.5%, while Technology and Utilities gained about 12%. In 2021 Banks went from the worst of the seven to the best, with a return of 39.4%. Travel &amp; Leisure, with the deepest drawdown (−55.3%), gained only 0.8% in 2021, and its RSI fell back to 27.3 in early December, after the Omicron variant appeared.</p></div>
<div class="ca-nums"><span><b>15.4</b>Oil &amp; Gas RSI, March 2020</span><span><b>−55.3%</b>Travel &amp; Leisure maximum drawdown</span><span><b>−26.6% → +39.4%</b>Banks, 2020 to 2021</span></div>
</div>

You need the full weekly series to see this, since a single RSI reading would miss it. The returns are in euros, the currency the ETFs trade in. In Python:

```python
from financetoolkit import Toolkit

sector_etfs = ["EXV9.DE", "EXV1.DE", "EXV4.DE", "EXI5.DE", "EXV3.DE", "EXH9.DE", "EXH1.DE"]

rsi = Toolkit(
    tickers=sector_etfs,
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2019-09-02",
    end_date="2021-12-31",
).technicals.get_relative_strength_index(period="weekly")

crisis = Toolkit(
    tickers=sector_etfs,
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-02",
    end_date="2021-12-31",
)
drawdown = crisis.risk.get_maximum_drawdown(period="daily")
returns = crisis.performance.get_returns(period="yearly")
```

### How much of a South American stock does the US factor model explain? {#fama-french}

Beta and alpha treat the market as the only systematic risk, the kind that moves many stocks at once and can't be diversified away. The Fama-French five-factor model adds four more: company size (SMB, small minus big), value versus growth (HML, high minus low book-to-market), profitability (RMW, robust minus weak) and investment (CMA, conservative minus aggressive). A stock's loading on a factor shows how strongly, and in which direction, it moves with that factor. The R-squared says how much of the movement in a stock's daily returns the five together explain, on a scale from 0 to 1. For each calendar year, the Toolkit runs a regression of the daily excess returns (the return above the risk-free rate) on the US factors from [Kenneth French's data library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. US-listed South American stocks are a good test, since they mix commodity exporters, banks and an e-commerce company.

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Run the Fama-French five-factor model on Petrobras, YPF, Vale, Southern Copper, Itaú, Bancolombia, MercadoLibre and Gerdau for every year since 2021. How much do the factors explain, and which exposures stand out?</p></div>
<div class="mcp-show__meta"><span><b>8</b> stocks</span><span><b>1</b> tool call</span><span><b>48</b> regressions</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the answer</summary><ol><li><code>performance</code><span>get_fama_and_french_model, yearly, multiple regression on all five factors, 2021 to October 2026</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="mcpi-ff-r2" src="/assets/data/article-charts.json" label="R-squared of the Fama-French five-factor model for six South American stocks, 2021 to 2026" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcpi-ff-loadings" src="/assets/data/article-charts.json" label="Fama-French factor loadings of eight South American stocks in 2025" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcpi-ff-trend" src="/assets/data/article-charts.json" label="Market and value loadings of Petrobras, YPF, Southern Copper and MercadoLibre over time" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>For most of these stocks, the US factors explain little. In 2025 the R-squared ranged from 0.16 for Itaú to 0.41 for Southern Copper. So for every stock, more than half of the daily ups and downs came from something else, such as currencies, local rates, commodity prices and politics. MercadoLibre was the exception early on, with an R-squared of 0.69 in 2022, when it traded like a US growth stock. By 2024 this had dropped to 0.12. Its profitability (RMW) loading was negative in every year from 2021 to 2025 (−1.11 in 2025), which means its returns moved like those of less profitable, growth-style companies. Petrobras leaned towards value stocks in every year, with a value (HML) loading between 0.13 and 1.14. In 2026 so far, the two oil companies have come loose from the US market. Their market loadings turned negative, at −0.30 for Petrobras and −0.11 for YPF, and their R-squared fell to 0.06 and 0.11. Southern Copper went the other way, as its market loading rose to 2.15.</p></div>
<div class="ca-nums"><span><b>0.16 to 0.41</b>R-squared range in 2025</span><span><b>0.69 → 0.12</b>MercadoLibre, 2022 to 2024</span><span><b>−0.30</b>Petrobras market loading, 2026</span></div>
</div>

A beta on its own shows none of this, which is why it makes sense to run the full model. The 2026 regressions cover the year so far, as far as the French data library has been updated. In Python:

```python
from financetoolkit import Toolkit

south_america = Toolkit(
    tickers=["PBR", "YPF", "VALE", "SCCO", "ITUB", "CIB", "MELI", "GGB"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
)

fama_french = south_america.performance.get_fama_and_french_model(period="yearly")
```

### Is Asia's investment boom fading? {#asia-investment}

Investment as a share of GDP shows how much an economy is still building. A high ratio funds factories, housing and infrastructure, while a falling one usually means an economy is maturing or slowing its build-out. The growth figures in the answer below are nominal, which means they are measured in money terms and include inflation. The macroeconomic data comes from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} and the [OECD](https://www.oecd.org/en/data/indicators.html){:target="_blank"}, covers 60+ countries and goes back over a century.

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare investment as a share of GDP in India, Vietnam, Indonesia, China, South Korea and Bangladesh since 2000. How fast are they growing now, and how much of that is inflation?</p></div>
<div class="mcp-show__meta"><span><b>6</b> economies</span><span><b>3</b> tool calls</span><span><b>26</b> years of data</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the answer</summary><ol><li><code>macroeconomics</code><span>get_investment_to_gdp_ratio, 2000 to 2025</span></li><li><code>macroeconomics</code><span>get_gross_domestic_product with growth=true, 2015 to 2025</span></li><li><code>macroeconomics</code><span>get_inflation_rate, 2025</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="mcpi-asia-investment" src="/assets/data/article-charts.json" label="Investment as a share of GDP in six Asian economies, 2000 to 2025" %}</div>
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="mcpi-asia-growth" src="/assets/data/article-charts.json" label="Nominal GDP growth in six Asian economies, 2015 to 2025" %}</div>
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="mcpi-asia-prices" src="/assets/data/article-charts.json" label="Nominal GDP growth against inflation in 2025" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>China still invests the largest share, 39.1% of GDP in 2025. That is down from a peak of 46.3% in 2011 and is its lowest share since 2002. India peaked a year before China, at 41.1% in 2010, and fell to 29.0% in 2020. It has since recovered to 34.4%, slightly below Indonesia (34.9%). South Korea's 29.2% is its lowest in the 26 years of data. The growth numbers only make sense with inflation next to them. For example, Bangladesh grew 10.2% in nominal terms in 2025, but inflation was 10.0%. India grew 8.8% with inflation of only 2.1%. Vietnam combined the fastest nominal growth (11.6%) with 3.3% inflation. China's nominal growth of 4.0% came with flat consumer prices (−0.1%).</p></div>
<div class="ca-nums"><span><b>46.3% → 39.1%</b>China's investment share, 2011 to 2025</span><span><b>10.2% vs 10.0%</b>Bangladesh nominal growth vs inflation</span><span><b>11.6%</b>Vietnam nominal growth, 2025</span></div>
</div>

Consumer price inflation is not the GDP deflator, so nominal growth minus inflation is only a rough guide to real growth. In Python, the macro data needs no Toolkit instance and no API key:

```python
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01")

investment_share = economics.get_investment_to_gdp_ratio()
nominal_gdp_growth = economics.get_gross_domestic_product(growth=True)
inflation = economics.get_inflation_rate()
```

## What This Means for Analysts

Each of the four answers combines several calculations that a model would have a hard time getting right from memory. Think of a P/E for the right fiscal year, a weekly RSI through a crash, 48 factor regressions or a ratio from a macro database. With the server, the assistant decides what to calculate and explains the result, but the numbers come from documented code. If you doubt a figure, the [documentation](/projects/financetoolkit/docs) gives the formula, and the Python lines above reproduce it.

The data is only as good as the filings and the provider, and fiscal years, currencies and share classes need the care the server's notes point out. The 2015 start of the chip comparison needs a paid FMP plan, since the free plan covers five years. RSI readings, factor loadings and investment ratios describe what happened and don't forecast what comes next. None of this is investment advice.

The [Playground](/projects/mcp-chat?server=ft) has more worked conversations, and [How to Connect Claude to Live Financial Data](/articles/connect-claude-to-financial-data) has ten shorter questions to try. Problems or ideas for a new tool are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

> **Try this with the Finance Toolkit MCP:** *"Compare the operating margin, return on invested capital and EV/EBITDA of ASML, Applied Materials, Lam Research and KLA over the last five years. Which one does the market pay the most for per unit of return on capital?"*

{% include ft-charts-script.html %}

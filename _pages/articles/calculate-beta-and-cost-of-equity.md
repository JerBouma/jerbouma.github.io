---
title: "How to Calculate a Stock's Beta and Cost of Equity"
seo_title: "Beta and Cost of Equity in Python: CAPM Step by Step"
date: 2027-08-17 15:00:00 +0200
last_modified_at: 2027-08-17
permalink: /articles/calculate-beta-and-cost-of-equity
excerpt: "Coca-Cola's beta fell to 0.05 in 2024 and stayed there in 2025, which put its 2025 cost of equity at 4.5%, barely above the 10-year Treasury. Four worked examples in Python with beta, the window it is measured over and the cost of equity it leads to."
description: "Calculate a stock's beta and its CAPM cost of equity in Python, pick the window and estimator, and see why a one-year beta can give a cost of equity that is far too low."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Risk & Derivatives, Finance How-to]
share: true
standfirst: "Beta says how much a share moves with the market, and the capital asset pricing model turns it into the return shareholders should require. Both are one method call in Python, and the choices around them, which window and which premium, decide most of the answer."
key_points:
  - "Tesla's beta was above 2 in every year from 2023 to 2025, Amazon's about 1.5 and Coca-Cola's fell to 0.05. In 2025 that gave Tesla a cost of equity of about 14% and Coca-Cola one of 4.5%."
  - "Coca-Cola's beta was close to zero because the market explained almost none of its daily moves in 2024 and 2025, while the share itself kept moving."
  - "A beta from five years of monthly returns, pulled towards 1, puts Coca-Cola's cost of equity at 6.8% for 2025 instead of 4.5%."
image: /assets/images/articles/calculate-beta-and-cost-of-equity/cover.jpg
cover:
  image: /assets/images/articles/calculate-beta-and-cost-of-equity/cover.jpg
  alt: "A line of barefoot boys holding hands runs across a meadow in front of a red schoolhouse, while the boys at the far end of the line are pulled off their feet and one has fallen in the grass."
  credit: "Snap the Whip, Winslow Homer, 1872, The Metropolitan Museum of Art, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Snap_the_Whip_MET_DT1395.jpg"
  position: "50% 55%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---
In 2025 the shares of Tesla tended to move more than twice as much as the S&P 500, and those of Coca-Cola hardly moved with it at all. Put into the textbook formula for what shareholders should require, that gave Tesla a cost of equity of about 14% and Coca-Cola one of 4.5%, barely more than a 10-year Treasury paid at the end of that year.

How do you calculate a stock's beta and its cost of equity? Beta measures how much a stock tends to move when the market moves (in statistical terms, the slope of its returns on those of the market). The capital asset pricing model (CAPM) of William Sharpe turns it into a required return: the risk-free rate plus beta times the extra return investors want for holding shares. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, both are one method call for as many companies as you like. Below are four worked examples with share prices up to 31 December 2025, retrieved on 20 December 2026, and a section on the trap that gave Coca-Cola its 4.5%.

<div class="ca-strip">
  <div><strong>1 slope</strong><span>of the stock on the market</span></div>
  <div><strong>3 inputs</strong><span>risk-free rate, beta and premium</span></div>
  <div><strong>4</strong><span>worked examples below, with charts</span></div>
  <div><strong>Free</strong><span>open-source code, free data plan to start</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free and open source</p>
  <p>The Finance Toolkit gives you financial statements, 1400+ ratios, models and indicators, and macro data for 60+ countries, each calculated in the open so you can check how a number was made.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Finance Toolkit <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/docs" class="hp-btn hp-btn--ghost">Documentation</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fab fa-python" aria-hidden="true"></i><p class="ca-card-title">Python with the Finance Toolkit</p><p>Any recent Python version and one command, <code>pip install financetoolkit</code>. A notebook works well for looking at the tables.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The share prices, statements and equity risk premium come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of data, companies listed in the US) covers the last five years of each example; the longer windows need a paid plan.</p></div>
</div>

Without a key, the Toolkit falls back to Yahoo Finance for prices, which is enough for beta, and to the market's own past return for the equity risk premium, which is not a good stand-in (more on that below). Every example uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. The benchmark is the S&P 500, through the SPY ETF, unless you set another one.

## Getting the Beta

The steps are the same for every company:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` with the tickers, your key and the period you want.
3. Call `get_beta` from `toolkit.performance` for the beta, and `get_weighted_average_cost_of_capital` from `toolkit.models` for the cost of equity.
{: .ca-steps}

To create a Toolkit for Coca-Cola, Amazon and Tesla from 2015 to the end of 2025:

```python
from financetoolkit import Toolkit

stocks = Toolkit(["KO", "AMZN", "TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")
```

To get the beta of each year:

```python
stocks.performance.get_beta()
```

Which returns, for the last five years:

| | Coca-Cola | Amazon | Tesla |
|:--|--:|--:|--:|
| 2021 | 0.5557 | 1.0491 | 1.9014 |
| 2022 | 0.4883 | 1.6347 | 1.7403 |
| 2023 | 0.3840 | 1.5287 | 2.2476 |
| 2024 | 0.0507 | 1.5498 | 2.3796 |
| 2025 | 0.0471 | 1.3251 | 2.2344 |

Each number is the beta of that calendar year, from its daily returns: the covariance of the stock with the S&P 500 divided by the variance of the S&P 500. A beta of 1 means the stock moves with the market, 2 that it tends to move twice as much and 0.5 half as much.

## What You Can Check

Each example below starts with the question you want answered and the call that answers it. **The code is what you run, the chart is what comes back.** Swap in your own tickers and it works the same way.

<div class="ca-nav">
  <a href="#beta"><i class="fas fa-wave-square" aria-hidden="true"></i>Beta per year</a>
  <a href="#window"><i class="fas fa-ruler-horizontal" aria-hidden="true"></i>The window</a>
  <a href="#r-squared"><i class="fas fa-link" aria-hidden="true"></i>How much the market explains</a>
  <a href="#cost-of-equity"><i class="fas fa-percent" aria-hidden="true"></i>Cost of equity</a>
</div>

### How much does the stock move with the market? {#beta}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Give the beta of Coca-Cola, Amazon and Tesla against the S&P 500 for each calendar year from 2015 to 2025.<span class="ca-q__tool">Finance Toolkit · performance · get_beta</span></p></div>

The three companies sit far apart: a soft drinks maker whose sales hardly depend on the economy, an online retailer and cloud provider, and a carmaker valued mostly on what it may become. To get the beta of each for every year:

```python
stocks.performance.get_beta()
```

When plotted:

{% capture code_yearly %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

stocks = Toolkit(["KO", "AMZN", "TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

beta = stocks.performance.get_beta()
```
{% endcapture %}
{% include ft-chart.html id="betahow-yearly" src="/assets/data/article-charts.json" label="Beta of Coca-Cola, Amazon and Tesla" code=code_yearly mcp="Give the beta of Coca-Cola (KO), Amazon (AMZN) and Tesla (TSLA) against the S&P 500 for each calendar year from 2015 to 2025." %}

Tesla's beta went from a little above 1 in its early years to more than 2 in every year from 2023. Amazon's stayed between 1 and about 1.6 in all but one year. Coca-Cola was below 1 in every year, as you would expect from a company people buy from in good years and bad, and in 2024 and 2025 its beta dropped to 0.05. **In 2025 Tesla's beta was above 2 and Coca-Cola's close to zero.**

A single year of daily returns is about 250 observations, and one turbulent month can move the result a lot. Before you use a yearly beta for anything, compare it with a longer window.

<div class="ca-take"><p>Read beta against 1, and look at several years before you call a stock defensive or aggressive.</p></div>

### How much history should the beta use? {#window}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare the beta of Coca-Cola, Amazon and Tesla from the daily returns of each year with the beta from the 60 monthly returns up to the end of each year, from 2015 to 2025.<span class="ca-q__tool">Finance Toolkit · performance · get_beta</span></p></div>

Data providers don't agree on a window. Many use five years of monthly returns, others two years of weekly ones, and the yearly beta above uses one year of daily returns. The Toolkit does all of them with `period` and `rolling`. To get the five-year monthly beta next to the yearly one:

```python
stocks = Toolkit(["KO", "AMZN", "TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31")

stocks.performance.get_beta(period="monthly", rolling=60)
```

When plotted:

{% capture code_window %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

stocks = Toolkit(["KO", "AMZN", "TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31")

one_year = stocks.performance.get_beta()
five_years = stocks.performance.get_beta(period="monthly", rolling=60)

# The five-year beta at the end of each year, next to the beta of that year
five_years = five_years[five_years.index.month == 12]
```
{% endcapture %}
{% include ft-chart.html id="betahow-window" src="/assets/data/article-charts.json" label="Beta from one year and from five years of returns" code=code_window mcp="Give the beta of Coca-Cola (KO), Amazon (AMZN) and Tesla (TSLA) against the S&P 500 for each calendar year from 2015 to 2025, and the beta from the 60 monthly returns up to December of each of those years." %}

For Coca-Cola the five-year beta moves far less. It stayed between about 0.4 and 0.7 over the whole decade, while the yearly one fell from 0.84 in 2020, the year the pandemic sent every share down at once, to almost zero four years later. Tesla's five-year beta jumped in 2020 and stayed near 2 from then on. In Amazon's tab the two windows are often close, but in some years, such as 2020 and 2022 to 2024, they are far apart.

Next to the window, you also choose the estimator, the way the beta is calculated. Marshall Blume found in 1971 that betas measured in one period drift towards 1 in the next, so many practitioners pull the measured beta a third of the way to 1. With `method="blume"` the Toolkit does that, and Coca-Cola's five-year beta of 0.39 at the end of 2025 becomes 0.59. Other estimators are available in the same argument, such as the Dimson beta for shares that react to the market a day late and the downside beta, which only uses the days on which the market fell.

<div class="ca-take"><p>For a cost of equity, use a beta of several years and say which window and estimator you used.</p></div>

### How much of the stock's moves does the market explain? {#r-squared}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Give the R-squared of Coca-Cola, Amazon and Tesla against the S&P 500 for each calendar year from 2015 to 2025.<span class="ca-q__tool">Finance Toolkit · performance · get_r_squared</span></p></div>

A low beta can mean two things: the stock moves less than the market, or it moves on its own and only loosely with the market. The R-squared tells them apart. It is the share of a stock's daily ups and downs that the market's moves account for, from 0% (none) to 100% (all of them). To get it:

```python
stocks.performance.get_r_squared()
```

When plotted:

{% capture code_r_squared %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

stocks = Toolkit(["KO", "AMZN", "TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

r_squared = stocks.performance.get_r_squared()
```
{% endcapture %}
{% include ft-chart.html id="betahow-r-squared" src="/assets/data/article-charts.json" label="Share of daily moves the market explains" code=code_r_squared mcp="Give the R-squared of Coca-Cola (KO), Amazon (AMZN) and Tesla (TSLA) against the S&P 500 for each calendar year from 2015 to 2025." %}

In 2024 and 2025 the market explained less than 1% of Coca-Cola's daily moves. The share still went up and down, but on its own news and together with other consumer staples such as PepsiCo, while the S&P 500 was driven by a handful of large technology companies. Amazon's R-squared was between about a third and two thirds in every year from 2018, so its beta rests on a far firmer link.

That is why Coca-Cola's beta was 0.05: in those two years very little of the share's risk came from the market. In 2020, when everything fell together, the market explained about two thirds of its moves.

<div class="ca-take"><p>Check the R-squared next to the beta. With a low one, the beta says little about the stock.</p></div>

### What return should shareholders require? {#cost-of-equity}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Give the cost of equity of Coca-Cola, Amazon and Tesla for each fiscal year from 2015 to 2025, as calculated in their weighted average cost of capital.<span class="ca-q__tool">Finance Toolkit · cost_of_capital · get_weighted_average_cost_of_capital</span></p></div>

The CAPM cost of equity is the risk-free rate plus beta times the equity risk premium, the extra return investors require for holding shares over government bonds. The Toolkit calculates it as part of the weighted average cost of capital (WACC), with the average 10-year Treasury yield over each year as the risk-free rate, that year's beta and the equity risk premium that Aswath Damodaran estimates for the United States, 4.46% in his update of January 2026. To get it:

```python
wacc = stocks.models.get_weighted_average_cost_of_capital()
```

When plotted:

{% capture code_cost_of_equity %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

stocks = Toolkit(["KO", "AMZN", "TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

wacc = stocks.models.get_weighted_average_cost_of_capital()

cost_of_equity = wacc.xs("Cost of Equity", level=1)
```
{% endcapture %}
{% include ft-chart.html id="betahow-cost-of-equity" src="/assets/data/article-charts.json" label="Cost of equity of Coca-Cola, Amazon and Tesla" code=code_cost_of_equity mcp="Give the cost of equity of Coca-Cola (KO), Amazon (AMZN) and Tesla (TSLA) for each fiscal year from 2015 to 2025, from their weighted average cost of capital." %}

All three rose in 2022, the year the Federal Reserve raised rates faster than at any time since the early 1980s to fight inflation, because a higher risk-free rate lifts every cost of equity by the same amount. Beta decides the gaps between them. In 2025 Tesla's cost of equity was about 14%, Amazon's about 10% and Coca-Cola's 4.5%, with the 10-year Treasury at 4.2% at the end of that year.

The output also holds the cost of debt, the tax rate, the market values of equity and debt and the WACC itself. The premium is Damodaran's latest estimate, used for every year because the source keeps no history of it, so the earlier years show what today's premium would have given. To use your own premium, pass `market_risk_premium=0.05`, for example.

<div class="ca-take"><p>The cost of equity follows the risk-free rate up and down. Compare companies within the same year.</p></div>

## Coca-Cola's Cost of Equity Was Barely Above a Treasury

A cost of equity of 4.5% says that Coca-Cola's shareholders should accept little more than a 10-year government bond pays, while they carry all the risk of owning shares. Few analysts would use that number in a valuation, and it comes from the one-year beta of 0.05. The same formula with the five-year beta, pulled towards 1 as Blume suggests, needs a few more lines:

{% capture code_steadier %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

stocks = Toolkit(["KO", "AMZN", "TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31")

blume_beta = stocks.performance.get_beta(period="monthly", rolling=60, method="blume")
treasury = stocks.get_treasury_data(risk_free_rate="10y", period="yearly")
premium = stocks.get_market_risk_premium().loc["United States", "Total Equity Risk Premium"]

# The beta at each year end, next to the 10-year Treasury yield at that year end
year_end_beta = blume_beta[blume_beta.index.month == 12]
year_end_beta.index = year_end_beta.index.year
risk_free_rate = treasury["Adj Close", "10 Year"]
risk_free_rate.index = risk_free_rate.index.year

cost_of_equity = year_end_beta.mul(premium).add(risk_free_rate, axis=0)
```
{% endcapture %}
{% include ft-chart.html id="betahow-steadier" src="/assets/data/article-charts.json" label="Cost of equity with a one-year and a five-year beta" code=code_steadier mcp="For Coca-Cola (KO), Amazon (AMZN) and Tesla (TSLA), give the Blume-adjusted beta from the 60 monthly returns up to December of each year from 2015 to 2025, the 10-year Treasury yield at the end of each of those years and the total equity risk premium of the United States, and calculate the cost of equity as the yield plus beta times the premium." %}

With the five-year Blume beta, Coca-Cola's cost of equity for 2025 is 6.8% instead of 4.5%, and in every year it stays more than two and a half percentage points above the Treasury yield. Tesla's comes down from about 14% to 11%, because its five-year beta is lower than its one-year beta and is pulled towards 1 as well. **A longer window and the pull towards 1 moved Coca-Cola's cost of equity by more than two percentage points.** In a valuation that discounts cash flows for decades, a gap of that size changes the value a lot.

There are two more traps. The first is the method called `get_capital_asset_pricing_model`, which sounds like the cost of equity. It uses the return the market actually made in each year, so it gives the return a stock should have earned given what happened, the yardstick for Jensen's alpha, which measures how far a stock beat or missed that return. For 2022, a year in which the S&P 500 fell, it gives Coca-Cola a required return below zero. For a forward-looking cost of equity, use the WACC calculation or build it as above.

The second is the premium. Without a key, the Toolkit falls back to the S&P 500's own return above the risk-free rate over the years you asked for, and after a strong run that is far too high. Next to that, the CAPM asks a much higher return for a higher beta, while the US industries that moved most with the market [earned only about a point a year more](/articles/capm-beta-test) over 94 years than the ones that moved least. The CAPM is the standard way to set a cost of equity, but the gaps it puts between companies are wider than history has paid out.

## Tips for Calculating Beta and the Cost of Equity

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-ruler-horizontal" aria-hidden="true"></i><p class="ca-card-title">Pick the window</p><p>Five years of monthly returns, <code>period="monthly", rolling=60</code>, is a common choice for a cost of equity. A one-year beta is better for seeing how a stock behaves now.</p></div>
  <div><i class="ca-icon fas fa-arrows-to-dot" aria-hidden="true"></i><p class="ca-card-title">Pull it towards 1</p><p><code>method="blume"</code> applies Blume's adjustment, which many data providers use for betas that go into a valuation.</p></div>
  <div><i class="ca-icon fas fa-link" aria-hidden="true"></i><p class="ca-card-title">Check the R-squared</p><p>A beta close to zero with an R-squared close to zero means the market explains little of the stock, so the stock can still be risky.</p></div>
  <div><i class="ca-icon fas fa-percent" aria-hidden="true"></i><p class="ca-card-title">Set the premium</p><p>Pass <code>market_risk_premium</code> to use the same premium for every company, and say which one you used.</p></div>
  <div><i class="ca-icon fas fa-chart-line" aria-hidden="true"></i><p class="ca-card-title">Pick the benchmark</p><p>The default is the S&P 500. For a European company, set <code>benchmark_ticker</code> to a European index and the risk-free rate to a euro yield.</p></div>
  <div><i class="ca-icon fas fa-calendar-days" aria-hidden="true"></i><p class="ca-card-title">Mind the fiscal year</p><p>The cost of equity follows each company's fiscal years. A fiscal year that ends after your end date comes back empty.</p></div>
</div>

## Not a Python User?

The same calculations are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

To check whether a company can carry its debts before you value it, see [how to check financial health with the Altman Z-Score](/articles/check-financial-health-altman-z-score). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** daily share prices of Coca-Cola, Amazon and Tesla and of the SPY ETF for the S&P 500, the companies' financial statements, the 10-year Treasury yield and Aswath Damodaran's equity risk premium by country (his update of January 2026), via Financial Modeling Prep, for 2010 to 2025, retrieved on 20 December 2026.

**How the series is built:** the yearly beta is the covariance of a stock's daily returns with those of SPY within each calendar year, divided by the variance of SPY's returns. The five-year beta uses the 60 monthly returns up to December of each year, and the Blume beta is two thirds of that beta plus one third. The R-squared is the squared correlation of the daily returns within each year. The cost of equity is a 10-year Treasury yield plus beta times Damodaran's total equity risk premium for the United States, 4.46%. The WACC calculation takes the average yield over each year, and the five-year Blume version in the last chart takes the yield at the end of the year.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than adding the year-end yield to the five-year Blume beta times the premium for the last chart. All three companies have fiscal years that end in December.

**Limits:** the premium is Damodaran's latest estimate, applied to every year, as the source keeps no history of it. Betas move with the window, the benchmark and the estimator, and none of them is the true beta. The cost of equity rests on the CAPM, which history supports only in part.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([beta docs](/projects/financetoolkit/docs/performance/beta)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** William F. Sharpe (1964), [Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x){:target="_blank"}, The Journal of Finance 19(3), the CAPM. Marshall E. Blume (1971), [On the Assessment of Risk](https://doi.org/10.1111/j.1540-6261.1971.tb00584.x){:target="_blank"}, The Journal of Finance 26(1), why betas drift towards 1. Aswath Damodaran, [Country Default Spreads and Risk Premiums](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ctryprem.html){:target="_blank"}, the table of equity risk premiums by country used here, updated every January.

{% include ft-charts-script.html %}

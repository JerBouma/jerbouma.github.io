---
title: "How to Measure Portfolio Risk: Value at Risk and Drawdown"
seo_title: "Value at Risk and Drawdown in Python: Measure Portfolio Risk"
date: 2027-09-14 15:00:00 +0200
last_modified_at: 2027-09-14
permalink: /articles/measure-value-at-risk-and-drawdown
excerpt: "In 2022 long-dated Treasuries had smaller bad days than the S&P 500, yet fell 37% within the year against 25% for the index. Four worked examples in Python with Value at Risk, the average of the worst days, drawdown and the risk of a portfolio."
description: "Measure Value at Risk, Conditional Value at Risk and maximum drawdown in Python for stocks, bonds and a portfolio, and see why a small daily VaR can still hide a large loss."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Risk & Derivatives, Finance How-to]
share: true
standfirst: "Value at Risk says how bad a bad day gets, and drawdown how far an investment fell from its high. Both are one method call in Python, and they can tell two very different stories about the same asset."
key_points:
  - "Over 2015 to 2025, Nvidia lost about 4.5% or more on one trading day in twenty, close to three times as much as the S&P 500 or a fund of long-dated Treasuries."
  - "In a portfolio with a third in Nvidia, a third in Johnson & Johnson and a third in long Treasuries, Nvidia carried about four fifths of the Value at Risk."
  - "Long Treasuries had smaller bad days than the S&P 500 in 2022 but fell 37% within the year against 25%, and at the end of 2025 they were still about 40% below their high of early 2020."
image: /assets/images/articles/measure-value-at-risk-and-drawdown/cover.jpg
cover:
  image: /assets/images/articles/measure-value-at-risk-and-drawdown/cover.jpg
  alt: "A pencil sketch of a mountain valley with fir trees on the slopes and a broad stream of snow and rocks sliding down across the middle of the picture."
  credit: "Avalanche in an Alpine Landscape, Pierre Puvis de Chavannes, c. 1870, National Gallery of Art, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Pierre_Puvis_de_Chavannes,_Avalanche_in_an_Alpine_Landscape,_c._1870,_NGA_138648.jpg"
  position: "50% 50%"
  creator: "Pierre Puvis de Chavannes"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---
In 2022, the year the Federal Reserve raised rates faster than at any time since the early 1980s, a fund of long-dated US Treasuries had smaller bad days than the S&P 500. Over the year as a whole it did far worse: from its highest point of the year it fell 37%, against 25% for the index.

How do you measure how much a stock or a portfolio can lose? Value at Risk answers it for a single bad day by giving the loss that only the worst days go beyond. The average of those worst days says how much you lose once you are among them, and drawdown measures the fall from a high over weeks or years. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, each of them is one method call for as many tickers as you like. Below are four worked examples with prices up to 31 December 2025, retrieved on 20 December 2026, and a section on why the Treasury fund's small bad days said so little about its bad year.

<div class="ca-strip">
  <div><strong>3 measures</strong><span>a bad day, the worst days and the fall from a high</span></div>
  <div><strong>1 portfolio</strong><span>and which holding carries its risk</span></div>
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
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The prices come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of data, companies listed in the US) covers the last five years of each example. The full period from 2015 needs a paid plan.</p></div>
</div>

Without a key, the Toolkit falls back to Yahoo Finance for prices, which is enough for every measure in this article. Every example uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. The returns include dividends, and the benchmark is the S&P 500, through the SPY ETF, unless you set another one.

## Getting the Value at Risk

The steps are the same for every asset:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` with the tickers, your key and the period you want.
3. Call `get_value_at_risk` from `toolkit.risk`, and the other risk measures from the same module.
{: .ca-steps}

The three assets are far apart on purpose: Nvidia, a chipmaker whose shares swing hard; Johnson & Johnson, a healthcare company that people tend to hold for its steadiness; and TLT, an ETF of US government bonds that mature in more than 20 years. To create a Toolkit for them from 2015 to the end of 2025:

```python
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "JNJ", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")
```

To get the Value at Risk of the daily returns within each year:

```python
assets.risk.get_value_at_risk(period="yearly", within_period=True)
```

Which returns, for the last five years:

| | Nvidia | Johnson & Johnson | Long Treasuries | S&P 500 |
|:--|--:|--:|--:|--:|
| 2021 | -0.0405 | -0.0153 | -0.0138 | -0.0131 |
| 2022 | -0.0657 | -0.0162 | -0.0219 | -0.0263 |
| 2023 | -0.0345 | -0.0160 | -0.0175 | -0.0138 |
| 2024 | -0.0470 | -0.0154 | -0.0157 | -0.0132 |
| 2025 | -0.0446 | -0.0158 | -0.0110 | -0.0165 |

Each number is a daily return: -0.0446 means that in 2025 Nvidia lost 4.46% or more on about one trading day in twenty. That is the 95% Value at Risk, and with `alpha=0.01` you get the 99% one, the loss exceeded on only one day in a hundred. The `within_period=True` setting matters: without it, `period="yearly"` gives the Value at Risk of the yearly returns themselves, a figure that rests on only 11 numbers.

## What You Can Check

Each example below starts with the question you want answered and the call that answers it. **The code is what you run, the chart is what comes back.** Swap in your own tickers and it works the same way.

<div class="ca-nav">
  <a href="#var"><i class="fas fa-calendar-day" aria-hidden="true"></i>A bad day</a>
  <a href="#cvar"><i class="fas fa-arrow-down-wide-short" aria-hidden="true"></i>The worst days</a>
  <a href="#drawdown"><i class="fas fa-arrow-trend-down" aria-hidden="true"></i>The fall from the high</a>
  <a href="#portfolio"><i class="fas fa-chart-pie" aria-hidden="true"></i>A portfolio</a>
</div>

### How much can it lose on a bad day? {#var}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Give the 95 percent historical Value at Risk of the daily returns of Nvidia, Johnson & Johnson and TLT within each calendar year from 2015 to 2025, next to the S&P 500.<span class="ca-q__tool">Finance Toolkit · risk · get_value_at_risk</span></p></div>

The historical Value at Risk needs no model: it sorts a year's daily returns and takes the one at the cut-off, about the 13th worst of some 250 trading days. To get it for each year:

```python
assets.risk.get_value_at_risk(period="yearly", within_period=True)
```

When plotted:

{% capture code_var %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "JNJ", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

value_at_risk = assets.risk.get_value_at_risk(period="yearly", within_period=True)
```
{% endcapture %}
{% include ft-chart.html id="varhow-var" src="/assets/data/article-charts.json" label="Value at Risk of a day" code=code_var mcp="Give the 95 percent historical Value at Risk of the daily returns of Nvidia (NVDA), Johnson & Johnson (JNJ) and TLT within each calendar year from 2015 to 2025, next to the S&P 500." %}

In most years Nvidia's bad day was two to three times as bad as the S&P 500's, and it was worst in 2022, when it lost about 6.6% or more on one day in twenty. Johnson & Johnson and the Treasury fund sat close to the index. The two years that stand out are 2020, when the pandemic sent markets down in a few weeks of spring, and 2022, the year of the rate rises.

Read it as a threshold. A Value at Risk of 2% says that a loss beyond 2% happens on about one day in twenty, which is roughly once a month. It says nothing about how far beyond 2% those days go.

<div class="ca-take"><p>The Value at Risk is a threshold for a single day. You can only compare assets with it over the same period and at the same level.</p></div>

### How bad are the worst days? {#cvar}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>For Nvidia, Johnson & Johnson, TLT and the S&P 500, give the 95 percent Value at Risk and the Conditional Value at Risk of the daily returns within each calendar year from 2015 to 2025.<span class="ca-q__tool">Finance Toolkit · risk · get_conditional_value_at_risk</span></p></div>

The Conditional Value at Risk, also called the Expected Shortfall, answers the follow-up question: on the days that are among the worst one in twenty, how much do you lose on average? The international Basel rules for banks now use it to measure market risk, in place of the Value at Risk. To get it:

```python
assets.risk.get_conditional_value_at_risk(period="yearly", within_period=True)
```

When plotted:

{% capture code_cvar %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "JNJ", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

value_at_risk = assets.risk.get_value_at_risk(period="yearly", within_period=True)
conditional_value_at_risk = assets.risk.get_conditional_value_at_risk(period="yearly", within_period=True)
```
{% endcapture %}
{% include ft-chart.html id="varhow-cvar" src="/assets/data/article-charts.json" label="Value at Risk and the average of the worst days" code=code_cvar mcp="For Nvidia (NVDA), Johnson & Johnson (JNJ), TLT and the S&P 500, give the 95 percent historical Value at Risk and Conditional Value at Risk of the daily returns within each calendar year from 2015 to 2025." %}

The gap between the two lines is the part the Value at Risk leaves out. In 2020 the S&P 500's worst days lost 5.5% on average, against a Value at Risk of 3.2%, so the tail was about 1.7 times as deep as the threshold suggested. For Johnson & Johnson the gap was widest in 2018 and 2020, years in which a few very large falls sat in an otherwise quiet share.

A wide gap means the tails are fat, in other words that most bad days are modest and a handful are far worse than the threshold. That is why the Conditional Value at Risk is the better figure when you care about the size of the losses and not only how often they happen. It rests on about 13 days a year, so a single crash moves it a lot.

<div class="ca-take"><p>Look at the Conditional Value at Risk next to the Value at Risk. A wide gap between them means a few days do most of the damage.</p></div>

### How far did it fall from its high? {#drawdown}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Give the decline of Nvidia, Johnson & Johnson, TLT and the S&P 500 from their previous high at the end of each week from 2015 to 2025, and the maximum drawdown within each calendar year.<span class="ca-q__tool">Finance Toolkit · risk · get_maximum_drawdown</span></p></div>

A drawdown is how far an investment stands below its highest value so far, and the maximum drawdown is the deepest of those falls: the loss of someone who bought at the top and sold at the bottom. Where the Value at Risk looks at one day, a drawdown adds up all the days of a bad stretch. To get the maximum drawdown within each year, the decline from the high over the whole period and the time it took to recover:

```python
assets.risk.get_maximum_drawdown(period="yearly", within_period=True)
assets.get_historical_data(transform="drawdown")
assets.risk.get_maximum_drawdown_recovery_time(period="all")
```

When plotted:

{% capture code_drawdown %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "JNJ", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

# The decline from the highest close since the start, at the end of each week
historical = assets.get_historical_data(transform="drawdown")
from_the_high = historical["Adj Close"].groupby(historical.index.to_timestamp().to_period("W")).last()

# The largest fall within each calendar year, and over the whole period
yearly_drawdown = assets.risk.get_maximum_drawdown(period="yearly", within_period=True)
maximum_drawdown = assets.risk.get_maximum_drawdown(period="all")
recovery_time = assets.risk.get_maximum_drawdown_recovery_time(period="all")
```
{% endcapture %}
{% include ft-chart.html id="varhow-drawdown" src="/assets/data/article-charts.json" label="Fall from the previous high" code=code_drawdown mcp="Give the decline of Nvidia (NVDA), Johnson & Johnson (JNJ), TLT and the S&P 500 from their previous high at the end of each week from 2015 to 2025, the maximum drawdown within each calendar year and the maximum drawdown and recovery time over the whole period." %}

Over the whole period Nvidia fell furthest, two thirds from its high at the end of 2021 to its low in the autumn of 2022, as technology shares were sold off while rates rose. It was back at its high about seven months later. The S&P 500's deepest fall was a third, in the five weeks of early 2020 while the pandemic spread, and it took about five months to recover. The Treasury fund fell almost half from its high of early 2020 to the autumn of 2023.

The recovery time counts trading days from the bottom back to the old high: 153 for Nvidia and 97 for the S&P 500. For the Treasury fund it comes back empty, because the fund had not recovered by the end of 2025 and was still about 40% below its high.

<div class="ca-take"><p>The maximum drawdown shows how deep the worst stretch went. Read it with the recovery time, because a fall that lasts years hurts more than a short, sharp one.</p></div>

### Which holding carries the portfolio's risk? {#portfolio}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>For a portfolio with a third in Nvidia, a third in Johnson & Johnson and a third in TLT, give the 95 percent Value at Risk of its daily returns from 2015 to 2025 and how much of it each holding accounts for.<span class="ca-q__tool">Finance Toolkit · risk · get_component_value_at_risk</span></p></div>

A portfolio's Value at Risk is usually lower than the average of its parts, because the holdings don't all have their bad days at the same time. The component Value at Risk splits the portfolio's figure into one part for each holding, and these parts add up to the total. To get it for a portfolio with a third in each:

```python
assets.risk.get_component_value_at_risk(weights={"NVDA": 1 / 3, "JNJ": 1 / 3, "TLT": 1 / 3})
```

When plotted:

{% capture code_portfolio %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "JNJ", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

component_value_at_risk = assets.risk.get_component_value_at_risk(weights={"NVDA": 1 / 3, "JNJ": 1 / 3, "TLT": 1 / 3})

share_of_value_at_risk = component_value_at_risk.drop("Portfolio") / component_value_at_risk["Portfolio"]
```
{% endcapture %}
{% include ft-chart.html id="varhow-portfolio" src="/assets/data/article-charts.json" label="Share of the money and share of the risk" code=code_portfolio mcp="For a portfolio with a third in Nvidia (NVDA), a third in Johnson & Johnson (JNJ) and a third in TLT, give the 95 percent historical Value at Risk of its daily returns from 2015 to 2025 and the component Value at Risk of each holding." %}

Over the whole period the portfolio's Value at Risk was about 1.8%, well below the 2.5% you get from averaging the three assets' own figures. The risk is spread very unevenly, though: **Nvidia, a third of the money, carried about four fifths of the portfolio's Value at Risk.** The Treasury fund carried the least, as its bad days rarely fell on the same days as Nvidia's.

Look at this figure before you rebalance, since equal amounts of money can carry very unequal amounts of risk. The component Value at Risk shows how unequal they are.

<div class="ca-take"><p>Split the portfolio's Value at Risk by holding. The one that carries most of it is where a change in weight matters most.</p></div>

## The Treasuries' Bad Days Were Small, Their Bad Year Was Not

US Treasuries carry almost no risk of default, but the price of a bond that matures in 20 or 30 years moves a lot when rates change. By its Value at Risk, the Treasury fund was a little safer than the S&P 500 in 2022, and by its drawdown it was far riskier:

{% capture code_2022 %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "JNJ", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

value_at_risk = assets.risk.get_value_at_risk(period="yearly", within_period=True)
yearly_drawdown = assets.risk.get_maximum_drawdown(period="yearly", within_period=True)

bad_day_2022 = value_at_risk.loc["2022", ["Benchmark", "TLT"]]
bad_year_2022 = yearly_drawdown.loc["2022", ["Benchmark", "TLT"]]

# The same comparison over the whole period, 2015 to 2025
value_at_risk_whole_period = assets.risk.get_value_at_risk()
maximum_drawdown_whole_period = assets.risk.get_maximum_drawdown(period="all")
```
{% endcapture %}
{% include ft-chart.html id="varhow-2022" src="/assets/data/article-charts.json" label="A bad day and a bad year in 2022" code=code_2022 mcp="For TLT and the S&P 500, give the 95 percent historical Value at Risk of the daily returns of 2022 and the maximum drawdown within 2022, and the same two figures over the whole period from 2015 to 2025." %}

The reason is how the fund lost its money. Bond prices fall when yields rise, and in 2022 yields rose in most months, so the fund lost a little on many days instead of a lot on a few. The Value at Risk only looks at the size of single days, so it missed that the losses kept coming, one after another. **The Treasury fund's fall within 2022 was about half as deep again as the S&P 500's, while its bad days were smaller.**

The same holds over the whole period from 2015 to 2025: the fund's daily Value at Risk was 1.5%, a little below the S&P 500's 1.7%, while its deepest fall was 48% against 34%. A common shortcut turns a Value at Risk for one day into one for a year by multiplying it by the square root of the number of days. It makes the same mistake, because it assumes the days are independent while a slow trend like rising rates links them.

There are two more traps. The first is the window. A Value at Risk from a calm year is small, and the next year can be very different: the S&P 500's figure for 2017, one of its quietest years, was about a sixth of the one for 2020. The second is the confidence level. At 95% the Value at Risk ignores the worst 5% of days by design, which is why it belongs next to the Conditional Value at Risk and never on its own.

## Tips for Measuring Risk

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-calendar-days" aria-hidden="true"></i><p class="ca-card-title">Set within_period</p><p>With <code>period="yearly"</code>, pass <code>within_period=True</code> to get the risk of the daily returns of each year, not of the yearly returns.</p></div>
  <div><i class="ca-icon fas fa-percent" aria-hidden="true"></i><p class="ca-card-title">Pick the level</p><p><code>alpha=0.05</code> is the 95% level, <code>alpha=0.01</code> the 99% one. Compare assets only at the same level and over the same period.</p></div>
  <div><i class="ca-icon fas fa-shapes" aria-hidden="true"></i><p class="ca-card-title">Pick the method</p><p><code>method="historic"</code> uses the past returns as they are. Options such as <code>"gaussian"</code>, <code>"studentt"</code> and <code>"garch"</code> fit a distribution or a volatility model instead.</p></div>
  <div><i class="ca-icon fas fa-arrow-trend-down" aria-hidden="true"></i><p class="ca-card-title">Add the drawdown</p><p>A daily measure can miss a slow fall. The maximum drawdown and its recovery time show the bad stretch.</p></div>
  <div><i class="ca-icon fas fa-clock-rotate-left" aria-hidden="true"></i><p class="ca-card-title">Use a rolling window</p><p><code>rolling=250</code> gives the Value at Risk of the last 250 trading days for every day, which shows how fast the figure reacts to a new crisis.</p></div>
  <div><i class="ca-icon fas fa-scale-balanced" aria-hidden="true"></i><p class="ca-card-title">Pass the weights</p><p>The component Value at Risk takes the weights as a dictionary by ticker and scales them to add up to one.</p></div>
</div>

## Not a Python User?

The same calculations are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

To see how much a stock moves with the market and what return investors ask for that risk, see [how to calculate a stock's beta and cost of equity](/articles/calculate-beta-and-cost-of-equity). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** daily prices with dividends of Nvidia (NVDA), Johnson & Johnson (JNJ), the iShares 20+ Year Treasury Bond ETF (TLT) and the SPY ETF for the S&P 500, via Financial Modeling Prep, for 2015 to 2025, retrieved on 20 December 2026.

**How the series is built:** the historical Value at Risk is the 5th percentile of the daily returns within each calendar year, and the Conditional Value at Risk the average of the returns at or below it. The maximum drawdown is the largest fall of the total return from a high to a later low, within each calendar year or over the whole period, and the recovery time the number of trading days from that low back to the old high. The component Value at Risk is each holding's weight times its beta to the portfolio times the portfolio's Value at Risk, for a portfolio with a third in each asset, rebalanced daily.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than sampling the decline from the high at the close of each week for the chart and dividing each component by the portfolio's Value at Risk to get its share.

**Limits:** the historical Value at Risk can never be worse than the worst day in its window, and a calendar year holds only about 13 days beyond the 95% cut-off. The component split rests on each holding's beta to the portfolio, which is exact only for normally distributed returns. Three assets and eleven years are an illustration, not a test of the measures.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Value at Risk docs](/projects/financetoolkit/docs/risk/value-at-risk-var)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Philippe Artzner, Freddy Delbaen, Jean-Marc Eber and David Heath (1999), [Coherent Measures of Risk](https://doi.org/10.1111/1467-9965.00068){:target="_blank"}, Mathematical Finance 9(3), why the Value at Risk can penalise diversification and what a risk measure should satisfy. Alexei Chekhlov, Stanislav Uryasev and Michael Zabarankin (2005), [Drawdown Measure in Portfolio Optimization](https://doi.org/10.1142/S0219024905002767){:target="_blank"}, International Journal of Theoretical and Applied Finance 8(1), drawdown as a risk measure for portfolios.

{% include ft-charts-script.html %}

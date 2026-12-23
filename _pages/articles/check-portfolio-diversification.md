---
title: "How to Check a Portfolio's Diversification"
seo_title: "Portfolio Diversification in Python: Correlation and Risk"
date: 2028-04-25 15:00:00 +0200
last_modified_at: 2028-04-25
permalink: /articles/check-portfolio-diversification
excerpt: "From 2016 to 2025 a portfolio of 60% shares and 40% bonds took close to 90% of its risk from the shares. Four worked examples in Python of checking how much your holdings move together, how much risk the mix removes and which holding carries it."
description: "Check a portfolio's diversification in Python: the correlation matrix, the diversification ratio and each holding's share of the risk, with worked examples on stocks, bonds and gold."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Risk & Derivatives, Finance How-to]
share: true
standfirst: "Owning more holdings does not by itself spread your risk. With one method call each in Python, you can check how much your holdings move together, how much risk the mix removes and which holding carries most of it. The harder part is that the answer changes when markets fall."
key_points:
  - "Six stocks from five sectors were a third calmer together than on their own from 2016 to 2025. Five tech stocks were only a fifth calmer, because they moved together far more."
  - "In a portfolio of 60% shares and 40% bonds, the shares carried close to 90% of the risk. In an even mix of shares, bonds and gold, bonds carried about a seventh."
  - "In the crash of early 2020 the six stocks moved together more than twice as closely as in the three calm years before, and the mix took less than a tenth off their risk."
image: /assets/images/articles/check-portfolio-diversification/cover.jpg
cover:
  image: /assets/images/articles/check-portfolio-diversification/cover.jpg
  alt: "A Flemish painting of a market stall piled with baskets and bowls of grapes, peaches, cherries, plums, melons and artichokes, with two women talking on the left, a monkey climbing a basket and a small dog barking."
  credit: "Fruit Stall, Frans Snyders and Jan Wildens, about 1618 to 1621, Hermitage Museum, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Frans_Snyders_-_Fruit_Stall_-_WGA21518.jpg"
  position: "50% 55%"
  creator: "Frans Snyders"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
From 2016 to 2025 a portfolio of 60% US shares and 40% US bonds took close to 90% of its risk from the shares. The money was split 60/40, but the shares swung about three times as much as the bonds, so the risk ended up close to 90/10.

How diversified is a portfolio, and how do you check it? Counting the holdings says little about it, since what matters is how much they move together. That decides how much calmer the portfolio is than the holdings on their own. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, the correlation of every pair of holdings, the risk the mix removes and each holding's share of the risk are each one method call. Below are four worked examples on US stocks, bonds and gold, with prices up to 31 December 2025, retrieved on 21 December 2026, and a section on why a portfolio that looks well spread in calm years can be far less so in a crash.

<div class="ca-strip">
  <div><strong>12 tickers</strong><span>nine US stocks and three ETFs</span></div>
  <div><strong>10 years</strong><span>of monthly returns, 2016 to 2025</span></div>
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
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The prices come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of data, US listings) covers the last five years of each example. The full period from 2016 needs a paid plan.</p></div>
</div>

Without a key, the Toolkit falls back to Yahoo Finance for prices, which is enough for every example in this article. Every example uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. The prices are adjusted for dividends, so a month's return includes what the stock or fund paid out.

## Getting the Diversification Measures

The steps are the same for any list of stocks, ETFs or other assets:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` with the tickers, your key and the period you want.
3. Call `get_correlation_matrix` from `toolkit.performance`, and `get_diversification_metrics` and `get_risk_contributions` from `toolkit.portfolio`.
{: .ca-steps}

The main example is a portfolio of six large US companies from five different sectors: Apple and Microsoft from technology, JPMorgan Chase from banking, Exxon Mobil from energy, Johnson & Johnson from health care and Walmart from retail. To create a Toolkit for them from 2016 to the end of 2025:

```python
from financetoolkit import Toolkit

sectors = Toolkit(["AAPL", "MSFT", "JPM", "XOM", "JNJ", "WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)
```

To get the diversification measures of an equal-weighted portfolio of the six, from their monthly returns:

```python
sectors.portfolio.get_diversification_metrics(period="monthly")
```

Which returns:

| Measure | Portfolio |
|:--|--:|
| Herfindahl-Hirschman Index | 0.1667 |
| Effective Number of Assets | 6.0 |
| Diversification Ratio | 1.5336 |
| Effective Number of Bets | 1.1219 |

The first two only look at the weights: six equal weights count as six holdings. The diversification ratio also looks at how the holdings moved, and it is the one I use most below. Volatility is the usual measure of how much a return swings, and the ratio is the average volatility of the holdings divided by the volatility of the portfolio. A ratio of 1.53 means the six stocks swung about one and a half times as much on their own as the portfolio did. The last measure counts how many independent sources the risk comes from, which the tips at the end come back to. Without `period="monthly"` the method uses daily returns.

## What You Can Check

Each example below starts with the question you want answered and the call that answers it. **Run the code and you get the chart.** Swap in your own tickers and it works the same way.

<div class="ca-nav">
  <a href="#together"><i class="fas fa-table-cells" aria-hidden="true"></i>Moving together</a>
  <a href="#calmer"><i class="fas fa-water" aria-hidden="true"></i>Risk the mix removes</a>
  <a href="#hotspots"><i class="fas fa-fire" aria-hidden="true"></i>Who carries the risk</a>
  <a href="#mix"><i class="fas fa-scale-balanced" aria-hidden="true"></i>Shares, bonds and gold</a>
</div>

### How much do my holdings move together? {#together}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What was the correlation of the monthly returns of AAPL, MSFT, JPM, XOM, JNJ and WMT with each other and with the S&amp;P 500 from 2016 to 2025?<span class="ca-q__tool">Finance Toolkit · performance · get_correlation_matrix</span></p></div>

A correlation says how closely two returns move together: 1 when they always move the same way, 0 when their moves are unrelated and below 0 when one tends to rise as the other falls. The correlation matrix holds this number for every pair of holdings at once. Here the S&amp;P 500 stays in as the benchmark, so you can also see how much each stock followed the market. To get it from monthly returns:

```python
stocks = Toolkit(["AAPL", "MSFT", "JPM", "XOM", "JNJ", "WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")

stocks.performance.get_correlation_matrix(period="monthly")
```

The two technology companies moved together most, and Exxon Mobil hardly moved with Walmart or Microsoft at all:

{% capture code_together %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

stocks = Toolkit(["AAPL", "MSFT", "JPM", "XOM", "JNJ", "WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")

correlations = stocks.performance.get_correlation_matrix(period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="diverhow-matrix" src="/assets/data/article-charts.json" label="Correlation of six stocks and the S&P 500" code=code_together mcp="What was the correlation of the monthly returns of AAPL, MSFT, JPM, XOM, JNJ and WMT with each other and with the S&P 500 (SPY) from January 2016 to December 2025?" %}

The average pair of the six had a correlation of 0.3, low enough to leave a lot of room for diversification. Apple and Microsoft were the closest pair at 0.57, and JPMorgan and Exxon Mobil came next at about 0.5, a bank and an oil company that both tend to do well when the economy and interest rates pick up. Exxon Mobil and Walmart were close to unrelated.

Each stock moved more with the S&amp;P 500 than with most of the other five. That is the market itself, the one thing all six have in common, and no choice of stocks can spread it away.

<div class="ca-take"><p>Look for the pairs close to 1. Two holdings that move as one are a single position split in two.</p></div>

### How much calmer is the mix than its parts? {#calmer}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>For an equal-weighted portfolio of AAPL, MSFT, NVDA, GOOGL and AMZN and one of AAPL, MSFT, JPM, XOM, JNJ and WMT, what were the volatility of each stock, the volatility of the portfolio and the diversification ratio, from monthly returns from 2016 to 2025?<span class="ca-q__tool">Finance Toolkit · portfolio · get_risk_contributions, get_diversification_metrics</span></p></div>

Low correlations should make the portfolio calmer than its holdings, and the diversification ratio measures by how much. To see it work, compare the six stocks with five tech stocks that are just as large: Apple, Microsoft, Nvidia, Alphabet and Amazon. The volatility of each holding and of the portfolio come with the risk contributions, and the ratio with the diversification measures:

```python
tech.portfolio.get_risk_contributions(period="monthly")
tech.portfolio.get_diversification_metrics(period="monthly")
```

The six stocks gained far more from being combined than the five tech stocks did:

{% capture code_calmer %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

tech = Toolkit(["AAPL", "MSFT", "NVDA", "GOOGL", "AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)
sectors = Toolkit(["AAPL", "MSFT", "JPM", "XOM", "JNJ", "WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)

tech_risk = tech.portfolio.get_risk_contributions(period="monthly")
sectors_risk = sectors.portfolio.get_risk_contributions(period="monthly")

# The volatility of the holdings, averaged with the weights, against that of the portfolio
for risk in [tech_risk, sectors_risk]:
    holdings = risk.drop("Total")
    print((holdings["Weight"] * holdings["Volatility"]).sum(), risk.loc["Total", "Volatility"])

tech_ratio = tech.portfolio.get_diversification_metrics(period="monthly")["Diversification Ratio"]
sectors_ratio = sectors.portfolio.get_diversification_metrics(period="monthly")["Diversification Ratio"]
```
{% endcapture %}
{% include ft-chart.html id="diverhow-calmer" src="/assets/data/article-charts.json" label="Volatility of the holdings and of the portfolio" code=code_calmer mcp="For an equal-weighted portfolio of AAPL, MSFT, NVDA, GOOGL and AMZN and one of AAPL, MSFT, JPM, XOM, JNJ and WMT, what were the volatility of each stock, the volatility of the portfolio and the diversification ratio, from monthly returns from January 2016 to December 2025?" %}

On their own, the six stocks had an average volatility of 22% a year, and together 15%, about a third less. The five tech stocks swung 30% on their own and 24% together, only a fifth less. That gives a diversification ratio of 1.53 for the six stocks against 1.24 for the tech stocks.

The difference comes from the correlations. The average pair of tech stocks had a correlation of about 0.56, close to twice that of the six stocks. On paper, five holdings of a fifth each look about as spread out as six of a sixth each, yet the tech portfolio behaved much more like one large holding.

<div class="ca-take"><p>Compare the portfolio's volatility with that of its holdings. The bigger the gap, the more the mix is doing for you.</p></div>

### Which holding carries the most risk? {#hotspots}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What share of the volatility of an equal-weighted portfolio came from each stock, for AAPL, MSFT, JPM, XOM, JNJ and WMT and for AAPL, MSFT, NVDA, GOOGL and AMZN, from monthly returns from 2016 to 2025?<span class="ca-q__tool">Finance Toolkit · portfolio · get_risk_contributions</span></p></div>

Equal weights don't give equal risk, because a holding's share of the risk depends on its weight, how much it swings and how closely it moves with the rest of the portfolio, and the three multiply. The shares add up to 100%, so you can put them next to the weights and see which holding carries more risk than money. To get them:

```python
sectors.portfolio.get_risk_contributions(period="monthly")
```

In both portfolios one stock carried far more than its share:

{% capture code_hotspots %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

sectors = Toolkit(["AAPL", "MSFT", "JPM", "XOM", "JNJ", "WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)
tech = Toolkit(["AAPL", "MSFT", "NVDA", "GOOGL", "AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)

sectors_risk = sectors.portfolio.get_risk_contributions(period="monthly")
tech_risk = tech.portfolio.get_risk_contributions(period="monthly")

sectors_share = sectors_risk[["Weight", "Percentage Contribution"]]
tech_share = tech_risk[["Weight", "Percentage Contribution"]]
```
{% endcapture %}
{% include ft-chart.html id="diverhow-risk" src="/assets/data/article-charts.json" label="Share of the money and share of the risk" code=code_hotspots mcp="What share of the volatility of an equal-weighted portfolio came from each stock, for AAPL, MSFT, JPM, XOM, JNJ and WMT and for AAPL, MSFT, NVDA, GOOGL and AMZN, from monthly returns from January 2016 to December 2025?" %}

In the portfolio of six stocks Apple held a sixth of the money and carried 22% of the risk, the most of the six, as it was also the most volatile of them. Johnson &amp; Johnson and Walmart, the two calmest, carried about 12% each. In the tech portfolio Nvidia stood out: a fifth of the money and a third of the risk, as its shares swung more than half again as much as the next most volatile of the five.

A holding like that is where a risk manager would look first. Cutting it back lowers the portfolio's risk more than cutting any other holding by the same amount.

<div class="ca-take"><p>Put each holding's share of the risk next to its weight. A large gap shows where the risk really sits.</p></div>

### Is 60/40 really 60/40? {#mix}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What share of the volatility came from each ETF in a portfolio of 60 percent SPY and 40 percent AGG, and in one with a third each in SPY, AGG and GLD, from monthly returns from 2016 to 2025?<span class="ca-q__tool">Finance Toolkit · portfolio · get_risk_contributions</span></p></div>

Stocks from different sectors still share the market. Bonds and gold are a different kind of asset, which is why the classic mix is 60% shares and 40% bonds. Here shares are SPY, the ETF that tracks the S&amp;P 500, bonds are AGG, which holds the US investment-grade bond market, and gold is GLD. The weights go in as a dictionary:

```python
mix.portfolio.get_risk_contributions(weights={"SPY": 0.6, "AGG": 0.4}, period="monthly")
```

Bonds cut the risk of the portfolio, yet the shares still carried most of what was left:

{% capture code_mix %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

mix = Toolkit(["SPY", "AGG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)
thirds = Toolkit(["SPY", "AGG", "GLD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)

sixty_forty_risk = mix.portfolio.get_risk_contributions(weights={"SPY": 0.6, "AGG": 0.4}, period="monthly")
thirds_risk = thirds.portfolio.get_risk_contributions(period="monthly")

sixty_forty_share = sixty_forty_risk[["Weight", "Percentage Contribution"]]
thirds_share = thirds_risk[["Weight", "Percentage Contribution"]]
```
{% endcapture %}
{% include ft-chart.html id="diverhow-mix" src="/assets/data/article-charts.json" label="Share of the money and share of the risk" code=code_mix mcp="What share of the volatility came from each ETF in a portfolio of 60 percent SPY and 40 percent AGG, and in one with a third each in SPY, AGG and GLD, from monthly returns from January 2016 to December 2025?" %}

The 60/40 portfolio swung about 10% a year, against 15% for shares alone, so the bonds did their job. Yet 88% of the risk that was left came from the shares. Bonds swung about a third as much as shares, so their 40% of the money added only about an eighth of the risk.

Adding gold changed the picture. With a third each in shares, bonds and gold, the portfolio swung about 8% a year, and gold carried almost as much of the risk as shares, about 40% against 45%. Bonds, a third of the money, carried a seventh of the risk. A portfolio's risk leans towards its most volatile holdings, more than the weights suggest, and that goes for gold as much as for Nvidia above.

<div class="ca-take"><p>Read the weights and the shares of the risk side by side. The mix you hold in money is rarely the mix you hold in risk.</p></div>

## Correlations Rise When Markets Fall

All the numbers above come from ten years of returns, and most of those years were calm. Correlations are not fixed, and research has long found that they rise when markets fall, as Longin and Solnik showed for stock markets around the world. A simple check is to measure the same portfolio over calm years and over a crash. Here the crash is the five weeks of early 2020 in which the pandemic spread and the S&amp;P 500 lost a third:

{% capture code_crash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

calm = Toolkit(["AAPL", "MSFT", "JPM", "XOM", "JNJ", "WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2019-12-31", benchmark_ticker=None)
crash = Toolkit(["AAPL", "MSFT", "JPM", "XOM", "JNJ", "WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-02-19", end_date="2020-03-23", benchmark_ticker=None)

calm_correlations = calm.portfolio.get_codependence_matrix(period="daily")
crash_correlations = crash.portfolio.get_codependence_matrix(period="daily")

calm_ratio = calm.portfolio.get_diversification_metrics(period="daily")["Diversification Ratio"]
crash_ratio = crash.portfolio.get_diversification_metrics(period="daily")["Diversification Ratio"]

# Shares and bonds: the correlation of their weekly returns within each year
stock_bond = {}
for year in range(2016, 2026):
    shares_and_bonds = Toolkit(["SPY", "AGG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{year}-12-31", benchmark_ticker=None)
    stock_bond[year] = shares_and_bonds.performance.get_correlation_matrix(period="weekly").loc["SPY", "AGG"]
```
{% endcapture %}
{% include ft-chart.html id="diverhow-crash" src="/assets/data/article-charts.json" label="Correlation in calm years and in a crash" code=code_crash mcp="What was the correlation of the daily returns of AAPL, MSFT, JPM, XOM, JNJ and WMT from 2017 to 2019 and from 19 February to 23 March 2020, and what was the diversification ratio of an equal-weighted portfolio of them in each period? Also give the correlation of the weekly returns of SPY and AGG in each year from 2016 to 2025." %}

From 2017 to 2019 the average pair of the six stocks had a correlation of 0.36. In the crash it was 0.79, and Apple and Microsoft moved almost as one. **When it mattered most, the six stocks behaved almost like one.** Their diversification ratio fell from 1.46 in the calm years to 1.09 in the crash, so the mix that had made the portfolio a third calmer took less than a tenth off its risk while prices fell. Five weeks is a short sample, but the same happened to [whole stock markets in the worst months of the past decades](/articles/diversification-in-a-crash).

The link between shares and bonds moves too. In most years from 2016 to 2025 the weekly returns of shares and bonds had a small negative correlation, so bonds tended to rise when shares fell. In 2020 that turned positive, as investors in the March sell-off sold even bonds to raise cash, and it was positive again from 2022 to 2024, as inflation pushed interest rates up and shares and bonds moved together. So in those years a 60/40 portfolio could count less on its bonds to soften a fall in shares.

Over the ten years as a whole, diversification still did its work. The six stocks together were a third calmer than on their own, and the 60/40 portfolio swung far less than shares alone. A correlation measured over calm years is the best case, though. To see the worst case, rerun the same calls over the worst stretch your data holds.

## Tips for Checking Diversification

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-calendar-week" aria-hidden="true"></i><p class="ca-card-title">Pick the frequency</p><p><code>period="weekly"</code> or <code>"monthly"</code> gives more stable correlations than daily returns, and <code>"yearly"</code> gives too few returns to trust.</p></div>
  <div><i class="ca-icon fas fa-weight-hanging" aria-hidden="true"></i><p class="ca-card-title">Use your own weights</p><p><code>weights={"AAPL": 0.3, "MSFT": 0.7}</code> sets the weights, and without it every holding gets the same weight.</p></div>
  <div><i class="ca-icon fas fa-dice" aria-hidden="true"></i><p class="ca-card-title">Count the bets</p><p>The Effective Number of Bets says how many independent sources the risk comes from. Six stocks that all follow the market give about one.</p></div>
  <div><i class="ca-icon fas fa-arrow-trend-down" aria-hidden="true"></i><p class="ca-card-title">Only the falls</p><p><code>method="lower_tail"</code> in <code>get_codependence_matrix</code> measures how often two holdings have their worst days together.</p></div>
  <div><i class="ca-icon fas fa-compress" aria-hidden="true"></i><p class="ca-card-title">Steadier estimates</p><p><code>covariance="ledoit_wolf"</code> pulls extreme estimates towards a simpler average, which helps when you have many holdings and few years.</p></div>
  <div><i class="ca-icon fas fa-scissors" aria-hidden="true"></i><p class="ca-card-title">Split the period</p><p>Run the same call over a calm stretch and a crash, with two sets of <code>start_date</code> and <code>end_date</code>.</p></div>
</div>

## Not a Python User?

The same calculations are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

For how much a single stock moves with the market, see [how to calculate a stock's beta](/articles/calculate-beta-and-cost-of-equity), and for how much a portfolio can lose in a bad year, see [how to measure Value at Risk and drawdown](/articles/measure-value-at-risk-and-drawdown). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** daily, weekly and monthly prices adjusted for dividends of Apple, Microsoft, JPMorgan Chase, Exxon Mobil, Johnson &amp; Johnson, Walmart, Nvidia, Alphabet (class A) and Amazon, and of the SPY, AGG and GLD ETFs, via Financial Modeling Prep, from January 2016 to December 2025, retrieved on 21 December 2026.

**How the series is built:** a monthly return runs from the last close of one month to the last close of the next, which gives 120 returns per holding. Volatility is the standard deviation of those returns, annualised. The portfolios hold fixed weights, rebalanced every month. A holding's share of the risk is its weight times its marginal contribution to the portfolio's volatility, over that volatility (the Euler allocation), so the shares add up to 100%. The diversification ratio is the weighted average volatility of the holdings over the volatility of the portfolio (Choueifaty and Coignard, 2008). The crash runs from the S&amp;P 500's high of 19 February 2020 to its low of 23 March 2020, 23 trading days.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than averaging the correlations of the 15 pairs of the six stocks, averaging the volatility of the holdings with the portfolio weights, and repeating the calls for the calm years 2017 to 2019, the crash of early 2020 and each calendar year for shares and bonds.

**Limits:** the stocks were picked as examples of their sectors and of large technology companies, all of which survived and grew over the period, not as a sample of the market. Ten years of monthly returns give stable averages but say little about the next crash, and the crash sample is short. Volatility treats gains and losses alike, and no trading costs or taxes are included.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([portfolio docs](/projects/financetoolkit/docs/portfolio-optimization)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Harry Markowitz (1952), [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"}, The Journal of Finance 7(1), the paper that showed how holdings that don't move in step lower a portfolio's risk. Yves Choueifaty and Yves Coignard (2008), [Toward Maximum Diversification](https://doi.org/10.3905/JPM.2008.35.1.40){:target="_blank"}, The Journal of Portfolio Management 35(1), the diversification ratio. François Longin and Bruno Solnik (2001), [Extreme Correlation of International Equity Markets](https://doi.org/10.1111/0022-1082.00340){:target="_blank"}, The Journal of Finance 56(2), how correlations rise in falling markets.

{% include ft-charts-script.html %}

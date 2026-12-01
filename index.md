---
layout: splash
title: "Jeroen Bouma"
description: "Jeroen Bouma, Quantitative Investment Strategist and creator of the Finance Toolkit and Finance Database, open-source Python libraries for financial analysis."
excerpt: "Quantitative Investment Strategist who analyzes the economy and financial markets and turns that into investment conclusions, sharpened by deep expertise in Python and AI. Creator of Finance Toolkit and Finance Database."
classes: custom-splash home-v2
---
{%- assign latest_articles = site.pages | where: "collection", "article" | sort: "date" | reverse -%}
<div class="hp">

<section class="hp-hero">
  <div class="hp-hero__glow" aria-hidden="true"></div>
  <div class="hp-hero__text">
    <h1 class="hp-title">Analyzing economies and markets, <span class="hp-accent">sharpened by AI.</span></h1>
    <p class="hp-lead">I'm <strong>Jeroen Bouma</strong>, Quantitative Investment Strategist in asset management. I turn market developments into investment conclusions on strategic asset allocation, ALM, lifecycle investing and Solvency II internal model calculations, combined with deep expertise in AI. I also created the open-source <a href="/projects/financetoolkit">Finance Toolkit</a> and <a href="/projects/financedatabase">Finance Database</a>, used by thousands of analysts.</p>
    <div class="hp-actions">
      <a href="/projects/mcp-chat" class="hp-btn hp-btn--primary"><i class="fas fa-comments hp-keep" aria-hidden="true"></i> Try my tools</a>
      <a href="/projects" class="hp-btn hp-btn--ghost">Explore my projects</a>
    </div>
  </div>
  <div class="hp-hero__visual">
    <div class="hp-portrait">
      <img src="/assets/images/default/bio-photo.webp" alt="Jeroen Bouma" width="640" height="654" fetchpriority="high">
    </div>
  </div>
</section>

<section data-reveal class="hp-logos" aria-label="Where I have worked and studied">
  <p class="hp-logos__label">Experience and education</p>
  <div class="hp-logos__row">
    <span class="hp-logos__tile"><img src="/assets/images/resume/asr.webp" alt="a.s.r. asset management" loading="lazy"></span>
    <span class="hp-logos__tile"><img src="/assets/images/resume/pggm.png" alt="PGGM" loading="lazy"></span>
    <span class="hp-logos__tile"><img src="/assets/images/resume/openbb.webp" alt="OpenBB" loading="lazy"></span>
    <span class="hp-logos__tile"><img src="/assets/images/resume/cfasocietynetherlands.webp" alt="CFA Society Netherlands" loading="lazy"></span>
    <span class="hp-logos__tile"><img src="/assets/images/resume/utrechtuniversity.png" alt="Utrecht University" loading="lazy"></span>
  </div>
</section>

<section data-reveal class="hp-section">
  <p class="hp-kicker">Explore</p>
  <h2 class="hp-h2">Everything in one place</h2>
  <div class="hp-pillars">
    <a class="hp-pillar" href="/resume">
      <i class="fas fa-briefcase" aria-hidden="true"></i>
      <h3>Experience</h3>
      <p>Investment strategy at a.s.r., ALM at PGGM and product management at OpenBB.</p>
      <span class="hp-more">Resume <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
    </a>
    <a class="hp-pillar" href="/projects">
      <i class="fas fa-code-branch" aria-hidden="true"></i>
      <h3>Open Source Projects</h3>
      <p>The Finance Toolkit, Finance Database and an MCP server that brings them to AI assistants.</p>
      <span class="hp-more">Projects <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
    </a>
    <a class="hp-pillar" href="/modelling/introduction">
      <i class="fas fa-cubes" aria-hidden="true"></i>
      <h3>Financial Modelling</h3>
      <p>A practical guide to building financial models in Python that stay maintainable.</p>
      <span class="hp-more">Guide <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
    </a>
    <a class="hp-pillar" href="/insights">
      <i class="fas fa-lightbulb" aria-hidden="true"></i>
      <h3>Insights</h3>
      <p>Analysis of markets, companies and economies, talks at universities and conferences, and a curated reading list.</p>
      <span class="hp-more">Insights <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
    </a>
  </div>
</section>

<section data-reveal class="hp-spotlight">
  <div class="hp-spotlight__text">
    <div class="hp-spotlight__intro">
    <p class="hp-kicker">Featured project</p>
    <h2 class="hp-h2">The Finance Toolkit</h2>
    <p>An open-source Python library with 1100+ financial methods, from ratios and valuation models to risk, performance and econometrics. Every formula is written out, so you can see exactly how a number is calculated. The MCP server makes all of it available to AI assistants such as Claude and ChatGPT.</p>
    </div>
    <div class="hp-spotlight__side">
    <div class="hp-stats">
      {%- assign ft = site.data.projects.maintained | where: "name", "Finance Toolkit" | first %}
      {%- assign ft_stars = ft.stats | where: "icon", "fa-star" | first %}
      {%- assign ft_dl = ft.stats | where: "icon", "fa-download" | first %}
      <div><strong data-count>{{ ft_stars.value }}</strong><span>GitHub stars</span></div>
      <div><strong data-count>1100+</strong><span>metrics</span></div>
      <div><strong data-count>{{ ft_dl.value }}</strong><span>downloads</span></div>
    </div>
    <div class="hp-actions">
      <a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Toolkit</a>
      <a href="/projects/financetoolkit/mcp" class="hp-btn hp-btn--ghost">Use it with AI</a>
    </div>
    </div>
  </div>
  {%- capture hp_code_discovery %}
```python
from financetoolkit import Discovery

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")

# The semiconductor companies on NASDAQ worth more than $100 billion
discovery.get_stock_screener(
    industry="Semiconductors",
    country="US",
    exchange="NASDAQ",
    market_cap_higher=100_000_000_000,
    is_etf=False,
)

# The P/E ratio of each sector on NASDAQ
discovery.get_sector_pe()

# The daily return of each sector this year, compounded
sectors = discovery.get_sectors_performance(start_date="2026-01-01")
(1 + sectors).cumprod() - 1
```
{% endcapture %}
  {%- capture hp_code_historical %}
```python
from financetoolkit import Toolkit

companies = Toolkit(
    ["NVDA", "AMD", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-12-31",
    end_date="2025-12-31",
)

# Weekly prices and returns, with the S&P 500 as the benchmark
companies.get_historical_data(period="weekly")

# The 14-week Relative Strength Index
companies.technicals.get_relative_strength_index(
    period="weekly", window=14)

nvidia = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2024-10-01",
    end_date="2025-12-31",
)

# Nvidia's daily prices with its 20-day Bollinger bands and 14-day RSI
nvidia.get_historical_data(period="daily")

nvidia.technicals.get_bollinger_bands(window=20, num_std_dev=2)

nvidia.technicals.get_relative_strength_index(window=14)
```
{% endcapture %}
  {%- capture hp_code_ratios %}
```python
from financetoolkit import Toolkit

companies = Toolkit(
    ["NVDA", "AMD", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-12-31",
    end_date="2025-12-31",
)

# Every profitability ratio of each company
companies.ratios.collect_profitability_ratios()

# Every liquidity ratio, such as the current ratio
companies.ratios.collect_liquidity_ratios()
```
{% endcapture %}
  {%- capture hp_code_models %}
```python
from financetoolkit import Toolkit

companies = Toolkit(
    ["NVDA", "AMD", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-12-31",
    end_date="2025-12-31",
)

# The five components that multiply into the return on equity
companies.models.get_dupont_analysis(method="extended")

# The Altman Z-score, a measure of the risk of bankruptcy
companies.models.get_altman_z_score()

# The weighted average cost of capital
companies.models.get_weighted_average_cost_of_capital()
```
{% endcapture %}
  {%- capture hp_code_risk %}
```python
from financetoolkit import Toolkit

companies = Toolkit(
    ["NVDA", "AMD", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-12-31",
    end_date="2025-12-31",
)

# The deepest fall within each year
companies.risk.get_maximum_drawdown(
    period="yearly", within_period=True)

# The daily volatility, exponentially weighted
companies.risk.get_ewma_volatility(lambda_=0.94)

large_companies = Toolkit(
    ["AAPL", "AMGN", "AMZN", "AXP", "BA", "CAT", "CRM", "CSCO",
     "CVX", "DIS", "GS", "HD", "HON", "IBM", "JNJ", "JPM", "KO",
     "MCD", "MMM", "MRK", "MSFT", "NKE", "NVDA", "PG", "SHW",
     "TRV", "UNH", "V", "VZ", "WMT", "AMD", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-12-31",
    end_date="2025-12-31",
)

# The skewness and kurtosis of the daily returns of each company
large_companies.risk.get_skewness()

large_companies.risk.get_kurtosis()
```
{% endcapture %}
  {%- capture hp_code_performance %}
```python
from financetoolkit import Toolkit

companies = Toolkit(
    ["NVDA", "AMD", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-12-31",
    end_date="2025-12-31",
)

# The annualized Sharpe ratio of each year
companies.performance.get_sharpe_ratio(
    period="yearly", annualize=True)

# The return of each month
companies.performance.get_calendar_returns()

# How much of the S&P 500's gains and losses each company captured
companies.performance.get_capture_ratios(period="yearly")
```
{% endcapture %}
  {%- capture hp_code_options %}
```python
from financetoolkit import Toolkit

companies = Toolkit(
    ["NVDA", "AMD", "INTC", "AVGO", "MU"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
)

# The delta, gamma and vega of calls up to 30 days to expiration,
# for strike prices up to 25% from the share price
companies.options.get_delta(
    strike_price_range=0.25, strike_step_size=5,
    expiration_time_range=30)

companies.options.get_gamma(
    strike_price_range=0.25, strike_step_size=5,
    expiration_time_range=30)

companies.options.get_vega(
    strike_price_range=0.25, strike_step_size=5,
    expiration_time_range=30)

# The implied volatility of the calls that expire on 15 January 2027
companies.options.get_implied_volatility(expiration_date="2027-01-15")

# The volatility of the daily returns over the past year, annualized
returns = companies.get_historical_data(period="daily")["Return"]
returns.tail(252).std() * 252 ** 0.5
```
{% endcapture %}
  {%- capture hp_code_economics %}
```python
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2018-01-01",
    end_date="2025-12-31",
)

# The daily U.S. Treasury par yield curve
treasury_rates = fixedincome.get_treasury_rates()

# The curve on the last trading day of each year
treasury_rates.groupby(treasury_rates.index.year).last()

# The gap between the 10-year and the 2-year yield
treasury_rates["10 Year"] - treasury_rates["2 Year"]

economics = Economics(
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2018-01-01",
    end_date="2025-12-31",
)

# The policy rate of each central bank at the end of each month
economics.get_central_bank_policy_rate(period="monthly")
```
{% endcapture %}
  {%- capture hp_code_econometrics %}
```python
import pandas as pd

from financetoolkit import Econometrics, Toolkit

tickers = ["NVDA", "AMD", "INTC", "AVGO", "MU"]

companies = Toolkit(
    tickers,
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-12-31",
    end_date="2025-12-31",
)

# The US 10-year real yield and inflation expectations each month
real_yield = companies.economics.get_real_yield_curve(
    "United States", period="monthly")
inflation_expectations = (
    companies.economics.get_breakeven_inflation_expectations(
        "United States", period="monthly"))

# The monthly returns next to the monthly change in both
data = companies.get_historical_data(period="monthly")["Return"]
data = data[tickers]
data["Real Yield"] = real_yield[("United States", "10Y")].diff()
data["Inflation Expectations"] = (
    inflation_expectations[("United States", "10Y")].diff())

econometrics = Econometrics(data=data, changes=None)

# Regress each company's return on both changes
pd.concat({
    ticker: econometrics.get_ols(
        dependent_ticker=ticker,
        independent_tickers=["Real Yield", "Inflation Expectations"])
    for ticker in tickers
})

# The beta to the S&P 500 of each month, with the Kalman filter
companies.econometrics.get_time_varying_beta(period="monthly")

nvidia = Toolkit(
    ["NVDA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-12-31",
    end_date="2025-12-31",
)

# A calm and a volatile regime of Nvidia's daily returns, and the
# probability of each day being in either
nvidia.econometrics.get_markov_regime_switching()

nvidia.econometrics.get_markov_regime_switching(probabilities=True)
```
{% endcapture %}
  {%- capture hp_code_etf %}
```python
from financetoolkit import Toolkit

funds = Toolkit(
    ["SMH", "SOXX", "CHPS", "DRAM"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
)

# The share of each fund invested in each country
funds.etf.get_country_weightings()

semiconductor_funds = Toolkit(
    ["SOXX", "XSD", "PSI", "SMH", "SMHC", "KCHP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
)

# How much every pair of funds holds of the same companies
semiconductor_funds.etf.get_overlap()

smh = Toolkit(["SMH"], api_key="FINANCIAL_MODELING_PREP_KEY")

# The holdings of SMH, the largest first
smh.etf.get_holdings()
```
{% endcapture %}
  {%- capture hp_code_optimization %}
```python
from financetoolkit import Toolkit

assets = Toolkit(
    ["SMH", "XLV", "XLE", "TLT", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# The efficient frontier, with at most 40% in one asset
assets.portfolio.get_efficient_frontier(
    points=25, maximum_weight=0.4)

# The portfolio with the highest Sharpe ratio
assets.portfolio.get_maximum_sharpe_weights(
    maximum_weight=0.4)

# The portfolio with the lowest volatility
assets.portfolio.get_minimum_variance_weights(
    maximum_weight=0.4)

# The portfolio in which every asset carries the same share of the risk
assets.portfolio.get_risk_parity_weights()

# Risk parity within clusters of assets that move together
assets.portfolio.get_hierarchical_risk_parity_weights()

# The portfolio least correlated with its own assets
assets.portfolio.get_maximum_diversification_weights(
    maximum_weight=0.4)

# The portfolio with the most gains for each unit of losses
assets.portfolio.get_maximum_omega_weights(maximum_weight=0.4)

# The maximum Sharpe ratio portfolio averaged over resampled returns
assets.portfolio.get_resampled_efficient_weights(
    maximum_weight=0.4)

# The portfolio with the highest expected growth (the Kelly criterion)
assets.portfolio.get_growth_optimal_weights(maximum_weight=0.4)

# Each method rebalanced every month on the year before,
# against equal weights and the S&P 500: the daily returns
assets.portfolio.get_optimization_backtest(
    maximum_weight=0.4, output="returns")
```
{% endcapture %}
  {%- capture hp_code_portfolio %}
```python
from financetoolkit import Portfolio, Toolkit

assets = Toolkit(
    ["SMH", "XLV", "XLE", "TLT", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# The weights in which every asset carries the same share of the risk
risk_parity = assets.portfolio.get_risk_parity_weights()

portfolio = Portfolio(
    weights=risk_parity,
    start_date="2021-01-01",
    rebalancing="yearly",
    api_key="FINANCIAL_MODELING_PREP_KEY",
)

# Each position's return against the benchmark, up to today
portfolio.get_portfolio_overview()

# What each position added to the return in each year
portfolio.get_return_contributions(period="yearly")

# The weight of each position on each day, and more
portfolio.get_positions_overview()
```
{% endcapture %}
  <div class="hp-show" data-tabs aria-label="Finance Toolkit examples, one per module">
    <div class="hp-show__tabs" role="tablist" aria-label="Modules">
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="discovery"><span class="hp-show__name">Discovery</span><span class="hp-show__desc">Screens, sectors and valuations</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab is-active" aria-selected="true" data-tab="historical"><span class="hp-show__name">Prices</span><span class="hp-show__desc">Prices, returns and indicators</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="ratios"><span class="hp-show__name">Ratios</span><span class="hp-show__desc">Ratios from the financial statements</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="models"><span class="hp-show__name">Models</span><span class="hp-show__desc">DuPont, valuation and distress</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="risk"><span class="hp-show__name">Risk</span><span class="hp-show__desc">Drawdowns, VaR and volatility</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="performance"><span class="hp-show__name">Performance</span><span class="hp-show__desc">Sharpe ratios, returns and capture</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="options"><span class="hp-show__name">Options</span><span class="hp-show__desc">Pricing, Greeks and live chains</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="economics"><span class="hp-show__name">Rates</span><span class="hp-show__desc">Yield curves and central bank rates</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="econometrics"><span class="hp-show__name">Econometrics</span><span class="hp-show__desc">Regressions, betas and regimes</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="etf"><span class="hp-show__name">ETFs</span><span class="hp-show__desc">Holdings, countries and overlap</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="optimization"><span class="hp-show__name">Optimization</span><span class="hp-show__desc">Efficient frontier and optimal weights</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="portfolio"><span class="hp-show__name">Attribution</span><span class="hp-show__desc">Each position against the benchmark</span><span class="hp-show__bar" aria-hidden="true"></span></button>
    </div>
    <div class="hp-show__stage">
    <div class="hp-show__panel" role="tabpanel" data-show="discovery" hidden>
      {% include ft-chart.html id="home-discovery" src="/assets/data/home-charts.json" label="Market cap of US semiconductor companies worth more than $100 billion, the P/E ratio of each sector and the return of five sectors this year" code=hp_code_discovery mcp="Which semiconductor companies on NASDAQ are worth more than 100 billion dollars, what is the P/E ratio of each sector on NASDAQ, and how much has each sector returned since 1 January 2026?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="historical">
      {% include ft-chart.html id="home-historical" src="/assets/data/home-charts.json" label="Cumulative returns and 14-week RSI of Nvidia, AMD, Intel and the S&P 500, and Nvidia's daily price with Bollinger bands" code=hp_code_historical mcp="What were the weekly cumulative returns and the 14-week RSI of Nvidia, AMD, Intel and the S&P 500 from 2018 to 2025, and Nvidia's 20-day Bollinger bands and 14-day RSI in 2025?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="ratios" hidden>
      {% include ft-chart.html id="home-ratios" src="/assets/data/home-charts.json" label="Profitability ratios of Nvidia, its margins against AMD's and the current ratio of Nvidia, AMD and Intel" code=hp_code_ratios mcp="How did the gross, operating and net profit margins and the return on invested capital of Nvidia and AMD, and the current ratio of Nvidia, AMD and Intel, change each fiscal year from 2018 to 2024?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="models" hidden>
      {% include ft-chart.html id="home-models" src="/assets/data/home-charts.json" label="Extended DuPont Analysis, Altman Z-score and WACC of Nvidia, AMD and Intel" code=hp_code_models mcp="Break the return on equity of Nvidia, AMD and Intel into the five components of the Extended DuPont Analysis, and give the Altman Z-score and the weighted average cost of capital of Nvidia, AMD and Intel for each fiscal year from 2018 to 2024." %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="risk" hidden>
      {% include ft-chart.html id="home-risk" src="/assets/data/home-charts.json" label="Maximum drawdown in each year and EWMA volatility of Nvidia, AMD, Intel and the S&P 500, and the skewness and kurtosis of 32 large US companies" code=hp_code_risk mcp="What were the deepest drawdown within each year and the EWMA volatility each week of Nvidia, AMD, Intel and the S&P 500 from 2018 to 2025, and the skewness and kurtosis of the daily returns over those years of those three, the S&P 500 and AAPL, AMGN, AMZN, AXP, BA, CAT, CRM, CSCO, CVX, DIS, GS, HD, HON, IBM, JNJ, JPM, KO, MCD, MMM, MRK, MSFT, NKE, PG, SHW, TRV, UNH, V, VZ and WMT?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="performance" hidden>
      {% include ft-chart.html id="home-performance" src="/assets/data/home-charts.json" label="Sharpe ratio of Nvidia, AMD and Intel in each year, Nvidia's monthly returns and its capture ratios" code=hp_code_performance mcp="What were the annualized Sharpe ratio of Nvidia, AMD and Intel in each year from 2018 to 2025, Nvidia's return in each month, and its upside and downside capture ratios against the S&P 500 in each year?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="options" hidden>
      {% include ft-chart.html id="home-options" src="/assets/data/home-charts.json" label="Delta, gamma and vega of Nvidia call options by strike price, the implied volatility of an at-the-money call on five semiconductor companies against their realized volatility, and Nvidia's volatility smile" code=hp_code_options mcp="What are the delta, gamma and vega of Nvidia call options that expire in 30 days, for strike prices up to 25 percent from the share price, how does the implied volatility of the at-the-money calls of Nvidia, AMD, Intel, Broadcom and Micron that expire on 15 January 2027 compare with the volatility of their daily returns over the past year, and what is the implied volatility of every Nvidia call with that expiration?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="economics" hidden>
      {% include ft-chart.html id="home-economics" src="/assets/data/home-charts.json" label="U.S. Treasury yield curve at each year end, the policy rates of four central banks and the 10-year minus 2-year Treasury yield" code=hp_code_economics mcp="What did the U.S. Treasury yield curve look like on the last trading day of each year from 2018 to 2025, what were the policy rates of the United States, the Euro Area, the United Kingdom and Japan each month, and the gap between the 10-year and 2-year Treasury yield?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="econometrics" hidden>
      {% include ft-chart.html id="home-econometrics" src="/assets/data/home-charts.json" label="Coefficients of the real yield for five semiconductor companies with 95% confidence intervals, their time-varying beta, and Nvidia's volatile regime" code=hp_code_econometrics mcp="How did the beta of Nvidia, AMD, Intel, Broadcom and Micron to the S&P 500 change each month from 2020 to 2025, estimated with the Kalman filter, and what is the probability of each day of Nvidia's returns from 2018 to 2025 being in a calm or a volatile regime?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="etf" hidden>
      {% include ft-chart.html id="home-etf" src="/assets/data/home-charts.json" label="Country weights of four semiconductor funds, the overlap of six and the largest holdings of SMH" code=hp_code_etf mcp="In which countries do the semiconductor funds SMH, SOXX, CHPS and DRAM invest, how much do SOXX, XSD, PSI, SMH, SMHC and KCHP hold of the same companies, and what are the ten largest holdings of SMH?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="optimization" hidden>
      {% include ft-chart.html id="home-optimization" src="/assets/data/home-charts.json" label="Efficient frontier, the weights of eight portfolios and a backtest of three against equal weights and the S&P 500" code=hp_code_optimization mcp="Build the efficient frontier of SMH, XLV, XLE, TLT and GLD from 2021 to 2025 with at most 40 percent in one asset, compare the weights of the maximum Sharpe ratio, minimum variance, risk parity, hierarchical risk parity, maximum diversification, maximum Omega ratio, resampled efficient and growth optimal portfolios, and backtest them with monthly rebalancing." %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="portfolio" hidden>
      {% include ft-chart.html id="home-portfolio" src="/assets/data/home-charts.json" label="Return of each position of the risk parity portfolio against the benchmark, what each added in each year and the weights over time" code=hp_code_portfolio mcp="Invest 10.1 percent in SMH, 23.6 percent in XLV, 14.8 percent in XLE, 27.5 percent in TLT and 24.0 percent in GLD at the start of 2021, rebalance every year, and compare the return of each position with the S&P 500 up to today, with what each position added in each year and its weight each week." %}
    </div>
    </div>
  </div>
</section>

<section data-reveal class="hp-section hp-writing">
  <div class="hp-writing__head">
    <div>
      <p class="hp-kicker">Writing</p>
      <h2 class="hp-h2">Latest insights</h2>
    </div>
    <a href="/insights" class="hp-link">All insights <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
  </div>
  <div class="hp-list">
    {%- for article in latest_articles limit: 3 %}
    <a class="hp-list__item" href="{{ article.url | relative_url }}">
      <span class="hp-list__date">{{ article.date | date: "%b %Y" }}</span>
      <span class="hp-list__title">{{ article.title }}</span>
      <i class="fas fa-arrow-right" aria-hidden="true"></i>
    </a>
    {%- endfor %}
  </div>
</section>

<section data-reveal class="hp-quote">
  <blockquote>“Jeroen was at the intersection of finance, programming and open source, which is a combination that is very hard to find.”</blockquote>
  <div class="hp-quote__who">
    <img src="/assets/images/testimonials/DidierLopes.webp" alt="Didier Lopes" loading="lazy">
    <div><strong>Didier Lopes</strong><span>CEO at OpenBB</span></div>
  </div>
  <a href="/resume" class="hp-link">Read more testimonials <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
</section>

<section data-reveal class="hp-cta">
  <h2 class="hp-h2">Let's talk</h2>
  <p>A question about the projects, an idea for a collaboration or a talk? I'm always happy to hear from you.</p>
  <div class="hp-actions hp-actions--center">
    <a href="/contact" class="hp-btn hp-btn--primary">Get in touch</a>
    <a href="https://www.linkedin.com/in/boumajeroen/" class="hp-btn hp-btn--ghost" target="_blank"><i class="fab fa-linkedin" aria-hidden="true"></i> LinkedIn</a>
  </div>
</section>

</div>

<script>
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // fade sections in as they scroll into view
  var sections = document.querySelectorAll('[data-reveal]');
  if (!reduce && 'IntersectionObserver' in window) {
    document.documentElement.classList.add('hp-js');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    sections.forEach(function (s) { io.observe(s); });
  }

  // count the spotlight numbers up once they are visible
  function countUp(el) {
    var text = el.textContent, target = parseInt(text.replace(/[^0-9]/g, ''), 10);
    if (!target || reduce) return;
    var start = null;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / 1400, 1), v = Math.round(target * (1 - Math.pow(1 - p, 3)));
      el.textContent = v.toLocaleString('en-US') + (p === 1 ? '+' : '');
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var counters = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { countUp(e.target); co.unobserve(e.target); } });
    }, { threshold: 0.6 });
    counters.forEach(function (c) { co.observe(c); });
  }
})();

(function () {
  // Finance Toolkit modules: click one to see its chart. On tablets and wider
  // they also take turns once the block is in view, every six seconds, with a
  // bar under the active module filling up to the next; hovering, tapping or
  // clicking the block stops that and keeps the chart in front.
  var box = document.querySelector('[data-tabs]');
  if (!box) return;
  var tabs = [].slice.call(box.querySelectorAll('[data-tab]'));
  var strip = box.querySelector('.hp-show__tabs');
  var STEP = 6000, timer = null;
  function show(key) {
    tabs.forEach(function (t) {
      var on = t.getAttribute('data-tab') === key;
      t.classList.toggle('is-active', on);
      t.setAttribute('aria-selected', on);
      // restart the bar on the new module
      if (on) { t.classList.remove('is-active'); void t.offsetWidth; t.classList.add('is-active'); }
      // on phones the modules are one row that scrolls: bring the active one in
      if (on && strip.scrollWidth > strip.clientWidth) {
        strip.scrollTo({ left: t.offsetLeft - (strip.clientWidth - t.offsetWidth) / 2, behavior: 'smooth' });
      }
    });
    box.querySelectorAll('[data-show]').forEach(function (p) { p.hidden = p.getAttribute('data-show') !== key; });
  }
  function stop() { clearInterval(timer); timer = null; box.classList.remove('is-rotating'); }
  tabs.forEach(function (t) { t.addEventListener('click', function () { stop(); show(t.getAttribute('data-tab')); }); });
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce && window.matchMedia('(min-width: 761px)').matches && 'IntersectionObserver' in window) {
    var started = false;
    var seen = new IntersectionObserver(function (entries) {
      if (started || !entries[0].isIntersecting) return;
      started = true;
      seen.disconnect();
      var i = tabs.findIndex(function (t) { return t.classList.contains('is-active'); });
      box.classList.add('is-rotating');
      show(tabs[i].getAttribute('data-tab'));
      timer = setInterval(function () { i = (i + 1) % tabs.length; show(tabs[i].getAttribute('data-tab')); }, STEP);
    }, { threshold: 0.5 });
    seen.observe(box);
    ['mouseenter', 'touchstart', 'focusin'].forEach(function (ev) { box.addEventListener(ev, function () { started = true; seen.disconnect(); stop(); }, { passive: true }); });
  }
})();

</script>
{% include ft-charts-script.html %}

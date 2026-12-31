---
title: "Historical, Parametric and Monte Carlo VaR Tested"
seo_title: "Historical vs Parametric vs Monte Carlo VaR: Tested on the S&P 500"
date: 2037-09-15 15:00:00 +0200
last_modified_at: 2037-09-15
permalink: /articles/value-at-risk-methods
excerpt: "On the same year of S&P 500 returns, historical simulation put the one-day 99% Value at Risk at 3.1% and the parametric method at 2.7%. From 1990 to 2025 the parametric figure was breached more than twice as often as it promised."
description: "Historical, parametric and Monte Carlo Value at Risk compared on the S&P 500, 1990 to 2025: where the three methods agree, where they split, and what options change."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Every risk textbook teaches three ways to calculate Value at Risk. I ran all three on the same S&P 500 returns to see how far apart their answers are, and when the choice matters."
key_points:
  - "On the 250 trading days of 2025, the one-day 99% Value at Risk of the S&P 500 was 3.1% by historical simulation and 2.7% by the parametric method, which assumes a normal distribution."
  - "From 1990 to 2025 both methods were breached about as often as promised at 95%. At 99% historical simulation was breached 1.6 times as often as promised and the parametric method 2.3 times."
  - "Monte Carlo gave back the distribution it was fed. For a sold put, repricing the option in every scenario cut the breaches from 3.7 to 1.9 times the promised number, though the overlapping ten-day windows make these counts less certain."
cover:
  image: /assets/images/articles/value-at-risk-methods/cover.jpg
  alt: "Painting of a crowded roulette table under a green lamp, with players in dark suits leaning over the green cloth, a red roulette wheel on the right and a man in the foreground holding his head in his hand."
  credit: "At the Roulette Table in Monte Carlo, Edvard Munch, 1892, Munch Museum, Oslo, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Edvard_Munch_-_At_the_Roulette_Table_in_Monte_Carlo_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Edvard Munch"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Measured on the 250 trading days of 2025, the one-day 99% Value at Risk of the S&P 500 was 3.1% by historical simulation and 2.7% by the parametric method. Value at Risk is the loss a position should go beyond on only one day in a hundred. On the days beyond it the loss can be much larger. Both figures come from exactly the same returns, so the difference is the method alone.

Does it matter which of the three textbook methods you use? For a plain stock index it hardly does at 95% confidence, but it does at 99%. From 1990 to 2025 the parametric method, which assumes the familiar bell curve of the normal distribution, was breached more than twice as often at 99% as it promised. Historical simulation was breached about one and a half times as often. Monte Carlo simulation adds nothing of its own on an index, because it gives back whatever distribution it is fed. It earns its place with options. For a sold put the straight-line shortcut was breached almost four times as often as it should have been, and repricing the option in every scenario halved that.

This is in line with the textbook. Stock returns have more extreme days than the normal distribution allows for, and simulation is the method for positions that do not move in a straight line with the market. What the test adds is the size of those differences on real data, and how they compare with a choice risk managers make without much thought: how many days of history go into the estimate.

I use daily S&P 500 returns from 1990 to 2025, the DAX from 2001 as a check, and a one-month S&P 500 put priced at the VIX. A [separate test](/articles/value-at-risk-backtest) looks at how Value at Risk models held up in the crises of 2008 and 2020. Here the question is how the three methods differ from each other.

## Three Methods Read the Same Year Differently

Value at Risk became the industry's number in October 1994, when J.P. Morgan published RiskMetrics, its method and data for it, free for anyone to use.[^rm] In January 1996 the Basel Committee let banks set their market risk capital with their own models, at 99% over ten days.[^amend] Linsmeier and Pearson describe the three methods banks chose from.[^lp] Historical simulation takes the past returns as they were and reads off the loss below which the worst 1% fall. The parametric method, also called variance-covariance, assumes a normal distribution and needs only the average and the standard deviation of the returns. Monte Carlo simulation draws a large number of random returns from a distribution the risk manager picks and reads the loss off those draws.

On the same 250 days, the methods disagreed in both directions:

{% capture code_same_day %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-12-31", end_date="2025-12-31", benchmark_ticker=None)

# one value over the 250 daily returns of 2025, for a tail probability of 1% (99% confidence) and 5% (95%)
value_at_risk = {}
for alpha in [0.01, 0.05]:
    value_at_risk[alpha] = {
        "Historical simulation": toolkit.risk.get_value_at_risk(period="all", alpha=alpha, method="historic"),
        "Parametric (normal)": toolkit.risk.get_value_at_risk(period="all", alpha=alpha, method="gaussian"),
        "Monte Carlo (normal draws)": toolkit.risk.get_value_at_risk(period="all", alpha=alpha, method="monte_carlo", distribution="normal", simulations=100000, seed=0),
    }
```
{% endcapture %}
{% include ft-chart.html id="vrm-same-day" src="/assets/data/article-charts.json" label="One-day Value at Risk of the S&P 500 at 99 and 95 percent confidence from the 250 trading days of 2025, by historical simulation, the parametric method and Monte Carlo with normal draws" code=code_same_day mcp="What was the one-day historical, gaussian and Monte Carlo Value at Risk of the S&P 500 ^GSPC at a 0.01 tail probability over the daily returns from 2 January 2025 to 31 December 2025, with 100000 normal draws for the Monte Carlo?" %}

**At 99% historical simulation gave the larger loss, 3.1% against 2.7%, and at 95% the smaller, 1.6% against 1.9%.** The year had fat tails: more very bad days than a normal distribution with its volatility would produce, mostly in early April, when the United States announced sweeping new tariffs. It also had more quiet days, which pulled the 95% figure down. A normal distribution spreads the risk more evenly, so it overstates the ordinary bad day and understates the extreme one.

Monte Carlo with normal draws landed on the parametric answer, as it should. It made the same assumption and only reached it by sampling.

## The Methods Agree at 95% and Split at 99%

One year can be a coincidence. Over 36 years I set each estimate from the 250 trading days before each day and counted the breaches, the days on which the loss went beyond it. A correct 95% Value at Risk is breached on one day in 20, and a correct 99% one on one day in a hundred. The two methods came apart only in the far tail:

{% capture code_breaches %}
```python
# pip install financetoolkit
import pandas as pd
from scipy.stats import norm

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC", "^GDAXI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]

result = {}
for alpha in [0.05, 0.01]:
    historical = toolkit.risk.get_value_at_risk(period="daily", alpha=alpha, rolling=250, method="historic")
    for ticker, start in [("^GSPC", "1990-01-01"), ("^GDAXI", "2001-01-01")]:
        market = returns[ticker].dropna()
        # each estimate uses only the 250 days before the day it is tested on
        data = pd.DataFrame({
            "Return": market,
            "Historical simulation": historical[ticker].reindex(market.index).shift(1),
            "Parametric (normal)": (market.rolling(250).mean() + norm.ppf(alpha) * market.rolling(250).std()).shift(1),
        })
        data = data[data["Return"] != 0].loc[start:"2025-12-31"].dropna()  # unchanged closes are holidays
        breaches = data[["Historical simulation", "Parametric (normal)"]].apply(lambda var: data["Return"] < var)
        result[(ticker, 1 - alpha)] = breaches.mean() / alpha  # times the number promised
```
{% endcapture %}
{% include ft-chart.html id="vrm-breaches" src="/assets/data/article-charts.json" label="Breaches of a one-day historical and parametric Value at Risk at 95 and 99 percent confidence as a multiple of the number promised, S&P 500 1990 to 2025 and DAX 2001 to 2025" code=code_breaches mcp="Backtest the one-day gaussian Value at Risk of the S&P 500 ^GSPC at a 0.01 tail probability with a 250-day window from January 1989 to December 2025: how many breaches were there against the number expected?" %}

**At 95% both methods were breached about as often as they promised. At 99% historical simulation was breached 1.6 times as often and the parametric method 2.3 times.** The DAX shows the same pattern, so this is not something only the S&P 500 does. At 99% historical simulation gave the larger loss on about three days in four, on average about an eighth larger than the parametric figure. At 95% the two were equal on average.

That fits [fat tails](/articles/fat-tails-stock-returns): the normal distribution is a decent description of the ordinary bad day and a poor one of the rare one. Neither method kept its 99% promise, though. A window of one year adapts slowly when a crisis builds over weeks, which is a different problem from the shape of the distribution.

## Monte Carlo Gives Back What It Is Fed

For a single index, Monte Carlo is only as good as the distribution it draws from. Fitted to the same year, three distributions gave three answers:

{% capture code_monte_carlo %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-12-31", end_date="2025-12-31", benchmark_ticker=None)

# 100,000 one-day returns drawn from a distribution fitted to the 250 daily returns of 2025
by_distribution = {
    distribution: toolkit.risk.get_value_at_risk(period="all", alpha=0.01, method="monte_carlo", distribution=distribution, simulations=100000, seed=0)
    for distribution in ["normal", "studentt", "bootstrap"]
}
historical = toolkit.risk.get_value_at_risk(period="all", alpha=0.01, method="historic")

# the same normal draw repeated 200 times: the lowest and highest estimate for each number of draws
by_draws = {}
for simulations in [1000, 10000, 100000]:
    estimates = [
        toolkit.risk.get_value_at_risk(period="all", alpha=0.01, method="monte_carlo", distribution="normal", simulations=simulations, seed=seed).iloc[0, 0]
        for seed in range(200)
    ]
    by_draws[simulations] = (min(estimates), max(estimates))
```
{% endcapture %}
{% include ft-chart.html id="vrm-monte-carlo" src="/assets/data/article-charts.json" label="Monte Carlo one-day 99 percent Value at Risk of the S&P 500 from normal draws, Student t draws and resampled 2025 returns, and the lowest and highest of 200 estimates for 1,000, 10,000 and 100,000 draws" code=code_monte_carlo mcp="What is the one-day Monte Carlo Value at Risk of the S&P 500 ^GSPC at a 0.01 tail probability over the daily returns of 2025, with 100000 draws from a normal distribution, a Student t distribution and the resampled returns?" %}

**Normal draws gave 2.7%, the parametric answer. Draws from a Student t distribution, which has fatter tails, gave 3.1%, the historical answer.** Drawing at random from the year's own returns gave 3.5%. That last figure shows how thin the far tail of one year is. With 250 days, the worst day in a hundred falls around the third worst day of the year, so a small difference in how an estimate reads between those few days moves the answer by almost 0.4 percentage points.

The number of draws only decides how precise the answer is. With 1,000 normal draws, 200 repeated runs gave anything from 2.4% to 3.0%. With 100,000 draws they all fell between 2.65% and 2.72%. Next to that, a precise answer is not the same as a right one. On a plain index position, that leaves Monte Carlo as a slower way to reach the answer of whichever method chose its distribution.

## With Options, the Straight Line Fails

Options change this, because their value does not move in a straight line with the market. The parametric shortcut for an option, called delta-normal, treats it as a fixed amount of the index: its delta, the change in its price for a small move in the index. Hendricks already noted in 1996 that positions like these need simulation.[^hend] Monte Carlo with full revaluation prices the option again in every scenario.

I tested one sold one-month at-the-money put on the S&P 500, priced with Black-Scholes at the VIX, over ten trading days. On the last day of 2025 it had a delta of about minus a half, so the straight line says a fall of 10% costs half of that. In a large fall the sold put loses far more than its delta says:

{% capture code_option %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy.stats import norm

from financetoolkit import Toolkit
from financetoolkit.options import get_black_scholes, get_delta

toolkit = Toolkit(["^GSPC", "^VIX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="2025-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"]
bills = toolkit.get_treasury_data()["Close"]["13 Week"]

index = close["^GSPC"].dropna()
index = index[index.pct_change() != 0]  # unchanged closes are holidays
vix = close["^VIX"].reindex(index.index).ffill() / 100
rate = bills.reindex(index.index).ffill()
returns = index.pct_change()
volatility = returns.rolling(250).std()

horizon, start, end = 10, 21 / 252, 11 / 252  # ten trading days of a one-month put
rng = np.random.default_rng(0)
rows = []
for i in index.index.get_indexer(index.loc["1990-01-01":].index):
    if i + horizon >= len(index) or np.isnan(vix.iloc[i]) or np.isnan(volatility.iloc[i]):
        continue
    price, sigma, r = index.iloc[i], vix.iloc[i], rate.iloc[i]
    premium = get_black_scholes(price, price, r, sigma, start, put_option=True)
    delta = get_delta(price, price, start, r, sigma, put_option=True)
    ten_day = volatility.iloc[i] * np.sqrt(horizon)

    def loss(moves):  # the loss on the sold put, as a share of the index level
        return (get_black_scholes(price * (1 + moves), price, r, sigma, end, put_option=True) - premium) / price

    rows.append({
        "Delta-normal": norm.ppf(0.99) * abs(delta) * ten_day,
        "Monte Carlo, full revaluation": np.quantile(loss(rng.normal(0, ten_day, 10000)), 0.99),
        "Historical, full revaluation": np.quantile(loss(returns.iloc[i - 249:i + 1].values * np.sqrt(horizon)), 0.99),
        "Actual": (get_black_scholes(index.iloc[i + horizon], price, r, vix.iloc[i + horizon], end, put_option=True) - premium) / price,
    })

test = pd.DataFrame(rows)
breaches = test.drop(columns="Actual").apply(lambda var: test["Actual"] > var).mean() / 0.01  # times the number promised
```
{% endcapture %}
{% include ft-chart.html id="vrm-option" src="/assets/data/article-charts.json" label="Profit and loss of a sold one-month at-the-money S&P 500 put after ten trading days by the move in the index, full revaluation against the delta line, and breaches of its ten-day 99 percent Value at Risk by method, 1990 to 2025" code=code_option mcp="Price a 30-day put on the S&P 500 ^GSPC with a strike of 6845 on 31 December 2025 with Black-Scholes at a volatility of 0.1495 and a risk-free rate of 0.0355: what are its price and delta?" %}

**A 10% fall in ten days would have cost the seller about 8% of the index level, where the straight line said less than 5%.** As the index falls the put's delta grows, so every further point of decline costs more than the one before. From 1990 to 2025 the full-revaluation estimate was on average about one and a half times the delta-normal one. The delta-normal Value at Risk was breached 3.7 times as often as promised, Monte Carlo with full revaluation 1.9 times.

It is the repricing that does the work. Historical simulation with full revaluation, which prices the put again in each of the past year's returns, did best at 1.35 times. Monte Carlo still fell short for the same two reasons as before: normal draws miss the fat tail, and the VIX tends to jump when the market falls, which raises the value of the put further. Next to that, Monte Carlo can reprice any position under any distribution and with many risk factors at once, while history offers only the one path that happened.

## The Window Moves the Answer More Than the Method

The biggest trap in comparing methods is to forget the window. Every estimate up to this point used 250 trading days, roughly a year. Through 2008, when Lehman Brothers failed, and 2020, when the pandemic closed economies, the choice of window opened wider gaps than the choice of method:

{% capture code_window %}
```python
# pip install financetoolkit
import pandas as pd
from scipy.stats import norm

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]

# one-day 99% Value at Risk, set the day before
historical_250 = toolkit.risk.get_value_at_risk(period="daily", alpha=0.01, rolling=250, method="historic").iloc[:, 0].shift(1)
historical_1000 = toolkit.risk.get_value_at_risk(period="daily", alpha=0.01, rolling=1000, method="historic").iloc[:, 0].shift(1)
parametric_250 = (returns.rolling(250).mean() + norm.ppf(0.01) * returns.rolling(250).std()).shift(1)

data = pd.DataFrame({"Historical, 250 days": historical_250, "Parametric, 250 days": parametric_250, "Historical, 1,000 days": historical_1000})
data = data.loc["1990-01-01":"2025-12-31"].dropna()
data.index = data.index.to_timestamp()
weekly = -data.groupby(data.index.to_period("W-FRI")).tail(1)  # the last trading day of each week
```
{% endcapture %}
{% include ft-chart.html id="vrm-window" src="/assets/data/article-charts.json" label="One-day 99 percent Value at Risk of the S&P 500 by historical simulation over 250 and 1,000 days and the parametric method over 250 days, weekly, 1990 to 2025" code=code_window mcp="What was the rolling 250-day and 1000-day historical Value at Risk of the S&P 500 ^GSPC at a 0.01 tail probability at the end of each year from 1990 to 2025?" %}

**On an average day the two methods over the same year were 0.4 percentage points apart, while historical simulation over one year and over four years were 0.8 points apart.** A longer window holds more bad days, so it gave a higher and steadier estimate and was breached less often. The ranking of the methods did not change with it: with 1,000 days historical simulation was breached 1.5 times as often as promised and the parametric method 2.2 times. A comparison of methods that uses different windows for each is mostly a comparison of windows.

A second trap is to test at 95% and assume the result holds at 99%. At 95% the parametric method came close to its promise in both markets. A risk limit set at 99% gets no comfort from that.

A third is to trust a precise number. A Monte Carlo estimate from 100,000 draws can be stable to the second decimal and still be 0.4 points off the historical figure, because the error sits in the distribution, which more draws do not change. The 99% historical figure for 2025 rests on about three days.

## What This Means for a Risk Model

For a plain equity position the textbook ranking holds. At 95% the method hardly matters. At 99% the normal distribution understates the loss, by about an eighth on average for the S&P 500 from 1990 to 2025, and it was breached more than twice as often as it promised. Historical simulation did better, but it depends on what its window happens to hold, and that choice moved the answer more than the choice of method.

Monte Carlo is the tool for what the other two cannot do. For a book with options, full revaluation is what separates a usable estimate from one that was breached almost four times too often, and Monte Carlo is the way to reprice under conditions the past year did not contain. The figure I would watch is the gap between the historical and parametric estimates at 99% on the same window: when it widens, the window holds a fatter tail than the normal distribution allows, and a parametric limit is likely to understate the loss.

[^rm]: [J.P. Morgan and Reuters, RiskMetrics Technical Document, fourth edition, 1996](https://www.msci.com/documents/10199/5915b101-4206-4ba0-aee2-3449d5c7e95a){:target="_blank"}
[^amend]: [Basel Committee on Banking Supervision, Amendment to the capital accord to incorporate market risks, January 1996](https://www.bis.org/publ/bcbs24.htm){:target="_blank"}
[^lp]: [Thomas Linsmeier and Neil Pearson, Value at Risk, Financial Analysts Journal, 2000](https://doi.org/10.2469/faj.v56.n2.2343){:target="_blank"}
[^hend]: [Darryll Hendricks, Evaluation of Value-at-Risk Models Using Historical Data, Federal Reserve Bank of New York Economic Policy Review, April 1996](https://www.newyorkfed.org/medialibrary/media/research/epr/96v02n1/9604hend.pdf){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 from January 1985 and of the DAX from March 1996, and of the Cboe VIX from January 1990, all to December 2025, from FinancialModelingPrep, and the 13-week US Treasury bill rate over the same years. The indices are price indices, without dividends.

**How the series is built:** daily returns from the closes. The data repeat the last close on exchange holidays from the late 1990s, which gives a return of exactly zero. Those days stay in the rolling windows but are left out of the breach counts, and out of the option test altogether.

**What I did to it:** historical simulation is the 1% (or 5%) quantile of the past 250 returns, the parametric method their average minus 2.33 (or 1.64) standard deviations, each set from the returns before the day it is tested on. The S&P 500 test covers 8,988 trading days from 1990 to 2025, the DAX test 6,321 from 2001. The Monte Carlo estimates draw 100,000 returns from a normal or a Student t distribution fitted to the 250 returns of 2025, or from those returns themselves with replacement. The option test sells a 21-trading-day at-the-money put on each trading day from January 1990 to mid-December 2025 (9,052 positions), priced with Black-Scholes at the VIX and the bill rate without dividends, and prices it again ten trading days later at that day's index and VIX. The three ten-day Value at Risk estimates use the volatility of the past 250 days and keep the option's volatility at its starting VIX.

**Limits:** an index and a single put are not a trading book. The ten-day windows of the option test overlap, so its counts are less certain than the number of days suggests. The VIX is the implied volatility of a range of S&P 500 options, not of the one at-the-money put. None of the models captures the jump in implied volatility in a sell-off.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, with its [Value at Risk](/projects/financetoolkit/docs/risk/value-at-risk-var) function and its option pricing. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Matthew Pritsker, [Evaluating Value at Risk Methodologies: Accuracy versus Computational Time](https://doi.org/10.1023/A:1007978820465){:target="_blank"} (Journal of Financial Services Research, 1997), on delta and full-revaluation methods for option books. Darryll Hendricks, [Evaluation of Value-at-Risk Models Using Historical Data](https://www.newyorkfed.org/medialibrary/media/research/epr/96v02n1/9604hend.pdf){:target="_blank"} (FRBNY Economic Policy Review, 1996), the methods compared on 1,000 currency portfolios. Thomas Linsmeier and Neil Pearson, [Value at Risk](https://doi.org/10.2469/faj.v56.n2.2343){:target="_blank"} (Financial Analysts Journal, 2000), the three methods side by side.

{% include ft-charts-script.html %}

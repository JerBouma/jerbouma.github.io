---
title: "How Value at Risk Models Did in 2008 and 2020"
seo_title: "Value at Risk Backtest: How VaR Models Did in 2008 and 2020"
date: 2031-01-28 15:00:00 +0100
last_modified_at: 2028-03-16
permalink: /articles/value-at-risk-backtest
excerpt: "A 99% Value at Risk should be breached on about one day in a hundred. In the autumn of 2008 the usual one-year version for the S&P 500 was breached on 10 days where about one was expected, and none of the models I tested kept its promise."
description: "Value at Risk backtest on the S&P 500, 1990 to 2025: how a one-year model and the faster RiskMetrics model held up in 2008, 2020 and 2022, against the Basel traffic light."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Since 1996 banks have been tested on how often their Value at Risk is breached: at 99%, a bad day once in a hundred. I ran the same test on the S&P 500 through 2008, 2020 and 2022."
key_points:
  - "Every Value at Risk model I tested on the S&P 500 from 1990 to 2025 was breached more often than the one day in a hundred it promised, the best of them about one and a half times as often."
  - "A model built on the past year reacted too slowly to a crisis that built up over weeks: from September to December 2008 it was breached on 10 days where about one was expected."
  - "A model that weighs recent days most kept up in a crash, but its estimate shrank in calm spells, so the first fall after a quiet stretch caught it out, as in 2020. Taking the larger of the two each day stayed out of the Basel red zone."
cover:
  image: /assets/images/articles/value-at-risk-backtest/cover.jpg
  alt: "Painting of water pouring through a broken dike at night under a dark storm sky, with people in red standing on the bank to the left and houses on the dike to the right."
  credit: "The Breach of the Saint Anthony's Dike near Amsterdam, Jan Asselijn, 1651, Rijksmuseum, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Jan_Asselijn_-_De_doorbraak_van_de_Sint_Anthonisdijk_in_Amsterdam.jpg"
  position: "50% 70%"
  creator: "Jan Asselijn"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From September to December 2008, the months in which Lehman Brothers failed and credit markets froze, the S&P 500 fell by more than its 99% one-day Value at Risk on 10 days. Value at Risk is an estimate of the loss that should be exceeded on only one day in a hundred. This one was built in one of the most common ways, from the returns of the past year, and over those four months there should have been about one such day.

How did Value at Risk models hold up in a crisis? None of the four I tested kept its promise. A model built on the past year reacted too slowly to a crisis that dragged on, in 2008 and again in 2022, when the Federal Reserve raised rates to fight inflation. Models that give recent days the most weight, such as J.P. Morgan's RiskMetrics, adapted within days. In 2008 they were breached, meaning the loss went past the estimate, about half as often as that model. However, their estimate shrinks whenever markets calm down, so the first fall after a quiet spell catches them out, as it did in 2020.

The textbook view still holds here. Value at Risk is meant to describe the ordinary bad day, and it has long been known that stocks have more extreme days than the normal distribution, the familiar bell curve, allows for. What this test adds is how quickly a model notices that the ordinary has changed.

I use daily S&P 500 returns from 1990 to 2025, and the DAX, FTSE 100 and Nikkei 225 from 2001 as a check. The test counts how often the loss went beyond the estimate. It does not measure how large the loss was on those days, which is what a measure called Expected Shortfall is for.

## Value at Risk Promised One Bad Day in a Hundred

Value at Risk became the industry's number in October 1994, when J.P. Morgan published RiskMetrics, its method and data for estimating it, free for anyone to use.[^rm] A 99% one-day Value at Risk is the loss that a portfolio should exceed on only one day in a hundred, and a day with a larger loss is called a breach. In January 1996 the Basel Committee, which sets international rules for banks, let them use their own Value at Risk models to set the capital they hold against market losses.[^amend] It also told supervisors how to check them: count the breaches over the past 250 trading days, roughly a year.[^backtest] A correct model has two or three of them on average. Ten or more is the red zone, which the Committee said "almost certainly indicates a problem" with the model.

The breaches of a correct model are also spread out at random, not bunched together.

I tested four models on the S&P 500, each using only the returns before the day it is tested on. Two of them matter most here. Historical simulation simply takes the line below which the worst 1% of the past year's daily returns fall. RiskMetrics' EWMA (exponentially weighted moving average) model estimates volatility, the size of the daily swings, with most of the weight on the last few weeks, so it reacts quickly. The other two are a model that assumes the past year's returns follow a normal distribution, and GARCH, another model of volatility. All four were breached too often, and the crises show why:

{% capture code_models %}
```python
# pip install financetoolkit
import pandas as pd
from scipy.stats import norm

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]

# one-day 99% Value at Risk; the rolling estimates include their own day, so shift them by one
historical = toolkit.risk.get_value_at_risk(period="daily", alpha=0.01, rolling=250, method="historic").iloc[:, 0].shift(1)
garch = toolkit.risk.get_value_at_risk(period="daily", alpha=0.01, rolling=504, method="garch").iloc[:, 0].shift(1)
normal = (returns.rolling(250).mean() + norm.ppf(0.01) * returns.rolling(250).std()).shift(1)
# the EWMA volatility of a day already uses only the returns before it
ewma = norm.ppf(0.01) * toolkit.risk.get_ewma_volatility(lambda_=0.94).iloc[:, 0]

data = pd.DataFrame({"Return": returns, "Historical simulation": historical, "Normal, past year": normal, "RiskMetrics EWMA": ewma, "GARCH(1,1)": garch})
data = data[data["Return"] != 0].loc["1990-01-01":"2025-12-31"].dropna()  # unchanged closes are holidays

breaches = data.drop(columns="Return").apply(lambda var: data["Return"] < var)

times_expected = breaches.mean() / 0.01
crises = pd.DataFrame({
    "September to December 2008": breaches.loc["2008-09-01":"2008-12-31"].sum(),
    "Mid-February to April 2020": breaches.loc["2020-02-15":"2020-04-30"].sum(),
    "2022": breaches.loc["2022-01-01":"2022-12-31"].sum(),
})

# the same test with the Toolkit's own backtest (Kupiec and Christoffersen) for the whole history
backtest = toolkit.risk.get_var_backtest(method="historic", alpha=0.01, window=250, test="both")
```
{% endcapture %}
{% include ft-chart.html id="vbt-models" src="/assets/data/article-charts.json" label="Breaches of a one-day 99 percent Value at Risk of the S&P 500 for four models, as a multiple of the number expected from 1990 to 2025, and in three crises" code=code_models mcp="Backtest the one-day historical Value at Risk of the S&P 500 ^GSPC at a 0.01 tail probability with a 250-day window from January 1989 to December 2025: how many breaches were there against the number expected?" %}

**Over 36 years every model was breached more often than it promised: historical simulation about one and a half times as often, the other three about twice as often or more.** Part of that is [fat tails](/articles/fat-tails-stock-returns): stocks have more very bad days than the normal distribution expects, and three of the models use that distribution. Historical simulation takes its worst days from the data itself, which is why it did best over the whole period.

In the crises that order changed. In 2022, when the Federal Reserve raised rates faster than it had in four decades and the S&P 500 fell for most of the year, historical simulation was breached 10 times, where two or three were expected, and the EWMA model four times.

## The Past Year Was Too Slow in 2008

Historical simulation only moves when a new loss enters the worst 1% of its past year. After a calm year it takes an unusually large loss to do that, so the estimate stays low until such losses have already happened. The EWMA estimate moves with every day's return. In the weeks around Lehman's bankruptcy, one estimate kept up with the market and the other fell behind:

{% capture code_crisis %}
```python
# pip install financetoolkit
import pandas as pd
from scipy.stats import norm

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]

# historical simulation over the past 250 days, set the day before; RiskMetrics EWMA with a decay factor of 0.94
historical = toolkit.risk.get_value_at_risk(period="daily", alpha=0.01, rolling=250, method="historic").iloc[:, 0].shift(1)
ewma = norm.ppf(0.01) * toolkit.risk.get_ewma_volatility(lambda_=0.94).iloc[:, 0]

data = pd.DataFrame({"Daily return": returns, "Historical simulation": historical, "RiskMetrics EWMA": ewma})
data = data[data["Daily return"] != 0]

crisis_2008 = data.loc["2008-07-01":"2009-06-30"]
crisis_2020 = data.loc["2020-01-02":"2020-06-30"]
```
{% endcapture %}
{% include ft-chart.html id="vbt-crisis" src="/assets/data/article-charts.json" label="S&P 500 daily returns with the one-day 99 percent Value at Risk of historical simulation and RiskMetrics EWMA, July 2008 to June 2009 and January to June 2020" code=code_crisis mcp="What was the rolling 250-day historical Value at Risk of the S&P 500 ^GSPC at a 0.01 tail probability at the end of each month from July 2008 to June 2009?" %}

**From September to December 2008 historical simulation was breached on 10 days, the EWMA model on five.** Just before Lehman filed, the two were close, both putting the worst day in a hundred at a loss of 3% to 4%. By the end of September the EWMA estimate had doubled, while historical simulation moved only after each new record loss. The breaches of historical simulation also came in bunches: one breach made another the next day far more likely, which should not happen with a correct model.

The faster model is not the one banks were allowed to use for capital, though. The Basel rules of 1996 asked for at least a year of data and limited how much weight recent days could get, while the EWMA estimate leans mostly on the last few weeks. Regulatory Value at Risk was slow by design, so that capital would not swing with every week of the market.

## The Fast Models Were Caught Out by the Calm

The EWMA model's speed works in both directions. After a quiet stretch its estimate shrinks to match, so a sudden fall finds it at its lowest. On 21 February 2020, two days after a record close and just before the virus reached Italy and markets started to fall, it put the worst day in a hundred at a loss of only 1.6%. Historical simulation said 2.5%, because its year still held the falls of August 2019, when the trade war between the US and China escalated.

**Over 2020 as a whole the EWMA model was breached 12 times and historical simulation eight.** Half of the EWMA model's breaches came in the crash of February and March. The others came in the quiet of late January and in the swings of June, September and October, after its estimate had come down. Supervisors would have seen each model fail at a different moment:

{% capture code_basel %}
```python
# pip install financetoolkit
import pandas as pd
from scipy.stats import norm

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]

historical = toolkit.risk.get_value_at_risk(period="daily", alpha=0.01, rolling=250, method="historic").iloc[:, 0].shift(1)
ewma = norm.ppf(0.01) * toolkit.risk.get_ewma_volatility(lambda_=0.94).iloc[:, 0]

data = pd.DataFrame({"Return": returns, "Historical simulation": historical, "RiskMetrics EWMA": ewma})
data = data[data["Return"] != 0].loc["1990-01-01":"2025-12-31"].dropna()

# the Basel traffic light: breaches in the past 250 trading days, 10 or more is the red zone
data["Larger of the two"] = data[["Historical simulation", "RiskMetrics EWMA"]].min(axis=1)
breaches = data[["Historical simulation", "RiskMetrics EWMA", "Larger of the two"]].apply(lambda var: data["Return"] < var)
past_250_days = breaches.rolling(250).sum().dropna()
share_in_red_zone = (past_250_days >= 10).mean()
```
{% endcapture %}
{% include ft-chart.html id="vbt-basel" src="/assets/data/article-charts.json" label="Breaches of a one-day 99 percent Value at Risk of the S&P 500 in the past 250 trading days, historical simulation, RiskMetrics EWMA and the larger of the two, 1990 to 2025, with the Basel red zone at 10" code=code_basel mcp="Backtest the one-day historical Value at Risk of the S&P 500 ^GSPC at a 0.01 tail probability with a 250-day window from January 2007 to December 2009: how many breaches were there against the number expected?" %}

**Each model ended up in the red zone when the market changed faster than its memory.** Historical simulation was there for most of the time from late 2007 to the summer of 2009, and again from the summer of 2022 into 2023. The EWMA model's longest stay started with the crash of February 2020 and lasted, with a short break, into 2021, because the market kept swinging while its estimate kept falling back. A one-year memory misses a crisis that builds over weeks, and a memory of a few weeks misses the first fall after a quiet year.

## The DAX, FTSE 100 and Nikkei 225 Tell the Same Story

The S&P 500 might be a special case. In Frankfurt, London and Tokyo the same two models went wrong in much the same way from 2001 to 2025:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
from scipy.stats import norm

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC", "^GDAXI", "^FTSE", "^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
historical = toolkit.risk.get_value_at_risk(period="daily", alpha=0.01, rolling=250, method="historic")
ewma = toolkit.risk.get_ewma_volatility(lambda_=0.94)

result = {}
for ticker in returns.columns:
    market = returns[ticker].dropna()
    market = market[market != 0]  # unchanged closes are holidays
    data = pd.DataFrame({
        "Return": market,
        "Historical simulation": historical[ticker].reindex(market.index).shift(1),
        "RiskMetrics EWMA": norm.ppf(0.01) * ewma[ticker].reindex(market.index),
    }).loc["2001-01-01":"2025-12-31"].dropna()
    breaches = data[["Historical simulation", "RiskMetrics EWMA"]].apply(lambda var: data["Return"] < var)
    result[ticker] = {
        "2008": breaches.loc["2008"].sum(),
        "2020": breaches.loc["2020"].sum(),
        "Times expected, 2001-2025": breaches.mean() / 0.01,
    }
```
{% endcapture %}
{% include ft-chart.html id="vbt-markets" src="/assets/data/article-charts.json" label="Breaches of a one-day 99 percent Value at Risk of the S&P 500, DAX, FTSE 100 and Nikkei 225 in 2008 and 2020, historical simulation and RiskMetrics EWMA" code=code_markets mcp="Backtest the one-day historical Value at Risk of ^GSPC, ^GDAXI, ^FTSE and ^N225 at a 0.01 tail probability with a 250-day window from January 2007 to December 2009: how many breaches did each have against the number expected?" %}

**In all four markets both models were breached at least twice as often as they should have been, in 2008 and again in 2020.** In 2008 historical simulation did worse in most of them, and in 2020 neither model was better across the four, so the S&P 500 was no exception.

## Passing the Count Is Not Enough

**The count says nothing about the size of the loss.** On the days a model was breached, the S&P 500 lost on average about 1.4 times its Value at Risk, for every model. That is why the Basel Committee's later market risk rules replaced Value at Risk with Expected Shortfall, the average loss on the days beyond the threshold.[^frtb]

A count over a whole period also hides when the breaches came. Historical simulation came closest to 1% over 36 years, but most of its extra breaches came in a few crises, which is exactly when a risk limit matters most.

The test also looks only one day ahead, while capital was set for ten days. The 1996 rules let banks scale the one-day figure up to ten days, which assumes that one day's return says nothing about the next. In a crisis bad days come in runs, as the article on [volatility clustering](/articles/volatility-clustering-garch) showed, so a ten-day loss can be much larger than the scaled number. After 2008 the Basel Committee added a stressed Value at Risk, based on a year of large losses, because the trading losses of the crisis had been far larger than the capital set aside for them.[^stressed]

## What This Means for a Risk Limit

Value at Risk does what the textbook says for the ordinary bad day: at 95%, even a model based on the normal distribution was breached about as often as it should be, as the [fat tails test](/articles/fat-tails-stock-returns) showed. At 99% no model passed, and each went wrong in its own way. A one-year window adapts too slowly to a crisis that builds, and a model with a short memory is at its lowest when a quiet market turns.

For a risk limit I would not rely on one Value at Risk alone. The larger of the historical and EWMA estimates on each day was breached only slightly more often than it should have been from 1990 to 2025, and it never reached the red zone. The price was a somewhat higher estimate, on an average day a little above that of historical simulation. Next to that, a Value at Risk calculated on a known bad year and a measure of the loss beyond the threshold cover what the count leaves out. The number to watch is the count of breaches over the past 250 days, together with how close together they come: three breaches in a week say more about a model than three in a year.

[^rm]: [J.P. Morgan and Reuters, RiskMetrics Technical Document, fourth edition, 1996](https://www.msci.com/documents/10199/5915b101-4206-4ba0-aee2-3449d5c7e95a){:target="_blank"}
[^amend]: [Basel Committee on Banking Supervision, Amendment to the capital accord to incorporate market risks, January 1996](https://www.bis.org/publ/bcbs24.htm){:target="_blank"}
[^backtest]: [Basel Committee on Banking Supervision, Supervisory framework for the use of 'backtesting' in conjunction with the internal models approach to market risk capital requirements, January 1996](https://www.bis.org/publ/bcbs22.htm){:target="_blank"}
[^frtb]: [Basel Committee on Banking Supervision, Minimum capital requirements for market risk, January 2019](https://www.bis.org/bcbs/publ/d457.htm){:target="_blank"}
[^stressed]: [Basel Committee on Banking Supervision, Revisions to the Basel II market risk framework, July 2009](https://www.bis.org/publ/bcbs158.htm){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 from January 1985 to December 2025, and of the DAX (from March 1996), FTSE 100 (from February 1996) and Nikkei 225 (from March 2000) to December 2025, from FinancialModelingPrep. These are price indices, without dividends.

**How the series is built:** daily returns from the closes. The data repeat the last close on exchange holidays from the late 1990s, which gives a return of exactly zero. I leave those days out of the test, so they never count as a day without a breach, but the rolling estimates run over the full series, holidays included.

**What I did to it:** four one-day 99% Value at Risk models, each set from the returns before the day it is tested on. Historical simulation is the 1% quantile of the past 250 returns. The normal model is the average minus 2.33 standard deviations, over the same 250 days. RiskMetrics EWMA is 2.33 times an exponentially weighted volatility with a decay factor of 0.94 and a mean of zero. GARCH(1,1) has normal shocks, is fitted on the past 504 days and refitted every 21 days. A breach is a day on which the return fell below the estimate. The S&P 500 test runs from January 1990 to December 2025 (8,988 days), the four-market test from January 2001. The Basel count is the number of breaches in the past 250 trading days, with the zones of the 1996 framework.

**Limits:** an index is not a trading book. Banks hold options, bonds and currencies, rebalance daily and test against their actual or hypothetical profit and loss, so their results differ from these. The test is one day at 99%, while the 1996 rules set capital on ten days. Three of the models use a normal distribution. A Student t distribution would fatten their tails and lower the counts, which I did not test here.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, with its [Value at Risk](/projects/financetoolkit/docs/risk/value-at-risk-var), [VaR backtest](/projects/financetoolkit/docs/risk/value-at-risk-backtest) and [EWMA volatility](/projects/financetoolkit/docs/risk/ewma-volatility) functions. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Paul Kupiec, [Techniques for Verifying the Accuracy of Risk Measurement Models](https://doi.org/10.3905/jod.1995.407942){:target="_blank"} (Journal of Derivatives, 1995), the test of the number of breaches. Peter Christoffersen, [Evaluating Interval Forecasts](https://doi.org/10.2307/2527341){:target="_blank"} (International Economic Review, 1998), the test of whether they bunch. Jeremy Berkowitz and James O'Brien, [How Accurate Are Value-at-Risk Models at Commercial Banks?](https://doi.org/10.1111/1540-6261.00455){:target="_blank"} (Journal of Finance, 2002), the same question asked of the banks' own figures.

{% include ft-charts-script.html %}

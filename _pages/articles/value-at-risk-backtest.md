---
title: "How Value at Risk Models Did in 2008 and 2020"
seo_title: "Value at Risk Backtest: How VaR Models Did in 2008 and 2020"
date: 2028-03-16 15:00:00 +0100
last_modified_at: 2028-03-16
permalink: /articles/value-at-risk-backtest
excerpt: "A 99% one-day Value at Risk of the S&P 500 built from the past year of returns was breached on 10 days from September to December 2008, where about one was expected. Faster models halved that, but over 2020 as a whole they were breached more often than the slow one."
description: "Value at Risk backtest on the S&P 500, 1990 to 2025: historical simulation, RiskMetrics EWMA and GARCH in 2008, 2020 and 2022, against the Basel traffic light."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Since 1996 banks have been tested on how often their Value at Risk is breached: at 99%, a bad day once in a hundred. I ran the same test on the S&P 500 through 2008, 2020 and 2022."
key_points:
  - "From September to December 2008 a 99% one-day Value at Risk of the S&P 500 built from the past 250 days was breached on 10 days, against about one expected. RiskMetrics' faster EWMA model was breached on five."
  - "From 1990 to 2025 every model was breached more often than 1% of days: historical simulation 1.6 times as often, the EWMA and GARCH models about twice. In the DAX, FTSE 100 and Nikkei 225 it was the same."
  - "Over 2020 the EWMA model was breached 12 times and historical simulation eight: the fast model's estimate shrinks whenever markets calm down, and it was breached in the quiet weeks before the crash and in the months after it."
cover:
  image: /assets/images/articles/value-at-risk-backtest/cover.jpg
  alt: "Painting of water pouring through a broken dike at night under a dark storm sky, with people in red standing on the bank to the left and houses on the dike to the right."
  credit: "The Breach of the Saint Anthony's Dike near Amsterdam, Jan Asselijn, 1651, Rijksmuseum, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Jan_Asselijn_-_De_doorbraak_van_de_Sint_Anthonisdijk_in_Amsterdam.jpg"
  position: "50% 70%"
  creator: "Jan Asselijn"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From September to December 2008, the months in which Lehman Brothers failed and credit markets froze, the S&P 500 fell by more than its 99% one-day Value at Risk on 10 days. That Value at Risk was built in one of the most common ways, from the returns of the past year. It should have been breached about once in those four months.

How did Value at Risk models hold up in a crisis? None of the four I tested passed. The model based on the past year's returns was breached in bunches whenever a crisis dragged on, in 2008 and again in 2022, when the Federal Reserve raised rates to fight inflation. Models that weigh recent days more, such as J.P. Morgan's RiskMetrics, adapted within days and halved the breaches in 2008. Over 2020 as a whole, though, they were breached more often than the slow model, because their estimate shrank whenever markets calmed down, in the quiet weeks before the pandemic crash and in the months after it.

Value at Risk is meant to describe the ordinary bad day, and the textbook already says that returns have fatter tails than the normal distribution assumes. What this test adds is how quickly a model notices that the ordinary has changed.

I use daily S&P 500 returns from 1990 to 2025, and the DAX, FTSE 100 and Nikkei 225 from 2001 as a check. The test counts how often the loss went beyond the estimate. It does not measure how large the loss was on those days, which is what Expected Shortfall is for.

## Value at Risk Promised One Bad Day in a Hundred

Value at Risk became the industry's number in October 1994, when J.P. Morgan published RiskMetrics, its method and data for estimating it, free for anyone to use.[^rm] A 99% one-day Value at Risk is the loss that a portfolio should only exceed on one day in a hundred. In January 1996 the Basel Committee let banks set their market risk capital with their own Value at Risk models: at 99%, over ten days and with at least a year of data.[^amend] It also told supervisors how to check them.[^backtest] Count the days in the past 250 on which the loss went beyond the Value at Risk: up to four is the green zone, five to nine the yellow zone, and ten or more the red zone, which the Committee said "almost certainly indicates a problem" with the model. Paul Kupiec had published a statistical test of that count in 1995, and Peter Christoffersen added one in 1998 for whether breaches follow each other, which they should not.

The prediction is plain. A correct 99% model is breached on 1% of days, about 2.5 times a year, spread out at random. I tested four models on the S&P 500, each set with only the returns before the day it is tested on. Historical simulation takes the 1% worst return of the past 250 days. The normal model uses the average and volatility of the same 250 days. RiskMetrics' EWMA model uses a volatility in which recent days weigh most, and GARCH(1,1) a volatility model fitted to the past two years. Over 36 years none came close to 1%, and the crises tell why:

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

**Historical simulation was breached 1.6 times as often as it should have been over 36 years, and the three faster or normal models about twice as often.** Part of that is [fat tails](/articles/fat-tails-stock-returns): the normal distribution that three of the models lean on expects far fewer large falls than stocks deliver. Historical simulation takes its tail from the data itself, which is why it did best over the whole period.

The crises turned that order around. In 2022, when the Federal Reserve raised rates faster than it had in four decades and the S&P 500 fell for most of the year, historical simulation was breached 10 times and the EWMA model four. The ten weeks of the 2020 crash caught every model several times, GARCH least often, where half a breach was expected.

## The Past Year Was Too Slow in 2008

Historical simulation only moves when a new loss enters the worst 1% of its 250 days. In a calm year that is the second or third worst day, so the estimate stays where it was until the market has already fallen further than it ever did that year. The EWMA volatility moves with every day's return. In the weeks around Lehman's bankruptcy, one estimate jumped with every bad day and the other crept after it:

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

**From September to December 2008 historical simulation was breached on 10 days, the EWMA and GARCH models on five each.** On the last trading day before Lehman filed, the two were not far apart: historical simulation put the worst day in a hundred at a loss of 3.0%, the EWMA model at 3.6%. By the end of September the EWMA estimate had doubled, while historical simulation moved only after each new record loss. After one of its breaches, the chance of another the next day was about eight times what it should be, which is the bunching Christoffersen's test is built to find.

The faster model is not the one banks were allowed to use for capital, though. The Basel rules of 1996 asked for at least a year of data, and where a bank weighted recent days more, the average age of its data had to be at least six months. With RiskMetrics' decay factor of 0.94, the average day in the estimate is less than a month old. Regulatory Value at Risk was the slow kind by design, so capital would not swing with every week of the market.

## The Fast Models Were Caught Out by the Calm

The EWMA model's speed works in both directions. After a quiet stretch its estimate shrinks to match, and a sudden fall then finds it at its narrowest. On 21 February 2020, two days after a record close and just before the sharp falls of late February, when the virus spread to Italy, the EWMA model put the worst day in a hundred at a loss of 1.6%. Historical simulation said 2.5%, because it still held the falls of August 2019, when the trade war between the US and China escalated. In the crash itself the EWMA model was still breached less often than historical simulation. Over the whole of 2020 it was breached 12 times against eight: in the quiet of January and in the swings of June, September and October, each time after its estimate had come down.

Counted the Basel way, over the past 250 trading days, historical simulation sat in the red zone for long stretches and the EWMA model for shorter ones:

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

**Historical simulation spent 6.8% of the days from 1990 to 2025 in the red zone, the EWMA model 4.7%.** Historical simulation was there for almost two years from late 2007, again from the summer of 2022 into 2023, and briefly in the spring of 2025, after the US announced sweeping tariffs in April. The EWMA model's longest stay started in late February 2020 and, with a short break, lasted into 2021, because the market kept swinging after the crash while its estimate kept falling back. GARCH, the other fast model, was in the red zone more often than either, 8.9% of days, among others after the calm of 2017 ended in a jump in volatility in February 2018.

The pattern is the same for all three models: a model is breached in bunches when the market changes faster than its memory. A one-year window misses a crisis that builds over weeks, and a three-week memory misses the first fall after a quiet year. A risk manager who took the larger of the historical and EWMA estimates each day would never have been in the red zone.

## The DAX, FTSE 100 and Nikkei 225 Tell the Same Story

The S&P 500 might be a special case. In Frankfurt, London and Tokyo the two models were breached in much the same way from 2001 to 2025:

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

**In 2008 historical simulation was breached more often than the EWMA model in three of the four markets and as often in the FTSE 100, and in 2020 neither model was better across the four.** In both years every model in every market had at least twice the 2.5 breaches a correct model would have. Over the 25 years historical simulation was breached 1.6 to 1.7 times as often as it should have been and the EWMA model 1.9 to 2.2 times, close to the S&P 500's own figures. The result does not depend on one market.

## Passing the Count Is Not Enough

**The count says nothing about the size of the loss.** On the days a model was breached, the S&P 500 lost on average about 1.4 times the Value at Risk, for every model. Two models with the same number of breaches can leave very different losses behind them. That is why the Basel Committee's later market risk rules replaced Value at Risk with Expected Shortfall at 97.5%, the average loss beyond the threshold.[^frtb]

A count over a whole period also hides when the breaches came. Historical simulation came closest to 1% over 36 years, but it collected most of its excess in a few crisis stretches, when a risk limit matters most. A model that is right on average and wrong in a crisis gives the least protection exactly when it is needed. Christoffersen's test catches that, and the Basel count over 250 days only partly does.

The test is also one day, while capital was set on ten. The 1996 rules allowed banks to scale a one-day estimate to ten days with the square root of time, which assumes that today's return says nothing about tomorrow's. In a crisis, volatility clusters, as I showed in the article on [volatility clustering](/articles/volatility-clustering-garch), so bad days come in runs and a ten-day loss can be much larger than the scaled number. After 2008 the Basel Committee added a stressed Value at Risk, calibrated on a year of large losses, on top of the normal one, because the trading losses of the crisis had been far larger than the capital set aside for them.[^stressed]

## What This Means for a Risk Limit

Value at Risk does what the textbook says for the ordinary bad day: at 95%, even a Value at Risk based on the normal distribution was breached about as often as it should be, as the [fat tails test](/articles/fat-tails-stock-returns) showed. At 99% no model passed. Historical simulation came closest, at 1.6 times the expected count, and the crises show where each model breaks. No model I tested kept its breaches spread out through 2008, 2020 and 2022, and the reasons differ by model. A one-year window adapts too slowly to a crisis that builds, and a model with a short memory is at its narrowest when a quiet market turns.

For a risk limit I would not rely on one Value at Risk alone. Taking the larger of the historical and EWMA estimates each day was breached 1.15 times as often as it should have been from 1990 to 2025, and never more than nine times in 250 days, so it never reached the red zone. The price was a Value at Risk about 0.2 percentage points higher than that of historical simulation on an average day. Next to that, a stressed figure from a known bad year and a measure of the loss beyond the threshold cover what the count leaves out. The series to watch is the number of breaches over the past 250 days, together with how close together they come: three breaches in a week say more about a model than three in a year.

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

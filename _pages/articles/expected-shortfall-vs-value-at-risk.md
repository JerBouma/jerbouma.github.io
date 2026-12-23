---
title: "Expected Shortfall vs Value at Risk: Did the Switch Help?"
seo_title: "Expected Shortfall vs Value at Risk: A Test on the S&P 500"
date: 2031-02-18 15:00:00 +0100
last_modified_at: 2028-03-23
permalink: /articles/expected-shortfall-vs-value-at-risk
excerpt: "On the worst days of the S&P 500 from 1990 to 2025, Expected Shortfall got the size of the loss about right. In a crisis those days still came far too often: 18 in the autumn of 2008, where about two were expected."
description: "Expected Shortfall vs Value at Risk on the S&P 500, 1990 to 2025: why Basel replaced the 99% VaR with a 97.5% Expected Shortfall, and how both did in 2008 and 2020."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Under the Basel rules of 2016, banks set their capital for market risk with Expected Shortfall, the average loss on the worst days, instead of Value at Risk. I tested on 36 years of the S&P 500 what that changed."
key_points:
  - "On the very bad days of the S&P 500 from 1990 to 2025, the loss was close to what Expected Shortfall had said. On the days the loss passed the 99% Value at Risk, it was about a third larger than that estimate."
  - "Built from the past year, as banks do, the new measure came out about the same size as the old one. The Basel Committee chose its level for that."
  - "In a crisis it still failed: in the autumn of 2008 the index had 18 days beyond the threshold for a very bad day, where about two were expected."
cover:
  image: /assets/images/articles/expected-shortfall-vs-value-at-risk/cover.jpg
  alt: "Painting of the Horseshoe Falls at Niagara seen from just above the edge, with green water curving over the drop, white spray below, a rainbow in the mist and a dark sky with clouds."
  credit: "Niagara, Frederic Edwin Church, 1857, National Gallery of Art, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Frederic_Edwin_Church_-_Niagara_Falls_-_WGA04867.jpg"
  position: "50% 55%"
  creator: "Frederic Edwin Church"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Value at Risk tells you where the bad days start. At 99%, it is the daily loss the market falls beyond on only one day in a hundred, and it says nothing about how far the market falls once it gets there. Two portfolios with the same Value at Risk can lose very different amounts on their worst days. That blind spot is why the Basel Committee replaced it. Under its market risk rules of January 2016, banks set their capital with Expected Shortfall: the average loss on the worst 2.5% of days.

I tested on the S&P 500 from 1990 to 2025 whether the switch measured crisis losses better. On the bad days, Expected Shortfall got the size of the loss about right. But it is built from the same past year of returns as Value at Risk, so it was just as slow to see a crisis coming. In the autumn of 2008, when Lehman Brothers failed, the index fell beyond its threshold on 18 days, where about two were expected. The threshold is the loss that should be passed on only 2.5% of days.

The textbook claim holds in this data: Expected Shortfall is never smaller than Value at Risk at the same confidence level, and it never penalises spreading money over more markets. I use daily S&P 500 returns, with the DAX, FTSE 100 and Nikkei 225 from 2001 as a check. An index is not a bank's trading book, and the rules add a stressed period (a particularly bad year to measure on) and longer time horizons, which I come back to.

## Value at Risk Stopped at the Threshold

In 1999 Philippe Artzner, Freddy Delbaen, Jean-Marc Eber and David Heath set out what a sound risk measure should do.[^artzner] One of their rules is that the risk of two positions together should never be larger than the risks of each added up, or the measure would punish diversification. Value at Risk can break that rule, and Expected Shortfall can't, as Carlo Acerbi and Dirk Tasche showed in 2002. In May 2012 the Basel Committee proposed the switch, because Expected Shortfall captures "tail risk", the risk of very large losses, better.[^frtb2012] In 2013 it settled on a 97.5% level, which it said would "provide a broadly similar level of risk capture as the existing 99th percentile VaR".[^frtb2013]

That level was chosen with the bell curve of the normal distribution in mind, where the old and the new measure come out almost the same. Stock markets have more extreme days than a bell curve allows, so over 36 years of the S&P 500 the new measure came out larger than the old one:

{% capture code_levels %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC", "^GDAXI", "^FTSE", "^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]

# the whole period at once: the 1% worst day and the average of the 2.5% worst days
sp500 = returns["^GSPC"].dropna()
sp500 = sp500[sp500 != 0].loc["1990-01-01":"2025-12-31"]  # unchanged closes are holidays
value_at_risk_99 = sp500.quantile(0.01)
expected_shortfall_975 = sp500[sp500 <= sp500.quantile(0.025)].mean()
times_larger = expected_shortfall_975 / value_at_risk_99

# subadditivity: an equal mix of the four markets against the average of its parts, past 250 days
common = returns.loc["2000-01-01":"2025-12-31"].dropna()
common = common[(common != 0).all(axis=1)]
mix = common.mean(axis=1)


def expected_shortfall(window):
    return window[window <= pd.Series(window).quantile(0.025)].mean()


var_larger = mix.rolling(250).quantile(0.01) < common.rolling(250).quantile(0.01).mean(axis=1)
es_larger = mix.rolling(250).apply(expected_shortfall, raw=True) < common.rolling(250).apply(expected_shortfall, raw=True).mean(axis=1)
days_var_punished_the_mix, days_es_punished_the_mix = var_larger.sum(), es_larger.sum()
```
{% endcapture %}
{% include ft-chart.html id="esf-levels" src="/assets/data/article-charts.json" label="One-day 99 percent Value at Risk and 97.5 percent Expected Shortfall of the S&P 500 from 1990 to 2025, from the returns and from a normal distribution" code=code_levels mcp="What were the historical Value at Risk at a 0.01 tail probability and the historical Conditional Value at Risk at a 0.025 tail probability of the daily returns of the S&P 500 ^GSPC from January 1990 to December 2025?" %}

**Over 1990 to 2025, the S&P 500 lost 3.4% on an average day among its worst 2.5%, about a tenth more than its Value at Risk.** A bell curve with the same ups and downs puts both measures at about 2.6%. The gap is what the switch was meant to pick up: losses past the threshold that are larger than a bell curve allows.

The diversification flaw showed up too, if rarely. In an equal mix of the S&P 500, DAX, FTSE 100 and Nikkei 225 from 2001, the mix's Value at Risk was now and then larger than the average of the four markets on their own, on about one day in fifty. Its Expected Shortfall never was. For share indices that is a small flaw. It matters more for positions with rare, large losses, such as credit and options.

## Over a Single Year the Switch Changed Little

Banks don't measure risk over 36 years. Their models look back about a year, and a year holds only about six days in the worst 2.5%. With so few days, the extra size of the worst days that shows up over decades mostly disappears:

{% capture code_rolling %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="2025-12-31", benchmark_ticker=None)

# historical estimates from the past 250 trading days
value_at_risk_99 = toolkit.risk.get_value_at_risk(period="daily", alpha=0.01, rolling=250, method="historic")
expected_shortfall_975 = toolkit.risk.get_conditional_value_at_risk(period="daily", alpha=0.025, rolling=250, method="historic")

ratio = (expected_shortfall_975 / value_at_risk_99).loc["1990-01-01":"2025-12-31"]
ratio_by_year = ratio.groupby(ratio.index.year).mean()
```
{% endcapture %}
{% include ft-chart.html id="esf-rolling" src="/assets/data/article-charts.json" label="One-day 99 percent Value at Risk and 97.5 percent Expected Shortfall of the S&P 500 from the past 250 trading days, 1990 to 2025" code=code_rolling mcp="What was the rolling 250-day historical Conditional Value at Risk of the S&P 500 ^GSPC at a 0.025 tail probability at the end of each year from 1990 to 2025?" %}

**Built from the past year, Expected Shortfall was on average only about 3% larger than Value at Risk, and in 2008 it was a little smaller.** The two lines move together through every crisis.

So the switch didn't give banks a larger number in a crisis, and it wasn't meant to. At the level the Basel Committee picked, a bank with ordinary positions holds about the same capital as before. The difference had to come from what the measure says about the bad days themselves.

## Expected Shortfall Got the Size of a Bad Day Right

Value at Risk only promises how often the market falls beyond it. Expected Shortfall has a threshold of its own, the loss the market should go beyond on only 2.5% of days, and it makes a second promise: on those days, the loss should on average equal the estimate. I checked that promise over the whole period and in three crises:

{% capture code_severity %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]

# estimates from the past 250 trading days, set the day before
var_975 = toolkit.risk.get_value_at_risk(period="daily", alpha=0.025, rolling=250, method="historic").iloc[:, 0].shift(1)
es_975 = toolkit.risk.get_conditional_value_at_risk(period="daily", alpha=0.025, rolling=250, method="historic").iloc[:, 0].shift(1)
var_99 = toolkit.risk.get_value_at_risk(period="daily", alpha=0.01, rolling=250, method="historic").iloc[:, 0].shift(1)

data = pd.DataFrame({"Return": returns, "VaR 97.5": var_975, "ES 97.5": es_975, "VaR 99": var_99})
data = data[data["Return"] != 0].loc["1990-01-01":"2025-12-31"].dropna()  # unchanged closes are holidays

periods = {"1990 to 2025": ("1990", "2025"), "Sep to Dec 2008": ("2008-09-01", "2008-12-31"), "Mid-Feb to Apr 2020": ("2020-02-15", "2020-04-30"), "2022": ("2022", "2022")}
result = {}
for name, (start, end) in periods.items():
    part = data.loc[start:end]
    beyond_es = part[part["Return"] < part["VaR 97.5"]]
    beyond_var = part[part["Return"] < part["VaR 99"]]
    result[name] = {
        "Expected Shortfall": (beyond_es["Return"] / beyond_es["ES 97.5"]).mean(),
        "Value at Risk": (beyond_var["Return"] / beyond_var["VaR 99"]).mean(),
    }
result = pd.DataFrame(result)
```
{% endcapture %}
{% include ft-chart.html id="esf-severity" src="/assets/data/article-charts.json" label="Average loss of the S&P 500 on the days beyond the threshold as a multiple of the 97.5 percent Expected Shortfall and of the 99 percent Value at Risk, 1990 to 2025 and in three crises" code=code_severity mcp="Run the Acerbi-Szekely test of a historical Conditional Value at Risk of the S&P 500 ^GSPC at a 0.025 tail probability with a 250-day window from January 1989 to December 2025." %}

**On the days the S&P 500 fell beyond the threshold, the loss was on average only about 6% larger than Expected Shortfall had said.** On the days it fell beyond the 99% Value at Risk, the loss was about a third larger than that Value at Risk, which is the blind spot from the [Value at Risk backtest](/articles/value-at-risk-backtest) in a single figure. A risk manager who read Expected Shortfall as "what a bad day costs" was close over the 36 years.

Crises were harder. In the crash of early 2020, as the pandemic spread, the loss on those days was also about a third larger than the estimate, because the bad days of the year before were milder than the ones the crisis brought. Still, in every crisis Expected Shortfall missed by less than Value at Risk.

## Crises Still Brought Too Many Bad Days

Getting the size right is half of it. The days beyond the threshold should also come on only 2.5% of days, and there Expected Shortfall had nothing new to offer, because its threshold is a Value at Risk from the same year of data. Carlo Acerbi and Balazs Szekely proposed a test in 2014 that checks both. It adds up the losses beyond the threshold and compares them with the losses Expected Shortfall promised. In every crisis the real losses ran ahead of the promise:

{% capture code_cumulative %}
```python
# pip install financetoolkit
import pandas as pd
from scipy.stats import norm

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]

# past 250 trading days, set the day before
var_975 = toolkit.risk.get_value_at_risk(period="daily", alpha=0.025, rolling=250, method="historic").iloc[:, 0].shift(1)
es_975 = toolkit.risk.get_conditional_value_at_risk(period="daily", alpha=0.025, rolling=250, method="historic").iloc[:, 0].shift(1)

# RiskMetrics EWMA with a normal distribution: the volatility of a day already uses only the returns before it
volatility = toolkit.risk.get_ewma_volatility(lambda_=0.94).iloc[:, 0]
ewma_var = norm.ppf(0.025) * volatility
ewma_es = -norm.pdf(norm.ppf(0.025)) / 0.025 * volatility

data = pd.DataFrame({"Return": returns, "VaR": var_975, "ES": es_975, "EWMA VaR": ewma_var, "EWMA ES": ewma_es})
data = data[data["Return"] != 0].loc["1990-01-01":"2025-12-31"].dropna()

for var, es in [("VaR", "ES"), ("EWMA VaR", "EWMA ES")]:
    beyond = data["Return"] < data[var]
    data[f"{es} losses beyond the threshold"] = (-data["Return"].where(beyond, 0)).cumsum()
    data[f"{es} promised"] = (-data[es] * 0.025).cumsum()

# the Acerbi-Szekely Z2 test over the same period, as the Finance Toolkit runs it
acerbi_szekely = toolkit.risk.get_acerbi_szekely_test(period="daily", method="historic", alpha=0.025, window=250)
```
{% endcapture %}
{% include ft-chart.html id="esf-cumulative" src="/assets/data/article-charts.json" label="Losses of the S&P 500 beyond the 97.5 percent threshold added up, against the sum promised by Expected Shortfall, 1990 to 2025, past-year and RiskMetrics EWMA estimates" code=code_cumulative mcp="Run the Acerbi-Szekely test of a historical Conditional Value at Risk of the S&P 500 ^GSPC at a 0.025 tail probability with a 250-day window from January 1989 to December 2025." %}

**In the autumn of 2008 the S&P 500 fell beyond the threshold on 18 days, where about two were expected.** Over the whole period the losses beyond the threshold added up to almost a third more than promised, mostly because those days came too often. A gap that large over 36 years is too big to be down to chance.

A model that gives recent days more weight, such as J.P. Morgan's RiskMetrics, reacted faster in 2008 and had far fewer such days that autumn. Over the whole period it did worse, though. Its estimate shrinks after quiet weeks, so the first fall after a calm stretch caught it at its smallest.

## The DAX, FTSE 100 and Nikkei 225 Agree

The S&P 500 could be a special case, so I ran the same test from 2001 to 2025 in Frankfurt, London and Tokyo:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC", "^GDAXI", "^FTSE", "^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
var_975 = toolkit.risk.get_value_at_risk(period="daily", alpha=0.025, rolling=250, method="historic")
es_975 = toolkit.risk.get_conditional_value_at_risk(period="daily", alpha=0.025, rolling=250, method="historic")

result = {}
for ticker in returns.columns:
    market = returns[ticker].dropna()
    data = pd.DataFrame({
        "Return": market,
        "VaR": var_975[ticker].reindex(market.index).shift(1),
        "ES": es_975[ticker].reindex(market.index).shift(1),
    })
    data = data[data["Return"] != 0].loc["2001-01-01":"2025-12-31"].dropna()
    beyond = data[data["Return"] < data["VaR"]]
    result[ticker] = {
        "Days beyond the threshold, against expected": len(beyond) / (len(data) * 0.025),
        "Loss on those days, against the estimate": (beyond["Return"] / beyond["ES"]).mean(),
    }
result = pd.DataFrame(result)
```
{% endcapture %}
{% include ft-chart.html id="esf-markets" src="/assets/data/article-charts.json" label="Testing a 97.5 percent Expected Shortfall of the S&P 500, DAX, FTSE 100 and Nikkei 225 from 2001 to 2025: days beyond the threshold and the loss on those days, against what was expected" code=code_markets mcp="What was the rolling 250-day historical Conditional Value at Risk of ^GSPC, ^GDAXI, ^FTSE and ^N225 at a 0.025 tail probability at the end of each year from 2001 to 2025?" %}

**In all four markets the loss on the bad days was within about a tenth of the Expected Shortfall, but those days came up to about a third more often than they should have.**

## Six Days Set the Number

The weakness of Expected Shortfall is that it rests on very few days. Over a year it is the average of about six returns, so one extreme day can keep it high for a year and then drop out all at once. On 16 March 2020, as lockdowns spread through the US and Europe, the S&P 500 fell 12%. That day stayed in the estimate's window of 250 trading days for a year:

{% capture code_window %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
es_975 = toolkit.risk.get_conditional_value_at_risk(period="daily", alpha=0.025, rolling=250, method="historic").iloc[:, 0].shift(1)

data = pd.DataFrame({"Return": returns, "Past 250 days": es_975})
# a stressed estimate: the worst 250-day Expected Shortfall of any window before the day, from 1986 on
data["Worst 250 days so far"] = data["Past 250 days"].cummin()
data = data[data["Return"] != 0]

around_2020 = data.loc["2019-07-01":"2021-12-31"]
test = data.loc["1990-01-01":"2025-12-31"]
days_beyond_stressed = (test["Return"] < test["Worst 250 days so far"]).sum()
times_as_large = test["Worst 250 days so far"].mean() / test["Past 250 days"].mean()
```
{% endcapture %}
{% include ft-chart.html id="esf-window" src="/assets/data/article-charts.json" label="97.5 percent Expected Shortfall of the S&P 500 from the past 250 trading days, July 2019 to December 2021, and against the worst 250 days so far, 1990 to 2025" code=code_window mcp="What was the rolling 250-day historical Conditional Value at Risk of the S&P 500 ^GSPC at a 0.025 tail probability each week from January 2021 to April 2021?" %}

**When that day left the window in March 2021, the Expected Shortfall dropped by about a third within a week, while the market itself was calm.** A limit set on the estimate would have loosened just as fast, only because of the calendar. A longer window smooths this, but makes the estimate even slower to follow a new crisis.

The Basel rules deal with the slowness in another way. Banks have to set Expected Shortfall using the most stressful 12 months for their current positions, looking back to at least 2007.[^mar] For an index I took the worst year in the data before each day, which until 2008 was the year of the crash of October 1987, when the S&P 500 lost a fifth of its value in one day. The index fell further than that estimate on only six days in 36 years, but the estimate was on average almost three times as large as the one from the past year.

The rules also kept Value at Risk for checking the models. Tilmann Gneiting showed in 2011 that Expected Shortfall is hard to check on its own against the losses that followed. Banks' trading desks are therefore still backtested on their Value at Risk, which means that their forecasts are compared with what happened.[^mar] Expected Shortfall sets the capital, and Value at Risk checks the model.

## What This Means for a Risk Limit

Expected Shortfall does what the textbook says. It looks past the threshold, never penalises diversification, and over 36 years it got the loss on a bad day about right. On the days beyond the Value at Risk, the loss was about a third larger than that estimate. For a limit that should say what a bad day costs, it is the better number.

It doesn't help with timing. Built from one year of data, it was about the same size as the Value at Risk it replaced and fell behind in the same crises, with 18 bad days in the autumn of 2008 where about two were expected. An estimate from the worst year so far was rarely exceeded, but it asked for about three times the capital. For a risk limit I would set Expected Shortfall on a stressed period, watch how often the market goes beyond the threshold as well as how much it loses then, and check when a single extreme day is about to leave the window.

[^artzner]: [Philippe Artzner, Freddy Delbaen, Jean-Marc Eber and David Heath, Coherent Measures of Risk, Mathematical Finance, 1999](https://doi.org/10.1111/1467-9965.00068){:target="_blank"}
[^frtb2012]: [Basel Committee on Banking Supervision, Fundamental review of the trading book, consultative document, May 2012](https://www.bis.org/publ/bcbs219.htm){:target="_blank"}
[^frtb2013]: [Basel Committee on Banking Supervision, Fundamental review of the trading book: A revised market risk framework, October 2013](https://www.bis.org/publ/bcbs265.htm){:target="_blank"}
[^mar]: [Basel Committee on Banking Supervision, Minimum capital requirements for market risk, January 2019](https://www.bis.org/bcbs/publ/d457.htm){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 from January 1985 to December 2025, and of the DAX (from March 1996), FTSE 100 (from February 1996) and Nikkei 225 (from March 2000) to December 2025, from FinancialModelingPrep. These are price indices, without dividends, each in its own currency.

**How the series is built:** daily returns from the closes. The data repeat the last close on exchange holidays from the late 1990s, which gives a return of exactly zero. I leave those days out of the tests, but the rolling estimates run over the full series, holidays included.

**What I did to it:** historical estimates from the past 250 trading days, each set the trading day before it is tested: the 99% Value at Risk is the 1% quantile of those returns, the 97.5% Value at Risk the 2.5% quantile and the 97.5% Expected Shortfall the average of the returns at or below it. The RiskMetrics version uses an exponentially weighted volatility with a decay factor of 0.94 and a normal distribution, so its Expected Shortfall is 2.34 times that volatility. A day beyond the threshold is a day with a return below the 97.5% Value at Risk. The tests run from January 1990 to December 2025 for the S&P 500 (8,988 days) and from January 2001 for the four markets. The stressed estimate is the worst 250-day Expected Shortfall of any window ending before the day, from 1986 on.

**Limits:** an index is not a trading book. Banks hold options, bonds and currencies, scale Expected Shortfall to liquidity horizons of 10 to 120 days and test against their own profit and loss, so their results differ from these. The stressed estimate here uses the whole history before each day, where the rules look back to at least 2007 for the bank's current positions. The subadditivity check uses an equal mix of four indices, which has none of the options or credit positions where the flaw matters most.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, with its [Conditional Value at Risk](/projects/financetoolkit/docs/risk/conditional-value-at-risk-cvar), [Value at Risk](/projects/financetoolkit/docs/risk/value-at-risk-var) and [EWMA volatility](/projects/financetoolkit/docs/risk/ewma-volatility) functions and its [Acerbi-Szekely test](/projects/financetoolkit/docs/risk/acerbi-szekely-test). The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Carlo Acerbi and Dirk Tasche, [On the Coherence of Expected Shortfall](https://doi.org/10.1016/S0378-4266(02)00283-2){:target="_blank"} (Journal of Banking & Finance, 2002), the proof that it rewards diversification. Tilmann Gneiting, [Making and Evaluating Point Forecasts](https://doi.org/10.1198/jasa.2011.r10138){:target="_blank"} (Journal of the American Statistical Association, 2011), on why Expected Shortfall is hard to backtest on its own. Carlo Acerbi and Balazs Szekely, Back-testing Expected Shortfall (Risk, December 2014), the test used here.

{% include ft-charts-script.html %}

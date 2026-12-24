---
title: "Minimum Variance Portfolio: A Quarter Less Risk Since 1936"
seo_title: "Minimum Variance Portfolio Tested on US Industries Since 1936"
date: 2034-11-14 15:00:00 +0100
last_modified_at: 2034-11-14
permalink: /articles/minimum-variance-portfolio
excerpt: "From 1936 to 2025 a minimum variance portfolio of 49 US industries swung about a quarter less than the market and returned 9.5% a year against 10.9%. For each unit of risk the two earned about the same, and the low-risk mix kept up with the market from 1968 to 2005 and fell behind after it."
description: "Does the minimum variance portfolio give lower risk without lower return? Tested on 49 US industries since 1936 and 18 country funds: a quarter less risk, a lower return."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The minimum variance portfolio needs no forecast of returns, only how assets move together. It has a reputation for cutting risk without giving up return. I tested that on 90 years of US industries and on 18 stock markets."
key_points:
  - "From 1936 to 2025 the minimum variance portfolio of 49 US industries had a volatility of 12.1% a year against 15.7% for the market, and it was calmer in almost every five-year stretch."
  - "It returned 9.5% a year after trading costs against 10.9% for the market, so a dollar grew to about a third as much. For each unit of risk the two earned about the same."
  - "It kept up with the market from 1968 to 2005, the years of a well-known study of the idea, and trailed it by 2.6 percentage points a year from 2006. Until 1984 more than half of it sat in telephone shares on average."
cover:
  image: /assets/images/articles/minimum-variance-portfolio/cover.jpg
  alt: "A colour photograph of telephone operators in long silk dresses at a switchboard with red and white cords: one sits in front, three more sit behind her and a supervisor stands with a headset by a painted screen of irises."
  credit: "Operators in the Chinese Telephone Exchange, San Francisco, 1918, Pacific Telephone Magazine, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Chinese_Telephone_Exchange,_San_Francisco,_California,_1918.jpg"
  position: "50% 40%"
  creator: "Pacific Telephone Magazine"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From July 1936 to December 2025, a portfolio that held the mix of 49 US industries with the lowest past volatility swung about a quarter less than the US stock market: 12.1% a year against 15.7%. It needed no forecast of returns, only an estimate of how the industries move together.

Did it get that lower risk without giving up return? Over the whole period it did not, which is what the textbook expects from a portfolio with less risk. It returned 9.5% a year after trading costs against 10.9% for the market, and for each unit of risk the two earned about the same. From 1968 to 2005, the years of a well-known study of the idea, it kept up with the market, and from 2006 it fell behind. That matters for anyone who uses a low-risk portfolio in a pension or a defensive mandate, because the lower risk held up far better than the return did. I use Kenneth French's US industry portfolios from 1926 to 2025, and 18 country funds from 1996.

## Less Risk in Almost Every Five-Year Stretch

Harry Markowitz showed in [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} (1952) that the risk of a portfolio depends on how its assets move together, and not only on how much each one swings. The minimum variance portfolio is the mix with the lowest risk of all, the far left point of his efficient frontier. Roger Clarke, Harindra de Silva and Steven Thorley put its appeal plainly in [Minimum-Variance Portfolios in the U.S. Equity Market](https://doi.org/10.3905/jpm.2006.661366){:target="_blank"} (2006): its weights "are independent of expected security returns", so they can be set from the covariance of past returns alone. On US shares from 1968 they found that the long-only version "has about three-fourths the realized risk" of the market, "with higher average returns".

My test does the same with industries. Every month the portfolio takes the long-only weights with the lowest volatility, given the covariance of the 49 industries over the 120 months before, and holds them for a month. No weight may go below zero, a limit that Ravi Jagannathan and Tongshu Ma showed in [Risk Reduction in Large Portfolios](https://doi.org/10.1111/1540-6261.00580){:target="_blank"} (2003) "can reduce the risk in estimated optimal portfolios even when the constraints are wrong". Volatility is how much the return swings around its average in a year. Every trade costs 0.5% of the amount traded, and the market is French's value-weighted US market.

The lower risk was there in nearly every stretch from 1941 to 2025:

{% capture code_risk %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.portfolio import get_minimum_variance_weights

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = factors["Mkt-RF"] + factors["RF"]


def minimum_variance_backtest(industries, window=120, cost=0.005, maximum_weight=1.0, start="1936-07"):
    """Every month the weights come from the covariance of the 120 months before and are held for one month."""
    rows, kept, drifted = [], {}, None
    for t in range(list(industries.index).index(pd.Period(start, "M")), len(industries)):
        sample = industries.iloc[t - window : t]
        columns = sample.columns[sample.notna().all() & industries.iloc[t].notna()]
        weights = get_minimum_variance_weights(sample[columns].cov(), maximum_weight=maximum_weight)
        returns = industries.iloc[t][columns]
        turnover = 0.0 if drifted is None else weights.sub(drifted, fill_value=0).abs().sum()
        gross = weights @ returns
        rows.append({"date": industries.index[t], "gross": gross, "net": gross - cost * turnover, "turnover": turnover})
        drifted = weights * (1 + returns) / (1 + gross)
        kept[industries.index[t]] = weights
    return pd.DataFrame(rows).set_index("date"), pd.DataFrame(kept).T.fillna(0)


result, weights = minimum_variance_backtest(industries)
rolling = pd.DataFrame({
    "Minimum variance": result["net"].rolling(60).std() * np.sqrt(12),
    "US market": market.loc[result.index].rolling(60).std() * np.sqrt(12),
}).dropna()
print(rolling.iloc[::60].round(3))
print("Share of five-year windows with lower volatility:", (rolling["Minimum variance"] < rolling["US market"]).mean().round(3))
value = pd.DataFrame({"Minimum variance": (1 + result["net"]).cumprod(), "US market": (1 + market.loc[result.index]).cumprod()})
print("Worst fall:", (value / value.cummax() - 1).min().round(3).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="mvp-risk" src="/assets/data/article-charts.json" label="Five-year volatility of the minimum variance portfolio of 49 US industries and of the US market, 1941 to 2025" code=code_risk mcp="Give me the monthly returns of the US market factor (Mkt-RF) and the risk-free rate (RF) from Kenneth French's data library from July 1926 to December 2025." %}

**Over 90 years the portfolio's volatility was 12.1% a year against 15.7% for the market, and in almost every five-year stretch it was the calmer of the two.** The size of the gap varied a lot, from about half the market's volatility in the calm 1950s to almost level in the mid-1960s, the mid-1990s and the late 2010s, but the portfolio was nearly always below the market. It also lost less in the worst fall, about two fifths of its value against half for the market. On average its own estimate of its risk was close to what followed, 11.3% a year expected against 12.1% delivered. Forecasts of returns from history are far less reliable, as the [test of the 1/N portfolio against optimisers](/articles/1-n-portfolio-vs-mean-variance) showed, and the minimum variance portfolio does without them.

## The Lower Risk Came With a Lower Return

The CAPM says that a portfolio which moves less with the market should earn less. This one had a beta of about 0.6: when the market moved by 1%, it moved by about 0.6% on average. Robert Haugen and James Heins had already doubted in 1975 that the extra return for extra risk showed up in practice, finding ["little support for the notion that risk premiums have, in fact, manifested themselves in realized rates of return"](https://doi.org/10.2307/2330270){:target="_blank"}.

The whole period sided with the textbook, and the study period with Clarke and his co-authors:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.portfolio import get_minimum_variance_weights

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = factors["Mkt-RF"] + factors["RF"]


def minimum_variance_backtest(industries, window=120, cost=0.005, maximum_weight=1.0, start="1936-07"):
    """Every month the weights come from the covariance of the 120 months before and are held for one month."""
    rows, kept, drifted = [], {}, None
    for t in range(list(industries.index).index(pd.Period(start, "M")), len(industries)):
        sample = industries.iloc[t - window : t]
        columns = sample.columns[sample.notna().all() & industries.iloc[t].notna()]
        weights = get_minimum_variance_weights(sample[columns].cov(), maximum_weight=maximum_weight)
        returns = industries.iloc[t][columns]
        turnover = 0.0 if drifted is None else weights.sub(drifted, fill_value=0).abs().sum()
        gross = weights @ returns
        rows.append({"date": industries.index[t], "gross": gross, "net": gross - cost * turnover, "turnover": turnover})
        drifted = weights * (1 + returns) / (1 + gross)
        kept[industries.index[t]] = weights
    return pd.DataFrame(rows).set_index("date"), pd.DataFrame(kept).T.fillna(0)


def yearly(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


result, weights = minimum_variance_backtest(industries)
both = pd.DataFrame({"Minimum variance": result["net"], "US market": market.loc[result.index]})
for start, end in [(None, None), ("1968-01", "2005-12"), ("2006-01", None)]:
    part = both.loc[start:end]
    print(start, end, "return a year:", part.apply(yearly).round(3).to_dict(), "volatility:", (part.std() * np.sqrt(12)).round(3).to_dict())
print("Value of one dollar:", (1 + both).prod().round(0).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="mvp-periods" src="/assets/data/article-charts.json" label="Return and volatility of the minimum variance portfolio of 49 US industries and of the US market, 1936 to 2025, 1968 to 2005 and 2006 to 2025" code=code_periods mcp="Give me the yearly returns of Kenneth French's 49 value-weighted US industry portfolios from 1936 to 2025." %}

**From 1936 to 2025 the portfolio returned 9.5% a year after costs against 10.9% for the market, and a dollar grew to about $3,500 against $10,800.** For each unit of risk the two came out level, with a Sharpe ratio of about 0.5 each. That ratio is the return above Treasury bills for every point of volatility. The CAPM even expected a little less than the portfolio earned, but that extra return could simply be chance.

From 1968, where Clarke and his co-authors' test starts, to 2005, the year before it appeared, my industry version kept up with the market: 10.7% a year against 10.5%, at four fifths of its risk. Their paper appeared in 2006, which makes the years after it a fair test. From 2006 to 2025 the risk was again about four fifths of the market's, but the return was 8.5% a year against 11.1%. The [low-volatility anomaly](/articles/low-volatility-anomaly), where calm single shares kept up with the market, tells a similar story for stocks sorted one by one.

## Across 18 Stock Markets the Risk Fell by Almost a Fifth

A different market is the next check. I ran the same idea on 18 country funds that all trade from 1996: the iShares MSCI funds of 17 markets from Australia to the United Kingdom, and an S&P 500 fund for the United States. Here the weights are set every month from the daily returns of the two or five years before, and the comparison is the same 18 funds in equal parts.

With both windows the risk came down by almost a fifth, while the return stayed close to that of equal weights:

{% capture code_countries %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

countries = Toolkit(
    ["EWA", "EWC", "EWD", "EWG", "EWH", "EWI", "EWJ", "EWK", "EWL", "EWM", "EWN", "EWO", "EWP", "EWQ", "EWS", "EWU", "EWW", "SPY"],
    api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1996-03-18", end_date="2025-12-31", benchmark_ticker="EFA", risk_free_rate="13w",
)

for lookback in [504, 1260]:
    returns = countries.portfolio.get_optimization_backtest(methods=["minimum_variance"], lookback=lookback, rebalancing="monthly", transaction_cost=0.005, output="returns")
    returns = returns.loc["2001-04-02":, ["Minimum Variance", "Equal Weight"]]
    print(lookback, "return a year:", ((1 + returns).prod() ** (252 / len(returns)) - 1).round(4).to_dict())
    print(lookback, "volatility:", (returns.std() * 252 ** 0.5).round(4).to_dict())

weights = countries.portfolio.get_optimization_backtest(methods=["minimum_variance"], lookback=1260, rebalancing="monthly", transaction_cost=0.005, output="weights")
print(weights["Minimum Variance"].mean().sort_values(ascending=False).head(5).round(3))
```
{% endcapture %}
{% include ft-chart.html id="mvp-countries" src="/assets/data/article-charts.json" label="Return and volatility of minimum variance portfolios and equal weights of 18 country funds, 2001 to 2025" code=code_countries mcp="Backtest the minimum variance portfolio against equal weights for EWA, EWC, EWD, EWG, EWH, EWI, EWJ, EWK, EWL, EWM, EWN, EWO, EWP, EWQ, EWS, EWU, EWW and SPY from March 1996 to December 2025, with weights set every month from a lookback of 504 trading days and a transaction cost of 0.005. What were the annualized return, the annualized volatility and the maximum drawdown of each portfolio?" %}

**From 2001 to 2025 the minimum variance portfolios of the country funds had a volatility of about 17% a year against 20% for equal weights, and a return of 7.6% to 8.8% a year against 7.6%.** Neither difference in return is large enough to rule out chance, so the fair reading is lower risk at about the same return. On average about a quarter of the money sat in the US fund, another quarter in Malaysia and much of the rest in Switzerland and Japan. Malaysia moved less with the other markets than any other fund did, and the portfolio looks for exactly that.

## Until 1984 It Leaned on Telephone Shares

The lower risk came from a few holdings. From 1936 to 1983 the US portfolio kept on average more than half its money in telephone companies, the industry of AT&T's regulated Bell System. In some years, such as the mid-1960s, utilities held more. After the Bell System was split into seven regional companies at the start of 1984, utilities became the largest holding, with food and drug makers next to them from the 2000s.

How few industries carried the portfolio, with and without a limit of 10% per industry:

{% capture code_weights %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.portfolio import get_minimum_variance_weights

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = factors["Mkt-RF"] + factors["RF"]


def minimum_variance_backtest(industries, window=120, cost=0.005, maximum_weight=1.0, start="1936-07"):
    """Every month the weights come from the covariance of the 120 months before and are held for one month."""
    rows, kept, drifted = [], {}, None
    for t in range(list(industries.index).index(pd.Period(start, "M")), len(industries)):
        sample = industries.iloc[t - window : t]
        columns = sample.columns[sample.notna().all() & industries.iloc[t].notna()]
        weights = get_minimum_variance_weights(sample[columns].cov(), maximum_weight=maximum_weight)
        returns = industries.iloc[t][columns]
        turnover = 0.0 if drifted is None else weights.sub(drifted, fill_value=0).abs().sum()
        gross = weights @ returns
        rows.append({"date": industries.index[t], "gross": gross, "net": gross - cost * turnover, "turnover": turnover})
        drifted = weights * (1 + returns) / (1 + gross)
        kept[industries.index[t]] = weights
    return pd.DataFrame(rows).set_index("date"), pd.DataFrame(kept).T.fillna(0)


for cap in [1.0, 0.1]:
    result, weights = minimum_variance_backtest(industries, maximum_weight=cap)
    december = weights[[p.month == 12 for p in weights.index]]
    print("Cap", cap, "effective number of industries:", (1 / (weights**2).sum(axis=1)).median().round(1))
    print(december[["Telcm", "Util", "Food", "Smoke", "Drugs"]].iloc[::10].round(2))
    print("Return a year:", round((1 + result["net"]).prod() ** (12 / len(result)) - 1, 3), "volatility:", round(result["net"].std() * 12**0.5, 3))
```
{% endcapture %}
{% include ft-chart.html id="mvp-weights" src="/assets/data/article-charts.json" label="Weights of the minimum variance portfolio of 49 US industries every December, without a cap and with at most a tenth in one industry" code=code_weights mcp="Give me the yearly returns of Kenneth French's Telcm, Util, Food, Smoke and Drugs industry portfolios, value-weighted, from 1936 to 2025." %}

**In a typical month the portfolio was as concentrated as one spread equally over only three industries.** A low volatility over the past ten years says little about what could hit a regulated monopoly or a group of utilities all at once, such as a new rule on prices or a sharp rise in interest rates. Whoever holds such a portfolio carries that risk next to the volatility the model shows.

A cap fixes most of it at little cost. With at most 10% in any one industry, the portfolio was spread over about eleven industries, and from 1936 it returned 10.8% a year against 10.9% for the market, at a volatility of 13.3%. It gave up about a third of the cut in volatility for a far wider spread, and that spread is the diversification that protects against the risks ten years of past returns do not show.

## Ten-Year Stretches Far Behind the Market

Over the whole period the portfolio's lower return looks modest, but it came in long blocks. The calm industries hardly took part in booms, and in the ten years that ended at the peak of the late-1990s technology boom it trailed the market by 10 percentage points a year:

{% capture code_gap %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.portfolio import get_minimum_variance_weights

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = factors["Mkt-RF"] + factors["RF"]


def minimum_variance_backtest(industries, window=120, cost=0.005, maximum_weight=1.0, start="1936-07"):
    """Every month the weights come from the covariance of the 120 months before and are held for one month."""
    rows, kept, drifted = [], {}, None
    for t in range(list(industries.index).index(pd.Period(start, "M")), len(industries)):
        sample = industries.iloc[t - window : t]
        columns = sample.columns[sample.notna().all() & industries.iloc[t].notna()]
        weights = get_minimum_variance_weights(sample[columns].cov(), maximum_weight=maximum_weight)
        returns = industries.iloc[t][columns]
        turnover = 0.0 if drifted is None else weights.sub(drifted, fill_value=0).abs().sum()
        gross = weights @ returns
        rows.append({"date": industries.index[t], "gross": gross, "net": gross - cost * turnover, "turnover": turnover})
        drifted = weights * (1 + returns) / (1 + gross)
        kept[industries.index[t]] = weights
    return pd.DataFrame(rows).set_index("date"), pd.DataFrame(kept).T.fillna(0)


def ten_years(x):
    return (1 + x).rolling(120).apply(np.prod, raw=True) ** (1 / 10) - 1


result, weights = minimum_variance_backtest(industries)
gap = (ten_years(result["net"]) - ten_years(market.loc[result.index])).dropna()
print("Lowest:", round(gap.min(), 3), gap.idxmin(), "highest:", round(gap.max(), 3), gap.idxmax(), "ten years to December 2025:", round(gap.iloc[-1], 3))
print("Share of ten-year windows ahead of the market:", round((gap > 0).mean(), 2))

# the same test with a window of five years instead of ten
shorter, _ = minimum_variance_backtest(industries, window=60)
print("Five-year window, return a year:", round((1 + shorter["net"]).prod() ** (12 / len(shorter)) - 1, 3), "volatility:", round(shorter["net"].std() * 12**0.5, 3), "turnover a month:", round(shorter["turnover"].iloc[1:].mean(), 3))
```
{% endcapture %}
{% include ft-chart.html id="mvp-gap" src="/assets/data/article-charts.json" label="Ten-year return of the minimum variance portfolio of 49 US industries minus that of the US market, 1946 to 2025" code=code_gap mcp="Give me the yearly US market excess return (Mkt-RF) and risk-free rate (RF) of Kenneth French's data library from 1936 to 2025." %}

**The portfolio was ahead of the market in less than half of all ten-year stretches, and in the ten years to 2025 it was 6 percentage points a year behind.** Its best ten years, which ended in late 1990 and included the 1987 crash, put it about 6 points a year ahead. A manager judged against the market over five or ten years can lose the mandate long before the lower risk pays off.

The test itself also has a setting that matters. With a window of five years instead of ten, the portfolio traded about twice as much and returned 9.3% a year after costs instead of 9.5%, at the same volatility. So the lower risk did not depend on the window, and the return after costs only a little.

## What This Means for a Low-Risk Allocation

The textbook holds in these data: less risk came with less return. Next to that, the lower risk itself was reliable. In the US industries the volatility was below the market's in almost every five-year stretch, and across the country funds it was almost a fifth lower, from an estimate that needs no view on returns. The return was the part that depended on the period, level with the market from 1968 to 2005 and behind it from 2006 to 2025, with the same return per unit of risk over the whole 90 years.

For a professional I would take a few things from this. Judge a minimum variance mandate on its risk and on its return per unit of risk, not on beating the market in a given decade, because ten-year stretches more than 5 points a year behind are part of its record. Put a cap on the weights, since without one the portfolio leaned on two or three industries at a time. And watch the gap between the volatility the portfolio expects and the volatility it delivers: on these data the two were close on average, and a widening gap is an early sign that the covariance estimate has stopped working.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily value-weighted returns of the 49 US industry portfolios, and the US market excess return (Mkt-RF) and one-month Treasury bill rate (RF) of the Fama/French factor file, July 1926 to December 2025. Daily total returns of 17 iShares MSCI country funds (EWA, EWC, EWD, EWG, EWH, EWI, EWJ, EWK, EWL, EWM, EWN, EWO, EWP, EWQ, EWS, EWU, EWW) and the SPDR S&P 500 ETF (SPY) via FinancialModelingPrep, March 1996 to December 2025.

**How the series is built:** the 49 industries group every NYSE, AMEX and Nasdaq share by its SIC code each June, weighted by market value. The market is Mkt-RF plus RF, the value-weighted return of all those shares. Some industries start later (Healthcare, Software, Defense, Precious Metals and a few more); each enters the portfolio once it has ten years of returns.

**What I did to it:** I compounded the daily industry returns to months. Every month from July 1936 the portfolio takes the long-only, fully invested weights with the lowest variance given the sample covariance of the 120 months before, and holds them for the next month, so no weight is set with a return it is then measured on. Weights drift with returns within the month, turnover is the sum of the changes back to the new weights (6.8% of the portfolio a month on average), and every trade costs 0.5% of the amount traded, about 0.4% a year. The CAPM alpha and beta come from a regression of the monthly excess return on the market's, with Newey-West standard errors; the Sharpe ratios are compared with the Jobson-Korkie test with Memmel's correction. The country funds use the same walk-forward backtest on daily returns, with lookbacks of 504 and 1,260 trading days, both compared from April 2001.

**Limits:** industry portfolios are themselves diversified, so the test is about mixing industries and not about picking single shares, which is what Clarke, de Silva and Thorley tested. Their result from 1968 differs from mine in the size of the gap with the market, not in its direction. A cost of 0.5% per trade is a simplification. The country funds cover 25 years, too short to say much about their return, and their returns are in US dollars.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's portfolios and factors, sets the minimum variance weights and runs the walk-forward backtest of the country funds ([Portfolio docs](/projects/financetoolkit/docs/portfolio)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Harry Markowitz, [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} (Journal of Finance, 1952). Roger Clarke, Harindra de Silva and Steven Thorley, [Minimum-Variance Portfolios in the U.S. Equity Market](https://doi.org/10.3905/jpm.2006.661366){:target="_blank"} (Journal of Portfolio Management, 2006). Ravi Jagannathan and Tongshu Ma, [Risk Reduction in Large Portfolios: Why Imposing the Wrong Constraints Helps](https://doi.org/10.1111/1540-6261.00580){:target="_blank"} (Journal of Finance, 2003).

{% include ft-charts-script.html %}

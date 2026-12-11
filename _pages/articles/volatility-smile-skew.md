---
title: "Black-Scholes and the Volatility Smile, Tested Since 1990"
seo_title: "Volatility Smile and Skew: Crash Odds in S&P 500 Options"
date: 2027-05-27 15:00:00 +0200
last_modified_at: 2027-05-27
permalink: /articles/volatility-smile-skew
excerpt: "From 1990 to 2024, S&P 500 options priced the chance of a two-standard-deviation fall over the next 30 days at 8.2% on average. Black-Scholes says 2.3%. It happened after 1.6% of days."
description: "The volatility smile tested on S&P 500 options, 1990 to 2024: the Cboe SKEW index priced an 8.2% chance of a two-sigma monthly fall, Black-Scholes 2.3%, actual 1.6%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Black-Scholes gives every strike the same volatility. After the 1987 crash, S&P 500 options charged more for protection against a fall. Over 35 years of data, I tested whether the falls they priced in came."
key_points:
  - "From 1990 to 2024, S&P 500 options priced the chance of a 30-day fall of more than two standard deviations at 8.2% on average, against 2.3% under Black-Scholes. It happened after 1.6% of trading days."
  - "The Cboe SKEW index never fell to the 100 of a normal distribution: its low was 101.2 on 19 March 1991. Its average rose from 116.3 in 1990 to 2007 to 128.1 in 2008 to 2024, while the skewness of monthly returns stayed between -0.6 and -0.8."
  - "Measured against the past month's volatility instead of the VIX, two-sigma falls came after 4.3% of days, about half what options priced. A high SKEW was followed by slightly more falls (2.4% against 1.8%), not the 12.8% it priced."
cover:
  image: /assets/images/articles/volatility-smile-skew/cover.jpg
  alt: "Painting of a man on a golden throne at a banquet who looks up in alarm at a sword hanging by a single hair above his head, while a bearded ruler in red stands behind him."
  credit: "The Sword of Damocles, Richard Westall, 1812, Ackland Art Museum, photo by Cotinis, CC0 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:The_Sword_of_Damocles_by_Richard_Westall.jpg"
  position: "50% 30%"
  creator: "Richard Westall"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

From January 1990 to November 2024, S&P 500 options priced the chance that the index would fall more than two standard deviations over the next 30 days at 8.2% on an average day. The Black-Scholes model, with its bell curve of returns, puts that chance at 2.3%. The fall came after 1.6% of those days.

What do option prices say about crash fears, and were they right? They say that a large fall is three to four times as likely as Black-Scholes allows, and they said so in every year from 1990 to 2024. Measured against the volatility that options themselves implied, the falls came less often than even Black-Scholes expected. Against the volatility the market had just shown, they came about twice as often as Black-Scholes expected and half as often as options priced, and that difference is what a buyer of crash protection paid for. I use the Cboe SKEW index, the VIX and the S&P 500 from 1990 to 2024.

## SKEW Never Fell to the 100 That Black-Scholes Implies

Fischer Black and Myron Scholes priced an option in [The Pricing of Options and Corporate Liabilities](https://doi.org/10.1086/260062){:target="_blank"} (Journal of Political Economy, 1973) by assuming that the log return of the underlying is normally distributed with one constant volatility. Read back from market prices, that gives one implied volatility for every strike. Before October 1987, S&P 500 options came close to that, with a mild, symmetric smile. After the crash the curve tilted: out-of-the-money puts traded at higher implied volatilities than out-of-the-money calls, which Cboe's [SKEW white paper](https://cdn.cboe.com/resources/indices/documents/SKEWwhitepaperjan2011.pdf){:target="_blank"} describes as a smile that "lost its symmetry". David Bates called it [post-'87 crash fears](https://doi.org/10.1016/S0304-4076%2899%2900021-4){:target="_blank"} (Journal of Econometrics, 2000) and found that the options priced in strongly negatively skewed returns.

Cboe measures that tilt with the SKEW index. It reads the skewness of the S&P 500's 30-day return from out-of-the-money options, using the method of Gurdip Bakshi, Nikunj Kapadia and Dilip Madan, and sets SKEW at 100 minus 10 times that skewness. A normal distribution, the Black-Scholes case, has a skewness of zero and a SKEW of 100. The monthly average of the index from 1990 to 2024:

{% capture code_skew %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^SKEW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
skew = prices["Close"].squeeze()
skew.index = skew.index.to_timestamp()

# 100 is a normal distribution of 30-day returns, the Black-Scholes case
monthly_average = skew.resample("ME").mean()
lowest, highest, average = skew.min(), skew.max(), skew.mean()
average_by_period = {"1990 to 2007": skew.loc[:"2007"].mean(), "2008 to 2024": skew.loc["2008":].mean()}
```
{% endcapture %}
{% include ft-chart.html id="vsm-skew" src="/assets/data/article-charts.json" label="Cboe SKEW index, monthly average, against the 100 of a normal distribution, 1990 to 2024" code=code_skew mcp="What was the yearly close of the Cboe SKEW index ^SKEW from 1990 to 2024?" %}

**In 8,743 trading days from 1990 to 2024, SKEW never fell to 100: its low was 101.2 on 19 March 1991, and it averaged 122.0.** The index also drifted up. It averaged 116.3 from 1990 to 2007 and 128.1 from 2008 to 2024, with its high of 180.1 on 24 December 2024. Options have charged more for the left tail in every year of the data, and more in the second half than in the first.

## Options Priced a Two-Sigma Fall at 8.2%; It Came After 1.6% of Days

A skewness of -2.2, the SKEW average, is hard to picture, so Cboe translates it into odds. Add the skewness to a normal distribution, as a Gram-Charlier expansion does, and read off the chance that the 30-day return ends more than two or three standard deviations below its mean. At a SKEW of 100 that is 2.3% and 0.13%; at 120 it is 7.7% and 1.3%. Cboe uses the VIX, the implied volatility of 30-day S&P 500 options, as the standard deviation. I did the same for every trading day, and counted how often the S&P 500 then fell that far:

{% capture code_odds %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy import stats

from financetoolkit import Toolkit


def close(ticker):
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    series = toolkit.get_historical_data(period="daily")["Close"].squeeze()
    series.index = series.index.to_timestamp()
    return series


skew, vix, sp500 = close("^SKEW"), close("^VIX"), close("^GSPC")

# each day's S&P 500 log return over the next 30 calendar days (last window starts 29 November 2024)
days = pd.DataFrame({"skew": skew, "vix": vix}).dropna().loc[:"2024-11-29"]
ahead = [sp500.index.searchsorted(day + pd.Timedelta(days=30)) for day in days.index]
days["return"] = np.log(sp500.iloc[ahead].values / sp500.loc[days.index].values)

# standard deviations below the mean, with the VIX scaled to 30 days as the standard deviation
days["z"] = (days["return"] - days["return"].mean()) / (days["vix"] / 100 * np.sqrt(30 / 365))

# Cboe's translation of SKEW: a normal distribution with the risk-neutral skewness added (Gram-Charlier)
skewness = (100 - days["skew"]) / 10
odds = pd.DataFrame({
    "Normal distribution (Black-Scholes)": {k: stats.norm.cdf(-k) for k in (2, 3)},
    "Priced in options (SKEW)": {k: (stats.norm.cdf(-k) - skewness / 6 * (k**2 - 1) * stats.norm.pdf(k)).mean() for k in (2, 3)},
    "Happened": {k: (days["z"] < -k).mean() for k in (2, 3)},
})
```
{% endcapture %}
{% include ft-chart.html id="vsm-odds" src="/assets/data/article-charts.json" label="Chance of a 30-day S&P 500 fall of two and three standard deviations: normal distribution, priced in by SKEW and realised, 1990 to 2024" code=code_odds mcp="What were the daily closes of the Cboe SKEW index ^SKEW and the VIX ^VIX in October 2008 and March 2020?" %}

**Options priced the chance of a two-sigma fall over 30 days at 8.2% on an average day; it came after 1.6% of days, less than the 2.3% of Black-Scholes.** For a three-sigma fall the gap was 1.4% priced against 0.38% realised. On these odds a buyer of crash protection paid for about five times as many falls as came. The other tail was almost empty: a rise of more than two standard deviations followed 0.06% of days. So the options got the direction right, since large moves were nearly all falls, and the size wrong.

The 1.6% also overstates how often it happened. The 141 days with a two-sigma fall sit in 36 of the 419 months, most of them in 2001, 2008, 2011, 2015, 2018 and 2020, because one fall counts on every day whose 30-day window contains it.

## Options Expected Three Times the Skewness That Returns Had

Next to the odds at one threshold, the skewness says something about the whole shape of the distribution. The SKEW reading turned back into skewness, against the skewness of the S&P 500's monthly log returns, in five-year periods:

{% capture code_skewness %}
```python
# pip install financetoolkit
import numpy as np
from scipy import stats

from financetoolkit import Toolkit

toolkit = Toolkit(["^SKEW", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-12-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()
skew, sp500 = prices["^SKEW"].dropna().loc["1990":], prices["^GSPC"].dropna()

# priced in: Cboe's SKEW = 100 - 10 x skewness, turned around; realised: monthly log returns
monthly = np.log(sp500.resample("ME").last()).diff().loc["1990-01":"2024-12"]
skewness = {
    f"{start} to {start + 4}": {
        "Priced in options": ((100 - skew.loc[str(start):str(start + 4)]) / 10).mean(),
        "Realised": stats.skew(monthly.loc[str(start):str(start + 4)]),
    }
    for start in range(1990, 2025, 5)
}
```
{% endcapture %}
{% include ft-chart.html id="vsm-skewness" src="/assets/data/article-charts.json" label="Skewness of the S&P 500's monthly return, priced in options against realised, five-year periods, 1990 to 2024" code=code_skewness mcp="What was the skewness of the monthly returns of the S&P 500 ^GSPC from January 1990 to December 2024?" %}

**Options priced a skewness of -2.2 on average from 1990 to 2024, three times the -0.72 of monthly returns.** Both were negative in every period, so the market's returns did lean towards large falls, as the smile says. But the two moved apart. The priced-in skewness went from -1.6 in the early 1990s to -3.7 in 2020 to 2024, while the realised skewness was -0.62 from 1990 to 2007 and -0.78 from 2008 to 2024, so the left tail got more expensive without getting much fatter.

One reading of the gap is a risk premium. Investors who hold stocks pay for puts as insurance, and the sellers of that insurance, who carry the loss in a crash, ask to be paid for it. Nicolas Bollen and Robert Whaley found that net buying of index puts moves the shape of the smile and that selling those options earned abnormal returns. That is my reading of why the gap is so wide; the data shows the gap, not who pays it.

## A High SKEW Was Followed by More Falls, Not 12.8% of Them

If SKEW carries information, the days it was highest should precede more falls. I sorted the days into fifths by SKEW and counted the falls after each:

{% capture code_fifths %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit


def close(ticker):
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    series = toolkit.get_historical_data(period="daily")["Close"].squeeze()
    series.index = series.index.to_timestamp()
    return series


skew, vix, sp500 = close("^SKEW"), close("^VIX"), close("^GSPC")

days = pd.DataFrame({"skew": skew, "vix": vix}).dropna().loc[:"2024-11-29"]
ahead = [sp500.index.searchsorted(day + pd.Timedelta(days=30)) for day in days.index]
days["return"] = np.log(sp500.iloc[ahead].values / sp500.loc[days.index].values)
days["z"] = (days["return"] - days["return"].mean()) / (days["vix"] / 100 * np.sqrt(30 / 365))

# days sorted into fifths by SKEW, and how often a fall of two or three standard deviations followed
days["fifth"] = pd.qcut(days["skew"], 5, labels=False)
fifths = days.groupby("fifth").agg(
    lowest=("skew", "min"),
    highest=("skew", "max"),
    two_sigma=("z", lambda z: (z < -2).mean()),
    three_sigma=("z", lambda z: (z < -3).mean()),
    vix=("vix", "mean"),
)
```
{% endcapture %}
{% include ft-chart.html id="vsm-fifths" src="/assets/data/article-charts.json" label="Share of days followed by a 30-day S&P 500 fall of two and three standard deviations, by fifth of SKEW, 1990 to 2024" code=code_fifths mcp="What were the daily closes of the Cboe SKEW index ^SKEW and the S&P 500 ^GSPC from January to March 2020?" %}

**In the highest fifth of SKEW, above 129, a two-sigma fall followed 2.4% of days, against 1.8% in the lowest fifth; options priced 12.8% and 5.3%.** The relation is weak and not in order: the middle fifths had the fewest falls, at 1.1%. Where options priced 2.4 times the odds in the top fifth, the falls came 1.4 times as often. The two worst 30-day windows show why a single reading says little. The window from 20 February 2020, a fall of 41% in log terms, began with SKEW at 137, higher than on 90% of days. The one from 26 September 2008 began at 110.6, lower than on 93% of days.

SKEW also tends to be high when the VIX is low. The VIX averaged 17.1 in the top fifth against 21.0 in the bottom one, and the two moved against each other with a correlation of -0.17. A high SKEW in a calm market says that the options market prices a fall as unlikely but steep, which fits Cboe's own observation that the highest SKEW readings get lower once the VIX rises above 40.

## The Yardstick Decides How Often the Falls Came

The 1.6% depends on using the VIX as the standard deviation. The VIX is the market's price of volatility, and it was above the volatility of the next 30 days on 86% of days, so a two-sigma move by its measure is a large one. A risk model would more often use recent volatility. With the standard deviation of the past 21 trading days instead, and as a check, over the two halves of the period:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy import stats

from financetoolkit import Toolkit


def close(ticker):
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-11-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    series = toolkit.get_historical_data(period="daily")["Close"].squeeze()
    series.index = series.index.to_timestamp()
    return series


skew, vix, sp500 = close("^SKEW"), close("^VIX"), close("^GSPC")

days = pd.DataFrame({"skew": skew, "vix": vix}).dropna().loc["1990-01-01":"2024-11-29"]
ahead = [sp500.index.searchsorted(day + pd.Timedelta(days=30)) for day in days.index]
days["return"] = np.log(sp500.iloc[ahead].values / sp500.loc[days.index].values)
excess = days["return"] - days["return"].mean()

# two yardsticks: the VIX scaled to 30 days, and the volatility of the past 21 trading days
past_month = (np.log(sp500).diff().rolling(21).std() * np.sqrt(21)).reindex(days.index)
days["z vix"] = excess / (days["vix"] / 100 * np.sqrt(30 / 365))
days["z past month"] = excess / past_month
days["priced"] = stats.norm.cdf(-2) + (days["skew"] - 100) / 10 / 6 * 3 * stats.norm.pdf(2)

periods = {"1990 to 2024": days, "1990 to 2007": days.loc[:"2007"], "2008 to 2024": days.loc["2008":]}
two_sigma = pd.DataFrame({
    name: {
        "Priced in options (SKEW)": part["priced"].mean(),
        "Happened, VIX yardstick": (part["z vix"] < -2).mean(),
        "Happened, past-month yardstick": (part["z past month"] < -2).mean(),
    }
    for name, part in periods.items()
})
```
{% endcapture %}
{% include ft-chart.html id="vsm-periods" src="/assets/data/article-charts.json" label="Chance of a 30-day S&P 500 fall of two standard deviations, priced in by SKEW and realised with two yardsticks, 1990 to 2024 and two halves" code=code_periods mcp="What was the daily close of the VIX ^VIX and the 21-day rolling volatility of the S&P 500 ^GSPC from January 2008 to December 2024?" %}

**Against the past month's volatility, two-sigma falls came after 4.3% of days, almost twice the Black-Scholes 2.3% and about half the 8.2% that options priced.** At three standard deviations the two met: 1.4% priced and 1.4% realised. So whether options overpriced the left tail depends on which volatility the tail is measured from. Against the VIX, the options charged for a fat left tail on top of a volatility that was already high. Against recent volatility, a fat left tail did show up, and Black-Scholes was the model that missed it.

The split shows the second trap: the price rose with the risk. From 1990 to 2007 options priced 6.7% and the falls came after 0.9% of days on the VIX yardstick. From 2008 to 2024 the price was 9.8% and the falls came after 2.4%. Priced odds were seven times the realised ones in the first half and four times in the second. A comparison over 35 years hides that most of the falls came in the second half.

The third trap is overlap. Daily windows of 30 days share most of their days, so the 141 two-sigma days are closer to 36 episodes. The gap of 0.6 percentage points between the top and bottom fifth of SKEW rests on 11 months with a fall against six, which is why I read it as no reliable signal.

## What This Means for Pricing Crash Protection

From 1990 to 2024 the S&P 500 options market never priced the bell curve that Black-Scholes assumes. On an average day it put the odds of a two-sigma fall over 30 days at 8.2%, against 2.3% for a normal distribution. Against the VIX, those falls came after 1.6% of days; against the past month's volatility, after 4.3%. Both are below the price, so the volatility smile carried a premium on top of the fatter left tail it described.

For a professional, three things follow. Black-Scholes with one volatility understates the cost of out-of-the-money puts, so a hedge budget or a risk model built on at-the-money volatility will be wrong on the downside. The smile itself is a price, with a premium in it, so the odds read from SKEW or from the put skew are not a forecast of how often the market falls. And a single SKEW reading is a weak timing signal: the worst 30-day window of the period began at a high SKEW and the second worst at a low one.

The series to watch are SKEW next to the VIX, since a high SKEW with a low VIX prices a rare, steep fall, and the realised frequency of two- and three-sigma falls against recent volatility. Those falls cluster in a few episodes, so a decade without one says little about the next. What would change the conclusion is a period in which the falls came as often as SKEW priced them; there was none between 1990 and 2024.

### Data and method

**Source:** daily closes of the Cboe SKEW index and the Cboe VIX index from January 1990 to December 2024, and of the S&P 500 (S&P Dow Jones Indices) from November 1989 to December 2024, via Yahoo Finance. The translation of SKEW into odds follows Table 2 of Cboe's SKEW white paper.

**How the series is built:** Cboe calculates SKEW from the prices of out-of-the-money S&P 500 options with about 30 days to expiry, as 100 minus 10 times the risk-neutral skewness of the 30-day log return. The VIX is the implied volatility of 30-day S&P 500 options. The S&P 500 is a price index without dividends.

**What I did to it:** the odds priced in options are a normal distribution with the SKEW skewness added in a Gram-Charlier expansion, which reproduces Cboe's table (2.30% at 100, 7.70% at 120). The realised 30-day return runs from each trading day to the first trading day 30 calendar days later; the last window starts on 29 November 2024 so every window ends within 2024. A fall counts when the return falls short of the 1990 to 2024 average 30-day return (0.69%) by more than two or three times the VIX scaled to 30 days, or the standard deviation of the past 21 trading days scaled to 21 days. The realised skewness uses month-end to month-end log returns. Days with no SKEW or VIX close are left out, which leaves 8,722 days.

**Limits:** SKEW comes from far out-of-the-money options, which trade less than those near the money, so a single day's reading is noisy. Skewness from 60 monthly returns is noisy and moved by single months such as October 2008. The odds are risk-neutral, priced with a premium in them, so they are not the market's forecast. Option chains for the whole smile are not part of this data; SKEW summarises it in one number.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and calculates the [skewness](/projects/financetoolkit/docs/risk). The Python button on each chart shows the code and the MCP button a question that returns the same kind of data. How often stock returns break the bell curve is the subject of [fat tails in stock returns](/articles/fat-tails-stock-returns), and the fall that started the smile is that of [Black Monday in 1987](/articles/black-monday-1987).

**Further reading:** Gurdip Bakshi, Nikunj Kapadia and Dilip Madan, [Stock Return Characteristics, Skew Laws, and the Differential Pricing of Individual Equity Options](https://doi.org/10.1093/rfs/16.1.0101){:target="_blank"} (Review of Financial Studies, 2003). Nicolas Bollen and Robert Whaley, [Does Net Buying Pressure Affect the Shape of Implied Volatility Functions?](https://doi.org/10.1111/j.1540-6261.2004.00647.x){:target="_blank"} (Journal of Finance, 2004). Mark Rubinstein, [Implied Binomial Trees](https://doi.org/10.1111/j.1540-6261.1994.tb00079.x){:target="_blank"} (Journal of Finance, 1994).

{% include ft-charts-script.html %}

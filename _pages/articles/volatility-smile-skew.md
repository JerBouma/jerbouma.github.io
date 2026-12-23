---
title: "Black-Scholes and the Volatility Smile, Tested Since 1990"
seo_title: "Volatility Smile and Skew: Crash Odds in S&P 500 Options"
date: 2028-08-29 15:00:00 +0200
last_modified_at: 2027-05-27
permalink: /articles/volatility-smile-skew
excerpt: "Since 1990, S&P 500 options have priced a large one-month fall as more than three times as likely as the bell curve of Black-Scholes allows. Large falls did come more often than the bell curve says, but far less often than options priced."
description: "The volatility smile tested on S&P 500 options, 1990 to 2025: options priced large monthly falls at more than three times the Black-Scholes odds, and the falls came more often than the bell curve says but far less often than priced."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Black-Scholes assumes one volatility, or size of swings, for every option. After the 1987 crash, S&P 500 options started to charge more for protection against a fall. With 36 years of data, I tested whether the falls they priced in came."
key_points:
  - "From 1990 to 2025, S&P 500 options priced a large fall over the next month as more than three times as likely as Black-Scholes, with its bell curve of returns, allows. They charged extra for that protection on every single day."
  - "Measured against the swings the market had just shown, such falls came about twice as often as the bell curve says and about half as often as options priced. Crash protection cost more than it paid out, as insurance does."
  - "A high reading of the Cboe SKEW index, the price options put on a crash, was followed by hardly more falls than a low one."
cover:
  image: /assets/images/articles/volatility-smile-skew/cover.jpg
  alt: "Painting of a man on a golden throne at a banquet who looks up in alarm at a sword hanging by a single hair above his head, while a bearded ruler in red stands behind him."
  credit: "The Sword of Damocles, Richard Westall, 1812, Ackland Art Museum, photo by Cotinis, CC0 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:The_Sword_of_Damocles_by_Richard_Westall.jpg"
  position: "50% 30%"
  creator: "Richard Westall"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

An option on the S&P 500 is the right to buy or sell the index at a fixed price, the strike, on a set date. A put, the right to sell, pays out when the market falls, so investors use it as insurance. The prices of these options show what chance the market puts on a large fall. From January 1990 to December 2025 the options priced a large fall over the next 30 days at 8.4% on an average day. The Black-Scholes model, the textbook formula for pricing options, assumes that returns follow a bell curve and puts that chance at 2.3%. A large fall here is one of more than two standard deviations, which traders call a 'two-sigma' fall: about twice the typical size of the market's swing over such a month.

What do option prices say about crash fears, and were they right? The textbooks say that stock returns have more large falls than the bell curve allows, and protection against them costs more than it pays out on average, as insurance does. The data agrees with both. Measured against the swings the market had just shown, large falls came about twice as often as Black-Scholes expects, and about half as often as options priced.

How often the falls came depends on that yardstick, which I come back to at the end. Measured against the VIX, the size of the swings that option prices expect, they came even less often than the bell curve says, because the VIX was usually higher than the swings that followed. I use the S&P 500 and two indices of Cboe, the Chicago options exchange, from 1990 to 2025: the SKEW index and the VIX. Whether crash protection is worth its price is a different question, since that also depends on how deep the falls go and what a portfolio can bear.

## Options Always Charged Extra for Protection Against a Fall

Fischer Black and Myron Scholes priced an option in [The Pricing of Options and Corporate Liabilities](https://doi.org/10.1086/260062){:target="_blank"} (Journal of Political Economy, 1973) by assuming that returns follow a bell curve with one constant volatility, meaning swings of the same typical size. Their formula can also be run backwards, from the market price of an option to the volatility that the price assumes, which is called the implied volatility. If the model were right, every option on the S&P 500 would show the same implied volatility, whatever its strike. Before the crash of October 1987 the options came close to that. After it, puts, which pay out in a fall, became more expensive than calls, the right to buy, which pay out in a rise of the same size. The implied volatilities now differed from strike to strike, in a tilted curve known as the volatility smile. Cboe's [SKEW white paper](https://cdn.cboe.com/resources/indices/documents/SKEWwhitepaperjan2011.pdf){:target="_blank"} describes it as a smile that "lost its symmetry". David Bates called it [post-'87 crash fears](https://doi.org/10.1016/S0304-4076%2899%2900021-4){:target="_blank"} (Journal of Econometrics, 2000) and found that the options priced in returns that leaned strongly towards falls.

Cboe measures that tilt with the SKEW index. Skewness says whether returns lean to one side, and a negative skewness means large falls are more likely than rises of the same size. SKEW reads the skewness of the S&P 500's 30-day return from option prices, using the method of Gurdip Bakshi, Nikunj Kapadia and Dilip Madan. It is set at 100 for a bell curve, the Black-Scholes case, and rises the more the options lean towards falls. In 36 years the options never once priced that bell curve:

{% capture code_skew %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^SKEW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
skew = prices["Close"].squeeze()
skew.index = skew.index.to_timestamp()

# 100 is a normal distribution of 30-day returns, the Black-Scholes case
monthly_average = skew.resample("ME").mean()
lowest, highest, average = skew.min(), skew.max(), skew.mean()
average_by_period = {"1990 to 2007": skew.loc[:"2007"].mean(), "2008 to 2025": skew.loc["2008":].mean()}
```
{% endcapture %}
{% include ft-chart.html id="vsm-skew" src="/assets/data/article-charts.json" label="Cboe SKEW index, monthly average, against the 100 of a normal distribution, 1990 to 2025" code=code_skew mcp="What was the yearly close of the Cboe SKEW index ^SKEW from 1990 to 2025?" %}

**On none of the trading days from 1990 to 2025 did SKEW fall to 100, so options charged extra for protection against a fall every single day.** That price also went up over time. SKEW was clearly higher after 2008 than before it, and it reached its record in February 2025.

## Options Priced Large Falls Far More Often Than They Came

A SKEW reading is hard to picture, so Cboe translates it into odds: the chance that the 30-day return ends more than two standard deviations below its average. For a bell curve that is 2.3%, and at a SKEW of 120 it is close to 8%. Cboe uses the VIX, the volatility priced in 30-day S&P 500 options, as the standard deviation. I did the same for every trading day since 1990 and counted how often the S&P 500 then really fell that far:

{% capture code_odds %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy import stats

from financetoolkit import Toolkit


def close(ticker):
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    series = toolkit.get_historical_data(period="daily")["Close"].squeeze()
    series.index = series.index.to_timestamp()
    return series


skew, vix, sp500 = close("^SKEW"), close("^VIX"), close("^GSPC")

# each day's S&P 500 log return over the next 30 calendar days (last window starts 1 December 2025)
days = pd.DataFrame({"skew": skew, "vix": vix}).dropna().loc[:"2025-12-01"]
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
{% include ft-chart.html id="vsm-odds" src="/assets/data/article-charts.json" label="Chance of a 30-day S&P 500 fall of two and three standard deviations: normal distribution, priced in by SKEW and realised, 1990 to 2025" code=code_odds mcp="What were the daily closes of the Cboe SKEW index ^SKEW and the VIX ^VIX in October 2008 and March 2020?" %}

**Options priced the chance of a two-sigma fall at 8.4% on an average day, and it came after only 1.6% of days.** That is even less than the 2.3% of the bell curve, which looks odd for a market known for its crashes. This is because of the yardstick. The VIX was usually higher than the swings that followed, so by its measure a fall had to be very large to count. The options did get the direction right, since almost all of the large moves were falls and a rise of the same size hardly ever happened.

## Options Expected a More Lopsided Market Than There Was

Next to the odds of one size of fall, the skewness says something about the whole shape of returns. The lean towards falls that options priced, against the one the S&P 500's monthly returns really had:

{% capture code_skewness %}
```python
# pip install financetoolkit
import numpy as np
from scipy import stats

from financetoolkit import Toolkit

toolkit = Toolkit(["^SKEW", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()
skew, sp500 = prices["^SKEW"].dropna().loc["1990":], prices["^GSPC"].dropna()

# the last period takes in 2025 and has six years
periods = [(start, 2025 if start == 2020 else start + 4) for start in range(1990, 2025, 5)]

# priced in: Cboe's SKEW = 100 - 10 x skewness, turned around; realised: monthly log returns
monthly = np.log(sp500.resample("ME").last()).diff().loc["1990-01":"2025-12"]
skewness = {
    f"{start} to {end}": {
        "Priced in options": ((100 - skew.loc[str(start):str(end)]) / 10).mean(),
        "Realised": stats.skew(monthly.loc[str(start):str(end)]),
    }
    for start, end in periods
}
```
{% endcapture %}
{% include ft-chart.html id="vsm-skewness" src="/assets/data/article-charts.json" label="Skewness of the S&P 500's monthly return, priced in options against realised, seven periods, 1990 to 2025" code=code_skewness mcp="What was the skewness of the monthly returns of the S&P 500 ^GSPC from January 1990 to December 2025?" %}

**Options priced about three times as much lean towards falls as the S&P 500's monthly returns went on to show.** Both were negative in every period, so returns did lean towards large falls, as the smile says. The gap did widen, though. The skewness priced in options more than doubled from the early 1990s to the years since 2020, while that of actual returns jumped from one period to the next without a clear trend.

I read the gap as a risk premium, an extra reward for carrying a risk. Investors who own shares buy puts as insurance, and the sellers of that insurance, who carry the loss in a crash, want to be paid for it. Nicolas Bollen and Robert Whaley found that when investors buy more index puts than they sell, the shape of the smile changes, and that selling those options earned unusually high returns. The data here shows the gap, not who pays it.

## A High SKEW Hardly Warned of a Fall

If SKEW warns of falls, the days on which it was highest should be followed by more falls. So I sorted the days into five groups of equal size by SKEW and counted the falls after each:

{% capture code_fifths %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit


def close(ticker):
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    series = toolkit.get_historical_data(period="daily")["Close"].squeeze()
    series.index = series.index.to_timestamp()
    return series


skew, vix, sp500 = close("^SKEW"), close("^VIX"), close("^GSPC")

days = pd.DataFrame({"skew": skew, "vix": vix}).dropna().loc[:"2025-12-01"]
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
{% include ft-chart.html id="vsm-fifths" src="/assets/data/article-charts.json" label="Share of days followed by a 30-day S&P 500 fall of two and three standard deviations, by fifth of SKEW, 1990 to 2025" code=code_fifths mcp="What were the daily closes of the Cboe SKEW index ^SKEW and the S&P 500 ^GSPC from January to March 2020?" %}

**After the fifth of days with the highest SKEW a two-sigma fall came slightly more often than after the fifth with the lowest, a difference that could simply be chance.** On those high days options priced such a fall at more than 13%, and it came after about 2% of them.

The two worst 30-day stretches show why one reading says little. The fall of about a third that began in February 2020, as the pandemic spread to Europe and the United States, started with SKEW higher than on most days. The one that began in late September 2008, less than two weeks after Lehman Brothers failed, started with SKEW lower than on most days.

A high SKEW also tends to come with a low VIX. In a calm market, a high SKEW says that options price a fall as unlikely but steep, which fits Cboe's own observation that SKEW comes down once the VIX rises sharply.

## The Yardstick Decides How Often the Falls Came

There are three traps in reading these numbers. The first is the yardstick. Whether a fall counts as two standard deviations depends on what the standard deviation is. So far that was the VIX, the volatility the options market charges, and it was higher than the volatility that followed on most days, so by that yardstick a fall had to be large to count. A risk model would more often use the swings of the past month. With that yardstick, the falls came closer to what options priced:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy import stats

from financetoolkit import Toolkit


def close(ticker):
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    series = toolkit.get_historical_data(period="daily")["Close"].squeeze()
    series.index = series.index.to_timestamp()
    return series


skew, vix, sp500 = close("^SKEW"), close("^VIX"), close("^GSPC")

days = pd.DataFrame({"skew": skew, "vix": vix}).dropna().loc["1990-01-01":"2025-12-01"]
ahead = [sp500.index.searchsorted(day + pd.Timedelta(days=30)) for day in days.index]
days["return"] = np.log(sp500.iloc[ahead].values / sp500.loc[days.index].values)
excess = days["return"] - days["return"].mean()

# two yardsticks: the VIX scaled to 30 days, and the volatility of the past 21 trading days
past_month = (np.log(sp500).diff().rolling(21).std() * np.sqrt(21)).reindex(days.index)
days["z vix"] = excess / (days["vix"] / 100 * np.sqrt(30 / 365))
days["z past month"] = excess / past_month
days["priced"] = stats.norm.cdf(-2) + (days["skew"] - 100) / 10 / 6 * 3 * stats.norm.pdf(2)

periods = {"1990 to 2025": days, "1990 to 2007": days.loc[:"2007"], "2008 to 2025": days.loc["2008":]}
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
{% include ft-chart.html id="vsm-periods" src="/assets/data/article-charts.json" label="Chance of a 30-day S&P 500 fall of two standard deviations, priced in by SKEW and realised with two yardsticks, 1990 to 2025 and two halves" code=code_periods mcp="What was the month-end close of the VIX ^VIX and the volatility of the S&P 500 ^GSPC within each month from January 2008 to December 2025?" %}

**Against the past month's volatility, two-sigma falls came after about 4% of days, almost twice the 2.3% of the bell curve and about half the 8.4% that options priced.** So both textbook claims hold: returns have more large falls than Black-Scholes allows, and options still charged more for them than they paid out. With the same yardstick, the price and the frequency of the very largest falls, of three standard deviations, came close to each other, so the overpricing sat mostly in the less extreme ones.

The second trap is the period. After 2008 options charged more for a fall than before, and the falls also came more often, with either yardstick. One average over 36 years hides that most of the falls came in the second half.

The third trap is overlap. One fall counts on every day whose 30-day window contains it, so the many days followed by a fall come from a small number of separate episodes. Many came in 2001, after the dotcom bubble burst, in the financial crisis of 2008 and in 2020, when the pandemic hit, and those years carry much of the result.

## What This Means for Pricing Crash Protection

From 1990 to 2025 the S&P 500 options market never priced the bell curve that Black-Scholes assumes. It priced large falls as far more likely than the bell curve allows. Measured against recent swings, they did come more often than the bell curve says, but less often than options priced. So the volatility smile carried an insurance premium on top of the extra risk of large falls that it described.

Black-Scholes with one volatility understates what out-of-the-money puts cost, those with a strike well below today's index. A hedge budget or a risk model built on at-the-money volatility, that of options with a strike near today's index, will therefore be wrong on the downside. The odds read from SKEW, however, are a price with a premium in it and not a forecast of how often the market falls. Next to that, a single SKEW reading is a weak timing signal: the worst 30-day window of the period began at a high SKEW and the second worst at a low one.

I would watch SKEW next to the VIX, since a high SKEW with a low VIX prices a rare but steep fall, and how often large falls come measured against recent volatility. Those falls bunch together in a few episodes, so a decade without one says little about the next. What would change the conclusion is a long stretch in which the falls came as often as SKEW priced them. Single years such as 2001 and 2008 did reach that, but none of the periods of five or six years since 1990 did, with either yardstick.

### Data and method

**Source:** daily closes of the Cboe SKEW index and the Cboe VIX index from January 1990 to December 2025, and of the S&P 500 (S&P Dow Jones Indices) from November 1989 to December 2025, via Yahoo Finance. The translation of SKEW into odds follows Table 2 of Cboe's SKEW white paper.

**How the series is built:** Cboe calculates SKEW from the prices of out-of-the-money S&P 500 options with about 30 days to expiry, as 100 minus 10 times the risk-neutral skewness of the 30-day log return. The VIX is the implied volatility of 30-day S&P 500 options. The S&P 500 is a price index without dividends.

**What I did to it:** the odds priced in options are a normal distribution with the SKEW skewness added in a Gram-Charlier expansion, which reproduces Cboe's table (2.30% at 100, 7.70% at 120). The realised 30-day return runs from each trading day to the first trading day 30 calendar days later; the last window starts on 1 December 2025 so every window ends within 2025. A fall counts when the return falls short of the 1990 to 2025 average 30-day return (0.70%) by more than two or three times the VIX scaled to 30 days, or the standard deviation of the past 21 trading days scaled to 21 days. The realised skewness uses month-end to month-end log returns. Days with no SKEW or VIX close are left out, which leaves 8,972 days. The fall in the worst window is given as a simple return. The last of the seven periods has six years, 2020 to 2025.

**Limits:** SKEW comes from far out-of-the-money options, which trade less than those near the money, so a single day's reading is noisy. Skewness from 60 or 72 monthly returns is noisy and moved by single months such as October 2008. The odds are risk-neutral, priced with a premium in them, so they are not the market's forecast. Option chains for the whole smile are not part of this data; SKEW summarises it in one number.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and calculates the [skewness](/projects/financetoolkit/docs/risk). The Python button on each chart shows the code and the MCP button a question that returns the same kind of data. How often stock returns break the bell curve is the subject of [fat tails in stock returns](/articles/fat-tails-stock-returns), and the fall that started the smile is that of [Black Monday in 1987](/articles/black-monday-1987).

**Further reading:** Gurdip Bakshi, Nikunj Kapadia and Dilip Madan, [Stock Return Characteristics, Skew Laws, and the Differential Pricing of Individual Equity Options](https://doi.org/10.1093/rfs/16.1.0101){:target="_blank"} (Review of Financial Studies, 2003). Nicolas Bollen and Robert Whaley, [Does Net Buying Pressure Affect the Shape of Implied Volatility Functions?](https://doi.org/10.1111/j.1540-6261.2004.00647.x){:target="_blank"} (Journal of Finance, 2004). Mark Rubinstein, [Implied Binomial Trees](https://doi.org/10.1111/j.1540-6261.1994.tb00079.x){:target="_blank"} (Journal of Finance, 1994).

{% include ft-charts-script.html %}

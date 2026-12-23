---
title: "The VIX and Future Volatility: The Variance Premium Tested"
seo_title: "Variance Risk Premium: The VIX Against Realised Volatility"
date: 2028-09-19 15:00:00 +0200
last_modified_at: 2027-06-03
permalink: /articles/variance-risk-premium
excerpt: "From 1990 to 2025 the VIX was usually a few points above the volatility that followed. Selling that gap paid in most months, and a handful of crash months took back almost a quarter of the gains."
description: "The variance risk premium tested, 1990 to 2025: implied volatility was usually above what followed, in five markets, and selling the gap lost heavily in crashes."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Option buyers pay for volatility before it happens, and option sellers carry the risk that more of it comes. Over 36 years of the VIX, I tested how much the buyers overpaid and what the sellers got for it."
key_points:
  - "The VIX told calm months from turbulent ones well, but it was above the volatility that followed on most days, by about 4 points on average."
  - "Selling that gap paid in about five months of every six, and five crash months took back almost a quarter of 36 years of gains."
  - "A high premium pointed to better S&P 500 returns until 2007. Since 2008 the link could simply be chance, and a few crash months decide it."
cover:
  image: /assets/images/articles/variance-risk-premium/cover.jpg
  alt: "Coloured aquatint of a high, grey room with round skylights and two wall clocks, where men in top hats and long coats talk in groups and write at wooden desks."
  credit: "Lloyd's Subscription Room, Thomas Rowlandson and Augustus Charles Pugin, The Microcosm of London, 1809, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Microcosm_of_London_Plate_049_-_Lloyd%27s_Subscription_Room.jpg"
  position: "50% 60%"
  creator: "Thomas Rowlandson and Augustus Charles Pugin"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1990 to 2025 the VIX, the volatility that S&P 500 options price in for the coming month, averaged about 19.5%. The volatility the S&P 500 actually had in the month that followed averaged about 15.4%. Both measure how much the index moves, as a percentage per year.

Is the VIX a good forecast of what comes next, and who earns the gap? The textbook answer is that an option is insurance, and insurance has to cost more than it pays out on average, or nobody would sell it. The data fits that. The VIX was a good guide to whether a calm or a turbulent month was coming, but it was usually a few points too high. Selling that gap paid in most months and lost heavily in a few crashes. The gap is called the variance risk premium (variance is volatility squared), and it is part of what option protection costs. Trading costs and margin are left out, so this is not the return of a strategy. I use the Cboe VIX index and the S&P 500 from 1990 to 2025, and four other volatility indices from 2008.

## The VIX Was Usually Higher Than the Volatility That Followed

Cboe introduced the VIX in 1993, from a design by Robert Whaley in [Derivatives on Market Volatility: Hedging Tools Long Overdue](https://doi.org/10.3905/jod.1993.407868){:target="_blank"} (Journal of Derivatives, 1993). Since 2003 it has been calculated from S&P 500 options across all strike prices, with a [method](https://cdn.cboe.com/api/global/us_indices/governance/VIX_Methodology.pdf){:target="_blank"} that Cboe and Goldman Sachs worked out and applied back to 1990. It is the volatility those options imply for the next 30 days, expressed per year. Realised volatility measures in the same way how much the index then really moved. Peter Carr and Liuren Wu defined the [variance risk premium](https://doi.org/10.1093/rfs/hhn038){:target="_blank"} (Review of Financial Studies, 2009) as the gap between the two.

If option prices were a fair forecast, the VIX would turn out too high about as often as too low:

{% capture code_gap %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^VIX", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()
vix, sp500 = prices["^VIX"].dropna(), prices["^GSPC"].dropna()
squared = np.log(sp500).diff() ** 2

# monthly: the VIX at the last close of a month against the realised volatility of the next month (annualised, in %)
month_variance = squared.resample("ME").sum() / squared.resample("ME").count() * 252
months = pd.DataFrame({
    "VIX": vix.resample("ME").last(),
    "Realised volatility": np.sqrt(month_variance.shift(-1)) * 100,
}).loc["1990-01":"2025-11"]

# daily: each close against the realised volatility of the next 21 trading days
ahead = np.sqrt(squared[::-1].rolling(21).sum()[::-1].shift(-1) * 252 / 21) * 100
days = pd.DataFrame({"vix": vix, "realised": ahead}).dropna().loc["1990-01-01":"2025-11-28"]
share_vix_above = (days["vix"] > days["realised"]).mean()
averages = days.mean()
```
{% endcapture %}
{% include ft-chart.html id="vrp-gap" src="/assets/data/article-charts.json" label="VIX at the start of each month against the realised volatility of the S&P 500 in that month, 1990 to 2025" code=code_gap mcp="What were the monthly closes of the VIX ^VIX and the S&P 500 ^GSPC from January 1990 to December 2025?" %}

**On 86% of trading days from 1990 to 2025, the VIX was above the volatility of the month that followed.** It was too low mainly in a few sudden falls, such as the autumn of 2008 and March 2020. The VIX only rises once such a fall has started, so it misses the jump in volatility and then stays high while the market calms down again.

## Selling Volatility Paid in Most Months, Until a Crash Came

On the other side sits the seller of volatility, who is paid for the insurance and pays out when the market moves a lot. Volatility can be sold through variance swaps, which are contracts on how much the market moves, or by selling options, for example put options, which pay their buyer when prices fall. Someone who sold that insurance on the S&P 500 every month collected the gap most of the time:

{% capture code_seller %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^VIX", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()
vix, sp500 = prices["^VIX"].dropna(), prices["^GSPC"].dropna()
squared = np.log(sp500).diff() ** 2

# the seller receives the VIX squared and pays the realised variance of the next month, in variance points
month_variance = squared.resample("ME").sum() / squared.resample("ME").count() * 252 * 1e4
payoff = (vix.resample("ME").last() ** 2 - month_variance.shift(-1)).loc["1990-01":"2025-11"]
cumulative = payoff.cumsum()
losing_months = (payoff < 0).sum()
share_taken_back = -payoff[payoff < 0].sum() / payoff[payoff > 0].sum()
five_worst = payoff.nsmallest(5)
```
{% endcapture %}
{% include ft-chart.html id="vrp-seller" src="/assets/data/article-charts.json" label="Cumulative payoff of selling one month of S&P 500 variance at the VIX squared, 1990 to 2025" code=code_seller mcp="What were the daily closes of the VIX ^VIX and the S&P 500 ^GSPC from August to December 2008?" %}

**The seller kept the premium in about five months of every six, and five crash months took back almost a quarter of what all the good months had paid.** Those five were September and October 2008, August 2011, March 2020 and April 2025, after the US tariff announcement of 2 April. The loss in March 2020 alone, when the pandemic closed much of Europe and the United States, was more than five years' worth of the average monthly gain.

That is why the premium exists, in my reading. The buyer is insured against the months in which shares fall and volatility jumps at the same time, which are the months in which most investors can least afford a loss, and the seller is paid for carrying them. The data shows how large that payment was and when the seller lost, not who was willing to pay it.

## A High VIX Was Followed by High Volatility, Just Less of It

A price with insurance on top can still be a good forecast. Linda Canina and Stephen Figlewski found that the implied volatility of S&P 100 options was a [poor forecast of realised volatility](https://doi.org/10.1093/rfs/5.3.659){:target="_blank"} (Review of Financial Studies, 1993). The VIX as it is calculated today did better at telling a calm month from a turbulent one:

{% capture code_fifths %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["^VIX", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()
vix, sp500 = prices["^VIX"].dropna(), prices["^GSPC"].dropna()
squared = np.log(sp500).diff() ** 2

month_variance = squared.resample("ME").sum() / squared.resample("ME").count() * 252
months = pd.DataFrame({
    "vix": vix.resample("ME").last(),
    "realised": np.sqrt(month_variance.shift(-1)) * 100,
    "past": np.sqrt(month_variance) * 100,
}).loc["1990-01":"2025-11"]

# months sorted into fifths by the VIX, and the volatility that followed
months["fifth"] = pd.qcut(months["vix"], 5, labels=["Lowest", "Second", "Middle", "Fourth", "Highest"])
fifths = months.groupby("fifth", observed=True)[["vix", "realised"]].mean()

# how much of next month's volatility the VIX and the past month explain
forecasts = {
    name: sm.OLS(months["realised"], sm.add_constant(months[[name]])).fit().rsquared
    for name in ("vix", "past")
}
mean_absolute_error = {name: (months[name] - months["realised"]).abs().mean() for name in ("vix", "past")}
```
{% endcapture %}
{% include ft-chart.html id="vrp-fifths" src="/assets/data/article-charts.json" label="Average VIX and realised S&P 500 volatility the month after, by fifth of the VIX, 1990 to 2025" code=code_fifths mcp="What were the monthly closes of the VIX ^VIX and the volatility of the S&P 500's ^GSPC daily returns in each month from January 1990 to December 2025?" %}

**The higher the VIX at the start of a month, the more the S&P 500 moved in it, and in each of five groups of months, from calm to nervous, the VIX was a few points too high.** In the calmest fifth of months realised volatility was about 9%, in the most nervous fifth about 26%. The VIX was better than the previous month's volatility at ranking months from calm to turbulent. Taken at face value, though, it missed by more, because the premium sits on top of every forecast.

## A High Premium Pointed to Higher Returns Until 2007

Tim Bollerslev, George Tauchen and Hao Zhou used the premium to forecast share returns, in [Expected Stock Returns and Variance Risk Premia](https://doi.org/10.1093/rfs/hhp008){:target="_blank"} (Review of Financial Studies, 2009). Next month's volatility is not yet known on the day of the forecast, so they compared the VIX with the volatility of the month just gone. After a wild month that can push the premium far below zero. They found that a high premium was followed by better stock returns, most clearly over the next three months. The paper appeared in 2009, so I split the data at the start of 2008. Most of the years after that are new data that the authors could not have seen:

{% capture code_returns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["^VIX", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()
vix, sp500 = prices["^VIX"].dropna(), prices["^GSPC"].dropna()
squared = np.log(sp500).diff() ** 2

# Bollerslev, Tauchen and Zhou: the VIX squared for one month minus the past month's realised variance (% squared)
premium = vix.resample("ME").last() ** 2 / 12 - squared.resample("ME").sum() * 1e4
month_end = sp500.resample("ME").last()
ahead = (np.log(month_end).shift(-3) - np.log(month_end)) * 4  # annualised log return over the next three months
frame = pd.DataFrame({"premium": premium, "ahead": ahead}).loc["1990-01":"2025-09"]

results = {}
for name, (start, end) in {"1990 to 2007": ("1990", "2007"), "2008 to 2025": ("2008", "2025")}.items():
    part = frame.loc[start:end].copy()
    part["fifth"] = pd.qcut(part["premium"], 5, labels=["Lowest", "Second", "Middle", "Fourth", "Highest"])
    regression = sm.OLS(part["ahead"], sm.add_constant(part["premium"])).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
    results[name] = {
        "return by fifth": part.groupby("fifth", observed=True)["ahead"].mean(),
        "t-statistic": regression.tvalues["premium"],
        "R squared": regression.rsquared,
    }

# the sensitivity check: 2008 to 2025 without March 2020, also without April 2025, and without 2008 and 2020
after = frame.loc["2008":]
checks = {
    "without March 2020": after.drop(pd.Timestamp("2020-03-31")),
    "without March 2020 and April 2025": after.drop(pd.to_datetime(["2020-03-31", "2025-04-30"])),
    "without 2008 and 2020": after[~after.index.year.isin([2008, 2020])],
}
t_statistics = {
    name: sm.OLS(part["ahead"], sm.add_constant(part["premium"])).fit(cov_type="HAC", cov_kwds={"maxlags": 3}).tvalues["premium"]
    for name, part in checks.items()
}
```
{% endcapture %}
{% include ft-chart.html id="vrp-returns" src="/assets/data/article-charts.json" label="S&P 500 return over the next three months by fifth of the variance premium, 1990 to 2007 and 2008 to 2025" code=code_returns mcp="What were the monthly closes of the VIX ^VIX and the S&P 500 ^GSPC from January 2008 to December 2025, and the S&P 500 return over each following three months?" %}

**From 1990 to 2007 a high premium was followed by higher returns, a link too strong to be chance, but from 2008 to 2025 the link could simply be chance.** In both periods the best three-month returns came after the months with the highest premium, so the pattern did not disappear. Even before 2008 the premium explained only a small part of what stocks did next, although the authors found that at this horizon it did better than the P/E ratio and other well-known signals.

## A Few Crash Months Decide the Signal After 2008

The first trap is a single month. At the end of March 2020 the past month had been so wild that the premium fell far below zero, which pointed to poor returns. The S&P 500 then rose by almost a fifth in three months. April 2025 was a smaller version of the same. Without those two months, the link after 2008 is again too strong to be chance.

Other crash months helped the signal. In the autumn of 2008 the premium was also far below zero, and then the index did fall further. Leave out 2008 and 2020 altogether and what remains could simply be chance. Dropping months after seeing how they turned out is not a fair test anyway, so I would not count on the premium as a return signal after 2007.

The second trap is the long average. The premium got smaller over time, and from 2020 to 2025 it was about a third of its size in the 1990s, so an average over 36 years leans on that first decade. My reading is that more sellers of volatility came into the market later, although the data can't show that.

A third check is to look at other markets. If the premium were a feature of the S&P 500 alone, other volatility indices would not show it, and two of the five here are not stock markets at all:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

markets = {"S&P 500": ("^VIX", "^GSPC"), "Nasdaq-100": ("^VXN", "^NDX"), "Dow": ("^VXD", "^DJI"), "Gold": ("^GVZ", "GLD"), "Oil": ("^OVX", "USO")}

toolkit = Toolkit([ticker for pair in markets.values() for ticker in pair], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-05-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()

comparison = {}
for name, (implied, underlying) in markets.items():
    squared = np.log(prices[underlying].dropna()).diff() ** 2
    realised = np.sqrt(squared[::-1].rolling(21).sum()[::-1].shift(-1) * 252 / 21) * 100
    days = pd.DataFrame({"implied": prices[implied], "realised": realised}).dropna().loc["2008-06-03":"2025-11-28"]
    comparison[name] = {
        "Implied volatility": days["implied"].mean(),
        "Realised volatility": days["realised"].mean(),
        "Share of days implied above": (days["implied"] > days["realised"]).mean(),
    }
comparison = pd.DataFrame(comparison)
```
{% endcapture %}
{% include ft-chart.html id="vrp-markets" src="/assets/data/article-charts.json" label="Average implied and realised volatility for the S&P 500, Nasdaq-100, Dow, gold and oil, 2008 to 2025" code=code_markets mcp="What were the quarterly closes of the volatility indices ^VIX, ^VXN, ^VXD, ^GVZ and ^OVX from 2008 to 2025?" %}

**In all five markets, implied volatility was above the volatility that followed on about four days in five.** That includes gold and oil, which fits a reading in which option sellers want to be paid for sudden jumps in any market, and it makes the premium harder to explain as fear of a stock market crash alone.

## What This Means for a Volatility Forecast

From 1990 to 2025 the VIX was good at telling calm months from turbulent ones, but its level was usually too high, by about 4 points on average. From 2008, the volatility indices for gold, oil, the Nasdaq-100 and the Dow were usually too high as well.

For a professional, three things follow. Implied volatility used as an input for risk, such as a value at risk (an estimate of how much a portfolio could lose) or a volatility target (the level of risk a portfolio aims for), overstates the volatility that follows by about a quarter on average. The premium is a price for insurance whose losses come together: five months took back almost a quarter of 36 years of gains, so a short-volatility position has to be sized on those months and not on its average. And as a signal for returns, the premium held until 2007 but is unproven since then.

The series to watch is the VIX next to the volatility of the past month, since their difference is the premium. What would change the conclusion is a long period in which the market moved more than the VIX said on most days. There was no such calendar year between 1990 and 2025, not even 2008.

### Data and method

**Source:** daily closes of the Cboe VIX index (S&P 500) from January 1990 and of the Cboe VXN (Nasdaq-100), VXD (Dow Jones Industrial Average), Gold ETF Volatility (GVZ) and Crude Oil ETF Volatility (OVX) indices from June 2008, all to 31 December 2025, with the daily closes of the S&P 500, Nasdaq-100, Dow Jones Industrial Average, SPDR Gold Shares and United States Oil Fund, via Yahoo Finance. The history of the VIX method is from Cboe's VIX methodology document.

**How the series is built:** the VIX is the 30-day volatility implied by S&P 500 options across strikes, annualised, calculated with the method of 2003 back to January 1990. The S&P 500, Nasdaq-100 and Dow are price indices without dividends.

**What I did to it:** realised volatility is the square root of the average squared daily log return times 252, with no mean taken off, the convention of variance swaps. The daily comparison uses the 21 trading days after each close, with the last window starting on 28 November 2025; the monthly one uses the VIX at the last close of a month and the realised volatility of the next calendar month, 431 months from February 1990 to December 2025. The seller's payoff is the VIX squared minus the realised variance, in variance points, without costs or margin. The return test follows Bollerslev, Tauchen and Zhou with daily instead of intraday data: the VIX squared divided by 12 minus the sum of the past month's squared daily log returns, against the annualised log price return over the next three months, with standard errors corrected for the overlapping windows (Newey-West, three lags). A result is called too strong to be chance when its t-statistic is above 2; the values are in the notes of that chart.

**Limits:** the VIX squared is close to, but not equal to, the rate of a traded variance swap, which also carries trading costs. Close-to-close returns leave out the moves within a day, so realised volatility is measured with noise, and more so for a month than for a year. The return test rests on 216 and 213 overlapping monthly observations, and a few of them decide the second half.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index and fund prices. The Python button on each chart shows the code and the MCP button a question that returns the same kind of data. What the options say about the left tail, next to its level, is in [Black-Scholes and the volatility smile](/articles/volatility-smile-skew), and why a calm month after a storm is rare is in [volatility clustering](/articles/volatility-clustering-garch).

**Further reading:** Bent Christensen and Nagpurnanand Prabhala, [The Relation Between Implied and Realized Volatility](https://doi.org/10.1016/S0304-405X(98)00034-8){:target="_blank"} (Journal of Financial Economics, 1998). Kresimir Demeterfi, Emanuel Derman, Michael Kamal and Joseph Zou, [A Guide to Volatility and Variance Swaps](https://doi.org/10.3905/jod.1999.319129){:target="_blank"} (Journal of Derivatives, 1999). Peter Carr and Liuren Wu, [Variance Risk Premiums](https://doi.org/10.1093/rfs/hhn038){:target="_blank"} (Review of Financial Studies, 2009).

{% include ft-charts-script.html %}

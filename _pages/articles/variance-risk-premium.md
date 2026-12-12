---
title: "The VIX and Future Volatility: The Variance Premium Tested"
seo_title: "Variance Risk Premium: The VIX Against Realised Volatility"
date: 2027-06-03 15:00:00 +0200
last_modified_at: 2027-06-03
permalink: /articles/variance-risk-premium
excerpt: "From 1990 to 2024, the VIX was above the S&P 500's volatility over the following month on 86% of trading days. It averaged 19.5, the volatility that followed 15.4."
description: "The variance risk premium tested, 1990 to 2024: the VIX was above the S&P 500's realised volatility on 86% of days, by 4.1 points on average, in five markets alike."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Option buyers pay for volatility before it happens, and option sellers carry the risk that more of it comes. Over 35 years of the VIX, I tested how much the buyers overpaid and what the sellers got for it."
key_points:
  - "From January 1990 to November 2024, the VIX was above the volatility of the S&P 500 over the next 21 trading days on 86% of days. It averaged 19.5 against 15.4 realised."
  - "Selling one month of S&P 500 variance at the VIX squared paid off in 353 of 419 months. The 66 losing months took back 36% of the gains, and five months (September to November 2008, August 2011 and March 2020) took 23%."
  - "The premium forecast the next three months of S&P 500 returns from 1990 to 2007 (t-statistic 3.7), the years before the paper, but not from 2008 to 2024 (t-statistic 0.6), where one month at the end of March 2020 decides the regression."
cover:
  image: /assets/images/articles/variance-risk-premium/cover.jpg
  alt: "Coloured aquatint of a high, grey room with round skylights and two wall clocks, where men in top hats and long coats talk in groups and write at wooden desks."
  credit: "Lloyd's Subscription Room, Thomas Rowlandson and Augustus Charles Pugin, The Microcosm of London, 1809, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Microcosm_of_London_Plate_049_-_Lloyd%27s_Subscription_Room.jpg"
  position: "50% 60%"
  creator: "Thomas Rowlandson and Augustus Charles Pugin"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From January 1990 to November 2024, the VIX was above the volatility of the S&P 500 over the following month on 86% of trading days. It averaged 19.5, while the volatility that followed averaged 15.4.

Does implied volatility forecast the volatility that comes, and what does the gap pay? It forecast the level well: a high VIX was followed by high volatility, and the VIX explained 53% of the next month's volatility, more than the past month did. But it was too high by about 4 points on average, and a seller of that gap kept it in 353 of 419 months, at the cost of a few very large losses. That gap is the variance risk premium, the price investors pay to be insured against volatility, and it sets what option protection costs. I use the Cboe VIX index and the S&P 500 from 1990 to 2024, and four other volatility indices from 2008.

## The VIX Was Above the Volatility That Followed on 86% of Days

Cboe introduced the VIX in 1993, from a design by Robert Whaley in [Derivatives on Market Volatility: Hedging Tools Long Overdue](https://doi.org/10.3905/jod.1993.407868){:target="_blank"} (Journal of Derivatives, 1993), as the 30-day volatility implied by at-the-money S&P 100 options. In 2003 Cboe and Goldman Sachs changed the [method](https://cdn.cboe.com/api/global/us_indices/governance/VIX_Methodology.pdf){:target="_blank"} to S&P 500 options across all strikes, the portfolio that replicates a variance swap, and calculated it back to January 1990. Squared, the VIX is close to the price of 30 days of S&P 500 variance. Peter Carr and Liuren Wu defined the [variance risk premium](https://doi.org/10.1093/rfs/hhn038){:target="_blank"} (Review of Financial Studies, 2009) as the difference between that price and the variance that is realised afterwards.

If option prices were a fair forecast, the VIX would be above the volatility that follows about as often as below it. The VIX at the start of each month against the volatility of the S&P 500 in that month:

{% capture code_gap %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^VIX", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-11-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()
vix, sp500 = prices["^VIX"].dropna(), prices["^GSPC"].dropna()
squared = np.log(sp500).diff() ** 2

# monthly: the VIX at the last close of a month against the realised volatility of the next month (annualised, in %)
month_variance = squared.resample("ME").sum() / squared.resample("ME").count() * 252
months = pd.DataFrame({
    "VIX": vix.resample("ME").last(),
    "Realised volatility": np.sqrt(month_variance.shift(-1)) * 100,
}).loc["1990-01":"2024-11"]

# daily: each close against the realised volatility of the next 21 trading days
ahead = np.sqrt(squared[::-1].rolling(21).sum()[::-1].shift(-1) * 252 / 21) * 100
days = pd.DataFrame({"vix": vix, "realised": ahead}).dropna().loc["1990-01-01":"2024-11-29"]
share_vix_above = (days["vix"] > days["realised"]).mean()
averages = days.mean()
```
{% endcapture %}
{% include ft-chart.html id="vrp-gap" src="/assets/data/article-charts.json" label="VIX at the start of each month against the realised volatility of the S&P 500 in that month, 1990 to 2024" code=code_gap mcp="What were the monthly closes of the VIX ^VIX and the S&P 500 ^GSPC from January 1990 to December 2024?" %}

**On 86% of the 8,796 trading days from January 1990 to November 2024, the VIX was above the volatility of the next 21 trading days; on average by 4.1 points, 19.5 against 15.4.** The line of realised volatility sits under the VIX in calm years and shoots above it in a few sudden falls, by the most in July 2002, the autumn of 2008, August 2011 and March 2020. The VIX only rises once such a month has started, so it misses the jump and then stays high while volatility comes down again.

In variance, the unit in which the swap is priced, the gap was 115 variance points on an average day (a VIX of 20 is 400 points). The realised variance was 71% of the VIX squared on average and 53% in the median, so the typical buyer of variance got about half of what they paid for.

## Selling Variance Paid in 353 of 419 Months; Five Months Took Back 23%

The other side of that trade is the seller of volatility, through variance swaps, short straddles or a strategy of writing puts. Selling one month of S&P 500 variance at the VIX squared, every month, and adding up what it paid:

{% capture code_seller %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^VIX", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-11-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()
vix, sp500 = prices["^VIX"].dropna(), prices["^GSPC"].dropna()
squared = np.log(sp500).diff() ** 2

# the seller receives the VIX squared and pays the realised variance of the next month, in variance points
month_variance = squared.resample("ME").sum() / squared.resample("ME").count() * 252 * 1e4
payoff = (vix.resample("ME").last() ** 2 - month_variance.shift(-1)).loc["1990-01":"2024-11"]
cumulative = payoff.cumsum()
losing_months = (payoff < 0).sum()
share_taken_back = -payoff[payoff < 0].sum() / payoff[payoff > 0].sum()
five_worst = payoff.nsmallest(5)
```
{% endcapture %}
{% include ft-chart.html id="vrp-seller" src="/assets/data/article-charts.json" label="Cumulative payoff of selling one month of S&P 500 variance at the VIX squared, 1990 to 2024" code=code_seller mcp="What were the daily closes of the VIX ^VIX and the S&P 500 ^GSPC from August to December 2008?" %}

**The seller kept the premium in 353 of the 419 months; the 66 losing months took back 36% of what the others paid, and five of them took 23%.** Those five were September, October and November 2008, August 2011 and March 2020. March 2020 alone cost 6,952 variance points, about five years of the average monthly payoff of 113 points. The curve shows the pattern: a steady climb, then a drop of a quarter from its high in the autumn of 2008, and another drop of 16% in March 2020.

That is why the premium exists, in my reading. The buyer of variance is insured against the months in which stocks fall and volatility jumps together, which are the months in which most investors can least afford a loss. The seller is paid for carrying them. The data shows the size of the payment and when the losses came, not who was willing to pay it.

## A High VIX Forecast High Volatility, With the Premium on Top

A premium on top of the forecast is different from a bad forecast. Linda Canina and Stephen Figlewski found that the implied volatility of S&P 100 index options was a [poor forecast of realised volatility](https://doi.org/10.1093/rfs/5.3.659){:target="_blank"} (Review of Financial Studies, 1993). With the VIX as it has been calculated since 2003, the months sorted by the VIX at their start:

{% capture code_fifths %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["^VIX", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-11-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()
vix, sp500 = prices["^VIX"].dropna(), prices["^GSPC"].dropna()
squared = np.log(sp500).diff() ** 2

month_variance = squared.resample("ME").sum() / squared.resample("ME").count() * 252
months = pd.DataFrame({
    "vix": vix.resample("ME").last(),
    "realised": np.sqrt(month_variance.shift(-1)) * 100,
    "past": np.sqrt(month_variance) * 100,
}).loc["1990-01":"2024-11"]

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
{% include ft-chart.html id="vrp-fifths" src="/assets/data/article-charts.json" label="Average VIX and realised S&P 500 volatility the month after, by fifth of the VIX, 1990 to 2024" code=code_fifths mcp="What was the monthly close of the VIX ^VIX and the 21-day realised volatility of the S&P 500 ^GSPC from January 1990 to December 2024?" %}

**In every fifth the VIX was above the volatility that followed, by 2.7 points in the calmest months and 4.9 in the most turbulent ones; it explained 53% of the next month's volatility, against 46% for the past month.** The order was right in all five fifths: volatility after a VIX above 24.8 averaged 26.2, after a VIX below 13.3 it was 9.4. A regression of the month's volatility on the VIX gives a slope of 0.92, close to the one of an unbiased forecast, with the premium sitting in the constant.

The bias costs the VIX as a plain number. Taken at face value, it missed the next month's volatility by 5.9 points on average, against 4.7 for the past month's volatility, which has no premium in it. So the VIX ranks months better and the past month gets closer in points. In variance points the premium grew with the level, from 47 in the lowest fifth to 158 in the highest, as you would expect of a price for insurance.

## The Premium Forecast Stock Returns Until 2007

Tim Bollerslev, George Tauchen and Hao Zhou took the premium one step further, in [Expected Stock Returns and Variance Risk Premia](https://doi.org/10.1093/rfs/hhp008){:target="_blank"} (Review of Financial Studies, 2009). They measured it as the VIX squared minus the variance of the past month and found that a high premium predicted high stock returns after 1990, most strongly over the next quarter. The paper appeared in 2009, so I split the data at the start of 2008: most of the years after that are a test the authors could not have seen. The S&P 500's return over the next three months, by fifth of the premium within each period:

{% capture code_returns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["^VIX", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-11-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()
vix, sp500 = prices["^VIX"].dropna(), prices["^GSPC"].dropna()
squared = np.log(sp500).diff() ** 2

# Bollerslev, Tauchen and Zhou: the VIX squared for one month minus the past month's realised variance (% squared)
premium = vix.resample("ME").last() ** 2 / 12 - squared.resample("ME").sum() * 1e4
month_end = sp500.resample("ME").last()
ahead = (np.log(month_end).shift(-3) - np.log(month_end)) * 4  # annualised log return over the next three months
frame = pd.DataFrame({"premium": premium, "ahead": ahead}).loc["1990-01":"2024-09"]

results = {}
for name, (start, end) in {"1990 to 2007": ("1990", "2007"), "2008 to 2024": ("2008", "2024")}.items():
    part = frame.loc[start:end].copy()
    part["fifth"] = pd.qcut(part["premium"], 5, labels=["Lowest", "Second", "Middle", "Fourth", "Highest"])
    regression = sm.OLS(part["ahead"], sm.add_constant(part["premium"])).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
    results[name] = {
        "return by fifth": part.groupby("fifth", observed=True)["ahead"].mean(),
        "t-statistic": regression.tvalues["premium"],
        "R squared": regression.rsquared,
    }

# the sensitivity check: 2008 to 2024 without March 2020, and without 2008 and 2020
after = frame.loc["2008":]
checks = {
    "without March 2020": after.drop(pd.Timestamp("2020-03-31")),
    "without 2008 and 2020": after[~after.index.year.isin([2008, 2020])],
}
t_statistics = {
    name: sm.OLS(part["ahead"], sm.add_constant(part["premium"])).fit(cov_type="HAC", cov_kwds={"maxlags": 3}).tvalues["premium"]
    for name, part in checks.items()
}
```
{% endcapture %}
{% include ft-chart.html id="vrp-returns" src="/assets/data/article-charts.json" label="S&P 500 return over the next three months by fifth of the variance premium, 1990 to 2007 and 2008 to 2024" code=code_returns mcp="What were the monthly closes of the VIX ^VIX and the S&P 500 ^GSPC from January 2008 to December 2024, and the S&P 500 return over each following three months?" %}

**From 1990 to 2007 the premium forecast the next three months with a t-statistic of 3.7 and an R² of 5.4%; from 2008 to 2024 the t-statistic was 0.6.** The fifths tell a more mixed story than the regression. In both periods the months with the highest premium were followed by the best returns, 19.1% and 23.2% a year, and the three middle fifths were in no clear order. After 2008 the lowest fifth did worst, at -3.2% a year, so the sorted months still look like the paper's result.

For three-month stock returns, an R² of 5% is a lot. Bollerslev, Tauchen and Zhou found that at this horizon the premium did better than the P/E ratio, the default spread and the consumption-wealth ratio.

## One Month in 2020 Hides the Signal After 2008

The first trap is the outlier. At the end of March 2020 the past month's variance was so high that the premium fell to -509, against a median of 9. The S&P 500 then gained 18% over the next three months, in log terms, the opposite of what a low premium predicts. Leave out that one month and the t-statistic for 2008 to 2024 goes from 0.6 to 5.6. The months of 2008 worked the other way: the premium was low in September and October 2008 and the index fell further, which is why leaving out 2008 and 2020 together gives 2.6. So the premium did carry information after 2007, and the regression says otherwise because of one month. Whether a forecast should be judged with that month in it depends on what it is used for; a risk manager would say it should.

The second trap is the average. In variance points the premium was 115 on an average day and 122 in the median month, but it got smaller over time: 175 from 1990 to 1999, 95 to 97 in the two decades after, and 67 from 2020 to 2024. The share of days with the VIX on top went from 92% in the 1990s to 82% to 84% after. A premium measured over 35 years leans on the 1990s. My reading is that more sellers of volatility came in later, which the data can't show.

The third check is another market. If the premium were a feature of the S&P 500 alone, the other volatility indices would not show it. The same daily comparison for five markets, over the years in which all five exist:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

markets = {"S&P 500": ("^VIX", "^GSPC"), "Nasdaq-100": ("^VXN", "^NDX"), "Dow": ("^VXD", "^DJI"), "Gold": ("^GVZ", "GLD"), "Oil": ("^OVX", "USO")}

toolkit = Toolkit([ticker for pair in markets.values() for ticker in pair], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-05-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Close"]
prices.index = prices.index.to_timestamp()

comparison = {}
for name, (implied, underlying) in markets.items():
    squared = np.log(prices[underlying].dropna()).diff() ** 2
    realised = np.sqrt(squared[::-1].rolling(21).sum()[::-1].shift(-1) * 252 / 21) * 100
    days = pd.DataFrame({"implied": prices[implied], "realised": realised}).dropna().loc["2008-06-03":"2024-11-29"]
    comparison[name] = {
        "Implied volatility": days["implied"].mean(),
        "Realised volatility": days["realised"].mean(),
        "Share of days implied above": (days["implied"] > days["realised"]).mean(),
    }
comparison = pd.DataFrame(comparison)
```
{% endcapture %}
{% include ft-chart.html id="vrp-markets" src="/assets/data/article-charts.json" label="Average implied and realised volatility for the S&P 500, Nasdaq-100, Dow, gold and oil, 2008 to 2024" code=code_markets mcp="What were the quarterly closes of the volatility indices ^VIX, ^VXN, ^VXD, ^GVZ and ^OVX from 2008 to 2024?" %}

**From June 2008 to November 2024, implied volatility was above the volatility that followed in all five markets, on 78% to 84% of days and by 2.9 to 5.7 points on average.** Gold and oil, outside the stock market that the insurance story is about, had about the same gap as the stock indices. That fits a broader reading in which option sellers want to be paid for jump risk in any market, and it makes the premium harder to explain as fear of a stock market crash alone.

## What This Means for a Volatility Forecast

From 1990 to 2024 the VIX was a good forecast of the order of volatility and a biased forecast of its level. It ranked the months correctly, explained 53% of next month's S&P 500 volatility and was above the volatility that followed on 86% of days, by 4.1 points on average. Gold, oil, the Nasdaq-100 and the Dow showed the same gap from 2008 to 2024.

For a professional, three things follow. Implied volatility used as an input for risk, such as a VaR or a volatility target, overstates the risk of an ordinary month by about a quarter, and the past month's volatility gets closer in points. The premium is a price for insurance, and the losses that pay for it come together: five months took back 23% of 35 years of gains for a variance seller, so a short-volatility position has to be sized on those months, not on its average. And the premium as a return signal held from 1990 to 2007 and, without one month, after it as well; that month was March 2020, when the signal pointed the wrong way at the moment it mattered most.

The series to watch are the VIX next to the realised volatility of the past month, since their difference is the premium, and the variance payoff in the worst months against the years of steady gains before them. What would change the conclusion is a long period in which realised volatility was above the VIX on most days; there was none between 1990 and 2024.

### Data and method

**Source:** daily closes of the Cboe VIX index (S&P 500) from January 1990 and of the Cboe VXN (Nasdaq-100), VXD (Dow Jones Industrial Average), Gold ETF Volatility (GVZ) and Crude Oil ETF Volatility (OVX) indices from June 2008, all to December 2024, with the daily closes of the S&P 500, Nasdaq-100, Dow Jones Industrial Average, SPDR Gold Shares and United States Oil Fund, via Yahoo Finance. The history of the VIX method is from Cboe's VIX methodology document.

**How the series is built:** the VIX is the 30-day volatility implied by S&P 500 options across strikes, annualised, calculated with the method of 2003 back to January 1990. The S&P 500, Nasdaq-100 and Dow are price indices without dividends.

**What I did to it:** realised volatility is the square root of the average squared daily log return times 252, with no mean taken off, the convention of variance swaps. The daily comparison uses the 21 trading days after each close, with the last window starting on 29 November 2024; the monthly one the VIX at the last close of a month and the realised volatility of the next calendar month, 419 months from February 1990 to December 2024. The seller's payoff is the VIX squared minus the realised variance, in variance points, without costs or margin. The return test follows Bollerslev, Tauchen and Zhou with daily instead of intraday data: the VIX squared divided by 12 minus the sum of the past month's squared daily log returns, against the annualised log price return over the next three months, with standard errors corrected for the overlapping windows (Newey-West, three lags).

**Limits:** the VIX squared is close to, but not equal to, the rate of a traded variance swap, which also carries trading costs. Close-to-close returns leave out the moves within a day, so realised volatility is measured with noise, and more so for a month than for a year. The return test rests on 216 and 201 overlapping monthly observations, and one of them decides the second half.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index and fund prices. The Python button on each chart shows the code and the MCP button a question that returns the same kind of data. What the options say about the left tail, next to its level, is in [Black-Scholes and the volatility smile](/articles/volatility-smile-skew), and why a calm month after a storm is rare is in [volatility clustering](/articles/volatility-clustering-garch).

**Further reading:** Bent Christensen and Nagpurnanand Prabhala, [The Relation Between Implied and Realized Volatility](https://doi.org/10.1016/S0304-405X(98)00034-8){:target="_blank"} (Journal of Financial Economics, 1998). Kresimir Demeterfi, Emanuel Derman, Michael Kamal and Joseph Zou, [A Guide to Volatility and Variance Swaps](https://doi.org/10.3905/jod.1999.319129){:target="_blank"} (Journal of Derivatives, 1999). Peter Carr and Liuren Wu, [Variance Risk Premiums](https://doi.org/10.1093/rfs/hhn038){:target="_blank"} (Review of Financial Studies, 2009).

{% include ft-charts-script.html %}

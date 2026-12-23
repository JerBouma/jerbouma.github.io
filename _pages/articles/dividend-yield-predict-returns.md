---
title: "Do Dividend Yields Predict Stock Returns? 1871 to 2025"
seo_title: "Dividend Yield and Future Stock Returns Since 1871"
date: 2028-04-11 15:00:00 +0200
last_modified_at: 2027-04-15
permalink: /articles/dividend-yield-predict-returns
excerpt: "Since 1871, US shares bought when the dividend yield was high returned about twice as much over the next ten years as shares bought when it was low. But since the late 1980s, a forecast built on the yield did worse than simply assuming the average return."
description: "Do dividend yields predict stock returns? A high yield came before better decades for US shares since 1871, but since 1988 the forecast lost to the plain average."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A low dividend yield should mean either fast dividend growth or low returns ahead. Over 150 years it was the returns, until companies started paying out in buybacks."
key_points:
  - "When the dividend yield was high, US shares returned about twice as much over the next ten years as when it was low, and never lost money over the decade."
  - "A low yield was followed by lower returns, and hardly at all by faster dividend growth."
  - "Since 1988 a forecast from the yield, made with only the data known at the time, missed by more than simply assuming the average return, because companies started paying out through buybacks."
cover:
  image: /assets/images/articles/dividend-yield-predict-returns/cover.jpg
  alt: "Painting of three women in a harvested wheat field, bent over to pick up the stalks left behind, with haystacks, a loaded cart and farm buildings in the distance."
  credit: "The Gleaners, Jean-François Millet, 1857, public domain (Musée d'Orsay, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Jean-Fran%C3%A7ois_Millet_-_Gleaners_-_Google_Art_Project_2.jpg"
  position: "50% 50%"
  creator: "Jean-François Millet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In August 2000, at the top of the dot-com bubble, the dividend yield of US shares fell to 1.1%, the lowest in data that starts in 1871. Over the next ten years shares lost money, even with dividends reinvested. In June 1932, near the bottom of the Great Depression, the yield had been close to 14%, and the decade after it returned almost 10% a year after inflation.

Does the dividend yield say what shares will return? The textbook says that shares bought at a high price for their dividends return less later, and over the long run the data agrees. When the yield was high, shares returned about twice as much over the next ten years as when it was low. The yield is one of the oldest valuation measures and sits behind many long-run return assumptions.

Turning it into a number for the next decade is a lot harder. Since 1988, a forecast from the yield made with only the data known at the time did worse than simply assuming the average return of earlier decades. This is a test of one measure on one market, the US, and it says nothing about picking shares by their dividend. I use Robert Shiller's monthly US stock market data from 1871 to 2025.

## The Yield Fell to Less Than Half Its Old Level

A share is worth the dividends it will pay, so when the dividend yield is low, either dividends have to grow fast later or the return on the shares has to be low. John Campbell and Robert Shiller worked this out in [The Dividend-Price Ratio and Expectations of Future Dividends and Discount Factors](https://doi.org/10.1093/rfs/1.3.195){:target="_blank"} (Review of Financial Studies, 1988). In the same year Eugene Fama and Kenneth French found in [Dividend Yields and Expected Stock Returns](https://doi.org/10.1016/0304-405X(88)90020-7){:target="_blank"} (Journal of Financial Economics, 1988) that the yield forecast returns better the longer the horizon.

The dividend yield is the dividends paid over the past twelve months divided by the price, so it says how much cash an investor gets back each year for every dollar paid for the shares. Over a century and a half it has come down a long way:

{% capture code_yield %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# the dividend yield, and dividends over earnings in the past ten years
dividend_yield = shiller["Dividend"] / shiller["Price"]
payout_ratio = shiller["Dividend"].rolling(120).sum() / shiller["Earnings"].rolling(120).sum()

periods = {"1871 to 1949": ("1871", "1949"), "1950 to 1989": ("1950", "1989"), "1990 to 2025": ("1990", "2025")}
average_yield = {label: dividend_yield.loc[start:end].mean() for label, (start, end) in periods.items()}
average_payout = {"1880 to 1982": payout_ratio.loc["1880-12":"1982-12"].mean(), "1983 to 2025": payout_ratio.loc["1983-01":"2025-12"].mean()}
highest, lowest = dividend_yield.idxmax(), dividend_yield.idxmin()
```
{% endcapture %}
{% include ft-chart.html id="dy-yield" src="/assets/data/article-charts.json" label="Dividend yield of the S&P Composite index from 1871 to 2025 and dividends as a share of earnings over the past ten years" code=code_yield mcp="Using Robert Shiller's US stock market data, what were the price and the dividend of the S&P Composite index in June 1932, December 1982, August 2000 and December 2025?" %}

**The yield averaged about 5% before 1950 and about 2% since 1990.** Since the mid-1990s it has risen above 3% only briefly, around the low of the financial crisis in 2009.

Part of the reason is that companies paid out less of their earnings as dividends. Until the early 1980s they paid out close to two thirds, and since then less than half. A yield that falls for that reason says nothing about returns, a point I come back to below.

## High Yields Came Before Much Better Decades

The test compares the yield in each month with what shares returned over the next ten years, with dividends reinvested and after inflation. I sorted every month from 1871 to 2015 into five groups of equal size, from the lowest yields to the highest. The higher the yield at the start, the better the decade that followed:

{% capture code_fifths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

dividend_yield = shiller["Dividend"] / shiller["Price"]

# the return per year after inflation over the ten years after each month, and the growth of real dividends
total_return = shiller["Real Total Return Price"]
next_ten_years = (total_return.shift(-120) / total_return) ** (1 / 10) - 1
dividend_growth = (shiller["Real Dividend"].shift(-120) / shiller["Real Dividend"]) ** (1 / 10) - 1

# five groups of starting months of equal size, sorted by the dividend yield
months = pd.DataFrame({"Dividend yield": dividend_yield, "Return": next_ten_years, "Dividend growth": dividend_growth}).loc["1871-01":"2015-12"].dropna()
groups = months.groupby(pd.qcut(months["Dividend yield"], 5, labels=False))
fifths = pd.DataFrame({
    "From": groups["Dividend yield"].min(),
    "To": groups["Dividend yield"].max(),
    "Return": groups["Return"].mean(),
    "Dividend growth": groups["Dividend growth"].mean(),
    "Months with a loss": groups["Return"].apply(lambda returns: int((returns < 0).sum())),
})
```
{% endcapture %}
{% include ft-chart.html id="dy-fifths" src="/assets/data/article-charts.json" label="Average return per year after inflation and growth of real dividends of the S&P Composite index over the next ten years for five groups of months sorted by the dividend yield, 1871 to 2015" code=code_fifths mcp="Using Robert Shiller's US stock market data, what were the dividend yield and the real total return price of the S&P Composite index in June 1932 and June 1942, and in August 2000 and August 2010?" %}

**When the yield was in its highest fifth, shares returned about 11% a year over the next ten years, about twice the 5% after the lowest fifth.** Returns rose with every step in between. An investor who bought at a high yield never lost money over the decade, while about one in five starting months with a low yield was followed by a losing decade.

The theory allowed for a second outcome, in which a low yield is followed by fast dividend growth, but that hardly happened. Dividends did grow a little faster after low yields than after high ones, but far too little to make up for the gap in returns.

## Returns Adjusted, Dividend Growth Barely Did

A measure called R-squared puts a number on how much the yield could tell. It is the share of the ups and downs in later returns, or in later dividend growth, that the yield accounts for: 100% would mean the yield told you everything, 0% nothing. Over a year the yield told you very little, and over a decade a lot more:

{% capture code_horizon %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

log_yield = np.log(shiller["Dividend"] / shiller["Price"])
total_return = shiller["Real Total Return Price"]
real_dividend = shiller["Real Dividend"]


def per_year(series, years):
    return (series.shift(-12 * years) / series) ** (1 / years) - 1


targets = {
    "Return, next year": (per_year(total_return, 1), 12),
    "Return, next five years": (per_year(total_return, 5), 60),
    "Return, next ten years": (per_year(total_return, 10), 120),
    "Dividend growth, next ten years": (per_year(real_dividend, 10), 120),
}

# a line of each on the logarithm of the yield, with standard errors that allow for the overlapping months
fits = {}
for name, (target, lags) in targets.items():
    both = pd.concat([log_yield, target], axis=1).loc["1871-01":"2015-12"].dropna()
    model = sm.OLS(both.iloc[:, 1], sm.add_constant(both.iloc[:, 0])).fit(cov_type="HAC", cov_kwds={"maxlags": lags})
    fits[name] = {"R-squared": model.rsquared, "Doubling of the yield": model.params.iloc[1] * np.log(2), "t-statistic": model.tvalues.iloc[1]}
fits = pd.DataFrame(fits).T

# the same line for the ten-year return on the 15 decades that don't overlap
apart = pd.concat([log_yield, per_year(total_return, 10)], axis=1).loc["1871-01":"2015-12"].dropna().iloc[::120]
separate_decades = sm.OLS(apart.iloc[:, 1], sm.add_constant(apart.iloc[:, 0])).fit().tvalues.iloc[1]
```
{% endcapture %}
{% include ft-chart.html id="dy-horizon" src="/assets/data/article-charts.json" label="Share of the variation in the return after inflation of the next year, five years and ten years, and in the growth of real dividends over ten years, explained by the dividend yield, 1871 to 2015" code=code_horizon mcp="Using Robert Shiller's US stock market data, what were the dividend, the real dividend and the real total return price of the S&P Composite index in December 1949, December 1959, December 1999 and December 2009?" %}

**The yield accounted for about an eighth of the ups and downs in the return of the next ten years, and for less than half as much of those in dividend growth.** Over a single year it accounted for almost nothing, which is why the yield is close to useless for timing the market and still informative about a decade.

The yield moves a lot, and if dividend growth doesn't explain those moves, returns have to. John Cochrane made that the centre of [The Dog That Did Not Bark](https://doi.org/10.1093/rfs/hhm046){:target="_blank"} (Review of Financial Studies, 2008). A note of caution is due, though: 155 years of data hold only 15 decades that don't overlap, and on those alone even the link with returns could simply be chance.

## After 1988 the Forecast Lost to the Plain Average

Everything so far was fitted on the whole history at once, which no investor at the time could have done. A fair test gives each month only what was known then. It compares a forecast from the yield, based on the decades that had already ended, with simply expecting the average return of those decades. I split the test at 1988, when Fama and French published. After that, the forecast kept coming in far too low:

{% capture code_oos %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

log_yield = np.log(shiller["Dividend"] / shiller["Price"])
total_return = shiller["Real Total Return Price"]
next_ten_years = (total_return.shift(-120) / total_return) ** (1 / 10) - 1

# for every month, a line fitted only on the starting months whose ten years had ended
both = pd.concat([log_yield, next_ten_years], axis=1, keys=["Log yield", "Next ten years"])
rows = []
for i, month in enumerate(both.index):
    if not "1911-01" <= month <= "2015-12":
        continue
    past = both.iloc[: i - 120 + 1].dropna()
    slope, intercept = np.polyfit(past["Log yield"], past["Next ten years"], 1)
    rows.append((month, intercept + slope * both["Log yield"].iloc[i], past["Next ten years"].mean(), both["Next ten years"].iloc[i]))
forecasts = pd.DataFrame(rows, columns=["Month", "Forecast", "Average", "Actual"]).set_index("Month")

# how far each missed, before and after Fama and French (1988)
errors = {}
for label, (start, end) in {"1911 to 1987": ("1911-01", "1987-12"), "1988 to 2015": ("1988-01", "2015-12")}.items():
    part = forecasts.loc[start:end]
    errors[label] = {
        "Forecast": (part["Actual"] - part["Forecast"]).abs().mean(),
        "Average": (part["Actual"] - part["Average"]).abs().mean(),
        "Out-of-sample R-squared": 1 - ((part["Actual"] - part["Forecast"]) ** 2).mean() / ((part["Actual"] - part["Average"]) ** 2).mean(),
    }
```
{% endcapture %}
{% include ft-chart.html id="dy-oos" src="/assets/data/article-charts.json" label="Return per year after inflation of the S&P Composite index over the next ten years against a forecast from the dividend yield made with the data of the time and the average of earlier decades, 1911 to 2015" code=code_oos mcp="Using Robert Shiller's US stock market data, what were the dividend yield and the real total return price of the S&P Composite index in January 1990, January 2000, December 2015 and December 2025?" %}

**Since 1988 the forecast from the yield missed the ten-year return by about 7 percentage points a year on average, against about 4 for the plain average.** Before 1988 the yield had done slightly better than the average.

January 1990 shows what went wrong. The yield was low by the standard of the century before, so the forecast said under 3% a year for the coming decade, and shares returned 15% a year. Amit Goyal and Ivo Welch found the same across many predictors in [A Comprehensive Look at the Empirical Performance of Equity Premium Prediction](https://doi.org/10.1093/rfs/hhm014){:target="_blank"} (Review of Financial Studies, 2008): what fits in hindsight often fails in real time.

## Buybacks Moved the Average Yield

The first trap in using the yield is that companies changed how they pay. From the 1980s American companies returned more of their cash through buybacks and less through dividends. Gustavo Grullon and Roni Michaely showed in [Dividends, Share Repurchases, and the Substitution Hypothesis](https://doi.org/10.1111/1540-6261.00474){:target="_blank"} (Journal of Finance, 2002) that this was money that would otherwise have raised dividends. In their words, "before 1983, regulatory constraints inhibited firms from aggressively repurchasing shares". The dividend yield then sits lower for the same valuation, and a forecast built on the old average reads that as expensive shares.

There are two ways around it. One is to compare the yield with its own average over the past 30 years, so a slow shift in that average drops out. The other is to use a measure that doesn't depend on payout, such as CAPE, the price against ten years of earnings. Both did better than the raw yield over the whole history. Since 1988, though, CAPE did worse than the plain average, and the yield against its own past only a little better:

{% capture code_check %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

log_yield = np.log(shiller["Dividend"] / shiller["Price"])
total_return = shiller["Real Total Return Price"]
next_ten_years = (total_return.shift(-120) / total_return) ** (1 / 10) - 1

measures = {
    "Dividend yield": log_yield,
    "Yield against its past 30 years": log_yield - log_yield.rolling(360).mean(),
    "CAPE earnings yield": np.log(1 / shiller["CAPE"]),
}


def average_miss(measure, start="1988-01", end="2015-12"):
    both = pd.concat([measure, next_ten_years], axis=1, keys=["x", "y"])
    errors = []
    for i, month in enumerate(both.index):
        if not start <= month <= end:
            continue
        past = both.iloc[: i - 120 + 1].dropna()
        slope, intercept = np.polyfit(past["x"], past["y"], 1)
        errors.append((both["y"].iloc[i] - intercept - slope * both["x"].iloc[i], both["y"].iloc[i] - past["y"].mean()))
    return np.abs(np.array(errors)).mean(axis=0)


check = pd.DataFrame({
    "R-squared, 1871 to 2015": {name: pd.concat([m, next_ten_years], axis=1).loc["1871-01":"2015-12"].dropna().corr().iloc[0, 1] ** 2 for name, m in measures.items()},
    "Miss of the forecast, 1988 to 2015": {name: average_miss(m)[0] for name, m in measures.items()},
    "Miss of the plain average, 1988 to 2015": {name: average_miss(m)[1] for name, m in measures.items()},
})

# the same in-sample fit on the starting months from 1988 alone
recent = pd.concat([log_yield, next_ten_years], axis=1).loc["1988-01":"2015-12"].dropna()
recent_r_squared = recent.corr().iloc[0, 1] ** 2
```
{% endcapture %}
{% include ft-chart.html id="dy-check" src="/assets/data/article-charts.json" label="Share of the variation in the return of the next ten years explained by the dividend yield, the yield against its past 30 years and the CAPE earnings yield, 1871 to 2015, and how far their forecasts with the data of the time missed from 1988" code=code_check mcp="Using Robert Shiller's US stock market data, what were the dividend, the price and the CAPE of the S&P Composite index in December of every year from 1960 to 2025?" %}

**Measured against its own past 30 years, the yield missed by about 4 percentage points a year since 1988, against about 7 for the raw yield.** That is only just better than the plain average, and I chose this measure knowing that the average yield had moved. Jacob Boudoukh, Roni Michaely, Matthew Richardson and Michael Roberts took a more direct route in [On the Importance of Measuring Payout Yield](https://doi.org/10.1111/j.1540-6261.2007.01226.x){:target="_blank"} (Journal of Finance, 2007): with buybacks added to dividends, the forecasting power came back. Shiller's data has no buybacks, so I can't repeat their test here.

The second trap is that, looking back, the yield fitted the returns after 1988 better than ever, although these are the very years in which its forecasts failed. Low yields still came before lower returns, only around an average that had moved. Martin Lettau and Stijn Van Nieuwerburgh describe this in [Reconciling the Return Predictability Evidence](https://doi.org/10.1093/rfs/hhm074){:target="_blank"} (Review of Financial Studies, 2008): when the long-run level of a ratio shifts, its forecasts are hard to use in real time.

## What This Means for an Expected Return

Over a century and a half, the dividend yield sorted good decades from poor ones. A high yield came before about twice the return of a low one, and dividend growth did little of the adjusting. That supports the idea behind the measure: a high price against the cash paid out is followed by lower returns, and hardly at all by faster growth of that cash.

To work as a forecast the yield needs a stable average, and companies changed how they pay. Since 1988 the forecast came in below the actual return almost every time, and lost to the plain average.

In December 2025, where this data ends, the yield was 1.1%, the lowest since the dot-com bubble of 2000. A straight line fitted over the full history of yields and later returns gives under 2% a year after inflation for the next ten years. The same line gave about 4% in December 2015, and shares then returned 11% a year, so I would read it as a sign that returns may be lower than average and not as a number to plan with.

What I would watch is the yield against its own recent history, total payout with buybacks, and dividend growth after inflation, which would have to pick up if a low yield is to end in decent returns. All of this covers one country, before costs and taxes.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the price, dividend and earnings of the S&P Composite index, the real dividend, the real price, the real total return price and CAPE.

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Prices are the average of the daily closes in each month, dividends and earnings those of the past twelve months. The real total return price reinvests one twelfth of the yearly dividend each month and is deflated with the consumer price index.

**What I did to it:** the dividend yield is dividends over price. The payout ratio is dividends over earnings, both summed over the past 120 months. The return of the next ten years is the growth per year of the real total return price over the 120 months after each month, for the 1,740 starting months from January 1871 to December 2015; dividend growth is the same for the real dividend. The fits are straight lines on the logarithm of the yield, with Newey-West standard errors over as many lags as the horizon has months. For the next ten years that gives a t-value of 2.4 for the return and -1.5 for dividend growth, and on the 15 decades that don't overlap the return has a t-value of 1.3. The fifths are five groups of 348 starting months. For the forecasts with the data of the time I fitted the line again for every month from January 1911 on the starting months whose ten years had ended, and compared it with the average of those decades. The yield against its past 30 years is the logarithm of the yield minus its average over the 360 months before.

**Limits:** the months overlap, so 1,740 starting months hold no more than 15 separate decades, and the 336 from 1988 fewer than three. Shiller's data has no buybacks or share issues, so the payout yield can't be measured with it. Monthly averages make falls smaller than daily closes would. Nobody could buy this index for most of the period, and no costs or taxes are taken off. The result is for one country.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data. The same data tested [how well CAPE predicted ten-year returns](/articles/cape-ratio-predictive-power) and [the Fed model of earnings yield against bond yield](/articles/fed-model-valuation).

**Further reading:** Eugene Fama and Kenneth French, [Dividend Yields and Expected Stock Returns](https://doi.org/10.1016/0304-405X(88)90020-7){:target="_blank"} (Journal of Financial Economics, 1988). John Cochrane, [The Dog That Did Not Bark: A Defense of Return Predictability](https://doi.org/10.1093/rfs/hhm046){:target="_blank"} (Review of Financial Studies, 2008). Jacob Boudoukh, Roni Michaely, Matthew Richardson and Michael Roberts, [On the Importance of Measuring Payout Yield: Implications for Empirical Asset Pricing](https://doi.org/10.1111/j.1540-6261.2007.01226.x){:target="_blank"} (Journal of Finance, 2007).

{% include ft-charts-script.html %}

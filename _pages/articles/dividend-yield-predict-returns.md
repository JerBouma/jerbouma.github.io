---
title: "Do Dividend Yields Predict Stock Returns? 1871 to 2024"
seo_title: "Dividend Yield and Future Stock Returns Since 1871"
date: 2027-04-15 15:00:00 +0200
last_modified_at: 2027-04-15
permalink: /articles/dividend-yield-predict-returns
excerpt: "When the dividend yield of US shares was in its highest fifth, from 1871 to 2014, shares returned 10.7% a year after inflation over the next ten years, against 4.8% in the lowest fifth. From 1988 a forecast made with the data of the time missed by more than the plain average."
description: "The dividend yield as a forecaster of US stock returns, 1871 to 2024: the highest fifth returned 10.7% a year over ten years, but from 1988 the forecast lost to the average."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A low dividend yield should mean either fast dividend growth or low returns ahead. Over 150 years it was the returns, until companies started paying out in buybacks."
key_points:
  - "For starting months from 1871 to 2014 the highest fifth of dividend yields, above 5.7%, was followed by 10.7% a year after inflation over ten years and no losing decade; the lowest fifth, below 3.0%, by 4.8%."
  - "The yield explained 13.3% of the variation in the return of the next ten years and 4.8% of the variation in dividend growth, so the returns did the adjusting."
  - "From 1988 a forecast fitted only on the decades that had ended missed by 7.1 percentage points a year on average, against 4.2 for the plain average, after the yield fell to an average of 2.0% from 1990."
cover:
  image: /assets/images/articles/dividend-yield-predict-returns/cover.jpg
  alt: "Painting of three women in a harvested wheat field, bent over to pick up the stalks left behind, with haystacks, a loaded cart and farm buildings in the distance."
  credit: "The Gleaners, Jean-François Millet, 1857, public domain (Musée d'Orsay, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Jean-Fran%C3%A7ois_Millet_-_Gleaners_-_Google_Art_Project_2.jpg"
  position: "50% 50%"
  creator: "Jean-François Millet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In August 2000 the dividend yield of US shares fell to 1.1%, the lowest in data that starts in 1871. Over the next ten years shares lost 3.5% a year after inflation. In June 1932 the yield had been 13.8%, the highest in the data, and the decade after it returned 9.7% a year.

Does the dividend yield say what shares will return? Over starting months from 1871 to 2014, the highest fifth of yields was followed by 10.7% a year over ten years and the lowest fifth by 4.8%. But from 1988 a forecast made with only the data of the time did worse than the plain average of earlier decades. The yield is one of the oldest valuation measures and sits behind many long-run return assumptions, so it matters whether it held up once it was known. I use Robert Shiller's monthly US stock market data from January 1871 to December 2024.

## The Yield Fell From 5.3% to 2.0%

A share is worth the dividends it will pay, discounted. John Campbell and Robert Shiller worked out what that implies in [The Dividend-Price Ratio and Expectations of Future Dividends and Discount Factors](https://doi.org/10.1093/rfs/1.3.195){:target="_blank"} (Review of Financial Studies, 1988). When the dividend yield is low, either dividends have to grow fast later or the return on the shares has to be low. In the same year Eugene Fama and Kenneth French tested the second half in [Dividend Yields and Expected Stock Returns](https://doi.org/10.1016/0304-405X(88)90020-7){:target="_blank"} (Journal of Financial Economics, 1988), and found that the yield's power to forecast returns grew with the horizon.

The dividend yield here is the dividends of the past twelve months over the price. The yield since 1871, and in the other tab the share of earnings that companies paid out:

{% capture code_yield %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# the dividend yield, and dividends over earnings in the past ten years
dividend_yield = shiller["Dividend"] / shiller["Price"]
payout_ratio = shiller["Dividend"].rolling(120).sum() / shiller["Earnings"].rolling(120).sum()

periods = {"1871 to 1949": ("1871", "1949"), "1950 to 1989": ("1950", "1989"), "1990 to 2024": ("1990", "2024")}
average_yield = {label: dividend_yield.loc[start:end].mean() for label, (start, end) in periods.items()}
average_payout = {"1880 to 1982": payout_ratio.loc["1880-12":"1982-12"].mean(), "1983 to 2024": payout_ratio.loc["1983-01":"2024-12"].mean()}
highest, lowest = dividend_yield.idxmax(), dividend_yield.idxmin()
```
{% endcapture %}
{% include ft-chart.html id="dy-yield" src="/assets/data/article-charts.json" label="Dividend yield of the S&P Composite index from 1871 to 2024 and dividends as a share of earnings over the past ten years" code=code_yield mcp="Using Robert Shiller's US stock market data, what were the price and the dividend of the S&P Composite index in June 1932, December 1982, August 2000 and December 2024?" %}

**The yield averaged 5.3% from 1871 to 1949, 4.1% from 1950 to 1989 and 2.0% from 1990 to 2024.** From 1995 it was above 3% in only six months, all of them around the low of March 2009.

The second tab shows part of the reason, which is how much of their earnings companies paid out. Over ten-year windows they paid out 63% of their earnings as dividends on average from 1880 to 1982, and 44% from 1983 to 2024. A yield that halves for that reason says nothing about returns, a point I come back to below.

## The Highest Fifth of Yields Returned 10.7% a Year

The test sets each month's yield against what shares returned over the next ten years, per year, with dividends reinvested and after consumer prices. The 1,728 starting months from 1871 to 2014 sorted into five groups of equal size by the yield, with the average return and the average growth of dividends after them:

{% capture code_fifths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

dividend_yield = shiller["Dividend"] / shiller["Price"]

# the return per year after inflation over the ten years after each month, and the growth of real dividends
total_return = shiller["Real Total Return Price"]
next_ten_years = (total_return.shift(-120) / total_return) ** (1 / 10) - 1
dividend_growth = (shiller["Real Dividend"].shift(-120) / shiller["Real Dividend"]) ** (1 / 10) - 1

# five groups of starting months of equal size, sorted by the dividend yield
months = pd.DataFrame({"Dividend yield": dividend_yield, "Return": next_ten_years, "Dividend growth": dividend_growth}).loc["1871-01":"2014-12"].dropna()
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
{% include ft-chart.html id="dy-fifths" src="/assets/data/article-charts.json" label="Average return per year after inflation and growth of real dividends of the S&P Composite index over the next ten years for five groups of months sorted by the dividend yield, 1871 to 2014" code=code_fifths mcp="Using Robert Shiller's US stock market data, what were the dividend yield and the real total return price of the S&P Composite index in June 1932 and June 1942, and in August 2000 and August 2010?" %}

**When the yield was in its highest fifth, above 5.7%, shares returned 10.7% a year over the next ten years, against 4.8% in the lowest fifth, below 3.0%.** The returns rose with every step, from 4.8% to 5.7%, 6.4%, 7.2% and 10.7%. The highest fifth had no losing decade in 346 months, the lowest had 76.

Dividend growth went the other way, and only by a little. After the lowest yields, real dividends grew 2.8% a year, after the highest 1.7%. The gap in returns between the two ends was 5.9 percentage points, the gap in dividend growth 1.1.

## Returns Adjusted, Dividend Growth Barely Did

R-squared puts a number on that: the share of the variation in a later return, or in later dividend growth, that a straight line through the yield explains. I use the logarithm of the yield, as Campbell and Shiller did. The share explained over one, five and ten years, and for dividend growth:

{% capture code_horizon %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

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
    both = pd.concat([log_yield, target], axis=1).loc["1871-01":"2014-12"].dropna()
    model = sm.OLS(both.iloc[:, 1], sm.add_constant(both.iloc[:, 0])).fit(cov_type="HAC", cov_kwds={"maxlags": lags})
    fits[name] = {"R-squared": model.rsquared, "Doubling of the yield": model.params.iloc[1] * np.log(2), "t-statistic": model.tvalues.iloc[1]}
fits = pd.DataFrame(fits).T
```
{% endcapture %}
{% include ft-chart.html id="dy-horizon" src="/assets/data/article-charts.json" label="Share of the variation in the return after inflation of the next year, five years and ten years, and in the growth of real dividends over ten years, explained by the dividend yield, 1871 to 2014" code=code_horizon mcp="Using Robert Shiller's US stock market data, what were the dividend, the real dividend and the real total return price of the S&P Composite index in December 1949, December 1959, December 1999 and December 2009?" %}

**The yield explained 13.3% of the variation in the return of the next ten years and 4.8% of the variation in dividend growth.** Over one year it explained 3.3%, which is why the yield is close to useless for timing within a year and still informative for a decade.

A yield twice as high went with a return 3.0 percentage points a year higher over the next ten years, with a t-statistic of 2.5, and with dividend growth 1.0 point lower, with a t-statistic of -1.5. That second number is the one John Cochrane put at the centre of [The Dog That Did Not Bark](https://doi.org/10.1093/rfs/hhm046){:target="_blank"} (Review of Financial Studies, 2008). The yield moves a lot. If dividend growth doesn't explain those moves, returns have to, and over 144 years of starting months dividend growth barely did.

## After 1988 the Forecast Lost to the Plain Average

A fit over the whole history uses decades nobody had seen at the time. The sensitivity check gives each month only what was known then: a line fitted on the starting months whose ten years had ended, compared with the average return of those same decades. The split is 1988, when Fama and French published. The forecast, the average and what shares returned:

{% capture code_oos %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

log_yield = np.log(shiller["Dividend"] / shiller["Price"])
total_return = shiller["Real Total Return Price"]
next_ten_years = (total_return.shift(-120) / total_return) ** (1 / 10) - 1

# for every month, a line fitted only on the starting months whose ten years had ended
both = pd.concat([log_yield, next_ten_years], axis=1, keys=["Log yield", "Next ten years"])
rows = []
for i, month in enumerate(both.index):
    if not "1911-01" <= month <= "2014-12":
        continue
    past = both.iloc[: i - 120 + 1].dropna()
    slope, intercept = np.polyfit(past["Log yield"], past["Next ten years"], 1)
    rows.append((month, intercept + slope * both["Log yield"].iloc[i], past["Next ten years"].mean(), both["Next ten years"].iloc[i]))
forecasts = pd.DataFrame(rows, columns=["Month", "Forecast", "Average", "Actual"]).set_index("Month")

# how far each missed, before and after Fama and French (1988)
errors = {}
for label, (start, end) in {"1911 to 1987": ("1911-01", "1987-12"), "1988 to 2014": ("1988-01", "2014-12")}.items():
    part = forecasts.loc[start:end]
    errors[label] = {
        "Forecast": (part["Actual"] - part["Forecast"]).abs().mean(),
        "Average": (part["Actual"] - part["Average"]).abs().mean(),
        "Out-of-sample R-squared": 1 - ((part["Actual"] - part["Forecast"]) ** 2).mean() / ((part["Actual"] - part["Average"]) ** 2).mean(),
    }
```
{% endcapture %}
{% include ft-chart.html id="dy-oos" src="/assets/data/article-charts.json" label="Return per year after inflation of the S&P Composite index over the next ten years against a forecast from the dividend yield made with the data of the time and the average of earlier decades, 1911 to 2014" code=code_oos mcp="Using Robert Shiller's US stock market data, what were the dividend yield and the real total return price of the S&P Composite index in January 1990, January 2000, December 2014 and December 2024?" %}

**From 1988 the forecast from the yield missed the ten-year return by 7.1 percentage points a year on average, against 4.2 for the plain average of earlier decades.** From 1911 to 1987 it had been the other way round, 4.5 points against 5.1, and the forecast explained 24.8% of what the average left unexplained.

The months from January 1990 show what went wrong. The yield was 3.3%, low by the standard of the century before, and the line said 2.6% a year for the coming decade. Shares returned 15.0%. In December 2014 the line said 1.8% and shares returned 10.0%. Amit Goyal and Ivo Welch found the same pattern across many predictors in [A Comprehensive Look at the Empirical Performance of Equity Premium Prediction](https://doi.org/10.1093/rfs/hhm014){:target="_blank"} (Review of Financial Studies, 2008): what fits in hindsight often fails when used with the data of the time.

## Buybacks Moved the Average Yield

The first trap is the one in the payout ratio. From the 1980s American companies returned more cash through buybacks and less through dividends. Gustavo Grullon and Roni Michaely showed in [Dividends, Share Repurchases, and the Substitution Hypothesis](https://doi.org/10.1111/1540-6261.00474){:target="_blank"} (Journal of Finance, 2002) that firms financed buybacks with money that would otherwise have raised dividends, and that "before 1983, regulatory constraints inhibited firms from aggressively repurchasing shares". A dividend yield then sits lower for the same valuation, and a line fitted on the old average reads that as dear shares.

Two ways around it: measure the yield against its own past 30 years, so a slow shift in the average drops out, or use a measure that doesn't depend on payout, such as CAPE. The share of the next ten years explained over the full history, and the forecasts with the data of the time from 1988:

{% capture code_check %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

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


def out_of_sample_r_squared(measure, start="1988-01", end="2014-12"):
    both = pd.concat([measure, next_ten_years], axis=1, keys=["x", "y"])
    errors = []
    for i, month in enumerate(both.index):
        if not start <= month <= end:
            continue
        past = both.iloc[: i - 120 + 1].dropna()
        slope, intercept = np.polyfit(past["x"], past["y"], 1)
        errors.append((both["y"].iloc[i] - intercept - slope * both["x"].iloc[i], both["y"].iloc[i] - past["y"].mean()))
    errors = np.array(errors)
    return 1 - (errors[:, 0] ** 2).mean() / (errors[:, 1] ** 2).mean()


check = pd.DataFrame({
    "R-squared, 1871 to 2014": {name: pd.concat([m, next_ten_years], axis=1).loc["1871-01":"2014-12"].dropna().corr().iloc[0, 1] ** 2 for name, m in measures.items()},
    "Out-of-sample R-squared, 1988 to 2014": {name: out_of_sample_r_squared(m) for name, m in measures.items()},
})

# the same in-sample fit on the starting months from 1988 alone
recent = pd.concat([log_yield, next_ten_years], axis=1).loc["1988-01":"2014-12"].dropna()
recent_r_squared = recent.corr().iloc[0, 1] ** 2
```
{% endcapture %}
{% include ft-chart.html id="dy-check" src="/assets/data/article-charts.json" label="Share of the variation in the return of the next ten years explained by the dividend yield, the yield against its past 30 years and the CAPE earnings yield, 1871 to 2014, and their forecasts with the data of the time from 1988" code=code_check mcp="Using Robert Shiller's US stock market data, what were the dividend, the price and the CAPE of the S&P Composite index in December of every year from 1960 to 2014?" %}

**Measured against its own past 30 years, the yield explained 22.2% of the next ten years, and from 1988 its forecasts beat the plain average, with an out-of-sample R-squared of 16.1% against -116.6% for the raw yield.** CAPE explained more over the full history, 27.9%, but from 1988 it also lost to the average, at -30.9%. Jacob Boudoukh, Roni Michaely, Matthew Richardson and Michael Roberts went the direct way in [On the Importance of Measuring Payout Yield](https://doi.org/10.1111/j.1540-6261.2007.01226.x){:target="_blank"} (Journal of Finance, 2007): with buybacks added to dividends, they found the predictability that the dividend yield alone had lost. Shiller's data has no buybacks, so I can't repeat their test here.

The second trap is a fit at its best while forecasts failed. On the starting months from 1988 to 2014 alone, the raw yield explained 71.0% of the next ten years, against 27.5% from 1871 to 1987, in exactly the years its forecasts missed by 7.1 points. The slope still worked, low yields still came before lower returns, but around an average that had moved. Those 324 months also hold fewer than three separate decades. Martin Lettau and Stijn Van Nieuwerburgh describe the same thing in [Reconciling the Return Predictability Evidence](https://doi.org/10.1093/rfs/hhm074){:target="_blank"} (Review of Financial Studies, 2008): shifts in the long-run level of a ratio make its forecasts hard to use out of sample.

## What This Means for an Expected Return

Over 144 years of starting months, the dividend yield sorted decades. The highest fifth returned 10.7% a year after inflation and never lost over ten years, the lowest returned 4.8%, and dividend growth did little of the adjusting. That supports the idea behind the measure: a high price against the cash paid out is followed by lower returns, and hardly at all by faster growth of that cash.

As a forecast it needs a stable average, and companies changed how they pay. The line fitted on decades that had ended missed the 1990s by 12.4 percentage points a year and lost to the plain average from 1988. In December 2024, where this data ends, the yield was 1.2%, and a line over the full history gave 1.8% a year for the ten years after. The same line gave 3.7% in December 2014, and the return was 10.0%. Next to that, the forecast with the data of the time came in below the actual return in 322 of the 324 starting months from 1988.

The series to watch are the yield against its own recent history, total payout with buybacks, and real dividend growth, which would have to pick up if a low yield is to end in decent returns. All of it is one country, without costs or taxes.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2024: the price, dividend and earnings of the S&P Composite index, the real dividend, the real price, the real total return price and CAPE.

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Prices are the average of the daily closes in each month, dividends and earnings those of the past twelve months. The real total return price reinvests one twelfth of the yearly dividend each month and is deflated with the consumer price index.

**What I did to it:** the dividend yield is dividends over price, and the payout ratio is dividends over earnings, both summed over the past 120 months. The return of the next ten years is the growth per year of the real total return price over the 120 months after each month, for the 1,728 starting months from January 1871 to December 2014; dividend growth is the same for the real dividend. The fits are straight lines on the logarithm of the yield, with Newey-West standard errors over as many lags as the horizon has months. The fifths are five groups of 345 or 346 starting months. For the forecasts with the data of the time I fitted the line again for every month from January 1911 on the starting months whose ten years had ended, and compared it with the average of those decades. The yield against its past 30 years is the logarithm of the yield minus its average over the 360 months before.

**Limits:** the months overlap, so 1,728 starting months hold fewer than 15 separate decades, and the 324 from 1988 fewer than three. Shiller's data has no buybacks or share issues, so the payout yield can't be measured with it. Monthly averages make falls smaller than daily closes would. Nobody could buy this index for most of the period, and no costs or taxes are taken off. The result is for one country.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data. The same data tested [how well CAPE predicted ten-year returns](/articles/cape-ratio-predictive-power) and [the Fed model of earnings yield against bond yield](/articles/fed-model-valuation).

**Further reading:** Eugene Fama and Kenneth French, [Dividend Yields and Expected Stock Returns](https://doi.org/10.1016/0304-405X(88)90020-7){:target="_blank"} (Journal of Financial Economics, 1988). John Cochrane, [The Dog That Did Not Bark: A Defense of Return Predictability](https://doi.org/10.1093/rfs/hhm046){:target="_blank"} (Review of Financial Studies, 2008). Jacob Boudoukh, Roni Michaely, Matthew Richardson and Michael Roberts, [On the Importance of Measuring Payout Yield: Implications for Empirical Asset Pricing](https://doi.org/10.1111/j.1540-6261.2007.01226.x){:target="_blank"} (Journal of Finance, 2007).

{% include ft-charts-script.html %}

---
title: "Volatility Clustering and GARCH, Tested Since 1928"
seo_title: "Volatility Clustering and GARCH: Tested on the S&P 500"
date: 2027-05-06 15:00:00 +0200
last_modified_at: 2027-05-06
permalink: /articles/volatility-clustering-garch
excerpt: "From 1928 to 2024, a day among the S&P 500's largest tenth of moves was followed by another such day 28% of the time, against 10% for any day. Last month's volatility forecast the next month's almost as well as a GARCH model."
description: "Volatility clustering on the S&P 500 since 1928: big days followed big days 28% of the time against 10%. GARCH, simple forecasts and volatility targets tested."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The direction of the stock market is close to unpredictable from one day to the next, while the size of its moves is not. Over 97 years of the S&P 500, I tested how far that goes and how much a risk model can use it."
key_points:
  - "From 1928 to 2024, a day among the S&P 500's largest tenth of moves was followed by another such day 28% of the time, against 10% for any day. The size of the daily move was still correlated 0.14 with the same day a year earlier."
  - "Forecast with the data of the time, a GARCH model explained 41% of the variation in the next month's volatility and last month's volatility 39%. Over the next twelve months the GARCH model explained 6%, because the 1930s set the level it reverted to."
  - "A portfolio that held 15% divided by last month's volatility stayed between 10% and 20% volatility in 90 of 98 years, against 54 for the market. It still lost 23.0% in October 1987, as much as the market, because September had been calm."
cover:
  image: /assets/images/articles/volatility-clustering-garch/cover.jpg
  alt: "Painting of a steamboat almost lost in a swirling snow storm at sea, with dark waves and a white vortex of snow and spray around a thin mast."
  credit: "Snow Storm: Steam-Boat off a Harbour's Mouth, J. M. W. Turner, 1842, public domain (Tate, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:J.M.W._Turner_%E2%80%93_Snow_Storm_-_Steam-Boat_off_a_Harbour%27s_Mouth.jpg"
  position: "50% 50%"
  creator: "J. M. W. Turner"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From January 1928 to December 2024, a day on which the S&P 500 moved by more than 1.7% in either direction, the largest tenth of its daily moves, was followed by another such day 28% of the time. For any day picked at random the chance was 10%.

Does the size of a market's moves come in runs? It does, and quite strongly. The size of the daily move was correlated 0.32 with the day before and still 0.14 with the same day a year earlier, while the direction of the move was not correlated at all. That is the idea behind GARCH, the model most risk systems use to turn the recent past into a volatility forecast, and behind every portfolio that cuts its exposure when markets get rough. I use the daily closes of the S&P 500 from 1928 to 2024, Kenneth French's US market returns for the portfolio test and ten other stock markets from 2000 to 2024.

## The Size of a Move Echoed for a Year, Its Direction Did Not

Benoit Mandelbrot noticed the pattern in cotton prices in [The Variation of Certain Speculative Prices](https://doi.org/10.1086/294632){:target="_blank"} (Journal of Business, 1963): large price changes tended to be followed by large changes, of either sign, and small ones by small ones. The test is an autocorrelation, the correlation of a series with itself a number of days earlier. For the return itself it measures whether one day's direction says something about the next. For the absolute return, the size of the move, whether a rough day tends to follow a rough day. Both, for 1 to 250 trading days apart:

{% capture code_acf %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = close.pct_change().loc["1928-01-01":].dropna()
size = sp500.abs()

# correlation of the return, and of its size, with the same series 1 to 250 trading days earlier
autocorrelation = pd.DataFrame(
    {"Size of the return": [size.autocorr(lag) for lag in range(1, 251)], "Return": [sp500.autocorr(lag) for lag in range(1, 251)]},
    index=range(1, 251),
)

# how often a day in the largest tenth of moves was followed by another one, the next day and within five days
big = size > size.quantile(0.9)
next_day = big.shift(-1)[big].mean()
within_five_days = (big.rolling(5).sum().shift(-5) > 0)[big].mean()
```
{% endcapture %}
{% include ft-chart.html id="vc-acf" src="/assets/data/article-charts.json" label="Autocorrelation of the S&P 500's daily returns and of their absolute size at 1 to 250 trading days apart, 1928 to 2024" code=code_acf mcp="What was the volatility of the S&P 500 ^GSPC in each year from 1928 to 2024, based on its daily returns?" %}

**The size of the daily move was correlated 0.32 with the day before and still 0.14 with the same day a year earlier, while the return itself was correlated -0.01 with the day before.** With 24,366 trading days, anything within about 0.013 of zero is what chance gives. The direction of the market stayed close to a coin flip, as an efficient market would have it, but the size of its moves carried a memory of more than a year. After a day in the largest tenth of moves, the chance of at least one more such day in the next five trading days was 70%, against 31% for any day.

For a professional this splits the forecasting problem in two. Expected returns are hard to read from the recent past, while risk can be read from it quite well. The same pattern shows in whole years: the volatility of one calendar year was correlated 0.63 with that of the next.

## A GARCH Model Gives a Shock a Half-Life of 153 Days

Robert Engle turned the observation into a model in [Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation](https://doi.org/10.2307/1912773){:target="_blank"} (Econometrica, 1982), and Tim Bollerslev gave it the form most risk systems use in [Generalized Autoregressive Conditional Heteroskedasticity](https://doi.org/10.1016/0304-4076(86)90063-1){:target="_blank"} (Journal of Econometrics, 1986). In a GARCH(1,1) the variance expected for the next day is a constant, plus a weight (alpha) on the last squared return, plus a weight (beta) on the last variance. Engle shared the 2003 Nobel prize in economics "for methods of analyzing economic time series with time-varying volatility (ARCH)". The volatility the model expected at each month end, next to the volatility the market actually had that month:

{% capture code_garch %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# GARCH(1,1) with a mean of zero and normal shocks, fitted to every daily return from January 1928
parameters = toolkit.risk.get_garch_parameters(period="daily", diagnostics=True)
variance = toolkit.risk.get_garch(period="daily", rounding=12)["^GSPC"]
variance.index = variance.index.to_timestamp()
garch_volatility = np.sqrt(variance * 252).groupby(variance.index.to_period("M")).last()

# the realised volatility of each month from the daily returns
prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = close.pct_change().loc["1928-01-01":].dropna()
realised_volatility = np.sqrt((sp500**2).groupby(sp500.index.to_period("M")).mean() * 252)
```
{% endcapture %}
{% include ft-chart.html id="vc-garch" src="/assets/data/article-charts.json" label="GARCH conditional volatility at each month end and realised monthly volatility of the S&P 500, 1928 to 2024" code=code_garch mcp="What were the GARCH(1,1) parameters of the S&P 500 ^GSPC fitted on daily returns from January 1928 to December 2024, with the persistence and half-life?" %}

**Fitted to all 24,366 days, the model puts a weight of 0.093 on the last squared return and 0.903 on the last variance, so half of a shock to the variance fades in 153 trading days, about seven months.** The two weights add up to 0.9955, the persistence: each day 0.45% of the gap between the variance and its long-run level closes. Day by day, the expected volatility ran from 6.0% a year in February 1964 to 107% three days after Black Monday in October 1987, with peaks of 86% in October 2008 and 97% in March 2020.

The line follows the realised volatility closely because it is built from the same returns, a day behind. What it adds is a number for the next day that rises the moment a large move comes in and then fades at a known speed, which is exactly what a value-at-risk model or a margin system needs.

## Last Month Forecast the Next Month Almost as Well as GARCH

A model fitted to the whole period has seen the future. The fair test is a forecast with the data of the time: at every month end from 1938, a GARCH model fitted to the returns up to that year, against two rules of thumb, last month's volatility and the past year's. The share of the variation in the volatility that followed that each forecast explained, over the next month, three months and twelve months:

{% capture code_forecast %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.risk.volatility.garch_model import get_garch, get_garch_weights

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = close.pct_change().loc["1928-01-01":].dropna()
returns = sp500.to_numpy()
position = {day: i for i, day in enumerate(sp500.index)}
month_ends = pd.Series(sp500.index, index=sp500.index).groupby(sp500.index.to_period("M")).last()

# GARCH(1,1) refitted at every year end on all returns up to then
weights = {year: get_garch_weights(sp500.loc[:f"{year}-12-31"].to_numpy()) for year in range(1937, 2024)}
horizons = {"Next month": 21, "Next three months": 63, "Next twelve months": 252}

rows = []
for month, day in month_ends.items():
    if month.year < 1938 or month >= pd.Period("2024-12", "M"):
        continue
    t = position[day]
    omega, alpha, beta = weights[month.year - 1]
    next_variance = get_garch(returns[: t + 2], weights=weights[month.year - 1])[-1]
    long_run = omega / (1 - alpha - beta)
    for name, days in horizons.items():
        future = returns[t + 1 : t + 1 + days]
        if len(future) < days:
            continue
        path = long_run + (alpha + beta) ** np.arange(days) * (next_variance - long_run)
        rows.append({
            "horizon": name,
            "realised": np.sqrt(np.mean(future**2) * 252),
            "GARCH": np.sqrt(path.mean() * 252),
            "Last month": np.sqrt(np.mean(returns[t - 20 : t + 1] ** 2) * 252),
            "Past year": np.sqrt(np.mean(returns[t - 251 : t + 1] ** 2) * 252),
        })
forecasts = pd.DataFrame(rows)

# share of the variation explained: the squared correlation of forecast and realised volatility
explained = forecasts.groupby("horizon").apply(lambda g: g[["GARCH", "Last month", "Past year"]].corrwith(g["realised"]) ** 2)
```
{% endcapture %}
{% include ft-chart.html id="vc-forecast" src="/assets/data/article-charts.json" label="Share of the S&P 500's realised volatility over the next one, three and twelve months explained by a GARCH forecast, last month's volatility and the past year's volatility, 1938 to 2024" code=code_forecast mcp="What was the GARCH variance forecast of the S&P 500 ^GSPC for the next 21 trading days, fitted on daily returns from January 1928 to December 2007?" %}

**For the next month, the GARCH forecast explained 41% of the variation in volatility, last month's volatility 39% and the average volatility since 1928 almost nothing.** Clustering makes volatility forecastable, but most of what can be forecast is already in the last few weeks of returns, which anyone can compute without a model. The GARCH forecast was also too high on average: 16.2% against a realised 13.9%.

Further out the order turned. Over the next twelve months last month's volatility explained 20% and the past year's 19%, while the GARCH forecast explained only 6% and averaged 24.5% against a realised 14.7%. A GARCH forecast fades towards the model's long-run level as the horizon grows, so at a year ahead that level decides the forecast, and here it was set by the 1930s. I come back to that below.

## A Volatility Target Kept 90 of 98 Years Between 10% and 20%

If volatility comes in runs, a portfolio can hold fewer shares when it is high and more when it is low, and so keep its own risk steadier. Alan Moreira and Tyler Muir tested this in [Volatility-Managed Portfolios](https://doi.org/10.1111/jofi.12513){:target="_blank"} (Journal of Finance, 2017) and found higher Sharpe ratios for the market and for most factors. A simple version holds shares worth 15% divided by last month's volatility of the market, at most 1.5 times the capital, with the rest in Treasury bills. Its volatility per year and its fall from each peak, next to the market's:

{% capture code_target %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

# Kenneth French's daily US market return above bills, and the bill return
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
factors.index = factors.index.to_timestamp()
factors = factors.loc["1926-07-01":"2024-12-31"]
excess, bills = factors["Mkt-RF"], factors["RF"]
month = excess.index.to_period("M")

# weight in shares: 15% over last month's realised volatility, at most 1.5
month_volatility = np.sqrt((excess**2).groupby(month).sum() * 12)
weight = (0.15 / month_volatility.shift(1)).clip(upper=1.5)
managed = (bills + weight.reindex(month).to_numpy() * excess).loc["1927-01-01":]
market = (bills + excess).loc["1927-01-01":]

volatility_per_year = pd.DataFrame({
    "US market": market.groupby(market.index.year).std() * np.sqrt(market.groupby(market.index.year).count()),
    "15% volatility target": managed.groupby(managed.index.year).std() * np.sqrt(managed.groupby(managed.index.year).count()),
})
value = pd.DataFrame({"US market": (1 + market).cumprod(), "15% volatility target": (1 + managed).cumprod()})
fall_from_peak = value / value.cummax() - 1
sharpe_ratio = {name: (r - bills.loc["1927-01-01":]).mean() / (r - bills.loc["1927-01-01":]).std() * np.sqrt(252) for name, r in (("US market", market), ("15% volatility target", managed))}
```
{% endcapture %}
{% include ft-chart.html id="vc-target" src="/assets/data/article-charts.json" label="Volatility per year and fall from the previous peak of the US stock market and of a portfolio targeting 15% volatility, 1927 to 2024" code=code_target mcp="What was the volatility of the S&P 500 ^GSPC in each month from January 1928 to December 2024, based on its daily returns?" %}

**The portfolio's volatility stayed between 10% and 20% in 90 of the 98 years, against 54 for the market, and its deepest fall was 62.5% against 84.1%.** The market had 12 years above 25% volatility, the portfolio two. Its Sharpe ratio, the return above bills per unit of volatility, was 0.56 against 0.45, and it grew 11.6% a year against 10.1%. Part of that extra growth came from leverage: the weight in shares averaged 1.17, so the portfolio was more often above the market's exposure than below it.

Steadier risk is the dependable part of the result, since it follows from the clustering alone. A higher Sharpe ratio also needs the returns in rough months to be weak compared with their risk, which held over this sample but is a separate and less stable finding. The weight changed by about 2.3 times the portfolio a year in total, so trading costs matter for anything less liquid than index futures.

## The 1930s Set the Long-Run Level, and Calm Months Hid 1987

The first trap is the period. A GARCH model assumes one long-run level of volatility, and when that level shifts, the model reads the shift as a very slow fade. Christopher Lamoureux and William Lastrapes showed this in [Persistence in Variance, Structural Change, and the GARCH Model](https://doi.org/10.1080/07350015.1990.10509794){:target="_blank"} (Journal of Business and Economic Statistics, 1990). The half-life of a shock fitted to each period of the S&P 500 separately, and to 11 stock markets from 2000 to 2024:

{% capture code_check %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.risk.volatility.garch_model import get_garch_weights

markets = {"^GSPC": "S&P 500", "^FTSE": "FTSE 100", "^GDAXI": "DAX", "^FCHI": "CAC 40", "^N225": "Nikkei 225", "^HSI": "Hang Seng",
           "^AXJO": "S&P/ASX 200", "^GSPTSE": "S&P/TSX Composite", "^BVSP": "Bovespa", "^KS11": "KOSPI", "^BSESN": "BSE Sensex"}


def daily_returns(ticker):
    # one index per Toolkit, so no other market's holidays are filled in
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    prices = toolkit.get_historical_data(period="daily")
    close = prices["Close"].squeeze()
    close.index = close.index.to_timestamp()
    return close.pct_change().dropna()


def half_life(returns):
    omega, alpha, beta = get_garch_weights(returns.to_numpy())
    return np.log(0.5) / np.log(alpha + beta)


sp500 = daily_returns("^GSPC").loc["1928-01-01":]
periods = {"1928 to 2024": ("1928", "2024"), "1928 to 1949": ("1928", "1949"), "1950 to 1986": ("1950", "1986"), "1987 to 2024": ("1987", "2024")}
periods.update({f"{decade}s": (str(decade), str(decade + 9)) for decade in range(1930, 2020, 10)})
periods["2020 to 2024"] = ("2020", "2024")
by_period = pd.Series({label: half_life(sp500.loc[start:end]) for label, (start, end) in periods.items()})
by_market = pd.Series({name: half_life(daily_returns(ticker).loc["2000-01-01":]) for ticker, name in markets.items()}).sort_values(ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="vc-check" src="/assets/data/article-charts.json" label="Half-life of a volatility shock in trading days, GARCH fitted to each period of the S&P 500 and to 11 stock markets from 2000 to 2024" code=code_check mcp="What were the GARCH(1,1) parameters of the S&P 500 ^GSPC, the FTSE 100 ^FTSE and the Nikkei 225 ^N225 fitted on daily returns from January 2000 to December 2024?" %}

**Fitted to 1987 to 2024 alone, the half-life was 43 days instead of 153, and in seven of the nine full decades it was below 65 days.** The 1930s lift both the persistence and the long-run level: fitted to the whole period the model returns to 23.8% volatility, fitted to 1987 to 2024 to 18.2%. As a sensitivity check I refitted the forecast test on only the past ten years at each year end. The share explained over the next twelve months rose from 6% to 12%, and the average forecast fell from 24.5% to 17.6%, against a realised 14.7%. The clustering itself held everywhere: in all 11 markets from 2000 to 2024 the size of the daily move was correlated between 0.20 and 0.37 with the day before, with half-lives from 30 days for the Nikkei 225 to 127 for the KOSPI.

The second trap is the first shock. Clustering says that a storm, once it has started, tends to go on. It says nothing about when the first one comes. September 1987 had a volatility of 17.4%, so the volatility target held about its full weight in October and lost 23.0% that month, a little more than the market's 22.6%. The GARCH model expected 34.5% volatility for 19 October 1987, and the 20.5% fall that day was 9.4 of its standard deviations. In March 2020 the target worked as intended, because February had already been rough: it held 0.63 times the market and lost 7.6% against 13.2%.

The third trap is the version that was published. The original rule of Moreira and Muir sizes the position by last month's variance with no limit on leverage, which in this data meant up to 15 times the capital. Over 1950 to 2024 that version had a lower Sharpe ratio than the market, 0.51 against 0.54, and from 2017, the year of publication, to 2024 it had 0.49 against 0.78. Scott Cederburg, Michael O'Doherty, Feifei Wang and Xuemin Yan found in [On the Performance of Volatility-Managed Portfolios](https://doi.org/10.1016/j.jfineco.2020.04.015){:target="_blank"} (Journal of Financial Economics, 2020) that across 103 equity strategies, versions that could be run in real time generally earned lower Sharpe ratios than the unmanaged strategies. The capped 15% target above held up better, with 0.71 against 0.70 from 2017 to 2024, but its edge in return depends on the period in a way its steadier risk does not.

## What This Means for a Risk Model

Over 97 years of the S&P 500, volatility clustered as Mandelbrot described and Engle and Bollerslev modelled it. A day among the largest tenth of moves was followed by another 28% of the time against 10%, and the size of the daily move still carried a correlation of 0.14 a year later, while its direction carried none. Risk can be read from the recent past much better than returns can.

For a professional the practical reading is that the short horizon is where volatility forecasts earn their keep, and that a simple one does most of the work. Last month's volatility explained 39% of the next month's and a GARCH model 41%. Beyond a few months the answer hinges on the long-run level a model reverts to, and a level fitted over 97 years carries the 1930s into every forecast. A volatility target built on the same clustering kept yearly risk between 10% and 20% in 90 of 98 years, which makes it a good tool for a risk budget, with a return edge that depended on leverage and on the period.

The series to watch are last month's realised volatility next to the long-run level the model assumes, and the half-life fitted over a recent window, which ran from 9 to 121 days across the decades. The limit that no clustering model removes is the first shock after a calm stretch, such as October 1987: a risk model that scales with recent volatility is at its least prepared exactly then.

### Data and method

**Source:** daily closing prices of the S&P 500 (S&P Dow Jones Indices) from December 1927 to December 2024 via Yahoo Finance, and of ten other stock market indices from January 2000 to December 2024: FTSE 100, DAX, CAC 40, Nikkei 225, Hang Seng, S&P/ASX 200, S&P/TSX Composite, Bovespa, KOSPI and BSE Sensex. For the portfolio test, Kenneth French's [Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, Fama/French 3 Factors (daily), July 1926 to December 2024.

**How the series is built:** the indices are price indices without dividends. The French market return is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, dividends included, and the bill rate is the one-month Treasury bill return.

**What I did to it:** daily returns are the change in the close, and each index is read on its own, so the holidays of one market are not filled in with flat days from another. Volatility is the root of the average squared daily return, times the root of 252 (a mean of zero, as in the GARCH model). The GARCH(1,1) has a mean of zero and normal shocks and is fitted by maximum likelihood. In the forecast test the model is refitted at every year end from 1937 to 2023, on all returns since January 1928 or, in the sensitivity check, on the past ten years, and its forecast over a horizon is the average of its variance path. The volatility target sets its weight at each month end from the month just ended. The S&P 500 data has 24,366 trading days.

**Limits:** the S&P 500 had about 90 stocks before March 1957 and the early index data is less precise. The share explained is a squared correlation, so it rewards a forecast that moves with volatility even when its level is off, which is why the text gives the averages next to it. The volatility target uses no trading costs, and borrowing at the bill rate is cheaper than most investors can borrow.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices, fits the GARCH models and reads Kenneth French's factors ([GARCH docs](/projects/financetoolkit/docs/risk/garch-volatility-model)). The Python button on each chart shows the code and the MCP button a question that returns the same kind of data. The largest spikes in volatility above are those of [the 1929 crash](/articles/stock-market-crash-1929), [Black Monday in 1987](/articles/black-monday-1987) and [the Covid crash of 2020](/articles/covid-stock-market-crash-2020).

**Further reading:** Benoit Mandelbrot, [The Variation of Certain Speculative Prices](https://doi.org/10.1086/294632){:target="_blank"} (Journal of Business, 1963). Christopher Lamoureux and William Lastrapes, [Persistence in Variance, Structural Change, and the GARCH Model](https://doi.org/10.1080/07350015.1990.10509794){:target="_blank"} (Journal of Business and Economic Statistics, 1990). Scott Cederburg, Michael O'Doherty, Feifei Wang and Xuemin Yan, [On the Performance of Volatility-Managed Portfolios](https://doi.org/10.1016/j.jfineco.2020.04.015){:target="_blank"} (Journal of Financial Economics, 2020).

{% include ft-charts-script.html %}

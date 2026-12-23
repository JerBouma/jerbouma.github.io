---
title: "Volatility Clustering and GARCH, Tested Since 1928"
seo_title: "Volatility Clustering and GARCH: Tested on the S&P 500"
date: 2028-06-27 15:00:00 +0200
last_modified_at: 2027-05-06
permalink: /articles/volatility-clustering-garch
excerpt: "Big moves in the S&P 500 come in runs. Since 1928 a day among its largest tenth of moves was followed by another such day 28% of the time, against 10% for any day. Last month's volatility forecast the next month almost as well as a GARCH model."
description: "Volatility clustering on the S&P 500 since 1928: big days tend to follow big days, so risk can be forecast. A GARCH model, a simple forecast and a volatility target tested."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The direction of the stock market is close to unpredictable from one day to the next, while the size of its moves is not. I used 98 years of the S&P 500 to test how far that goes and how much a risk model can use it."
key_points:
  - "Big moves come in runs. Since 1928 a day among the S&P 500's largest tenth of moves was followed by another such day 28% of the time, against 10% for any day. The direction of the next move stayed close to a coin flip."
  - "A month ahead, last month's volatility forecast the market's risk almost as well as a GARCH model. A year ahead the GARCH model did worst. It drifts back to a long-run level, and the wild 1930s had set that level high."
  - "A portfolio that held fewer shares after rough months kept its risk much steadier than the market, but it still lost as much as the market in October 1987, because September had been calm."
cover:
  image: /assets/images/articles/volatility-clustering-garch/cover.jpg
  alt: "Painting of a steamboat almost lost in a swirling snow storm at sea, with dark waves and a white vortex of snow and spray around a thin mast."
  credit: "Snow Storm: Steam-Boat off a Harbour's Mouth, J. M. W. Turner, 1842, public domain (Tate, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:J.M.W._Turner_%E2%80%93_Snow_Storm_-_Steam-Boat_off_a_Harbour%27s_Mouth.jpg"
  position: "50% 50%"
  creator: "J. M. W. Turner"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1928 to 2025, a day on which the S&P 500 moved by more than 1.7%, up or down, was followed by another such day 28% of the time. Moves of that size made up the largest tenth of all days, so on a day picked at random the chance of one was only 10%.

Does the size of a market's moves come in runs? It does, and quite strongly, while the direction of the next move stays close to a coin flip. That makes risk forecastable, and a simple forecast does most of the work. The usual measure of that risk is volatility, the typical size of a market's moves. Last month's volatility forecast the next month almost as well as GARCH, the best-known model for this kind of forecast, and a portfolio that held fewer shares after rough months kept its own risk much steadier. Neither of them saw the first shock after a calm spell coming, such as October 1987.

This matters because value at risk (the loss a portfolio should exceed only on rare days), margin requirements (the collateral traders must put up) and many portfolio rules are set from volatility. The test is about how large the next moves will be and says little about whether prices will rise or fall. I use the daily closes of the S&P 500 from 1928 to 2025, Kenneth French's US market returns for the portfolio test and ten other stock markets from 2000 to 2025.

## The Size of a Move Echoed for a Year, Its Direction Did Not

Benoit Mandelbrot noticed the pattern in cotton prices in [The Variation of Certain Speculative Prices](https://doi.org/10.1086/294632){:target="_blank"} (Journal of Business, 1963): large price changes tended to be followed by large changes, of either sign, and small ones by small ones. The way to test it is a correlation, a number between -1 and 1 that says how closely two series move together, here between each day's move and the move some days earlier. A correlation near zero means that one says nothing about the other. How strongly the direction and the size of a move echoed, for days up to a year apart:

{% capture code_acf %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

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

# the correlation with a year earlier without the 1930s and 1940s
size_since_1950 = size.loc["1950-01-01":].autocorr(250)
```
{% endcapture %}
{% include ft-chart.html id="vc-acf" src="/assets/data/article-charts.json" label="Autocorrelation of the S&P 500's daily returns and of their absolute size at 1 to 250 trading days apart, 1928 to 2025" code=code_acf mcp="What was the autocorrelation of the daily returns of the S&P 500 ^GSPC at 1 to 10 trading days apart from January 1928 to December 2025, and what was its volatility in each of those years?" %}

**The size of a day's move was clearly linked to the size of the day before, and the link could still be traced a year later, while its direction was not linked at all.** For the size the correlation was about 0.3 with the day before and 0.14 with the same day a year earlier, and for the direction it was close to zero. The market's direction stayed close to a coin flip, as you would expect in an efficient market.

For a professional this splits the forecasting problem in two. Expected returns are hard to read from the recent past, while risk can be read from it quite well.

## A GARCH Model Lets a Shock Fade Over Months

Robert Engle turned the observation into a model in [Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation](https://doi.org/10.2307/1912773){:target="_blank"} (Econometrica, 1982), and Tim Bollerslev gave it its best-known form, GARCH, in [Generalized Autoregressive Conditional Heteroskedasticity](https://doi.org/10.1016/0304-4076(86)90063-1){:target="_blank"} (Journal of Econometrics, 1986). In the model a large move lifts the volatility expected for the next day at once, and the forecast then fades back towards a long-run level. Engle shared the 2003 Nobel prize in economics "for methods of analyzing economic time series with time-varying volatility (ARCH)". How closely the model's expectation followed what the market then did:

{% capture code_garch %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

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
{% include ft-chart.html id="vc-garch" src="/assets/data/article-charts.json" label="GARCH conditional volatility at each month end and realised monthly volatility of the S&P 500, 1928 to 2025" code=code_garch mcp="What were the GARCH(1,1) parameters of the S&P 500 ^GSPC fitted on daily returns from January 1928 to December 2025, with the persistence and half-life?" %}

**Fitted to all 98 years, the model lets half of a shock fade in about seven months.** That is its half-life, the time in which half of the extra risk after a large move disappears, and it comes to 142 trading days. Day by day, the forecast was highest right after Black Monday in October 1987, with later peaks in October 2008 and March 2020.

The model follows the market's actual volatility closely because it is built from the same returns, a day behind. What it adds is a number for the next day that fades at a known speed, which is what a value-at-risk model or a margin system needs.

## Last Month Forecast the Next Month Almost as Well as GARCH

A model fitted to the whole period has seen the future. The fair test is a forecast made with only the data of the time. So at every month end from 1938 I compared a GARCH model fitted to the returns up to then with two rules of thumb, which assume that the volatility of the last month or of the past year will carry on. To score them I measured what share of the later ups and downs in volatility each forecast caught. A perfect forecast would score 100%, and 0% means it does no better than always guessing the same number. How the three did, from a month to a year ahead:

{% capture code_forecast %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.risk.volatility.garch_model import get_garch, get_garch_weights

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = close.pct_change().loc["1928-01-01":].dropna()
returns = sp500.to_numpy()
position = {day: i for i, day in enumerate(sp500.index)}
month_ends = pd.Series(sp500.index, index=sp500.index).groupby(sp500.index.to_period("M")).last()

# GARCH(1,1) refitted at every year end on all returns up to then
weights = {year: get_garch_weights(sp500.loc[:f"{year}-12-31"].to_numpy()) for year in range(1937, 2025)}
horizons = {"Next month": 21, "Next three months": 63, "Next twelve months": 252}

rows = []
for month, day in month_ends.items():
    if month.year < 1938 or month >= pd.Period("2025-12", "M"):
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
{% include ft-chart.html id="vc-forecast" src="/assets/data/article-charts.json" label="Share of the S&P 500's realised volatility over the next one, three and twelve months explained by a GARCH forecast, last month's volatility and the past year's volatility, 1938 to 2025" code=code_forecast mcp="What was the GARCH variance forecast of the S&P 500 ^GSPC for the next 21 trading days, fitted on daily returns from January 1928 to December 2007?" %}

**A month ahead, the GARCH forecast caught 40% of the swings in volatility and last month's volatility 38%.** Always guessing the average since 1928, which ignores the clustering, caught almost nothing. Most of what can be forecast is already in the last few weeks of returns, and you can use those without a model.

A year ahead the order flipped, and the GARCH forecast did worst of the three. The further ahead it looks, the more the model leans on its long-run level. The wild 1930s had set that level high, so its forecast for the next twelve months averaged about 24%, while the volatility that followed averaged 15%. I come back to that below.

## A Volatility Target Kept the Risk Much Steadier

If volatility comes in runs, a portfolio can hold fewer shares when it is high and more when it is low, and so keep its own risk steadier. Alan Moreira and Tyler Muir tested this in [Volatility-Managed Portfolios](https://doi.org/10.1111/jofi.12513){:target="_blank"} (Journal of Finance, 2017) and found a better return for the risk taken, for the market and for most factors, the styles of investing (such as buying small or cheap companies) that researchers use to explain returns. A simple version aims for a volatility of 15% a year. After a calm month it holds more shares, up to one and a half times its capital with borrowed money, and after a rough month fewer, with the rest in Treasury bills. How it did against simply holding the market:

{% capture code_target %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors.index = factors.index.to_timestamp()
factors = factors.loc["1926-07-01":"2025-12-31"]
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
{% include ft-chart.html id="vc-target" src="/assets/data/article-charts.json" label="Volatility per year and fall from the previous peak of the US stock market and of a portfolio targeting 15% volatility, 1927 to 2025" code=code_target mcp="Using Kenneth French's daily US market return (the market factor plus the Treasury bill rate), what was the volatility of US stocks in each year from 1927 to 2025, and what was their maximum drawdown over the whole period?" %}

**The portfolio's risk stayed between 10% and 20% a year in more than nine of every ten years since 1927, and the market's in just over half of them.** Its deepest fall from a peak was smaller as well, just under 63% against 84% for the market. It also earned somewhat more for the risk it took, but part of its higher return came from borrowing, as it held on average about 1.2 times its capital in shares.

Steadier risk is the dependable part of the result, since it follows from the clustering alone. The better return for the risk is a separate finding that depends on the period, as the next section shows. The rule also trades quite a lot, so trading costs matter for anything less liquid than index futures.

## The 1930s Set the Long-Run Level, and Calm Months Hid 1987

The first trap is the period. A GARCH model assumes one long-run level of volatility, and if that level changes during the data, the model mistakes the change for a shock that fades very slowly. Christopher Lamoureux and William Lastrapes showed this in [Persistence in Variance, Structural Change, and the GARCH Model](https://doi.org/10.1080/07350015.1990.10509794){:target="_blank"} (Journal of Business and Economic Statistics, 1990). When the model is fitted to most shorter periods, or to other markets, its memory is shorter:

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
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    prices = toolkit.get_historical_data(period="daily")
    close = prices["Close"].squeeze()
    close.index = close.index.to_timestamp()
    return close.pct_change().dropna()


def half_life(returns):
    omega, alpha, beta = get_garch_weights(returns.to_numpy())
    return np.log(0.5) / np.log(alpha + beta)


sp500 = daily_returns("^GSPC").loc["1928-01-01":]
periods = {"1928 to 2025": ("1928", "2025"), "1928 to 1949": ("1928", "1949"), "1950 to 1986": ("1950", "1986"), "1987 to 2025": ("1987", "2025")}
periods.update({f"{decade}s": (str(decade), str(decade + 9)) for decade in range(1930, 2020, 10)})
periods["2020 to 2025"] = ("2020", "2025")
by_period = pd.Series({label: half_life(sp500.loc[start:end]) for label, (start, end) in periods.items()})
by_market = pd.Series({name: half_life(daily_returns(ticker).loc["2000-01-01":]) for ticker, name in markets.items()}).sort_values(ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="vc-check" src="/assets/data/article-charts.json" label="Half-life of a volatility shock in trading days, GARCH fitted to each period of the S&P 500 and to 11 stock markets from 2000 to 2025" code=code_check mcp="What were the GARCH(1,1) parameters of the S&P 500 ^GSPC, the FTSE 100 ^FTSE and the DAX ^GDAXI fitted on daily returns from January 2000 to December 2025, with the half-life of a shock?" %}

**Fitted to the years since 1987 alone, half of a shock faded in about two months instead of seven, and in most decades it was three months or less.** The move from the very rough markets of the 1930s to calmer ones later lengthens the model's memory and lifts the long-run level it returns to. The years before 1950 also explain much of why the size of a day's move was still linked to the size a year earlier. The clustering itself held everywhere, in all eleven markets from 2000 to 2025.

The second trap is the first shock. Clustering says that a storm, once it has started, tends to go on. It says nothing about when the first one comes. September 1987 was a calm month, so the volatility target held about its full weight in shares in October and lost 23% that month, about as much as the market. In March 2020 it worked as intended: February had already been rough, so it held fewer shares and lost a little over half as much as the market.

The third trap is relying on the version of the rule that was published. The original rule of Moreira and Muir has no limit on borrowing, and from 1950 it earned less for its risk than the market, including in the years after the paper came out. Scott Cederburg, Michael O'Doherty, Feifei Wang and Xuemin Yan found much the same across 103 equity strategies in [On the Performance of Volatility-Managed Portfolios](https://doi.org/10.1016/j.jfineco.2020.04.015){:target="_blank"} (Journal of Financial Economics, 2020): versions that an investor could actually have followed at the time generally did worse than the strategies left alone. My capped version earned the same return for its risk as the market from 2017 to 2025. Its better return for the risk comes from the years before that, while the steadier risk held throughout.

## What This Means for a Risk Model

Over 98 years of the S&P 500, volatility came in runs, as Mandelbrot described and Engle and Bollerslev modelled it, while the direction of a move said next to nothing about the next one. Risk can be read from the recent past much better than returns can.

For a professional the practical reading is that volatility forecasts are most useful a short time ahead, and that a simple one does most of the work. Further ahead the forecast depends on the long-run level a model returns to, and a level fitted over 98 years carries the 1930s into every forecast. A volatility target kept the yearly risk much steadier, which makes it a good tool for keeping to a risk budget, the amount of risk a portfolio is allowed to take. Its extra return depended on borrowing and on the period.

The limit that no clustering model removes is the first shock after a calm stretch, such as October 1987: a risk model that scales with recent volatility is at its least prepared then.

### Data and method

**Source:** daily closing prices of the S&P 500 (S&P Dow Jones Indices) from December 1927 to December 2025 via Yahoo Finance, and of ten other stock market indices from January 2000 to December 2025: FTSE 100, DAX, CAC 40, Nikkei 225, Hang Seng, S&P/ASX 200, S&P/TSX Composite, Bovespa, KOSPI and BSE Sensex. For the portfolio test, Kenneth French's [Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, Fama/French 3 Factors (daily), July 1926 to December 2025.

**How the series is built:** the indices are price indices without dividends. The French market return is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, dividends included, and the bill rate is the one-month Treasury bill return.

**What I did to it:** daily returns are the change in the close, and each index is read on its own, so the holidays of one market are not filled in with flat days from another. Volatility is the root of the average squared daily return, times the root of 252 (a mean of zero, as in the GARCH model). The GARCH(1,1) has a mean of zero and normal shocks and is fitted by maximum likelihood. In the forecast test the model is refitted at every year end from 1937 to 2024, on all returns since January 1928 or, in the sensitivity check, on the past ten years, and its forecast over a horizon is the average of its variance path. The volatility target sets its weight at each month end from the month just ended. The S&P 500 data has 24,616 trading days.

**Limits:** the S&P 500 had about 90 stocks before March 1957 and the early index data is less precise. The share explained is a squared correlation, so it rewards a forecast that moves with volatility even when its level is off, which is why the text gives the average forecast a year ahead next to it. The volatility target uses no trading costs, and borrowing at the bill rate is cheaper than most investors can borrow.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices, fits the GARCH models and reads Kenneth French's factors ([GARCH docs](/projects/financetoolkit/docs/risk/garch-volatility-model)). The Python button on each chart shows the code and the MCP button a question that returns the same kind of data. The largest spikes in volatility above are those of [the 1929 crash](/articles/stock-market-crash-1929), [Black Monday in 1987](/articles/black-monday-1987) and [the Covid crash of 2020](/articles/covid-stock-market-crash-2020).

**Further reading:** Benoit Mandelbrot, [The Variation of Certain Speculative Prices](https://doi.org/10.1086/294632){:target="_blank"} (Journal of Business, 1963). Christopher Lamoureux and William Lastrapes, [Persistence in Variance, Structural Change, and the GARCH Model](https://doi.org/10.1080/07350015.1990.10509794){:target="_blank"} (Journal of Business and Economic Statistics, 1990). Scott Cederburg, Michael O'Doherty, Feifei Wang and Xuemin Yan, [On the Performance of Volatility-Managed Portfolios](https://doi.org/10.1016/j.jfineco.2020.04.015){:target="_blank"} (Journal of Financial Economics, 2020).

{% include ft-charts-script.html %}

---
title: "Equal Weight vs Cap Weight: When the Average Stock Won"
seo_title: "Equal Weight vs Market Cap Weight Tested Since 1926"
date: 2028-10-12 15:00:00 +0200
last_modified_at: 2028-10-12
permalink: /articles/equal-weight-vs-cap-weight
excerpt: "From 1926 to 2025, large US stocks held at equal weights earned about 13.8% a year, against 10.3% for the cap-weighted market. Most of the lead came from smaller and cheaper companies, and the equal-weight S&P 500 fund ended a little behind its cap-weighted rival from 2003."
description: "Equal weight vs market cap weight tested on US stocks from 1926 to 2025 and the RSP and SPY funds since 2003: where the lead came from, and when it disappeared."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "An index fund weights each company by its market value, so a few giants decide most of the return. Giving every company the same weight is the simplest alternative, and the record shows what it buys."
key_points:
  - "From 1926 to 2025, large US stocks held at equal weights returned about 13.8% a year, against 10.3% for the cap-weighted market, with about a fifth more volatility."
  - "From 1963, close to nine tenths of the lead is explained by more weight in smaller and cheaper companies and a little more market risk. The rest is small enough to be chance."
  - "The equal-weight S&P 500 fund returned 10.8% a year from mid-2003 to 2025, against 11.1% for the cap-weighted fund. It led until 2013 and trailed by about 3 points a year after that."
cover:
  image: /assets/images/articles/equal-weight-vs-cap-weight/cover.jpg
  alt: "A nineteenth-century painting of the giant Gulliver lying tied down on a grassy shore while a crowd of tiny people in colourful robes and turbans gathers around his legs and climbs over his coat."
  credit: "Gulliver and the Lilliputians, Jehan Georges Vibert, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Jehan-Georges_Vibert_-_Gulliver_and_the_Liliputans.jpg"
  position: "50% 55%"
  creator: "Jehan Georges Vibert"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2023 the fund that holds every S&P 500 company at the same weight, RSP, returned about 12 percentage points less than SPY, the fund that holds them at their market value. In 2024 it fell behind by about 12 points again. Those were the two worst years for equal weight against cap weight since the fund started in 2003.

Does giving every company the same weight beat weighting by market value? Over a century of US data it earned more: large US stocks held at equal weights returned about 13.8% a year from 1926 to 2025, against 10.3% for the cap-weighted market. Most of that lead came from holding more of the smaller and cheaper companies, with more risk, and from 2003, when equal weight became a fund, it almost disappeared. The choice matters because every index fund makes it, and a cap-weighted index puts most of the money in its largest companies. I use Kenneth French's portfolios of US stocks from 1926 to 2025 and the prices of the two funds from 2003. The test compares two ways of weighting the same kind of stocks. It does not question that the cap-weighted market is the portfolio all investors can hold together, or that more return comes with more risk.

## Cap Weight Is the Market, Equal Weight Is a Tilt

The case for cap weighting comes from William Sharpe's capital asset pricing model of 1964. If investors hold the same views, the portfolio they hold together is the market itself, with each company at its market value.[^sharpe] Such a portfolio needs no trading when prices move, because the weights move with them, and it is the cheapest to run. Every investor can hold it at the same time, which is not true of any other mix.

Equal weighting, also called the 1/N rule, ignores market values. The smallest company in the index counts as much as the largest, and to keep it that way the portfolio sells what has risen and buys what has fallen at every rebalance. Victor DeMiguel, Lorenzo Garlappi and Raman Uppal found that this naive rule was hard to beat out of sample for portfolios built on estimated returns and risks.[^demiguel] Yuliya Plyakha, Raman Uppal and Grigory Vilkov found that the equal-weighted portfolio of the major US indices earned more than the value-weighted one over four decades, "even though the equal-weighted portfolio has greater portfolio risk".[^puv] Seen through the capital asset pricing model, any extra return should come with extra risk.

The longest test available uses Kenneth French's large US stocks, the companies above the median size on the New York Stock Exchange, each held at equal weights, against the cap-weighted market of all US stocks:

{% capture code_century %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None)

# French's six portfolios formed on size and book-to-market, with equal weights, and his market return
equal = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_book_to_market_6", weighting="equal", period="monthly")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"], period="monthly")

# large stocks: the average of the three big portfolios (growth, neutral and value)
returns = pd.DataFrame({
    "Equal-weighted large stocks": equal[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1),
    "Cap-weighted market": factors["Mkt-RF"] + factors["RF"],
}).loc["1926-07":"2025-12"]

growth = (1 + returns).cumprod()
per_year = growth.iloc[-1] ** (12 / len(returns)) - 1
volatility = returns.std() * 12 ** 0.5
print(per_year.round(4), volatility.round(4))
```
{% endcapture %}
{% include ft-chart.html id="eqw-century" src="/assets/data/article-charts.json" label="Growth of 1 dollar in equal-weighted large US stocks and the cap-weighted market, 1926 to 2025" code=code_century mcp="Using Kenneth French's data library, what were the yearly equal-weighted returns of the six portfolios formed on size and book-to-market, and the yearly market return (Mkt-RF plus RF), from 1926 to 2025?" %}

**A dollar in equal-weighted large stocks in 1926 grew to about $374,000 by 2025, against about $17,500 in the cap-weighted market.** That is the difference between 13.8% and 10.3% a year, compounded over almost a century. Equal weight also swung about a fifth more than the market, with a volatility of 22.5% a year against 18.4%, although its return per unit of risk was still a little higher. That is in line with what Plyakha, Uppal and Vilkov found for the four decades they tested.

## The Lead Came and Went in Long Stretches

A century-long average hides long periods in which equal weight trailed. One way to see them is the gap between the two over every rolling ten-year window:

{% capture code_waves %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None)

equal = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_book_to_market_6", weighting="equal", period="monthly")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")

returns = pd.DataFrame({
    "Equal": equal[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1),
    "Market": factors["Mkt-RF"] + factors["RF"],
}).loc["1926-07":"2025-12"]
growth = (1 + returns).cumprod()

# compounded return per year over each ten-year window, and over each calendar year
ten_years = (growth / growth.shift(120)) ** 0.1 - 1
lead_ten_years = (ten_years["Equal"] - ten_years["Market"]).dropna()
returns.index = returns.index.astype(str)
calendar = (1 + returns).groupby(returns.index.str[:4]).prod() - 1
lead_each_year = (calendar["Equal"] - calendar["Market"]).loc["1927":]
print(lead_ten_years.gt(0).mean(), lead_ten_years.idxmin(), lead_ten_years.min())
```
{% endcapture %}
{% include ft-chart.html id="eqw-waves" src="/assets/data/article-charts.json" label="Return of equal-weighted large US stocks minus the cap-weighted market, over rolling ten-year windows and each year, 1927 to 2025" code=code_waves mcp="Using Kenneth French's data library, what were the monthly equal-weighted returns of the six portfolios formed on size and book-to-market and the monthly market return (Mkt-RF plus RF) from 1926 to 2025, and how much more per year did the average of the three big portfolios return than the market over each ten-year window?" %}

**Equal weight was ahead in about nine of every ten ten-year windows, and in the ten years to mid-2024 it trailed by almost 3 points a year, the worst stretch in the record.** The largest lead came in the 1930s, when the companies that had fallen furthest in the Depression recovered the most. In 1933, the year the banking crisis ended and the dollar was taken off gold, equal weight was ahead by more than 80 points. The lead returned after the dot-com bubble burst in 2000, and again in the rebound of 2009.

The weak stretches had something in common: a few of the largest companies pulled away from the rest. In the late 1990s that was the technology boom, and from the middle of the 2010s it was a handful of very large technology companies. Equal weight gives such companies the same weight as any other, so it misses most of their rise.

## Most of the Lead Was Smaller and Cheaper Companies

Holding every company at the same weight means holding more of the smaller ones and less of the largest. The smaller companies of an index also tend to be the cheaper ones, priced low against their book value, because the largest are usually the most expensive. Eugene Fama and Kenneth French measure both: their size factor is the return of small companies minus large ones, and their value factor that of cheap companies minus expensive ones. From 1963, the start of the data Fama and French used when they introduced these factors, the lead of equal weight can be split into those parts:

{% capture code_tilts %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1963-07-01", end_date="2025-12-31", benchmark_ticker=None)

equal = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_book_to_market_6", weighting="equal", period="monthly")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"], period="monthly")

data = factors.loc["1963-07":"2025-12"].copy()
data["Lead"] = equal[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1) - (data["Mkt-RF"] + data["RF"])
data = data.dropna()

# the lead regressed on market risk, size and value; each part is its beta times the factor's average return
fit = sm.OLS(data["Lead"], sm.add_constant(data[["Mkt-RF", "SMB", "HML"]])).fit(cov_type="HAC", cov_kwds={"maxlags": 6})
parts = {name: fit.params[name] * data[name].mean() * 12 for name in ["Mkt-RF", "SMB", "HML"]}
parts["Not explained"] = fit.params["const"] * 12
print({name: round(value, 4) for name, value in parts.items()}, round(data["Lead"].mean() * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="eqw-tilts" src="/assets/data/article-charts.json" label="Where the lead of equal-weighted large US stocks over the cap-weighted market came from, 1963 to 2025" code=code_tilts mcp="Using Kenneth French's data library from July 1963 to December 2025, regress the monthly equal-weighted return of the average of the three big size and book-to-market portfolios minus the market return on the Fama-French market, SMB and HML factors. What are the betas and the alpha?" %}

**Of the lead of about 2.3 points a year, about 1 point came from cheaper companies, about half a point from smaller ones and about half a point from a little more market risk. What was left, about 0.3 points, could simply be chance.** Equal weight earned more because it held more of the kinds of companies that have earned more over the long run, and those come with their own risks. Small and cheap companies tend to fall harder in recessions, and the value premium has had long dry spells of its own, as in [the long drought of value from 2006 to 2020](/articles/value-premium-drawdown).

This is what the textbook would predict. The higher return came with more exposure to known risks, and once those are counted, weighting the companies equally added little of its own in these data.

## The Fund Ended a Little Behind the Cap-Weighted Index

S&P launched its equal-weight version of the S&P 500 in January 2003, and RSP started following it that spring. It holds the same 500 companies as the S&P 500 at equal weights and rebalances every quarter. Against SPY, the oldest fund that follows the ordinary S&P 500, it ran ahead for ten years and then fell behind:

{% capture code_fund %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["RSP", "SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-05-01", end_date="2025-12-31", benchmark_ticker=None)

# adjusted closes include dividends and are after each fund's costs
prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = prices.index.to_timestamp()
monthly = prices.resample("ME").last().pct_change().loc["2003-06":"2025-12"]

growth = (1 + monthly).cumprod()
per_year = growth.iloc[-1] ** (12 / len(monthly)) - 1
calendar = (1 + monthly).groupby(monthly.index.year).prod() - 1
lead_each_year = (calendar["RSP"] - calendar["SPY"]).loc[2004:]
print(per_year.round(4), (monthly.std() * 12 ** 0.5).round(4))
```
{% endcapture %}
{% include ft-chart.html id="eqw-fund" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the equal-weight S&P 500 fund RSP and the cap-weighted fund SPY, 2003 to 2025" code=code_fund mcp="What was the total return of RSP and SPY each calendar year from 2004 to 2025, and their cumulative return from the end of May 2003 to the end of December 2025?" %}

**From mid-2003 to the end of 2025 the equal-weight fund returned 10.8% a year and the cap-weighted fund 11.1%.** Up to 2013 equal weight was ahead, helped by the recovery after the dot-com bust and by the rebound of 2009, when it beat SPY by about 18 points. From 2014 it trailed by about 3 points a year, as the largest technology companies grew to a far larger share of the index.

The extra risk showed up in the falls. In the financial crisis of 2008 and in the Covid crash of early 2020, the equal-weight fund lost more. In 2022, when rising interest rates hit the largest technology companies hardest, it lost less. Over the whole period it swung about a seventh more than SPY.

## Where It Misleads: Survivors and One Good Era

**A backtest built only from companies with surviving price data overstates equal weight by about a point a year.** I rebuilt the equal-weight S&P 500 from its members at every month-end since 1990. But the price data I used covers only about a third of the companies that were in the index in 1990, mostly the ones that lasted. From 1990 to 2006 the rebuild returned 15.7% a year, against 14.5% for French's equal-weighted large stocks, which keep every company that ever traded. A quick test on a database of survivors will flatter any rule that holds many small companies.

The lead also depends heavily on when it is measured:

{% capture code_trap %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["RSP", "SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None)

equal = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_book_to_market_6", weighting="equal", period="monthly")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
returns = pd.DataFrame({
    "Equal": equal[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1),
    "Market": factors["Mkt-RF"] + factors["RF"],
}).loc["1926-07":"2025-12"]
returns.index = returns.index.astype(str)


def per_year(frame):
    return (1 + frame).prod() ** (12 / len(frame)) - 1


def lead(frame):
    result = per_year(frame)
    return round(result.iloc[0] - result.iloc[1], 4)


prices = toolkit.get_historical_data(period="daily")["Adj Close"][["RSP", "SPY"]]
prices.index = prices.index.to_timestamp()
funds = prices.resample("ME").last().pct_change().loc["2003-06":"2025-12"]

print({
    "1926 to 2002": lead(returns.loc[:"2002-12"]),
    "2003 to 2025": lead(returns.loc["2003-01":]),
    "1926 to 2025 without 1933": lead(returns[~returns.index.str.startswith("1933")]),
    "Fund, 2003 to 2025": lead(funds),
})
```
{% endcapture %}
{% include ft-chart.html id="eqw-trap" src="/assets/data/article-charts.json" label="Lead of equal weight over the cap-weighted market by period, without 1933, and for the fund after costs" code=code_trap mcp="Using Kenneth French's data library, how much more per year did the average of the three big equal-weighted size and book-to-market portfolios return than the market (Mkt-RF plus RF) from 1926 to 2002 and from 2003 to 2025? And what were the yearly returns of RSP and SPY from 2003 to 2025?" %}

Before 2003, equal-weighted large stocks were ahead of the market by about 4 points a year. From 2003, the year equal weight became something an investor could buy in one fund, the lead was below 1 point, and the fund itself, after its costs, was about a quarter of a point behind. The data can't say whether money flowing into the idea used up its advantage or whether two decades of rising large technology companies were simply a bad era for it. Twenty-three years are too short to tell those apart.

One year does not carry the long record. Without 1933, equal weight was ahead by about 3 points a year over the century.

## What This Means for an Index Choice

The cap-weighted index is the market: the one portfolio every investor can hold at once, with no trading needed as prices move. Equal weight is a tilt away from it, towards smaller and cheaper companies, rebalanced against the trend. Over the US record since 1926 that tilt earned about 3.5 points a year more than the market, with more volatility, and almost all of it is explained by the size and value premiums and a little more market risk.

For a professional, an equal-weight fund is best judged as a factor tilt. Its lead over a cap-weighted benchmark mostly says how small and cheap companies did against the largest, and it can be negative for a decade, as it was in the ten years to mid-2024. The fair comparison is with a benchmark that has the same size and value exposure. Any backtest of the rule needs the full membership of the index, including the companies that later disappeared, or it adds about a point a year that never existed.

[^sharpe]: [William F. Sharpe, Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk, Journal of Finance, 1964](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x){:target="_blank"}
[^demiguel]: [Victor DeMiguel, Lorenzo Garlappi and Raman Uppal, Optimal Versus Naive Diversification: How Inefficient is the 1/N Portfolio Strategy?, Review of Financial Studies, 2009](https://doi.org/10.1093/rfs/hhm075){:target="_blank"}
[^puv]: [Yuliya Plyakha, Raman Uppal and Grigory Vilkov, Why Does an Equal-Weighted Portfolio Outperform Value- and Price-Weighted Portfolios?, working paper, 2012](https://doi.org/10.2139/ssrn.1787045){:target="_blank"}

### Data and method

**Source:** Kenneth French's [Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the six portfolios formed on size and book-to-market with equal weights, and the Fama-French market, size (SMB) and value (HML) factors with the Treasury bill rate, monthly, July 1926 to December 2025. Daily adjusted prices of RSP (Invesco S&P 500 Equal Weight ETF) and SPY (SPDR S&P 500 ETF Trust) via FinancialModelingPrep, May 2003 to December 2025. The members of the S&P 500 at every month-end from December 1989 and their daily adjusted prices via FinancialModelingPrep.

**How the series is built:** French sorts all NYSE, AMEX and NASDAQ stocks every June by size at the NYSE median and by book-to-market at the 30th and 70th NYSE percentiles. The big portfolios hold the companies above the median size. The market return is the cap-weighted return of all those stocks. The S&P 500 Equal Weight Index rebalances every quarter. Adjusted closes include dividends, and fund prices are after fund costs.

**What I did to it:** equal-weighted large stocks are the simple average of the three big portfolios (growth, neutral and value), each with equal weights; the market is Mkt-RF plus RF. Returns per year are compounded from monthly returns. The ten-year gap is the compounded return per year of each over ten years, monthly from June 1936. The split of the lead is a regression of the monthly gap on the market, SMB and HML factors from July 1963, with Newey-West standard errors over six lags; each part is a beta times the factor's average monthly return, times 12. The fund series starts in June 2003, RSP's first full month. The rebuilt equal-weight S&P 500 holds every member of the month before that has prices, equally weighted and rebalanced monthly, with the price errors of single listings removed.

**Limits:** French's big portfolios include mid-sized companies that are not in the S&P 500, and averaging the three gives growth, neutral and value a third each, which is not quite an equal weight of all large stocks. The yearly lead of these portfolios over the market moved with that of RSP over SPY (a correlation of 0.97 from 2004 to 2025), but ran about a point a year higher, before costs. No taxes. The 23 years of the funds are one era, too short to separate a change in the idea from a change in the market.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's portfolios and factors directly ([Performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Yuliya Plyakha, Raman Uppal and Grigory Vilkov, [Why Does an Equal-Weighted Portfolio Outperform Value- and Price-Weighted Portfolios?](https://doi.org/10.2139/ssrn.1787045){:target="_blank"} (working paper, 2012), on equal weighting of US index members over four decades. Victor DeMiguel, Lorenzo Garlappi and Raman Uppal, [Optimal Versus Naive Diversification](https://doi.org/10.1093/rfs/hhm075){:target="_blank"} (Review of Financial Studies, 2009). [The small-cap effect](/articles/small-cap-effect), on the size premium behind much of the lead.

{% include ft-charts-script.html %}

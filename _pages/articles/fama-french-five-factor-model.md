---
title: "Fama-French Five-Factor Model: How Much Does It Explain?"
seo_title: "Fama-French Five-Factor Model Tested on US Data Since 1963"
date: 2034-08-22 15:00:00 +0200
last_modified_at: 2034-08-22
permalink: /articles/fama-french-five-factor-model
excerpt: "Five factors explain a little over 60% of the monthly moves of a typical US industry, against about 55% for the market alone. They made value redundant in the US, but left momentum unexplained and did not price industries better."
description: "How much does the Fama-French five-factor model explain? Since 1963 it explains about 63% of a US industry's monthly moves, misses momentum and made value redundant."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The five-factor model is the yardstick for telling a fund's skill from its exposures. I tested what it explains, and what it leaves out, on six decades of US data."
key_points:
  - "For the typical US industry the market alone explains about 55% of the monthly ups and downs, and the five factors about 63%. The market does most of the work."
  - "In US data value added nothing once profitability and investment were in the model: until 2013 it earned about 4.6% a year, and almost none of that was left over. Outside the US value kept about 4.5% a year of its own."
  - "Momentum earned about 6.7% a year since 1963 and the five factors explain none of it, so a fund that buys recent winners shows an alpha against the model without any skill."
cover:
  image: /assets/images/articles/fama-french-five-factor-model/cover.jpg
  alt: "A glass prism on a dark surface with a beam of white light entering it and a band of rainbow colours fanning out from it towards the bottom right."
  credit: "Prism flat rainbow, Kelvinsong, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Prism_flat_rainbow_(cropped).jpg"
  position: "50% 55%"
  creator: "Kelvinsong"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

One dollar held in the US value factor from July 1963, the return of cheap shares over expensive ones, had grown to about eight dollars by the end of 2013. In 2015 Eugene Fama and Kenneth French showed that almost nothing of that was left once two new factors, for profitability and investment, were in their model, and they called value redundant.

So how much do five factors explain? Of the ups and downs of a diversified portfolio, most of it, but mainly through the market: for the typical US industry the market alone explains a little over half of the monthly moves, and all five factors together less than two thirds. Of the differences in average return they explain less than the name suggests. They leave momentum out entirely, they did no better than the market alone on US industries, and value was redundant only in the United States. That matters because the model is the standard yardstick for whether a fund's return comes from skill or from its exposures. The factors describe returns in the same month and don't forecast them. I use Kenneth French's US factors and 49 industry portfolios from July 1963 to December 2025, his factors for developed markets outside the US from 1990, and daily returns of the 30 Dow Jones stocks from 2016.

## The Market Explains Most of the Moves

The model grew in steps. The CAPM explains a share's return with the market alone. In [Common Risk Factors in the Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X(93)90023-5){:target="_blank"} (1993) Fama and French added size and value, and in [A Five-Factor Asset Pricing Model](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"} (2015) profitability and investment: the return of profitable companies over weak ones, and of companies that invest little over those that expand fast. How much a model explains is measured by the R squared, the share of a portfolio's monthly ups and downs that the factors account for, from 0% to 100%.

In every ten years since the 1960s, the market did most of the work for the typical industry:

{% capture code_r2 %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1963-07-01", end_date="2025-12-31", benchmark_ticker=None)

# the five Fama/French factors and Kenneth French's 49 US industries, compounded to months
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RMW", "CMA", "RF"], period="monthly")
industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")
excess = industries.sub(factors["RF"], axis=0)

models = {"Market alone": ["Mkt-RF"], "Three factors": ["Mkt-RF", "SMB", "HML"], "Five factors": ["Mkt-RF", "SMB", "HML", "RMW", "CMA"]}


def r_squared(y, x):
    data = pd.concat([y, x], axis=1).dropna()
    return sm.OLS(data.iloc[:, 0], sm.add_constant(data.iloc[:, 1:])).fit().rsquared


# the share of each industry's monthly moves explained, July 1963 to December 2025
by_industry = pd.DataFrame({name: {c: r_squared(excess[c], factors[cols]) for c in excess.columns} for name, cols in models.items()})

# the median industry over every ten years (120 months), industries with a full window only
rolling = pd.DataFrame({
    name: {
        excess.index[end]: pd.Series({
            c: r_squared(excess[c].iloc[end - 119 : end + 1], factors[cols].iloc[end - 119 : end + 1])
            for c in excess.columns if excess[c].iloc[end - 119 : end + 1].notna().all()
        }).median()
        for end in range(119, len(excess))
    }
    for name, cols in models.items()
})
print(by_industry.median().round(3))
print(rolling.iloc[[0, -1]].round(3))
```
{% endcapture %}
{% include ft-chart.html id="ff5-r2" src="/assets/data/article-charts.json" label="Median share of the monthly moves of 49 US industries explained by the market alone, three factors and five factors" code=code_r2 mcp="Using Kenneth French's 49 US industry portfolios (value-weighted, monthly) and the Fama-French five factors from July 1963 to December 2025, what share of each industry's monthly excess return (R squared) do the market factor alone, the three-factor model and the five-factor model explain?" %}

**For the typical US industry the market alone explained about 55% of the monthly moves, and five factors about 63%.** In most decades the four extra factors added 5 to 10 percentage points. Only in the ten-year spans that took in the dot-com bubble and its bust around 2000, when cheap and expensive shares went very different ways, did they add about 20. Industries do differ: business services moved almost entirely with the factors, while precious metals, whose shares follow the price of gold, hardly moved with them at all.

This is in line with the textbook, in which the market is the one risk all shares have in common. The rest of an industry's moves, a third or more, comes from news about that industry alone.

## Value Earned Nothing the Other Four Did Not

The most quoted line of the 2015 paper is about value. With profitability and investment in the model, Fama and French wrote, "the value factor of the FF three-factor model becomes redundant for describing average returns in the sample we examine", which was US data up to 2013. Cheap shares are often those of companies that invest little, so the investment factor holds many of the same shares, as [the investment factor](/articles/investment-factor-cma) shows.

Once what the other four factors account for is taken out, almost nothing is left of value's return, before the paper's data ended and after it:

{% capture code_value %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1963-07-01", end_date="2025-12-31", benchmark_ticker=None)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RMW", "CMA"], period="monthly")
others = ["Mkt-RF", "SMB", "RMW", "CMA"]

# value's exposure to the other four factors, estimated on the paper's years and kept fixed after them
fit = sm.OLS(factors["HML"].loc[:"2013-12"], sm.add_constant(factors[others].loc[:"2013-12"])).fit()
left_unexplained = factors["HML"] - factors[others] @ fit.params.drop("const")

value_of_one_dollar = (1 + factors["HML"]).cumprod()
left_of_one_dollar = (1 + left_unexplained).cumprod()
print("To 2013, a year:", round(factors["HML"].loc[:"2013-12"].mean() * 12, 4), round(left_unexplained.loc[:"2013-12"].mean() * 12, 4))
print("From 2014, a year:", round(factors["HML"].loc["2014-01":].mean() * 12, 4), round(left_unexplained.loc["2014-01":].mean() * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="ff5-value" src="/assets/data/article-charts.json" label="Value of one dollar in the US value factor and in the part of it the other four Fama-French factors leave unexplained, July 1963 to December 2025" code=code_value mcp="Using the monthly Fama-French five factors for the United States, regress HML on Mkt-RF, SMB, RMW and CMA over July 1963 to December 2013. What were the average yearly returns of HML and of HML minus its fitted exposure to the other four factors to December 2013, and from January 2014 to December 2025 with the same exposures?" %}

**Until 2013 value earned about 4.6% a year, and the part the other four factors did not account for was close to zero.** The years after the paper are a fair test, since the exposures were fixed on the earlier data. From 2014 value lost about 1.3% a year, and again the other four factors accounted for almost all of it.

Redundant says something about the model. Cheap US shares did earn more than expensive ones over the whole period, as [the value premium](/articles/value-premium-drawdown) shows, and the point of the word is that a portfolio of the market, small shares, profitable companies and cautious investors already earned the same thing.

## Momentum Is Left Out Entirely

Momentum is the pattern that Narasimhan Jegadeesh and Sheridan Titman described in [Returns to Buying Winners and Selling Losers](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x){:target="_blank"} (1993): shares that rose most over the past year kept rising for a while, and those that fell most kept falling. Mark Carhart added it as a fourth factor in 1997, and Fama and French left it out of their five.

Momentum's return is not explained at all, and with its exposures taken out it looks even better:

{% capture code_momentum %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1963-07-01", end_date="2025-12-31", benchmark_ticker=None)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RMW", "CMA"], period="monthly")
five = ["Mkt-RF", "SMB", "HML", "RMW", "CMA"]

# winners minus losers from Kenneth French's six portfolios on size and prior (2-12 month) return
momentum = toolkit.performance.get_fama_and_french_portfolios("size_momentum_6", period="monthly", long_short=True)["WML"]

fit = sm.OLS(momentum.loc[:"2013-12"], sm.add_constant(factors[five].loc[:"2013-12"])).fit()
left_unexplained = momentum - factors[five] @ fit.params.drop("const")

full = sm.OLS(momentum, sm.add_constant(factors[five])).fit()
print("A year:", round(momentum.mean() * 12, 4), "alpha:", round(full.params["const"] * 12, 4), "R squared:", round(full.rsquared, 3))
print("One dollar:", round((1 + momentum).prod(), 1), "left unexplained:", round((1 + left_unexplained).prod(), 1))
```
{% endcapture %}
{% include ft-chart.html id="ff5-momentum" src="/assets/data/article-charts.json" label="Value of one dollar in the US momentum factor and in the part of it the five Fama-French factors leave unexplained, July 1963 to December 2025" code=code_momentum mcp="Using Kenneth French's six US portfolios formed on size and prior return (monthly, with the long-short WML) and the Fama-French five factors, what was the average yearly return of WML from July 1963 to December 2025, its alpha against the five factors and the share of its monthly moves (R squared) they explain?" %}

**Momentum earned about 6.7% a year since 1963, and the five factors explain about a tenth of its monthly moves and none of its return.** Winners lean towards expensive shares and move a little less than the market, so the model expects them to do worse than average, which makes the unexplained part grow even faster than momentum itself.

The ride was far from smooth. When beaten-down shares rebounded in the spring and summer of 2009, after the financial crisis, momentum lost more than half its value in seven months, as [the momentum crash of 2009](/articles/momentum-crash-2009) shows. From 2014 it earned only about 2.3% a year, little enough to be chance. For anyone who judges a fund it is the gap that matters: a fund that buys recent winners shows an alpha against the five factors without any skill.

## For Industries, More Factors Did Not Help

A model's real test is the average return it leaves unexplained, called the alpha. If the model is right, the alphas are close to zero. Industries are a fair test, because the factors are not built from them.

Industry by industry, the five factors left larger gaps than the market alone:

{% capture code_industries %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1963-07-01", end_date="2025-12-31", benchmark_ticker=None)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RMW", "CMA", "RF"], period="monthly")
industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")
excess = industries.sub(factors["RF"], axis=0)

models = {"Market alone": ["Mkt-RF"], "Five factors": ["Mkt-RF", "SMB", "HML", "RMW", "CMA"]}


def alpha(y, x):
    data = pd.concat([y, x], axis=1).dropna()
    return sm.OLS(data.iloc[:, 0], sm.add_constant(data.iloc[:, 1:])).fit().params["const"] * 12


for start in ["1963-07", "2014-01"]:
    alphas = pd.DataFrame({name: {c: alpha(excess[c].loc[start:], factors[cols].loc[start:]) for c in excess.columns} for name, cols in models.items()})
    print("From", start, "average miss a year:", alphas.abs().mean().round(4).to_dict())
    print(alphas.sort_values("Five factors", ascending=False).round(4))
```
{% endcapture %}
{% include ft-chart.html id="ff5-industries" src="/assets/data/article-charts.json" label="Alpha of 49 US industries against the five Fama-French factors and against the market alone, July 1963 to December 2025" code=code_industries mcp="Using Kenneth French's 49 US industry portfolios (value-weighted, monthly) and the Fama-French five factors, what was the yearly alpha of each industry against the market factor alone and against all five factors from July 1963 to December 2025, and from January 2014 to December 2025?" %}

**Since 1963 the five factors missed the average return of a typical industry by about 2.7 percentage points a year, against 1.7 for the market alone.** That is a lot, because industries earned much the same on average: the typical one was only about 1.4 points a year away from the average of all of them. With five factors about a third of the industries had a gap too large to be chance, with the market alone hardly any.

My reading is that industries change their character over six decades. Software, banks and oil companies moved between cheap and expensive, cautious and fast-growing, so one fixed set of exposures predicts returns they did not earn. The data shows the gaps, not their cause. From 2014 the order turned around, with the market alone missing by more, and in those years neither model left gaps that could not be chance.

## A Close Fit Can Come From How It Is Built

The first trap is a fit that is close by construction. The five factors explain about 98% of the daily moves of the Russell 2000 ETF and of the Russell growth ETF, because the size and value factors are built from the same kind of slices of the market. For Fama and French's own portfolios sorted on size and value it is the same, about 97% of monthly moves. A fit like that only says the fund holds the same slices of the market. It says nothing about why those slices earn what they earn.

The second trap is to carry that fit over to a single share. On daily returns the factors explained much less of the stocks of the Dow Jones Industrial Average:

{% capture code_shares %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

dow = ["AAPL", "AMGN", "AMZN", "AXP", "BA", "CAT", "CRM", "CSCO", "CVX", "DIS", "GS", "HD", "HON", "IBM", "JNJ",
       "JPM", "KO", "MCD", "MMM", "MRK", "MSFT", "NKE", "NVDA", "PG", "SHW", "TRV", "UNH", "V", "VZ", "WMT"]

toolkit = Toolkit(dow + ["IWM", "IWD", "IWF"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)

# the regression of daily excess returns on the five factors, and on the market alone, over the whole period
five = toolkit.performance.get_fama_and_french_model(period="all")
market = toolkit.performance.get_fama_and_french_model(period="all", factors_to_calculate=["Mkt-RF"])

fit = pd.DataFrame({
    "Market alone": market.xs("R Squared", axis=1, level=1).iloc[0],
    "Five factors": five.xs("R Squared", axis=1, level=1).iloc[0],
}).sort_values("Five factors", ascending=False)
print(fit.round(3))
print(fit.loc[dow].median().round(3))
```
{% endcapture %}
{% include ft-chart.html id="ff5-shares" src="/assets/data/article-charts.json" label="Share of the daily moves of the 30 Dow Jones stocks and three Russell style ETFs explained by the five Fama-French factors, 2016 to 2025" code=code_shares mcp="For the 30 Dow Jones Industrial Average stocks and the ETFs IWM, IWD and IWF, what share of the daily excess return (R squared) did the Fama-French five-factor model explain from January 2016 to December 2025, and the market factor alone?" %}

**For the typical Dow Jones stock the five factors explained less than half of the daily moves, about 44%, from about a fifth for Verizon to three quarters for JPMorgan.** The rest is news about the company itself, which is why holding many shares lowers risk.

The third trap is to take the US result abroad, and this is the sensitivity check. In Kenneth French's factors for developed markets outside the US, value earned about 4.8% a year from 1990 to 2025, and about 4.5% of that was left after the other four factors, too much to be chance. It held after 2014 as well. So the redundancy of value is a result for US data.

## What This Means for Reading a Fund's Return

The textbook view holds up. The market is the main driver of a diversified portfolio, and the extra factors describe its tilts towards small, cheap, profitable or cautious companies, which is useful when you want to know what a fund really holds. What the five factors do less well is explain average returns: they leave momentum out, they did not price US industries better than the market alone did, and value was redundant only in the US.

For a performance review I would therefore treat an alpha against five factors as a first step that needs checking. Add momentum before calling anything skill, treat a near-perfect fit of a style fund as built in, and don't expect five factors to give a better cost of equity for an industry than [the CAPM](/articles/capm-beta-test) does, even though the CAPM has well-known gaps of its own. The test to watch for any factor is the part of its return the others leave unexplained, after the data its paper was written on.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily Fama/French five factors (2x3) for the United States and for developed markets outside the US, the daily [49 industry portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_49_ind_port.html){:target="_blank"} and the daily six portfolios formed on size and prior return, all value-weighted, July 1963 to December 2025 (developed markets outside the US from July 1990). Daily prices of the 30 Dow Jones stocks and of the ETFs IWM, IWD and IWF via FinancialModelingPrep, January 2016 to December 2025.

**How the series is built:** the factors are long-short returns of US shares sorted every June on size, book-to-market, operating profitability and asset growth. The market factor is the value-weighted return of all US shares minus the one-month Treasury bill rate. Momentum is winners minus losers on the return from 12 to 2 months before, the average of the small and the big portfolios. The 49 industries group every NYSE, AMEX and Nasdaq share by its SIC code.

**What I did to it:** I compounded the daily returns to months and checked the monthly factors against Kenneth French's own monthly file, with which they agree. Every regression is ordinary least squares of a monthly excess return on the factors, and an alpha is its intercept times 12. All three models use the SMB of the five-factor file. The part of value and momentum left unexplained uses exposures estimated on July 1963 to December 2013 and kept fixed afterwards. Healthcare starts in July 1969 and software in July 1965. The joint test of the industry alphas, by Gibbons, Ross and Shanken, uses the 47 industries with data from July 1969. Over the whole period it rejects that all alphas are zero for five factors (p-value below 0.001) but not for the market alone (0.085), and from 2014 it rejects neither. The single stocks and ETFs are regressed on daily returns, so their figures are not comparable with the monthly ones.

**Limits:** one long US sample and a shorter one abroad. The Dow Jones list is the one at the end of 2025, so it only holds companies that were large by then. No costs: the factors are paper portfolios that also sell short.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's factors and portfolios and runs the factor regressions ([Performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Eugene Fama and Kenneth French, [A Five-Factor Asset Pricing Model](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"} (Journal of Financial Economics, 2015). Eugene Fama and Kenneth French, [Dissecting Anomalies with a Five-Factor Model](https://doi.org/10.1093/rfs/hhv043){:target="_blank"} (Review of Financial Studies, 2016). Mark Carhart, [On Persistence in Mutual Fund Performance](https://doi.org/10.1111/j.1540-6261.1997.tb03808.x){:target="_blank"} (Journal of Finance, 1997).

{% include ft-charts-script.html %}

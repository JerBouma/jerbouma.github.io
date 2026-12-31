---
title: "REITs vs Stocks Since 1972: Same Return, Taken in Turns"
seo_title: "REITs vs Stocks: Returns, Correlation and Risk, 1972 to 2025"
date: 2038-02-16 15:00:00 +0100
last_modified_at: 2038-02-16
permalink: /articles/reits-vs-stocks
excerpt: "From 1972 to 2025 US equity REITs earned about what US stocks did. But the lead changed hands every decade or so, and in the crash of 2008 REITs fell further than stocks."
description: "REITs vs stocks, 1972 to 2025: US equity REITs earned about what stocks did and mostly moved with them, took the lead in turns, and fell further in the crash of 2008."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "REITs let anyone own a slice of offices, malls and apartment blocks through the stock market. I wanted to know how different that slice really is from the rest of the stock market."
key_points:
  - "From 1972 to 2025 US equity REITs earned about what US stocks did, but in the financial crisis of 2008 they fell further: about two thirds against half."
  - "Over ten years REITs were ahead about half of the time, so a single decade, good or bad, said little about the next one."
  - "Putting a fifth of the money in REITs made a stock portfolio a little calmer in ordinary months, but it made the fall of 2008 deeper, because REITs and stocks fell together."
cover:
  image: /assets/images/articles/reits-vs-stocks/cover.jpg
  alt: "Black and white photograph of the Flatiron Building in New York seen from above Madison Square, with streetcars, horse carts and people on Fifth Avenue and Broadway, and a large office building with a flag on its roof on the right."
  credit: "Panorama of Madison Square, New York City (Flatiron building), Detroit Publishing Co., about 1910 to 1915, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Panorama_of_Madison_Square,_New_York_City_(Flatiron_building)_c1910-1915.jpg"
  position: "50% 5%"
  creator: "Detroit Publishing Co."
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

A dollar put into US equity REITs in January 1972 had grown to about $257 by December 2025, with the dividends reinvested. The same dollar in US stocks had grown to about $305.

So how different are REITs from the rest of the stock market? Over those 54 years they earned about what stocks did, and most of the time they moved with stocks. The lead changed hands every decade or so, and in the worst crash of the period REITs fell further. This matters for anyone who holds real estate through listed shares, because that slice is usually sold as both a source of return and a way to spread risk. I test both on Nareit's index of US equity REITs and Kenneth French's US stock market returns, from 1972 to 2025. The test covers listed REITs in the United States, not buildings owned directly. Whether [housing earned as much as stocks](/articles/housing-vs-stocks) over 150 years is a question of its own.

## Over 54 Years REITs Earned About What Stocks Did

Congress created REITs in 1960, so that small investors could own large, income-producing buildings the way they owned shares of a company. A REIT owns and rents out property, pays out most of its taxable income as dividends and pays no corporate tax on it. K. C. Chan, Patric Hendershott and Anthony Sanders tested them in 1990, in [Risk and Return on Real Estate: Evidence from Equity REITs](https://ideas.repec.org/a/bla/reesec/v18y1990i4p431-452.html){:target="_blank"}, on 1973 to 1987. They concluded that "real estate, at least as measured by the return performance of equity REITs, is less risky than stocks generally, but does not offer a superior risk-adjusted return".

Over the far longer data the return held up, and REITs ended close to stocks after five decades that went very differently for each:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1972-01-01", end_date="2025-12-31")
reits = economics.get_reit_index_returns(indices="All Equity REITs", period="monthly")

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")

# US stocks: Kenneth French's market return over Treasury bills, plus the bill rate
returns = pd.DataFrame({"Equity REITs": reits["All Equity REITs"], "US stocks": factors["Mkt-RF"] + factors["RF"]})
returns = returns.loc["1972-01":"2025-12"]

growth = (1 + returns).cumprod()
per_year = (1 + returns).prod() ** (12 / len(returns)) - 1
volatility = returns.std() * 12**0.5
fall_from_high = growth / growth.cummax() - 1

# could the gap in the average monthly return simply be chance?
gap = returns["Equity REITs"] - returns["US stocks"]
t_value = gap.mean() / gap.std() * len(gap) ** 0.5
```
{% endcapture %}
{% include ft-chart.html id="rvs-growth" src="/assets/data/article-charts.json" label="Growth of 1 dollar and the fall from the previous high of US equity REITs and US stocks, January 1972 to December 2025" code=code_growth mcp="Using Nareit's FTSE Nareit All Equity REITs index and Kenneth French's US market and risk-free returns, what were the total return per year, the volatility and the largest fall from a high of US equity REITs and US stocks from January 1972 to December 2025?" %}

**Over 54 years REITs returned 10.8% a year and stocks 11.2%, a gap that could simply be chance.** Their ups and downs were a little larger than those of stocks.

The part of Chan, Hendershott and Sanders' result that didn't last was the lower risk. In the bear market of 1973 and 1974, with the oil embargo and rising inflation, REITs fell less than stocks, which fits their finding. The financial crisis of 2008 started in property and in the banks that lent against it, and there REITs lost about two thirds of their value from their high, against half for stocks. They needed until the summer of 2012 to get back to that high.

## The Lead Changed Hands Every Decade or So

A return over 54 years hides how long each side was ahead. Comparing the two over every ten-year span shows long swings in both directions:

{% capture code_gap %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1972-01-01", end_date="2025-12-31")
reits = economics.get_reit_index_returns(indices="All Equity REITs", period="monthly")

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")

returns = pd.DataFrame({"Equity REITs": reits["All Equity REITs"], "US stocks": factors["Mkt-RF"] + factors["RF"]})
returns = returns.loc["1972-01":"2025-12"]

# the return per year over the past ten years, moving one month at a time
ten_years = ((1 + returns).rolling(120).apply(lambda x: x.prod()) ** (1 / 10) - 1).dropna()
lead = ten_years["Equity REITs"] - ten_years["US stocks"]
share_ahead = (lead > 0).mean()
```
{% endcapture %}
{% include ft-chart.html id="rvs-gap" src="/assets/data/article-charts.json" label="Ten-year return per year of US equity REITs minus US stocks, December 1981 to December 2025" code=code_gap mcp="Using Nareit's FTSE Nareit All Equity REITs index and Kenneth French's US market and risk-free returns, what was the total return per year over the past ten years of US equity REITs and of US stocks at the end of every year from 1981 to 2025?" %}

**REITs were ahead in about half of all ten-year spans, and each side had decades in which it was far ahead.** Stocks led by a wide margin in the ten years to March 2000, the peak of the dot-com boom. Ten years later REITs were far ahead, because that decade held the fall of technology shares and the recovery after the financial crisis. From then on stocks led again.

So an investor who judged REITs on one decade, in either direction, would have drawn the wrong conclusion about the next one. The long-run result is what is left after these swings cancel out.

## REITs Moved With Stocks, Less So Around 2000

Correlation measures how closely two returns move together: at 1 they always move up and down together, at 0 they move independently. Over the whole period REITs and stocks had a correlation of about 0.6, so they mostly moved together. Measured over five years at a time, it changed a lot:

{% capture code_corr %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1972-01-01", end_date="2025-12-31")
reits = economics.get_reit_index_returns(indices="All Equity REITs", period="monthly")

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"], period="monthly")
factors = factors.loc["1972-01":"2025-12"]

reits = reits["All Equity REITs"].loc["1972-01":"2025-12"]
stocks = factors["Mkt-RF"] + factors["RF"]

# correlation over the past five years, and in months when stocks fell or rose
correlation = reits.rolling(60).corr(stocks).dropna()
when_stocks_fell = reits[stocks < 0].corr(stocks[stocks < 0])
when_stocks_rose = reits[stocks >= 0].corr(stocks[stocks >= 0])

# exposure of REITs above Treasury bills to the market, size and value factors
model = sm.OLS(reits - factors["RF"], sm.add_constant(factors[["Mkt-RF", "SMB", "HML"]])).fit()
exposures, intervals, r_squared = model.params, model.conf_int(), model.rsquared
```
{% endcapture %}
{% include ft-chart.html id="rvs-corr" src="/assets/data/article-charts.json" label="Five-year correlation of US equity REITs with US stocks and their exposure to the market, size and value factors, 1972 to 2025" code=code_corr mcp="Using Nareit's FTSE Nareit All Equity REITs index and Kenneth French's US factor returns, what was the correlation of the monthly returns of US equity REITs with the US stock market over the past five years at the end of every year from 1976 to 2025, and how much of their monthly return did the market, size and value factors explain from 1972 to 2025?" %}

**REITs moved closely with stocks for most of the period, and went their own way most in the years around 2000.** That dip came after the REIT boom of the early 1990s, when many property companies came to the stock market as REITs. Jim Clayton and Greg MacKinnon found in 2003, in [The Relative Importance of Stock, Bond and Real Estate Factors in Explaining REIT Returns](https://ideas.repec.org/a/kap/jrefec/v27y2003i1p39-60.html){:target="_blank"}, that REITs moved more with real estate after that boom and less with large stocks. My reading is that the dot-com years did the rest, because REITs rose while technology shares fell. Since the financial crisis the two have mostly moved closely together again, so one fixed number for the correlation can be far off for years.

When REITs did move with stocks, they behaved more like small companies and cheap value stocks than like the market as a whole, as James Peterson and Cheng-Ho Hsieh found in [1997](https://ideas.repec.org/a/bla/reesec/v25y1997i2p321-345.html){:target="_blank"}. Together these kinds of stock explain about half of the monthly moves of REITs. The other half is their own, and that is the part that gives a portfolio something it doesn't already have.

## A Fifth in REITs Calmed the Months, Not 2008

Diversification predicts that an asset which moves only partly with the rest lowers the risk of a portfolio. With REITs that held in ordinary months, but not in the worst crash:

{% capture code_mix %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1972-01-01", end_date="2025-12-31")
reits = economics.get_reit_index_returns(indices="All Equity REITs", period="monthly")

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")

returns = pd.DataFrame({"reits": reits["All Equity REITs"], "stocks": factors["Mkt-RF"] + factors["RF"]})
returns = returns.loc["1972-01":"2025-12"]


def worst_fall(r):
    wealth = (1 + r).cumprod()
    return (wealth / wealth.cummax() - 1).min()


# REITs replace part of the stocks, and the mix is restored every month
mixes = pd.DataFrame({f"{s:.0%} REITs": (1 - s) * returns["stocks"] + s * returns["reits"] for s in (0, 0.1, 0.2, 0.3, 1.0)})
table = pd.DataFrame({
    "Return": (1 + mixes).prod() ** (12 / len(mixes)) - 1,
    "Volatility": mixes.std() * 12**0.5,
    "Worst fall": mixes.apply(worst_fall),
    "Worst fall to 2006": mixes.loc[:"2006-12"].apply(worst_fall),
})
crisis = (1 + mixes.loc["2007-11":"2009-02"]).prod() - 1
```
{% endcapture %}
{% include ft-chart.html id="rvs-mix" src="/assets/data/article-charts.json" label="Volatility, worst fall and return of US stocks with 0% to 30% replaced by US equity REITs, January 1972 to December 2025" code=code_mix mcp="Using Nareit's FTSE Nareit All Equity REITs index and Kenneth French's US market and risk-free returns, what were the return per year, the volatility and the largest fall from a high from 1972 to 2025 of a portfolio of US stocks with 10, 20 or 30 out of every 100 dollars in US equity REITs, rebalanced every month?" %}

**Putting a fifth of the money in REITs made a stock portfolio a little calmer and kept the return, but it made the worst fall deeper.** Before 2007 that mix had fallen less than stocks alone at its worst, in 1973 and 1974. The financial crisis turned this around, because it hit property and the banks that lent against it first.

Month by month it was the same. REITs moved more closely with stocks in the months when stocks fell than in the months when they rose, which is when spreading money is needed most. It is also what I found for stock markets in [diversification in a crash](/articles/diversification-in-a-crash).

## Where It Misleads: Dividends, Mortgage REITs and the End Date

The first trap is the index. A REIT has to pay out most of its income, so most of its return comes as dividends. Without them, equity REITs returned only 3.8% a year from 1972 to 2025, against 10.8% with them. A chart of REIT prices next to a stock index therefore makes REITs look much worse than they were.

The second is the kind of REIT. Equity REITs own buildings, while mortgage REITs lend against them or hold mortgage securities. Mortgage REITs returned less than half as much, and they lost about two thirds of their value in 1973 and 1974. Many of them had funded loans to builders with short-term borrowing, so rising rates and failing projects hit them from both sides:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1972-01-01", end_date="2025-12-31")
reits = economics.get_reit_index_returns(indices=["All Equity REITs", "Mortgage REITs"], period="monthly")
prices = economics.get_reit_index_returns(indices="All Equity REITs", return_type="price", period="monthly")

toolkit = Toolkit(["FRESX", "VGSIX", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1972-01-01", end_date="2025-12-31", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
history = toolkit.get_historical_data(period="monthly")


def per_year(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


kinds = pd.DataFrame({
    "Equity REITs": reits["All Equity REITs"],
    "Equity REITs, price only": prices["All Equity REITs"],
    "Mortgage REITs": reits["Mortgage REITs"],
}).loc["1972-01":"2025-12"]
growth = (1 + kinds).cumprod()
sp500_price = per_year(history["Close"]["^GSPC"].pct_change().dropna())

# the return per year from five start years to December 2025
returns = pd.DataFrame({"Equity REITs": kinds["Equity REITs"], "US stocks": factors["Mkt-RF"] + factors["RF"]}).loc["1972-01":"2025-12"]
by_start = pd.DataFrame({year: returns.loc[f"{year}-01":].apply(per_year) for year in (1972, 1981, 1991, 2001, 2011)}).T
to_2009 = returns.loc[:"2009-12"].apply(per_year)

# two REIT funds after their costs against the index
funds = history["Adj Close"][["FRESX", "VGSIX"]].pct_change()
funds.index = pd.PeriodIndex(funds.index, freq="M")
fidelity = pd.concat([funds["FRESX"], kinds["Equity REITs"]], axis=1).loc["1987-01":].dropna().apply(per_year)
vanguard = pd.concat([funds["VGSIX"], kinds["Equity REITs"]], axis=1).loc["1996-06":].dropna().apply(per_year)
```
{% endcapture %}
{% include ft-chart.html id="rvs-checks" src="/assets/data/article-charts.json" label="Growth of 1 dollar in US equity REITs with and without dividends and in mortgage REITs, and the return per year of REITs and stocks from five start years, 1972 to 2025" code=code_checks mcp="Using Nareit's FTSE Nareit All Equity REITs and Mortgage REITs indices and Kenneth French's US market and risk-free returns, what were the total and price return per year of US equity REITs and the total return per year of mortgage REITs from 1972 to 2025, and the total return per year of equity REITs and US stocks from January of 1972, 1981, 1991, 2001 and 2011 to December 2025?" %}

**The end date decided which of the two came out ahead.** Measured from 1972 to the end of 2009, just after the financial crisis, REITs were ahead. Measured to the end of 2025 they were slightly behind, and since 2011 stocks have earned almost twice as much a year.

The last check is cost. An index has no fees, and a fund does. Two real REIT funds came close to the index after their costs, so the result doesn't depend on a return that no one could get.

## What This Means for an Asset Allocation

Over 54 years US equity REITs earned about the return of stocks, with a little more risk, and they moved partly on their own. That fits the textbook: an asset that moves only partly with the rest lowers the swings of a portfolio, and a fifth in REITs did so. What the data adds is that the gain was small and that it disappeared in the one crash that started in property. Most of what a REIT slice brought was a different path through the decades. It added little to the return and gave no protection in the crisis of 2008.

I would treat equity REITs in an allocation as stocks with a tilt to smaller and cheaper companies and to property, and assume a return close to that of stocks. A professional shouldn't rely on one fixed correlation with stocks, because it changed a lot over time and was higher in falling months. A stress case should assume that REITs and stocks move closely together, as they did after 2008, in a crash that starts in property. In return comparisons, check that the REIT series includes dividends and holds equity REITs only, and don't read much into a single decade.

### Data and method

**Source:** monthly total and price returns of the [FTSE Nareit U.S. Real Estate Index Series](https://www.reit.com/data-research/reit-indexes/monthly-index-values-returns){:target="_blank"} (All Equity REITs and Mortgage REITs) from Nareit, and the US market and one-month Treasury bill returns of the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, January 1972 to December 2025. Monthly prices of the Fidelity Real Estate Investment fund (FRESX), the Vanguard Real Estate Index fund (VGSIX) and the S&P 500 come from FinancialModelingPrep and Yahoo Finance.

**How the series is built:** the All Equity REITs index holds the listed US equity REITs, weighted by market value. Kenneth French's market portfolio holds the US common shares on the same exchanges, weighted by market value, and leaves REITs out, so the two don't overlap. All returns are in US dollars, at the end of each month, with dividends reinvested unless the chart says price only.

**What I did to it:** Nareit publishes returns in percent, which I turned into decimals, and its file runs past 2025, which I cut at December 2025. US stock returns are the market return over Treasury bills plus the bill rate. Volatility is the standard deviation of monthly returns times the square root of twelve, the worst fall is the largest drop from a high to a later low, and the ten-year and five-year windows move forward one month at a time. The portfolios replace part of the stocks with REITs and go back to their weights every month. The fund returns use prices adjusted for dividends.

**Limits:** returns are before costs and taxes, except for the two funds. Listed REITs are priced every day by the stock market, while buildings owned directly are valued only now and then, so these figures say little about the return of a property fund that reports appraisals. The index changed in make-up over time, with few and small REITs in the 1970s and far more and larger ones after the 1990s. The data covers the United States only.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the [Fama and French factor returns](/projects/financetoolkit/docs/performance/factor-returns) and the prices used here. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** K. C. Chan, Patric H. Hendershott and Anthony B. Sanders, [Risk and Return on Real Estate: Evidence from Equity REITs](https://ideas.repec.org/a/bla/reesec/v18y1990i4p431-452.html){:target="_blank"} (AREUEA Journal, 1990). James D. Peterson and Cheng-Ho Hsieh, [Do Common Risk Factors in the Returns on Stocks and Bonds Explain Returns on REITs?](https://ideas.repec.org/a/bla/reesec/v25y1997i2p321-345.html){:target="_blank"} (Real Estate Economics, 1997). Jim Clayton and Greg MacKinnon, [The Relative Importance of Stock, Bond and Real Estate Factors in Explaining REIT Returns](https://ideas.repec.org/a/kap/jrefec/v27y2003i1p39-60.html){:target="_blank"} (Journal of Real Estate Finance and Economics, 2003).

{% include ft-charts-script.html %}

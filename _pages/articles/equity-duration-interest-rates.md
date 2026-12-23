---
title: "Do Rising Interest Rates Hurt Growth Stocks More?"
seo_title: "Equity Duration: Growth vs Value Stocks When Rates Rise"
date: 2030-03-19 15:00:00 +0100
last_modified_at: 2027-12-02
permalink: /articles/equity-duration-interest-rates
excerpt: "When rates rose in 2022, US growth shares lost about a quarter and value shares hardly moved. A valuation model explains only a small part of that gap, and before 2010 rising yields didn't favour value shares at all."
description: "Do rising interest rates hurt growth stocks more? A little on paper, a lot in 2022, and on US shares from 1971 to 2025 only since 2010."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Shares whose profits lie far ahead should suffer most when rates go up. The arithmetic behind that is right, but the effect is much smaller than 2022 made it look."
key_points:
  - "A higher rate takes a large part off the value of every company, and only a little more off a fast-growing one than off a slow one."
  - "In 2022 growth shares lost about a quarter and value shares hardly moved, a far larger gap than the arithmetic gives."
  - "Before 2010 rising yields said nothing about whether growth or value shares would do better. Since then growth shares have trailed in months when yields rose, and much of that is down to banks and oil companies."
cover:
  image: /assets/images/articles/equity-duration-interest-rates/cover.jpg
  alt: "Painting of a plum tree covered in white blossom in a green meadow with yellow flowers, with more fruit trees, a low wall and a red roof behind it."
  credit: "Vincent van Gogh, Orchard in Blossom (Plum Trees), 1888, National Galleries of Scotland, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Vincent_van_Gogh_-_Orchard_in_Blossom_(Plum_Trees)_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Vincent van Gogh"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2022 the yield on a 10-year US government bond went up from 1.6% to 3.9%. American growth shares, which are priced high for the profits expected later, lost about a quarter of their value in that year. Value shares, which are cheap next to what the company owns, hardly moved.

Do rising rates hurt growth shares more than value shares? The textbook says they do: a higher rate lowers the value of every share, and more so for a company whose profits lie far ahead. The direction holds up in the data, but the size and the timing don't. The arithmetic explains only a small part of the gap of 2022, and between 1971 and 2009 the yield said nothing about which of the two would do better.

This matters for anyone who shifts between growth and value because of a view on rates. I take it as given that a higher rate lowers the value of any share, and only test whether it separates one group of shares from the other. [What real rates do to the price of the whole market](/articles/real-interest-rates-stock-valuations) is a different question. I use the Federal Reserve's yields and Kenneth French's portfolios of US shares from September 1971 to December 2025.

## On Paper a Growth Company Loses Only a Little More

Frederick Macaulay came up with duration for bonds in 1938. It is the average time an investor waits for the money, and the longer that wait, the more the price reacts to a change in the rate. Patricia Dechow, Richard Sloan and Mark Soliman brought the same idea to shares in [Implied Equity Duration](https://doi.org/10.1023/B:RAST.0000028186.44328.3f){:target="_blank"} (2004).

Take two companies that are valued at a discount rate of 8%. This is the yearly return investors ask for, and it is used to work out what future dividends are worth today. One raises its dividend by 15% a year for ten years and by 3% after that, and the other by 3% from the start. Then the rate goes up, and nothing else changes:

{% capture code_model %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

# the model needs a company with a dividend; its size makes no difference to the percentages
toolkit = Toolkit(
    ["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-12-31", end_date="2021-12-31", benchmark_ticker=None,
)


def value(rate, growth, years=10):
    model = toolkit.models.get_two_stage_dividend_discount_model(
        rate_of_return=rate, high_growth_rate=growth, stable_growth_rate=0.03,
        high_growth_periods=years, rounding=8,
    )
    return float(model.xs("Intrinsic Value", level=1).iloc[0, 0])


rises = [step / 10000 for step in range(0, 301, 25)]
falls = pd.DataFrame({
    name: {rise: value(0.08 + rise, growth) / value(0.08, growth) - 1 for rise in rises}
    for name, growth in [("Growth company", 0.15), ("Slow company", 0.03)]
})

# the second tab: one point more, by number of years with growth of 15%
by_years = {years: value(0.09, 0.15, years) / value(0.08, 0.15, years) - 1 for years in (5, 10, 15, 20)}
by_years[0] = value(0.09, 0.03) / value(0.08, 0.03) - 1
```
{% endcapture %}
{% include ft-chart.html id="eqd-model" src="/assets/data/article-charts.json" label="Fall in the value of a fast-growing and a slow-growing company when the discount rate rises from 8%" code=code_model mcp="What is the value of Microsoft at the end of 2021 in the two-stage dividend discount model with a stable growth rate of 0.03 and 10 high-growth years, for a high growth rate of 0.15 and of 0.03, at a rate of return of 0.08 and of 0.09?" %}

**A rate one percentage point higher costs the growth company 19% of its value and the slow one 17%.** Both lose a lot, because even the slow company pays its dividends forever, so most of its value also lies far ahead. Ten years of fast growth add only a little to that. A rise as large as the one of 2022 would take roughly a third off both.

## In 2022 Growth Shares Fell Far More Than the Model Says

Kenneth French sorts all US shares by comparing their book value with their share price. Book value is what a company owns minus what it owes, according to its accounts. Growth shares are the 30% with the least book value for their price, which makes them the expensive ones, and value shares the 30% with the most. In 2022 only one of the two behaved anything like the model:

{% capture code_year %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="1971-08-01", end_date="2025-12-31", benchmark_ticker=None,
)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market
six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])
growth = (six["SMALL LoBM"] + six["BIG LoBM"]) / 2
value = (six["SMALL HiBM"] + six["BIG HiBM"]) / 2

# the value of 100 dollars from the end of 2021
shares = pd.DataFrame({"Growth shares": growth, "Value shares": value}).loc["2022-01":"2022-12"]
value_of_100 = 100 * (1 + shares).cumprod()

# the 10-year zero-coupon yield at the end of each month
daily_yield = toolkit.fixedincome.get_federal_reserve_yield_curve(rounding=8)["10Y"].dropna()
ten_year = daily_yield.groupby(daily_yield.index.asfreq("M")).last().loc["2021-12":"2022-12"]
```
{% endcapture %}
{% include ft-chart.html id="eqd-2022" src="/assets/data/article-charts.json" label="Value of 100 dollars in US growth and value shares and the 10-year US yield, December 2021 to December 2022" code=code_year mcp="Using Kenneth French's six US portfolios on size and book-to-market, what did the two growth and the two value portfolios return per month in 2022, and what was the Federal Reserve's 10-year zero-coupon yield at the end of each month from December 2021 to December 2022?" %}

**Growth shares lost about a quarter and value shares about 1%, so the model got the order right and the size wrong.** For the rise in yields of that year it gives a gap of about 4 percentage points between the two companies, and the real gap was about 25.

The value shares are the odd ones. With a discount rate that goes up this much they should have lost about a third, and they hardly moved. So something else must have helped them. Either investors expected more profit from these companies, or they asked a smaller premium for the risk. The returns don't show which, but the sectors give a hint: oil and gas companies returned 65% in 2022 while software companies lost 37%.

## Large Companies Differ Little in Duration

The measure of Dechow, Sloan and Soliman uses real accounts instead of a made-up company. It starts from the profitability and growth of a company, lets both move back to a long-run level and estimates how many years shareholders wait, on average, for the money their shares will bring in. For the large companies of the Dow Jones Industrial Average, that wait at the end of 2021 said little about how 2022 would go:

{% capture code_companies %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

# the Dow at the end of 2021
tickers = [
    "AAPL", "AMGN", "AXP", "BA", "CAT", "CRM", "CSCO", "CVX", "DIS", "DOW", "GS", "HD", "HON", "IBM", "INTC",
    "JNJ", "JPM", "KO", "MCD", "MMM", "MRK", "MSFT", "NKE", "PG", "TRV", "UNH", "V", "VZ", "WBA", "WMT",
]
toolkit = Toolkit(
    tickers, api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2019-12-31", end_date="2022-12-31", benchmark_ticker=None,
)

duration = toolkit.models.get_equity_duration()["2021"]
prices = toolkit.get_historical_data(period="yearly")["Adj Close"]

# Boeing, Home Depot and McDonald's drop out, as their book equity was negative
table = pd.DataFrame({
    "Equity duration": duration,
    "Return in 2022": prices.loc["2022"] / prices.loc["2021"] - 1,
}).dropna().sort_values("Equity duration")
rank_correlation = table.corr("spearman")
```
{% endcapture %}
{% include ft-chart.html id="eqd-companies" src="/assets/data/article-charts.json" label="Equity duration of 27 large US companies at the end of 2021 and their return in 2022" code=code_companies mcp="What was the equity duration of Goldman Sachs, JPMorgan Chase, Chevron, Merck, Microsoft, Salesforce, Apple and Visa in 2021, and what did each of these shares return in 2022?" %}

**All of these companies had a long duration, from about 14 years for Goldman Sachs to 19 for Visa, so the differences between them were small, just as with the two made-up companies.**

Their returns in 2022 ran from a loss of about half for Salesforce to a gain of more than half for Chevron, with no clear relation to duration. These are 27 companies in one year, and the measure assumes that all of them move towards the same long-run numbers, so I wouldn't read too much into it. What it does show is that a few years more or less of duration are easily outweighed by what happens to profits.

## Value Won Most Years, Whatever Yields Did

One year can't settle this, so the next step is every calendar year since 1972. If duration decides, growth shares should lead in the years in which the yield falls and trail in the years in which it rises:

{% capture code_history %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="1971-08-01", end_date="2025-12-31", benchmark_ticker=None,
)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])
shares = pd.DataFrame({
    "Growth": (six["SMALL LoBM"] + six["BIG LoBM"]) / 2,
    "Value": (six["SMALL HiBM"] + six["BIG HiBM"]) / 2,
}).loc["1971-09":]

daily_yield = toolkit.fixedincome.get_federal_reserve_yield_curve(rounding=8)["10Y"].dropna()
change = daily_yield.groupby(daily_yield.index.asfreq("M")).last().diff()

# every calendar year: the lead of growth shares and the change in the yield
years = ((1 + shares).groupby(shares.index.year).prod() - 1).loc[1972:]
years["Lead"] = years["Growth"] - years["Value"]
years["Change"] = change.groupby(change.index.year).sum()
rose, fell = years[years["Change"] > 0], years[years["Change"] < 0]
value_won = {"rose": (rose["Lead"] < 0).sum(), "fell": (fell["Lead"] < 0).sum()}

# the long periods in which the yield rose or fell
periods = [("1971-09", "1981-09"), ("1981-10", "2006-12"), ("2007-01", "2020-07"), ("2020-08", "2025-12")]
per_year = pd.DataFrame({
    f"{start} to {end}": (1 + shares.loc[start:end]).prod() ** (12 / len(shares.loc[start:end])) - 1
    for start, end in periods
}).T
```
{% endcapture %}
{% include ft-chart.html id="eqd-history" src="/assets/data/article-charts.json" label="Change in the 10-year US yield and the return of growth minus value shares per calendar year from 1972 to 2025, and their returns over four long periods" code=code_history mcp="What was the Federal Reserve's 10-year zero-coupon yield at the end of every year from 1971 to 2025, and using Kenneth French's six US portfolios on size and book-to-market, what did the growth and the value portfolios return in each of those years?" %}

**Value shares beat growth shares in about six of every ten years, whether the yield rose or fell.** Knowing the direction of the yield would not have helped.

In 2000, for example, the yield fell, which should have been good for growth shares. They lost about a sixth and value shares gained more than a quarter, as that was the year in which [the dot-com bubble](/articles/dot-com-bubble-2000) ended.

The long periods tell the same story. From 1981 to 2006 the yield came down from 16% to 5%, the best conditions for growth shares that this theory can think of, and value shares still earned far more each year. Only from 2007 to 2020, as the yield kept falling, did growth shares win by a wide margin. That is the period most investors remember, and it is also [the long drought of the value premium](/articles/value-premium-drawdown).

## The Link With Yields Started in 2010

Months show more than years. For every month I compare how far growth shares led value shares with how much the 10-year yield changed. What I call the link is how much worse growth shares did than value shares in a month in which the yield rose by one percentage point. For almost forty years there was hardly any link, and then it appeared:

{% capture code_link %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="1971-08-01", end_date="2025-12-31", benchmark_ticker=None,
)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])
shares = pd.DataFrame({
    "Growth": (six["SMALL LoBM"] + six["BIG LoBM"]) / 2,
    "Value": (six["SMALL HiBM"] + six["BIG HiBM"]) / 2,
}).loc["1971-09":]
shares["Lead"] = shares["Growth"] - shares["Value"]

daily_yield = toolkit.fixedincome.get_federal_reserve_yield_curve(rounding=8)["10Y"].dropna()
change = daily_yield.groupby(daily_yield.index.asfreq("M")).last().diff().rename("Change")


def per_point(returns, start, end):
    # the change in the monthly return for one percentage point more on the yield
    both = pd.concat([returns, change], axis=1).loc[start:end].dropna()
    fit = sm.OLS(both.iloc[:, 0], sm.add_constant(both["Change"])).fit(cov_type="HAC", cov_kwds={"maxlags": 6})
    return fit.params["Change"] / 100, fit.tvalues["Change"]


five_years = (shares["Lead"].rolling(60).cov(change) / change.rolling(60).var() / 100).loc["1976-08":]

periods = [("1971-09", "1999-12"), ("2000-01", "2009-12"), ("2010-01", "2019-12"), ("2020-01", "2025-12")]
by_period = {(start, end): {name: per_point(shares[name], start, end) for name in shares} for start, end in periods}
before_2010 = per_point(shares["Lead"], "1971-09", "2009-12")
from_2010 = per_point(shares["Lead"], "2010-01", "2025-12")

# the same for Europe and Japan: HML is value minus growth, so the sign is turned around
abroad = {}
for region in ("Europe", "Japan"):
    lead = -monthly(toolkit.performance.get_factor_returns("HML", region=region)["HML"].loc[:"2025-12-31"])
    abroad[region] = [per_point(lead, "1990-07", "2009-12"), per_point(lead, "2010-01", "2025-12")]
```
{% endcapture %}
{% include ft-chart.html id="eqd-link" src="/assets/data/article-charts.json" label="Return of growth minus value shares per percentage point rise of the 10-year US yield, over five-year windows from 1976 to 2025, per period and in Europe and Japan" code=code_link mcp="Using Kenneth French's six US portfolios on size and book-to-market and the Federal Reserve's 10-year zero-coupon yield at month-end, how much did the monthly return of growth minus value shares change per percentage point rise in the yield from September 1971 to December 2009, and from January 2010 to December 2025?" %}

**From 1971 to 2009 the lead of growth shares didn't react to the yield, and from 2010 to 2025 growth shares did about 4.5 points worse than value shares for every point that the yield rose.** That second result is too large to be chance. Europe and Japan show it too, and they had no such link before 2010 either.

Duration can't be the whole story, though. In the 2010s both growth and value shares tended to rise in months when the yield rose, and value shares rose more. A higher discount rate by itself would have pushed both down. In those years the yield mostly rose when the outlook for the economy got better, and that helped the cheap companies the most. This is my reading, as the returns by themselves don't show the reason. Only from 2020 to 2025 did growth shares fall clearly more than value shares when the yield rose, which fits the theory, but that is six years of data with 2022 in the middle.

Thomas Maloney and Tobias Moskowitz looked at the same question in [Value and Interest Rates](https://doi.org/10.3905/jpm.2021.1.236){:target="_blank"} (2021), before the rise in yields. They found links that were modest and changed with the measure used, and called falling rates 'a mild headwind' for value shares in the years up to 2020. With the five years since, I come to much the same conclusion.

## Banks and Oil Companies Carry Much of the Link

Anyone measuring this link can fall into a few traps. The first is that growth and value are also a choice of sectors. Value portfolios usually hold many banks and energy companies, and those react to yields for reasons that have little to do with duration. Since 2010 industries have reacted very differently to a rising yield:

{% capture code_industries %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="1971-08-01", end_date="2025-12-31", benchmark_ticker=None,
)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's 49 industry portfolios and the market
industries = monthly(toolkit.performance.get_fama_and_french_portfolios("industries_49").loc[:"2025-12-31"])
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc[:"2025-12-31"]
market = monthly(factors["Mkt-RF"] + factors["RF"])

daily_yield = toolkit.fixedincome.get_federal_reserve_yield_curve(rounding=8)["10Y"].dropna()
change = daily_yield.groupby(daily_yield.index.asfreq("M")).last().diff().rename("Change")


def per_point(returns, start, end):
    both = pd.concat([returns, change], axis=1).loc[start:end].dropna()
    return sm.OLS(both.iloc[:, 0], sm.add_constant(both["Change"])).fit().params["Change"] / 100


names = ["Util", "Hshld", "Drugs", "Rtail", "Softw", "Chips", "Insur", "Banks", "Oil"]
table = pd.DataFrame({
    "1971 to 1999": {name: per_point(industries[name] - market, "1971-09", "1999-12") for name in names},
    "2010 to 2025": {name: per_point(industries[name] - market, "2010-01", "2025-12") for name in names},
}).sort_values("2010 to 2025")
returns_2022 = (1 + industries[names].loc["2022-01":"2022-12"]).prod() - 1
```
{% endcapture %}
{% include ft-chart.html id="eqd-industries" src="/assets/data/article-charts.json" label="Monthly return of nine US industries minus the market per percentage point rise of the 10-year yield, 1971 to 1999 and 2010 to 2025" code=code_industries mcp="Using Kenneth French's 49 US industry portfolios and the Federal Reserve's 10-year zero-coupon yield at month-end, how much did the monthly return of utilities, software, banks and oil minus the market change per percentage point rise in the yield from January 2010 to December 2025?" %}

**Since 2010 banks and oil companies have done better than the market in months in which the yield rose, and value portfolios hold many of them.** Software, the obvious growth industry, hardly trailed the market at all. The shares that really suffered were utilities. They are seldom called growth shares, but their steady dividends look a lot like the coupons of a long bond.

The second trap is that these links don't stay put. Before 2000 banks did worse than the market when the yield rose, so someone who had measured the link over the three decades before 2000 would have expected the opposite of what happened from 2010.

The third is which shares and years you pick. If you look at large companies only, the link over the whole period since 1971 is stronger and too large to be chance, but most of it again comes from the years after 2009. Leaving out 2022 changes little.

## What This Means for a Rate Scenario

For the market as a whole a higher discount rate is what to worry about. Every company in the model loses a large part of its value when only the rate goes up, and the same formula shows [how much growth an expensive market needs](/articles/gordon-growth-model-test). The difference between growth and value is a detail next to that.

If a scenario, a set of assumed returns for a case such as rising rates, needs separate returns for growth and value, I wouldn't derive them from duration alone. At the end of 2021 an analyst could have measured the link on the years since 2010 or on all the data since 1971. The first would have come much closer to the gap of 2022, but both fell short of it. I would show the range and write down which period it comes from.

Next to that, the reason for the rise matters. When yields go up because the economy is doing better, the 2010s show that growth shares can rise with them. When they go up because of inflation and a central bank that has to act, 2022 is the better example. So I would watch whether growth shares fall in months when the yield rises, and not only whether they trail value shares.

### Data and method

**Source:** the [nominal yield curve](https://www.federalreserve.gov/data/nominal-yield-curve.htm){:target="_blank"} of the Federal Reserve Board and the portfolios of the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, both to 31 December 2025. Accounts and prices of the companies are from FinancialModelingPrep.

**How the series is built:** the yield is that of a zero-coupon Treasury of ten years, which the Federal Reserve has from August 1971. Growth and value are the average of a small and a large portfolio, sorted every June on book value for the price. Returns include dividends and are before costs and taxes.

**What I did to it:** daily returns are compounded into months and compared with the change in the month-end yield. The link is the slope of a regression of one on the other. Whether it could be chance is tested with standard errors that allow for months that resemble each other, and the t-values are in the notes of the charts. The model is the two-stage dividend discount model, with a risk premium and a growth rate that stay the same.

**Limits:** book value for the price is a rough measure of growth, and it misses software and brands that aren't on the balance sheet. The yield of a 10-year bond is short for shares. A regression shows that two things moved together and not why. With the 5-year yield, which goes back to 1961, the link over the whole period is 0.2 points and could also be chance.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has equity duration and the dividend discount model in its [Models module](/projects/financetoolkit/docs/models) and the yields in its [Fixed Income module](/projects/financetoolkit/docs/fixedincome). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Patricia Dechow, Richard Sloan and Mark Soliman, [Implied Equity Duration: A New Measure of Equity Risk](https://doi.org/10.1023/B:RAST.0000028186.44328.3f){:target="_blank"} (Review of Accounting Studies, 2004). Thomas Maloney and Tobias Moskowitz, [Value and Interest Rates: Are Rates to Blame for Value's Torments?](https://doi.org/10.3905/jpm.2021.1.236){:target="_blank"} (Journal of Portfolio Management, 2021). Niels Gormsen and Eben Lazarus, [Duration-Driven Returns](https://doi.org/10.1111/jofi.13216){:target="_blank"} (Journal of Finance, 2023), on why shares with a short duration earned more.

{% include ft-charts-script.html %}

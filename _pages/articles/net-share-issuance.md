---
title: "Net Share Issuance Tested: Heavy Issuers Kept Trailing"
seo_title: "Net Share Issuance Anomaly: US Shares Tested Since 1963"
date: 2036-06-24 15:00:00 +0200
last_modified_at: 2036-06-24
permalink: /articles/net-share-issuance
excerpt: "From 1963 to 2025, US companies that bought back more shares than they issued returned about 13% a year. The fifth of issuers that added the most shares returned about 6%, and they kept trailing the market after the pattern was published."
description: "The net share issuance anomaly tested on US shares from 1963 to 2025: companies that bought back shares returned 13% a year, the heaviest issuers about 6%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A company that sells new shares raises money to grow, and one that buys its shares back hands money to its owners. Neither should change what a shareholder can expect to earn, yet for six decades the two groups ended up far apart."
key_points:
  - "From 1963 to 2025 the US companies that bought back more shares than they issued returned about 13% a year, the market about 11% and the fifth of issuers that added the most shares about 6%."
  - "The heaviest issuers made the difference. They were riskier than the market and still trailed it by about 5 points a year once that risk is counted, and the gap showed among small and large companies alike."
  - "They kept trailing the market after the pattern was published in 2008. Much of the gap overlaps with low profitability and fast asset growth, two factors that already explain returns."
cover:
  image: /assets/images/articles/net-share-issuance/cover.jpg
  alt: "Black and white photograph of five men in white shirts seated in a row at slanted wooden desks under tall windows, bent over their work, in a long hall with small flags on the partitions."
  credit: "Engraving and Printing, Bureau of, Treasury Department: men at work, 1918, Harris & Ewing, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:ENGRAVING_AND_PRINTING,_BUREAU_OF_TREASURY_DEPARTMENT._MEN_AT_WORK_LCCN2016869455.jpg"
  position: "50% 55%"
  creator: "Harris & Ewing"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

One dollar put at the end of June 1963 in the US companies that bought back more of their own shares than they issued, and moved every year to the companies that did so next, grew to about $2,200 by the end of 2025. In the fifth of issuers that added the most new shares it grew to about $42, against about $15 in Treasury bills.

Did companies that issued many new shares go on to disappoint their shareholders? In US data from 1963 to 2025 they did, and by a wide margin, while the companies that bought back shares did about 2 points a year better than the market. Standard theory says that selling or buying shares at a fair price neither creates nor destroys value, and this test doesn't contradict that. It asks whether a company's choice to issue or to buy back told investors something about its shares that the price didn't show yet. I use Kenneth French's sorts of all US shares on the change in their number of shares, from July 1963 to December 2025.

## The Heaviest Issuers Earned the Least

Net share issuance is the change in the number of shares a company has outstanding over a year, corrected for splits. It rises when a company sells new shares, pays for a takeover in shares or pays its staff in shares, and it falls when the company buys shares back. Every June all US shares are sorted on it: the net buyers with fewer shares than a year earlier, the companies with the same number, and the issuers in five groups from the fewest new shares to the most:

{% capture code_groups %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's US shares sorted every June on net share issues, value-weighted
names = {"< 0": "Net buyers", "ZERO": "No change", "Lo 20": "Issued least", "Qnt 2": "Second", "Qnt 3": "Middle", "Qnt 4": "Fourth", "Hi 20": "Issued most"}
groups = toolkit.performance.get_fama_and_french_portfolios("net_share_issues_7", period="monthly").loc["1963-07":"2025-12"]
groups = groups[list(names)].rename(columns=names)

# the market and one-month Treasury bills from the daily factors, compounded into months
factors = monthly(toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1963-07-01":"2025-12-31"])
table = groups.assign(Market=factors["Mkt-RF"] + factors["RF"])

# compound return and volatility per year, and the value of one dollar
return_per_year = (1 + table).prod() ** (12 / len(table)) - 1
volatility = table.std() * 12**0.5
value_of_one_dollar = (1 + table.assign(**{"Treasury bills": factors["RF"]})).cumprod()

# the return per year that market risk doesn't explain
alpha = {
    name: sm.OLS(groups[name] - factors["RF"], sm.add_constant(factors["Mkt-RF"])).fit().params["const"] * 12
    for name in names.values()
}
```
{% endcapture %}
{% include ft-chart.html id="nsi-groups" src="/assets/data/article-charts.json" label="Compound return and volatility per year of US shares sorted on net share issues and of the market, July 1963 to December 2025, and the value of one dollar" code=code_groups mcp="Using Kenneth French's US portfolios formed on net share issues (value-weighted, monthly: net buyers, zero issuance and five groups of issuers), what were the compound return and the annualized volatility per year of each group and of the market between July 1963 and December 2025?" %}

**The net buyers returned about 13% a year and the heaviest issuers about 6%.** The market as a whole returned about 11%. The groups of issuers fall away towards the end, with the sharpest drop in the last one, where the number of shares typically went up by a quarter or more in a single year.

The heaviest issuers were also more volatile than the market, so they carried more risk and earned less. That doesn't overturn the rule that more risk should be paid: it holds for shares against Treasury bills, but it didn't hold within the stock market here, just as it didn't for [shares with a high and a low beta](/articles/capm-beta-test). Once their higher market risk is counted, the heaviest issuers trailed the market by about 5 points a year. The net buyers were ahead of it by between 2 and 3 points, so most of the gap comes from the issuers.

## Small and Large Issuers Both Lagged

The pattern was known in pieces long before it got a name. Tim Loughran and Jay Ritter found that companies which sold shares between 1970 and 1990, on the stock market for the first time or again, returned only 5% to 7% a year in the five years after.[^lr] In the same year David Ikenberry, Josef Lakonishok and Theo Vermaelen showed that companies announcing a buyback beat comparable companies by about 12% over the four years after.[^ilv] Jeffrey Pontiff and Artemiza Woodgate then looked at the change in the number of shares, whatever the reason for it, and found that after 1970 it predicted returns more reliably than size, value or momentum, while before 1970 it mostly didn't.[^pw]

The usual reading is timing. Managers know their company better than anyone, so they sell new shares when the price looks high and buy back when it looks low, and investors are slow to take the hint. Another reading needs no mistakes by anyone: a company that raises a lot of money has many plans to fund, and plans pass more easily when investors ask for a low return, the argument behind [the investment factor](/articles/investment-factor-cma). Either way, if it were only about small companies that few people follow, the gap would be gone among the largest. It wasn't:

{% capture code_size %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# 35 value-weighted portfolios: five groups by market value, each with seven groups by net share issues
both = toolkit.performance.get_fama_and_french_portfolios("size_net_share_issues_35", period="monthly").loc["1963-07":"2025-12"]


def per_year(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


# per size group the first column is the net buyers (NegNI) and the seventh the heaviest issuers (HiNI)
sizes = ["Smallest", "Second", "Middle", "Fourth", "Largest"]
periods = {"1963 to 2025": both, "1963 to 2007": both.loc[:"2007-12"], "2008 to 2025": both.loc["2008-01":]}
by_size = {
    period: pd.DataFrame({
        "Net buyers": {size: per_year(sample.iloc[:, i * 7]) for i, size in enumerate(sizes)},
        "Issued most": {size: per_year(sample.iloc[:, i * 7 + 6]) for i, size in enumerate(sizes)},
    })
    for period, sample in periods.items()
}
```
{% endcapture %}
{% include ft-chart.html id="nsi-size" src="/assets/data/article-charts.json" label="Compound return per year of US net buyers and the heaviest issuers within five size groups, July 1963 to December 2025 and before and after 2008" code=code_size mcp="Using Kenneth French's US portfolios formed on size and net share issues (value-weighted, monthly), what was the compound return per year of the net buyers (NegNI) and of the heaviest issuers (HiNI) within each size fifth between July 1963 and December 2025, and from January 2008?" %}

**Among the largest companies the net buyers returned about 12% a year and the heaviest issuers about 6.5%.** The gap was widest among the smallest companies, where the heaviest issuers earned about 4% a year, a little less than Treasury bills. In every size group the gap is too large to be chance.

That doesn't decide between the two readings, but it does rule out that the gap came only from tiny shares that hardly trade.

## Heavy Issuers Kept Trailing After 2008

Patterns in returns often weaken once investors know about them. R. David McLean and Pontiff found that the returns of 97 published patterns were on average 58% lower after their publication.[^mp] Pontiff and Woodgate's paper came out in 2008, so the eighteen years after it are data it hadn't seen:

{% capture code_time %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def per_year(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


groups = toolkit.performance.get_fama_and_french_portfolios("net_share_issues_7", period="monthly").loc["1963-07":"2025-12"]
groups = groups[["< 0", "Hi 20"]].set_axis(["Net buyers", "Issued most"], axis=1)
factors = monthly(toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1963-07-01":"2025-12-31"])
table = groups.assign(Market=factors["Mkt-RF"] + factors["RF"])

# compound return per year and the return that market risk doesn't explain, before and after 2008
periods = {"1963 to 2007": slice("1963-07", "2007-12"), "2008 to 2025": slice("2008-01", "2025-12")}
returns = pd.DataFrame({period: per_year(table.loc[part]) for period, part in periods.items()}).T
adjusted = pd.DataFrame({
    period: {
        name: sm.OLS((groups[name] - factors["RF"]).loc[part], sm.add_constant(factors["Mkt-RF"].loc[part])).fit().params["const"] * 12
        for name in groups
    }
    for period, part in periods.items()
}).T

# the gap between the two ends by decade
gap = groups["Net buyers"] - groups["Issued most"]
by_decade = gap.groupby(gap.index.year // 10 * 10).mean() * 12
```
{% endcapture %}
{% include ft-chart.html id="nsi-time" src="/assets/data/article-charts.json" label="Compound return per year of US net buyers, the heaviest issuers and the market before and after 2008, and the gap between net buyers and the heaviest issuers by decade" code=code_time mcp="Using Kenneth French's US portfolios formed on net share issues (value-weighted, monthly), what was the compound return per year of the net buyers, the highest issuance quintile and the market from July 1963 to December 2007 and from January 2008 to December 2025?" %}

**The heaviest issuers trailed the market by about 4 points a year after 2008, close to the 5 points before it.** Counted against their market risk the lag was about as large as before, and too large to be chance in both periods.

The net buyers are the ones that changed. They had beaten the market by about 3 points a year up to 2007 and roughly matched it after. So the gap between the two ends shrank from about 8 points a year to about 5. With eighteen years of data, a change of that size could still be chance. The smallest gaps of any decade came in the 2010s and in the years from 2020 to 2025.

## Where It Misleads: Profitability and Investment Explain Much of It

The first trap is to treat issuance as an idea of its own. Companies that issue many shares are often unprofitable and growing their balance sheet fast, and both are already factors in the Fama-French five-factor model: profitability, which buys profitable companies and sells unprofitable ones, and investment, which buys the slow growers and sells the fast ones. Once those are counted, much less is left:

{% capture code_factors %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


groups = toolkit.performance.get_fama_and_french_portfolios("net_share_issues_7", period="monthly").loc["1963-07":"2025-12"]
gap = groups["< 0"] - groups["Hi 20"]

# the five factors and momentum, compounded into months
factors = monthly(toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]).loc["1963-07-01":"2025-12-31"])
sets = {
    "Market": ["Mkt-RF"],
    "Three factors": ["Mkt-RF", "SMB", "HML"],
    "Five factors": ["Mkt-RF", "SMB", "HML", "RMW", "CMA"],
    "Five and momentum": ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"],
}
left = {"Before risk": gap.mean() * 12} | {
    name: sm.OLS(gap, sm.add_constant(factors[columns])).fit().params["const"] * 12 for name, columns in sets.items()
}

# the share of US market value held by the net buyers and the heaviest issuers, in the month after the June sort
firms = toolkit.performance.get_fama_and_french_portfolios("net_share_issues_7", period="monthly", statistic="number_of_firms")
size = toolkit.performance.get_fama_and_french_portfolios("net_share_issues_7", period="monthly", statistic="average_firm_size")
value = (firms * size)[["< 0", "ZERO", "Lo 20", "Qnt 2", "Qnt 3", "Qnt 4", "Hi 20"]]
july = value[value.index.month == 7].loc["1963":"2025"]
share_of_market_value = july[["< 0", "Hi 20"]].div(july.sum(axis=1), axis=0)

# without the years of the dot-com bubble and its burst
without_the_bubble = gap.drop(gap.loc["1999-01":"2002-12"].index).mean() * 12
```
{% endcapture %}
{% include ft-chart.html id="nsi-factors" src="/assets/data/article-charts.json" label="The gap between US net buyers and the heaviest issuers after other factors, July 1963 to December 2025, and their share of US market value from 1963 to 2025" code=code_factors mcp="Using Kenneth French's US portfolios formed on net share issues (value-weighted, monthly), regress the monthly return of the net buyers minus the highest issuance quintile on the Fama-French five factors from July 1963 to December 2025: what is the constant per year, and what are the loadings on profitability (RMW) and investment (CMA)?" %}

**After the five factors the gap was about 3 points a year, less than half of what is left after the market alone.** The two factors that took most of it away are profitability and investment. What remains is still too large to be chance over the whole period, but not after 2008. Fama and French found the same direction in their own test: their five-factor model helps explain the low returns after large share issues.[^ff]

The second trap is to read the net buyers as a group that beats the market. In 1963 they held about an eighth of the market's value. In 1982 the Securities and Exchange Commission gave companies a safe harbour for buying back their own shares, Rule 10b-18,[^sec] and in the years after [buybacks became an ordinary way to pay shareholders](/articles/buyback-yield-history). By 2025 the net buyers held about three fifths of the market's value, and a group that large can't be far from the market's own return. The useful signal sits at the other end, with the heaviest issuers, who held less than a tenth of it.

The third trap is one bubble. When the dot-com bubble burst in 2000, the heaviest issuers lost about two thirds of their value in two and a half years, against less than half for the market and about an eighth for the net buyers. Without the four years from 1999 to 2002 the gap shrinks by about a sixth, and what is left is still too large to be chance.

## What This Means for Equity Analysis

A share issue by itself is not a warning: a company can raise money at a fair price for a good plan, and many do. Over 62 years of US data, though, the companies that grew their share count the fastest returned about 6% a year, closer to Treasury bills than to the market's 11%. That lag showed among small and large companies, and it held against the market in the years after the idea was published. The buybacks mattered less, because by 2025 the net buyers held most of the market's value.

For a professional the use is at the bottom of a list. When a company's share count rises by a fifth or more in a year, I want to know why: a takeover paid in shares, large grants to staff, or money raised because the price was high. Next to that, much of the signal overlaps with low profitability and fast asset growth, so in a portfolio that already avoids those, it adds less than the raw gap suggests. The heaviest issuers against the market is the comparison I would watch, as that is where the pattern was the most stable.

[^lr]: [Tim Loughran and Jay R. Ritter, The New Issues Puzzle, Journal of Finance 50(1), 1995](https://doi.org/10.1111/j.1540-6261.1995.tb05166.x){:target="_blank"}
[^ilv]: [David Ikenberry, Josef Lakonishok and Theo Vermaelen, Market Underreaction to Open Market Share Repurchases, Journal of Financial Economics 39(2-3), 1995](https://doi.org/10.1016/0304-405X(95)00826-Z){:target="_blank"}
[^pw]: [Jeffrey Pontiff and Artemiza Woodgate, Share Issuance and Cross-sectional Returns, Journal of Finance 63(2), 2008](https://doi.org/10.1111/j.1540-6261.2008.01335.x){:target="_blank"}
[^mp]: [R. David McLean and Jeffrey Pontiff, Does Academic Research Destroy Stock Return Predictability?, Journal of Finance 71(1), 2016](https://doi.org/10.1111/jofi.12365){:target="_blank"}
[^ff]: [Eugene F. Fama and Kenneth R. French, Dissecting Anomalies with a Five-Factor Model, Review of Financial Studies 29(1), 2016](https://doi.org/10.1093/rfs/hhv043){:target="_blank"}
[^sec]: [US Securities and Exchange Commission, Answers to Frequently Asked Questions Concerning Rule 10b-18](https://www.sec.gov/divisions/marketreg/r10b18faq0504.htm){:target="_blank"}

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the monthly portfolios formed on net share issues and on size with net share issues, with the number of firms and their average market value in each portfolio, and the daily US five factors and momentum factor. Returns run from July 1963 to 31 December 2025.

**How the series is built:** every June all US shares are sorted on net share issues, the change in the natural logarithm of the number of shares outstanding, adjusted for splits, between the two fiscal year-ends before, so the figures were public by then. Companies with a fall are the net buyers and companies without a change form their own group. The companies with a rise are split into five groups, with limits taken from shares on the New York Stock Exchange. Groups are weighted by market value and returns include dividends.

**What I did to it:** daily factors are compounded into months. Returns of the groups are compounded per year. The gap between net buyers and the heaviest issuers is the average monthly difference times twelve, as it buys and sells the same amount. The parts that market risk or the other factors don't explain are the constants of regressions of the monthly returns above Treasury bills, or of the gap, on those factors. When I say that something could be chance, the t-value is below 2. The t-values are in the notes of the charts. The share of market value is the number of firms times their average market value in the month after the sort.

**Limits:** the portfolios have no costs, taxes or fees, and the heaviest issuers are often expensive to sell short. The measure compares two fiscal year-ends, so it largely misses a company's first listing and counts shares issued for takeovers and staff pay the same way as shares sold for cash. The sort shows which companies did worse, not that issuing shares made them do worse.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's portfolios and factors and measures [the exposure of a share to these factors](/projects/financetoolkit/docs/performance). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Kent Daniel and Sheridan Titman, [Market Reactions to Tangible and Intangible Information](https://doi.org/10.1111/j.1540-6261.2006.00884.x){:target="_blank"} (Journal of Finance, 2006), where a composite measure of equity issuance forecasts returns on its own. Eugene F. Fama and Kenneth R. French, [Dissecting Anomalies with a Five-Factor Model](https://doi.org/10.1093/rfs/hhv043){:target="_blank"} (Review of Financial Studies, 2016). My own tests of the neighbouring ideas: [the investment factor](/articles/investment-factor-cma) and [shareholder yield](/articles/shareholder-yield).

{% include ft-charts-script.html %}

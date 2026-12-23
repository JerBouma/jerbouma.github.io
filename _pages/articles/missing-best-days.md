---
title: "Missing the Best Days in the Stock Market: What It Costs"
seo_title: "Missing the Best Days in the Stock Market: Tested Since 1926"
date: 2030-09-24 15:00:00 +0200
last_modified_at: 2028-02-03
permalink: /articles/missing-best-days
excerpt: "Without its ten best days since 1926, the US stock market returned 9.1% a year instead of 10.2%. But half of the 50 best days came within a week of one of the 50 worst, and without the ten best and ten worst together the return was slightly higher than holding."
description: "Missing the best days in the stock market, tested on US shares from 1926 to 2025: what ten days cost, why they came right next to the worst days, and what an investor who sold after a fall really missed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Fund companies like to show what an investor loses by missing the market's ten best days. The number is real, but it leaves out where those days came from. A hundred years of daily returns show what a seller actually missed."
key_points:
  - "From 1926 to 2025 the US stock market returned 10.2% a year with dividends, and 9.1% without its ten best days. Only someone who picks the days afterwards can miss exactly those ten."
  - "Half of the 50 best days came within a week of one of the 50 worst. Without the ten best and the ten worst days together, the return was slightly higher than holding."
  - "An investor who stepped out for a month after every big daily fall missed both kinds of days. Their return was a little lower than from holding, and since 1987 more than a percentage point a year lower."
cover:
  image: /assets/images/articles/missing-best-days/cover.jpg
  alt: "Painting of four boys and a fisherman in a small sailing boat heeling over in a fresh wind on a choppy green sea, with a schooner on the horizon."
  credit: "Winslow Homer, Breezing Up (A Fair Wind), 1873 to 1876, National Gallery of Art, Washington, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Winslow_Homer_-_Breezing_Up_(A_Fair_Wind)_-_Google_Art_Project.jpg"
  position: "50% 50%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 13 October 2008, a month after Lehman Brothers failed, US shares rose 11.4% in a single day. Only one day since 1926 was better. Two days later they fell 8.8%, one of the ten worst days in the same hundred years.

Fund companies like to show what it costs to miss days like the first one. From July 1926 to December 2025 the US stock market returned 10.2% a year with dividends, and 9.1% without its ten best days. Does missing them really cost that much? Only for an investor who is out on the best days and still in on the worst ones, and that hardly ever happens, because half of the 50 best days came within a week of one of the 50 worst. Leave out the ten best and the ten worst days together, and the return was slightly higher than simply holding.

None of this makes market timing a good idea. Staying invested is the sound default, because nobody can pick these days in advance. What the test shows is how little the famous number proves on its own, and what an investor who sold after a bad day really missed. It uses Kenneth French's daily returns of all US shares with dividends, 26,151 trading days from July 1926 to December 2025.

## Ten Days Out of a Century Cost a Ninth of the Return

Javier Estrada tested the idea on the Dow and 15 other markets in [Black Swans and Market Timing: How Not to Generate Alpha](https://doi.org/10.3905/joi.2008.710917){:target="_blank"} (Journal of Investing, 2008). On the Dow Jones Industrial Average from 1900 to 2006, $100 grew to about $26,000, and to about $9,000 without the ten best days. His conclusion was that the odds against successful timing are staggering. I ran the same test on the whole US market. On the days left out, the money sits in Treasury bills, which are short-term loans to the US government. The more days left out, the further the two outcomes drift apart:

{% capture code_days %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31")

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


def leave_out(market, bills, n, which):
    """The market with Treasury bills on its n best days, n worst days or both."""
    returns = market.copy()
    if which in ("best", "both"):
        returns[market.nlargest(n).index] = bills[market.nlargest(n).index]
    if which in ("worst", "both"):
        returns[market.nsmallest(n).index] = bills[market.nsmallest(n).index]
    return returns


tables = {}
for start in ("1926-07-01", "2006-01-01"):
    m, b = market.loc[start:], bills.loc[start:]
    tables[start] = pd.DataFrame({
        which: {n: per_year(leave_out(m, b, n, which)) for n in (0, 5, 10, 20, 30, 50, 100)}
        for which in ("best", "worst", "both")
    })
```
{% endcapture %}
{% include ft-chart.html id="mbd-days" src="/assets/data/article-charts.json" label="Return per year of the US stock market without its 5 to 100 best days, worst days or both, July 1926 to December 2025 and January 2006 to December 2025" code=code_days mcp="Using Kenneth French's daily US market return and Treasury bill rate, what was the compound return per year of the US stock market from July 1926 to December 2025, and what would it have been with Treasury bills on its 10 best days, its 10 worst days, or both?" %}

**Without the ten best days the return fell to 9.1% a year from 10.2%.** Over a century that adds up to a lot of money: $100 became about $585,000 instead of $1.6 million.

The cost depends entirely on which ten days you leave out, though. When I left out ten days picked at random, many times over, the return barely moved. The whole cost comes from taking out exactly the best ten, a list you can only make afterwards.

## The Best Days Came in the Worst Weeks

Volatility is how much prices swing from day to day, and it isn't spread evenly over time. [It comes in clusters](/articles/volatility-clustering-garch): calm years with small moves, and short stretches in which large gains and large losses follow each other. That is where the extreme days of both kinds come from, and they kept turning up in the same few crises:

{% capture code_cluster %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31")

# Kenneth French's daily US market return with dividends
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
market = factors["Mkt-RF"] + factors["RF"]

best, worst = market.nlargest(50).index, market.nsmallest(50).index

# how many of each in every year
by_year = pd.DataFrame({
    "50 best days": pd.Series([day.year for day in best]).value_counts(),
    "50 worst days": pd.Series([day.year for day in worst]).value_counts(),
}).reindex(range(1926, 2026)).fillna(0)

# the share of best days within five trading days of one of the worst, and of all days
position = pd.Series(np.arange(len(market)), index=market.index)
near_worst = lambda days: np.mean([(np.abs(position[worst].to_numpy() - p) <= 5).any() for p in position[days]])
share_best, share_all = near_worst(best), near_worst(market.index)

# each day in a tenth by the volatility of the 21 trading days before it
volatility = market.rolling(21).std().shift(1) * 252**0.5
tenth = pd.qcut(volatility.dropna(), 10, labels=False)
by_volatility = pd.DataFrame({"50 best days": tenth.reindex(best).value_counts(), "50 worst days": tenth.reindex(worst).value_counts()}).sort_index()
```
{% endcapture %}
{% include ft-chart.html id="mbd-cluster" src="/assets/data/article-charts.json" label="Number of the 50 best and 50 worst days of the US stock market in each year and by the volatility of the month before, July 1926 to December 2025" code=code_cluster mcp="What were the ten largest daily gains and the ten largest daily losses of the S&P 500 index ^GSPC between January 2000 and December 2025, and on which dates did they happen?" %}

**Of the 50 best days since 1926, half came within a week of one of the 50 worst.** An ordinary trading day was hardly ever that close to one of them. More than half of the best days fell in the 1930s, during the Great Depression, and most of the rest in the crash of 1929, the financial crisis of 2008 and the pandemic of 2020.

The largest gain of all came on 15 March 1933, the first trading day after [Roosevelt's bank holiday](/articles/bank-holiday-1933) had closed every bank in the country. In March 2020, while the pandemic spread, the market fell almost a tenth in a day, rose nearly as much the next day and fell even further the day after. And one of the best days of the whole period came in April 2025, a week after the United States announced broad new import tariffs, when the president paused most of them for 90 days.

Sorting every day by how much the market swung in the month before it gives the same picture. Almost all of the best days, and most of the worst, came after the most turbulent months. The best days belong to falling markets.

## A Seller Who Stepped Out After a Bad Day Missed Both

A real investor doesn't get to choose days from a list. Take one who sells after every day on which the market falls 3% or more, keeps the money in Treasury bills and comes back a month later. Over a century their return per year was almost the same as that of someone who simply held on:

{% capture code_seller %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31")

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


# out of the market for 21 trading days after every fall of 3% or more
out = np.zeros(len(market))
for day in np.where(market.to_numpy() <= -0.03)[0]:
    out[day + 1:day + 22] = 1
out = pd.Series(out, index=market.index)
seller = market * (1 - out) + bills * out

# a fixed mix with the same average share in the stock market
share = 1 - out.mean()
mix = share * market + (1 - share) * bills

returns = pd.DataFrame({"Held every day": market, "Out a month after a 3% fall": seller, "Fixed mix": mix})
value = 100 * (1 + returns).cumprod()
summary = pd.DataFrame({
    "Up to 1986": returns.loc[:"1986-12-31"].apply(per_year),
    "From 1987": returns.loc["1987-01-01":].apply(per_year),
    "Largest fall": (value / value.cummax() - 1).min(),
})
missed_best = out[market.nlargest(10).index].mean()
missed_worst = out[market.nsmallest(10).index].mean()
```
{% endcapture %}
{% include ft-chart.html id="mbd-seller" src="/assets/data/article-charts.json" label="Value of 100 dollars in the US stock market held every day, out for a month after every fall of 3% in a day and in a fixed mix of shares and Treasury bills, and their return per year before and after 1987, July 1926 to December 2025" code=code_seller mcp="Using Kenneth French's daily US market return and Treasury bill rate, what was the compound return per year from July 1926 to December 2025 of holding the US stock market every day, and of holding Treasury bills for 21 trading days after every day on which the market fell 3 percent or more?" %}

**The seller missed nine of the ten best days and all ten of the worst, and earned only a little less a year than someone who held on.** They earned 9.9% a year against 10.2%. The best days came so soon after a large fall that someone who left after one was almost always still out, and the same went for the worst days. Their deepest fall from a peak was smaller too, about 60% against 84% for holding.

Since 1987, the year of the Black Monday crash, the seller did worse: about 10% a year against 11% for holding. That gap could simply be chance, so the fair reading is that stepping out after a fall added no return. A fixed mix that never stepped out, with 88% in shares (the seller's average) and the rest in bills, did slightly better than the seller since 1987. It also lowered the risk compared with holding, without any rule for when to sell. Coming back after three months instead of one made it worse still, because after a crash the rebound often came before the seller was back.

That matches what I found for [the 200-day moving average](/articles/200-day-moving-average), a rule that sells when the market drops below its average price of the past 200 days: stepping out after falls lowered the risk, but from the late 1980s it added no return.

## The Shorter the Window, the Bigger the Cost Looks

Over a hundred years, missing the ten best days costs about one percentage point a year. Over the twenty years from 2006 to 2025, the kind of window fund companies tend to use, it costs about four percentage points, because ten days are a far bigger part of twenty years than of a hundred. The number in a brochure depends mostly on how short a period it covers and whether a crisis like 2008 or 2020 sits in it.

Estrada's sample ends in 2006. The years after it, and markets outside the United States, tell the same story:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31")

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


def ten_days(market, bills):
    best, worst = market.nlargest(10).index, market.nsmallest(10).index
    without_best, without_worst = market.copy(), market.copy()
    without_best[best], without_worst[worst] = bills[best], bills[worst]
    without_both = without_best.copy()
    without_both[worst] = bills[worst]
    return {"Held every day": per_year(market), "Without the best days": per_year(without_best),
            "Without the worst days": per_year(without_worst), "Without both": per_year(without_both)}


by_period = pd.DataFrame({
    "1926 to 2006": ten_days(market.loc[:"2006-12-31"], bills.loc[:"2006-12-31"]),
    "2007 to 2025": ten_days(market.loc["2007-01-01":], bills.loc["2007-01-01":]),
}).T

# three other markets in US dollars, from July 1990
by_market = {"United States": ten_days(market.loc["1990-07-02":], bills.loc["1990-07-02":])}
for region in ("Europe", "Japan", "Asia Pacific ex Japan"):
    data = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], region=region).loc["1990-07-02":"2025-12-31"]
    by_market[region] = ten_days(data["Mkt-RF"] + data["RF"], data["RF"])
by_market = pd.DataFrame(by_market).T
```
{% endcapture %}
{% include ft-chart.html id="mbd-checks" src="/assets/data/article-charts.json" label="Return per year without the ten best days, the ten worst days or both, in the US stock market before and after 2006, and in the United States, Europe, Japan and Asia Pacific ex Japan from July 1990 to December 2025" code=code_checks mcp="Using Kenneth French's daily market returns for Europe and Japan in US dollars, what was the compound return per year of each from July 1990 to December 2025, and what would it have been without its 10 best days, its 10 worst days, or both?" %}

**The best and worst days still came together after 2006.** Both up to 2006 and from 2007, leaving out the ten best and the ten worst days together gave slightly more than holding. Japan shows it most clearly. Its shares returned less than 3% a year in dollars from 1990, almost nothing without their ten best days, and about the same as holding without both.

Most brochures assume the money earns nothing on the missed days, while this test puts it in Treasury bills. Over a hundred years that hardly matters. What matters more is that every version assumes the investor is back the next day, and the seller above shows what happens when they come back later.

## What This Means for an Investment Policy

Staying invested remains the sensible default. The missing-the-best-days number is a weak argument for it, though, because it measures something no investor can do: miss a list of days picked afterwards. The fair test for a rule that steps out after a fall is to put it next to a fixed mix with the same average amount in shares, over a period with both rises and falls. On US data such a rule lowered the risk but added no return, and since 1987 it earned more than a percentage point a year less than holding.

For an investment policy I would draw two things from it. Decide in advance how much risk the portfolio carries and rebalance to it, so a bad week doesn't become a decision. And if the policy allows stepping out after a fall, write down when you go back in, because the cost came from the waiting: the longer the seller stayed out, the more it cost.

What would change my mind is a period in which the best days stop following the worst ones. In a hundred years of US data, and in Europe, Japan and the rest of Asia Pacific since 1990, they kept coming together.

### Data and method

**Source:** daily returns of the US stock market and of one-month Treasury bills from July 1926, and of the stock markets of Europe, Japan and Asia Pacific ex Japan from July 1990, all from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. All data runs to 31 December 2025.

**How the series is built:** French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The other markets are in US dollars. Until 1952 the exchange also traded on Saturdays, which are in the data as days of their own.

**What I did to it:** the best and worst days are ranked within the period or market tested, and on each day left out the money earns that day's Treasury bill rate, also for the other markets. Estrada used price returns and earned nothing on those days. The seller holds bills for 21 trading days after each close at least 3% lower than the day before, and a new fall during that time starts the month again. The share of ordinary days within a week of one of the 50 worst counts every trading day. I used French's data instead of the S&P 500 because the daily S&P 500 closes I could get for the 1930s contain pairs of days with errors of about 10%, which would land on the list of best and worst days.

**Limits:** returns are before costs, taxes and inflation. A seller would pay trading costs and, outside a pension or tax-free account, tax on the gains they take. Rankings of best and worst days come from the whole period, so the test shows what happened, not what anyone could have known.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Javier Estrada, [Black Swans and Market Timing: How Not to Generate Alpha](https://doi.org/10.3905/joi.2008.710917){:target="_blank"} (Journal of Investing, 2008), the test on the Dow and 15 markets. Javier Estrada, [Black Swans, Market Timing and the Dow](https://ideas.repec.org/a/taf/apeclt/v16y2009i11p1117-1121.html){:target="_blank"} (Applied Economics Letters, 2009), the Dow from 1900 in more detail. Kenneth French's [description of the market factor](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html){:target="_blank"}, on how the daily returns are built.

{% include ft-charts-script.html %}

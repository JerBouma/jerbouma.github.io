---
title: "Missing the Best Days in the Stock Market: What It Costs"
seo_title: "Missing the Best Days in the Stock Market: Tested Since 1926"
date: 2028-02-03 15:00:00 +0100
last_modified_at: 2028-02-03
permalink: /articles/missing-best-days
excerpt: "Without its ten best days since 1926, the US stock market returned 9.1% a year instead of 10.2%. Half of the best days came within a week of one of the worst, though, and without both it returned 10.4%."
description: "Missing the best days in the stock market, tested on US shares from 1926 to 2025: what ten days cost, why they came with the worst days, and what sellers missed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Fund companies like to show what an investor loses by missing the market's ten best days. The number is real, but it leaves out where those days came from. A hundred years of daily returns show what a seller actually missed."
key_points:
  - "From July 1926 to December 2025 the US stock market returned 10.2% a year with dividends. Without its ten best days it was 9.1%, and $100 grew to $585,000 instead of $1.6 million."
  - "Half of the 50 best days came within a week of one of the 50 worst, against 1.5% of ordinary days. Without the ten best and the ten worst days the return was 10.4%."
  - "An investor who stepped out for a month after every fall of 3% in a day missed nine of the ten best days and all ten worst. They earned 9.9% a year, and from 1987 they were 1.3 points a year behind holding."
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

Fund companies like to show what it costs to miss days like the first one. From July 1926 to December 2025 the US stock market returned 10.2% a year with dividends, and 9.1% without its ten best days. Does missing them really cost that much? Only for an investor who is out on the best days and still in on the worst ones, and the data shows how rarely that could happen. Half of the 50 best days came within a week of one of the 50 worst, and leaving out the ten best and the ten worst days together gives 10.4% a year, slightly more than holding.

None of this makes market timing a good idea. Staying invested is the sound default, because nobody can pick these days in advance. What the test shows is how little the famous number proves on its own, and what an investor who sold after a bad day really missed. It uses Kenneth French's daily returns of all US shares with dividends, 26,151 trading days from July 1926 to December 2025.

## Ten Days Out of 26,151 Cost a Ninth of the Return

Javier Estrada tested the idea on the Dow and 15 other markets in [Black Swans and Market Timing: How Not to Generate Alpha](https://doi.org/10.3905/joi.2008.710917){:target="_blank"} (Journal of Investing, 2008). On the Dow Jones Industrial Average from 1900 to 2006, $100 grew to $25,746. Without the ten best days it was $9,008, and without the ten worst $78,781. His conclusion was that the odds against successful timing are staggering. Here is the same test on the whole US market, with Treasury bills on the days left out:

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

**Without the ten best days the return fell to 9.1% a year from 10.2%.** Over a century that is a lot of money: $100 became $585,000 instead of $1.6 million. Without the ten worst days it became $5.0 million.

The second tab shows the kind of window fund companies tend to use, twenty years. From 2006 to 2025 the market returned 11.2% a year, and 6.8% without its ten best days, so the cost is four times as large. Ten days are a far bigger part of twenty years than of a hundred.

It also depends entirely on which days you leave out. When I left out ten days picked at random, 2,000 times over, the return barely moved from 10.2%. The whole cost comes from taking out exactly the best ten, a list you can only make afterwards.

## The Best Days Came in the Worst Weeks

Daily returns aren't spread evenly over time. [Volatility comes in clusters](/articles/volatility-clustering-garch): calm years with small moves, and short stretches in which large gains and large losses follow each other. That is where the extreme days of both kinds come from. Here are the 50 best and 50 worst days by year, with the crises marked:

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

**Half of the 50 best days came within five trading days of one of the 50 worst.** For an ordinary day that share is 1.5%. Thirty of the best days fell in the 1930s, during the Great Depression, and most of the rest in the crash of 1929, the financial crisis of 2008 and the pandemic of 2020.

The largest gain of all, 15.7%, came on 15 March 1933, the first trading day after [Roosevelt's bank holiday](/articles/bank-holiday-1933) closed every bank in the country. In March 2020, while the pandemic spread, the market fell 9.6%, rose 9.0% the next day and fell 12.0% on the trading day after that. And one of the best days of the whole period came in April 2025, a week after the United States announced broad new import tariffs, when the president paused most of them for 90 days.

The second tab sorts every day by how volatile the month before it was. Forty-eight of the 50 best days came in the most volatile tenth, and so did 37 of the 50 worst. By another measure, 76% of the best days came when the market stood below its [200-day moving average](/articles/200-day-moving-average), against 28% of all days. In other words, the best days belong to falling markets.

## A Seller Who Stepped Out After a Bad Day Missed Both

A real investor doesn't get to choose days from a list. Take one who sells after every day on which the market falls 3% or more and comes back a month later. That happened 280 times since 1926, and they were out of the market 12% of the time. Their account next to holding, and next to a fixed mix with the same 88% in shares:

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

**The seller missed nine of the ten best days and all ten of the worst, and earned 9.9% a year against 10.2%.** The best days came so soon after a large fall that someone who left after one was almost always still out. The same went for the worst days, which is why the gap is small. Their worst fall was 60% instead of 84%.

The split in the second tab matters more. Up to 1986 the seller was slightly ahead of holding, also after a cost of 0.1% per trade. From 1987, the year of the Black Monday crash, they earned 10.0% a year against 11.2%, and less than the fixed mix too. Neither gap is large enough to rule out chance, so the fair reading is that stepping out after a fall added no return. Waiting three months instead of one makes it worse: from 1987 that seller earned 7.3% a year. After a crash, the rebound came sooner than most sellers came back.

This matches what I found for [the 200-day moving average](/articles/200-day-moving-average). Stepping out after falls lowered the risk, but from the late 1980s it added no return, and the fixed mix gets the lower risk without a signal.

## The Shorter the Window, the Bigger the Cost Looks

The first trap is the window. Over a hundred years the ten best days cost 1.1 points a year, and from 2006 to 2025 they cost 4.3 points. The number in a brochure depends mostly on how short a period it was measured over and whether a crisis like 2008 or 2020 sits in it.

The second is the period after Estrada's sample, which ends in 2006. Ten days left out before and after, and in three other markets:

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

**From 2007 the ten best days cost 4.5 points a year, against 1.3 points before.** Leaving out both kinds of days still gave slightly more than holding in both periods, 10.2% against 10.1% up to 2006 and 11.3% against 10.9% after. The swings got wilder, but the best and worst days kept coming together.

The other markets show the same pattern. Japanese shares returned 2.8% a year in dollars from 1990, 0.3% without their ten best days and 2.7% without both. In Europe the numbers were 7.7%, 5.4% and 7.9%.

The third trap is what the missed days earn. The test puts the money in Treasury bills on those days, and most brochures assume it earns nothing. Over a hundred years that hardly matters, since ten days of interest are a rounding error. What matters more is that every version assumes the investor is back the next day, and the seller above shows what happens when they come back later.

## What This Means for an Investment Policy

Staying invested remains the sensible default. The missing-the-best-days number is a weak argument for it, though, because it measures something no investor can do: miss a list of days picked afterwards. The fair question for any rule that takes risk off after a fall is what it earns next to a fixed mix with the same share in shares, over a full cycle and after the rebound. On US data that rule lowered the risk and added no return, and from 1987 it was more than a point a year behind.

For an investment policy I would draw two things from it. Decide in advance how much risk the portfolio carries and rebalance to it, so a bad week doesn't become a decision. And if the policy allows a de-risking trigger, write down when you go back in, because the cost came from the waiting: a month out cost 1.3 points a year from 1987, three months nearly 4 points.

What would change my mind is a period in which the best days stop following the worst ones. In a hundred years of US data they kept coming together, and in Europe, Japan and the rest of Asia leaving out both kinds of days changed the return by less than half a point a year.

### Data and method

**Source:** daily returns of the US stock market and of one-month Treasury bills from July 1926, and of the stock markets of Europe, Japan and Asia Pacific ex Japan from July 1990, all from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. All data runs to 31 December 2025.

**How the series is built:** French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The other markets are in US dollars. Until 1952 the exchange also traded on Saturdays, which are in the data as days of their own.

**What I did to it:** the best and worst days are ranked within the period or market tested, and on each day left out the money earns that day's Treasury bill rate, also for the other markets. Estrada used price returns and earned nothing on those days. The seller holds bills for 21 trading days after each close at least 3% lower than the day before, and a new fall during that time starts the month again. The share of ordinary days within a week of one of the 50 worst counts every trading day. I used French's data instead of the S&P 500 because the daily S&P 500 closes I could get for the 1930s contain pairs of days with errors of about 10%, which would land on the list of best and worst days.

**Limits:** returns are before costs, taxes and inflation. A seller would pay trading costs and, outside a pension or tax-free account, tax on the gains they take. Rankings of best and worst days come from the whole period, so the test shows what happened, not what anyone could have known.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Javier Estrada, [Black Swans and Market Timing: How Not to Generate Alpha](https://doi.org/10.3905/joi.2008.710917){:target="_blank"} (Journal of Investing, 2008), the test on the Dow and 15 markets. Javier Estrada, [Black Swans, Market Timing and the Dow](https://ideas.repec.org/a/taf/apeclt/v16y2009i11p1117-1121.html){:target="_blank"} (Applied Economics Letters, 2009), the Dow from 1900 in more detail. Kenneth French's [description of the market factor](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html){:target="_blank"}, on how the daily returns are built.

{% include ft-charts-script.html %}

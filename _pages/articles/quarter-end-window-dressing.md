---
title: "Window Dressing at Quarter End: A Small-Stock Jump That Faded"
seo_title: "Quarter-End Window Dressing Tested: S&P 500 and Small Stocks"
date: 2037-03-31 15:00:00 +0200
last_modified_at: 2037-03-31
permalink: /articles/quarter-end-window-dressing
excerpt: "Small US companies used to jump on the last day of each quarter and give it back the next day, the mark of fund managers pushing up prices. That faded after 2002, and the S&P 500 as a whole never showed it."
description: "Quarter-end window dressing tested on the S&P 500 from 1953, small and large US companies from 1963 and three other regions to 2025: a small-stock jump that faded after 2002."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Fund managers are judged on the prices of the last day of the quarter, and a well-known study caught some of them pushing those prices up. The market as a whole never showed it, small companies did, until about 2002."
key_points:
  - "The S&P 500 did no better on the last day of a quarter than at the end of other months, from 1953 to 2025."
  - "From 1988 to 2002 small US companies beat large ones by about 0.7 percentage points on the last day of a quarter, and lost almost all of it on the next day."
  - "After 2002 that jump faded, and outside the US no region showed both the jump and the fall."
cover:
  image: /assets/images/articles/quarter-end-window-dressing/cover.jpg
  alt: "Black-and-white photograph of a 1920s shop window in Berlin with a mannequin in a long tweed coat and cap holding a walking stick, next to a draped display of scarves, shirts and fabrics."
  credit: "Window display at the Herrmann Gerson fashion house, Berlin, before 1927, from Benno Marcus, Großes Textil-Handbuch, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Stillebendekoration_im_Hause_Herrmann_Gerson,_Berlin._Chefdekoration_von_Grabla.jpg"
  position: "50% 30%"
  creator: "Unknown author"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1988 to 2002 small US companies had a remarkably good day at the end of every quarter. On the last trading day of March, June, September and December they beat the S&P 500 by almost three quarters of a percentage point, which is a lot for a single day, and on the next day they lost almost all of it again.

Do share prices get a push at the end of a quarter, when fund managers tidy up the portfolios they are about to report? For the market as a whole they didn't: the S&P 500 did no better on that day than at the end of other months. Small companies did get a push, but only until about 2002, the year a well-known study described it. That matters to anyone who compares funds, because a return measured to a quarter-end price can hold a bump that is gone a day later.

The textbook says that a price jump anyone can predict should be traded away, and this test looks at whether that happened. It is about a few days around the end of each quarter, so it says nothing about whether small companies earn more over the long run, and nothing in it argues against holding shares. I use the daily prices of the S&P 500 from 1953 and of the Russell 2000, an index of small US companies, from 1987, and Kenneth French's returns of small and large companies in the US from 1963 and in three other regions from 1990, all to December 2025.

## The S&P 500's Quarter-End Day Was Ordinary

Window dressing comes in two versions. In 1991 Josef Lakonishok, Andrei Shleifer, Richard Thaler and Robert Vishny found in the trades of 769 pension funds that managers sold their worst shares before the quarter's report, so the client saw a portfolio of winners.[^lstv91] In 2002 Mark Carhart, Ron Kaniel, David Musto and Adam Reed showed the second version: some mutual fund managers bought more of what they already held in the last minutes of the quarter, which lifted those prices and the fund's reported return.[^ckmr02] If either moved the whole market, the S&P 500 would rise more on the last day of a quarter than at the end of other months:

{% capture code_index %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1952-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=None)

daily = toolkit.get_historical_data(period="daily")["Return"].squeeze()
daily.index = daily.index.to_timestamp()
daily = daily.loc["1953-01-01":"2025-12-31"]

# the last trading day of each month, split into quarter-ends (March, June, September, December) and other months
last_day = daily.groupby(daily.index.to_period("M")).tail(1)
quarter = last_day.index.month.isin([3, 6, 9, 12])
period = pd.cut(last_day.index.year, [1952, 1990, 2002, 2025], labels=["1953 to 1990", "1991 to 2002", "2003 to 2025"])
result = pd.DataFrame({
    "Last day of a quarter": last_day[quarter].groupby(period[quarter]).mean(),
    "Last day of other months": last_day[~quarter].groupby(period[~quarter]).mean(),
})
print(result, last_day[quarter].mean(), last_day[~quarter].mean())
```
{% endcapture %}
{% include ft-chart.html id="qed-index" src="/assets/data/article-charts.json" label="S&P 500 average return on the last trading day of the quarter and of other months, 1953 to 1990, 1991 to 2002 and 2003 to 2025" code=code_index mcp="Using the daily returns of the S&P 500 index ^GSPC from Yahoo Finance from 1953 to December 2025, what was the average return on the last trading day of March, June, September and December against the last trading day of the other months, for 1953 to 1990, 1991 to 2002 and 2003 to 2025?" %}

**From 1953 to 2025 the S&P 500 did no better on the last day of a quarter than on the last day of other months, and the small difference could simply be chance.**

That fits with where the trades go. Selling losers and buying winners moves money from one share to another, not into the market. The managers who pushed up prices did it where a small purchase moves the price most, in small companies, and those barely count in an index weighted by size.

## Small Companies Jumped, Then Gave It Back

Carhart and his co-authors estimated that the last-minute buying added about 0.5% a year to the reported return of funds of large companies and well over 2% for funds of small ones. If that was real, small companies should beat large ones on the last day of a quarter and lose that lead again on the next day. So I compared the Russell 2000 with the S&P 500 on the days around the end of each month:

{% capture code_days %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^RUT", "^GSPC"], start_date="1987-09-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=None)

daily = toolkit.get_historical_data(period="daily")["Return"]
daily.index = daily.index.to_timestamp()
gap = (daily["^RUT"] - daily["^GSPC"]).loc["1987-09-11":"2025-12-31"].dropna()

# number the days around each month end: 0 is the last trading day, -1 to -4 before it, 1 to 5 the next month's first days
month = gap.index.to_period("M")
from_end = gap.groupby(month).cumcount(ascending=False)
from_start = gap.groupby(month).cumcount()
day = np.where(from_start < 5, from_start + 1, np.where(from_end < 5, -from_end, np.nan))
ending = pd.PeriodIndex(np.where(from_start < 5, month - 1, month), freq="M")  # the month that ends
frame = pd.DataFrame({"gap": gap.values, "day": day, "year": ending.year, "quarter": ending.month.isin([3, 6, 9, 12])}, index=gap.index)

for start, end in [(1988, 2002), (2003, 2025)]:
    window = frame[(frame["year"] >= start) & (frame["year"] <= end)]
    print(window.groupby(["day", "quarter"])["gap"].mean().unstack())
```
{% endcapture %}
{% include ft-chart.html id="qed-days" src="/assets/data/article-charts.json" label="Russell 2000 minus S&P 500 average daily return on the five days before and after the end of a quarter and of other months, 1988 to 2002 and 2003 to 2025" code=code_days mcp="Using the daily returns of the Russell 2000 ^RUT and the S&P 500 ^GSPC from Yahoo Finance, what was the average daily return of the Russell 2000 minus the S&P 500 on the last trading day of March, June, September and December and on the first trading day after it, against the same days at the end of other months, for 1988 to 2002 and 2003 to 2025?" %}

**From 1988 to 2002 small companies beat large ones by about 0.7 percentage points on the average last day of a quarter, and lost almost all of it on the next day.**

At the end of other months the lead on the last day was far smaller, so the jump belonged to the quarter-end. Both the jump and the fall are far too large to be chance. Together they look like what the study described: a price pushed up for one closing print, which falls back once nobody is buying anymore. From 2003 to 2025 the jump and the fall are both gone.

## The Jump Faded After 2002

Fama and French's small-minus-big factor, the daily return of small US companies minus large ones, goes back to 1963, so it can show when the jump came and when it went:

{% capture code_trend %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1963-07-01", end_date="2025-12-31", rounding=None)

smb = toolkit.performance.get_factor_returns(["SMB"]).squeeze()
smb.index = smb.index.to_timestamp()

last_day = smb.groupby(smb.index.to_period("M")).tail(1)
quarter = last_day.index.month.isin([3, 6, 9, 12])

# the average over the five years to each year, quarter-ends and other month-ends apart
lines = {}
for year in range(1967, 2026):
    window = (last_day.index.year > year - 5) & (last_day.index.year <= year)
    lines[year] = {"Last day of a quarter": last_day[window & quarter].mean(), "Last day of other months": last_day[window & ~quarter].mean()}
lines = pd.DataFrame(lines).T
```
{% endcapture %}
{% include ft-chart.html id="qed-trend" src="/assets/data/article-charts.json" label="Small minus large US companies on the last trading day of quarter months and of other months, five-year averages, 1967 to 2025" code=code_trend mcp="Using Fama and French's daily small-minus-big factor SMB for the United States from 1963 to December 2025, what was its average return on the last trading day of March, June, September and December and on the last trading day of the other months, over the five years to each year from 1967?" %}

**In the 1990s small companies beat large ones by more than three quarters of a percentage point on the average last day of a quarter, and after 2002 by almost nothing.**

Quarter-ends were already good days for small companies before 1990. In those years, however, they didn't give the lead back the next day, so that period lacks the mark of prices being pushed up. The drop after 2002 is too large to be chance.

The study came out in April 2002. Itzhak Ben-David and his co-authors later found the same pattern, at a smaller size, in the shares held by hedge funds from 2000 to 2010, and a follow-up by Xinyu Cui and Olga Kolokolova found no sign of it from 2011 to 2019.[^bdflm13] Whether the publicity, more attention from regulators or cheaper and faster trading ended it, the data can't tell, as it only shows the timing.

## Only the US Showed the Jump and the Fall

Fund managers in Europe and Asia are judged on quarter-end prices too, so the same push could show there. Fama and French build the same small-minus-big factor for three other regions from 1990, in US dollars:

{% capture code_regions %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-07-01", end_date="2025-12-31", rounding=None)

result = {}
for region in ["United States", "Europe", "Japan", "Asia Pacific ex Japan"]:
    smb = toolkit.performance.get_factor_returns(["SMB"], region=region).squeeze()
    smb.index = smb.index.to_timestamp()
    last_day = smb.groupby(smb.index.to_period("M")).tail(1)
    quarter = last_day.index.month.isin([3, 6, 9, 12])
    result[region] = {"Last day of a quarter": last_day[quarter].mean(), "Last day of other months": last_day[~quarter].mean()}
result = pd.DataFrame(result).T
```
{% endcapture %}
{% include ft-chart.html id="qed-regions" src="/assets/data/article-charts.json" label="Small minus large companies on the last trading day of quarter months and of other months in the United States, Europe, Japan and Asia Pacific ex Japan, 1990 to 2025" code=code_regions mcp="Using Fama and French's daily small-minus-big factor SMB for the United States, Europe, Japan and Asia Pacific ex Japan from July 1990 to December 2025, what was its average return on the last trading day of March, June, September and December against the last trading day of the other months?" %}

**In Europe small companies did about as well on the last day of a quarter as on the last day of other months.**

Outside the US small companies did well at the end of every month, a turn-of-the-month pattern that has [an article of its own](/articles/turn-of-the-month-effect), but quarter-ends added little to it. In Japan the extra lead at quarter-ends could simply be chance. Asia Pacific ex Japan, which is mostly Australia and Hong Kong, does show a larger lead at quarter-ends, but small companies there kept doing well on the next day, so nothing was given back. Only the US shows both the jump and the fall that the study's explanation needs.

## Selling Losers Left Only a Faint Trace

The first version, selling the shares that did badly before the report, should show up in the momentum factor. That is the return of the shares that rose most over the past year minus those that fell most. If managers dump losers and buy winners in the last week of a quarter, the winners should do better than usual in that week. I leave December out, because investors sell losers before the year ends to book a tax loss, whatever fund managers report:

{% capture code_momentum %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-01-01", end_date="2025-12-31", rounding=None)

mom = toolkit.performance.get_factor_returns(["MOM"]).squeeze()
mom.index = mom.index.to_timestamp()
mom = mom.loc["1927-01-01":"2025-12-31"]

# the compound return over the last five trading days of each month
last_week = mom.groupby(mom.index.to_period("M")).apply(lambda r: (1 + r.tail(5)).prod() - 1)
month = last_week.index.month
period = pd.cut(last_week.index.year, [1926, 1990, 2002, 2025], labels=["1927 to 1990", "1991 to 2002", "2003 to 2025"])
result = pd.DataFrame({
    "Last week of March, June, September": last_week[month.isin([3, 6, 9])].groupby(period[month.isin([3, 6, 9])]).mean(),
    "Last week of other months": last_week[~month.isin([3, 6, 9, 12])].groupby(period[~month.isin([3, 6, 9, 12])]).mean(),
})
```
{% endcapture %}
{% include ft-chart.html id="qed-momentum" src="/assets/data/article-charts.json" label="Momentum factor return over the last five trading days of March, June and September and of other months, 1927 to 1990, 1991 to 2002 and 2003 to 2025" code=code_momentum mcp="Using Fama and French's daily US momentum factor from 1927 to December 2025, what was its average compound return over the last five trading days of March, June and September against the last five trading days of the months that don't end a quarter, for 1927 to 1990, 1991 to 2002 and 2003 to 2025?" %}

**Up to 2002 the last week of a quarter was no better for past winners than the last week of other months.**

After 2002 the winners did gain more in the last week of a quarter. Most of that comes from the financial crisis of 2008 and 2009, when the momentum factor swung hard, and without those two years the difference could simply be chance. So there is no steady sign that selling losers moved prices, even though the trades Lakonishok and his co-authors saw were real.

## June and December Don't Explain It

Two months could fake a quarter-end jump. In June FTSE Russell rebuilt its US indices every year, which made small companies trade heavily at the end of the month, and in December small companies are lifted by the turn of the year. So I left both months out and also measured the jump over different days:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-12-01", end_date="2025-12-31", rounding=None)

smb = toolkit.performance.get_factor_returns(["SMB"]).squeeze()
smb.index = smb.index.to_timestamp()

month = smb.index.to_period("M")
from_end = smb.groupby(month).cumcount(ascending=False)
from_start = smb.groupby(month).cumcount()
day = np.where(from_start == 0, 1, np.where(from_end <= 1, -from_end, np.nan))  # day before (-1), last day (0), next day (1)
ending = pd.PeriodIndex(np.where(from_start == 0, month - 1, month), freq="M")  # the month that ends
frame = pd.DataFrame({"r": smb.values, "day": day, "year": ending.year, "month": ending.month}, index=smb.index).dropna()


def gap(window, days, months=(3, 6, 9, 12)):
    """Compound return over the given days at quarter-ends minus at the end of other months."""
    total = window[window["day"].isin(days)].groupby(["year", "month"])["r"].apply(lambda r: (1 + r).prod() - 1).reset_index()
    return total[total["month"].isin(months)]["r"].mean() - total[~total["month"].isin([3, 6, 9, 12])]["r"].mean()


checks = {}
for start, end in [(1991, 2002), (2003, 2025)]:
    window = frame[(frame["year"] >= start) & (frame["year"] <= end)]
    checks[f"{start} to {end}"] = {
        "Last day": gap(window, [0]),
        "Last day, March and September only": gap(window, [0], months=(3, 9)),
        "Last two days": gap(window, [-1, 0]),
        "Last day and next day together": gap(window, [0, 1]),
    }
checks = pd.DataFrame(checks)
```
{% endcapture %}
{% include ft-chart.html id="qed-checks" src="/assets/data/article-charts.json" label="Small minus large companies at quarter-ends minus at other month-ends: last day, March and September only, last two days, and last and next day together, 1991 to 2002 and 2003 to 2025" code=code_checks mcp="Using Fama and French's daily small-minus-big factor SMB for the United States from 1991 to December 2025, how much higher was its return at the end of a quarter than at the end of other months, on the last trading day, on the last day of March and September only, over the last two trading days, and over the last day and the next day together, for 1991 to 2002 and 2003 to 2025?" %}

**With June and December left out, the last day of March and September still gave small companies about half a percentage point more than other month-ends from 1991 to 2002.**

That rules out the index rebuild and the turn of the year as the cause. Taking the last day and the next day together, only a small part of it was left, because the next day took most of it back.

After 2002 the last day alone shows nothing, but over the last two days of a quarter small companies still did a little better than at other month-ends, by more than chance would give. There was no clear fall on the next day, so this isn't the old pattern, and my reading is that a smaller part of the quarter-end buying moved a day earlier. French's factor is rebalanced every day and can't be bought at its closing prices, so nobody earned these returns: they only measure the pattern.

## What This Means for Performance Measurement

The S&P 500 did no better on the last day of a quarter than at the end of other months, so the market as a whole gives no reason to time purchases or rebalancing around the quarter-end. Small companies did show a pattern: up to 2002 they jumped on the last day of each quarter and gave it back the next day, the mark of prices pushed up for the report. That jump faded after 2002 and never showed in Europe or Japan.

For a professional the lesson is in how returns are measured. A fund of small or thinly traded shares that is judged on its quarter-end price can show a return that is partly gone a day later, and in the 1990s that was large enough to change a ranking. Checking the return against the next day's price, or against an average of the days around the quarter-end, takes that out. What would bring the old reading back is a quarter-end jump in small companies that again reverses the next day, for several years in a row.

[^lstv91]: [Josef Lakonishok, Andrei Shleifer, Richard Thaler and Robert Vishny, Window Dressing by Pension Fund Managers, NBER Working Paper 3617, 1991, published in the American Economic Review Papers and Proceedings](https://www.nber.org/papers/w3617){:target="_blank"}
[^ckmr02]: [Mark Carhart, Ron Kaniel, David Musto and Adam Reed, Leaning for the Tape: Evidence of Gaming Behavior in Equity Mutual Funds, Journal of Finance, 2002](https://doi.org/10.1111/1540-6261.00438){:target="_blank"}
[^bdflm13]: [Itzhak Ben-David, Francesco Franzoni, Augustin Landier and Rabih Moussawi, Do Hedge Funds Manipulate Stock Prices?, Journal of Finance, 2013](https://doi.org/10.1111/jofi.12062){:target="_blank"}

### Data and method

**Source:** the daily closing prices of the S&P 500 from January 1953 and the Russell 2000 from September 1987, to December 2025, via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep. The daily Fama/French research factors for the United States (small minus big from July 1963, momentum from November 1926, the market from July 1926) and for Europe, Japan and Asia Pacific ex Japan (from July 1990) from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, to December 2025.

**How the series is built:** the index returns are daily price changes without dividends. Small minus big is the return of small companies minus large ones, sorted on market value, and momentum the return of the shares that rose most over the past year, leaving out the last month, minus those that fell most, both from all US shares on the NYSE, AMEX and NASDAQ, and the regional factors from each region's developed markets in US dollars.

**What I did to it:** the last trading day of each month is the last day with a price. The days after a quarter-end are the first trading days of January, April, July and October, counted with the quarter and the year that ends. The S&P 500 test starts in 1953 because the New York Stock Exchange traded on Saturdays until 1952 and the Yahoo Finance history has none. I compared quarter-ends with the ends of the other eight months with a t-value that allows for different variances, and the change after 2002 with a regression with robust standard errors, and call a result too large to be chance from a t-value of 2; the t-values are in the charts' notes. In the momentum test December is left out of the quarter-ends.

**Limits:** the indices and factors blend all small companies, while the study looked at the shares held by funds with the most reason to lift their quarter-end price, so this is a weaker test than theirs. Several windows and splits were tried, which makes a single gap that just clears the bar less convincing. The returns are before costs and taxes, and the factors can't be bought at their closing levels.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Xinyu Cui and Olga Kolokolova, [Do Hedge Funds Still Manipulate Stock Prices?](https://doi.org/10.2139/ssrn.3836186){:target="_blank"} (working paper, 2021), on why the quarter-end pattern in hedge fund holdings faded after 2010. David Musto, [Portfolio Disclosures and Year-End Price Shifts](https://doi.org/10.1111/j.1540-6261.1997.tb01121.x){:target="_blank"} (Journal of Finance, 1997), on how disclosure dates move the prices of money market instruments.

{% include ft-charts-script.html %}

---
title: "Window Dressing at Quarter End: A Small-Stock Jump That Faded"
seo_title: "Quarter-End Window Dressing Tested: S&P 500 and Small Stocks"
date: 2037-03-31 15:00:00 +0200
last_modified_at: 2037-03-31
permalink: /articles/quarter-end-window-dressing
excerpt: "From 1988 to 2002 small US companies beat the S&P 500 by about 0.7 percentage points on the last day of each quarter and gave it back the next day. From 2003 to 2025 that jump was gone, and the S&P 500 itself never showed one."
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
  - "From 1988 to 2002 the Russell 2000 beat the S&P 500 by 0.73 percentage points on the average last trading day of a quarter, and fell 0.68 points behind it on the next day."
  - "From 2003 to 2025 the jump was gone: small companies did no better on the last day of a quarter than on the last day of other months."
  - "The S&P 500 itself never rose more on the last day of a quarter than on other month-ends, from 1953 to 2025, and the jump didn't show in Europe or Japan."
cover:
  image: /assets/images/articles/quarter-end-window-dressing/cover.jpg
  alt: "Black-and-white photograph of a 1920s shop window in Berlin with a mannequin in a long tweed coat and cap holding a walking stick, next to a draped display of scarves, shirts and fabrics."
  credit: "Window display at the Herrmann Gerson fashion house, Berlin, before 1927, from Benno Marcus, Großes Textil-Handbuch, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Stillebendekoration_im_Hause_Herrmann_Gerson,_Berlin._Chefdekoration_von_Grabla.jpg"
  position: "50% 30%"
  creator: "Unknown author"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1988 to 2002 the Russell 2000, an index of small US companies, beat the S&P 500 by 0.73 percentage points on the average last trading day of a quarter. On the first trading day of the next quarter it fell behind by almost as much.

Do share prices get a push at the end of a quarter, when fund managers tidy up the portfolios they are about to report? For the market as a whole they didn't: from 1953 to 2025 the S&P 500 did no better on the last day of a quarter than on the last day of other months. Small companies did get a push, which they gave back the next day, but only up to about 2002, the year a study described exactly this. A return measured to a quarter-end close can hold a price bump that is gone a day later, and that matters to anyone who compares fund returns.

The textbook says prices reflect what is known, so a jump that anyone can predict should be traded away, and that over time shares earn more than cash for the risk they carry. This test is about a few days around the end of each quarter. It doesn't test whether small companies earn more over the long run, and nothing in it argues against holding shares. I use the daily closing prices of the S&P 500 from 1953 and the Russell 2000 from 1987, Kenneth French's returns of small and large companies in the US from 1963 and in three other regions from 1990, all to December 2025.

## The S&P 500's Quarter-End Day Was Ordinary

Window dressing has two versions. The first is the one Josef Lakonishok, Andrei Shleifer, Richard Thaler and Robert Vishny found in 1991 in the trades of 769 pension funds: managers sold the shares that had done badly before the quarter's report, most of all in the last quarter of the year, so the client sees a portfolio of winners.[^lstv91] The second is pushing up the prices of what you already hold. Mark Carhart, Ron Kaniel, David Musto and Adam Reed showed in 2002 that some mutual fund managers bought more of their own holdings in the last minutes of the quarter, which lifted the fund's reported return.[^ckmr02] Either way, if it moves the market, the S&P 500 should do well on the last day of a quarter. It didn't:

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

**From 1953 to 2025 the S&P 500 rose 0.04% on the average last day of a quarter and 0.09% on the last day of other months, a gap that could simply be chance.**

In no period did the quarter-end day stand out, which fits with where the trades go. Selling losers and buying winners moves money between shares, not into the market, and the funds that pushed up prices did it in the shares where a small purchase moves the price most. Those are small companies, which barely count in an index weighted by size.

## Small Companies Jumped, Then Gave It Back

Carhart and his co-authors estimated that the extra return from these last-minute purchases was about 0.5% a year for funds of large companies and well over 2% for funds of small ones. If that was real, small companies should beat large ones on the last day of each quarter and lose that lead again on the first day of the next. The Russell 2000 against the S&P 500 shows exactly that up to 2002:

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

**From 1988 to 2002 the Russell 2000 beat the S&P 500 by 0.73 percentage points on the average last day of a quarter, and fell 0.68 points behind it on the next day.**

On the last day of other months the gap was about 0.1 points, so the jump belonged to the quarter-end. The size of the jump and of the fall the next morning are both far too large to be chance, and together they look like what the study described: a price that was pushed up for one closing print and then fell back once nobody was buying anymore. On the other days around the turn of the month the differences were far smaller. In the second tab, for 2003 to 2025, the jump and the fall are gone.

## The Jump Faded After 2002

Fama and French's small-minus-big factor, the return of small US companies minus large ones, goes back to 1963 and shows when the jump came and went. Over the five years to each year, small companies did this on the last day of a quarter and on the last day of other months:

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

**From 1991 to 2002 small companies beat large ones by 0.83% on the average last day of a quarter, and from 2003 to 2025 by 0.01%.**

Quarter-ends were good days for small companies from the 1960s, and from 1963 to 1990 they beat large ones by about a quarter of a percentage point on the last day of a quarter. But in those years they didn't give it back the next day outside January, so that period doesn't carry the full mark of prices being pushed up. The jump grew through the 1990s, when it came with the fall the next day, and the change after 2002 is too large to be chance, wherever between 2000 and 2004 the split is put.

The study came out in April 2002. Itzhak Ben-David and his co-authors later found the same pattern in the shares held by hedge funds from 2000 to 2010, at a smaller size, and a follow-up by Xinyu Cui and Olga Kolokolova found no sign of it from 2011 to 2019.[^bdflm13] Did the publicity, more attention from regulators or cheaper and faster trading end it? The data shows the timing, not the cause.

## Outside the US, Quarter-Ends Looked Like Other Month-Ends

Fund managers in Europe and Asia are also judged on quarter-end prices, so the same push could show there. Fama and French build the same small-minus-big factor for other regions from 1990, in US dollars, and on the last day of the month it did this:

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

**From 1990 to 2025 small companies in Europe beat large ones by 0.14% on the last day of a quarter and by 0.11% on the last day of other months, about the same.**

Outside the US small companies did well at the end of every month, a turn-of-the-month pattern that has [an article of its own](/articles/turn-of-the-month-effect), but quarter-ends added little. Japan's gap could simply be chance. Asia Pacific ex Japan, which is mostly Australia and Hong Kong, does show a larger lead on quarter-ends, but small companies there did better on the next day too, so nothing was given back. Only the US shows both the jump and the fall that the study's explanation needs.

## Selling Losers Left Only a Faint Trace

The first version, selling the shares that did badly before the report, should show up in the momentum factor: the return of shares that rose most over the past year minus those that fell most. If managers dump losers and buy winners in the last week of a quarter, winners should beat losers by more in that week. I leave December out, because selling losers to book a tax loss before the year ends, and their rebound in January, drive that week whatever fund managers report:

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

**Up to 2002 the last week of a quarter was no better for winners over losers than the last week of other months.**

From 2003 to 2025 winners did beat losers by more in the last week of a quarter, by 0.6% against a small loss in other months. But most of that comes from the financial crisis of 2008 and 2009, when the momentum factor swung hard, and without those two years the gap could simply be chance. From 2013 to 2025 it could be chance as well. So there is no steady sign that selling losers before the report moved prices, even though the trades Lakonishok and his co-authors saw were real.

## June and December Don't Explain It

Two months could fake a quarter-end jump. In June FTSE Russell rebuilt its US indices every year of this period, which made small companies trade heavily at the end of the month, and in December small companies are lifted by the turn of the year. Leaving both out, and measuring the jump in two other ways, gives this:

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

So the jump wasn't an index rebuild or a year-end effect. The last bar shows the other side: over the last day and the next day together, only about a fifth of the jump was left from 1991 to 2002, because the next day took most of it back.

The second trap is the window. On the last day alone the jump is gone after 2002, but over the last two days small companies still did about a quarter of a point better at quarter-ends than at other month-ends from 2003 to 2025, a gap too large to be chance. It came without a clear fall on the next day, so it isn't the old pattern, and my reading is that a smaller part of the quarter-end buying moved a day earlier. Next to that, French's factor is a long-short portfolio rebalanced every day, which nobody could buy at those closing prices, so these are measurements of the pattern, not returns anyone earned from it.

## What This Means for Performance Measurement

The S&P 500 did no better on the last day of a quarter than on other month-ends from 1953 to 2025, so the market as a whole gives no reason to time purchases or rebalancing around the quarter-end. Small companies did show a pattern: from 1988 to 2002 they jumped on the last day of each quarter and gave it back the next day, the mark of prices pushed up for the report. That jump faded after 2002 and didn't show in Europe or Japan.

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

---
title: "Small Caps After Recessions: Ahead in 14 of 16 Recoveries"
seo_title: "Small Caps After Recessions: US Data Since 1926"
date: 2034-08-01 15:00:00 +0200
last_modified_at: 2034-08-01
permalink: /articles/small-caps-after-recessions
excerpt: "In the year after 14 of the 16 US recessions since 1926, small shares beat large ones, typically by about 8 percentage points. Since 1981 they are the only years in which small shares earned more, but the end of a recession is announced long after it."
description: "Do small caps lead after recessions? Since 1926, US small shares beat large ones in the year after 14 of 16 recessions, mostly before the NBER announced the end."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Small companies borrow on worse terms and are hit harder by tight credit in a downturn, so they should have the most to gain when it ends. I tested that on every US recession since 1926."
key_points:
  - "In the 12 months after 14 of the 16 US recessions since 1926, small shares beat large ones, typically by about 8 percentage points, while in an ordinary year they are ahead about half the time."
  - "Before 1981 small shares also earned more in ordinary years. Since then the whole size premium came in the year after a recession, and in the other months small shares trailed."
  - "The end of a recession is dated 8 to 21 months later, and in the year after the announcement small shares trailed in four of six cases since 1980."
cover:
  image: /assets/images/articles/small-caps-after-recessions/cover.jpg
  alt: "Black-and-white photo of a large ocean liner with three funnels sailing along a wide river, a small tugboat near its stern on the right, and the heads of a crowd on a pier at the bottom edge."
  credit: "Normandie, North River, Manhattan, from Pier 88, Berenice Abbott, 1938, public domain (New York Public Library via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Normandie,_North_River,_Manhattan,_from_Pier_88,_French_Line,_Manhattan_(NYPL_b13668355-482604).jpg"
  position: "50% 20%"
  creator: "Berenice Abbott"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the 12 months after the US recession of 2020 ended in April, small US shares returned about 90% and large ones about 56%. The recession lasted two months, the shortest on record, and the recovery from it was led by small companies.

Is that the rule after a recession? In the United States since 1926 it mostly is. In the year after 14 of the 16 recessions small shares beat large ones, typically by about 8 percentage points, while in an ordinary year they are ahead only about half the time. Before 1981 small shares also earned more in ordinary years, but since then the year after a recession is the only time they did. That matters for anyone who holds small companies for their long-run premium, because the premium turns out to be a bet on the recovery. I use Kenneth French's US portfolios of small and large shares from July 1926 to December 2025 and the recession dates of the National Bureau of Economic Research (NBER). Whether small shares earned more at all is in [the small-cap effect](/articles/small-cap-effect).

## Small Firms Should Feel the Cycle More

Rolf Banz found in 1981 that the smallest companies on the New York Stock Exchange had earned more than their market risk could explain. Gabriel Perez-Quiros and Allan Timmermann gave a reason why that extra return should depend on the business cycle. In [Firm Size and Cyclical Variations in Stock Returns](https://doi.org/10.1111/0022-1082.00246){:target="_blank"} (2000) they argued that small firms with little collateral are hit harder when credit gets tight in a recession, and they found that small firms' risk changes the most between recessions and expansions. If that risk falls away when a recession ends, small shares should do best in the recovery.

Around the end of a typical recession, small and large shares fell about as much and then parted ways:

{% capture code_path %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None)
economics = Economics(start_date="1926-01-01", end_date="2025-12-31")

# Kenneth French's six portfolios on size and book-to-market, compounded to months
six = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
six.index = pd.PeriodIndex(six.index.astype(str), freq="M")
small = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1)
large = six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)

# the NBER recession months, and the last month of each recession (the trough)
recession = economics.get_recession_indicator()["United States"]
recession.index = recession.index.asfreq("M")
recession = recession.loc["1926-07":"2025-12"]
troughs = recession.index[(recession == 1) & (recession.shift(-1) == 0)]

# each recession from 12 months before to 24 months after its trough, trough month = 100
paths = {"Small shares": [], "Large shares": []}
for trough in troughs:
    for name, series in [("Small shares", small), ("Large shares", large)]:
        level = np.r_[1.0, (1 + series.loc[trough - 11 : trough + 24]).cumprod().values]
        paths[name].append(level / level[12] * 100)

median_path = pd.DataFrame({name: np.median(values, axis=0) for name, values in paths.items()}, index=range(-12, 25))
print(median_path.round(1))
```
{% endcapture %}
{% include ft-chart.html id="sar-path" src="/assets/data/article-charts.json" label="Median total return of small and large US shares from 12 months before to 24 months after the end of 16 recessions since 1927" code=code_path mcp="Using Kenneth French's six US portfolios on size and book-to-market (value-weighted, monthly) and the NBER recession indicator, take the average of the three small and of the three big portfolios. For each recession trough from 1927 to 2020, what was the cumulative return of small and of large shares from 12 months before to 24 months after the trough month?" %}

**A year after the end of the median recession, small shares were up about 33% and large ones about 20%.** In the recession itself the two were close: small shares did worse in 10 of the 16, but over all 16 by less than a point on average. So the theory holds for the way out more than for the way down: small shares climbed faster out of recessions, while they hardly fell harder in them.

The lead did not last. By the second year after the trough the two lines had almost come together again.

## Small Shares Led in 14 of 16 Recoveries

The median can hide a few large cases. Recession by recession, small shares did better in the first year after the trough almost every time:

{% capture code_each %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None)
economics = Economics(start_date="1926-01-01", end_date="2025-12-31")

six = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
six.index = pd.PeriodIndex(six.index.astype(str), freq="M")
small = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1)
large = six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)

recession = economics.get_recession_indicator()["United States"]
recession.index = recession.index.asfreq("M")
recession = recession.loc["1926-07":"2025-12"]
troughs = recession.index[(recession == 1) & (recession.shift(-1) == 0)]


def grow(series, start, end):
    return (1 + series.loc[start:end]).prod() - 1


# the lead of small over large shares in the first and second year after each trough
lead = pd.DataFrame({
    "First year": [grow(small, t + 1, t + 12) - grow(large, t + 1, t + 12) for t in troughs],
    "Second year": [grow(small, t + 13, t + 24) - grow(large, t + 13, t + 24) for t in troughs],
}, index=[t.strftime("%b %Y") for t in troughs])

# the same lead over every 12 months since July 1926
every = ((1 + small).rolling(12).apply(pd.Series.prod) - (1 + large).rolling(12).apply(pd.Series.prod)).dropna()
print(lead.round(3))
print("Ahead after a trough:", (lead["First year"] > 0).sum(), "of", len(lead), "Any 12 months:", round((every > 0).mean(), 2))
print("Typical lead:", round(lead["First year"].median(), 3), "Average:", round(lead["First year"].mean(), 3), "Without 1933:", round(lead["First year"].drop("Mar 1933").mean(), 3))
```
{% endcapture %}
{% include ft-chart.html id="sar-each" src="/assets/data/article-charts.json" label="Return of small minus large US shares in the first and second year after each NBER recession trough since 1927" code=code_each mcp="Using Kenneth French's six US portfolios on size and book-to-market (value-weighted, monthly) and the NBER recession indicator, what was the return of the three small portfolios minus the three big ones in the 12 months after each recession trough from 1927 to 2020, and in months 13 to 24 after it?" %}

**Small shares were ahead in the year after 14 of the 16 recessions, by about 8 percentage points in the typical case.** Over any 12 months since 1926 they were ahead about half the time, with a typical lead close to zero. A run of 14 out of 16 is too regular to be chance. In the two exceptions, after 1938 and 1961, small shares trailed by two to three points.

One year stands far above the rest. In the 12 months after March 1933, when the Great Depression reached its low and Franklin Roosevelt took office, small shares more than tripled and large ones more than doubled. That one case lifts the average lead to about 15 points, which is why I use the typical one.

In the second year the pattern turned: small shares were ahead in only 6 of the 16.

## More Than a Bet on the Market

A simpler reading is that small shares move more with the market, and markets rise after recessions. That explains only part of it:

{% capture code_market %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None)
economics = Economics(start_date="1926-01-01", end_date="2025-12-31")

six = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
six.index = pd.PeriodIndex(six.index.astype(str), freq="M")
small = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1)
large = six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)

# the whole US market, with dividends
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
factors.index = pd.PeriodIndex(factors.index.astype(str), freq="M")
market = factors["Mkt-RF"] + factors["RF"]

recession = economics.get_recession_indicator()["United States"]
recession.index = recession.index.asfreq("M")
recession = recession.loc["1926-07":"2025-12"]
troughs = recession.index[(recession == 1) & (recession.shift(-1) == 0)]


def forward(series):
    return ((1 + series).rolling(12).apply(pd.Series.prod) - 1).shift(-12)


lead, market_year = forward(small) - forward(large), forward(market)
print(pd.DataFrame({"Market": market_year[troughs], "Lead of small shares": lead[troughs]}).round(3))

# other strong years: the market up 20% or more, away from a trough
near = pd.Series(False, index=lead.index)
for trough in troughs:
    near.loc[trough - 6 : trough + 12] = True
other = lead[(market_year >= 0.2) & ~near].dropna()
print("Other strong years:", len(other), "ahead", round((other > 0).mean(), 2), "median lead", round(other.median(), 3))
```
{% endcapture %}
{% include ft-chart.html id="sar-market" src="/assets/data/article-charts.json" label="Return of the US market and lead of small over large shares in the 12 months after each recession trough since 1927" code=code_market mcp="Using the Fama-French US market return (Mkt-RF plus RF, monthly), Kenneth French's six portfolios on size and book-to-market and the NBER recession indicator, what were the return of the market and the return of the three small minus the three big portfolios in the 12 months after each recession trough from 1927 to 2020?" %}

**In other years in which the market rose 20% or more, small shares were ahead only a little more than half the time, by about 3 points in the typical case.** After a recession they were ahead almost every time, by more than twice as much. The year after November 2001 is a good example: the market fell about 15% while the bear market that followed the dot-com bust ran on into 2002, and small shares still beat large ones by about 8 points.

So the end of a recession added something of its own. That fits the credit story of Perez-Quiros and Timmermann, although the data shows the timing and not the cause.

## Since 1981 the Size Premium Came Only After Recessions

Those 16 years are about a sixth of all months since 1926. Split the size premium, the return of small shares minus that of large ones, between those months and the rest:

{% capture code_split %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None)
economics = Economics(start_date="1926-01-01", end_date="2025-12-31")

six = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
six.index = pd.PeriodIndex(six.index.astype(str), freq="M")
premium = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1) - six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)

recession = economics.get_recession_indicator()["United States"]
recession.index = recession.index.asfreq("M")
recession = recession.loc["1926-07":"2025-12"]
troughs = recession.index[(recession == 1) & (recession.shift(-1) == 0)]

# the 12 months after each trough
after = pd.Series(False, index=premium.index)
for trough in troughs:
    after.loc[trough + 1 : trough + 12] = True

growth = pd.DataFrame({
    "Every month": (1 + premium).cumprod(),
    "After recessions": (1 + premium.where(after, 0)).cumprod(),
    "Other months": (1 + premium.where(~after, 0)).cumprod(),
})
print(growth.iloc[-1].round(2))
print("A year, after a recession:", round(premium[after].mean() * 12, 3), "other months:", round(premium[~after].mean() * 12, 3))
since_banz = premium.index >= pd.Period("1981-03", "M")
print("Since March 1981:", round(premium[after & since_banz].mean() * 12, 3), round(premium[~after & since_banz].mean() * 12, 3))
for name, months in [("Before March 1981", ~since_banz), ("From March 1981", since_banz)]:
    print(name, "after recessions:", round((1 + premium[after & months]).prod(), 2), "other months:", round((1 + premium[~after & months]).prod(), 2))
```
{% endcapture %}
{% include ft-chart.html id="sar-split" src="/assets/data/article-charts.json" label="Value of one dollar in the US size premium in every month, only in the 12 months after recessions and in all other months, July 1926 to December 2025" code=code_split mcp="Using Kenneth French's six US portfolios on size and book-to-market (value-weighted, monthly) and the NBER recession indicator, compound the return of the three small minus the three big portfolios from July 1926 to December 2025 separately over the 12 months after each recession trough and over all other months. What is one dollar worth in each, and what was the average premium a year in each?" %}

**From 1981 one dollar held in the size premium only in the years after a recession almost doubled, and one held in all other months lost more than half its value.** Before 1981 both had at least doubled, so in those decades small shares earned more in ordinary years as well, only faster after a recession.

That split explains why the size premium seemed to vanish after Banz published in 1981. In ordinary months it did go away, and small shares even trailed. In the years after the five recessions since then, from 1982 to 2020, it came to about 12% a year, a little more than before. Over the whole century about four fifths of the premium came in the year after a recession.

## The End of a Recession Is Dated a Year Later

The first trap is the calendar. The NBER names the month a recession ended only when the data has settled, and since it began announcing them in 1980 that has taken 8 to 21 months. By then most of the lead had usually been earned:

{% capture code_late %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1980-01-01", end_date="2025-12-31", benchmark_ticker=None)

six = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
six.index = pd.PeriodIndex(six.index.astype(str), freq="M")
small = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1)
large = six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)

# the troughs since 1980 and the month the NBER's Business Cycle Dating Committee announced each
announced = {"1980-07": "1981-07", "1982-11": "1983-07", "1991-03": "1992-12", "2001-11": "2003-07", "2009-06": "2010-09", "2020-04": "2021-07"}


def lead(start, end):
    return (1 + small.loc[start:end]).prod() - (1 + large.loc[start:end]).prod()


rows = {}
for trough, news in announced.items():
    trough, news = pd.Period(trough, "M"), pd.Period(news, "M")
    rows[trough.strftime("%b %Y")] = {
        "Months until announced": (news - trough).n,
        "After the trough": lead(trough + 1, trough + 12),
        "After the announcement": lead(news + 1, news + 12),
    }

print(pd.DataFrame(rows).T.round(3))
```
{% endcapture %}
{% include ft-chart.html id="sar-late" src="/assets/data/article-charts.json" label="Lead of small over large US shares in the 12 months after each recession trough since 1980 and after the NBER announced it" code=code_late mcp="Using Kenneth French's six US portfolios on size and book-to-market (value-weighted, monthly), what was the return of the three small minus the three big portfolios in the 12 months after July 1981, July 1983, December 1992, July 2003, September 2010 and July 2021, the months the NBER announced the troughs of 1980, 1982, 1991, 2001, 2009 and 2020?" %}

**In the year after the NBER announced the end of a recession, small shares trailed large ones in four of the six cases since 1980.** An investor who waited for the official date bought the lead after it had been earned. The pattern is only useful to someone who calls the end of a recession in real time, and that is a forecast with its own record of mistakes.

The second trap is 1933. Without it the average lead in the first year falls from about 15 points to between 8 and 9, the same as the typical case. The count of 14 out of 16 doesn't depend on it.

## What This Means for a Size Allocation

The textbook claim on risk and return holds here. Small companies carry more business risk, and in the US data since 1926 they were paid for it, by a thin margin. What the recessions add is when they were paid: most of all in the year after a recession ended, in 14 of 16 cases, and since 1981 only then. Sixteen recessions are still a small sample, and the result is about the United States only.

For a size allocation I would treat the premium as a payment for staying in small companies through a recession, more than as a steady extra return. Someone who holds them for the long run should expect long stretches of nothing and accept that the reward comes at a moment that is only clear afterwards. The series to watch are the ones that move before the NBER does, such as the [leading economic indicators](/articles/leading-economic-indicators-stocks), although those mostly turned after the stock market had and gave false alarms as well.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily returns of the [6 portfolios formed on size and book-to-market](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/six_portfolios.html){:target="_blank"}, value-weighted, and the market return and one-month Treasury bill rate of the Fama/French factors, July 1926 to December 2025. The NBER's [US business cycle dates](https://www.nber.org/research/business-cycle-dating){:target="_blank"} as a monthly recession indicator, and the [announcement dates](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-committee-announcements){:target="_blank"} of its Business Cycle Dating Committee.

**How the series is built:** every June, US shares listed on the NYSE, AMEX and Nasdaq are split into small and big at the median market value of NYSE shares, and into three groups by book-to-market. Small shares are the average of the three small portfolios and large shares that of the three big ones, so their difference is Fama and French's SMB. Returns include dividends. A recession runs from the month after the NBER peak to the trough month.

**What I did to it:** I compounded the daily returns to months. The year after a recession is the 12 months after the trough month (for April 2020: May 2020 to April 2021), and the lead is the compounded return of small shares minus that of large shares over those months. The 14 of 16 is compared with all 12-month spans since July 1926, of which small shares were ahead in 52%, with a binomial test. Averages a year are monthly averages times 12. The other strong years leave out the months from 6 before to 12 after a trough. The window after an announcement starts the month after the announcement month.

**Limits:** 16 recessions, five of them since 1981, and one country. The NBER dates are set in hindsight, and the 1920s and 1930s dates were set long after the fact from thinner data. No costs or taxes.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's portfolios and the NBER recession indicator ([Performance docs](/projects/financetoolkit/docs/performance), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Rolf Banz, [The Relationship Between Return and Market Value of Common Stocks](https://doi.org/10.1016/0304-405X(81)90018-0){:target="_blank"} (Journal of Financial Economics, 1981). Gabriel Perez-Quiros and Allan Timmermann, [Firm Size and Cyclical Variations in Stock Returns](https://doi.org/10.1111/0022-1082.00246){:target="_blank"} (Journal of Finance, 2000). Eugene Fama and Kenneth French, [Common Risk Factors in the Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X(93)90023-5){:target="_blank"} (Journal of Financial Economics, 1993).

{% include ft-charts-script.html %}

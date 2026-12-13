---
title: "The Pre-FOMC Announcement Drift"
seo_title: "Pre-FOMC Announcement Drift: S&P 500 Tested From 1980 to 2025"
date: 2027-03-18 15:00:00 +0100
last_modified_at: 2027-03-18
permalink: /articles/pre-fomc-announcement-drift
excerpt: "From 1994 to 2011 the S&P 500 gained 0.34% on the average day of a scheduled Fed announcement and 0.02% on the other days, so eight days a year carried about half of its price gain. From 2012 to 2025 the gap was so small that it could simply be chance."
description: "The pre-FOMC announcement drift tested from 1980 to 2025: eight Fed days a year carried half the S&P 500's gain from 1994 to 2011, and the US gap faded after."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Stocks rose so much on the days the Federal Reserve announced its decisions that, from 1994 to 2011, those eight days a year earned about half of the S&P 500's return. The pattern was published in 2011, faded in American data afterwards and held on in Europe at less than half its size."
key_points:
  - "From 1994 to 2011 the S&P 500 gained 0.34% on the average day of a scheduled FOMC announcement and 0.02% on the other days: 144 days, about 3% of the sessions, carried 48% of its price gain."
  - "From 2012 to 2025 the S&P 500 gained 0.15% on those days against 0.05% on the others, a gap that could simply be chance. Five European indices together kept less than half of their drift: 0.16% on the average FOMC day, against 0.41% before 2012."
  - "The limit is that holding the US market only on announcement days returned 6.0% a year from 1994 to 2011, against 7.8% for holding it every day, and 2.8% from 2012 to 2025, against 15.0%."
cover:
  image: /assets/images/articles/pre-fomc-announcement-drift/cover.jpg
  alt: "Members of the Federal Open Market Committee seated around a long oval table in a high-ceilinged board room with tall curtained windows, a large map on the wall and staff seated along the sides."
  credit: "Federal Open Market Committee meeting at the Marriner S. Eccles Building, Washington, D.C., 26-27 April 2016, Federal Reserve, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Federal_Open_Market_Committee_(FOMC)_in_Washington_DC_April_26-27,_2016.jpg"
  position: "50% 55%"
  creator: "Board of Governors of the Federal Reserve System"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1994 to 2011 the S&P 500 gained 0.34% on the average day the Federal Reserve announced the decision of a scheduled meeting of its Federal Open Market Committee (FOMC). On all other days it gained 0.02%. There were 144 such days, about 3% of the trading sessions, and they carried 48% of the index's price gain over those 18 years.

In theory a pattern like this shouldn't last. The meeting dates are known a year ahead, so once investors know about it they buy earlier and the gain disappears from the day itself. In American data that is roughly what happened: the gap was there from the 1980s until 2011, and from 2012 to 2025 the announcement day averaged 0.15% against 0.05% for the other days, a difference that could simply be chance. European markets, which close before the Fed speaks, kept less than half of their drift.

The test covers the return on the days of scheduled decisions, which says something about how investors are paid for the risk of policy news. It is no case for being in the market on those days only, as that earned less than staying invested in both periods. I use the S&P 500's daily closing prices from 1980, Kenneth French's daily US market returns from 1994, seven other stock indices and the Fed's own meeting calendars, all to December 2025.

## Eight Days a Year Carried Half the Gain

[David Lucca and Emanuel Moench](https://www.newyorkfed.org/research/staff_reports/sr512.html){:target="_blank"} of the New York Fed described the pattern in a staff report in September 2011, published in the Journal of Finance in 2015. From September 1994 to March 2011 the S&P 500 rose 49 basis points on average in the 24 hours before a scheduled announcement, which accounted for about 80% of the annual excess return of US stocks over that time. They found no such drift in Treasuries or before other big US economic releases. The average return of the S&P 500 on the day of each scheduled decision and on all other days, close to close:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1979-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the last day of every scheduled FOMC meeting, the day the decision is announced
fomc_dates = toolkit.fixedincome.get_fomc_meetings().index.to_timestamp()

historical = toolkit.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close.index = close.index.to_timestamp()
volume.index = close.index
close = close[~((close.diff() == 0) & (volume == 0))]  # the holiday rows repeat the previous close without volume
returns = close.pct_change().dropna().loc["1980":"2025"]
fomc_day = pd.Series(returns.index.isin(fomc_dates).astype(float), index=returns.index)

# the average return on FOMC days and on the other days, with Newey-West standard errors
calendar_effects = {
    period: seasonality_model.get_calendar_effect(returns.loc[start:end], fomc_day.loc[start:end], name="FOMC")
    for period, (start, end) in {"1980 to 1993": ("1980", "1993"), "1994 to 2011": ("1994", "2011"), "2012 to 2025": ("2012", "2025")}.items()
}
```
{% endcapture %}
{% include ft-chart.html id="pfd-periods" src="/assets/data/article-charts.json" label="Average daily return of the S&P 500 on FOMC days and on other days, 1980 to 1993, 1994 to 2011 and 2012 to 2025" code=code_periods mcp="Is there an FOMC effect in the S&P 500 index ^GSPC, and how did the average return on the days of scheduled FOMC announcements compare with the other days from January 1980 to December 1993, from January 1994 to December 2011 and from January 2012 to December 2025?" %}

**From 1994 to 2011 the S&P 500 gained 0.34% on the average FOMC day and 0.02% on the other days.** That gap is too large to be chance, and the index closed higher on 60% of announcement days against 53% of the rest. Without those eight days a year it would have risen 2.9% a year instead of 5.7%. My close-to-close figure is lower than the 49 basis points of the paper because it adds the afternoon after the announcement and drops the afternoon before.

The paper's own check is the years before the Fed announced anything. Until February 1994 a decision wasn't published, and investors had to read it from the Fed's market operations in the days after. On the last day of the scheduled meetings from 1980 to 1993 the index still averaged 0.26% against 0.04%, close to the 20 basis points Lucca and Moench report for those years. From 2012 to 2025 little of it was left: 0.15% against 0.05%, a gap that could simply be chance, and the index closed higher on only half of the announcement days.

## The Gain Came Before the Decision

Lucca and Moench measured intraday and found that the S&P 500 did nothing on average from 2 pm on the day of the decision to the close: the gain was all in the hours before the statement. With closing prices the drift shows up across the days around a meeting. The average return of the S&P 500 on each of the five trading days before an announcement, the day itself and the five days after:

{% capture code_window %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the last day of every scheduled FOMC meeting, the day the decision is announced
fomc_dates = toolkit.fixedincome.get_fomc_meetings().index.to_timestamp()

historical = toolkit.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close.index = close.index.to_timestamp()
volume.index = close.index
close = close[~((close.diff() == 0) & (volume == 0))]
returns = close.pct_change().dropna()

# each trading day's position relative to the nearest FOMC day, from -5 to +5
position = pd.Series(np.arange(len(returns)), index=returns.index)
relative = pd.Series(np.nan, index=returns.index)
for day in fomc_dates:
    for k in range(-5, 6):
        at = position[day] + k
        if 0 <= at < len(returns) and np.isnan(relative.iloc[at]):
            relative.iloc[at] = k

window = pd.DataFrame({
    "1994 to 2011": returns.loc["1994":"2011"].groupby(relative.loc["1994":"2011"]).mean(),
    "2012 to 2025": returns.loc["2012":"2025"].groupby(relative.loc["2012":"2025"]).mean(),
})
```
{% endcapture %}
{% include ft-chart.html id="pfd-window" src="/assets/data/article-charts.json" label="Average return of the S&P 500 in the five trading days before and after an FOMC announcement, 1994 to 2011 and 2012 to 2025" code=code_window mcp="What was the average return of the S&P 500 index ^GSPC on the trading day before a scheduled FOMC announcement, on the day itself and on the day after it, from January 1994 to December 2011 and from January 2012 to December 2025?" %}

**From 1994 to 2011 the announcement day itself averaged 0.34% and the day before 0.13%, while the five days after came to about zero together.** The gain didn't reverse, which is what Lucca and Moench found as well: prices rose into the decision and stayed there.

From 2012 to 2025 the announcement day no longer stands out. It averaged 0.15%, the day before 0.13%, and three other days in the window came to about the same, while the day after gave back 0.14%. With 111 meetings each bar is an average of about a hundred days, so one large day moves it by a few hundredths of a point and I wouldn't read a new pattern into it.

My reading is that the closing price now also carries more of the reaction to the decision. From April 2011 the Fed Chair held press conferences after some of the meetings, and after every meeting from 2019, and the time of the statement varied more. The data shows the timing, not the cause.

## Europe Kept Less Than Half of It

The paper found the same drift in the DAX, FTSE 100, CAC 40, IBEX 35 and SMI, between 29 and 52 basis points from 1994 to 2011, and none in the Nikkei 225. Those markets help because they close before the Fed announces, so their return on an FOMC day is all from before the decision. The average return of eight stock indices on the day of a scheduled FOMC announcement, before and after 2012:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

indices = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^IBEX", "^SSMI", "^N225"]
toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the last day of every scheduled FOMC meeting, the day the decision is announced
fomc_dates = toolkit.fixedincome.get_fomc_meetings().index.to_timestamp()

historical = toolkit.get_historical_data(period="daily")
close = historical["Close"][indices]
close.index = close.index.to_timestamp()

table, daily = {}, {}
for ticker in indices:
    prices = close[ticker].dropna()
    returns = prices[prices.diff() != 0].pct_change().dropna()  # leaves out the local holiday rows
    daily[ticker] = returns
    fomc_day = pd.Series(returns.index.isin(fomc_dates).astype(float), index=returns.index)
    for period, (start, end) in {"1994 to 2011": ("1994", "2011"), "2012 to 2025": ("2012", "2025")}.items():
        effect = seasonality_model.get_calendar_effect(returns.loc[start:end], fomc_day.loc[start:end], name="FOMC")
        table[(ticker, period)] = effect["Average Return"].to_dict() | {"t-value": effect.loc["Difference", "Test Statistic"]}
table = pd.DataFrame(table).T

# the five European indices together, with errors that cluster by date as the markets move together
pooled = {}
for start, end in [("1994", "2011"), ("2012", "2025"), ("2012", "2018")]:
    data = pd.concat([
        pd.DataFrame({"return": daily[ticker].loc[start:end], "index": ticker})
        for ticker in ["^FTSE", "^GDAXI", "^FCHI", "^IBEX", "^SSMI"]
    ])
    fomc = data.index.isin(fomc_dates).astype(float)
    regressors = pd.get_dummies(data["index"], dtype=float).assign(fomc=fomc)
    fit = sm.OLS(data["return"], regressors).fit(cov_type="cluster", cov_kwds={"groups": data.index.factorize()[0]})
    averages = data["return"].groupby(fomc).mean()
    pooled[f"{start} to {end}"] = {"FOMC": averages[1.0], "Other Days": averages[0.0], "t-value": fit.tvalues["fomc"]}
```
{% endcapture %}
{% include ft-chart.html id="pfd-markets" src="/assets/data/article-charts.json" label="Average daily return of eight stock indices on FOMC days, 1994 to 2011 and 2012 to 2025" code=code_markets mcp="Is there an FOMC effect in the DAX ^GDAXI, the CAC 40 ^FCHI and the FTSE 100 ^FTSE, and how did the average return on the days of scheduled FOMC announcements compare with the other days from January 1994 to December 2011 and from January 2012 to December 2025?" %}

**The five European indices together gained 0.41% on the average FOMC day from 1994 to 2011 and 0.16% from 2012 to 2025.** The DAX kept the most, at 0.24% against 0.49% before, and the SMI hardly anything. On the other days these indices averaged a few hundredths of a percent in both periods, so the FOMC day still stands out in European data.

A note of caution is due here. The later European gap is only just too large to be chance, and in the years from 2012 to 2018 on their own it isn't. These markets also move together, so five indices say less than five separate tests would.

The Nikkei 225 turned the other way. It showed nothing from 1994 to 2011 and 0.37% from 2012 to 2025, a gap that looks too large to be chance. But Tokyo closes before New York opens, most of a day before the decision, and with eight indices and several periods one of them can stand out by luck, so I wouldn't read much into it.

## Five Days Carry the Later Average

A pattern this large invites a rule: buy the US market at the close the day before a scheduled announcement, sell at the close on the day, and hold Treasury bills in between. It trades eight times a year in each direction. The value of a dollar in the US market held every day, with that rule and in bills, before costs:

{% capture code_rule %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-01-01", end_date="2025-12-31", benchmark_ticker=None)

# the last day of every scheduled FOMC meeting, the day the decision is announced
fomc_dates = toolkit.fixedincome.get_fomc_meetings().index.to_timestamp()

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors = factors.loc["1994-01-01":"2025-12-31"]
factors.index = factors.index.to_timestamp()
market = factors["Mkt-RF"] + factors["RF"]
bills = factors["RF"]

# in the market only on FOMC days, in Treasury bills on all other days
rule = pd.Series(np.where(market.index.isin(fomc_dates), market, bills), index=market.index)


def per_year(returns):
    years = (returns.index[-1] - returns.index[0]).days / 365.25
    return (1 + returns).prod() ** (1 / years) - 1


summary = pd.DataFrame({
    period: {
        "Held every day": per_year(market.loc[start:end]),
        "FOMC days only": per_year(rule.loc[start:end]),
        "Treasury bills": per_year(bills.loc[start:end]),
    }
    for period, (start, end) in {"1994 to 2011": ("1994", "2011"), "2012 to 2025": ("2012", "2025")}.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="pfd-rule" src="/assets/data/article-charts.json" label="Value of one dollar in the US stock market held every day, only on FOMC days, and in Treasury bills, 1994 to 2025" code=code_rule mcp="Using Kenneth French's daily US market return and one-month Treasury bill rate, what was the compound return per year of holding the market every day, of holding it only on the days of scheduled FOMC announcements with Treasury bills on the other days, and of holding Treasury bills, from January 1994 to December 2011 and from January 2012 to December 2025?" %}

**From 1994 to 2011 the rule returned 6.0% a year before costs, against 7.8% for holding the market, and from 2012 to 2025 it returned 2.8% against 15.0%.** In the early years it came close to the market while it held shares on 3% of the days, with a yearly volatility of 3.6% against 19.9%. Against bills it broke even at a cost of 0.17% per trade. From 2012 the break-even fell to 0.08%, and the rule earned little more than the 1.6% a year of bills. Staying invested earned more in both periods, which is what theory says as well: the return on stocks is mostly a reward for holding them, and the rule holds them on eight days a year.

The sensitivity check splits the two periods. Without its five largest FOMC days, two of them in 2008, the 1994 to 2011 average still comes to 0.21%, and without 2008 altogether 0.27%. From 2012 to 2025 the five largest were 17 December 2014, 29 April 2020 and three days in 2022, each between 2.0% and 3.0%. Without them the FOMC average falls to 0.04%, below the 0.05% of an ordinary day, so the later gap rests on those five days.

The other trap is the sample. There are only eight meetings a year, so 18 years give 144 observations, and a few crisis days such as 16 December 2008, when the index rose 5.1% on the day the Fed cut its target to a range of 0 to 0.25%, weigh heavily on any average. Even the fall in the American gap after 2011 is not large enough to rule out chance. [Alexander Kurov, Marketa Halova Wolfe and Thomas Gilbert](https://doi.org/10.1016/j.frl.2020.101781){:target="_blank"} extended the paper's sample to 2019 and found the drift had essentially disappeared after 2015.

## What This Means for Positioning Around Fed Days

From 1994 to 2011 eight days a year carried about half of the S&P 500's price gain, and the same pattern was there on meeting days from 1980 to 1993, before the Fed announced anything. After the paper of 2011 the American gap shrank to a size that could simply be chance, and without its five largest days it was gone. The large European markets kept a smaller drift, and the evidence for it is thin.

For a professional the result is mostly about risk. From 1994 to 2011 investors were paid for holding US stocks into a Fed decision, and from 2012 to 2025 that payment was too uneven to count on. A trade or a hedge placed the day before a decision no longer comes with a tailwind in American data, and a backtest that includes FOMC days should show its result with and without them, per decade. For a long-term investor there is little to act on, because staying out of the market between the meetings cost more than the Fed days brought in.

The series to watch is the return on FOMC days against other days over a rolling ten years, per market, with the European indices next to the S&P 500. A gap of a tenth of a percentage point, as in the US from 2012 to 2025, leaves little after costs. In the DAX the gap was 0.20 points over the same years, and a few more years in which it falls towards zero would mean that the last part of the old pattern has gone as well.

### Data and method

**Source:** the S&P 500's daily closing prices and volumes from December 1979 to December 2025 and the closing prices of seven other stock indices from November 1993 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, January 1994 to December 2025. The meeting dates from the Federal Reserve's [meeting calendars](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm){:target="_blank"} and its historical pages per year.

**How the series is built:** an FOMC day is the last day of a scheduled meeting, the day the decision is announced since 1994: 115 days from 1980 to 1993 and 255 from 1994 to 2025. Conference calls, unscheduled meetings and notation votes are left out, as are the cancelled meeting of March 2020 and the meeting of 15 September 2003, which was about communication and came a day before the scheduled one. Index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares, with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** I left out the rows on which an index repeated the previous close, which Yahoo Finance adds on holidays; for the S&P 500 only those without volume. The averages come from a regression on an FOMC-day dummy with Newey-West standard errors, and I call a gap too large to be chance from a t-statistic of 2. For the five European indices together the errors cluster by date. The t-statistics are in the charts' notes. For the rule I held French's market on FOMC days and his bill rate on all other days. Lucca and Moench measure from 2 pm to 2 pm and in excess of bills; close-to-close price returns include the afternoon after the decision, so my averages are lower than theirs.

**Limits:** index returns are before costs and taxes, and the rule is a test, not a strategy that was run. Before 1994 a meeting day was the last day before investors could see signs of the decision, not an announcement day. Lucca and Moench leave out 18 December 1990, when the Board announced a discount rate cut on the meeting day, and 26 March 1996, when the statement came out in the morning; I keep both. The eight markets move together, so they are not eight separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices, French's files and the Fed's meeting calendar directly and has the calendar-effect test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** David Lucca and Emanuel Moench, [The Pre-FOMC Announcement Drift](https://doi.org/10.1111/jofi.12196){:target="_blank"} (Journal of Finance, 2015). Anna Cieslak, Adair Morse and Annette Vissing-Jorgensen, [Stock Returns over the FOMC Cycle](https://doi.org/10.1111/jofi.12818){:target="_blank"} (Journal of Finance, 2019). Alexander Kurov, Marketa Halova Wolfe and Thomas Gilbert, [The Disappearing Pre-FOMC Announcement Drift](https://doi.org/10.1016/j.frl.2020.101781){:target="_blank"} (Finance Research Letters, 2021).

{% include ft-charts-script.html %}

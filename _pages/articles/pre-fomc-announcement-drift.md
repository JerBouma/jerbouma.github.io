---
title: "The Pre-FOMC Announcement Drift"
seo_title: "Pre-FOMC Announcement Drift: S&P 500 Tested From 1980 to 2025"
date: 2027-12-21 15:00:00 +0100
last_modified_at: 2027-03-18
permalink: /articles/pre-fomc-announcement-drift
excerpt: "From 1994 to 2011 the eight days a year on which the Fed announced its decisions carried about half of the S&P 500's price gain. From 2012 to 2025 so little of that was left in American data that it could simply be chance."
description: "The pre-FOMC announcement drift tested from 1980 to 2025: eight Fed days a year carried half the S&P 500's gain from 1994 to 2011, and the US gap faded after."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "From 1994 to 2011 the S&P 500 earned about half of its gain on the eight days a year on which the Federal Reserve announced its decisions. The pattern was published in 2011 and has since faded in American data, while Europe kept a smaller part of it."
key_points:
  - "From 1994 to 2011 the S&P 500 gained about a third of a percent on the average day of a scheduled Fed decision and almost nothing on the other days, so eight days a year carried about half of its gain."
  - "After the pattern was published in 2011 the American gap shrank to a size that could simply be chance. European markets kept a smaller drift, but the evidence for it is thin."
  - "Holding shares only on Fed days earned less than staying invested, both before and after 2011."
cover:
  image: /assets/images/articles/pre-fomc-announcement-drift/cover.jpg
  alt: "Members of the Federal Open Market Committee seated around a long oval table in a high-ceilinged board room with tall curtained windows, a large map on the wall and staff seated along the sides."
  credit: "Federal Open Market Committee meeting at the Marriner S. Eccles Building, Washington, D.C., 26-27 April 2016, Federal Reserve, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Federal_Open_Market_Committee_(FOMC)_in_Washington_DC_April_26-27,_2016.jpg"
  position: "50% 55%"
  creator: "Board of Governors of the Federal Reserve System"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The Federal Reserve's interest rate decisions come from its Federal Open Market Committee (FOMC). From 1994 to 2011 the S&P 500 gained 0.34% on the average day the committee announced the decision of a scheduled meeting, and 0.02% on all other days. There are only eight such days a year, but they carried about half of the index's price gain over those 18 years.

This extra gain, much of which comes in the hours before the announcement, is known as the pre-FOMC announcement drift. In theory a pattern like it shouldn't last. The meeting dates are known a year ahead, so once investors know the pattern, they buy earlier and the gain disappears from the day itself. In American data that is roughly what happened after the pattern was published in 2011: the gap shrank to a size that could simply be chance. European markets, which close before the Fed speaks, kept a smaller part of the pattern.

The test is about how investors are paid for the risk of policy news. It is not an argument for holding shares on those days only, which earned less than staying invested both before and after 2011. I use the S&P 500's daily closing prices from 1980, Kenneth French's daily US market returns from 1994, seven other stock indices and the Fed's own meeting calendars, all to December 2025.

## Eight Days a Year Carried Half the Gain

[David Lucca and Emanuel Moench](https://www.newyorkfed.org/research/staff_reports/sr512.html){:target="_blank"} of the New York Fed described the pattern in a staff report in September 2011, published in the Journal of Finance in 2015. From 1994 to early 2011 the S&P 500 rose about half a percent on average in the 24 hours before a scheduled announcement. Added up, those hours made about four fifths of what US stocks earned in those years above Treasury bills (short-term US government debt). The same test on closing prices, over three periods:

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

**From 1994 to 2011 the S&P 500 gained 0.34% on the average FOMC day and 0.02% on the other days, a gap too large to be chance.** My figure is lower than the paper's because it runs from one day's close to the next, which adds the afternoon after the announcement and drops the afternoon before.

The same pattern was there before the Fed announced anything. Until February 1994 its decisions weren't published, and investors had to work them out from the Fed's market operations in the days after. Still, the last day of the scheduled meetings from 1980 to 1993 averaged 0.26%. From 2012 to 2025 little was left: the Fed day averaged 0.15%, and its gap with ordinary days could simply be chance.

## The Gain Came Before the Decision

Lucca and Moench measured prices within the day and found that the gain came in the hours before the Fed's statement, and that prices did nothing on average after it. With closing prices, the run-up shows in the days around a meeting:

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

**From 1994 to 2011 prices rose into the decision and stayed there.** The announcement day averaged 0.34% and the day before 0.13%, while the five days after came to about zero together, so the gain didn't reverse.

From 2012 to 2025 the announcement day no longer stood out from the days around it. Each of these averages rests on about a hundred days, so one large day moves it, and I wouldn't read a new pattern into it. My reading is that the closing price now holds more of the market's reaction to the decision itself. That fits with the press conferences which the Fed Chair has held after some meetings since 2011 and after every meeting since 2019. The data shows the timing, not the cause.

## Europe Kept Less Than Half of It

The paper found the same drift in the DAX, FTSE 100, CAC 40, IBEX 35 and SMI from 1994 to 2011, and none in Japan's Nikkei 225. The European markets help because they close before the Fed announces, so their gain on a Fed day all comes before the decision:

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

**The five European indices together gained 0.41% on the average FOMC day from 1994 to 2011 and 0.16% from 2012 to 2025.** On the other days they averaged close to zero in both periods, so the Fed day still stands out. The DAX kept the most and the Swiss SMI hardly anything.

A note of caution is due here. The later European gap is only just too large to be chance, and in the years 2012 to 2018 on their own it could be chance. These markets also move together, so five indices say less than five separate tests would.

Japan went the other way, with nothing before 2012 and a large gain on Fed days after it. But Tokyo closes most of a day before the decision, and with eight markets and two periods one of them can stand out by luck, so I wouldn't read much into it.

## Staying Invested Earned More

A pattern this large suggests a trading rule. You buy the US market at the close the day before a scheduled announcement, sell at the close on the day, and hold Treasury bills in between. Here is how a dollar would have done with that rule before costs, against simply holding the market:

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

**Holding shares only on Fed days earned less than staying invested, in both periods.** From 1994 to 2011 the rule came close, at 6.0% a year against 7.8%, although it held shares on only about 3% of the days. From 2012 to 2025 it earned 2.8% a year against 15.0%, little more than Treasury bills. That is what theory says as well: the return on stocks is mostly a reward for holding them, and the rule holds them on eight days a year.

The smaller gap after 2011 also rests on very few days. From 2012 to 2025 the five largest Fed days, one in December 2014, one in April 2020 and three in 2022, each added between 2% and 3%, and without them a Fed day did no better than an ordinary one. The early gap is still clear without its largest days, including those of 2008.

A second trap is the small sample. With only eight meetings a year, a few crisis days weigh heavily on any average, such as 16 December 2008, when the index rose 5.1% as the Fed cut its rate to almost zero. Even the drop in the American gap from one period to the next could still be chance. [Alexander Kurov, Marketa Halova Wolfe and Thomas Gilbert](https://doi.org/10.1016/j.frl.2020.101781){:target="_blank"} extended the paper's sample to 2019 and found the drift had essentially disappeared after 2015.

## What This Means for Positioning Around Fed Days

From 1994 to 2011 eight days a year carried about half of the S&P 500's price gain, and the same pattern was there in the years before the Fed announced its decisions. After the 2011 paper the American gap shrank to a size that could simply be chance, and without its five largest days it was gone. The large European markets kept a smaller drift, and the evidence for it is thin.

For a professional the result is mostly about risk. From 1994 to 2011 investors were paid for holding US stocks into a Fed decision, and since 2012 that payment has been too uneven to count on. In American data, a trade placed the day before a decision no longer gets a clear push from the Fed. Anyone testing a trading strategy on past prices should show the results with and without the Fed days. For a long-term investor there is little to act on, as staying out of the market between the meetings cost more than the Fed days brought in.

The thing to watch is the gap between Fed days and other days over rolling ten-year periods, with the European indices next to the S&P 500. In the US it is already too small to trade on after costs. If the DAX's gap falls towards zero over the next few years as well, the last part of the old pattern will have gone.

### Data and method

**Source:** the S&P 500's daily closing prices and volumes from December 1979 to December 2025 and the closing prices of seven other stock indices from November 1993 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, January 1994 to December 2025. The meeting dates from the Federal Reserve's [meeting calendars](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm){:target="_blank"} and its historical pages per year.

**How the series is built:** an FOMC day is the last day of a scheduled meeting, the day the decision is announced since 1994: 115 days from 1980 to 1993 and 255 from 1994 to 2025. Conference calls, unscheduled meetings and notation votes are left out, as are the cancelled meeting of March 2020 and the meeting of 15 September 2003, which was about communication and came a day before the scheduled one. Index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares, with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** I left out the rows on which an index repeated the previous close, which Yahoo Finance adds on holidays; for the S&P 500 only those without volume. The averages come from a regression on an FOMC-day dummy with Newey-West standard errors, and I call a gap too large to be chance from a t-statistic of 2. For the five European indices together the errors cluster by date. The t-statistics are in the charts' notes. For the rule I held French's market on FOMC days and his bill rate on all other days. Lucca and Moench measure from 2 pm to 2 pm and in excess of bills; close-to-close price returns include the afternoon after the decision, so my averages are lower than theirs.

**Limits:** index returns are before costs and taxes, and the rule is a test, not a strategy that was run. Before 1994 a meeting day was the last day before investors could see signs of the decision, not an announcement day. Lucca and Moench leave out 18 December 1990, when the Board announced a discount rate cut on the meeting day, and 26 March 1996, when the statement came out in the morning; I keep both. The eight markets move together, so they are not eight separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices, French's files and the Fed's meeting calendar directly and has the calendar-effect test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** David Lucca and Emanuel Moench, [The Pre-FOMC Announcement Drift](https://doi.org/10.1111/jofi.12196){:target="_blank"} (Journal of Finance, 2015). Anna Cieslak, Adair Morse and Annette Vissing-Jorgensen, [Stock Returns over the FOMC Cycle](https://doi.org/10.1111/jofi.12818){:target="_blank"} (Journal of Finance, 2019). Alexander Kurov, Marketa Halova Wolfe and Thomas Gilbert, [The Disappearing Pre-FOMC Announcement Drift](https://doi.org/10.1016/j.frl.2020.101781){:target="_blank"} (Finance Research Letters, 2021).

{% include ft-charts-script.html %}

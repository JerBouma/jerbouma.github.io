---
title: "The Pre-FOMC Announcement Drift"
seo_title: "Pre-FOMC Announcement Drift: S&P 500 Tested From 1980 to 2024"
date: 2027-03-18 15:00:00 +0100
last_modified_at: 2027-03-18
permalink: /articles/pre-fomc-announcement-drift
excerpt: "From 1994 to 2011 the S&P 500 gained 0.34% on the average day of a scheduled Fed announcement and 0.02% on the other days, so eight days a year carried about half of its price gain. From 2012 to 2024 the American gap was too small to tell apart from chance."
description: "The pre-FOMC announcement drift tested from 1980 to 2024: eight Fed days a year carried half the S&P 500's gain from 1994 to 2011, and the US gap faded after."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Stocks rose so much on the days the Federal Reserve announced its decisions that, from 1994 to 2011, those eight days a year earned about half of the S&P 500's return. The pattern was published in 2011, shrank in American data afterwards and held on in Europe at about half its size."
key_points:
  - "From 1994 to 2011 the S&P 500 gained 0.34% on the average day of a scheduled FOMC announcement and 0.02% on the other days: 144 days, about 3% of the sessions, carried 48% of its price gain."
  - "From 2012 to 2024 the gap was 0.15% against 0.05%, with a t-statistic of 0.9, and without its five largest days the FOMC average fell to 0.02%, while the DAX, CAC 40 and FTSE 100 kept about half of their earlier gap."
  - "The limit is that holding the US market only on announcement days returned 6.0% a year from 1994 to 2011, with a fraction of the risk, and 2.5% from 2012 to 2024, when holding every day returned 14.7%."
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

Do stocks earn their return in the run-up to Fed decisions? In American data they did from the 1980s until 2011, and then the gap narrowed: from 2012 to 2024 the announcement day averaged 0.15% against 0.05% for the other days, a difference too small to tell apart from chance. European markets, which close before the Fed speaks, kept about half of it. This matters because the dates are known a year ahead, so a return that collects on them says something about how investors price the risk of policy news. I use the S&P 500's daily closing prices from 1980, Kenneth French's daily US market returns from 1994, seven other stock indices and the Fed's own meeting calendars, all to December 2024.

## Eight Days a Year Carried Half the Gain

[David Lucca and Emanuel Moench](https://www.newyorkfed.org/research/staff_reports/sr512.html){:target="_blank"} of the New York Fed described the pattern in a staff report in September 2011, published in the Journal of Finance in 2015. From September 1994 to March 2011 the S&P 500 rose 49 basis points on average in the 24 hours before a scheduled announcement, which accounted for about 80% of the annual excess return of US stocks over that time. They found no such drift in Treasuries or before other big US economic releases. The average return of the S&P 500 on the day of each scheduled decision and on all other days, close to close:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

# the last day of every scheduled FOMC meeting (Federal Reserve meeting calendars), as month and day per year
FOMC = {
    1980: "0109 0205 0318 0422 0520 0709 0812 0916 1021 1118 1219",
    1981: "0203 0331 0518 0707 0818 1006 1117 1222",
    1982: "0202 0330 0518 0701 0824 1005 1116 1221",
    1983: "0209 0329 0524 0713 0823 1004 1115 1220",
    1984: "0131 0327 0522 0717 0821 1002 1107 1218",
    1985: "0213 0326 0521 0710 0820 1001 1105 1217",
    1986: "0212 0401 0520 0709 0819 0923 1105 1216",
    1987: "0211 0331 0519 0707 0818 0922 1103 1216",
    1988: "0210 0329 0517 0630 0816 0920 1101 1214",
    1989: "0208 0328 0516 0706 0822 1003 1114 1219",
    1990: "0207 0327 0515 0703 0821 1002 1113 1218",
    1991: "0206 0326 0514 0703 0820 1001 1105 1217",
    1992: "0205 0331 0519 0701 0818 1006 1117 1222",
    1993: "0203 0323 0518 0707 0817 0921 1116 1221",
    1994: "0204 0322 0517 0706 0816 0927 1115 1220",
    1995: "0201 0328 0523 0706 0822 0926 1115 1219",
    1996: "0131 0326 0521 0703 0820 0924 1113 1217",
    1997: "0205 0325 0520 0702 0819 0930 1112 1216",
    1998: "0204 0331 0519 0701 0818 0929 1117 1222",
    1999: "0203 0330 0518 0630 0824 1005 1116 1221",
    2000: "0202 0321 0516 0628 0822 1003 1115 1219",
    2001: "0131 0320 0515 0627 0821 1002 1106 1211",
    2002: "0130 0319 0507 0626 0813 0924 1106 1210",
    2003: "0129 0318 0506 0625 0812 0916 1028 1209",
    2004: "0128 0316 0504 0630 0810 0921 1110 1214",
    2005: "0202 0322 0503 0630 0809 0920 1101 1213",
    2006: "0131 0328 0510 0629 0808 0920 1025 1212",
    2007: "0131 0321 0509 0628 0807 0918 1031 1211",
    2008: "0130 0318 0430 0625 0805 0916 1029 1216",
    2009: "0128 0318 0429 0624 0812 0923 1104 1216",
    2010: "0127 0316 0428 0623 0810 0921 1103 1214",
    2011: "0126 0315 0427 0622 0809 0921 1102 1213",
    2012: "0125 0313 0425 0620 0801 0913 1024 1212",
    2013: "0130 0320 0501 0619 0731 0918 1030 1218",
    2014: "0129 0319 0430 0618 0730 0917 1029 1217",
    2015: "0128 0318 0429 0617 0729 0917 1028 1216",
    2016: "0127 0316 0427 0615 0727 0921 1102 1214",
    2017: "0201 0315 0503 0614 0726 0920 1101 1213",
    2018: "0131 0321 0502 0613 0801 0926 1108 1219",
    2019: "0130 0320 0501 0619 0731 0918 1030 1211",
    2020: "0129 0429 0610 0729 0916 1105 1216",
    2021: "0127 0317 0428 0616 0728 0922 1103 1215",
    2022: "0126 0316 0504 0615 0727 0921 1102 1214",
    2023: "0201 0322 0503 0614 0726 0920 1101 1213",
    2024: "0131 0320 0501 0612 0731 0918 1107 1218",
}
fomc_dates = pd.to_datetime([f"{year}-{day[:2]}-{day[2:]}" for year, days in FOMC.items() for day in days.split()])

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1979-12-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close.index = close.index.to_timestamp()
volume.index = close.index
close = close[~((close.diff() == 0) & (volume == 0))]  # the holiday rows repeat the previous close without volume
returns = close.pct_change().dropna().loc["1980":"2024"]
fomc_day = pd.Series(returns.index.isin(fomc_dates).astype(float), index=returns.index)

# the average return on FOMC days and on the other days, with Newey-West standard errors
calendar_effects = {
    period: seasonality_model.get_calendar_effect(returns.loc[start:end], fomc_day.loc[start:end], name="FOMC")
    for period, (start, end) in {"1980 to 1993": ("1980", "1993"), "1994 to 2011": ("1994", "2011"), "2012 to 2024": ("2012", "2024")}.items()
}
```
{% endcapture %}
{% include ft-chart.html id="pfd-periods" src="/assets/data/article-charts.json" label="Average daily return of the S&P 500 on FOMC days and on other days, 1980 to 1993, 1994 to 2011 and 2012 to 2024" code=code_periods mcp="What were the daily returns of the S&P 500 index ^GSPC between 9 December and 19 December 2008, around the FOMC announcement of 16 December 2008?" %}

**From 1994 to 2011 the S&P 500 gained 0.34% on the average FOMC day and 0.02% on the other days.** The difference has a t-statistic of 3.1, and the index closed higher on 60% of announcement days against 53% of the rest. Without those eight days a year it would have risen 2.9% a year instead of 5.7%. My close-to-close figure is lower than the 49 basis points of the paper because it adds the afternoon after the announcement and drops the afternoon before.

The paper's own check is the years before the Fed announced anything. Until February 1994 a decision wasn't published, and investors had to read it from the Fed's market operations in the days after. On the last day of the scheduled meetings from 1980 to 1993 the index still averaged 0.26% against 0.04%, with a t-statistic of 2.3, close to the 20 basis points Lucca and Moench report for those years. From 2012 to 2024 the announcement day averaged 0.15% against 0.05%, a t-statistic of 0.9, and it closed higher on only half of them.

## The Gain Came Before the Decision

Lucca and Moench measured intraday and found that the S&P 500 did nothing on average from 2 pm on the day of the decision to the close: the gain was all in the hours before the statement. With closing prices the drift shows up across the days around a meeting. The average return of the S&P 500 on each of the five trading days before an announcement, the day itself and the five days after:

{% capture code_window %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

FOMC = {
    1994: "0204 0322 0517 0706 0816 0927 1115 1220",
    1995: "0201 0328 0523 0706 0822 0926 1115 1219",
    1996: "0131 0326 0521 0703 0820 0924 1113 1217",
    1997: "0205 0325 0520 0702 0819 0930 1112 1216",
    1998: "0204 0331 0519 0701 0818 0929 1117 1222",
    1999: "0203 0330 0518 0630 0824 1005 1116 1221",
    2000: "0202 0321 0516 0628 0822 1003 1115 1219",
    2001: "0131 0320 0515 0627 0821 1002 1106 1211",
    2002: "0130 0319 0507 0626 0813 0924 1106 1210",
    2003: "0129 0318 0506 0625 0812 0916 1028 1209",
    2004: "0128 0316 0504 0630 0810 0921 1110 1214",
    2005: "0202 0322 0503 0630 0809 0920 1101 1213",
    2006: "0131 0328 0510 0629 0808 0920 1025 1212",
    2007: "0131 0321 0509 0628 0807 0918 1031 1211",
    2008: "0130 0318 0430 0625 0805 0916 1029 1216",
    2009: "0128 0318 0429 0624 0812 0923 1104 1216",
    2010: "0127 0316 0428 0623 0810 0921 1103 1214",
    2011: "0126 0315 0427 0622 0809 0921 1102 1213",
    2012: "0125 0313 0425 0620 0801 0913 1024 1212",
    2013: "0130 0320 0501 0619 0731 0918 1030 1218",
    2014: "0129 0319 0430 0618 0730 0917 1029 1217",
    2015: "0128 0318 0429 0617 0729 0917 1028 1216",
    2016: "0127 0316 0427 0615 0727 0921 1102 1214",
    2017: "0201 0315 0503 0614 0726 0920 1101 1213",
    2018: "0131 0321 0502 0613 0801 0926 1108 1219",
    2019: "0130 0320 0501 0619 0731 0918 1030 1211",
    2020: "0129 0429 0610 0729 0916 1105 1216",
    2021: "0127 0317 0428 0616 0728 0922 1103 1215",
    2022: "0126 0316 0504 0615 0727 0921 1102 1214",
    2023: "0201 0322 0503 0614 0726 0920 1101 1213",
    2024: "0131 0320 0501 0612 0731 0918 1107 1218",
}
fomc_dates = pd.to_datetime([f"{year}-{day[:2]}-{day[2:]}" for year, days in FOMC.items() for day in days.split()])

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-11-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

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
    "2012 to 2024": returns.loc["2012":"2024"].groupby(relative.loc["2012":"2024"]).mean(),
})
```
{% endcapture %}
{% include ft-chart.html id="pfd-window" src="/assets/data/article-charts.json" label="Average return of the S&P 500 in the five trading days before and after an FOMC announcement, 1994 to 2011 and 2012 to 2024" code=code_window mcp="What were the daily returns of the S&P 500 index ^GSPC between 8 March and 24 March 2022, around the FOMC announcement of 16 March 2022?" %}

**From 1994 to 2011 the announcement day itself averaged 0.34% and the day before 0.14%, while the five days after came to about zero together.** The gain didn't reverse, which is what Lucca and Moench found as well: prices rose into the decision and stayed there.

From 2012 to 2024 the picture is less tidy. The day before the announcement averaged 0.16%, slightly more than the day itself at 0.15%, and the day after gave back 0.15%. With 103 meetings each bar is an average of about a hundred days, so one large day moves it by a few hundredths of a point. My reading is that some of the drift moved a day earlier and that the US close now also carries a larger reaction to the decision. From April 2011 the Fed Chair held press conferences after some of the meetings, and after every meeting from 2019, and the time of the statement varied more. The data shows the timing, not the cause.

## Europe Kept Half of It

The paper found the same drift in the DAX, FTSE 100, CAC 40, IBEX 35 and SMI, between 29 and 52 basis points from 1994 to 2011, and none in the Nikkei 225. Those markets help because they close before the Fed announces, so their return on an FOMC day is all from before the decision. The average return of eight stock indices on the day of a scheduled FOMC announcement, before and after 2012:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

FOMC = {
    1994: "0204 0322 0517 0706 0816 0927 1115 1220",
    1995: "0201 0328 0523 0706 0822 0926 1115 1219",
    1996: "0131 0326 0521 0703 0820 0924 1113 1217",
    1997: "0205 0325 0520 0702 0819 0930 1112 1216",
    1998: "0204 0331 0519 0701 0818 0929 1117 1222",
    1999: "0203 0330 0518 0630 0824 1005 1116 1221",
    2000: "0202 0321 0516 0628 0822 1003 1115 1219",
    2001: "0131 0320 0515 0627 0821 1002 1106 1211",
    2002: "0130 0319 0507 0626 0813 0924 1106 1210",
    2003: "0129 0318 0506 0625 0812 0916 1028 1209",
    2004: "0128 0316 0504 0630 0810 0921 1110 1214",
    2005: "0202 0322 0503 0630 0809 0920 1101 1213",
    2006: "0131 0328 0510 0629 0808 0920 1025 1212",
    2007: "0131 0321 0509 0628 0807 0918 1031 1211",
    2008: "0130 0318 0430 0625 0805 0916 1029 1216",
    2009: "0128 0318 0429 0624 0812 0923 1104 1216",
    2010: "0127 0316 0428 0623 0810 0921 1103 1214",
    2011: "0126 0315 0427 0622 0809 0921 1102 1213",
    2012: "0125 0313 0425 0620 0801 0913 1024 1212",
    2013: "0130 0320 0501 0619 0731 0918 1030 1218",
    2014: "0129 0319 0430 0618 0730 0917 1029 1217",
    2015: "0128 0318 0429 0617 0729 0917 1028 1216",
    2016: "0127 0316 0427 0615 0727 0921 1102 1214",
    2017: "0201 0315 0503 0614 0726 0920 1101 1213",
    2018: "0131 0321 0502 0613 0801 0926 1108 1219",
    2019: "0130 0320 0501 0619 0731 0918 1030 1211",
    2020: "0129 0429 0610 0729 0916 1105 1216",
    2021: "0127 0317 0428 0616 0728 0922 1103 1215",
    2022: "0126 0316 0504 0615 0727 0921 1102 1214",
    2023: "0201 0322 0503 0614 0726 0920 1101 1213",
    2024: "0131 0320 0501 0612 0731 0918 1107 1218",
}
fomc_dates = pd.to_datetime([f"{year}-{day[:2]}-{day[2:]}" for year, days in FOMC.items() for day in days.split()])

indices = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^IBEX", "^SSMI", "^N225"]
toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-11-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close = historical["Close"][indices]
close.index = close.index.to_timestamp()

table = {}
for ticker in indices:
    prices = close[ticker].dropna()
    returns = prices[prices.diff() != 0].pct_change().dropna()  # leaves out the local holiday rows
    fomc_day = pd.Series(returns.index.isin(fomc_dates).astype(float), index=returns.index)
    for period, (start, end) in {"1994 to 2011": ("1994", "2011"), "2012 to 2024": ("2012", "2024")}.items():
        effect = seasonality_model.get_calendar_effect(returns.loc[start:end], fomc_day.loc[start:end], name="FOMC")
        table[(ticker, period)] = effect["Average Return"].to_dict() | {"t-value": effect.loc["Difference", "Test Statistic"]}
table = pd.DataFrame(table).T
```
{% endcapture %}
{% include ft-chart.html id="pfd-markets" src="/assets/data/article-charts.json" label="Average daily return of eight stock indices on FOMC days, 1994 to 2011 and 2012 to 2024" code=code_markets mcp="What were the daily returns of the DAX ^GDAXI, the CAC 40 ^FCHI and the FTSE 100 ^FTSE between 26 July and 5 August 2022, around the FOMC announcement of 27 July 2022?" %}

**From 2012 to 2024 the DAX gained 0.27% on the average FOMC day, about half of its 0.49% from 1994 to 2011, and the gap with its other days still had a t-statistic of 2.5.** The CAC 40 and the FTSE 100 also kept about half, with t-statistics of 2.4 and 2.0. On their other days all of these indices averaged a few hundredths of a percent, so the FOMC day still stands out in European data.

The Nikkei 225 turned the other way. It showed nothing from 1994 to 2011 and 0.36% from 2012 to 2024. Tokyo closes before New York opens, most of a day before the decision, so I wouldn't read much into it. These markets also move together, so eight indices are not eight separate tests.

## Five Days Carry the Later Average

A pattern this large invites a rule: buy the US market at the close the day before a scheduled announcement, sell at the close on the day, and hold Treasury bills in between. It trades eight times a year in each direction. The value of a dollar in the US market held every day, with that rule and in bills, before costs:

{% capture code_rule %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

FOMC = {
    1994: "0204 0322 0517 0706 0816 0927 1115 1220",
    1995: "0201 0328 0523 0706 0822 0926 1115 1219",
    1996: "0131 0326 0521 0703 0820 0924 1113 1217",
    1997: "0205 0325 0520 0702 0819 0930 1112 1216",
    1998: "0204 0331 0519 0701 0818 0929 1117 1222",
    1999: "0203 0330 0518 0630 0824 1005 1116 1221",
    2000: "0202 0321 0516 0628 0822 1003 1115 1219",
    2001: "0131 0320 0515 0627 0821 1002 1106 1211",
    2002: "0130 0319 0507 0626 0813 0924 1106 1210",
    2003: "0129 0318 0506 0625 0812 0916 1028 1209",
    2004: "0128 0316 0504 0630 0810 0921 1110 1214",
    2005: "0202 0322 0503 0630 0809 0920 1101 1213",
    2006: "0131 0328 0510 0629 0808 0920 1025 1212",
    2007: "0131 0321 0509 0628 0807 0918 1031 1211",
    2008: "0130 0318 0430 0625 0805 0916 1029 1216",
    2009: "0128 0318 0429 0624 0812 0923 1104 1216",
    2010: "0127 0316 0428 0623 0810 0921 1103 1214",
    2011: "0126 0315 0427 0622 0809 0921 1102 1213",
    2012: "0125 0313 0425 0620 0801 0913 1024 1212",
    2013: "0130 0320 0501 0619 0731 0918 1030 1218",
    2014: "0129 0319 0430 0618 0730 0917 1029 1217",
    2015: "0128 0318 0429 0617 0729 0917 1028 1216",
    2016: "0127 0316 0427 0615 0727 0921 1102 1214",
    2017: "0201 0315 0503 0614 0726 0920 1101 1213",
    2018: "0131 0321 0502 0613 0801 0926 1108 1219",
    2019: "0130 0320 0501 0619 0731 0918 1030 1211",
    2020: "0129 0429 0610 0729 0916 1105 1216",
    2021: "0127 0317 0428 0616 0728 0922 1103 1215",
    2022: "0126 0316 0504 0615 0727 0921 1102 1214",
    2023: "0201 0322 0503 0614 0726 0920 1101 1213",
    2024: "0131 0320 0501 0612 0731 0918 1107 1218",
}
fomc_dates = pd.to_datetime([f"{year}-{day[:2]}-{day[2:]}" for year, days in FOMC.items() for day in days.split()])

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
factors = factors.loc["1994-01-01":"2024-12-31"]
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
    for period, (start, end) in {"1994 to 2011": ("1994", "2011"), "2012 to 2024": ("2012", "2024")}.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="pfd-rule" src="/assets/data/article-charts.json" label="Value of one dollar in the US stock market held every day, only on FOMC days, and in Treasury bills, 1994 to 2024" code=code_rule mcp="What were the daily returns of the S&P 500 index ^GSPC on 17 December 2014, 29 April 2020, 16 March 2022, 4 May 2022 and 27 July 2022?" %}

**From 1994 to 2011 the rule returned 6.0% a year before costs, against 7.8% for holding the market, and from 2012 to 2024 it returned 2.5% against 14.7%.** In the early years it came close to the market while it held shares on 3% of the days, with a yearly volatility of 3.6% against 19.9%. Against bills it broke even at a cost of 0.17% per trade. From 2012 the break-even fell to 0.07%, and the rule earned barely more than the 1.3% a year of bills.

The sensitivity check splits the two periods. Without its five largest FOMC days, two of them in 2008, the 1994 to 2011 average still comes to 0.21%, and without 2008 altogether 0.27%. From 2012 to 2024 the five largest were 17 December 2014, 29 April 2020 and three days in 2022, each between 2.0% and 3.0%. Without them the FOMC average falls to 0.02%, below the 0.05% of an ordinary day, so the later gap rests on those five days.

The other trap is the sample. There are only eight meetings a year, so 18 years give 144 observations, and a few crisis days such as 16 December 2008, when the index rose 5.1% on the day the Fed cut its target to a range of 0 to 0.25%, weigh heavily on any average. [Alexander Kurov, Marketa Halova Wolfe and Thomas Gilbert](https://doi.org/10.1016/j.frl.2020.101781){:target="_blank"} extended the paper's sample to 2019 and found the drift had essentially disappeared after 2015.

## What This Means for Positioning Around Fed Days

From 1994 to 2011 eight days a year carried about half of the S&P 500's price gain: 0.34% on the average day of a scheduled Fed announcement against 0.02% on the other days. The same pattern was there on meeting days from 1980 to 1993, before the Fed announced anything. After the paper of 2011 the American gap shrank to 0.15% against 0.05%, and without its five largest days it was gone, while the large European markets kept about half of theirs to 2024.

For a professional the result is mostly about risk. From 1994 to 2011 investors were paid for holding US stocks into a Fed decision, and from 2012 to 2024 that payment was too uneven to count on. A trade or a hedge placed the day before a decision no longer comes with a tailwind in American data, and a backtest that includes FOMC days should show its result with and without them, per decade.

The series to watch is the return on FOMC days against other days over a rolling ten years, per market, with the t-statistic of the difference and the European indices next to the S&P 500. A gap of a few hundredths of a point, as in the US from 2012 to 2024, is too small to trade after costs. A European gap of 0.2 to 0.3 percentage points with a t-statistic above 2, as in the DAX and the CAC 40, is the part of the old pattern that held.

### Data and method

**Source:** the S&P 500's daily closing prices and volumes from December 1979 to December 2024 and the closing prices of seven other stock indices from November 1993 to December 2024, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, January 1994 to December 2024. The meeting dates from the Federal Reserve's [meeting calendars](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm){:target="_blank"} and its historical pages per year.

**How the series is built:** an FOMC day is the last day of a scheduled meeting, the day the decision is announced since 1994: 115 days from 1980 to 1993 and 247 from 1994 to 2024. Conference calls, unscheduled meetings and notation votes are left out, as are the cancelled meeting of March 2020 and the meeting of 15 September 2003, which was about communication and came a day before the scheduled one. Index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares, with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** I left out the rows on which an index repeated the previous close, which Yahoo Finance adds on holidays; for the S&P 500 only those without volume. The averages and t-statistics come from a regression on an FOMC-day dummy with Newey-West standard errors. For the rule I held French's market on FOMC days and his bill rate on all other days. Lucca and Moench measure from 2 pm to 2 pm and in excess of bills; close-to-close price returns include the afternoon after the decision, so my averages are lower than theirs.

**Limits:** index returns are before costs and taxes, and the rule is a test, not a strategy that was run. Before 1994 a meeting day was the last day before investors could see signs of the decision, not an announcement day, Lucca and Moench leave out 18 December 1990, when the Board announced a discount rate cut on the meeting day, and 26 March 1996, when the statement came out in the morning; I keep both. The eight markets move together, so they are not eight separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files directly and has the calendar-effect test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code with the FOMC dates written out, and the MCP button a question that returns the index returns around one of the announcements, as the MCP server has no FOMC calendar.

**Further reading:** David Lucca and Emanuel Moench, [The Pre-FOMC Announcement Drift](https://doi.org/10.1111/jofi.12196){:target="_blank"} (Journal of Finance, 2015). Anna Cieslak, Adair Morse and Annette Vissing-Jorgensen, [Stock Returns over the FOMC Cycle](https://doi.org/10.1111/jofi.12818){:target="_blank"} (Journal of Finance, 2019). Alexander Kurov, Marketa Halova Wolfe and Thomas Gilbert, [The Disappearing Pre-FOMC Announcement Drift](https://doi.org/10.1016/j.frl.2020.101781){:target="_blank"} (Finance Research Letters, 2021).

{% include ft-charts-script.html %}

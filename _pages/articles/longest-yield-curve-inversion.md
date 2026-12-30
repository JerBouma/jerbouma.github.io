---
title: "The Longest Yield Curve Inversion and the Missing Recession"
seo_title: "Yield Curve Inversion 2022 to 2024: Two Years, No Recession"
date: 2036-11-04 15:00:00 +0100
last_modified_at: 2036-11-04
permalink: /articles/longest-yield-curve-inversion
excerpt: "From October 2022 to December 2024 a three-month US Treasury bill paid more than a ten-year Treasury on every trading day, the longest unbroken inversion in data back to 1962. Every earlier inversion since 1990 bar one was followed by a recession. This one was not, at least not by the end of 2025."
description: "The 2022 to 2024 yield curve inversion explained: why the 10-year minus 3-month Treasury spread stayed below zero for two years, the longest since 1962, and why no recession followed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For two years the US government paid more to borrow for three months than for ten years. Bond investors have read that as a recession warning for half a century."
cover:
  image: /assets/images/articles/longest-yield-curve-inversion/cover.jpg
  alt: "Federal Reserve Chair Jerome Powell stands at a wooden lectern on the left of a bright press room and speaks to rows of reporters seated at long white tables with laptops, under a ceiling of studio lights."
  credit: "Chair Powell at the FOMC press conference of 3 May 2023, Federal Reserve, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:NZ74135_(52868191464).jpg"
  position: "50% 60%"
  creator: "Federal Reserve"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the afternoon of 3 May 2023, Jerome Powell told reporters at the Federal Reserve that the central bank had raised its interest rate for the tenth time in a little over a year. The next day the gap between the yield on a ten-year US Treasury and a three-month Treasury bill reached its widest of the whole episode, the wrong way round. Lending to the government for three months paid almost two percentage points a year more than lending to it for ten years. Normally it is the other way around, because tying up money for longer asks for a reward.

How long did short rates stay above long ones, and what came after? The curve stayed inverted on every trading day from late October 2022 to mid-December 2024, the longest unbroken inversion in monthly data that go back to 1962. Every earlier inversion since 1990 bar a brief one in 1998 came before a recession, and so did most of those before. This time unemployment hardly rose, and no recession had begun by the end of 2025. It matters because the inverted curve is the recession signal that bond investors, central banks and banks watch most, and because an inverted curve squeezes anyone who borrows short and lends long. I follow it in the daily Treasury yield curve of the US Department of the Treasury, 1990 to 2025, and the US unemployment rate since 2000.

## The Fed Lifted Short Rates Far Faster Than Long Ones Rose

Inflation in the United States had reached its highest in four decades by early 2022, after the pandemic, supply problems and then Russia's invasion of Ukraine in February pushed up prices. The Federal Reserve raised its rate for the first time on 16 March 2022, from close to zero,[^hike] and then moved faster than at any time since the early 1980s, in steps of three quarters of a point through the summer and autumn. The last rise came in July 2023 and took the rate to between 5.25% and 5.5%.[^last] The yield on a three-month bill follows that policy rate almost one for one. The ten-year yield did not:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2021-01-01", end_date="2025-12-31")

rates = fixedincome.get_treasury_rates(maturities=["3M", "10Y"])
rates_2021_to_2024 = rates.loc["2021-01-01":"2024-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="lyi-rates" src="/assets/data/article-charts.json" label="Yields of the 3-month Treasury bill and the 10-year Treasury, daily from 2021 to 2024 and from 2021 to 2025" code=code_rates mcp="According to the US Department of the Treasury, what were the daily par yields of the 3-month bill and the 10-year Treasury from January 2021 to December 2025?" %}

**Between the start of 2022 and May 2023 the three-month yield rose by about five percentage points, the ten-year yield by less than two.**

The ten-year yield is in effect a bet on where short rates will be, on average, over the next ten years. Bond investors believed the Fed would win against inflation and then have to cut again, perhaps because it had pushed the economy into a recession. So they were happy to lock in a long yield below the bill rate. With the ten-year yield below the bill rate, the market was in effect saying that rates were at or close to their peak.

## Short Rates Stayed Above Long Ones for More Than Two Years

The curve first turned upside down in late October 2022 and then stayed that way. Investors kept expecting cuts that did not come, and the Fed kept saying it would hold its rate high until inflation was clearly on its way down:

{% capture code_spread %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

# 10-year minus 3-month par yield, daily
spread = fixedincome.get_yield_curve_spread(long_maturity=10, short_maturity=0.25, period="daily")
spread_2021_to_2025 = spread.loc["2021-01-01":"2025-12-31"]

# the longest unbroken inversion in monthly data from 1962 (10-year minus 3-month bill, monthly averages)
economics = Economics(start_date="1962-01-01", end_date="2025-12-31")
monthly = economics.get_yield_curve_recession_probability()["Term Spread"]
inverted = monthly < 0
runs = inverted[inverted].groupby((inverted != inverted.shift()).cumsum()[inverted]).size()
```
{% endcapture %}
{% include ft-chart.html id="lyi-spread" src="/assets/data/article-charts.json" label="10-year Treasury yield minus the 3-month bill yield, daily from 2021 to 2025 and from 1990 to 2025" code=code_spread mcp="According to the US Department of the Treasury, what was the daily spread between the 10-year and the 3-month Treasury par yields from January 1990 to December 2025?" %}

**For 534 trading days in a row, a little over two years, the three-month bill paid more than the ten-year Treasury.**

Earlier inversions came and went within a few months, with breaks in between. The one of 1978 to 1981, when the Fed, from 1979 under Paul Volcker, pushed rates to record highs to stop inflation, was deeper and, counted with its breaks, longer. But no inversion since at least 1962 lasted as long without a break.

An inverted curve has winners and losers. Savers did well, because money market funds and short deposits now paid more than long bonds, and a lot of money moved into them. Banks were on the other side. A bank lends long, in mortgages and bonds, and borrows short, from depositors, so it earns the gap between the two. When short rates rose above long ones, that gap closed, and the long bonds that banks had bought in the years of low rates lost value. In March 2023 Silicon Valley Bank, which had put a large part of its deposits into long bonds, failed after its depositors ran (see [the collapse of Silicon Valley Bank](/articles/silicon-valley-bank-collapse-2023)). The two-year Treasury yield fell by about a full percentage point in three trading days, the largest fall in this data since 1990, as markets bet that the Fed would have to stop. It raised its rate twice more and only stopped in the summer.

By the end of 2025 the curve sloped the right way again: the ten-year yield was about half a percentage point above the three-month yield in December 2025.

## The Recession Everyone Expected Did Not Come

The inverted curve had an unusually good record. Since 1990 the ten-year yield had fallen below the three-month yield four times. A brief dip during the Russian default and the collapse of the hedge fund Long-Term Capital Management in 1998 came to nothing, but the other three were followed by a recession within about two years: in 2001 after the dot-com bubble, in 2007 when the housing bust turned into the financial crisis, and in 2020 when the pandemic shut down the economy. That record is tested more fully in [the yield curve as a recession signal](/articles/yield-curve-inversion-recession). The Fed's own staff expected the same in 2023: in March they forecast "a mild recession starting later this year".[^march] What happened to jobs after each inversion shows how differently it went:

{% capture code_jobs %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2000-01-01", end_date="2025-12-31")
economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

# the first month in which the average 10-year minus 3-month spread was below zero
spread = fixedincome.get_yield_curve_spread(long_maturity=10, short_maturity=0.25, period="daily")["10Y-3M"]
spread.index = pd.PeriodIndex(spread.index.astype(str), freq="D")
monthly = spread.groupby(spread.index.asfreq("M")).mean()
firsts = {year: str(monthly.loc[year_from:year_to][monthly.loc[year_from:year_to] < 0].index[0])
          for year, year_from, year_to in [("2000", "2000", "2001"), ("2006", "2006", "2007"), ("2022", "2022", "2024")]}

# unemployment from that month on, 37 months
unemployment = economics.get_unemployment_rate(countries="United States", period="monthly")["United States"]
unemployment.index = unemployment.index.astype(str)
after_inversion = pd.DataFrame({
    year: unemployment.iloc[unemployment.index.get_loc(first):unemployment.index.get_loc(first) + 38].reset_index(drop=True)
    for year, first in firsts.items()
})
```
{% endcapture %}
{% include ft-chart.html id="lyi-jobs" src="/assets/data/article-charts.json" label="US unemployment rate in the 37 months after the curve inverted in 2000, 2006 and 2022" code=code_jobs mcp="What was the monthly US unemployment rate from July 2000 to August 2003, from August 2006 to September 2009 and from November 2022 to December 2025?" %}

**Three years after the curve inverted in 2006 unemployment had about doubled; three years after 2022 it had risen by less than one percentage point.**

By the summer of 2023 the Fed's staff had dropped their recession forecast, because spending and jobs had held up better than they expected.[^july] The data here shows the timing, not why the signal failed this time. My reading is that the higher rates reached the economy far more slowly than in the past. Most American homeowners have a mortgage with a rate fixed for 30 years, and many had locked in rates of around 3% in 2020 and 2021. Many companies had borrowed for long at low rates as well, households still had savings from the pandemic, and the government kept running large deficits. Next to that, the inversion itself may have said less than before: after years of the Fed buying long bonds, the ten-year yield held a smaller premium for lending long, so it took less to push it below the bill rate.

## Then and Now: The Curve Righted Itself Through Long Rates

In both 2007 and 2024 the Fed began to cut its rate on 18 September, both times by half a percentage point.[^cut] In 2007 the curve had already turned positive a few months before, and a recession began that December. In 2024 the curve was still inverted on the day of the cut. What happened next to the two yields shows what the bond market believed each time:

{% capture code_cuts %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2007-01-01", end_date="2025-12-31")

rates = fixedincome.get_treasury_rates(maturities=["3M", "10Y"]).dropna()
rates.index = rates.index.astype(str)

# 320 trading days from the first cut, day 0 = 18 September 2007 and 18 September 2024
windows = {day: rates.iloc[rates.index.get_loc(day):rates.index.get_loc(day) + 320].reset_index(drop=True)
           for day in ["2007-09-18", "2024-09-18"]}
ten_year = pd.DataFrame({day: window["10 Year"] for day, window in windows.items()})
three_month = pd.DataFrame({day: window["3 Month"] for day, window in windows.items()})
```
{% endcapture %}
{% include ft-chart.html id="lyi-cuts" src="/assets/data/article-charts.json" label="10-year Treasury and 3-month bill yields in the 320 trading days after the Federal Reserve's first cut, 2007 and 2024" code=code_cuts mcp="According to the US Department of the Treasury, what were the daily par yields of the 3-month bill and the 10-year Treasury from September 2007 to December 2008 and from September 2024 to December 2025?" %}

**After the first cut of 2024 the ten-year yield rose by almost a percentage point by the end of the year, where in 2007 it fell.**

In 2007 and 2008 the cuts came quickly as the financial crisis spread, the bill yield fell close to zero and investors fled into long Treasuries as well. In 2024 the bill yield came down only slowly, and the curve turned positive in mid-December mostly because the ten-year yield went up. Investors no longer expected a recession to force the Fed into deep cuts, and they asked more for lending to a government with large deficits for ten years. The curve slipped back below zero on and off from March 2025, around the time the new tariffs of April raised fears for growth and the Fed held its rate for most of the year, and only turned clearly positive after it resumed cutting in September. In December 2025 the ten-year yield was 4.18%, the three-month yield 3.67% and unemployment 4.4%.

A curve that has turned the right way up can still come before a recession: in 2001 and 2007 the recession began only after the curve had turned positive again, as the Fed cut. For the next inversion, the two series I would watch are the same as the ones here: the ten-year minus three-month spread, and whether the unemployment rate starts to rise from its low. The spread has warned before nearly every US recession, and the 2022 episode shows that it can also stay inverted for two years without one following.

[^hike]: [Federal Reserve, FOMC statement of 16 March 2022](https://www.federalreserve.gov/newsevents/pressreleases/monetary20220316a.htm){:target="_blank"}
[^last]: [Federal Reserve, FOMC statement of 26 July 2023](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230726a.htm){:target="_blank"}
[^march]: [Federal Reserve, Minutes of the Federal Open Market Committee, 21 and 22 March 2023](https://www.federalreserve.gov/monetarypolicy/fomcminutes20230322.htm){:target="_blank"}
[^july]: [Federal Reserve, Minutes of the Federal Open Market Committee, 25 and 26 July 2023](https://www.federalreserve.gov/monetarypolicy/fomcminutes20230726.htm){:target="_blank"}
[^cut]: [Federal Reserve, FOMC statement of 18 September 2024](https://www.federalreserve.gov/newsevents/pressreleases/monetary20240918a.htm){:target="_blank"}

### Data and method

**Source:** the daily Treasury par yield curve rates of the US Department of the Treasury, 1990 to 2025, and the monthly US unemployment rate of the Bureau of Labor Statistics, 2000 to 2025. The comparison with 1962 to 1989 uses the monthly 10-year yield and 3-month bill rate behind the New York Fed's yield curve model. Recession dates are those of the National Bureau of Economic Research.

**How the series is built:** par yields are the coupons at which a new Treasury of each maturity would sell at par, as bond-equivalent yields. The spread is the 10-year par yield minus the 3-month par yield on the same day, the measure the New York Fed uses for its recession model.

**What I did to it:** I counted an inversion as a day with a negative spread and the length of the inversion as the run of trading days in a row below zero. For the unemployment chart I took the first month in which the average daily spread was below zero (July 2000, August 2006 and November 2022) and lined up the 37 months after it. For the first cuts I counted trading days from 18 September 2007 and 18 September 2024. October 2025 has no unemployment rate, because the Bureau of Labor Statistics did not publish one during the government shutdown.

**Limits:** the Treasury's daily curve starts in 1990, so the comparison with earlier inversions rests on monthly averages, which smooth out short dips. Whether an inversion is "the longest" depends on how breaks are counted: with breaks of a few months counted as part of it, the inversion of 1978 to 1981 lasted longer. The reasons the recession did not come are my reading of the timing, which the data cannot prove.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Treasury yield curve and the US unemployment rate directly, without a key ([Fixed Income docs](/projects/financetoolkit/docs/fixedincome)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Arturo Estrella and Frederic Mishkin, "[The Yield Curve as a Predictor of U.S. Recessions](https://www.newyorkfed.org/medialibrary/media/research/current_issues/ci2-7.pdf){:target="_blank"}" (Federal Reserve Bank of New York, Current Issues in Economics and Finance, 1996), the paper behind the 10-year minus 3-month measure. Federal Reserve, "[Minutes of the FOMC, 25 and 26 July 2023](https://www.federalreserve.gov/monetarypolicy/fomcminutes20230726.htm){:target="_blank"}", where the staff dropped their forecast of a recession.

{% include ft-charts-script.html %}

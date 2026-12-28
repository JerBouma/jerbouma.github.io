---
title: "VIX Spikes Tested: A Few Long Crises Carried the Gains"
seo_title: "Stock Returns After VIX Spikes, Tested 1990 to 2025"
date: 2036-01-08 15:00:00 +0100
last_modified_at: 2036-01-08
permalink: /articles/vix-spikes-stock-returns
excerpt: "In the year after a day with the VIX above 30, the S&P 500 returned about 25% with dividends, twice the 12% after an average day. Counted once per spike, from the first close above 30, it was about 10%."
description: "Stock returns after VIX spikes, tested on the S&P 500 from 1990 to 2025: high fear came before better years, but mostly in a few long crises and after the peak."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The VIX is known as Wall Street's fear gauge, and buying when it is high is old market wisdom. Does a spike in fear really come before good years for stocks, and could an investor have used it on the day?"
key_points:
  - "In the year after a day with the VIX above 30, the S&P 500 returned about 25% with dividends, against 12% after an average day (1990 to 2024)."
  - "More than half of those days fell in three long crises. Counted once per spike, the year after the first close above 30 returned about 10%."
  - "From 1928 to 1945 the year after the first spike in volatility lost about 6% on average, and in the euro area from 2000 about 2%."
cover:
  image: /assets/images/articles/vix-spikes-stock-returns/cover.jpg
  alt: "A pale figure with an open mouth holds its hands to its face on a bridge railing, with a dark blue fjord behind it."
  credit: "The Scream, Edvard Munch, 1893, National Museum of Art, Architecture and Design, Oslo, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Edvard_Munch,_1893,_The_Scream,_oil,_tempera_and_pastel_on_cardboard,_91_x_73_cm,_National_Gallery_of_Norway.jpg"
  position: "50% 45%"
  creator: "Edvard Munch"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 16 March 2020, five days after the World Health Organization declared a pandemic, the VIX closed at 82.7, its highest close from 1990 to 2025. Over the next 12 months the S&P 500 returned 69% with dividends.

Does a spike in the VIX point to good years for stocks? On average it did. In the year after a day with the VIX above 30, the S&P 500 returned about 25%, twice the 12% after an average day. That fits the textbook idea that investors are paid for bearing risk, so the expected return is higher when risk is high. It also fits the textbook warning that timing the market is hard. More than half of those days fell in three long crises, and an investor who bought on the first close above 30 of each spike earned about 10% in the next year, no more than after an average day. I test this on Cboe's VIX and the S&P 500 with dividends from 1990 to 2025, with checks on the S&P 500 back to 1928 and on the euro area.

## The Fear Gauge Spends Most of Its Time Below 20

The VIX is the volatility of the S&P 500 that the prices of its options imply for the next 30 days, in annualised percentage points. Robert Whaley designed it for the Chicago Board Options Exchange, which launched it in 1993,[^whaley93] and in 2000 he called it the investor fear gauge.[^whaley00] Since 2003 Cboe has calculated it from a wide range of S&P 500 options.[^cboe] A reading of 30 means the options market expects the index to move about 1.9% on a typical day, against about 1% on an average day since 1990.

Most of the time the VIX is calm, and it jumps in a crisis:

{% capture code_history %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

# the VIX: one-month implied volatility of the S&P 500, daily, as a fraction (0.30 is a VIX of 30)
volatility = economics.get_implied_volatility(markets="US Equity")
vix = volatility[("US Equity", "1M")].dropna() * 100

# the highest close of each week, and how often the VIX closed above 30
weekly = vix.groupby(vix.index.to_timestamp().to_period("W-FRI")).max()
above_30 = (vix > 30).mean()
```
{% endcapture %}
{% include ft-chart.html id="vxs-history" src="/assets/data/article-charts.json" label="The VIX, 1990 to 2025" code=code_history mcp="What was the daily close of the VIX, the one-month implied volatility of the S&P 500, from January 1990 to December 2025, and on what share of days did it close above 30?" %}

From 1990 to 2025 the VIX averaged about 19 and closed below 20 on almost two days in three. **It closed above 30 on about one trading day in twelve.** Those days come in bunches. The VIX passed 40 during the collapse of the hedge fund Long-Term Capital Management in 1998, reached 80.9 in November 2008, after Lehman Brothers failed, and 82.7 in March 2020. In April 2025 it went past 50 again in the sell-off after the United States announced sweeping import tariffs.

## After Days Above 30, the Next Year Returned About Twice as Much

To test the idea, I put every trading day from 1990 to 2025 in a group by the VIX at its close and measure what the S&P 500 returned from that close over the next year, with dividends reinvested. The days of high fear stand out:

{% capture code_levels %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

volatility = economics.get_implied_volatility(markets="US Equity")
vix = volatility[("US Equity", "1M")].dropna() * 100
vix.index = vix.index.to_timestamp()

# the S&P 500 Total Return index, with dividends reinvested
toolkit = Toolkit(["^SP500TR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

price = toolkit.get_historical_data()["Adj Close"]
price.index = price.index.to_timestamp()

# returns over the next month, 3 months and 12 months, on the index's own trading days
days = pd.DataFrame({"vix": vix.reindex(price.index)})
for name, ahead in {"Next month": 21, "Next 3 months": 63, "Next 12 months": 252}.items():
    days[name] = price.shift(-ahead) / price - 1
days = days.dropna(subset=["vix"])

# the next month's realised volatility of daily returns, annualised
daily = price.pct_change()
days["Next month's volatility"] = (daily[::-1].rolling(21).std()[::-1].shift(-1) * 252**0.5).reindex(days.index)

groups = pd.cut(days["vix"], [0, 15, 20, 25, 30, 40, 1000], labels=["Below 15", "15 to 20", "20 to 25", "25 to 30", "30 to 40", "Above 40"])
by_level = days.groupby(groups, observed=False).mean()
by_level.loc["All days"] = days.mean()
```
{% endcapture %}
{% include ft-chart.html id="vxs-levels" src="/assets/data/article-charts.json" label="S&P 500 returns after each level of the VIX, 1990 to 2025" code=code_levels mcp="Using the daily close of the VIX and the S&P 500 Total Return index (^SP500TR) from 1990 to 2025, what was the average return of the S&P 500 over the next 12 months after days with the VIX below 15, 15 to 20, 20 to 25, 25 to 30, 30 to 40 and above 40, and after all days?" %}

**In the year after a day with the VIX above 30, the S&P 500 returned about 25%, against 12% after an average day.** After days above 40 it was more than a third. This is what the theory expects. Kenneth French, William Schwert and Robert Stambaugh found in 1987 that the expected return of the stock market rises with the volatility investors can see coming.[^fss] When the options market prices in a lot of risk, buyers of shares ask for a higher return to carry it.

The risk was real as well. In the month after a day above 30, the S&P 500 moved about twice as much as after an average day, and the worst year after such a day, from the middle of March 2008, lost 40%. The pattern is also not a straight line. The weakest years followed a VIX between 20 and 25, while the calmest days, below 15, were followed by about 13%, close to an average day.

## Counted Once per Spike, Most of the Gain Was Gone

The 732 days with the VIX above 30 are not 732 separate tests. Neighbouring days share most of their next year, and the days come in about 20 spells of high fear. Three long crises, the end of the dot-com bust in 2002, the financial crisis of 2008 and 2009 and the pandemic of 2020, hold more than half of them. They weigh heavily in the average, and they ended in strong recoveries. Giving each spell the same weight brings the 25% down to about 16%, against 12% after an average day, a gap that could simply be chance.

An investor who acted on the day had another problem. When the VIX first closed above 30, nobody knew how far it would rise, and the year ahead looked very different from the first close than from the peak:

{% capture code_spells %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

volatility = economics.get_implied_volatility(markets="US Equity")
vix = volatility[("US Equity", "1M")].dropna() * 100
vix.index = vix.index.to_timestamp()

toolkit = Toolkit(["^SP500TR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

price = toolkit.get_historical_data()["Adj Close"]
price.index = price.index.to_timestamp()

days = pd.DataFrame({"price": price, "next_year": price.shift(-252) / price - 1, "vix": vix.reindex(price.index)}).dropna(subset=["vix"])

# a spell starts with a close above 30 after at least 63 trading days at or below it
spells, above = [], (days["vix"] > 30).to_numpy()
for i in range(len(days)):
    if above[i]:
        if spells and i - spells[-1][1] <= 63:
            spells[-1][1] = i
        else:
            spells.append([i, i])

rows = {}
for start, end in spells:
    spell = days.iloc[start : end + 1]
    peak = spell["vix"].idxmax()
    rows[days.index[start].strftime("%b %Y")] = {
        "From the first close above 30": days["next_year"].iloc[start],
        "From the highest close, known afterwards": days.loc[peak, "next_year"],
        "Largest fall within a year": days["price"].iloc[start : start + 253].min() / days["price"].iloc[start] - 1,
    }
by_spell = pd.DataFrame(rows).T
```
{% endcapture %}
{% include ft-chart.html id="vxs-spells" src="/assets/data/article-charts.json" label="S&P 500 returns after each spell of a VIX above 30, 1990 to 2024" code=code_spells mcp="For each spell of the VIX above 30 from 1990 to 2025, starting with a close above 30 after at least three months below it, what did the S&P 500 Total Return index (^SP500TR) return over the next 12 months from the first close above 30 and from the highest close of the spell?" %}

**From the first close above 30, the next year returned about 10% on average, no more than after an average day.** It was positive in 13 of the 19 spells with a full year after them, while the year after an average day was positive more than four times in five. From the highest close of each spell the year returned about 19%, but the highest close is only known once the VIX has come down again. A higher line did better: the first close above 35 or above 40 was followed by about a fifth, but with 16 and 9 spells that too could simply be chance.

The first spike often came early in a long fall. The spell of the financial crisis began on 15 September 2008, the day Lehman Brothers filed for bankruptcy, and the S&P 500 fell another 42% within the next year. The spells that began in 2000 and 2001, as the dot-com bubble burst, and in December 2021, just before the rate rises of 2022, went the same way. On average, the index fell about 13% below its level of the first close at some point in the following year.

## Before 1946 and in Europe, the First Spike Came Before Losses

The VIX only starts in 1990, which leaves 36 years and about 20 spells. To go further back, I use the realised volatility of the S&P 500, the size of its daily moves over the past month, as a stand-in. It tracks the VIX closely from 1990, and it gives the same answer over that period: the first spike was no better than an average day. Before 1990 the result depends on the decade:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit


def spell_starts(fear, line=30, gap=63):
    """The first day above the line after at least `gap` trading days at or below it."""
    starts, last = [], None
    for i, value in enumerate(fear.to_numpy()):
        if value > line:
            if last is None or i - last > gap:
                starts.append(fear.index[i])
            last = i
    return starts


# the S&P 500 price index since 1928, and its realised volatility over the past 21 trading days
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

sp500 = toolkit.get_historical_data()["Close"]
sp500.index = sp500.index.to_timestamp()
realised = np.log(sp500).diff().rolling(21).std() * np.sqrt(252) * 100
next_year = sp500.shift(-252) / sp500 - 1

before = {}
for name, (a, b) in {"1928 to 1945": ("1928", "1945"), "1946 to 1989": ("1946", "1989"), "1990 to 2025": ("1990", "2025")}.items():
    fear = realised.loc[a:b].dropna()
    before[name] = {"After the first day above 30": next_year[spell_starts(fear)].mean(), "All days": next_year.reindex(fear.index).mean()}
before = pd.DataFrame(before).T

# the euro area: the VSTOXX and the Euro Stoxx 50
economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

vstoxx = economics.get_implied_volatility(markets="Euro Area Equity")[("Euro Area Equity", "1M")].dropna() * 100
vstoxx.index = vstoxx.index.to_timestamp()

europe = Toolkit(["^STOXX50E"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")

stoxx = europe.get_historical_data()["Close"]
stoxx.index = stoxx.index.to_timestamp()
eu = pd.DataFrame({"next_year": stoxx.shift(-252) / stoxx - 1, "vstoxx": vstoxx.reindex(stoxx.index)}).dropna(subset=["vstoxx"])
groups = pd.cut(eu["vstoxx"], [0, 20, 25, 30, 40, 1000], labels=["Below 20", "20 to 25", "25 to 30", "30 to 40", "Above 40"])
euro_area = eu.groupby(groups, observed=False)["next_year"].mean()
euro_area.loc["All days"] = eu["next_year"].mean()
euro_first_spike = eu["next_year"][spell_starts(eu["vstoxx"])].mean()
```
{% endcapture %}
{% include ft-chart.html id="vxs-checks" src="/assets/data/article-charts.json" label="Checks of the returns after high volatility, 1928 to 2025" code=code_checks mcp="Using the S&P 500 index (^GSPC) from 1928 to 2025 and its realised volatility over the past 21 trading days, annualised, what was the average price return over the next 12 months after the first day of each spell with volatility above 30, for 1928 to 1945, 1946 to 1989 and 1990 to 2025, and how does that compare with all days?" %}

**From 1928 to 1945, the year after the first spike above 30 lost about 6% on average, and it was positive in only one of seven spells.** Those spells began with the Wall Street Crash of 1929 and ran through the Great Depression, when the market kept falling for almost three years, and the recession of 1937 and 1938. A reading of 30 then rightly said that risk was high, and the high volatility lasted for years. From 1946 to 1989 the same rule worked every time, in seven spells out of seven, with the crash of October 1987 as the last.

The euro area gives the second warning. The VSTOXX, the euro area's version of the VIX for the Euro Stoxx 50, closed above 30 on almost a fifth of the days from 2000 to 2025, through the dot-com bust, the financial crisis and the euro crisis of 2010 to 2012. Days above 40 came before a good year, but the year after the first close above 30 in a spell lost about 2% on average, against a 2% gain after an average day.

## What This Means for Reading a VIX Spike

Over 36 years of US data, the VIX mostly behaved the way the textbooks say a price of risk should. When it was high, the S&P 500 went on to earn more, about twice as much in the year after a day above 30 as after an average day, and it swung about twice as hard along the way. That fits a reward for carrying risk when others want to shed it, the same idea that explains why [the variance risk premium](/articles/variance-risk-premium) has paid sellers of volatility over the long run.

As a timing signal on the day, it was much weaker. The gain came mostly from three long crises and from the days around the peak, which are only clear afterwards. The first close above 30 was followed by an average year and an average further fall of about 13%, and before 1946 and in the euro area by losses. For a professional, a VIX spike is better read as a sign that expected returns and risk are both higher than usual than as a sign that the fall is over. My reading is that it depends on what sits behind the spike, which the data shows only in hindsight: a sharp scare in a growing economy, like 1998, 2011 or December 2018, came before far better years than the start of a long bear market, like 2000 or 2008. Next to that, a spike in the VIX can hurt the products built on it, as [the short-volatility funds found out in February 2018](/articles/volmageddon-2018).

[^whaley93]: [Robert E. Whaley, Derivatives on Market Volatility: Hedging Tools Long Overdue, Journal of Derivatives 1(1), 1993, 71-84](https://doi.org/10.3905/jod.1993.407868){:target="_blank"}
[^whaley00]: [Robert E. Whaley, The Investor Fear Gauge, Journal of Portfolio Management 26(3), 2000, 12-17](https://doi.org/10.3905/jpm.2000.319728){:target="_blank"}
[^cboe]: [Cboe, Volatility Index Methodology: Cboe Volatility Index](https://cdn.cboe.com/api/global/us_indices/governance/VIX_Methodology.pdf){:target="_blank"}
[^fss]: [Kenneth R. French, G. William Schwert and Robert F. Stambaugh, Expected Stock Returns and Volatility, Journal of Financial Economics 19(1), 1987, 3-29](https://doi.org/10.1016/0304-405X(87)90026-2){:target="_blank"}

### Data and method

**Source:** Cboe's VIX index and STOXX's VSTOXX index, the one-month implied volatility of the S&P 500 and the Euro Stoxx 50, daily from January 1990 and January 1999. The S&P 500 Total Return index (^SP500TR) from January 1988, the S&P 500 price index (^GSPC) from December 1927 daily closes via Yahoo Finance, and the Euro Stoxx 50 price index (^STOXX50E) from March 2000 via FinancialModelingPrep. All data to 31 December 2025.

**How the series is built:** the VIX is calculated from the prices of S&P 500 options over a wide range of strike prices and expressed as an annualised volatility in percentage points; Cboe launched this method on 22 September 2003 and back-tested it to January 1990. The VSTOXX is built the same way from options on the Euro Stoxx 50. The total return index reinvests the dividends of the S&P 500.

**What I did to it:** for each trading day I took the return of the index over the next 21, 63 and 252 trading days, counted on the index's own calendar, and matched it to the volatility index of the same day; days where one of the two is missing are left out. Returns are in dollars or euros, before inflation. A spell starts with a close above 30 after at least 63 trading days at or below it and ends when the index has stayed at or below 30 for 63 trading days; the spell of April 2025 has no full year after it and is left out of the averages. In the equal-weight check each spell's days above 30 are averaged first and the spells then count once each. The three long crises that hold more than half of the days above 30 are July 2002 to March 2003, September 2008 to July 2009 and February 2020 to February 2021; without them the days above 30 returned 15.6% against 10.8% for the remaining days. Before 1990 the stand-in for the VIX is the standard deviation of daily log changes of the S&P 500 over the past 21 trading days, annualised, with the same spell rule.

**Limits:** about 20 spells since 1990 are few, and the returns of neighbouring days overlap, so most averages rest on a handful of episodes. Three gaps could simply be chance: the first close above 30 against an average day (a t-value of -0.6 on 19 spells), the equal-weight average of the spells against an average day (0.8), and the higher returns after the first close above 35 or 40 (about 19% and 21%, t-values of 1.7 and 1.5). The checks before 1990 and in the euro area use price returns without dividends, and realised volatility looks back while the VIX looks ahead.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which gives the VIX and the VSTOXX in its [economics module](/projects/financetoolkit/docs/economics) and the index prices through its historical data. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Robert Whaley's [The Investor Fear Gauge](https://doi.org/10.3905/jpm.2000.319728){:target="_blank"} (Journal of Portfolio Management, 2000), the paper by the index's designer that gave the VIX its nickname. Kenneth French, William Schwert and Robert Stambaugh's [Expected Stock Returns and Volatility](https://doi.org/10.1016/0304-405X(87)90026-2){:target="_blank"} (Journal of Financial Economics, 1987), on the link between risk and the expected return of the market. Cboe's [VIX methodology](https://cdn.cboe.com/api/global/us_indices/governance/VIX_Methodology.pdf){:target="_blank"}, which sets out how the index is calculated from option prices.

{% include ft-charts-script.html %}

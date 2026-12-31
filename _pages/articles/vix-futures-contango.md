---
title: "VIX Futures Tested: Why Long Volatility Lost Money"
seo_title: "VIX Futures Contango Tested: Why Long Volatility Lost, 2005 to 2025"
date: 2037-07-21 15:00:00 +0200
last_modified_at: 2037-07-21
permalink: /articles/vix-futures-contango
excerpt: "Over twenty years the VIX ended a little higher, while the VIX futures that volatility funds hold turned $10,000 into about 7 cents. They paid off in crashes and gave the gains back within a year."
description: "VIX futures contango tested, 2005 to 2025: a long position in VIX futures lost almost all of its value while the VIX ended higher, because the futures priced more volatility than came."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Funds that hold VIX futures were sold as a way to own volatility and a hedge against a crash. Over twenty years the VIX itself went up, and those funds lost nearly everything. I tested where the money went."
key_points:
  - "Over twenty years the VIX ended a little higher, while $10,000 in the VIX futures that volatility funds hold fell to about 7 cents."
  - "The futures usually priced a higher VIX than came, so even in a month when the VIX stood still the position lost about 5.5%."
  - "It paid off in crashes but gave most of the gain back within a year, and holding fewer shares protected a portfolio for less."
cover:
  image: /assets/images/articles/vix-futures-contango/cover.jpg
  alt: "A painting of a muscular man, bent forward, carrying a huge boulder on his shoulders up a dark, rocky slope with flames behind him."
  credit: "Sisyphus, Titian, 1548 to 1549, public domain (Museo del Prado, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Punishment_sisyph.jpg"
  position: "50% 30%"
  creator: "Titian"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 30 January 2009, with the financial crisis in full swing, Barclays began trading a note on NYSE Arca that tracked VIX futures, which brought the VIX, Wall Street's fear gauge, within reach of anyone with a brokerage account.[^vxx] The position such a note holds can be followed from the end of 2005 to the end of 2025. Over those twenty years the VIX ended a little higher than it started, and the position turned $10,000 into about 7 cents.

How can a position that follows the VIX lose almost everything while the VIX goes up? Because the futures it holds usually priced a higher VIX than came, and the position paid that difference month after month. Robert Whaley, who designed the VIX for Cboe in 1993, showed in 2013 why funds like this lose money over time.[^whaley] It is what theory expects of insurance: something that pays off in a crash costs money in the years without one. This matters to anyone who holds a volatility fund as a hedge or reads its chart next to the VIX. The test uses Cboe's Short VIX Futures Index from December 2005 to December 2025, turned around to give the long position, with the VIX, Cboe's three-month volatility index and two funds that hold the futures from 2011.

## The VIX Ended Higher, the Futures Position Lost Almost Everything

The VIX measures how much S&P 500 options expect the index to swing over the next 30 days, written as a rate a year: a VIX of 20 means swings of about 20% a year. It is a calculation, so nobody can buy it directly. What you can buy are VIX futures, contracts that settle at the VIX on a set day each month. A fund that wants to stay about a month ahead holds the nearest two contracts and every day moves a little from the first to the second, which is called rolling. Over those twenty years, the position and the VIX went very different ways:

{% capture code_index %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^SHORTVOL", "^VIX"], api_key=API_KEY, start_date="2005-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

# SHORTVOL moves by minus the daily return of the first two VIX futures, so the long position moves by minus SHORTVOL
long = (1 - prices["^SHORTVOL"].pct_change().fillna(0)).cumprod()
long = 10_000 * long.loc["2005-12-30":] / long.loc["2005-12-30"]

position_weekly = long.resample("W-FRI").last()
vix_weekly = prices["^VIX"].loc["2005-12-30":].resample("W-FRI").last()
yearly_returns = long.resample("YE").last().pct_change().dropna()
```
{% endcapture %}
{% include ft-chart.html id="vfc-index" src="/assets/data/article-charts.json" label="$10,000 in the first two VIX futures, rolled every day, and the VIX, end of 2005 to 2025" code=code_index mcp="Using Cboe's Short VIX Futures Index ^SHORTVOL and the VIX ^VIX from Yahoo Finance, from 30 December 2005 to 31 December 2025, what would $10,000 in the long position have become if it moved each day by minus the daily return of ^SHORTVOL, in how many calendar years did that long position rise, and where did the VIX close at the start and end?" %}

**From the end of 2005 to the end of 2025, $10,000 in this position fell to about 7 cents before fees, while the VIX rose from 12 to 15.**

It rose in only four years, and each was a year of a shock: 2007, when the credit crisis began, 2008, when Lehman Brothers collapsed, 2018, when the VIX more than doubled in a day in February, and 2020, when the pandemic closed the economy. Every other year took it lower, most of them by half or more. The VIX itself ended above where it began, so a chart of the VIX says very little about what a VIX fund earned.

## The Futures Priced More Volatility Than Came

The reason sits in the price of the futures. Most of the time a VIX future traded above the VIX, which is called contango: the market priced a higher VIX for next month than the VIX of that day, and the prices for the months after that formed a curve that sloped upward. As the settlement day came closer, the future's price had to move to the VIX. If the VIX stayed put, the future fell to meet it, and the position lost the difference. Cboe's three-month volatility index, which stood above the VIX on most days, is a good stand-in for how steep that curve was. The steeper that slope at the start of a month, the more the VIX had to rise just for the position to break even:

{% capture code_slope %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^SHORTVOL", "^VIX", "^VIX3M"], api_key=API_KEY, start_date="2005-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

long = (1 - prices["^SHORTVOL"].pct_change().fillna(0)).cumprod()
vix = prices["^VIX"].dropna()

months = pd.DataFrame({
    "Futures position": long.resample("ME").last().pct_change(),
    "VIX": vix.resample("ME").last().pct_change(),
    # the 3-month index over the VIX at the end of the month before: above 1 the curve slopes upward
    "Slope": (prices["^VIX3M"] / vix).dropna().resample("ME").last().shift(1),
}).dropna()

groups = pd.cut(months["Slope"], [0, 1.0, 1.05, 1.1, 1.15, 1.2, 10])
by_slope = months.groupby(groups, observed=True)[["Futures position", "VIX"]].mean()

# the months in which the VIX ended within 5% of where it started
flat = months[months["VIX"].abs() < 0.05]
flat_average = flat["Futures position"].mean()
```
{% endcapture %}
{% include ft-chart.html id="vfc-slope" src="/assets/data/article-charts.json" label="Monthly return of the futures position and the change in the VIX, by the slope of the volatility curve, 2006 to 2025" code=code_slope mcp="Using Cboe's Short VIX Futures Index ^SHORTVOL, the VIX ^VIX and the 3-month index ^VIX3M from Yahoo Finance, monthly from August 2006 to December 2025, what was the average monthly return of the long VIX futures position, minus the return of ^SHORTVOL compounded daily, and the average monthly change in the VIX, grouped by the ratio of ^VIX3M to ^VIX at the end of the month before?" %}

**In the months when the VIX ended about where it started, the futures position still lost 5.5% on average.**

It lost in about four of five of those months. The position only made money when the VIX rose by more than the futures had priced, and most of the time it rose by less. [The test of the volatility term structure](/articles/volatility-term-structure) found the same premium in S&P 500 options: an upward slope priced more volatility than came. Simon and Campasano showed in 2014 that the gap between the futures and the VIX said little about where the VIX went next and a lot about what the futures would return, and they read it as a risk premium, the price buyers pay for protection against a crash.[^simon]

## It Paid in Crashes, Then Gave It Back

That premium is the price of insurance, and the insurance did pay. In nearly every one of the 20 worst months for the S&P 500 from 2006 to 2025 the futures position rose, by about a third on average. The two largest crises show both sides of it:

{% capture code_crash %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^SHORTVOL", "^SP500TR"], api_key=API_KEY, start_date="2005-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

long = (1 - prices["^SHORTVOL"].pct_change().fillna(0)).cumprod()
both = pd.DataFrame({"Futures position": long, "S&P 500": prices["^SP500TR"]}).dropna()

autumn_2008 = both.loc["2008-08-29":"2009-11-29"]
autumn_2008 = 100 * autumn_2008 / autumn_2008.iloc[0]
early_2020 = both.loc["2020-02-19":"2021-05-19"]
early_2020 = 100 * early_2020 / early_2020.iloc[0]

# the 20 worst months of the S&P 500 and the futures position in them
monthly = both.resample("ME").last().pct_change().dropna()
worst_months = monthly.nsmallest(20, "S&P 500")
```
{% endcapture %}
{% include ft-chart.html id="vfc-crash" src="/assets/data/article-charts.json" label="The VIX futures position and the S&P 500 in the autumn of 2008 and early 2020" code=code_crash mcp="Using Cboe's Short VIX Futures Index ^SHORTVOL and the S&P 500 Total Return index ^SP500TR from Yahoo Finance, how did the long VIX futures position, minus the daily return of ^SHORTVOL compounded, and the S&P 500 move from 19 February 2020 to May 2021, and in the 20 worst months of the S&P 500 from 2006 to 2025, how often did the long position rise and by how much on average?" %}

**In the four weeks to its peak in March 2020 the position rose about fivefold, and a year later it was only 6% above where it started.**

The autumn of 2008, when Lehman Brothers collapsed, went the same way over a longer stretch: the position more than quadrupled in under three months and gave most of that back within a year. The peaks are picked with hindsight, of course, and nobody sells at the top. As the VIX fell back and the curve sloped up again, the gains of each crash were taken back in the months after it. Insurance that pays out at the moment of the crash is worth something, although a holder who did not sell into the spike kept little of it.

## As a Hedge, Holding Fewer Shares Did Better

The usual way to use a volatility fund is a small slice next to shares, to make the worst fall from a high smaller. The fair test is against the plain alternative, which is holding fewer shares and keeping the rest in Treasury bills, because that makes the falls smaller too. With every mix rebalanced each month:

{% capture code_hedge %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^SHORTVOL", "^SP500TR", "^IRX"], api_key=API_KEY, start_date="2005-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

long = (1 - prices["^SHORTVOL"].pct_change().fillna(0)).cumprod()
months = pd.DataFrame({
    "S&P 500": prices["^SP500TR"].resample("ME").last().pct_change(),
    "VIX futures": long.resample("ME").last().pct_change(),
    # the 13-week bill yield at the end of the month before, as a monthly return
    "Bills": prices["^IRX"].resample("ME").last().shift(1) / 100 / 12,
}).dropna()

mixes = {
    "S&P 500 alone": months["S&P 500"],
    "90% S&P 500, 10% VIX futures": 0.9 * months["S&P 500"] + 0.1 * months["VIX futures"],
    "70% S&P 500, 30% bills": 0.7 * months["S&P 500"] + 0.3 * months["Bills"],
    "50% S&P 500, 50% bills": 0.5 * months["S&P 500"] + 0.5 * months["Bills"],
}
results = {}
for name, returns in mixes.items():
    growth = (1 + returns).cumprod()
    results[name] = {
        "Return a year": growth.iloc[-1] ** (12 / len(returns)) - 1,
        "Worst fall": (growth / growth.cummax() - 1).min(),
        "Volatility": returns.std() * np.sqrt(12),
    }
results = pd.DataFrame(results).T
```
{% endcapture %}
{% include ft-chart.html id="vfc-hedge" src="/assets/data/article-charts.json" label="Return a year and worst fall of the S&P 500 with VIX futures or Treasury bills beside it, 2006 to 2025" code=code_hedge mcp="Using the S&P 500 Total Return index ^SP500TR, Cboe's Short VIX Futures Index ^SHORTVOL and the 13-week Treasury bill yield ^IRX from Yahoo Finance, January 2006 to December 2025, rebalanced monthly, what were the return a year and the worst fall from a high of the S&P 500 alone, of 90 percent S&P 500 with 10 percent in the long VIX futures position (minus the daily return of ^SHORTVOL), and of 70 and 50 percent S&P 500 with the rest in bills?" %}

**A tenth in VIX futures and three tenths in bills cut the worst fall by about as much, and the bills cost far less return.**

The S&P 500 with dividends returned 11% a year from 2006 to 2025, and at its worst it fell by about half. Both mixes brought that worst fall down to a little under 40%. They differed in what it cost. With 10% in the futures position the return fell to about 6% a year, and with 30% in bills it stayed above 8%. Next to that, the futures mix needed money moved into a falling asset every month, which is easy in a backtest and harder with real money.

My reading is that over these twenty years a small slice of VIX futures was an expensive way to make a portfolio safer. A hedge that pays off on the day of a sudden crash can still be worth its price to someone who must not be forced to sell then, but that argues for holding it for a set period with a clear purpose rather than year after year.

## Mid-Term Futures Lost Less, but Still Lost

Whaley's advice for those who wanted to hold such a fund was to choose one with futures further out, where the curve is flatter. Two funds that both started in January 2011 make that comparison with fees included:

{% capture code_mid %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["VIXY", "VIXM", "^VIX"], api_key=API_KEY, start_date="2011-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

funds = prices[["VIXY", "VIXM"]].dropna()
rebased = 10_000 * funds / funds.iloc[0]
years = (funds.index[-1] - funds.index[0]).days / 365.25
return_a_year = (funds.iloc[-1] / funds.iloc[0]) ** (1 / years) - 1

# the months in which the VIX ended within 5% of where it started
monthly = funds.resample("ME").last().pct_change()
vix_change = prices["^VIX"].resample("ME").last().pct_change()
flat_months = monthly[vix_change.reindex(monthly.index).abs() < 0.05].mean()
```
{% endcapture %}
{% include ft-chart.html id="vfc-mid" src="/assets/data/article-charts.json" label="Funds holding short-term and mid-term VIX futures, 2011 to 2025" code=code_mid mcp="How did the ProShares funds VIXY and VIXM perform from 4 January 2011 to 31 December 2025, as a return a year and as the value of 10,000 dollars put into each at the start, using Yahoo Finance prices?" %}

**From 2011 to 2025 the fund with short-term futures lost 49% a year, and the one with futures four to seven months out lost 18%.**

The mid-term fund lost less in months when the VIX stood still because its end of the curve was flatter, and it gained less in crashes because those futures moved less with the VIX. Losing 18% a year still leaves only about a twentieth of the money after fifteen years.

A better moment to buy hardly helped either, because bought in the middle of the financial crisis or just after the pandemic's peak, the short-term position still lost about half its value a year to 2025.

## What This Means for a Volatility Hedge

Over twenty years a long position in VIX futures lost almost all of its value, while the VIX itself ended higher. That is what theory expects of insurance. The futures priced more volatility than came, so the position lost money in calm months and made it only in the few months of a crash. For a portfolio manager that means judging a volatility fund by its own returns, never by the VIX, and treating it as an insurance premium that is paid every month. Over these twenty years, holding fewer shares gave about the same protection against a long fall for less. That would change if the VIX kept rising to meet the futures for years, or if the curve stayed flat most of the time, and the three-month index over the VIX is the series that shows it.

[^vxx]: [Barclays Bank PLC, iPath ETNs first day of trading on NYSE Arca, 30 January 2009 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000312070/000119312509014360/dfwp.htm){:target="_blank"}
[^whaley]: [Vanderbilt University, on Robert E. Whaley's paper Trading Volatility: At What Cost?, Journal of Portfolio Management, 18 October 2013](https://news.vanderbilt.edu/2013/10/18/volatility-etps/){:target="_blank"}
[^simon]: [David P. Simon and Jim Campasano, The VIX Futures Basis: Evidence and Trading Strategies, Journal of Derivatives, 2014](https://doi.org/10.3905/jod.2014.2014.1.034){:target="_blank"}

### Data and method

**Source:** Cboe's Short VIX Futures Index (SHORTVOL), which started in November 2019, with values calculated back to 20 December 2005; the VIX and Cboe's three-month index (VIX3M, from 17 July 2006); the S&P 500 Total Return index; the 13-week Treasury bill yield; and the ProShares funds VIXY and VIXM from 4 January 2011, all via Yahoo Finance. Data to 31 December 2025.

**How the series is built:** SHORTVOL is an excess return index that moves each day by minus the return of a position in the first and second month VIX futures, shifted from the first to the second in equal daily parts so that it runs about a month ahead, priced at the average of the last 15 minutes of the trading day. The long position is the mirror image: it moves each day by minus SHORTVOL's daily return, compounded from 30 December 2005. From January 2011 it lost 48% a year against 49% for VIXY, which holds the same futures and charges a fee.

**What I did to it:** monthly returns are month-end to month-end. The curve slope is the three-month index divided by the VIX at the end of the month before. It is the curve of S&P 500 options, which stands in for the futures curve. A quiet month is one in which the VIX ended within 5% of where it started (47 months from August 2006). The mixes are rebalanced at each month-end, bills earn the 13-week yield of the month before, and costs are left out. The crisis peaks are the highest closes of the position by 20 November 2008 and 18 March 2020, picked with hindsight.

**Limits:** the index has no fees and earns no interest on cash, and its history before November 2019 is calculated back. The quiet months before 2009 are too few for a firm result. Twenty years hold two long crises and several short ones, so the gain in a crash rests on few events.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches Cboe's indices, the S&P 500 and the funds. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Robert E. Whaley, [Trading Volatility: At What Cost?](https://doi.org/10.3905/jpm.2013.40.1.095){:target="_blank"} (Journal of Portfolio Management, 2013), on why VIX funds lose money over time; David P. Simon and Jim Campasano, [The VIX Futures Basis: Evidence and Trading Strategies](https://doi.org/10.3905/jod.2014.2014.1.034){:target="_blank"} (Journal of Derivatives, 2014), on what the gap between the futures and the VIX predicts; and [the test of the variance risk premium](/articles/variance-risk-premium), on the premium in the VIX itself.

{% include ft-charts-script.html %}

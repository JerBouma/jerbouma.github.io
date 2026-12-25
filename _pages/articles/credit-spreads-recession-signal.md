---
title: "Do Credit Spreads Warn of Recessions?"
seo_title: "High-Yield and Credit Spreads as a Recession Signal, 1973 to 2025"
date: 2035-08-07 15:00:00 +0200
last_modified_at: 2035-08-07
permalink: /articles/credit-spreads-recession-signal
excerpt: "From 1974 to 2025 a simple rule on the US corporate credit spread gave nine recession warnings. Two came ahead of real recessions, in 2000 and 2007, one came 15 months before the pandemic, and six were false alarms. In most recessions the spread rose more after the start than before it."
description: "Credit spreads as a recession signal, 1973 to 2025: two real warnings and six false alarms, and in most recessions the spread rose more after the start than before."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Lenders are paid to see trouble coming, so the extra yield on corporate bonds should rise before the economy turns. It rose in every recession since 1973. Whether it rose in time is another question."
key_points:
  - "The GZ credit spread of US corporate bonds averaged about 1.7 percentage points from 1973 to 2025, and reached 7.8 points in November 2008, its widest in the data."
  - "By a simple rule, a rise of three quarters of a point above its low of the past year, the spread gave nine warnings outside recessions from 1974 to 2025. Two came ahead of real recessions, in 2000 and 2007, one came 15 months before the pandemic recession, and six were false alarms."
  - "In four of the six recessions since 1980 the spread rose more after the recession had started than in the two years before. Moody's Baa bonds show the same in seven of ten recessions since 1957."
cover:
  image: /assets/images/articles/credit-spreads-recession-signal/cover.jpg
  alt: "Watercolour of a calm turquoise bay with rocky shores and a wind-bent tree, under a dark storm cloud with rain falling over the far side of the water, where a steamship sails on the horizon."
  credit: "Winslow Homer, The Coming Storm, 1901, National Gallery of Art, Washington, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Winslow_Homer_-_The_Coming_Storm_(1901).jpg"
  position: "50% 40%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In November 2008 the bonds of US companies paid on average 7.8 percentage points a year more than Treasury bonds with the same payments, the widest gap since the data starts in 1973. In December 2007, the month the recession began, the gap was 2.9 points, against an average of about 1.7 points over the whole period.

Do credit spreads warn of a recession before it starts? Only some of the time. Before the recessions that began in 2001 and at the end of 2007 the spread rose well ahead, but by a simple rule it also gave six false alarms from 1974 to 2025, and in most recessions it rose more after the start than before it. That matters because the spread is often read as the market's early view of the economy: lenders who expect companies to struggle ask for more. The classic version of the idea uses the spread of high yield, or junk, bonds. The public history of the usual junk bond index is too short to cover a recession, so I use the credit spread of Simon Gilchrist and Egon Zakrajšek, which the Federal Reserve Board publishes from 1973, Moody's Baa bonds from 1953, and a high yield fund against a Treasury fund from 1993, against the recession dates of the NBER.

## Lenders Ask More When Companies Look Weaker

The idea goes back to Mark Gertler and Cara Lown, who noted that the market for high yield bonds only developed in the middle of the 1980s, and showed that "since this time, the high yield spread has had significant explanatory power for the business cycle".[^gl] They read it as a sign of what Gertler and Ben Bernanke had called the financial accelerator: when lending gets more expensive for weaker companies, they invest and hire less, which weakens the economy further. Gilchrist and Zakrajšek built a broader spread from the prices of individual bonds of US companies outside finance, each against a Treasury bond with the same payments, and found it has "considerable predictive power for future economic activity".[^gz]

The spread does move with the economy, and it rose in every recession since 1973:

{% capture code_spread %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

# the recession dates and Moody's yields come from FRED: set a free key in the FRED_API_KEY environment variable
fixedincome = FixedIncome(start_date="1953-01-01", end_date="2025-12-31")

# the GZ credit spread of Gilchrist and Zakrajšek, monthly from 1973
gz = fixedincome.get_excess_bond_premium()["GZ Credit Spread"]

# Moody's Baa yield minus the 10-year Treasury yield, monthly from 1953
moodys = fixedincome.get_moodys_corporate_bond_yields(period="monthly")

economics = Economics(start_date="1953-01-01", end_date="2025-12-31")

treasury = economics.get_long_term_interest_rate(countries="United States", period="monthly")["United States"]
moodys.index = moodys.index.astype(str)
treasury.index = treasury.index.astype(str)
baa = (moodys["Baa"] - treasury).dropna()

# the NBER recession months (1 in a recession, 0 otherwise)
recession = economics.get_recession_indicator()["United States"]

average = gz.mean()
widest = gz.idxmax(), gz.max()
```
{% endcapture %}
{% include ft-chart.html id="csr-spread" src="/assets/data/article-charts.json" label="GZ credit spread and Baa spread of US corporate bonds with recessions, 1953 to 2025" code=code_spread mcp="What were the GZ credit spread of Gilchrist and Zakrajšek from January 1973 to December 2025 and the NBER recession months over the same period, and in which month was the spread widest?" %}

**The spread rose in every recession since 1973, and in 2008 it went to 7.8 points.** Moody's Baa bonds, the lowest grade that still counts as investment grade, tell the same story back to 1953. So the spread does carry information about the economy. To use it as a warning, though, it has to rise before the recession starts, and not only once it is under way.

## In Most Recessions the Spread Rose After the Start

To see the timing I split each rise in two parts: the largest rise of the spread in the two years before the recession, and the rise from the month the recession began to its peak during the recession or the six months after. The rise before is the part that could have warned anyone. For most recessions it was the smaller part:

{% capture code_before %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

# the recession dates come from FRED: set a free key in the FRED_API_KEY environment variable
fixedincome = FixedIncome(start_date="1971-01-01", end_date="2025-12-31")

gz = fixedincome.get_excess_bond_premium()["GZ Credit Spread"]
gz.index = gz.index.astype(str)

economics = Economics(start_date="1971-01-01", end_date="2025-12-31")

recession = economics.get_recession_indicator()["United States"]
recession.index = recession.index.astype(str).str[:7]
recession = recession.reindex(gz.index).fillna(0)

# the first month of each recession and its last month
months = list(recession.index)
starts = [i for i in range(1, len(months)) if recession.iloc[i] == 1 and recession.iloc[i - 1] == 0]
ends = [i - 1 for i in range(1, len(months)) if recession.iloc[i] == 0 and recession.iloc[i - 1] == 1]

rows = {}
for k, (start, end) in enumerate(zip(starts, ends)):
    if start < 24:
        continue  # the two years before the recession of 1973 are not in the data
    # the two years before, counted from the end of the previous recession when that is later
    first = start - 24 if k == 0 else max(start - 24, ends[k - 1] + 1)
    window = gz.iloc[first:start]
    peak_month = months[start - 1]  # the NBER peak, the month the recession began
    before = (window - window.cummin()).max()  # the largest rise from a low to a later month
    during = gz.iloc[start : end + 7].max() - gz.iloc[start - 1]
    rows[peak_month[:4]] = {"Before the recession": before, "During the recession": during}

rise = pd.DataFrame(rows).T
more_during = (rise["During the recession"] > rise["Before the recession"]).sum()
```
{% endcapture %}
{% include ft-chart.html id="csr-before" src="/assets/data/article-charts.json" label="Rise of the credit spread before and during US recessions, 1957 to 2020" code=code_before mcp="For each NBER recession from 1980 to 2020, how much did the GZ credit spread of Gilchrist and Zakrajšek rise from its lowest level of the two years before to the month before the recession, and how much more from there to its peak during the recession?" %}

**In four of the six recessions since 1980 the spread rose more after the recession had started than in the two years before it.** The recession that began at the end of 2007 is the clearest case. The spread had already risen by 1.4 points by then, as losses on subprime mortgages spread through the banks, but it rose about 5 points more in the year after, when Lehman Brothers failed.

The exceptions are 2001 and 1990. After the dot-com bust began in the spring of 2000 the spread rose by about 2 points before the recession started, and hardly more after it. Before the recession of 1990 it rose by about half a point in 1989, but it had fallen back by the time the recession began. The Baa bonds in the second tab show the same pattern over a longer stretch: in seven of the ten recessions since 1957 the spread rose more once the recession was under way. In the recessions of the 1950s to the 1990s the spread mostly went up once the economy was already shrinking.

## Two Real Warnings and Six False Alarms

A professional who watches the spread needs a rule for when a rise counts. I use a simple one: a warning is a month, outside a recession, in which the spread is at least three quarters of a percentage point above its lowest level of the past year. From 1974 to 2025 that happened nine times, and most of those were not followed by a recession:

{% capture code_rule %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

# the recession dates come from FRED: set a free key in the FRED_API_KEY environment variable
fixedincome = FixedIncome(start_date="1973-01-01", end_date="2025-12-31")

gz = fixedincome.get_excess_bond_premium()["GZ Credit Spread"]
gz.index = gz.index.astype(str)

economics = Economics(start_date="1973-01-01", end_date="2025-12-31")

recession = economics.get_recession_indicator()["United States"]
recession.index = recession.index.astype(str).str[:7]
recession = recession.reindex(gz.index).fillna(0)
starts = [m for m, before in zip(recession.index[1:], recession.index[:-1]) if recession[m] == 1 and recession[before] == 0]

# how far the spread is above its lowest level of the past 12 months
rise = (gz - gz.rolling(12).min()).dropna()

# a warning: at least 0.75 points above that low, outside a recession; months within six months of each other are one warning
warnings, last = [], None
for month, value in rise.items():
    if value >= 0.0075:
        gap = None if last is None else (pd.Period(month, "M") - pd.Period(last, "M")).n
        if (gap is None or gap > 6) and recession[month] == 0:
            warnings.append(month)
        last = month

# followed by a recession: one starts within 18 months
followed = {
    month: any(0 < (pd.Period(start, "M") - pd.Period(month, "M")).n <= 18 for start in starts)
    for month in warnings
}
```
{% endcapture %}
{% include ft-chart.html id="csr-rule" src="/assets/data/article-charts.json" label="Rise of the GZ credit spread above its low of the past 12 months, 1973 to 2025" code=code_rule mcp="For each month from December 1973 to December 2025, how far was the GZ credit spread of Gilchrist and Zakrajšek above its lowest level of the previous 12 months, and in which months outside NBER recessions was it at least 0.75 percentage points above it?" %}

**Of the nine warnings, two came ahead of a real recession and six were false alarms.** The two that worked were in March 2000, about a year before the recession of 2001, and in August 2007, when credit markets froze over subprime losses, five months before the recession began. A third came at the end of 2018, after a sharp fall in share prices, 15 months before the recession of 2020. By the rule it counts, but the pandemic that caused that recession had nothing to do with it.

Most of the false alarms came with real stress in markets: in 1998, when Russia defaulted and the hedge fund Long-Term Capital Management collapsed; in 2002, with the accounting scandals at Enron and WorldCom; in 2011, during the euro area's debt crisis; in 2015, as the oil price collapsed; and in 2022, when the Federal Reserve raised rates at the fastest pace since the early 1980s. The recessions of 1980, 1981 and 1990 came without a warning at all. For comparison, the [yield curve inverted before every US recession since 1962](/articles/yield-curve-inversion-recession), with two false alarms in nine warnings.

## Junk Bonds Told the Same Story

The spread on junk bonds is not in the data over a long period, but the prices of a high yield fund are. When junk bonds fall behind Treasury bonds, it is mostly because their spread is widening. From 1993 I measure how far a high yield fund fell behind its best lead on a fund of Treasury bonds over the past year. Its large falls came at the same times as the warnings of the broad spread:

{% capture code_junk %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# a high yield fund and a fund of intermediate Treasuries, with distributions reinvested
funds = Toolkit(
    ["VWEHX", "VFITX"],
    start_date="1991-01-01",
    end_date="2025-12-31",
    enforce_source="YahooFinance",
    benchmark_ticker=None,
)
prices = funds.get_historical_data(period="daily")["Adj Close"].astype(float)
prices.index = prices.index.astype(str)
monthly = prices.groupby(prices.index.str[:7]).last().loc["1991-12":]

# the high yield fund against the Treasury fund, and how far it is behind its best of the past 12 months
relative = monthly["VWEHX"] / monthly["VFITX"]
behind = (relative / relative.rolling(12, min_periods=1).max() - 1).loc["1992-12":]
worst = behind.idxmin(), behind.min()
```
{% endcapture %}
{% include ft-chart.html id="csr-junk" src="/assets/data/article-charts.json" label="High yield fund against a Treasury fund, 1992 to 2025" code=code_junk mcp="From December 1992 to December 2025, how far was the Vanguard High-Yield Corporate Fund (VWEHX) behind its best lead of the previous 12 months on the Vanguard Intermediate-Term Treasury Fund (VFITX), using Yahoo Finance prices with distributions reinvested, at the end of each month?" %}

**In the year before the recession of 2001 the high yield fund fell 13% behind the Treasury fund, and in the year before the one that began at the end of 2007 about 10%.** In November 2008 it was 34% behind. But the junk market also fell behind in 1998, 2010, 2011, 2015 and 2022, years with no recession after them. In the year before the recession of 2020 it was at most about 5% behind.

So over the years both cover, the junk market and the broad spread give mostly the same answer. Gertler and Lown's sample started in the middle of the 1980s and includes the recession of 1990, which the broad spread missed, so a junk spread might have done better there. The data here can't settle that.

## Where the Signal Misleads

The first trap is the dates. The spread is known on the day, but the recession dates are not. The NBER announced that a recession had started in December 2007 only on 1 December 2008, almost a year later.[^nber] A spread that rose in the autumn of 2007 looks like a clear warning in hindsight. At the time, a professional reading it could not tell 2007 apart from the autumn of 1998, when the spread had risen by about as much and the economy kept growing.

The second is the bar for a warning, which decides the score. At half a point the spread would also have warned before 1990, but with eight false alarms. At a full point it warns only before 2001 and 2007, with five false alarms. Gilchrist and Zakrajšek's preferred measure, the part of the spread that expected defaults don't explain, warned before more recessions at three quarters of a point, but with seven false alarms. For the GZ spread itself, every bar I tried gave more false alarms than early warnings.

The third is the period. Before Gertler and Lown published in 1999, the broad spread warned before none of the three recessions it covers. After 1999 it warned before both recessions that started in markets, after the dot-com bust and with the subprime losses. Moody's Baa spread, back to 1953, gives the same picture over ten recessions. By the same rule it warned ahead of 2001 and 2007, and in early 2019, 14 months before the pandemic recession. In seven of the ten its first rise of that size came only once the recession had begun. My reading is that the spread warns when the trouble starts with companies or lenders, and not when it starts with an oil shock or a central bank, but six recessions are too few to prove it.

## What This Means for a Recession Call

Over 52 years the GZ credit spread was a weak warning of recessions. It warned in time before two, both of which followed trouble in the financial markets, and gave six false alarms, most of them in years of real market stress. Moody's Baa spread, over 72 years, rose by three quarters of a point before or during every one of its ten recessions, but mostly once they had begun. A widening spread therefore more often told a professional that a downturn was under way than that one was coming, and it did so months before the NBER dated it.

For a recession call that means using the Baa spread as confirmation, next to a signal with a better record of warning ahead, such as the yield curve. The series to watch are the GZ credit spread and its excess bond premium each month, the spread of high yield bonds daily, and how far each is above its low of the past year. Since 1974 a rise of three quarters of a point was followed by a recession three times out of nine, and once only by chance.

[^gl]: [Mark Gertler and Cara S. Lown, The Information in the High-Yield Bond Spread for the Business Cycle: Evidence and Some Implications, Oxford Review of Economic Policy 15(3), 1999](https://ideas.repec.org/p/nbr/nberwo/7549.html){:target="_blank"}
[^gz]: [Simon Gilchrist and Egon Zakrajšek, Credit Spreads and Business Cycle Fluctuations, American Economic Review 102(4), 2012](https://www.aeaweb.org/articles?id=10.1257/aer.102.4.1692){:target="_blank"}
[^nber]: [NBER Business Cycle Dating Committee, announcement of 1 December 2008](https://www.nber.org/news/business-cycle-dating-committee-announcement-december-1-2008){:target="_blank"}

### Data and method

**Source:** the GZ credit spread and excess bond premium of Gilchrist and Zakrajšek from the [Federal Reserve Board](https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html){:target="_blank"}, monthly from January 1973. Moody's Baa and Aaa corporate bond yields via FRED and the OECD's monthly US 10-year Treasury yield, from April 1953. The NBER recession months via FRED. Prices of the Vanguard High-Yield Corporate Fund (VWEHX) and the Vanguard Intermediate-Term Treasury Fund (VFITX) from Yahoo Finance, with distributions reinvested, from 1991. All data to 31 December 2025.

**How the series is built:** the GZ spread is the average spread of the senior unsecured bonds of a large sample of US non-financial companies, each over a synthetic Treasury bond with the same cash flows; the excess bond premium is the part of it that the companies' expected default risk does not explain. Moody's Baa yield is the average of seasoned bonds rated Baa with 20 years or more to maturity. The NBER recession months run from the month after a business cycle peak to the trough. The ICE BofA high yield spread, the usual junk bond measure, is published for free only for about the last three years, which is why it is not used.

**What I did to it:** I named each recession after the year of its peak and measured the rise before it as the largest rise from a low to a later month within the 24 months before the first recession month (from the end of the previous recession when that is later), and the rise during it from the month of the peak to the highest spread up to six months after the trough. The recessions of 1953 (Baa) and 1973 (GZ) are left out, because the data doesn't cover the two years before them. A warning is a month outside a recession with the spread at least 0.75 percentage points above its lowest level of the previous 12 months; months within six months of each other count as one warning, and a warning is followed by a recession when one starts within 18 months. For the fund I took month-end prices and divided the high yield fund by the Treasury fund; a fall of 5% below its best of the past 12 months gives mostly the same years as the spread.

**Limits:** six recessions for the GZ spread and ten for Baa are too few for firm hit rates, which is why I give counts and no percentages. The NBER dates were announced months after the fact, and the Federal Reserve Board re-estimates the excess bond premium when it updates the series, so neither is exactly what a professional saw at the time. The Baa spread over the 10-year Treasury also moves with the slope of the yield curve, as Baa bonds are longer. Against Moody's Aaa yield instead, the Baa spread gave a warning before only one recession, 1981, and no false alarms.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the GZ spread and Moody's yields in its [fixed income module](/projects/financetoolkit/docs/fixedincome), the Treasury yield and the recession months in its [economics module](/projects/financetoolkit/docs/economics), and the fund prices through the Toolkit class. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Giovanni Favara, Simon Gilchrist, Kurt Lewis and Egon Zakrajšek, [Updating the Recession Risk and the Excess Bond Premium](https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html){:target="_blank"} (FEDS Notes, Federal Reserve Board, 2016), which explains how the series is updated each month. Mark Gertler and Cara Lown's [working paper](https://ideas.repec.org/p/nbr/nberwo/7549.html){:target="_blank"} (NBER, 2000), for the high yield spread from the 1980s. For the investor's side of the same spreads, see [what credit spreads paid against defaults](/articles/credit-spread-default-history).

{% include ft-charts-script.html %}

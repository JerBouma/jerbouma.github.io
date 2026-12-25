---
title: "The Yield Curve's Three Factors Explained 98% of Its Moves"
seo_title: "Yield Curve PCA: Level, Slope and Curvature Tested"
date: 2035-05-15 15:00:00 +0200
last_modified_at: 2035-05-15
permalink: /articles/yield-curve-three-factors
excerpt: "From 1990 to 2025, three moves of the US Treasury curve, a shift of all yields, a steepening and a bend, explained 98.5% of how yields changed from month to month. The shift alone explained 81%, but only a third of the moves of the 3-month bill."
description: "Litterman and Scheinkman's level, slope and curvature tested on US Treasury yields: three factors explained 98.5% of monthly moves from 1990 to 2025, and held since 1971."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A bond portfolio holds many maturities, and each yield can in principle move on its own. In practice they move in a few set patterns, which is what makes interest rate risk manageable. How few, and how reliably?"
key_points:
  - "Three moves of the US Treasury curve explained 98.5% of the monthly changes of yields from 3 months to 10 years, 1990 to 2025: a shift of all yields 81%, a steepening 15% and a bend 3%."
  - "The shift of all yields on its own explained only a third of the moves of the 3-month bill, against more than nine tenths for the 2- to 5-year notes."
  - "On the Federal Reserve's zero-coupon curve, three moves fitted on the years to 1991 still explained 99.8% of the changes from 1992 to 2025. On the par yields the fit was looser in daily data (96%) and for the bill at zero rates from 2009 to 2015 (63%)."
cover:
  image: /assets/images/articles/yield-curve-three-factors/cover.jpg
  alt: "The inside of a church organ, with rows of grey metal pipes of every length, from thin short pipes at the bottom to wide tall ones at the sides."
  credit: "Pipework of the Matthijs van Deventer organ (1756), Grote Kerk Nijkerk, Bourdon16, CC BY-SA 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Nijkerk-grote-kerk-orgel-matthijs-van-deventer-1756-pijwerk-hoofdwerk.jpg"
  position: "50% 55%"
  creator: "Bourdon16"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

In September 2022 every US Treasury yield from three months to ten years rose, the 2-year yield by 0.77 percentage points and the 10-year by 0.68. It was the month the Federal Reserve raised its rate by three quarters of a point for the third time in a row. In January 2001, when the Fed cut its rate twice by a full point in total, the 3-month bill yield fell 0.90 points while the 10-year yield rose a little.

How many separate moves does it take to describe what the yield curve does? Robert Litterman and José Scheinkman answered three in 1991: a shift of all yields together, a steepening or flattening, and a bend in the middle. On the US Treasury's yields from 1990 to 2025, those three moves explained 98.5% of how yields changed from month to month. That matters because every interest rate hedge and risk model of a bond portfolio rests on it: if three moves describe the curve, three exposures describe the risk. The test uses the Treasury's daily par yield curve, January 1990 to December 2025, and the Federal Reserve Board's zero-coupon curve from August 1971 for the longer record.

## Three Moves Describe the Treasury Curve

Litterman and Scheinkman looked for the common patterns behind the returns of Treasury bonds with a factor analysis, and found three. In their data the first, which they called the level, accounted on average for 89.5% of the variation of yield changes across maturities.[^bliss] It is close to the move that duration measures, with all yields going up or down together. The second, steepness, tilts the curve, and the third, curvature, bends it.[^ls]

The method behind it is principal component analysis. It takes the monthly changes of all yields together and finds the one pattern that captures as much of their movement as possible, then the next pattern that captures most of what is left, and so on. On the Treasury curve from 1990 to 2025 the three patterns look almost exactly as Litterman and Scheinkman described them:

{% capture code_shapes %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

loadings = fixedincome.get_yield_curve_principal_components(period="monthly")
scores = fixedincome.get_yield_curve_principal_components(period="monthly", scores=True)

# the share of all monthly yield changes each move explains
explained = loadings.loc["Explained Variance"]

# basis points each yield moves in a typical month of each move (one standard deviation)
typical_month = loadings.drop(index="Explained Variance") * scores.std() * 10_000
typical_month = typical_month.rename(columns={"PC1": "Level", "PC2": "Slope", "PC3": "Curvature"})
```
{% endcapture %}
{% include ft-chart.html id="ycf-shapes" src="/assets/data/article-charts.json" label="Change in each US Treasury par yield in a typical month of the level, slope and curvature moves, January 1990 to December 2025" code=code_shapes mcp="What are the principal components of the monthly changes of the US Treasury yield curve from January 1990 to December 2025, and how much of the variation do the first three explain?" %}

**Three moves explained 98.5% of how the curve changed from month to month: the level 81%, the slope 15% and the curvature 3%.** In a typical month the level move lifted the 2- to 5-year yields by about a quarter of a percentage point and the 3-month bill by half as much. The slope move pushed short and long yields in opposite directions, and the curvature move, only a few basis points in size, moved the middle against both ends.

Put in basis points, the typical monthly change of a yield in this period was about 25 basis points, and what the three moves leave out about 3. Everything the eight maturities did on their own fits in that remainder.

## One Month Was All Level, Another Needed the Slope

The two months from the start show what the moves stand for. September 2022 was almost pure level, the largest rise of the whole curve in a single month since 1990. January 2001 needed the slope as well: the Fed's cuts pulled the short end down while the long end hardly moved. In both months the three moves together came within about ten basis points of every yield:

{% capture code_months %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

loadings = fixedincome.get_yield_curve_principal_components(period="monthly").drop(index="Explained Variance")
scores = fixedincome.get_yield_curve_principal_components(period="monthly", scores=True)
curve = fixedincome.get_government_bond_yield_curve("United States", period="monthly")["United States"]

# monthly changes in basis points of the maturities the components use
changes = curve[loadings.index].dropna().diff().dropna() * 10_000
average = changes.mean()

for month in ["2022-09", "2001-01"]:
    actual = changes.loc[month]
    level_only = average + loadings["PC1"] * scores.loc[month, "PC1"] * 10_000
    three_moves = average + loadings @ scores.loc[month] * 10_000
```
{% endcapture %}
{% include ft-chart.html id="ycf-months" src="/assets/data/article-charts.json" label="Monthly change of US Treasury par yields in September 2022 and January 2001 against the level move only and the three moves together" code=code_months mcp="Give the scores of the first three principal components of the monthly changes of the US Treasury yield curve, fitted from January 1990 to December 2025, for September 2022 and January 2001, and the change of each yield in those months." %}

In January 2001 the level move on its own would have put the 10-year yield down by about 0.4 points, where in fact it rose 0.07. With the slope added, the three moves put the 10-year yield up 0.05 and the 3-month bill down 0.90, exactly as far as it fell. A month like that is where a hedge based on duration alone goes wrong, because the yields did not move in parallel at all.

## The Level Move Misses the Short End

The 98.5% is an average over all eight maturities, and the moves fit them unevenly. The level move fits the middle of the curve far better than its ends:

{% capture code_fit %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

loadings = fixedincome.get_yield_curve_principal_components(period="monthly").drop(index="Explained Variance")
curve = fixedincome.get_government_bond_yield_curve("United States", period="monthly")["United States"]

changes = curve[loadings.index].dropna().diff().dropna()
centered = changes - changes.mean()

# share of each maturity's monthly changes explained by the first one, two and three moves
explained = {}
for count, name in [(1, "Level"), (2, "Level and slope"), (3, "All three")]:
    moves = loadings.iloc[:, :count]
    left_out = centered - centered @ moves @ moves.T
    explained[name] = 1 - left_out.var() / centered.var()

# a strictly parallel shift: the same change in every yield
parallel = centered.mean(axis=1)
parallel_share = 1 - ((centered.sub(parallel, axis=0)) ** 2).sum().sum() / (centered**2).sum().sum()
```
{% endcapture %}
{% include ft-chart.html id="ycf-fit" src="/assets/data/article-charts.json" label="Share of the monthly changes of each US Treasury par yield explained by the level, by the level and slope, and by all three moves, January 1990 to December 2025" code=code_fit mcp="What are the loadings of the first three principal components of the monthly changes of the US Treasury yield curve from January 1990 to December 2025, and what were the monthly changes of the 3-month and 10-year yields over that period?" %}

**The level move alone explained 94% of the monthly changes of the 2-year yield, but only 32% of those of the 3-month bill.** The bill follows the Fed's rate decisions, which often move the short end without the rest of the curve, as in January 2001. Next to that, the level explained about 81% of the 10-year yield, which also has a life of its own. Adding the slope brings every maturity above 90%, and the curvature adds the last few points.

The level move is close to a parallel shift, but not quite one: it moves the middle of the curve about twice as much as the bill. A strictly parallel shift, the same change in every yield, explains 77% of all the monthly changes, not far below the level's 81%.

That is why duration, which assumes all yields move in parallel and which [explained the bond losses of 2022](/articles/bond-duration-losses-2022), is a good first measure for a portfolio of notes. For a portfolio that mixes bills and long bonds, a parallel shift leaves a large part of the risk unmeasured.

## The Same Three Moves Since the 1970s

A pattern found in one sample can be a feature of that sample. The Federal Reserve Board's zero-coupon curve, which reaches back to 1971 for the 10-year point, covers two decades before the paper and three after it. In all of them, three moves were enough:

{% capture code_stable %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import FixedIncome

maturities = ["1Y", "2Y", "3Y", "5Y", "7Y", "10Y"]

# ten-year windows ending in December of each year, on the Federal Reserve's zero-coupon curve
rolling = {}
for year in range(1981, 2026):
    fixedincome = FixedIncome(start_date=f"{year - 9}-01-01", end_date=f"{year}-12-31")
    window = fixedincome.get_yield_curve_principal_components(source="federal_reserve", maturities=maturities, period="monthly")
    rolling[year] = window.loc["Explained Variance"]
rolling = pd.DataFrame(rolling).T
rolling["All three"] = rolling[["PC1", "PC2", "PC3"]].sum(axis=1)

# the level move before and after the paper, in basis points for a typical month
shapes = {}
for name, start, end in [("1971 to 1991", "1971-08-01", "1991-12-31"), ("1992 to 2025", "1991-12-01", "2025-12-31")]:
    fixedincome = FixedIncome(start_date=start, end_date=end)
    loadings = fixedincome.get_yield_curve_principal_components(source="federal_reserve", maturities=maturities, period="monthly")
    scores = fixedincome.get_yield_curve_principal_components(source="federal_reserve", maturities=maturities, period="monthly", scores=True)
    shapes[name] = loadings.loc[maturities, "PC1"] * scores["PC1"].std() * 10_000

# the moves fitted on 1971 to 1991, applied to the monthly changes from 1992 to 2025
fixedincome = FixedIncome(start_date="1971-08-01", end_date="1991-12-31")
before = fixedincome.get_yield_curve_principal_components(source="federal_reserve", maturities=maturities, period="monthly").loc[maturities]
fixedincome = FixedIncome(start_date="1991-12-01", end_date="2025-12-31")
after = fixedincome.get_federal_reserve_yield_curve(period="monthly")[maturities]
changes = after.diff().dropna()
centered = changes - changes.mean()
left_out = centered - centered @ before @ before.T
out_of_sample = 1 - (left_out**2).sum().sum() / (centered**2).sum().sum()

# other government curves on the same six maturities
countries = {}
for country, start in [("United States", "1990-01-01"), ("Germany", "1997-01-01"), ("Euro Area", "2004-09-01"), ("Japan", "1990-01-01"), ("Canada", "1990-01-01")]:
    fixedincome = FixedIncome(start_date=start, end_date="2025-12-31")
    countries[country] = fixedincome.get_yield_curve_principal_components(country=country, maturities=maturities, period="monthly").loc["Explained Variance"]
```
{% endcapture %}
{% include ft-chart.html id="ycf-stable" src="/assets/data/article-charts.json" label="Share of monthly yield changes explained by the level and by all three moves in ten-year windows, and the shape of the level move before and after 1992, US Treasury zero-coupon curve, 1971 to 2025" code=code_stable mcp="Using the Federal Reserve Board's zero-coupon Treasury curve with maturities of 1, 2, 3, 5, 7 and 10 years, what share of the monthly yield changes do the first three principal components explain from August 1971 to December 1991, and from January 1992 to December 2025?" %}

**In every ten-year window since the 1970s the three moves explained between 99.7% and 99.9% of the monthly changes.** This curve starts at 1 year, so it leaves out the bills, and it is a smoothed fit, which is why its shares run higher than on the par yields. Fitted only on the years from 1971 to 1991, before the paper, they still explained 99.8% of the changes from 1992 to 2025. The other government curves I checked on the same six maturities tell the same story: about 99% or more in Germany, the euro area, Japan and Canada.

What did change was the mix. In the ten years to 2015, when the Fed kept its rate near zero from the end of 2008, the level's share was 84%, against about 95% in the windows ending in the early 1980s. The shape of the level move changed as well. Before 1992 it moved the 1-year yield by almost twice as much as the 10-year, in a period that included the Fed's fight against inflation under Paul Volcker, when short rates swung far more than long ones. After 1992 it moved the middle of the curve most and the 1-year yield least. The three moves are a lasting feature, but their weights and shapes have to be estimated again for the years a portfolio is exposed to.

## Daily Data and Zero Rates Loosen the Fit

Monthly changes flatter the result. On daily changes over the same 36 years, the three moves explained 96.2% instead of 98.5%, and for the 6-month bill only 88%. Day-to-day news, auctions and quirks of single bills average out over a month, so a model that is very accurate for monthly risk leaves more unexplained in a daily one:

{% capture code_misleads %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

maturities = ["3M", "6M", "1Y", "2Y", "3Y", "5Y", "7Y", "10Y"]


def explained_per_maturity(fixedincome, period):
    """Share of the changes of each yield explained by the first three moves of that sample."""
    loadings = fixedincome.get_yield_curve_principal_components(period=period, maturities=maturities).drop(index="Explained Variance")
    curve = fixedincome.get_government_bond_yield_curve("United States", period=period)["United States"]
    changes = curve[maturities].dropna().diff().dropna()
    centered = changes - changes.mean()
    left_out = centered - centered @ loadings @ loadings.T
    return 1 - left_out.var() / centered.var()


whole_period = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")
zero_rates = FixedIncome(start_date="2009-01-01", end_date="2015-11-30")

monthly = explained_per_maturity(whole_period, "monthly")
daily = explained_per_maturity(whole_period, "daily")
at_zero_rates = explained_per_maturity(zero_rates, "monthly")
```
{% endcapture %}
{% include ft-chart.html id="ycf-misleads" src="/assets/data/article-charts.json" label="Share of the changes of each US Treasury par yield explained by three moves, monthly and daily 1990 to 2025, and monthly January 2009 to November 2015" code=code_misleads mcp="What are the principal components of the daily changes of the US Treasury yield curve from January 1990 to December 2025, and how much of the variation do the first three explain?" %}

**At zero rates, from 2009 to 2015, the three moves explained only 63% of the changes of the 3-month bill.** That looks like a breakdown, but the bill hardly moved: about 4 basis points in a typical month, against about 21 over the whole period. The part the three moves missed was about 2 basis points, so the low share mostly reflects how little there was to explain.

There is also a limit to what the shapes prove. Roger Lord and Antoon Pelsser showed that level, slope and curvature follow from fairly general conditions on the correlations between yields, and argued that the slope comes from their order alone: yields of neighbouring maturities move more alike than yields far apart.[^lp] The shapes of the three moves are therefore partly a property of the method. More convincing is that a few moves kept explaining nearly all changes in years they were not fitted on, as they did on the Federal Reserve's curve after 1991.

## What This Means for Interest Rate Risk in a Bond Portfolio

The textbook view holds up in this data. Most of the interest rate risk of a bond portfolio comes from the level of yields, and a parallel shift captures most of it, so duration is the right first measure. On US Treasuries from 1990 to 2025 the level move explained about four fifths of all monthly yield changes, and well over nine tenths for notes of 2 to 5 years. Adding the slope covered almost everything else, and the curvature was small.

For a professional, the gap sits at the ends of the curve. A portfolio or a liability profile that mixes bills with long bonds needs a slope exposure next to its duration, because the short end moves with the central bank and the level move barely captures it. I would measure risk in the first two moves, keep the third for butterfly trades and portfolios concentrated in the middle of the curve, and re-estimate the moves on recent years. The number to watch is the share the level explains. In the ten years to 2015 it was 84%, against about 95% in the windows ending in the early 1980s, so a risk measure built on duration alone covered noticeably less of the risk at zero rates than it had before.

[^ls]: [Robert Litterman and José Scheinkman, Common Factors Affecting Bond Returns, The Journal of Fixed Income (1991)](https://doi.org/10.3905/jfi.1991.692347){:target="_blank"}
[^bliss]: [Robert R. Bliss, Movements in the Term Structure of Interest Rates, Federal Reserve Bank of Atlanta Economic Review (1997)](https://ideas.repec.org/a/fip/fedaer/y1997iq4p16-33nv.82no.4.html){:target="_blank"}
[^lp]: [Roger Lord and Antoon Pelsser, Level-Slope-Curvature: Fact or Artefact?, Applied Mathematical Finance (2007)](https://doi.org/10.1080/13504860600661111){:target="_blank"}

### Data and method

**Source:** the US Department of the Treasury's Daily Treasury Par Yield Curve Rates, January 1990 to December 2025, and the Federal Reserve Board's zero-coupon Treasury curve of Gürkaynak, Sack and Wright (The U.S. Treasury Yield Curve: 1961 to the Present), August 1971 to December 2025. For the other countries: the Deutsche Bundesbank's term structure of federal securities, the European Central Bank's euro area curve of all central government bonds, Japan's Ministry of Finance and the Bank of Canada, each from its first full month to December 2025.

**How the series are built:** the Treasury par yields are the yields at which a bond of each maturity would price at par. The 1-month bill, the 2- and 4-month bills and the 20- and 30-year bonds are left out because they are not published for the whole period, which leaves eight maturities from 3 months to 10 years. The Board's curve is a Svensson curve fitted to off-the-run notes and bonds, annually compounded. I use its 1-, 2-, 3-, 5-, 7- and 10-year points, the maturities the longer history has from August 1971. The German and euro area curves are also fitted Svensson curves.

**What I did to it:** monthly data take the curve on the last day of each month. The principal components are the eigenvectors of the covariance matrix of the yield changes, ordered by the share of the variance they explain, and oriented so that the level is a rise of all yields and the slope a rise of long yields against short ones. A move's size in a typical month is its loading times the standard deviation of its scores. The share of each yield explained is one minus the variance of what the moves leave out over the variance of that yield's change. Rolling windows are ten calendar years ending in December. The test after the paper fits the moves on August 1971 to December 1991 and applies those fixed loadings to January 1992 to December 2025. The zero-rate window is January 2009 to November 2015, the months the Fed's target range was 0 to 0.25%.

**Limits:** principal components describe the changes of the curve. They say nothing about why yields moved or where they go next. Fitted curves are smoother than the yields of single bonds, which lifts the share explained a little: on the same six maturities from 1990 to 2025 the three moves explain 99.8% of the Board's curve against 99.5% of the par yields. Three moves on eight maturities leave little room for the shorter bills and the longest bonds, which are left out here.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Treasury's yield curve, the Federal Reserve Board's zero-coupon curve and the other central banks' curves, and calculates the [principal components of the yield curve](/projects/financetoolkit/docs/fixedincome/yield-curve-principal-components). The Python button on each chart shows the code and the MCP button a question that returns data behind it.

**Further reading:** Robert Litterman and José Scheinkman, [Common Factors Affecting Bond Returns](https://doi.org/10.3905/jfi.1991.692347){:target="_blank"} (The Journal of Fixed Income, 1991). Refet S. Gürkaynak, Brian Sack and Jonathan H. Wright, [The U.S. Treasury Yield Curve: 1961 to the Present](https://doi.org/10.1016/j.jmoneco.2007.06.029){:target="_blank"} (Journal of Monetary Economics, 2007). Roger Lord and Antoon Pelsser, [Level-Slope-Curvature: Fact or Artefact?](https://doi.org/10.1080/13504860600661111){:target="_blank"} (Applied Mathematical Finance, 2007).

{% include ft-charts-script.html %}

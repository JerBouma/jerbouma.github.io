---
title: "Nelson-Siegel Tested: Four Numbers Fit the Yield Curve"
seo_title: "Nelson-Siegel Yield Curve Model Tested on Treasuries"
date: 2035-05-29 15:00:00 +0200
last_modified_at: 2035-05-29
permalink: /articles/nelson-siegel-yield-curve
excerpt: "Four numbers were enough to draw the US Treasury curve from 1990 to 2025: on the maturities from 3 months to 10 years the Nelson-Siegel curve missed by about 3 basis points in a typical month. Beyond the last maturity it was fitted to, the miss grew to about 20."
description: "The Nelson-Siegel model tested on US Treasury yields, 1990 to 2025: four numbers fit within about 3 basis points, but the parameters jump and long yields miss."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Every discount curve, from a central bank's published curve to the one behind a pension fund's liabilities, has to turn a dozen quoted yields into a yield for every maturity. One of the most used ways to do that needs only four numbers. How close do they get?"
key_points:
  - "On US Treasury yields from 3 months to 10 years, the four-number Nelson-Siegel curve missed by about 3 basis points in a typical month from 1990 to 2025, and by more than 10 in only four months, three of them in the autumn of 2008."
  - "The four numbers only read as the level, slope and curvature of the curve when the decay is fixed, as Diebold and Li proposed. Chosen afresh every month, the level moved more than five times as much as the 10-year yield."
  - "Fitted up to 10 years, the curve missed the 30-year yield by about 20 basis points in a typical month, and by more than a percentage point in one month in ten. The Svensson curve, with two more numbers, missed by about twice as much."
cover:
  image: /assets/images/articles/nelson-siegel-yield-curve/cover.jpg
  alt: "A pale green French curve, a flat drawing template with smooth curved edges and cut-out loops, lying on a black surface."
  credit: "Altes Kurvenlineal, VSchagow, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Altes_Kurvenlineal_2010.jpg"
  position: "50% 55%"
  creator: "VSchagow"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

At the end of December 2025 the yield of a zero-coupon US Treasury fell from 3.8% at one month to 3.5% at two years, and then rose to 5.1% at 30 years. A curve drawn with only four numbers came within a tenth of a percentage point of every quoted yield but one.

That curve is the one Charles Nelson and Andrew Siegel proposed in 1987: a level, a slope, a curvature and a decay, which together can draw the shapes a yield curve usually takes. How close do four numbers get to the Treasury curve over a longer period? On the maturities from 3 months to 10 years, the fitted curve missed by about 3 basis points in a typical month from 1990 to 2025. That matters because central banks publish their curves with this model or its extension, and every valuation that discounts a cash flow between two quoted maturities relies on a curve like it. I use the zero-coupon Treasury curve at each month end from January 1990 to December 2025, built from the Treasury's daily par yield curve.

## Four Numbers Draw Every Usual Shape

Nelson and Siegel wanted a curve that is "parsimonious", with as few parameters as possible, and that can still be rising, falling, humped or S-shaped.[^ns] Their curve adds three parts. The level is the yield at a very long maturity. The slope says how far the shortest yield sits below or above that level, and it fades out with maturity. The curvature adds a hump, or a dip, in the middle. The fourth number, the decay, sets how fast the slope fades and where the hump sits.

On their own data, Treasury bills with up to a year to maturity from 1981 to 1983, the curve explained 96% of the differences in yields across maturities, and in a first version of the paper its median error was just over seven basis points.[^nber] Since then the Treasury curve has taken very different shapes, each drawn with the same four numbers:

{% capture code_shapes %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

zero_curve = fixedincome.get_zero_coupon_curve(countries="United States", period="monthly")
maturities = list(zero_curve["United States"].columns)

# the four numbers of every month, and the yields of that curve at the quoted maturities
parameters = fixedincome.get_nelson_siegel_svensson(countries="United States", period="monthly", method="nelson_siegel")
fitted_curve = fixedincome.get_nelson_siegel_svensson(
    countries="United States", period="monthly", method="nelson_siegel", maturities=maturities
)

shapes = {}
for month in ["2020-06", "2023-06", "2025-12"]:
    shapes[month] = {"Zero-coupon yield": zero_curve.loc[month], "Nelson-Siegel curve": fitted_curve.loc[month]}
```
{% endcapture %}
{% include ft-chart.html id="nsc-shapes" src="/assets/data/article-charts.json" label="US Treasury zero-coupon yields and the fitted Nelson-Siegel curve in June 2020, June 2023 and December 2025" code=code_shapes mcp="Fit the Nelson-Siegel model to the US Treasury zero-coupon curve at the end of June 2020, June 2023 and December 2025, and give the fitted yields at 1, 3 and 6 months and 1, 2, 5, 10, 20 and 30 years next to the actual zero-coupon yields." %}

In June 2020, three months after the Federal Reserve cut its rate to almost zero as the pandemic spread, the curve started near zero and rose steeply after five years. In June 2023, after the Fed had raised its rate above 5%, it was inverted, with bills paying well above the 10-year note. **In all three months the four numbers followed the shape of the curve closely, and the clearest miss was the 20-year yield in June 2023.**

## A Typical Miss of Three Basis Points

The size of the gap between the fitted curve and the quoted yields is measured as the root mean squared error: the typical distance between a fitted yield and the actual one, in basis points. To compare like with like over 36 years, I fit the curve each month to the eight maturities the Treasury quoted throughout, from 3 months to 10 years. The gap stayed small in almost every month:

{% capture code_fit %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

eight = ["3M", "6M", "1Y", "2Y", "3Y", "5Y", "7Y", "10Y"]

# the fit error of every month, on the eight maturities quoted from 1990 to 2025
nelson_siegel = fixedincome.get_nelson_siegel_svensson(
    countries="United States", period="monthly", method="nelson_siegel", fit_maturities=eight
)
svensson = fixedincome.get_nelson_siegel_svensson(
    countries="United States", period="monthly", method="svensson", fit_maturities=eight
)
error = nelson_siegel["United States"]["Root Mean Squared Error"] * 10_000
error_svensson = svensson["United States"]["Root Mean Squared Error"] * 10_000

# the gap at every quoted maturity when the curve is fitted to all of them
zero_curve = fixedincome.get_zero_coupon_curve(countries="United States", period="monthly")["United States"]
fitted_curve = fixedincome.get_nelson_siegel_svensson(
    countries="United States", period="monthly", method="nelson_siegel", maturities=list(zero_curve.columns)
)["United States"]
gap_by_maturity = ((fitted_curve - zero_curve) * 10_000).abs().mean()

# the same model on the whole curves of other countries
other_countries = fixedincome.get_nelson_siegel_svensson(
    countries=["Japan", "Canada", "Sweden"], period="monthly", method="nelson_siegel"
)
```
{% endcapture %}
{% include ft-chart.html id="nsc-fit" src="/assets/data/article-charts.json" label="Root mean squared error of the Nelson-Siegel and Svensson fits of the US Treasury zero-coupon curve, monthly, and the average gap by maturity, January 1990 to December 2025" code=code_fit mcp="Fit the Nelson-Siegel model to the US Treasury zero-coupon curve at each month end from January 1990 to December 2025, and give the root mean squared error of each fit and the fitted yields at 1 and 3 months and 1, 2, 5, 10, 20 and 30 years next to the actual zero-coupon yields." %}

**The curve missed the eight yields by about 3 basis points in a typical month, and by more than 10 in only four months, three of them in the autumn of 2008.** That is less than half what Nelson and Siegel had on their bills. The worst months came after Lehman Brothers collapsed in September 2008, when investors rushed into bills and their yields fell far more than those of longer notes. The Svensson curve, which adds a second hump and so two more numbers, roughly halved the gap again.

On the whole curve, from one month to 30 years, the fit was looser, about 7 basis points in a typical month, and the largest gap was at 20 years. The 20-year yield was missed by about 15 basis points on average, three times as much as most other maturities. In more than half of the months it was quoted, the 20-year yield sat above the 30-year yield. A curve with a single hump cannot rise to 20 years, dip at 30 and still fit the short end, so it splits the difference.

## The Numbers Jump Unless the Decay Is Fixed

Francis Diebold and Canlin Li showed in 2006 that the three betas of the curve can be read as the level, slope and curvature of the yield curve, and used them to forecast it.[^dl] For that they fixed the decay at about 1.4 years, the value at which the hump peaks at a maturity of 30 months, and only fitted the other three numbers each month. Nelson and Siegel instead chose the decay that fits best. That choice matters far more for the numbers than for the curve:

{% capture code_level %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

eight = ["3M", "6M", "1Y", "2Y", "3Y", "5Y", "7Y", "10Y"]

# the decay chosen every month, and fixed at the value of Diebold and Li (2006)
fitted_decay = fixedincome.get_nelson_siegel_svensson(
    countries="United States", period="monthly", method="nelson_siegel", fit_maturities=eight
)["United States"]
fixed_decay = fixedincome.get_nelson_siegel_svensson(
    countries="United States", period="monthly", method="nelson_siegel", fit_maturities=eight, decay=1 / (0.0609 * 12)
)["United States"]

# the level as an annually compounded yield, next to the 10-year zero-coupon yield
zero_curve = fixedincome.get_zero_coupon_curve(countries="United States", period="monthly")["United States"]
level_fitted_decay = np.expm1(fitted_decay["Beta 0"])
level_fixed_decay = np.expm1(fixed_decay["Beta 0"])
ten_year = zero_curve["10Y"]
```
{% endcapture %}
{% include ft-chart.html id="nsc-level" src="/assets/data/article-charts.json" label="Level of the Nelson-Siegel curve with the decay fitted every month and with the decay fixed, against the 10-year US Treasury zero-coupon yield, January 1990 to December 2025" code=code_level mcp="Give the Nelson-Siegel level, slope, curvature and decay of the US Treasury zero-coupon curve at each month end from January 1990 to December 2025, next to the 10-year zero-coupon yield." %}

With the decay chosen afresh every month, the level moved by more than a percentage point from one month to the next on average, against about a fifth of a point for the 10-year yield. In August 2007 the best-fitting decay jumped from about two years to more than 30, the top of the range searched, and the level, which then describes a maturity far beyond any bond, came out at almost 40% when no Treasury yield was above 5.1%. The curve itself still fitted, because the slope and the curvature moved by just as much in the opposite direction.

**With the decay fixed, the level followed the 10-year yield closely, and the slope and the curvature followed the shape of the curve.** I measure that with the correlation, which is 1 when two series move in perfect step and 0 when they are unrelated. The level had a correlation of 0.97 with the 10-year yield, the same as Diebold and Li found on the years 1985 to 2000. The price is a slightly looser fit, about 6 basis points instead of 3, which I think is a small cost for anyone who tracks the parameters over time.

## Beyond Ten Years the Curve Is a Guess

Nelson and Siegel tested their curve on a bond it had not been fitted to: they used the curve drawn from bills to price a long-term Treasury bond, and found a correlation of 0.96 between the predicted and the actual price. A curve that fits the quoted yields is also used to read yields where none are quoted, such as the long end of a discount curve. So I fitted it each month to the maturities up to 10 years and set its yield at 30 years against the actual 30-year yield:

{% capture code_extrapolate %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

eight = ["3M", "6M", "1Y", "2Y", "3Y", "5Y", "7Y", "10Y"]

zero_curve = fixedincome.get_zero_coupon_curve(countries="United States", period="monthly")["United States"]

# curves fitted to 3 months to 10 years only, read at 30 years
nelson_siegel = fixedincome.get_nelson_siegel_svensson(
    countries="United States", period="monthly", method="nelson_siegel", fit_maturities=eight, maturities=["30Y"]
)["United States"]["30Y"]
svensson = fixedincome.get_nelson_siegel_svensson(
    countries="United States", period="monthly", method="svensson", fit_maturities=eight, maturities=["30Y"]
)["United States"]["30Y"]

thirty_year = zero_curve["30Y"]
gap = (nelson_siegel - thirty_year).dropna() * 10_000
gap_svensson = (svensson - thirty_year).dropna() * 10_000
gap_ten_year = (zero_curve["10Y"] - thirty_year).dropna() * 10_000
```
{% endcapture %}
{% include ft-chart.html id="nsc-extrapolate" src="/assets/data/article-charts.json" label="The 30-year US Treasury zero-coupon yield and the yield at 30 years of Nelson-Siegel and Svensson curves fitted to 3 months to 10 years, January 1990 to December 2025" code=code_extrapolate mcp="Give the 10-year and 30-year US Treasury zero-coupon yields at each month end from January 1990 to December 2025." %}

**Fitted up to 10 years, the curve missed the 30-year yield by about 20 basis points in a typical month, and by more than a percentage point in one month in ten.** At the 10-year point it was fitted to, the miss was less than 2 basis points. The worst year was 2012, when the Fed held short rates near zero. Over the whole period the curve still beat simply taking the 10-year yield as the 30-year yield, which missed by about 50 basis points in a typical month.

The extra flexibility of the Svensson curve, which halved the gap within the data, made this worse: its 30-year yield was off by about 40 basis points in a typical month and by more than a percentage point in about a third of the months. The second hump bends to fit small differences between the quoted yields, and beyond the last of them nothing holds it in place, so a better fit inside the data told little about the curve outside it.

The fit itself was not a feature of the US curve alone. On the whole government curves of Japan, Canada and Sweden, the same four numbers missed by about 4 basis points in a typical month from 1990 (2000 for Canada) to 2025.

## What This Means for Building and Reading a Yield Curve

The textbook view holds up in this data: the Nelson-Siegel curve is a good, compact description of a government yield curve. On US Treasuries from 1990 to 2025 its four numbers came within a few basis points of the yields from 3 months to 10 years in nearly every month, in the decades after the paper was published, and on the curves of three other countries. For interpolating between quoted maturities, such as discounting a cash flow due in eight years, it is a sound choice.

For a professional the limits sit in two places. The first is the parameters. Read them only with the decay fixed, as Diebold and Li did, because with a decay chosen every month the level can move by more than a percentage point in a month that the curve itself hardly changes, which makes it useless as a series to track or to hedge. Next to that, treat everything beyond the longest maturity the curve was fitted to as a guess. A miss of 20 basis points at 30 years is a large error for a pension fund or an insurer whose liabilities sit at that end, and more parameters made it larger. I would fit the curve to every maturity the liabilities touch and, where the market quotes none, use a method built for extrapolation, such as the Smith-Wilson curve with an explicit ultimate forward rate, and say which one was used. The [three moves behind the curve's changes](/articles/yield-curve-three-factors) describe how that curve tends to shift once it is built.

[^ns]: [Charles R. Nelson and Andrew F. Siegel, Parsimonious Modeling of Yield Curves, The Journal of Business (1987)](https://doi.org/10.1086/296409){:target="_blank"}
[^nber]: [Charles R. Nelson and Andrew F. Siegel, Parsimoneous Modeling of Yield Curves for U.S. Treasury Bills, NBER Working Paper 1594 (1985)](https://www.nber.org/papers/w1594){:target="_blank"}
[^dl]: [Francis X. Diebold and Canlin Li, Forecasting the Term Structure of Government Bond Yields, Journal of Econometrics (2006)](https://doi.org/10.1016/j.jeconom.2005.03.005){:target="_blank"}

### Data and method

**Source:** the US Department of the Treasury's Daily Treasury Par Yield Curve Rates, January 1990 to December 2025, at each month end. For the other countries: the government curves of Japan's Ministry of Finance (January 1990), the Bank of Canada (January 2000) and Sweden's Riksbank (January 1990), each to December 2025.

**How the series are built:** the zero-coupon yields are bootstrapped from the par yields: bill yields are converted to annual compounding, and beyond one year the par yields are interpolated linearly to every coupon date and each discount factor follows from the earlier ones. The 20-year yield is quoted from October 1993 and the 30-year yield is missing from March 2002 to January 2006, when the Treasury did not issue the bond. The 1-month bill is quoted from 2001 and the 2-, 4- and 1.5-month bills later still, so the comparison over time uses the eight maturities quoted throughout, 3 months to 10 years.

**What I did to it:** the Nelson-Siegel and Svensson curves are fitted each month by least squares on continuously compounded zero rates: given the decay the betas follow exactly, and the decay is searched on a grid from 0.1 to 30 years and refined, which can take it to about 32 years. The few months at that limit give the largest jumps in the level. The level is kept at or above the lower of zero and the longest yield. The fit error is the root mean squared gap between fitted and actual yields. For the fixed decay I use Diebold and Li's value of 0.0609 a month, a decay of 1.37 years. The test beyond the data fits the curves to 3 months to 10 years only and compares their yield at 30 years with the 30-year zero-coupon yield, in the 385 months it is quoted. The correlations are of the levels, month by month.

**Limits:** bootstrapped yields carry the quirks of single bonds, such as the 20-year bond's yield above the 30-year, and a fitted curve smooths these away, so part of the gap is not an error of the model at all. The fit is measured at month ends and on yields, not on the prices of individual bonds. Nelson and Siegel fitted bills up to one year and Diebold and Li maturities up to 10 years, so the test at 30 years asks more of the curve than either paper did.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which bootstraps the [zero-coupon curve](/projects/financetoolkit/docs/fixedincome/zero-coupon-curve) and fits the [Nelson-Siegel and Svensson models](/projects/financetoolkit/docs/fixedincome/nelson-siegel-svensson) to it. The Python button on each chart shows the code and the MCP button a question that returns data behind it.

**Further reading:** Charles R. Nelson and Andrew F. Siegel, [Parsimonious Modeling of Yield Curves](https://doi.org/10.1086/296409){:target="_blank"} (The Journal of Business, 1987). Francis X. Diebold and Canlin Li, [Forecasting the Term Structure of Government Bond Yields](https://doi.org/10.1016/j.jeconom.2005.03.005){:target="_blank"} (Journal of Econometrics, 2006). Lars E. O. Svensson, [Estimating and Interpreting Forward Interest Rates: Sweden 1992-1994](https://doi.org/10.3386/w4871){:target="_blank"} (NBER Working Paper 4871, 1994).

{% include ft-charts-script.html %}

---
title: "Did TIPS Breakevens Predict US Inflation?"
seo_title: "TIPS Breakeven Inflation vs Realised Inflation, 1999 to 2025"
date: 2028-09-14 15:00:00 +0200
last_modified_at: 2028-09-14
permalink: /articles/tips-breakeven-inflation
excerpt: "From 1999 to 2015 the 10-year US breakeven averaged 2.2%, exactly the inflation of the decades that followed. But a higher breakeven did not come before a hotter decade."
description: "TIPS breakeven inflation tested against realised US inflation from 1999 to 2025, with UK gilts from 1987: right on average, no timing, and misleading in 2008."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "The gap between a nominal Treasury and an inflation-protected one is read every day as the inflation the market expects. I checked what that number said against the inflation that came after it, in the US from 1999 and in the UK from 1987."
key_points:
  - "From 1999 to 2015 the 10-year US breakeven averaged 2.2%, and consumer prices over the following ten years also rose 2.2% a year on average."
  - "A higher breakeven did not come before a hotter decade: a flat 2% missed the inflation that followed by less, although with fewer than two separate decades of data none of the forecasts can be ranked with confidence."
  - "The breakeven also holds premia: in November 2008 the 5-year was -1.8%, while prices then rose about 1.9% a year over the next five years."
cover:
  image: /assets/images/articles/tips-breakeven-inflation/cover.jpg
  alt: "Black-and-white photograph of a woman at a desk leafing through a tall stack of printed sheets of $50 government bonds, with more sheets spread on the table in front of her."
  credit: "Woman holding $50 bonds, probably Liberty Bonds, Bureau of Engraving and Printing, Harris & Ewing, 1917 to 1919, public domain (Library of Congress, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Woman_holding_$50_bonds,_probably_Liberty_Bonds._Engraving_and_Printing,_Bureau_of_Treasury_Dept._LOC_hec.11328.jpg"
  position: "50% 50%"
  creator: "Harris & Ewing"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Investors who bought a 10-year Treasury in the average month from 1999 to 2015 gave up about 2.2% a year against an inflation-protected bond of the same maturity. Over the ten years that followed each of those months, US consumer prices rose by 2.2% a year on average.

Did the bond market predict inflation? On average it did, and over ten years it came very close. But it could not tell a hot decade from a cool one. In the years in which it priced more inflation, less inflation tended to follow, and a flat 2% would have missed by less. That matters because the breakeven is quoted every day as the market's inflation forecast, and it drives the choice between nominal and inflation-linked bonds in pension funds and liability hedges. I use the Federal Reserve Board's Treasury and TIPS yield curves from 1999 to 2025 against the US consumer price index, and the Bank of England's gilt curves from 1987 as a check.

## The Breakeven Is the Inflation at Which Both Bonds Earn the Same

Irving Fisher set out in 1896 that lenders who see prices rising ask for a higher interest rate to make up for it.[^fisher] Inflation-linked bonds let you read that compensation off the market. The US Treasury first sold Treasury Inflation-Protected Securities (TIPS) in January 1997. They pay a fixed real rate on a principal that rises with the consumer price index, while an ordinary Treasury pays a fixed nominal rate. The gap between the two yields is the breakeven: if inflation comes in above it, the TIPS ends up ahead, and below it, the nominal bond does.

John Campbell and Robert Shiller made the case for such bonds a year before they existed, partly because their prices would show what investors expected inflation to be.[^scorecard] If they are right, the breakeven should be a fair forecast of the inflation that follows. From 1999 to 2025 it mostly stayed in a narrow band near 2%, with two clear breaks and a shorter dip in between:

{% capture code_history %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixed_income = FixedIncome(start_date="1999-01-01", end_date="2025-12-31")

nominal = fixed_income.get_federal_reserve_yield_curve(curve="nominal", period="monthly")
real = fixed_income.get_federal_reserve_yield_curve(curve="real", period="monthly")

# breakeven inflation: the inflation at which both zero-coupon bonds earn the same
breakeven = (1 + nominal[["5Y", "10Y"]]) / (1 + real[["5Y", "10Y"]]) - 1
```
{% endcapture %}
{% include ft-chart.html id="tbe-history" src="/assets/data/article-charts.json" label="US 5-year and 10-year breakeven inflation, January 1999 to December 2025" code=code_history mcp="What was the US 5-year and 10-year breakeven inflation rate at the end of each month from January 1999 to December 2025, from the Federal Reserve Board zero-coupon Treasury and TIPS curves?" %}

**The 10-year breakeven averaged about 2.2% and rarely left a band of one point around it.** The first break came at the end of 2008, after Lehman Brothers failed, when the 5-year breakeven fell below zero. A shorter fall followed in March 2020, as the pandemic closed down economies. The second break came in 2021 and 2022, when US inflation climbed to its highest in four decades as the economy reopened after the pandemic, and the 10-year breakeven rose to almost 3%.

Taken at face value, that breakeven said prices would be lower after five years than at the start, which had not happened in the US since the 1930s. The rest of this test checks how far a breakeven can be read as a forecast at all.

## Over Ten Years It Was Right on Average

To test the breakeven as a forecast, I set each month's breakeven against what consumer prices actually did over the following five or ten years. The two lines come close and then pull apart again:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

fixed_income = FixedIncome(start_date="1999-01-01", end_date="2025-12-31")
economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

nominal = fixed_income.get_federal_reserve_yield_curve(curve="nominal", period="monthly")
real = fixed_income.get_federal_reserve_yield_curve(curve="real", period="monthly")
cpi = economics.get_consumer_price_index(countries="United States", period="monthly")["United States"]

for years in (10, 5):
    breakeven = (1 + nominal[f"{years}Y"]) / (1 + real[f"{years}Y"]) - 1
    # the yearly rise in consumer prices over the following years
    followed = (cpi.shift(-12 * years) / cpi) ** (1 / years) - 1
    both = breakeven.to_frame("Breakeven").join(followed.rename("Inflation that followed")).dropna()
    print(years, both.mean())
```
{% endcapture %}
{% include ft-chart.html id="tbe-us" src="/assets/data/article-charts.json" label="US breakeven inflation against the inflation of the following 10 and 5 years" code=code_us mcp="For each month from January 1999 to December 2015, what was the US 10-year breakeven inflation rate, and how much did the US consumer price index rise per year over the ten years that followed?" %}

**Over ten years the breakeven and the inflation that followed both averaged 2.2% a year.** In about half of the months the breakeven came within half a point of what followed. So the market's price was a fair one, as neither the buyer of TIPS nor the buyer of nominal Treasuries was paid more on average. The TIPS ended ahead in about half of the ten-year windows.

The 5-year breakeven did worse, and almost all of that comes from one episode. In months from 2004 to 2016 it averaged 1.9%, the same as the inflation that followed. In the four years before 2021, five-year windows ran straight into the inflation of 2021 and 2022, and prices rose about 4% a year against the 1.7% the market had priced. In those years the inflation-protected bond paid off as it is meant to, and over all the five-year windows it ended ahead in almost two out of three.

## It Could Not Tell a Hot Decade From a Cool One

A forecast that is right on average can still be useless for timing. A breakeven of 2.6% should come before more inflation than one of 1.7%. In the data it did not:

{% capture code_scatter %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

# the Cleveland Fed's model needs a FRED API key (FRED_API_KEY)
fixed_income = FixedIncome(start_date="1999-01-01", end_date="2025-12-31")
economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

nominal = fixed_income.get_federal_reserve_yield_curve(curve="nominal", period="monthly")
real = fixed_income.get_federal_reserve_yield_curve(curve="real", period="monthly")
cpi = economics.get_consumer_price_index(countries="United States", period="monthly")["United States"]
model = economics.get_model_inflation_expectations(maturity_years=[10])

breakeven = (1 + nominal["10Y"]) / (1 + real["10Y"]) - 1
followed = (cpi.shift(-120) / cpi) ** 0.1 - 1
past = (cpi / cpi.shift(120)) ** 0.1 - 1

forecasts = breakeven.to_frame("Breakeven").join([model["10Y"].rename("Cleveland Fed model"), past.rename("Past ten years")])
forecasts["Flat 2%"] = 0.02
forecasts = forecasts.join(followed.rename("Followed")).dropna()

# the average miss of each forecast, ignoring its sign
misses = forecasts.drop(columns="Followed").sub(forecasts["Followed"], axis=0).abs().mean()
# one point per January
januaries = forecasts[forecasts.index.month == 1][["Breakeven", "Followed"]]
```
{% endcapture %}
{% include ft-chart.html id="tbe-scatter" src="/assets/data/article-charts.json" label="US 10-year breakeven in each January from 1999 to 2015 against inflation over the following ten years" code=code_scatter mcp="For each January from 1999 to 2015, what was the US 10-year breakeven inflation rate and the yearly rise in US consumer prices over the following ten years?" %}

**In the Januaries from 2004 to 2011, other than 2009, the breakeven stood at about 2.5% or more, and most of the decades that followed averaged less than 2% inflation a year.** The hottest decade, the one from 2015 that took in the surge of 2021, started from one of the lowest breakevens, and the lowest of all, in 1999 when TIPS were new, was followed by more inflation than average. January 2013 is the exception, with the highest breakeven and a decade that ran warm. Taken together, the relationship ran the wrong way, if anything.

The simplest forecasts did at least as well. A flat 2%, the inflation goal the Federal Reserve made explicit in 2012, missed the inflation of the following decade by about 0.4 points on average, against about 0.6 for the breakeven. The inflation of the past ten years and the Cleveland Fed's model of expected inflation did about as well as the breakeven. These windows overlap, though, and 17 years of starting months hold fewer than two decades that don't share any months. With so little, none of these forecasts can be ranked with confidence, and the flat 2% has the advantage of hindsight: no one knew in 1999 that inflation would average close to it.

## In Britain Implied Inflation Ran High Until 1997

Gilts give a longer test. Britain has issued index-linked gilts since 1981, and the Bank of England publishes the implied inflation from 1985. These gilts pay the Retail Prices Index, so that is the inflation I compare them with. The decade starts in 1987, and one month stands out:

{% capture code_uk %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1987-01-01", end_date="2025-12-31")

implied = economics.get_breakeven_inflation_expectations(countries="United Kingdom", period="monthly")["United Kingdom"]
rpi = economics.get_consumer_price_index(countries="United Kingdom", period="monthly", measure="rpi")["United Kingdom"]

for years in (10, 5):
    followed = (rpi.shift(-12 * years) / rpi) ** (1 / years) - 1
    both = implied[f"{years}Y"].to_frame("Implied inflation").join(followed.rename("RPI inflation that followed")).dropna()
    print(years, both.loc[:"1997-04"].mean(), both.loc["1997-06":].mean())
```
{% endcapture %}
{% include ft-chart.html id="tbe-uk" src="/assets/data/article-charts.json" label="UK implied inflation against RPI inflation over the following 10 and 5 years, 1987 to 2025" code=code_uk mcp="For each month from January 1987 to December 2015, what was the UK 10-year implied inflation of gilts from the Bank of England, and how much did the UK Retail Prices Index rise per year over the ten years that followed?" %}

**Until the spring of 1997, gilts priced about 5.3% inflation a year for the coming decade, and prices rose by about 3.1%.** Investors had lived through the inflation of the 1970s and 1980s and kept asking to be paid for it. In May 1997 the new Labour government handed the Bank of England control of interest rates, and implied inflation fell that same day, a story told in [the article on Bank of England independence](/articles/bank-of-england-independence-1997). From June 1997 to 2015 the 10-year implied inflation averaged about 2.8%, against 3.2% that followed.

That is the before-and-after check, and it points the same way as the US. Where the central bank was trusted, the market's price was close on average. Where it wasn't yet, the price held a premium for inflation that never came. In both countries the large misses came in clusters, around a change of regime.

## Where It Misleads: Liquidity Pulled It Down in 2008

The breakeven is the inflation at which both bonds earn the same, which is not quite the inflation the market expects. On top of expected inflation it holds a premium that investors in nominal bonds ask for the risk of inflation, and it loses the extra yield TIPS pay because they are harder to sell. Stefania D'Amico, Don Kim and Min Wei estimated that this second part pushed TIPS yields up to a point above where they should have been when TIPS were new, and up to three points in the financial crisis of 2007 and 2008.[^tips] Set against the Cleveland Fed's model of expected inflation, which takes both premia out:

{% capture code_gap %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

# the Cleveland Fed's model needs a FRED API key (FRED_API_KEY)
fixed_income = FixedIncome(start_date="1999-01-01", end_date="2025-12-31")
economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

nominal = fixed_income.get_federal_reserve_yield_curve(curve="nominal", period="monthly")
real = fixed_income.get_federal_reserve_yield_curve(curve="real", period="monthly")
model = economics.get_model_inflation_expectations(maturity_years=[5, 10])

breakeven = (1 + nominal[["5Y", "10Y"]]) / (1 + real[["5Y", "10Y"]]) - 1
# what the breakeven holds on top of expected inflation
gap = breakeven - model[["5Y", "10Y"]]
```
{% endcapture %}
{% include ft-chart.html id="tbe-gap" src="/assets/data/article-charts.json" label="US breakeven inflation minus the Cleveland Fed's expected inflation, 1999 to 2025" code=code_gap mcp="What was the gap between the US 5-year breakeven inflation rate and the 5-year expected inflation of the Cleveland Fed model at the end of each month from January 1999 to December 2025?" %}

**In November 2008 the 5-year breakeven stood at -1.8%, about 3.6 points below expected inflation.** Prices then rose by about 1.9% a year over the next five years, close to what the model expected. In the weeks after Lehman, investors and banks sold whatever they could, and TIPS were among the hardest bonds to sell. Anyone who read that breakeven as a forecast of deflation, and bought nominal bonds on it, gave up about three and a half points a year against TIPS over the next five years.

The early years carry the same trap. From 1999 to 2002 the 5-year breakeven sat about a point below expected inflation, and the 5-year windows that started then missed by about as much. Taking out those years and the windows that ran into 2021, the 5-year breakeven of 2004 to 2016 matched the inflation that followed almost to the decimal.

The premium can also turn the other way. In 2021 the 5-year breakeven ran about a point above expected inflation, as investors paid more for protection when prices started to rise. A rising breakeven in that kind of year says as much about the price of insurance as about the inflation people expect.

## What This Means for an Inflation Hedge

The textbook view holds up. An inflation-linked bond protects against inflation, and over these years the price of that protection was fair. TIPS paid the inflation that came whatever the breakeven was, and over ten years the breakeven matched the inflation that followed on average. What the data doesn't support is reading the breakeven as a forecast with timing in it. A high breakeven did not come before a hotter decade, and the largest misses came around regime changes and market stress, when the premia moved most.

For a professional, the breakeven is best used as the hurdle it is: the inflation above which an inflation-linked bond beats a nominal one. A liability hedge in TIPS or index-linked gilts is insurance against a change in the inflation regime, as in 2021. Betting on beating the breakeven paid off about as often as not in these data. Next to that, the breakeven is worth reading against a measure of expected inflation that takes the premia out, such as the Cleveland Fed's model. A sharp fall in the breakeven during a sell-off is first of all a sign of stress in the TIPS market.

[^fisher]: [Fisher, I. (1896). Appreciation and Interest. Publications of the American Economic Association, 11(4)](https://archive.org/details/appreciationinte00fish){:target="_blank"}
[^scorecard]: [Campbell, J. Y., and Shiller, R. J. (1996). A Scorecard for Indexed Government Debt. NBER Working Paper 5587](https://www.nber.org/papers/w5587){:target="_blank"}
[^tips]: [D'Amico, S., Kim, D. H., and Wei, M. (2018). Tips from TIPS: The Informational Content of Treasury Inflation-Protected Security Prices. Journal of Financial and Quantitative Analysis, 53(1)](https://doi.org/10.1017/S0022109017000916){:target="_blank"}

### Data and method

**Source.** The zero-coupon yield curves of the Federal Reserve Board for nominal Treasuries (Gürkaynak, Sack and Wright, 2007) and TIPS (Gürkaynak, Sack and Wright, 2010), month-end, January 1999 to December 2025. The US consumer price index for all urban consumers (CPI-U) of the Bureau of Labor Statistics, not seasonally adjusted. The expected inflation of the Federal Reserve Bank of Cleveland's model. For the UK, the Bank of England's implied inflation spot curve and the Retail Prices Index (RPI) of the Office for National Statistics, from January 1987. Data to 31 December 2025.

**How the series is built.** The Fed's curves are fitted every day to off-the-run Treasuries and TIPS. The TIPS curve starts in January 1999, two years after the first TIPS were sold, as there were too few bonds to fit a curve before. The Bank of England's implied inflation is the gap between its nominal and real gilt spot curves. TIPS are indexed with a lag of about three months, and index-linked gilts with eight months for those issued before 2005 and three months after. This test leaves the lag out. For the US, allowing for it moves the inflation over a window by about a tenth of a point on average over five years and less over ten. The longer lag of the older gilts can move the UK windows by more. The US index for October 2025 was not published because of the lapse in federal funding that autumn, so the window that ends in that month is missing.

**What I did to it.** The breakeven is (1 + nominal yield) / (1 + real yield) - 1 at 5 and 10 years. For each month I set it against the yearly rise in the price index over the following 5 or 10 years, so the last 10-year window starts in December 2015 and the last 5-year window in December 2020. The windows overlap, so I used Newey-West standard errors with as many lags as a window has months. The average 10-year gap is zero (t = 0.0), the average 5-year gap 0.6 points (t = 1.8), and the slope of the inflation that followed on the 10-year breakeven -0.32 (t = -2.2), a figure that the small number of separate decades makes unreliable. Before and after Bank of England independence, I left out May 1997 itself.

**Limits.** 17 years of 10-year windows and 22 of 5-year windows hold only a few independent observations. The Cleveland Fed's model is estimated over the whole sample, and a flat 2% is a benchmark chosen with hindsight. The RPI that index-linked gilts pay has run above the consumer prices index, so UK figures are not comparable with the US in level. The causes named for the misses (liquidity in 2008, the premium for protection in 2021) are readings of the timing supported by the papers cited, not tested here.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the Treasury and TIPS curves come from its fixed income module, and the consumer prices, the Cleveland Fed's model and the UK implied inflation from its [economics module](/projects/financetoolkit/docs/economics). Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Gürkaynak, R. S., Sack, B., and Wright, J. H. (2010). [The TIPS Yield Curve and Inflation Compensation](https://doi.org/10.1257/mac.2.1.70){:target="_blank"}. American Economic Journal: Macroeconomics, 2(1), 70-92.
- Haubrich, J., Pennacchi, G., and Ritchken, P. (2012). [Inflation Expectations, Real Rates, and Risk Premia: Evidence from Inflation Swaps](https://doi.org/10.1093/rfs/hhs003){:target="_blank"}. Review of Financial Studies, 25(5), 1588-1629.
- Campbell, J. Y., Shiller, R. J., and Viceira, L. M. (2009). [Understanding Inflation-Indexed Bond Markets](https://www.nber.org/papers/w15014){:target="_blank"}. NBER Working Paper 15014.

{% include ft-charts-script.html %}

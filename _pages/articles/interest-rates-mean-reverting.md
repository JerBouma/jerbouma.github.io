---
title: "Are Interest Rates Mean Reverting? Too Slowly to Prove"
seo_title: "Are Interest Rates Mean Reverting? Unit Root Tests, 1870 to 2025"
date: 2038-07-20 15:00:00 +0200
last_modified_at: 2038-07-20
permalink: /articles/interest-rates-mean-reverting
excerpt: "From 1870 to 2025, a standard test could not tell the bond yields of 15 countries from a random walk. If yields do revert to a normal level, a gap halves in about 20 years, and forecasts that counted on it did no better than assuming no change."
description: "Unit root tests on bond yields of 15 countries, 1870 to 2025: how fast interest rates revert to the mean, why tests can't tell, and what it means for forecasts."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Interest rate models assume that rates are pulled back towards a normal level. Two centuries of government bond yields show how strong that pull is, and whether anyone could have used it."
key_points:
  - "From 1870 to 2025, the standard test could not rule out a random walk for the long-term bond yield of any of 15 countries, and the opposite test could not rule out a return to a normal level in 13 of them. On their full records, four countries, among them Britain from 1727, tipped towards mean reversion."
  - "If yields revert, they do it slowly: a gap from the average halves in about 18 years in the US and 21 in the median country, a speed at which 150 years of data reveal it fewer than one time in five."
  - "Ten-year forecasts made at the time that counted on a return to the average did no better than assuming no change, with slightly more error in 14 of 15 countries: a little better before 1950, worse from 1950 to 1980 as yields rose, and about even from 1981."
cover:
  image: /assets/images/articles/interest-rates-mean-reverting/cover.jpg
  alt: "Coloured aquatint of a crowded hall with high arched walls, a large clock and a board on the back wall, and brokers in top hats and long coats standing in groups on the floor."
  credit: "The Stock Exchange, plate 75 of The Microcosm of London, Thomas Rowlandson and Augustus Charles Pugin, 1810, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Microcosm_of_London_Plate_075_-_New_Stock_Exchange.jpg"
  position: "50% 25%"
  creator: "Thomas Rowlandson and Augustus Charles Pugin"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The yield on US government bonds averaged 4.5% from 1870 to 2025. In those 156 years it crossed that average only seven times. It stayed below it for 45 years in a row, from 1921 to 1965, and then above it for 37 years, from 1966 to 2002, with a peak of 13.9% in 1981 on the way.

Do interest rates return to a normal level? Over 156 years of bond yields, the data can hardly tell. A standard test could not rule out that long-term yields simply wander, in any of 15 countries from 1870 to 2025, and a test built the other way round could not rule out that they return either, in 13 of them. On their full records, which reach back to the 18th and early 19th century, four countries lean towards a return. It matters because many rate models, scenario sets and long-run return assumptions build in that pull towards a normal level, and its strength decides how far rates can drift. If the pull is there, it is weak: a gap from the average takes about two decades to halve, and forecasts that counted on it did no better than assuming no change at all. I use yearly long-term government bond yields of 15 countries from the Global Macro Database, from 1870 to 2025 and for most of them from the early 1800s.

## Rate Models Assume a Pull Towards the Average

Oldrich Vasicek published the model in 1977 that made the idea standard.[^vasicek] In it, the short-term interest rate moves at random but is pulled back towards a long-run mean, harder the further away it is. John Cox, Jonathan Ingersoll and Stephen Ross kept that pull in their model of 1985, which also keeps rates from going below zero.[^cir] The reasoning behind it is that rates can't keep rising or falling forever, because borrowers, savers and central banks react long before that.

The alternative is a random walk, in which every shock to a rate moves its level for good and there is no normal level at all. Statisticians call such a series one with a unit root. David Dickey and Wayne Fuller gave the test that tells the two apart in 1979,[^df] and in 1982 Charles Nelson and Charles Plosser ran it on 14 long US series. Only for the unemployment rate could they reject a random walk, and the bond yield was one of the series that looked like one.[^np] The US yield since 1870 shows why the question is hard:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

yields = economics.get_long_term_interest_rate(countries="United States", period="yearly", gmdb_source=True)
average = yields["United States"].mean()
```
{% endcapture %}
{% include ft-chart.html id="irm-us" src="/assets/data/article-charts.json" label="US long-term government bond yield and its average, 1870 to 2025" code=code_us mcp="What was the yearly US long-term government bond yield from 1870 to 2025 according to the Global Macro Database, what was its average over the whole period, and in which years was it highest and lowest?" %}

**The US yield spent 45 years below its average and then 37 years above it.** The low years run from the 1920s through the Depression and the Second World War, when the Federal Reserve capped bond yields to help finance the war, a cap that ended with its accord with the Treasury in 1951, and on into the 1960s. The high years are the inflation that began in the late 1960s and peaked in the 1970s, and the long, slow fall after Paul Volcker's rate increases of 1979 to 1981. A yield that returns to its mean but takes decades to do so looks very much like one that wanders.

## Since 1870, No Country's Yield Passed the Test

The test asks whether a yield's changes depend on how far it is from its average. If high yields tend to fall and low yields tend to rise, by more than chance would give, the test rejects the random walk. I ran it on each of the 15 countries:

{% capture code_test %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1700-01-01", end_date="2025-12-31")

countries = ["United States", "United Kingdom", "France", "Netherlands", "Germany", "Italy", "Spain", "Belgium", "Denmark", "Norway", "Sweden", "Switzerland", "Japan", "Canada", "Australia"]
yields = economics.get_long_term_interest_rate(countries=countries, period="yearly", gmdb_source=True)
yields = yields.interpolate(limit_area="inside")

econometrics = Econometrics(data=yields.loc["1870":"2025"], changes="none")

unit_root_since_1870 = econometrics.get_unit_root_test(period="yearly", method="augmented_dickey_fuller")
stationarity_since_1870 = econometrics.get_kpss_test(period="yearly")

econometrics_full = Econometrics(data=yields.loc[:"2025"], changes="none")

unit_root_full_record = econometrics_full.get_unit_root_test(period="yearly", method="augmented_dickey_fuller")
```
{% endcapture %}
{% include ft-chart.html id="irm-test" src="/assets/data/article-charts.json" label="Unit root test on the long-term government bond yields of 15 countries, 1870 to 2025 and each country's full record" code=code_test mcp="Run the Augmented Dickey-Fuller unit root test on the yearly long-term government bond yields from the Global Macro Database of the United States, United Kingdom, Japan, Canada and Sweden from 1870 to 2025. Which of them reject a unit root at the 5 percent level?" %}

**From 1870 to 2025, the test rejected the random walk in none of the 15 countries.** Sweden, Canada, Australia and Spain came close, and Switzerland and Japan were furthest away. On each country's full record, four of them pass: the UK, whose record starts in 1727 and is the longest, France, Spain and Norway. France's very strong result comes from its first three years, 1798 to 1800, when yields of 20% to 34% followed the state's default on two thirds of its debt; without them it passes only narrowly. That the longest record is the one that passes fits the next section.

That does not make yields random walks. A second test, by Denis Kwiatkowski and co-authors, starts from the other side and assumes a yield that returns to its mean unless the data says otherwise. From 1870 it rejected that for the UK and Japan. For the other 13 countries neither answer can be ruled out. The countries also shared the same wars, the same inflation of the 1970s and the same fall in yields after 1981, so 15 results are closer to a handful of independent ones.

## A Gap Takes About 20 Years to Halve

The speed of the pull can still be measured, with the same regression that sits inside the test. A convenient way to say it is the half-life, the number of years in which a gap between the yield and its average halves on average. For the US it is about 18 years, and in the median country about 21. The least squares fit tends to make a slow series look faster than it is, so the true half-lives may well be longer.

At that speed, a test on 150 years of data has little chance. To see how little, I simulated yields that revert at a known speed, with the size of the US yield's yearly moves, and ran the same test on each:

{% capture code_power %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

us = economics.get_long_term_interest_rate(countries="United States", period="yearly", gmdb_source=True)["United States"]
us = us.loc["1870":"2025"]

# the pull towards the mean, fitted on 1870 to 2025: slope, long-run mean, shock size and half-life
slope, constant = np.polyfit(us.values[:-1], us.values[1:], 1)
mean = constant / (1 - slope)
shocks = (us.values[1:] - constant - slope * us.values[:-1]).std(ddof=2)
half_life = np.log(0.5) / np.log(slope)

# the median half-life of the 15 countries, 1870 to 2025
countries = ["United States", "United Kingdom", "France", "Netherlands", "Germany", "Italy", "Spain", "Belgium", "Denmark", "Norway", "Sweden", "Switzerland", "Japan", "Canada", "Australia"]
all_yields = economics.get_long_term_interest_rate(countries=countries, period="yearly", gmdb_source=True)
all_yields = all_yields.loc["1870":"2025"].interpolate(limit_area="inside")
half_lives = {}
for country in countries:
    y = all_yields[country].dropna().values
    half_lives[country] = np.log(0.5) / np.log(np.polyfit(y[:-1], y[1:], 1)[0])
median_half_life = pd.Series(half_lives).median()

# 500 simulated yields per case that revert at a known speed, tested with the same unit root test
rng = np.random.default_rng(0)
share_found = {}
cases = {"Half-life of 5 years": 0.5 ** (1 / 5), "Half-life of 10 years": 0.5 ** (1 / 10), "Median country speed": 0.5 ** (1 / median_half_life), "US speed": slope, "Random walk": 1.0}
for label, pull in cases.items():
    for years in range(25, 275, 25):
        paths = np.empty((years, 500))
        level = np.full(500, mean)
        for t in range(-100, years):
            level = mean + pull * (level - mean) + rng.normal(0, shocks, 500)
            if t >= 0:
                paths[t] = level
        simulated = pd.DataFrame(paths, index=pd.period_range("1800", periods=years, freq="Y"))

        econometrics = Econometrics(data=simulated, changes="none")

        test = econometrics.get_unit_root_test(period="yearly", method="augmented_dickey_fuller")
        share_found[(label, years)] = test.loc["Reject Unit Root (5%)"].astype(bool).mean()

share_found = pd.Series(share_found).unstack(0)
```
{% endcapture %}
{% include ft-chart.html id="irm-power" src="/assets/data/article-charts.json" label="Share of simulated mean-reverting yields in which the unit root test finds reversion, by years of data and half-life" code=code_power mcp="Run the KPSS stationarity test on the yearly long-term government bond yields from the Global Macro Database of the United States, United Kingdom, Japan, Canada and Sweden from 1870 to 2025. Which of them reject stationarity at the 5 percent level, and does that settle whether their yields revert to a mean?" %}

**A yield that reverts at the US speed was found to revert in fewer than one of five samples of 150 years.** A random walk was wrongly found to revert in about 6% of them, so the test does only a little better than a false alarm. With a half-life of five years, 150 years would have been enough in four samples out of five. The US result fits a slow pull just as well as no pull at all.

Robert Shiller and Pierre Perron showed in 1985 why more frequent data doesn't help: what counts is the number of years, not the number of observations.[^sp] It is also why Britain's record from 1727, seven decades longer than any other, shows the pull where its record from 1870 does not. Monthly yields give 12 times as many numbers but hardly more information about a pull that works over decades, and Shiller's monthly US yield from 1871 gives the same verdict as the yearly one.

## Betting on the Return Did No Better Than No Change

For a professional, the more useful question is whether the pull helped a forecast. So I put myself at the end of every year from 1900 and forecast each country's yield ten years ahead with only the years known then. One forecast expected the gap from the average to close at the speed fitted up to that year, and the other expected no change at all. The result depended on when the forecast was made:

{% capture code_forecast %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

countries = ["United States", "United Kingdom", "France", "Netherlands", "Germany", "Italy", "Spain", "Belgium", "Denmark", "Norway", "Sweden", "Switzerland", "Japan", "Canada", "Australia"]
yields = economics.get_long_term_interest_rate(countries=countries, period="yearly", gmdb_source=True)
yields = yields.loc["1870":"2025"].interpolate(limit_area="inside")

# ten-year forecasts made at the end of each year from 1900 with only the years known then
horizon = 10
errors = []
for country in countries:
    y = yields[country].dropna()
    for i in range(len(y) - horizon):
        if y.index[i].year < 1900:
            continue
        known = y.values[: i + 1]
        slope, constant = np.polyfit(known[:-1], known[1:], 1)
        mean = constant / (1 - slope) if slope < 1 else known[-1]
        return_to_mean = mean + min(slope, 1) ** horizon * (known[-1] - mean)
        actual = y.values[i + horizon]
        errors.append({"Country": country, "Made in": y.index[i].year, "No change": actual - known[-1],
                       "Return to the mean": actual - return_to_mean, "Historical average": actual - known.mean()})

errors = pd.DataFrame(errors)

# extra error of the return to the mean against no change, per country, for forecasts made in each period
extra_error = {}
for label, first, last in [("All forecasts from 1900", 1900, 2015), ("Made 1900 to 1949", 1900, 1949), ("Made 1950 to 1980", 1950, 1980), ("Made 1981 to 2015", 1981, 2015)]:
    period = errors[errors["Made in"].between(first, last)]
    rmse = (period.set_index("Country")[["No change", "Return to the mean", "Historical average"]] ** 2).groupby(level=0).mean() ** 0.5
    extra_error[label] = rmse["Return to the mean"] / rmse["No change"] - 1

extra_error = pd.DataFrame(extra_error)
```
{% endcapture %}
{% include ft-chart.html id="irm-forecast" src="/assets/data/article-charts.json" label="Extra error of a ten-year forecast that counts on a return to the mean, against no change, 15 countries, by period in which the forecast was made" code=code_forecast mcp="What were the yearly long-term government bond yields of the United States, the United Kingdom, Spain and Japan in the Global Macro Database from 1870 to 2025, and how much did each change over the ten years to 1925, 1950, 1975, 2000 and 2025?" %}

**Over all forecasts since 1900, counting on the return did no better than no change: it had slightly more error in 14 of the 15 countries.** The gap was small, about 2% more error in the median country, and could simply be chance. The periods differ, though. Made before 1950 the return helped a little, in ten countries. Made from 1950 to 1980, it did worse in 12, because it kept pulling forecasts down towards an old average while inflation drove yields up for three decades. Made from 1981 it was about even, worse in seven countries and better in eight.

Betting on the historical average itself was clearly worse, with about a fifth more error ten years ahead in the median country. No change is not a good forecast either: ten years ahead its typical miss on the US yield was about 2.3 percentage points. But the average a forecaster knew at the time kept moving, and the pull was too weak to improve on it over ten years.

## Where It Misleads: Start at a Peak, or Subtract Inflation

The first trap is the start date. Run from 1870 or from 1951, the test does not reject the random walk for the US. Run from 1981, it does, and so it does from 1982, but from no other start year between 1870 and 1990. A sample that opens at the peak and then falls for four decades looks like a yield returning to its mean, when it is only one long fall. The result of a unit root test on a few decades says more about the chosen years than about rates.

The second trap is in real yields. Yields minus inflation, the real yield, passed the test in all 15 countries from 1870 to 2025, which would suggest that real rates return to a normal level even if nominal ones don't. To check it, I built random walks from each country's own yearly yield changes, drawn at random, and subtracted the country's actual inflation:

{% capture code_traps %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

countries = ["United States", "United Kingdom", "France", "Netherlands", "Germany", "Italy", "Spain", "Belgium", "Denmark", "Norway", "Sweden", "Switzerland", "Japan", "Canada", "Australia"]
yields = economics.get_long_term_interest_rate(countries=countries, period="yearly", gmdb_source=True)
yields = yields.loc["1870":"2025"].interpolate(limit_area="inside")
inflation = economics.get_inflation_rate(countries=countries, period="yearly").loc["1870":"2025"]

# the US test from every start year to 2025
by_start_year = {}
for start in range(1870, 1991):
    econometrics = Econometrics(data=yields.loc[str(start):, ["United States"]], changes="none")
    by_start_year[start] = econometrics.get_unit_root_test(period="yearly", method="augmented_dickey_fuller")["United States"]

by_start_year = pd.DataFrame(by_start_year).T

# real yields, and 200 random walks per country minus its actual inflation
econometrics_real = Econometrics(data=yields - inflation, changes="none")

real_yields = econometrics_real.get_unit_root_test(period="yearly", method="augmented_dickey_fuller")

rng = np.random.default_rng(0)
walks_found_to_revert = {}
for country in countries:
    y = yields[country].dropna()
    changes = y.diff().dropna().values
    walks = {s: y.iloc[0] + np.concatenate([[0], np.cumsum(rng.choice(changes, len(changes)))]) - inflation[country].loc[y.index].values for s in range(200)}

    econometrics = Econometrics(data=pd.DataFrame(walks, index=y.index), changes="none")

    test = econometrics.get_unit_root_test(period="yearly", method="augmented_dickey_fuller")
    walks_found_to_revert[country] = test.loc["Reject Unit Root (5%)"].astype(bool).mean()
```
{% endcapture %}
{% include ft-chart.html id="irm-traps" src="/assets/data/article-charts.json" label="Unit root test on the US yield by start year, and on random walks minus inflation in 15 countries" code=code_traps mcp="Run the Augmented Dickey-Fuller unit root test on the yearly US long-term government bond yield from the Global Macro Database, once from 1951 to 2025 and once from 1981 to 2025. Does either reject a unit root at the 5 percent level?" %}

**In the median country, 97% of the random walks minus inflation passed the test.** Inflation jumps around from one year to the next far more than bond yields do, and those jumps, which reverse quickly, make almost any series look mean-reverting to the test. Even in Spain, where the fewest did, about a third passed. So the real yield passing this test says nothing about the pull on real rates. That question needs a measure of expected inflation or far longer data.

## What This Means for a Rate Model

The textbook assumption holds up: since 1870 the data argues against a normal level only for the UK and Japan, and over Britain's full record from 1727 it points the other way, towards one. With seven centuries of data, Kenneth Rogoff, Barbara Rossi and Paul Schmelzing found a pull in long-term real rates too, back towards a trend that has been falling since the Renaissance.[^rrs] What the data speaks against is a fast pull. A half-life of around five years would have shown up clearly in 150 years of data, and the fitted ones are about two decades in most countries. At that speed, the pull did not improve a ten-year forecast overall.

For a scenario set or an asset-liability model, I would therefore calibrate the speed of mean reversion to half-lives of one to three decades, and treat the long-run level itself as uncertain, since the average known at any one time kept moving. The forecasts of 1950 to 1980 show the cost of getting that level wrong. A model that brings yields back to a "normal" 4% or 5% within a decade has more pull in it than the data since 1870 supports. I would also not read much into a unit root test on a few decades of yields, whichever way it comes out: starting the sample at a peak is enough to change the verdict.

What would change my mind is a forecast that, with only the years known at the time, beat no change ten years ahead across most countries, or a long record of expected inflation on which real yields pass the test where the placebo fails.

[^vasicek]: [Oldrich Vasicek, An Equilibrium Characterization of the Term Structure, Journal of Financial Economics 5(2), 1977](https://doi.org/10.1016/0304-405X(77)90016-2){:target="_blank"}
[^cir]: [John C. Cox, Jonathan E. Ingersoll and Stephen A. Ross, A Theory of the Term Structure of Interest Rates, Econometrica 53(2), 1985](https://doi.org/10.2307/1911242){:target="_blank"}
[^df]: [David A. Dickey and Wayne A. Fuller, Distribution of the Estimators for Autoregressive Time Series with a Unit Root, Journal of the American Statistical Association 74(366), 1979](https://doi.org/10.1080/01621459.1979.10482531){:target="_blank"}
[^np]: [Charles R. Nelson and Charles I. Plosser, Trends and Random Walks in Macroeconomic Time Series, Journal of Monetary Economics 10(2), 1982](https://doi.org/10.1016/0304-3932(82)90012-5){:target="_blank"}
[^sp]: [Robert J. Shiller and Pierre Perron, Testing the Random Walk Hypothesis: Power versus Frequency of Observation, Economics Letters 18(4), 1985](https://doi.org/10.1016/0165-1765(85)90058-8){:target="_blank"}
[^rrs]: [Kenneth S. Rogoff, Barbara Rossi and Paul Schmelzing, Long-Run Trends in Long-Maturity Real Rates, 1311-2022, American Economic Review 114(8), 2024](https://doi.org/10.1257/aer.20221352){:target="_blank"}

### Data and method

**Source:** yearly long-term government bond yields and yearly consumer price inflation of 15 countries from the Global Macro Database (Müller, Xu, Lehbib and Chen), and for one comparison Robert Shiller's monthly US long-term interest rate from 1871. The main sample is 1870 to 2025, Switzerland from 1880; each country's full record starts between 1727 (UK) and 1880. All data runs to 31 December 2025.

**How the series is built:** the yield is the yearly average yield on long-term government bonds as the database compiles it, which for the UK in the early years is the yield on consols, the British government's perpetual bonds. Inflation is the yearly change in the average consumer price level.

**What I did to it:** gaps inside a country's record (the UK in 1728, Germany in 1922 to 1923 and 1944 to 1947, Spain in 1824 to 1833 and 1937 to 1939, Belgium in 1914 to 1918, Norway in 1821 and 1843 to 1844) are filled with a straight line between the years on either side, so the few forecasts made inside a gap use a later year. The unit root test is the Augmented Dickey-Fuller test with a constant and the number of lagged changes chosen by the Akaike information criterion; a random walk is rejected when the p-value is below 5%. The stationarity test is the KPSS test with a constant. With a trend added, the unit root test rejects in none of the 15 countries either. The half-life comes from a first-order autoregression fitted by least squares on 1870 to 2025. The simulations use 500 series per case with 100 years of burn-in, the long-run mean and shock size of the US yield, and a fixed seed. The forecasts are made at the end of every year from 1900 with only the years from 1870 up to then, and compared by their root mean squared error; over all forecasts, a Diebold-Mariano test with Newey-West errors finds a difference beyond chance in at most one country per horizon (the UK ten years ahead, against the return to the mean). Shiller's monthly yield, tested the same way from 1871, does not reject the random walk either. The placebo for real yields draws each country's yearly yield changes at random with replacement, 200 times, and subtracts the actual inflation.

**Limits:** the 15 countries are not independent, since wars, the gold standard and the inflation of the 1970s hit all of them. The early records mix bonds of different maturities and some years of thin markets. The test looks for a pull towards one fixed average; a pull towards a level that itself shifts over time, with inflation regimes for example, is a different question. Real yields here use realised inflation, not the inflation people expected.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the yields and inflation and runs the [unit root test](/projects/financetoolkit/docs/econometrics/unit-root-test). The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Rogoff, Rossi and Schmelzing's paper above, on seven centuries of real rates. Kwiatkowski, Phillips, Schmidt and Shin, [Testing the Null Hypothesis of Stationarity against the Alternative of a Unit Root](https://doi.org/10.1016/0304-4076(92)90104-Y){:target="_blank"} (Journal of Econometrics, 1992), on the test that starts from the other side. On this site, [Structural Breaks in Inflation](/articles/structural-breaks-inflation), on why a shift in the average can make a series look more persistent than it is, and [Bonds at Low Yields](/articles/starting-yield-bond-returns), on what the yield at purchase said about the next ten years.

{% include ft-charts-script.html %}

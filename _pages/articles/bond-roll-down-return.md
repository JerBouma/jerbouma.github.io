---
title: "Bond Roll-Down Tested: A Steep Curve Did Pay More"
seo_title: "Bond Roll-Down Return Tested on Treasuries Since 1961"
date: 2035-06-12 15:00:00 +0200
last_modified_at: 2035-06-12
permalink: /articles/bond-roll-down-return
excerpt: "A steep yield curve promises a bond extra return if rates stay where they are. From 1961 to 2025 a five-year US Treasury earned about that much on average, but in the 1960s and 1970s rising rates took it all away."
description: "Bond roll-down tested on US Treasuries since 1961: did a steep yield curve pay the extra return it promised, or did rising rates take it away?"
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "On a steep yield curve a bond gains in price by getting older, with no forecast of rates. One theory says rising rates take that gain away. Sixty years of Treasury curves show which held."
key_points:
  - "When the yield curve slopes up and stays as it is, a longer bond earns more than a one-year Treasury. From 1961 to 2025 a five-year US Treasury earned about what the curve promised, a little over 1% a year extra."
  - "Most of that extra return came in the months with the steepest curves, and German government bonds showed the same."
  - "In the 1960s and 1970s rising rates took the whole promise away, and since 1987 the edge of steep curves has been much smaller and could simply be chance."
cover:
  image: /assets/images/articles/bond-roll-down-return/cover.jpg
  alt: "Men and women in winter coats ride wooden toboggans down a long, steep ice slide between snowy pine trees, while onlookers stand beside the track."
  credit: "Toboggan slide, Beebe Lake, Cornell University, John P. Troy, 1904, public domain (Library of Congress, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Toboggan_slide,_Beebe_Lake,_Cornell_University_LCCN2013646066.jpg"
  position: "50% 50%"
  creator: "John P. Troy"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of December 2010 the US yield curve, which shows the yield of government bonds of each maturity, was steep: a five-year Treasury yielded almost 2 percentage points more than a one-year Treasury. If the curve had looked the same a year later, the five-year bond would have earned almost 4% more than the one-year bond over that year, and more than half of that came from the bond simply getting older.

Does a steep curve really pay what it promises, or do rising rates take it away, as a well-known theory of the yield curve says? On the Federal Reserve's Treasury curve from 1961 to 2025 it paid about what it promised on average, a little over 1% a year more than a one-year Treasury, and the steepest curves paid the most. That matters for every bond return assumption, because the promise can be read off the curve on the day a bond is bought. It came with risk, though: in the 1960s and 1970s rising rates took all of it away, and since 1987 the edge of steep curves has been much smaller.

## A Steep Curve Promises a Return Without a Forecast

Every return in this article is measured against a one-year Treasury, so it is the extra return of holding a longer bond. On a rising curve that stays as it is, a bond earns that extra in two ways. The first is the carry: its own yield is higher than the one-year yield. The second is the roll-down: a year later a five-year bond has become a four-year bond, and on a rising curve a four-year bond yields less, so its price is higher. Ralph Koijen, Tobias Moskowitz, Lasse Pedersen and Evert Vrugt call the two together the carry of a bond, the return it earns when nothing in the market changes.[^carry] I call it the promise of the curve here.

How large that promise is depends on the shape of the curve, and it can turn negative:

{% capture code_curve %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2010-01-01", end_date="2025-12-31", rounding=None)

# carry and roll-down over one year, per maturity, at every month end
carry_and_roll_down = fixedincome.get_carry_and_roll_down(
    countries="United States", period="monthly", horizon="1Y", maturities="2Y,3Y,5Y,7Y,10Y"
)

shapes = carry_and_roll_down["United States"].loc[["2010-12", "2023-06", "2025-12"]]
```
{% endcapture %}
{% include ft-chart.html id="rdn-curve" src="/assets/data/article-charts.json" label="Carry and roll-down over one year of US Treasuries of 2 to 10 years, December 2010, June 2023 and December 2025" code=code_curve mcp="Give the carry and roll-down over a one-year horizon of US Treasuries with maturities of 2, 3, 5, 7 and 10 years at the end of December 2010, June 2023 and December 2025." %}

In December 2010, two years after the Federal Reserve cut its rate to almost zero in the financial crisis, the curve was steep and the promise grew with the maturity of the bond. In June 2023, after the Fed had raised its rate above 5%, the curve was inverted, with short bonds yielding more than long ones, and every bond promised less than the one-year Treasury. **Carry and roll-down together are a return that can be read off the curve on the day of purchase, with no view on rates at all.**

The textbook objection says that this promise is never paid. If long yields are just the average of the short rates the market expects, which is called the expectations hypothesis, a steep curve means that rates are expected to rise. The rise in yields over the year should then wipe out the promise exactly, and a steep curve pays a bond holder nothing extra. Eugene Fama and Robert Bliss tested this in 1987 and found that the curve did help to forecast the return of Treasuries over the next year.[^fb]

## Over Six Decades the Bond Earned About What the Curve Promised

To test it over a longer history, I bought a five-year Treasury at the end of every month from June 1961, held it for a year and sold it as a four-year bond, and compared what it earned with what the curve had promised. The curve is the one the Federal Reserve Board fits to Treasury prices every day, which goes back to 1961.[^gsw] What a bond earned swung far more than what it was promised:

{% capture code_history %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1961-01-01", end_date="2025-12-31", rounding=None)

curve = fixedincome.get_federal_reserve_yield_curve(period="monthly")

# price of a zero-coupon bond of 1, 4 and 5 years, annually compounded
price_four = (1 + curve["4Y"]) ** -4
price_five = (1 + curve["5Y"]) ** -5

# buy a five-year bond, sell it a year later as a four-year bond, against a one-year bond
promised = price_four / price_five - (1 + curve["1Y"])
earned = price_four.shift(-12) / price_five - (1 + curve["1Y"])

history = (promised.to_frame("Promised").join(earned.to_frame("Earned"))).dropna()
average = history.mean()
```
{% endcapture %}
{% include ft-chart.html id="rdn-history" src="/assets/data/article-charts.json" label="What a five-year zero-coupon US Treasury promised and earned over a one-year Treasury in the year after purchase, June 1961 to December 2024" code=code_history mcp="Give the 1-year, 4-year and 5-year zero-coupon yields of the Federal Reserve Board's US Treasury yield curve at each month end from June 1961 to December 2025." %}

**On average the bond earned about what the curve promised, a little over 1% a year more than a one-year Treasury.** Single years were far off, though. In a typical year the gap between what was promised and what was earned was about three times the promise itself. A bond bought in the summer of 1980, months before the Fed under Paul Volcker pushed rates to new highs to fight inflation, was promised about 1% extra and lost 17% against the one-year Treasury.

Did a bigger promise also bring a bigger return? On average a bond kept about one point of return for every point the curve promised, and that link is too strong to be chance. The expectations hypothesis says it should keep nothing.

## The Steepest Curves Paid the Most

The average hides how unevenly the promise was paid. So I sorted the months of purchase by what the curve promised and put them into five groups of equal size, from the flattest or inverted curves to the steepest, and most of the extra return came from one of them:

{% capture code_fifths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1961-01-01", end_date="2025-12-31", rounding=None)


def promised_and_earned(curve, maturity):
    price = lambda years: (1 + curve[f"{years}Y"]) ** -years
    one_year = 1 + curve["1Y"]
    promised = price(maturity - 1) / price(maturity) - one_year
    earned = price(maturity - 1).shift(-12) / price(maturity) - one_year
    return pd.DataFrame({"Promised": promised, "Earned": earned}).dropna()


united_states = fixedincome.get_federal_reserve_yield_curve(period="monthly")
germany = fixedincome.get_zero_coupon_curve(countries="Germany", period="monthly")["Germany"]

fifths = {}
for name, curve, maturity in [
    ("Five-year bond", united_states, 5),
    ("Ten-year bond", united_states, 10),
    ("Germany", germany, 5),
]:
    returns = promised_and_earned(curve, maturity)
    group = pd.qcut(returns["Promised"], 5, labels=False)
    fifths[name] = returns.groupby(group).mean()
```
{% endcapture %}
{% include ft-chart.html id="rdn-fifths" src="/assets/data/article-charts.json" label="Average promised and earned return over a one-year government bond by fifth of months sorted by the promise, US five-year and ten-year Treasuries and German five-year bonds" code=code_fifths mcp="Give the 1-year, 4-year, 5-year, 9-year and 10-year zero-coupon yields of the Federal Reserve Board's US Treasury yield curve at each month end from June 1961 to December 2025, and the 1-year, 4-year and 5-year zero-coupon yields of Germany from August 1997 to December 2025." %}

**In the fifth of months with the steepest curves, the five-year bond was promised about 3% a year and earned almost 5%.** In the other four groups it earned little or nothing extra. Most of the steep months came after the Fed had cut rates in a recession, such as the early 1990s, the years after the dot-com bust and the years after 2008. Even in the steepest group about one bond in seven still lost money against the one-year Treasury, so a large promise is no protection.

The ten-year bond, from 1971, tells the same story with larger numbers. German government bonds from 1997 show the pattern as well, which makes it hard to call it a quirk of one market.

## For Twenty Years, Rising Rates Took the Promise Away

The close match over the whole period owes a lot to where it starts and ends. The five-year yield was about 3.8% in June 1961 and again in December 2025, so over the full span the rise and the fall in rates cancel out. Within it they did not, and the first two decades looked nothing like the four after them:

{% capture code_eras %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1961-01-01", end_date="2025-12-31", rounding=None)

curve = fixedincome.get_federal_reserve_yield_curve(period="monthly")

price_four = (1 + curve["4Y"]) ** -4
price_five = (1 + curve["5Y"]) ** -5
one_year = 1 + curve["1Y"]

parts = pd.DataFrame(
    {
        "Carry": curve["5Y"] - curve["1Y"],
        "Promised": price_four / price_five - one_year,
        "Earned": price_four.shift(-12) / price_five - one_year,
    }
).dropna()
parts["Roll-down"] = parts["Promised"] - parts["Carry"]
parts["Change in the curve"] = parts["Earned"] - parts["Promised"]
parts.index = parts.index.astype(str)

eras = {
    "1961 to 1980": parts.loc["1961":"1980-12"].mean(),
    "1981 to 2024": parts.loc["1981":"2024-12"].mean(),
    "1961 to 2024": parts.mean(),
}

# steeper and flatter half of the months, before and after Fama and Bliss (1987)
halves = {}
for name, period in [("1961 to 1986", parts.loc[:"1986-12"]), ("1987 to 2024", parts.loc["1987":])]:
    steep = period["Promised"] > period["Promised"].median()
    halves[name] = {"Steeper half": period[steep]["Earned"].mean(), "Flatter half": period[~steep]["Earned"].mean()}
```
{% endcapture %}
{% include ft-chart.html id="rdn-eras" src="/assets/data/article-charts.json" label="Promised and earned return of a five-year US Treasury held for a year, 1961 to 1980 and 1981 to 2024, and the return of steeper and flatter curves before and after 1987" code=code_eras mcp="Give the 1-year, 4-year and 5-year zero-coupon yields of the Federal Reserve Board's US Treasury yield curve at each month end from January 1961 to December 2025." %}

**From 1961 to 1980, as inflation pushed rates up, the five-year bond earned about 1.6% a year less than a one-year Treasury, although the curve had promised it a little more.** From 1981, when yields peaked, the long fall in rates added more than a point a year on top of the promise. A test that starts in the 1980s sees roll-down at its best.

The edge of steep curves has shrunk as well. Fama and Bliss published their test in 1987, and before that year the months with a steeper curve than usual earned about three points a year more than the months with a flatter one. After it the gap was about one point, and the link between promise and return was weak enough that it could simply be chance.

Roll-down is also often called the return for doing nothing, but a holder who really does nothing keeps the bond to maturity and earns exactly the yield it was bought at. Roll-down is collected by selling the bond after a year and buying a new one, as in this test. Next to that, the test cannot single out the roll-down itself: carry and roll-down are both large when the curve is steep, so the data cannot tell which of the two did the paying.

## What This Means for a Bond's Expected Return

The textbook view holds here: a longer bond earns more than a short one on average, as a reward for the risk of rates moving, and over sixty years that reward was about what the curve promised. Carry and roll-down are a fair first estimate of what a government bond will earn above cash over the next year, and a far better one than assuming that a steep curve only means rates are about to rise. Since 1987, though, the extra return on steep curves has been much smaller and could simply be chance.

It is an estimate for the average year, though, and a poor one for any single year. In many years the moves in the curve swamped the promise, and in the 1960s and 1970s rising rates took all of it away for twenty years. I would use the carry and roll-down as the starting point of a bond return assumption, next to a separate view on how much the curve could move. That keeps the risk in view, and the promise is not counted as earned before it is. The [term premium over six decades](/articles/bond-term-premium-history) shows how long the reward for lending long can take to arrive, and the [shape of the curve](/articles/read-the-yield-curve) what else it is read for.

[^carry]: [Ralph S.J. Koijen, Tobias J. Moskowitz, Lasse Heje Pedersen and Evert B. Vrugt, Carry, Journal of Financial Economics (2018)](https://doi.org/10.1016/j.jfineco.2017.11.002){:target="_blank"}
[^fb]: [Eugene F. Fama and Robert R. Bliss, The Information in Long-Maturity Forward Rates, American Economic Review (1987)](https://ideas.repec.org/a/aea/aecrev/v77y1987i4p680-92.html){:target="_blank"}
[^gsw]: [Refet S. Gürkaynak, Brian Sack and Jonathan H. Wright, The U.S. Treasury Yield Curve: 1961 to the Present, Journal of Monetary Economics (2007)](https://doi.org/10.1016/j.jmoneco.2007.06.029){:target="_blank"}

### Data and method

**Source:** the Federal Reserve Board's US Treasury zero-coupon yield curve (Gürkaynak, Sack and Wright), month ends from June 1961 to December 2025, with the ten-year point from August 1971. For Germany, the Deutsche Bundesbank's zero-coupon yields of German government securities, August 1997 to December 2025. For the carry and roll-down by maturity, the US Department of the Treasury's Daily Treasury Par Yield Curve Rates, bootstrapped to a zero-coupon curve.

**How the series are built:** the Federal Reserve Board fits a Svensson curve, the six-number extension of the [Nelson-Siegel curve](/articles/nelson-siegel-yield-curve), every day to the prices of off-the-run Treasury notes and bonds, leaving out bills and newly issued securities, and publishes continuously compounded zero-coupon yields, which are converted to annual compounding. The Bundesbank publishes its own fitted zero-coupon curve.

**What I did to it:** at every month end a zero-coupon bond of five years (or ten) is bought at its price on the curve and sold a year later at the price of a bond one year shorter on the curve of that day. Its return above the one-year zero-coupon yield at purchase is what it earned. What it was promised is the same return on the unchanged curve: the carry, the five-year yield minus the one-year yield, plus the roll-down, the rest. The change in the curve is earned minus promised. The last purchase is December 2024, sold in December 2025. The fifths and halves are cut on each period as a whole. A regression of earned on promised for the five-year bond gives a slope of 1.23 with a Newey-West t-value of 3.3 (12 lags); from 1987 it gives 0.81 (t 2.2) on monthly purchases and 0.64 (t 1.2) on December purchases only.

**Limits:** zero-coupon bonds on a fitted curve are an idealisation: real Treasuries pay coupons, trade at a bid-ask spread and differ slightly from the curve, so a portfolio would earn a little less than shown. The purchases overlap by 11 months, so the 763 months of the five-year test hold only about 64 independent years. Carry and roll-down rise and fall together, so the data cannot say which of the two carried the return. The groups are cut with hindsight: nobody knew at the time which fifth a month would fall in.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which retrieves the [Federal Reserve's yield curve](/projects/financetoolkit/docs/fixedincome/federal-reserve-yield-curve), bootstraps the [zero-coupon curve](/projects/financetoolkit/docs/fixedincome/zero-coupon-curve) and calculates the [carry and roll-down](/projects/financetoolkit/docs/fixedincome/carry-and-roll-down). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Eugene F. Fama and Robert R. Bliss, [The Information in Long-Maturity Forward Rates](https://ideas.repec.org/a/aea/aecrev/v77y1987i4p680-92.html){:target="_blank"} (American Economic Review, 1987). John Y. Campbell and Robert J. Shiller, [Yield Spreads and Interest Rate Movements: A Bird's Eye View](https://doi.org/10.2307/2298008){:target="_blank"} (Review of Economic Studies, 1991). Ralph S.J. Koijen, Tobias J. Moskowitz, Lasse Heje Pedersen and Evert B. Vrugt, [Carry](https://doi.org/10.1016/j.jfineco.2017.11.002){:target="_blank"} (Journal of Financial Economics, 2018).

{% include ft-charts-script.html %}

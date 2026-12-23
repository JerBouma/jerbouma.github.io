---
title: "Bond Convexity: What It Adds to Long Bonds and What It Costs"
seo_title: "Bond Convexity Tested on 40 Years of US Treasury Data"
date: 2033-10-04 15:00:00 +0200
last_modified_at: 2033-10-04
permalink: /articles/bond-convexity
excerpt: "A long US Treasury gained more when yields fell than it lost when they rose by the same amount. That extra is called convexity. Investors paid for it with a lower yield, and a mix of bonds built to hold more of it earned a little less than a plain 10-year bond."
description: "Bond convexity tested on US Treasuries from 1985 to 2025: long bonds gained more than they lost on equal moves, and a lower yield took that gain back."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Duration says how much a bond's price moves when yields change. Convexity is the part it leaves out, and textbooks call it valuable. I checked how much it added for long Treasuries, and what investors paid for it."
key_points:
  - "In months with a large move in yields, a 30-year Treasury gained more than its duration, the usual measure of rate risk, predicted when yields fell, and lost less when they rose. This is called convexity."
  - "The extra gain came mostly in years when yields swung a lot, and investors paid for it by accepting a lower yield on long bonds."
  - "A mix of a short and a long bond, built to hold more convexity, earned a little less than a single 10-year bond over 40 years. That gap could be chance, and in most years the shape of the yield curve mattered more."
cover:
  image: /assets/images/articles/bond-convexity/cover.jpg
  alt: "Japanese woodblock print of a courtly archery contest: an archer in a green robe draws a long bow towards a distant target while others kneel and watch under striped curtains."
  credit: "Torii Kiyonaga, First Archery of the New Year (Yumi hajime), woodblock print, 1787, public domain (Museum of Fine Arts, Boston, Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Yumi-Hajime-Kyudo-by-Torii-Kiyonaga-1787.png"
  position: "50% 40%"
  creator: "Torii Kiyonaga"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In November 2008, the month the Federal Reserve said it would start buying mortgage bonds, the yield on a 30-year zero-coupon US Treasury, a bond that pays all of its money at the end, fell by about 0.7 percentage points and the bond gained 23%. Two months later the yield rose by more than that, and the bond lost less: 22%.

Do long bonds really gain more from a fall in yields than they lose from a rise of the same size? On 40 years of US Treasury data they did, by about as much as the theory says. This extra is what convexity gives, and it wasn't free. Bonds with more of it paid a lower yield, and a mix of bonds built to hold more of it earned a little less than a plain 10-year bond. That matters to anyone who measures bond risk with duration alone, or who holds a short and a long bond instead of one medium-term bond to get more convexity. I use the zero-coupon Treasury curve of the Federal Reserve Board, month by month from December 1985 to December 2025.

The asymmetry holds only for moves of equal size. It doesn't make a long bond safer than a short one: a 30-year bond still moves far more than a 10-year bond in both directions, as [the losses of 2022](/articles/bond-duration-losses-2022) showed.

## A Bond Gains More From a Fall in Yields Than It Loses From a Rise

Duration is the measure most investors use for interest rate risk: the percentage a bond's price changes when its yield moves by one percentage point. Duration treats the link between price and yield as a straight line, while in reality it is a curve. Convexity measures how strongly that curve bends.

The British actuary Frank Redington showed in 1952 why this matters. A life insurer whose assets (what it owns) and liabilities (what it owes) have the same duration is protected against a small change in interest rates. If the value of its assets also curves more strongly than that of its liabilities, "any change in the force of interest will result in a profit to the fund", up or down. He added that his own examples showed "the point is not of great importance".[^redington]

For a 30-year bond at a yield of 5%, the straight line and the curve part ways once yields move by more than about half a point:

{% capture code_curve %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.fixedincome.bonds import bond_model

moves = np.arange(-3, 3.01, 0.25)
bonds = {}
for name, coupon in (("Zero-coupon bond", 0.0), ("Bond with a 5% coupon", 0.05)):
    # a 30-year bond at a yield of 5%, compounded twice a year
    base = bond_model.get_bond_price(100, coupon, 30, 0.05, 2)
    modified = bond_model.get_modified_duration(100, coupon, 30, 0.05, 2)
    bonds[name] = pd.DataFrame(
        {
            "Price change": [bond_model.get_bond_price(100, coupon, 30, 0.05 + m / 100, 2) / base - 1 for m in moves],
            "Duration estimate": [-modified * m / 100 for m in moves],
        },
        index=moves,
    )
    print(name, modified, bond_model.get_convexity(100, coupon, 30, 0.05, 2))
```
{% endcapture %}
{% include ft-chart.html id="cvx-curve" src="/assets/data/article-charts.json" label="Price change of a 30-year US Treasury bond for a change in its yield" code=code_curve mcp="What are the price, modified duration and convexity of a 30-year zero-coupon bond and of a 30-year bond with a 5 percent coupon, both at a yield to maturity of 5 percent?" %}

**A fall of one point raises the price of the 30-year zero-coupon bond by about a third, and a rise of one point cuts it by only a quarter.** Duration alone says 29% both ways, and the bigger the move, the further it is off.

A zero-coupon bond pays everything at the end, so it has the most convexity for its maturity. A 30-year bond with a 5% coupon, meaning it pays 5% interest every year, returns part of its money earlier and has well under half the convexity of the zero-coupon bond. For most bond portfolios the effect is smaller than this chart suggests.

## In Months of Large Moves the Bond Beat Duration Both Ways

The calculation above moves the yield in a single step, while in the market yields move every day. Month by month since 1985, an actual 30-year zero-coupon Treasury bent the same way:

{% capture code_months %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1985-11-01", end_date="2025-12-31")

# the zero-coupon curve of the Federal Reserve Board at the end of every month, annually compounded
curve = fixedincome.get_federal_reserve_yield_curve(period="monthly", rounding=8).astype(float)
curve.index = curve.index.astype(str)


def y_at(row, years):
    known = row.dropna()
    return np.interp(years, [int(name[:-1]) for name in known.index], known.to_numpy())


rows = {}
for a, b in zip(curve.index[:-1], curve.index[1:]):
    # buy the 30-year zero-coupon bond at the end of a month and sell it a month later
    y0 = curve.loc[a, "30Y"]
    change = curve.loc[b, "30Y"] - y0
    rows[b] = {
        "Change in yield": change,
        "Return": (1 + y0) ** 30 / (1 + y_at(curve.loc[b], 30 - 1 / 12)) ** (30 - 1 / 12) - 1,
        "Price change from the move": ((1 + y0) / (1 + y0 + change)) ** 30 - 1,
        "Duration estimate": -30 / (1 + y0) * change,
    }
months = pd.DataFrame(rows).T

big = months[months["Change in yield"].abs() >= 0.005]
print(big.groupby(np.sign(big["Change in yield"])).mean())
```
{% endcapture %}
{% include ft-chart.html id="cvx-months" src="/assets/data/article-charts.json" label="Monthly return of a 30-year zero-coupon US Treasury against the change in its yield" code=code_months mcp="What was the 30-year zero-coupon yield on the Federal Reserve Board's Treasury curve at the end of every month from September 2008 to February 2009?" %}

**In the months in which the yield fell by half a point or more, the bond gained about 3 points more than duration predicted, and in the months with a rise of that size it lost about 2 points less.**

In an ordinary month the effect is too small to notice. Duration alone explains more than 99% of this bond's monthly price changes, which is why it works so well as the first number in a risk report. Convexity only shows up in the months that matter most to a bondholder, the ones with large moves.

## Convexity Paid Most in the Years Yields Swung

The gain from convexity grows much faster than the move in yields: a move twice as large gives about four times the gain. So a calm year adds almost nothing and a wild one a lot, and the gain came in bursts:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1985-11-01", end_date="2025-12-31")

curve = fixedincome.get_federal_reserve_yield_curve(period="monthly", rounding=8).astype(float)
curve.index = curve.index.astype(str)

gains = {}
for years in (30, 10):
    level = curve[f"{years}Y"]
    change = level.diff()
    # half the convexity of a zero-coupon bond times the squared change in its yield, every month
    convexity = years * (years + 1) / (1 + level.shift(1)) ** 2
    monthly = 0.5 * convexity * change**2
    gains[f"{years}-year"] = monthly.groupby(monthly.index.str[:4]).sum()
gains = pd.DataFrame(gains).loc["1986":]
print(gains.median())
```
{% endcapture %}
{% include ft-chart.html id="cvx-years" src="/assets/data/article-charts.json" label="Gain from convexity per year for zero-coupon US Treasuries" code=code_years mcp="What was the 10-year and 30-year zero-coupon yield on the Federal Reserve Board's Treasury curve at the end of every year from 2005 to 2025?" %}

**In a typical year convexity added about 3% to the 30-year zero-coupon bond, and far less to the 10-year one.** In 2008, when the financial crisis sent yields up and down by large amounts, it added about 7%. In 2017, one of the calmest years for long yields, it added almost nothing.

That makes convexity a bet on how much yields will move, in either direction. The bondholder doesn't know the size of the reward in advance, and a decade of calm markets pays very little of it.

## The Bond Market Sets Long Yields Lower to Pay for It

If a bond with more convexity earns more whenever yields move, investors should be willing to pay more for it, which means accepting a lower yield. The economists of the Federal Reserve Board who fit the curve used here put it this way: "the convexity effect tends to push down yields, as investors recognize the boost to expected return from the convexity term and hence are willing to pay more for a given bond."[^gsw]

The forward rate shows it most clearly. It is the one-year interest rate that the yield curve fixes for a year in the future. On average over these 40 years it was higher the further ahead it was, up to about 14 years, and lower after that:

{% capture code_forward %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1985-12-01", end_date="2025-12-31")

curve = fixedincome.get_federal_reserve_yield_curve(period="monthly", rounding=8).astype(float)

# the one-year rate fixed for the year n - 1 to n ahead, every month, then averaged
forwards = pd.DataFrame({n: (1 + curve[f"{n}Y"]) ** n / (1 + curve[f"{n - 1}Y"]) ** (n - 1) - 1 for n in range(2, 31)})
average = pd.DataFrame({"Zero-coupon yield": curve.mean().to_numpy()[1:], "Forward rate": forwards.mean().to_numpy()}, index=range(2, 31))
```
{% endcapture %}
{% include ft-chart.html id="cvx-forward" src="/assets/data/article-charts.json" label="Average zero-coupon yields and one-year forward rates of US Treasuries by maturity" code=code_forward mcp="What were the 10-year, 14-year, 20-year and 30-year zero-coupon yields on the Federal Reserve Board's Treasury curve at the end of every year from 2015 to 2025?" %}

**On average the forward rate for the 30th year was almost a point lower than the one for the 14th year.** It is hard to see why investors would expect, month after month for 40 years, that interest rates will fall from about 15 years ahead. The Board's economists see convexity as the most likely reason for this bend.

This doesn't prove the market priced convexity exactly right. The forward rate also holds a [term premium](/articles/bond-term-premium-history), the extra return investors ask for holding long bonds, and the curve alone can't separate the two.

## A Barbell Built for Convexity Earned Less

The test that comes closest to a portfolio decision is to compare a barbell with a bullet. A bullet is a single medium-term bond. A barbell holds a short and a long bond instead, in a mix that moves as much as the bullet when all yields move together, but with far more convexity. Here a mix of 2-year and 30-year zero-coupon bonds has the same duration as a 10-year one and about two and a half times its convexity:

{% capture code_barbell %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1971-01-01", end_date="2025-12-31")

curve = fixedincome.get_federal_reserve_yield_curve(period="monthly", rounding=8).astype(float)
curve.index = curve.index.astype(str)


def y_at(row, years):
    known = row.dropna()
    return np.interp(years, [int(name[:-1]) for name in known.index], known.to_numpy())


def price(y, years):
    return (1 + y) ** -years


def barbell(short, long, mid, start):
    # a barbell with the duration of the bullet, split into yield, roll-down, convexity and curve shape
    weight = (long - mid) / (long - short)
    months = [m for m in curve.index if m >= start]
    rows = {}
    for a, b in zip(months[:-1], months[1:]):
        before, after = curve.loc[a], curve.loc[b]
        shift = y_at(after, mid) - y_at(before, mid)

        def leg(years):
            y0, left = y_at(before, years), years - 1 / 12
            same = price(y_at(before, left), left) / price(y0, years) - 1
            parallel = price(y_at(before, left) + shift, left) / price(y0, years) - 1
            actual = price(y_at(after, left), left) / price(y0, years) - 1
            income = (1 + y0) ** (1 / 12) - 1
            return np.array([same, parallel, actual, income])

        bar, bul = weight * leg(short) + (1 - weight) * leg(long), leg(mid)
        rows[b] = {
            "Barbell": bar[2],
            "Bullet": bul[2],
            "Yield": bar[3] - bul[3],
            "Roll-down": (bar[0] - bar[3]) - (bul[0] - bul[3]),
            "Convexity": (bar[1] - bar[0]) - (bul[1] - bul[0]),
            "Curve shape": (bar[2] - bar[1]) - (bul[2] - bul[1]),
        }
    return pd.DataFrame(rows).T


main = barbell(2, 30, 10, "1985-11")
growth = (1 + main[["Barbell", "Bullet"]]).cumprod()
per_year = main.drop(columns=["Barbell", "Bullet"]).mean() * 12

# the same test from 1990, and with other bonds over other periods
checks = {
    "2 and 30 against 10, from 1990": barbell(2, 30, 10, "1990-01"),
    "1 and 10 against 5, from 1971": barbell(1, 10, 5, "1971-08"),
    "2 and 20 against 7, from 1981": barbell(2, 20, 7, "1981-07"),
}
for name, test in checks.items():
    years = len(test) / 12
    print(name, (1 + test["Barbell"]).prod() ** (1 / years) - (1 + test["Bullet"]).prod() ** (1 / years))
```
{% endcapture %}
{% include ft-chart.html id="cvx-barbell" src="/assets/data/article-charts.json" label="Barbell of 2-year and 30-year zero-coupon US Treasuries against a 10-year bullet with the same duration" code=code_barbell mcp="What were the 2-year, 10-year and 30-year zero-coupon yields on the Federal Reserve Board's Treasury curve at the end of every year from 2015 to 2025?" %}

**From 1985 to 2025 the barbell earned about 0.8 points a year less than the bullet, so $1 grew to about $13 in the barbell and $17 in the bullet.**

Convexity added about 0.7 points a year to the barbell compared with the bullet, as the theory says, and its lower yield took about the same back. Where the barbell fell behind was roll-down, the gain a bond makes as it ages and its yield slides down a rising curve. The bullet sits at 10 years, where the curve still rises, while most of the barbell's risk sits in the 30-year bond, where the curve is flat.

The gap is too small to rule out chance, so I wouldn't read it as a rule that bullets beat barbells. What the data does show is that convexity had a price. The barbell was also a little calmer than the bullet, so part of its lower return is simply because it was less exposed to four decades of falling yields.

## Where It Misleads: The Shape of the Curve Moves More Than Convexity Pays

Comparing a barbell with a bullet of the same duration assumes that short and long yields move together. They rarely do, and in most years a change in the shape of the curve moved the barbell against the bullet by more than convexity did. 2009 shows how large that effect can be: as the economy came out of recession, long yields rose much more than short ones, and the barbell fell about 10 points behind the bullet, while convexity had added only about 1 point.

The first years of the data are a second trap. The 30-year yield on the Fed's curve only starts at the end of 1985, and some of its early moves look more like a quirk of how the curve is fitted than like the market. Leaving out the years before 1990 makes the gain from convexity a little smaller and the barbell's shortfall larger, so the conclusion stays the same.

The conclusion doesn't depend on the choice of bonds either. Barbells of other maturities, with data back to 1971, also earned a little less than their bullet, and in each the yield given up was about as large as the gain from convexity.

## What This Means for a Bond Portfolio

Convexity is real, and a risk model should use it. For a long bond, duration alone overstates the loss from a large rise in yields and understates the gain from a large fall, so a stress test of two percentage points needs the full price calculation, not duration times two.

The bond market does charge for it. A bond with more convexity pays a lower yield, and over these 40 years that lower yield took away about what convexity gave back. Choosing a barbell for its convexity is a bet that yields will move more than the market expects, and the yield given up is the price of that bet.

The comparison I would make is between the yield given up and the gain from convexity one can expect, given how much yields are likely to move, taking each bond's roll-down into account. Next to that, the risk that decided most single years here was the shape of the curve, which convexity says nothing about. That needs a measure of its own, such as key rate durations, which show how sensitive a portfolio is to each part of the curve.

[^redington]: [Frank Redington, Review of the Principles of Life-Office Valuations, Journal of the Institute of Actuaries 78 (1952), page 290](https://www.actuaries.org.uk/system/files/documents/pdf/0286-0340.pdf){:target="_blank"}
[^gsw]: [Refet Gürkaynak, Brian Sack and Jonathan Wright, The U.S. Treasury Yield Curve: 1961 to the Present, Federal Reserve Board, Finance and Economics Discussion Series 2006-28, section 2.4](https://www.federalreserve.gov/pubs/feds/2006/200628/200628pap.pdf){:target="_blank"}

### Data and method

**Source.** The zero-coupon US Treasury yield curve of the Federal Reserve Board, fitted with the method of Gürkaynak, Sack and Wright, at the end of every month. The 10-year point starts in August 1971 and the 30-year point in November 1985, so the tests with the 30-year bond run from December 1985 to December 2025 (481 months). Data to 31 December 2025.

**How the series is built.** The Board fits a smooth curve every day to off-the-run Treasury notes and bonds and publishes continuously compounded zero-coupon yields for maturities of 1 to 30 years. They are used here compounded once a year. The bond in the first chart is priced with yields compounded twice a year, the market convention.

**What I did to it.** Every month a zero-coupon bond is bought at the yield of its maturity and sold a month later at the yield for one month less, interpolated between whole years. Below one year the 1-year yield is used. The convexity gain is half the convexity times the squared change in the bond's own yield, summed per calendar year. The barbell holds 71% in the 2-year and 29% in the 30-year bond, which matches the 10-year bullet's duration at the start of each month. Its return against the bullet is split into a month of each bond's own yield, the roll-down that an unchanged curve adds to that, what a parallel move of the 10-year yield adds (convexity) and the rest (curve shape). The average monthly gap has a t-value of -1.1 over the full period and -1.7 from 1990, so neither is significant. In 34 of the 40 years the change in the shape of the curve moved the barbell against the bullet by more than convexity did.

**Limits.** No trading costs, and zero-coupon bonds on a fitted curve rather than bonds that could be bought. The early years of the 30-year point are partly fitting noise: in December 1987 and January 1988 it fell more than twice as much as the 20-year point. Starting in 1990 instead, the 30-year bond's average convexity gain falls to about 2.8% a year from about 3.6%, and the barbell's shortfall grows to about 1.2 points a year. Other barbells give the same picture: 1-year and 10-year bonds against a 5-year bullet, from 1971, earned about 0.4 points a year less, and 2-year and 20-year bonds against a 7-year bullet, from 1981, about 0.7 points less. The barbell was less volatile than the bullet, so the gap is not a pure price of convexity, and the forward rates hold a term premium next to the convexity effect.

**Reproduce it.** The charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Federal Reserve Board's curve and calculates the [duration and convexity](/projects/financetoolkit/docs/fixedincome) of bonds. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading.** Frank Redington, [Review of the Principles of Life-Office Valuations](https://www.actuaries.org.uk/system/files/documents/pdf/0286-0340.pdf){:target="_blank"} (Journal of the Institute of Actuaries, 1952), where immunization and the second-order condition are set out. Refet Gürkaynak, Brian Sack and Jonathan Wright, [The U.S. Treasury Yield Curve: 1961 to the Present](https://www.federalreserve.gov/pubs/feds/2006/200628/200628pap.pdf){:target="_blank"} (Federal Reserve Board, 2006), on how the curve is fitted and how convexity bends its long end. Frederick Macaulay, [Some Theoretical Problems Suggested by the Movements of Interest Rates, Bond Yields and Stock Prices in the United States since 1856](https://www.nber.org/chapters/c6342.pdf){:target="_blank"} (National Bureau of Economic Research, 1938), where duration is defined.

{% include ft-charts-script.html %}

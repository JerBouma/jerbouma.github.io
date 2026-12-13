---
title: "Bond Duration: Why 2022 Cost 15% and 1980 Only 2%"
seo_title: "Bond Duration and 2022: The Worst Year for Bonds Since 1872"
date: 2027-09-09 15:00:00 +0200
last_modified_at: 2027-09-09
permalink: /articles/bond-duration-losses-2022
excerpt: "A 10-year US government bond lost 14.9% in 2022, the worst of 154 calendar years. The yield rose more in 1980 and the bond lost only 2.1%. The yield at the start of the year explains the difference."
description: "Bond duration and the losses of 2022: a 10-year US bond lost 14.9%, the worst year since 1872. In 1980 yields rose more and the loss was 2.1%, as bonds paid 10.4%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "The yield on a bond decides how much income it pays and also how hard its price falls when yields go up. At the end of 2021 both worked against the holders of long bonds."
key_points:
  - "A 10-year US government bond lost 14.9% in 2022 with its coupons included, the worst of the 154 calendar years since 1872. The second worst, 2013, cost 7.6%."
  - "In 1980 the yield rose by 2.45 percentage points, more than the 2.15 of 2022, and the bond lost 2.1%. It had started the year with a yield of 10.4% instead of 1.5%."
  - "The longer a bond is kept, the less its price matters: a 10-year Treasury sold after one year missed its yield at purchase by 5.9 points a year on average, and after nine years by 0.3 points."
cover:
  image: /assets/images/articles/bond-duration-losses-2022/cover.jpg
  alt: "Engraving of a bearded man on a rock pushing down on the end of a long wooden beam, which lifts a globe as large as himself out of the clouds."
  credit: "Archimedes moves the earth with a lever, engraving from the Mechanics' Magazine, London, 1824, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Archimedes_lever.png"
  position: "50% 8%"
  creator: "Unknown author"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2022 a 10-year US government bond lost 14.9% with its coupons included, more than in any other calendar year since 1872. The Treasury bond that is repaid in 2051 fell 36% in price. The American government hadn't missed a payment, and nothing in its promise had changed.

Why did 2022 cost bondholders so much? Yields went up a lot, but they had gone up more in 1980, when the 10-year bond lost only 2.1%. The difference lies in the yield at the start of the year. A low yield pays little income and makes the price more sensitive, and the number for that sensitivity is called duration.

Government bonds are known as the safe part of a portfolio, and for the promise to pay that is right. Duration is about the other risk, that the price moves on the way to repayment. I test it on Robert Shiller's US data from 1871 to 2025, on seven Treasuries in 2022, and on the government bonds of twelve countries. Whether bonds protect a portfolio when shares fall is a different question, with [its own answer per period](/articles/stock-bond-correlation).

## 2022 Was the Worst of 154 Years

The return of a bond over a year is its coupon plus the change in its price. For a 10-year bond that is bought every December at the yield of that month and sold a year later:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's long interest rate and consumer prices, every December
shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
shiller.index = shiller.index.astype(str)
december = shiller[shiller.index.str.endswith("-12")]
december.index = december.index.str[:4]
level = december["Long Interest Rate"]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


years = pd.DataFrame({"Start": level.shift(1), "End": level}).dropna()
years["Rise"] = years["End"] - years["Start"]
years["Return"] = [one_year(a, b) for a, b in zip(years["Start"], years["End"])]

# the same return after inflation
inflation = december["Consumer Price Index"].pct_change()
years["After inflation"] = (1 + years["Return"]) / (1 + inflation.loc[years.index]) - 1
worst = years.nsmallest(5, "Return")

# US shares with dividends, to compare the size of the losses
monthly = (shiller["Price"] + shiller["Dividend"] / 12) / shiller["Price"].shift(1)
shares = (monthly.groupby(monthly.index.str[:4]).prod() - 1).loc["1872":]
shares_worse = (shares < years["Return"]["2022"]).sum()
```
{% endcapture %}
{% include ft-chart.html id="dur-years" src="/assets/data/article-charts.json" label="Return per calendar year on a 10-year US government bond, 1872 to 2025" code=code_years mcp="Using Robert Shiller's US stock market data, what was the long interest rate and the consumer price index in December of every year from 1960 to 2025, and in which calendar year did the rate rise the most?" %}

**The loss of 14.9% in 2022 was about twice the second worst, which was 7.6% in 2013.** Losing years aren't common, with 17 out of 154, and the average year returned 4.6%. After inflation, in the second tab, 2022 is also the worst with a loss of 20.1%. The years that come closest there are 1946 and 1917, when prices rose quickly after and during a world war.

Shares remain the riskier of the two. In the same data the US stock market lost more than 14.9% in twelve calendar years, and in 1931 it lost 42%. So the bond had a year in 2022 that shares have about once in thirteen.

## Duration Explains Most of the Loss

Frederick Macaulay wanted to compare the length of bonds with different coupons. The date of the last payment wasn't enough for that, as a high coupon returns a lot of the money early. "'Duration' is a reality of which 'maturity' is only one factor", he wrote [in 1938](https://www.nber.org/chapters/c6342.pdf){:target="_blank"}, and he proposed the average time until the payments arrive, each weighted by its present value.

A small correction to that average, for the yield itself, gives the modified duration. It says how many percent the price falls when the yield rises by one percentage point. Seven real Treasuries in 2022, with the estimate next to what happened:

{% capture code_bonds %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

fixedincome = FixedIncome(start_date="2021-01-01", end_date="2025-12-31")

# one Treasury per maturity: the estimate from duration and convexity, and the realised change in price
bonds = fixedincome.get_taylor_price_change(date="2022-12-30", from_date="2021-12-31", rounding=8)

# the modified duration at the start, and the estimate that uses it alone
duration = fixedincome.get_duration(date="2021-12-31", bonds=list(bonds.index), rounding=8)
bonds["Duration"] = duration["Modified Duration"].astype(float)
bonds["Duration alone"] = -bonds["Duration"] * bonds["Yield Change"].astype(float)

changes = bonds.sort_values("Maturity")[["Maturity", "Duration", "Duration alone", "Price Change", "Realised Price Change"]]

# half the money in 2-year notes and half in 30-year bonds, against one bond with the same duration
curve = fixedincome.get_treasury_rates(rounding=8).astype(float)
curve.index = curve.index.astype(str)
columns = {2: "2 Year", 3: "3 Year", 5: "5 Year", 7: "7 Year", 10: "10 Year", 20: "20 Year", 30: "30 Year"}
before, after = (curve.loc[day, list(columns.values())] for day in ("2021-12-31", "2022-12-30"))


def one_year(years):
    # a bond bought at par and sold a year later with the maturity a year shorter, at the new yield of its old maturity
    start, end = np.interp(years, list(columns), before), np.interp(years, list(columns), after)
    coupon = 100 * start / 2
    total = (bond_model.get_bond_price(100, start, years - 1, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1
    return total, bond_model.get_modified_duration(100, start, years, start, 2)


(short, short_duration), (long, long_duration) = one_year(2), one_year(30)
both, both_duration = (short + long) / 2, (short_duration + long_duration) / 2

# the maturity, in half years, whose duration is closest to that of the two together
single = min((one_year(half / 2) for half in range(4, 61)), key=lambda bond: abs(bond[1] - both_duration))
```
{% endcapture %}
{% include ft-chart.html id="dur-bonds" src="/assets/data/article-charts.json" label="Estimated and realised price changes of seven US Treasuries in 2022" code=code_bonds mcp="For the benchmark US Treasuries, what price change did duration and convexity estimate between 31 December 2021 and 30 December 2022, and what was the realised price change of each bond?" %}

**The longer the duration, the larger the loss, from 3.9% for the note that is repaid in 2023 to 36% for the bond of 2051.** The yield of that note even rose about twice as much as the yield of the bond.

Duration alone gives too high a number for the long bonds, with 48% for the bond of 2051. As the price falls, the bond also becomes less sensitive, and the second estimate adds this effect, which is called convexity. It comes out at 34%, close to what happened.

## Yields Rose More in 1980

If the rise in the yield were all that counted, 1980 would hold the record. These are the six years with the largest rises, with the return split into the yield at the start and the change in price:

{% capture code_rises %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's long interest rate and consumer prices, every December
shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
shiller.index = shiller.index.astype(str)
december = shiller[shiller.index.str.endswith("-12")]
december.index = december.index.str[:4]
level = december["Long Interest Rate"]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


years = pd.DataFrame({"Start": level.shift(1), "End": level}).dropna()
years["Rise"] = years["End"] - years["Start"]
years["Return"] = [one_year(a, b) for a, b in zip(years["Start"], years["End"])]
years["Income"] = years["Start"]
years["Change in price"] = years["Return"] - years["Income"]
years["Duration"] = [bond_model.get_modified_duration(100, v, 10, v, 2) for v in years["Start"]]

# the six years with the largest rise in the yield
rises = years.nlargest(6, "Rise").sort_index()

# the rule of thumb for every year: the yield minus duration times the rise
rule = years["Start"] - years["Duration"] * years["Rise"]
fit = rule.corr(years["Return"]) ** 2

# the rise of one year from the starting yield of the other
swapped = {
    "Rise of 2022 from the yield of 1979": one_year(level["1979"], level["1979"] + years["Rise"]["2022"]),
    "Rise of 1980 from the yield of 2021": one_year(level["2021"], level["2021"] + years["Rise"]["1980"]),
}
```
{% endcapture %}
{% include ft-chart.html id="dur-rises" src="/assets/data/article-charts.json" label="Income and price change of a 10-year US government bond in the six years with the largest rise in yields" code=code_rises mcp="What is the modified duration and the convexity of a 10-year bond priced at par with a yield of 10.39 percent, and of one with a yield of 1.47 percent, both with two coupons a year?" %}

**The yield rose by 2.45 points in 1980 and by 2.15 points in 2022, and yet the loss was 2.1% in the first and 14.9% in the second.**

Of those 12.8 points of difference, 8.9 come from income, since a buyer of December 1979 received a yield of 10.4% and a buyer of December 2021 hardly anything. The other 3.9 points come from the price. A bond with a low yield has a longer duration, because more of its value sits in the last payment.

I also swapped the two years. With the rise of 2022 from the yield of 1979, the bond would have lost 0.7%. With the rise of 1980 from the yield of 2021 the loss would have been 16.9%. Between these two years the starting yield moves the result far more than the size of the rise.

Something similar happened in 1994, the third largest rise on the chart. That year is known as [a crash in the bond market](/articles/bond-market-crash-1994), and a yield of 5.8% at the start still covered almost half of the fall in price.

## A Rise of 0.16 Points Was Enough

Divide the yield by the duration and you have the rise that takes away a year of income. It is a simple way to see how much room a bondholder has before the year ends with a loss:

{% capture code_room %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's long interest rate and consumer prices, every December
shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
shiller.index = shiller.index.astype(str)
december = shiller[shiller.index.str.endswith("-12")]
december.index = december.index.str[:4]
level = december["Long Interest Rate"]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


room = pd.DataFrame({"Duration": [bond_model.get_modified_duration(100, v, 10, v, 2) for v in level]}, index=level.index)

# the rise in the yield, in percentage points, that takes away a year of income
room["Rise"] = 100 * level / room["Duration"]
middle = room["Rise"].median()

# a rise as large as that of 2022, counted from the yield of December 2025
repeat = one_year(level["2025"], level["2025"] + level["2022"] - level["2021"])
```
{% endcapture %}
{% include ft-chart.html id="dur-room" src="/assets/data/article-charts.json" label="Rise in the yield that takes away a year of income on a 10-year US government bond, and its modified duration, 1871 to 2025" code=code_room mcp="Using Robert Shiller's US stock market data, what was the long interest rate in December 1940, 1981, 2020, 2021 and 2025, and what is the modified duration of a 10-year par bond at each of those yields?" %}

**In December 2021 a rise of 0.16 percentage points was enough to bring the return of the next year to about zero.** In December 1981 it took 2.56 points. The middle of all years is 0.47, and 2020 was the lowest of all with 0.10.

Both parts of the division moved in the wrong direction when yields went down for four decades. The income fell from 13.7% to 1.5%, and the duration went from 5.4 to 9.3. An investor who bought the same 10-year bond every year ended up with more interest rate risk and less pay for it, without having changed anything.

This doesn't say that a loss was coming. The room was also small in 1940, at 0.22 points, and the bond had only one losing year in the next ten.

## The Same Rise Gave 2% in South Africa and Cost 10% in Canada

One country with one extreme year is thin evidence. The OECD has yields for twelve countries with at least fifty years of returns by 2022, and for each of them the loss of that year next to its worst other year:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

fixedincome = FixedIncome(start_date="1950-01-01", end_date="2025-12-31")

# 10-year government bond yields of the OECD, every December
yields = fixedincome.get_government_bond_yield(period="monthly", rounding=8).astype(float)
yields.index = yields.index.astype(str)
yields = yields[yields.index.str.endswith("-12")].drop(columns=["Euro Area", "EA20"], errors="ignore")
yields.index = yields.index.str[:4]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


rows = {}
for country in yields:
    start, end = yields[country].shift(1), yields[country]
    known = start.notna() & end.notna()
    returns = pd.Series({year: one_year(start[year], end[year]) for year in yields.index[known]})
    # only countries with at least fifty yearly returns by 2022
    if "2022" in returns.index and len(returns.loc[:"2022"]) >= 50:
        other = returns.drop("2022")
        rows[country] = {"2022": returns["2022"], "Worst other year": other.min(), "Which year": other.idxmin(),
                         "Yield at the start": start["2022"], "Rise": end["2022"] - start["2022"]}

countries = pd.DataFrame(rows).T.sort_values("2022")
```
{% endcapture %}
{% include ft-chart.html id="dur-countries" src="/assets/data/article-charts.json" label="Loss on 10-year government bonds in 2022 and in the worst other year in twelve countries" code=code_countries mcp="What were the OECD long-term interest rates of Canada, South Africa, Germany, the United Kingdom and the United States in December 2021 and December 2022, and by how much did each rise?" %}

**For ten of the twelve 2022 was the worst year.** The exceptions are New Zealand, where 1984 was worse, and South Africa, where the bond made money.

South Africa and Canada are close to an experiment. The yield rose by 1.5 points in both. Canada started from 1.5% and its bond lost 10.3%, while South Africa started from 9.9% and returned 2.0%.

The largest losses were in the euro area, where several yields were around zero at the start. The twelve don't count as twelve separate tests, since inflation and central banks moved in the same direction almost everywhere in 2022. What they do show is that the starting yield also separates one country from another.

## Time Repairs Most of the Damage

A rise in yields hurts the price on the day and helps afterwards, because each coupon is reinvested at a higher yield. In 1952 the British actuary Frank Redington [used this to protect life insurers](https://www.actuaries.org.uk/system/files/documents/pdf/0286-0340.pdf){:target="_blank"}. When the average term of the investments matches that of the payments to come, the two effects cancel out for a small change in interest rates. He called it immunization.

The test is to buy a 10-year Treasury, put the coupons into more of the same bond, and sell after one to ten years. How far the return then was from the yield at purchase:

{% capture code_hold %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="1971-08-01", end_date="2025-12-31")

# the zero-coupon curve of the Federal Reserve Board at the end of every month
curve = fixedincome.get_federal_reserve_yield_curve(period="monthly", rounding=8).astype(float)
months = list(curve.index.astype(str))
curve.index = months


def discount(month, times):
    known = curve.loc[month].dropna()
    return (1 + np.interp(times, [int(name[:-1]) for name in known.index], known.to_numpy())) ** -times


times = np.arange(1, 21) / 2
rows, worth, durations = {}, {}, {}
for i, month in enumerate(months):
    # the half-yearly coupon at which a 10-year bond costs par, and its Macaulay duration
    factors = discount(month, times)
    coupon = (1 - factors[-1]) / factors.sum()
    payments = np.append(np.full(19, coupon), 1 + coupon)
    durations[month] = (payments * factors * times).sum()

    # every coupon buys more of the same bond, which is sold after one to ten years
    units, rows[month], worth[month] = 1.0, {}, {}
    for half in range(1, 21):
        if i + 6 * half >= len(months):
            break
        left = np.arange(1, 21 - half) / 2
        later = discount(months[i + 6 * half], left) if half < 20 else None
        price = coupon * later.sum() + later[-1] if half < 20 else 1.0
        units *= 1 + coupon / price
        if half % 2 == 0:
            earned = 2 * ((units * price) ** (1 / half) - 1)
            rows[month][half // 2] = earned - 2 * coupon
            worth[month][half // 2] = units * price

# the average size of the difference between the return and the yield at purchase
difference = pd.DataFrame(rows).T.loc[:"2015-12"]
average = 100 * difference.abs().mean()
average_duration = pd.Series(durations).loc[:"2015-12"].mean()

# one dollar of December 2021 after four years
after_four_years = worth["2021-12"][4]

# the bond of December 1971 after ten years, before and after inflation
shiller = Economics(start_date="1971-01-01", end_date="2025-12-31").get_shiller_stock_market_data(rounding=8)
prices = shiller["Consumer Price Index"].astype(float)
prices.index = prices.index.astype(str)
inflation = (prices["1981-12"] / prices["1971-12"]) ** (1 / 10) - 1
nominal = worth["1971-12"][10] ** (1 / 10) - 1
real = (1 + nominal) / (1 + inflation) - 1
```
{% endcapture %}
{% include ft-chart.html id="dur-hold" src="/assets/data/article-charts.json" label="Average difference between the yield at purchase and the return earned on a 10-year Treasury by years held" code=code_hold mcp="What was the 10-year US Treasury zero-coupon yield on the Federal Reserve Board curve at the end of every year from 1971 to 2025?" %}

**A buyer who sold after one year was 5.9 points away from the yield at purchase on average, and one who sold after nine years 0.3 points.** The average duration at purchase was 7.5 years, so theory puts the best moment a bit earlier. My reading is that the bond itself causes the delay. Its duration falls more slowly than the calendar moves, and Redington already wrote that keeping the two equal takes continual changes to the portfolio.

For the bond of December 2021 the repair takes long, since its coupons are so small. With all of them reinvested it was worth 94.7% of the purchase price at the end of 2025, after four of its ten years.

## Where Duration Misleads

The first trap is to use one change in yield for a whole portfolio. In 2022 short yields rose far more than long ones. Half the money in 2-year notes and half in 30-year bonds gives a duration of 12.4, the same as a single 14-year bond. The notes and bonds together lost 18.2% and the single bond 21.4%.

The second is to think that waiting solves everything. A holder who waits for repayment gets every dollar that was promised, and inflation decides what those dollars buy. Somebody who bought the 10-year bond of December 1971, and put the coupons into more of it, earned 6.4% a year until the end. Prices rose by 8.6% a year, so the buyer lost 2.0% a year in purchasing power. Duration has nothing to say about that.

The third is to read a long duration as a mistake. For a pension fund that has to pay a fixed amount in twenty years, the long bond is the safe choice, as the present value of its payments falls together with the bond. The fund that held short bonds in 2022 had the better return, but it had also carried the risk that yields would go down.

## What This Means for a Bond Portfolio

Next to the duration of a portfolio I would always put its yield, and divide the two. The duration by itself gives the loss per point of rise. The division says how large a rise the income can absorb, and that is what separated 1980 from 2022.

In December 2025 the yield was 4.1% and the duration 8.1, so the room was 0.51 points, slightly above the middle of the long history. A rise as large as that of 2022 would cost the bond 10.4% from there, which is a smaller loss than in 2022 and larger than in any other year since 1872. The higher income softens a rise of two points and doesn't undo it.

For a risk model the lesson is to let the sensitivity move with the level of yields. A loss measured over the 1980s, when the income was above 7% and the duration around 6, says little about a bond with a yield of 1.5%. The horizon belongs in the model as well, as the same price fall matters a lot to somebody who has to sell next year and little to somebody whose payments are due when the bond is repaid.

### Data and method

**Source:** [Robert Shiller's US stock market data](https://shillerdata.com/){:target="_blank"}, with the long interest rate, consumer prices, share prices and dividends per month from January 1871 to December 2025. Prices of seven US Treasuries on 31 December 2021 and 30 December 2022 from the US Treasury's FedInvest. Ten-year government bond yields of the OECD, monthly, 1953 to 2025. The [zero-coupon curve of the Federal Reserve Board](https://www.federalreserve.gov/data/nominal-yield-curve.htm){:target="_blank"} from August 1971 and the Treasury's daily par yields for 2021 and 2022.

**How the series is built:** Shiller's long interest rate is the 10-year Treasury yield from 1953, as a monthly average, and a yearly yield on long government bonds before that. The yearly return is that of a bond bought at par at the average yield of December and sold at the average yield of the next December with nine years left.

**What I did to it:** modified duration and prices use two coupons a year. The yield at the start minus the duration times the rise follows the real yearly return closely: it explains 99% of the differences between the 154 years, and the average miss is 0.3 points. In 2022 the rule gave a loss that was 3.5 points too large, because the rise was so large. In the test of one to ten years each bond is priced on the zero-coupon curve at the end of the month, for 533 purchases until December 2015, and the difference is taken without its sign. For the countries I left out the euro area as a whole.

**Limits:** the 10-year bond is a calculation and has no costs or taxes. On the yields of the last trading days it lost 16.2% in 2022. Before 1953 the yields between two Januaries are filled in on a straight line, which makes those years look calmer than they were. The purchases in the last test overlap, so they hold about five separate periods of ten years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets and calculates the [duration](/projects/financetoolkit/docs/fixedincome/duration-metrics) of real bonds. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Frederick Macaulay, [Some Theoretical Problems Suggested by the Movements of Interest Rates, Bond Yields and Stock Prices in the United States since 1856](https://www.nber.org/chapters/c6342.pdf){:target="_blank"} (National Bureau of Economic Research, 1938), chapter II, where duration is defined. Frank Redington, [Review of the Principles of Life-Office Valuations](https://www.actuaries.org.uk/system/files/documents/pdf/0286-0340.pdf){:target="_blank"} (Journal of the Institute of Actuaries, 1952). Lawrence Fisher and Roman Weil, [Coping with the Risk of Interest-Rate Fluctuations](https://ideas.repec.org/a/ucp/jnlbus/v44y1971i4p408-31.html){:target="_blank"} (Journal of Business, 1971), on what bondholders earned with and without matching the duration to the horizon.

{% include ft-charts-script.html %}
